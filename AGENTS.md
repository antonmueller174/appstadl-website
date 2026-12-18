# Regeln für die Arbeit an appstadl.de

Diese Regeln gelten für jede KI, die in diesem Repository arbeitet (Claude, ChatGPT/Codex, Meta AI und alle weiteren), und genauso für Menschen.
Wer hier etwas ändert, liest diese Datei zuerst.

## Grundregeln

1. **Nur per Pull Request.** Niemand pusht direkt auf `main`.
2. **Merge nur durch Anton.** Kein Agent merged, genehmigt (approve), stellt das Repo auf öffentlich, schaltet GitHub Pages ein oder ändert DNS-Einträge.
3. **Keine privaten Daten.** Kein Lebenslauf, keine Geburtsdaten, keine private Telefonnummer oder E-Mail, keine Familienangaben, keine Namen von Arbeitgebern oder Kunden. Die Anschrift steht nur im Impressum und in der Datenschutzerklärung (Verantwortlicher).
4. **Keine Zugangsdaten.** Keine Passwörter, Tokens oder Schlüssel ins Repo, in Issues oder in PRs.
5. **Nichts erfinden.** Keine Referenzen, Kundenstimmen, Zahlen oder Auszeichnungen, die Anton nicht bestätigt hat. Offene Angaben sichtbar als Platzhalter markieren: `<mark class="annahme">…</mark>`.
6. **Keine Tracker, keine externen Dienste.** Keine Analyse-Skripte, keine eingebundenen Schriften oder Bibliotheken von fremden Servern. Die Seite läuft ohne Build-Schritt.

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

### Branches

```
<absender>/<issue-nummer>-<kurzbeschreibung>
```

| Absender | Präfix |
|---|---|
| Anton | `anton/` |
| Claude | `claude/` |
| ChatGPT / Codex | `codex/` |
| Meta AI | `meta/` |

Weitere Agenten bekommen ein eigenes Präfix, das zuerst hier eingetragen wird.

Kleinbuchstaben, Bindestriche, keine Umlaute (ä → ae, ö → oe, ü → ue, ß → ss).
Beispiele: `claude/7-kontaktformular`, `codex/7-kontaktformular`.

Arbeiten zwei Agenten am selben Issue, hat jeder seinen eigenen Branch und PR. Anton entscheidet, welcher gemergt wird. Der andere PR wird geschlossen.

### Commits und Pull Requests

Jeder PR-Titel und jede Commit-Nachricht beginnt mit der Vorgangskennung (Issue-Nummer), danach folgt eine kurze Beschreibung, was die Änderung tut (höchstens etwa 60 Zeichen):

```
#7 Kontaktformular ergänzen
```

- Ein PR pro Issue. In die PR-Beschreibung `Closes #7` schreiben, dann schließt GitHub das Issue beim Merge.
- Im PR angeben, welcher Agent ihn erstellt hat, was geändert wurde und wie es geprüft wurde.
- Noch nicht fertig? Als Entwurf (Draft) öffnen.

### Versionen

Versionen sind Git-Tags auf `main`, gesetzt von Anton oder auf seine Anweisung:

- `v1.0`: Livegang
- `v1.1`, `v1.2`, …: neue Inhalte, kleinere Änderungen
- `v2.0`: großer Umbau, z. B. neues Design oder Umzug des Hostings

Jeder PR trägt seine Änderung in `CHANGELOG.md` unter „Unveröffentlicht“ ein.

## Ablauf

1. Issue anlegen oder ein bestehendes nehmen.
2. Branch nach obigem Schema von `main` anlegen.
3. Ändern und prüfen: Links und Anker, Kontrast, Handy-Ansicht, keine privaten Daten.
4. PR öffnen, Titel `#<nr> …`, Beschreibung nach Vorlage.
5. Anton prüft und merged. Danach wird der Branch gelöscht.
