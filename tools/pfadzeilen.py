#!/usr/bin/env python3
"""Setzt die Pfadzeile (erste Zeile der Beschreibung) aller Tickets im Projekt WEB.

Ablauf:
1. Liest den gesamten Ticketbaum (Epics mit Label projekt::WEB und typ::epic, deren Sub-Issues).
2. Prüft den Baum vollständig, bevor irgendetwas geschrieben wird. Bei jedem Fehler bricht das
   Skript ohne Schreibzugriff ab: Sub-Issue aus fremdem Repository, Pull Request statt Issue,
   fehlendes projekt::WEB, falsches typ-Label für die Ebene, Schlüssel passt nicht zum Elternteil.
3. Schreibt nur Tickets, deren Beschreibung sich ändert. Direkt vor jedem Schreiben wird das Ticket
   neu gelesen. Hat sich die Beschreibung seit Schritt 1 geändert, bricht das Skript ab.

Aufruf:  python3 tools/pfadzeilen.py            (nur anzeigen, was sich ändern würde)
         python3 tools/pfadzeilen.py --schreiben (wirklich schreiben)
Ausführen darf es nur, wer laut AGENTS.md für die Ticketpflege zuständig ist, und nie parallel.
"""
import json, re, subprocess, sys

OWNER_REPO = "antonmueller174/appstadl-website"
R = f"repos/{OWNER_REPO}"
REPO_URL = f"https://api.github.com/{R}"
PROJEKT = "projekt::WEB"
NN = r"(?:0[1-9]|[1-9]\d)"  # 01-99, 00 ist ungültig
KEY = {"epic": re.compile(rf"^(WEB-E{NN}) · "), "task": re.compile(rf"^(WEB-E{NN}-T{NN}) · "),
       "subtask": re.compile(rf"^(WEB-E{NN}-T{NN}-[A-Z]) · ")}
KIND = {"epic": "Epic", "task": "Task", "subtask": "Sub-Task"}
CHILD = {"epic": "task", "task": "subtask", "subtask": None}


WRITTEN = []


def api(*a, inp=None):
    try:
        return subprocess.run(["gh", "api", *a], capture_output=True, text=True, input=inp, check=True).stdout
    except (subprocess.CalledProcessError, OSError) as e:
        detail = (getattr(e, "stderr", "") or str(e)).strip()
        if "PATCH" in a:
            fail(f"GitHub-Fehler beim Schreiben von {a[-3]}: {detail}. Ob diese Änderung angekommen ist, "
                 "ist unklar: das Ticket in GitHub ansehen.")
        fail(f"GitHub-Fehler bei {a[-1] if a else '?'}: {detail}")


def get(path):
    return json.loads(api(path))


def fail(msg):
    if WRITTEN:
        done = ", ".join(f"#{n}" for n in WRITTEN)
        sys.exit(f"ABBRUCH nach teilweisem Schreiben: {msg}\nBereits aktualisiert: {done}. "
                 "Ursache klären und das Skript erneut ausführen.")
    sys.exit(f"ABBRUCH, nichts geschrieben: {msg}")


def check(issue, level, parent_key):
    n = issue["number"]
    if issue.get("repository_url") != REPO_URL:
        fail(f"#{n} gehört nicht zu {OWNER_REPO}")
    if "pull_request" in issue:
        fail(f"#{n} ist ein Pull Request")
    labels = {l["name"] for l in issue["labels"]}
    if PROJEKT not in labels:
        fail(f"#{n} hat kein {PROJEKT}")
    typ = {l for l in labels if l.startswith("typ::")}
    if typ != {f"typ::{level}"}:
        fail(f"#{n} hat {sorted(typ)} statt typ::{level}")
    m = KEY[level].match(issue["title"])
    if not m:
        fail(f"#{n} Titel ohne gültigen {KIND[level]}-Schlüssel: {issue['title']}")
    key = m.group(1)
    if parent_key and not key.startswith(parent_key + "-"):
        fail(f"#{n} Schlüssel {key} passt nicht zum Elternteil {parent_key}")
    return key


def walk(issue, level, parent_key, trail, out, keys, anc=()):
    key = check(issue, level, parent_key)
    if key in keys:
        fail(f"Schlüssel {key} doppelt: #{keys[key]} und #{issue['number']}")
    keys[key] = issue["number"]
    seg = f"{KIND[level]} #{issue['number']} {issue['title']}"
    out.append((issue, " › ".join(trail + [f"**{seg}**"]), anc))
    if CHILD[level]:
        for child in get(f"{R}/issues/{issue['number']}/sub_issues?per_page=100"):
            walk(child, CHILD[level], key, trail + [seg], out, keys,
                 anc + ((issue["number"], issue["title"]),))
    elif get(f"{R}/issues/{issue['number']}/sub_issues?per_page=100"):
        fail(f"#{issue['number']} ist ein Sub-Task und hat selbst Sub-Issues")


def new_body(body, path):
    lines = (body or "").replace("\r\n", "\n").split("\n")
    if lines and lines[0].startswith("**Pfad:**"):
        lines = lines[1:]
    while lines and lines[0] == "":
        lines = lines[1:]
    return f"**Pfad:** {path}\n\n" + "\n".join(lines)


def build_plan():
    epics = get(f"{R}/issues?labels={PROJEKT},typ::epic&state=all&per_page=100")
    plan, keys = [], {}
    for e in sorted(epics, key=lambda i: i["number"]):
        walk(e, "epic", None, [], plan, keys)
    return plan


def main():
    write = "--schreiben" in sys.argv
    plan = build_plan()
    changes = [(i, new_body(i["body"], p), anc) for i, p, anc in plan
               if new_body(i["body"], p) != (i["body"] or "")]
    print(f"{len(plan)} Tickets geprüft, {len(changes)} zu ändern.")
    for i, b, anc in changes:
        print(f"#{i['number']}: {b.splitlines()[0]}")
        if not write:
            continue
        # Direkt vor dem Schreiben: den ganzen Baum neu lesen und prüfen (Verknüpfungen bis zur
        # Wurzel, Labels, Schlüssel). Weicht für dieses Ticket irgendetwas von der Planung ab, kein PATCH.
        fresh = {x["number"]: (x, path) for x, path, _ in build_plan()}
        now = fresh.get(i["number"])
        if now is None:
            fail(f"#{i['number']} hängt nicht mehr im Ticketbaum")
        x, path = now
        if new_body(x["body"], path) != b or (x["body"] or "") != (i["body"] or "") \
                or x["title"] != i["title"] \
                or {l["name"] for l in x["labels"]} != {l["name"] for l in i["labels"]}:
            fail(f"#{i['number']} oder einer seiner Vorfahren wurde zwischenzeitlich geändert")
        api("-X", "PATCH", f"{R}/issues/{i['number']}", "-F", "body=@-", inp=b)
        WRITTEN.append(i["number"])
    if changes and not write:
        print("Nur angezeigt. Zum Schreiben: --schreiben")


if __name__ == "__main__":
    main()
