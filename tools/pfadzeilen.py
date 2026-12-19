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
KEY = {"epic": re.compile(r"^(WEB-E\d{2}) · "), "task": re.compile(r"^(WEB-E\d{2}-T\d{2}) · "),
       "subtask": re.compile(r"^(WEB-E\d{2}-T\d{2}-[A-Z]) · ")}
KIND = {"epic": "Epic", "task": "Task", "subtask": "Sub-Task"}
CHILD = {"epic": "task", "task": "subtask", "subtask": None}


def api(*a, inp=None):
    return subprocess.run(["gh", "api", *a], capture_output=True, text=True, input=inp, check=True).stdout


def get(path):
    return json.loads(api(path))


def fail(msg):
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


def walk(issue, level, parent_key, trail, out):
    key = check(issue, level, parent_key)
    seg = f"{KIND[level]} #{issue['number']} {issue['title']}"
    out.append((issue, " › ".join(trail + [f"**{seg}**"])))
    if CHILD[level]:
        for child in get(f"{R}/issues/{issue['number']}/sub_issues?per_page=100"):
            walk(child, CHILD[level], key, trail + [seg], out)
    elif get(f"{R}/issues/{issue['number']}/sub_issues?per_page=100"):
        fail(f"#{issue['number']} ist ein Sub-Task und hat selbst Sub-Issues")


def new_body(body, path):
    lines = (body or "").replace("\r\n", "\n").split("\n")
    if lines and lines[0].startswith("**Pfad:**"):
        lines = lines[1:]
    while lines and lines[0] == "":
        lines = lines[1:]
    return f"**Pfad:** {path}\n\n" + "\n".join(lines)


def main():
    write = "--schreiben" in sys.argv
    epics = get(f"{R}/issues?labels={PROJEKT},typ::epic&state=all&per_page=100")
    plan = []
    for e in sorted(epics, key=lambda i: i["number"]):
        walk(e, "epic", None, [], plan)
    changes = [(i, new_body(i["body"], p)) for i, p in plan if new_body(i["body"], p) != (i["body"] or "")]
    print(f"{len(plan)} Tickets geprüft, {len(changes)} zu ändern.")
    for i, b in changes:
        print(f"#{i['number']}: {b.splitlines()[0]}")
        if not write:
            continue
        now = get(f"{R}/issues/{i['number']}")
        if (now["body"] or "") != (i["body"] or ""):
            fail(f"#{i['number']} wurde zwischenzeitlich geändert")
        api("-X", "PATCH", f"{R}/issues/{i['number']}", "-F", "body=@-", inp=b)
    if changes and not write:
        print("Nur angezeigt. Zum Schreiben: --schreiben")


if __name__ == "__main__":
    main()
