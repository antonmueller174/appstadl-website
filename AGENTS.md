# Regeln für die Arbeit an appstadl.de

Diese Regeln gelten für jede KI, die in diesem Repository arbeitet (Claude, ChatGPT/Codex und alle weiteren), und genauso für Menschen.
Wer hier etwas ändert, liest diese Datei zuerst.

## Grundregeln

1. **Nur per Pull Request.** Niemand pusht direkt auf `main`.
2. **Merge nur durch Anton.** Kein Agent merged, genehmigt (approve), stellt das Repo auf öffentlich, schaltet GitHub Pages ein oder ändert DNS-Einträge.
3. **Keine privaten Daten.** Kein Lebenslauf, keine Geburtsdaten, keine private Telefonnummer oder E-Mail, keine Familienangaben, keine Namen von Arbeitgebern oder Kunden. Die Anschrift steht nur im Impressum und in der Datenschutzerklärung (Verantwortlicher).
4. **Keine Zugangsdaten.** Keine Passwörter, Tokens oder Schlüssel ins Repo, in Issues oder in PRs.
5. **Nichts erfinden.** Keine Referenzen, Kundenstimmen, Zahlen oder Auszeichnungen, die Anton nicht bestätigt hat. Offene Angaben sichtbar als Platzhalter markieren: `<mark class="annahme">…</mark>`.
6. **Keine Tracker, keine externen Dienste.** Keine Analyse-Skripte, keine eingebundenen Schriften oder Bibliotheken von fremden Servern. Die Seite läuft ohne Build-Schritt.

## Rollen

Die Rollen sind so angelegt, dass jeder Schritt über eine Issue- oder PR-Nummer in GitHub nachvollziehbar ist. Bei einer kleinen Website kann ein Agent mehrere Rollen haben, außer der Prüfung seiner eigenen Arbeit.

| Rolle | Wer | Darf | Darf nicht |
|---|---|---|---|
| **Auftraggeber** | Anton | entscheiden, freigeben, mergen, Tags setzen, Pages und DNS einstellen | – |
| **Meta-Orchestrator** | eine KI, von Anton bestimmt | Epics und Issues anlegen und zuordnen, Labels setzen, Fortschritt und Regelverstöße als Kommentar im Epic melden | Code oder Inhalte ändern, freigeben, mergen |
| **Operativer Orchestrator** | eine KI, von Anton bestimmt | ein Issue einem Fachagenten zuweisen (Label `agent:…`), auf Branch- und PR-Form achten | selbst freigeben oder mergen |
| **Fachagent** | Claude, Codex, … | ein Issue in eigenem Branch umsetzen, PR öffnen | fremde Branches ändern, mergen |
| **Prüfung (QA/UX)** | Anton oder ein anderer Agent als der Ersteller | PR gegen die Checkliste prüfen, Ergebnis als PR-Kommentar, Label `qa-bestanden` | eigene PRs prüfen, mergen |

Der Meta-Orchestrator liest nur aus GitHub (Issues, PRs, Labels, Kommentare). Er gibt nichts frei und merged nichts. Regeländerungen, die er vorschlägt, setzt ein Fachagent per PR um.

## Sprache und Ton

- Deutsch, Anrede durchgehend **„Sie“**.
- Kundennutzen statt Lebenslauf-Ton: Was hat der Betrieb davon?
- Kurze, konkrete Sätze. Keine Werbefloskeln.
- Rechtliche Texte (Impressum, Datenschutz) sind keine Rechtsberatung. Änderungen daran kennzeichnen und Anton auf die Prüfung hinweisen.

## Gestaltung

- Farben: Nachtblau `#102631`, Petrol `#086B73`, Warmweiß `#F6F5EF`, Weiß, Limette `#CDF56B` (sparsam, ca. 5 %).
- Limette nur als Fläche hinter dunklem Text oder als Text auf Nachtblau/Petrol. Nie limettengrüner Text auf hellem Grund.
- Schriften: Space Grotesk (Überschriften), Inter (Text), selbst gehostet in `assets/fonts/`.
- Kontrast mindestens 4,5 : 1. Jede Änderung auch bei 390 px Breite (Handy) prüfen.

## Aufbau

- Die HTML-Dateien im Hauptordner sind die Quelle. Es gibt keinen Generator im Repo.
- Kopf- und Fußbereich stehen in jeder HTML-Datei. Eine Änderung daran in **allen** Dateien machen.
- Gestaltung in `assets/css/style.css`, Skript in `assets/js/main.js`, Schriften in `assets/fonts/`.

## Nomenklatur

### Issues

Jede Änderung beginnt als Issue. Die Issue-Nummer zieht sich durch Branch, Commits und PR.

Labels: `inhalt`, `design`, `technik`, `rechtliches`, `livegang` (nötig vor v1.0), `wartet-auf-anton` (braucht eine Entscheidung oder Angabe von Anton).

### Epics

Größere Vorhaben sind Epics: ein Issue mit Label `epic`, die einzelnen Issues hängen als Sub-Issues darunter. Jedes Issue gehört zu genau einem Epic.

Aktuelle Epics: #4 Repo-Organisation und Zusammenarbeit der KIs, #5 Website v1.0 Livegang, #6 Inhalte und Ausbau nach v1.0.

### Status und Zuständigkeit

| Label | Bedeutung |
|---|---|
| `status:bereit` | beschrieben, kann begonnen werden |
| `status:in-arbeit` | ein Fachagent arbeitet daran |
| `status:in-pruefung` | PR offen, wartet auf Prüfung |
| `wartet-auf-anton` | braucht eine Entscheidung oder Angabe von Anton |
| `agent:claude`, `agent:codex` | zuständiger Fachagent |
| `qa-bestanden` | Prüfung durch jemand anderen als den Ersteller bestanden |

### Branches

```
<absender>/<issue-nummer>-<kurzbeschreibung>
```

| Absender | Präfix |
|---|---|
| Anton | `anton/` |
| Claude | `claude/` |
| ChatGPT / Codex | `codex/` |

Weitere Fachagenten bekommen ein eigenes Präfix, das zuerst hier eingetragen wird. Die Orchestrator-Rollen ändern keinen Code und brauchen keinen Branch.

Kleinbuchstaben, Bindestriche, keine Umlaute (ä → ae, ö → oe, ü → ue, ß → ss).
Beispiele: `claude/7-kontaktformular`, `codex/7-kontaktformular`.

Arbeiten zwei Agenten am selben Issue, hat jeder seinen eigenen Branch und PR. Anton entscheidet, welcher gemergt wird. Der andere PR wird geschlossen.

### Commits und Pull Requests

Jeder PR-Titel und jede Commit-Nachricht beginnt mit der Vorgangskennung (Issue-Nummer), danach folgt eine kurze Beschreibung, was die Änderung tut (höchstens etwa 60 Zeichen):

```
#7 Kontaktformular ergänzen
```

- Ein PR pro Issue. In die PR-Beschreibung `Closes #7` schreiben, dann schließt GitHub das Issue beim Merge.
- Im PR angeben: Epic, welcher Agent ihn erstellt hat, was geändert wurde und wie es geprüft wurde.
- Noch nicht fertig? Als Entwurf (Draft) öffnen.

### Versionen

Versionen sind Git-Tags auf `main`, gesetzt von Anton oder auf seine Anweisung:

- `v1.0`: Livegang
- `v1.1`, `v1.2`, …: neue Inhalte, kleinere Änderungen
- `v2.0`: großer Umbau, z. B. neues Design oder Umzug des Hostings

Jeder PR trägt seine Änderung in `CHANGELOG.md` unter „Unveröffentlicht“ ein.

## Ablauf

1. Issue anlegen oder ein bestehendes nehmen und einem Epic zuordnen (Meta-Orchestrator oder Anton).
2. Fachagent zuweisen: Label `agent:…`, `status:in-arbeit`.
3. Branch nach obigem Schema von `main` anlegen.
4. Ändern und selbst prüfen: Links und Anker, Kontrast, Handy-Ansicht, keine privaten Daten.
5. PR öffnen, Titel `#<nr> …`, Beschreibung nach Vorlage, Label `status:in-pruefung`.
6. Prüfung durch Anton oder einen anderen Agenten, Ergebnis als PR-Kommentar.
7. Anton merged. Danach wird der Branch gelöscht.
