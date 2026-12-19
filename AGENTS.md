# AGENTS.md – appstadl-website

**Status: ENTWURF** bis zum Merge. Projektkürzel `WEB` ENTSCHIEDEN am 18.12.2026.

Dieses Repository ist das führende Repository der Firmenwebsite appstadl.de. Es soll vom Leitstand des Eigentümers gesteuert werden.

**Regelquellen:** Diese Datei enthält die projektspezifischen Regeln. Zusätzlich gelten die gemeinsamen Regeln des Leitstands. Sie sind nicht öffentlich und werden einem Agenten mit seinem Auftrag übergeben. Diese Datei darf sie verschärfen, nie lockern. Bei Widerspruch gilt die strengere Regel. Fehlt für eine Frage eine Regel in beiden Quellen, hält der Agent an, fragt den Eigentümer und hält dessen Entscheidung im Ticket fest.

Die Regeln gelten für jede KI (Claude, ChatGPT/Codex und alle weiteren) und für Menschen. Eine Regel in dieser Datei ist eine Anweisung, keine technische Sperre.

## 1. Projekt

| Angabe | Wert | Status |
|---|---|---|
| Kürzel | `WEB` | ENTSCHIEDEN 18.12.2026 |
| Name | appstadl-website – Firmenwebsite appstadl.de | ENTSCHIEDEN 18.12.2026 |
| Führendes Repository | `antonmueller174/appstadl-website` | ENTSCHIEDEN 18.12.2026 |
| Ticketlabel | `projekt::WEB` | ENTSCHIEDEN 18.12.2026 |
| Test | keine CI; Prüfung im Browser auf PC und Handy (390 px) | BESTAND |

## 2. Freigabe und Merge (Verschärfung)

1. Jeder PR wird von einem **anderen Anbieter** als dem Umsetzer gegengeprüft: bei Claude prüft ChatGPT/Codex, bei ChatGPT/Codex prüft Claude. Das Ergebnis (FREIGABE, FREIGABE MIT AUFLAGEN oder ABLEHNUNG) steht als PR-Kommentar und nennt den vollständigen Commit-SHA. Es verfällt, sobald sich der Stand ändert.
2. **In diesem Projekt merged ausschließlich der Eigentümer**, auch nach FREIGABE. Das ist strenger als der Regelfall des Leitstands und gilt, bis der Eigentümer es ausdrücklich ändert.
3. Nur der Eigentümer stellt das Repository öffentlich oder privat, richtet Cloudflare ein (Worker, Domains, Secrets), ändert Nameserver und DNS-Einträge bei STRATO oder Cloudflare und setzt Versions-Tags.

## 3. Zuständigkeiten

| Aufgabe | Zuständig | Bedingung |
|---|---|---|
| Ticket vorschlagen (Schlüssel, Titel, Inhalt) | jeder Agent | – |
| Ticket anlegen, Labels und Sub-Issue-Verknüpfung setzen, `tools/pfadzeilen.py` ausführen (**Ticketpflege**) | der Leitstand; bis er das übernimmt, der Agent, den der Eigentümer dafür benennt | erst nach Bestätigung des Tickets durch den Eigentümer; nie zwei gleichzeitig; ändert keinen Inhalt der Website. Status-Labels setzen bei Sub-Tasks Umsetzer, Prüfer und Fragesteller selbst, siehe Abschnitt Status. |
| Sub-Task zur Umsetzung freigeben (Reservierung) | Eigentümer | Kommentar im Sub-Task, z. B. „Freigabe zur Umsetzung: Claude“. Danach beginnt kein anderer Anbieter daran. |
| Sub-Task umsetzen | der freigegebene Anbieter | eigener Branch, PR |
| Gegenprüfung eines Agenten-PRs | der jeweils andere Anbieter (Claude ↔ ChatGPT/Codex) | – |
| Gegenprüfung eines PRs des Eigentümers | Claude oder ChatGPT/Codex, wie der Eigentümer bestimmt | – |
| Erfüllung von Auflagen bestätigen | derselbe Prüfer, der die Auflagen gestellt hat | Prüfung des neuen Commit-SHA |
| Merge, Abnahme von Tasks und Epics | Eigentümer | – |

Rollen sind Arbeitsanweisungen, keine technischen Berechtigungen.

## 4. Serielle Bearbeitung

An einem Ticket wird nie parallel gearbeitet. Ein Sub-Task hat höchstens einen offenen Lauf. Höchstens eine Nachbesserung, danach entscheidet der Eigentümer.

## 5. Inhalte

1. **Keine privaten Daten.** Kein Lebenslauf, keine Geburtsdaten, keine private Telefonnummer oder E-Mail, keine Familienangaben, keine Namen von Arbeitgebern oder Kunden. Die Anschrift steht nur im Impressum und in der Datenschutzerklärung (Verantwortlicher).
2. **Keine Zugangsdaten** ins Repository, in Issues oder in PRs.
3. **Nichts erfinden.** Keine Referenzen, Kundenstimmen, Zahlen oder Auszeichnungen, die der Eigentümer nicht bestätigt hat. Offene Angaben sichtbar markieren: `<mark class="annahme">…</mark>`.
4. **Keine Tracker, keine externen Dienste.** Keine Analyse-Skripte, keine Schriften oder Bibliotheken von fremden Servern. Die Seite läuft ohne Build-Schritt.
5. Dieses Repository ist öffentlich. Interna des Leitstands oder anderer Projekte, interne Planungsangaben und Links auf KI-Sitzungen gehören nicht hierher, auch nicht in Issues und PR-Beschreibungen.

## 6. Sprache und Ton

- Deutsch, Anrede durchgehend **„Sie“**.
- Kundennutzen statt Lebenslauf-Ton. Kurze, konkrete Sätze, keine Werbefloskeln.
- Impressum und Datenschutz sind keine Rechtsberatung. Änderungen daran im PR ausdrücklich nennen.

## 7. Gestaltung

- Farben: Nachtblau `#102631`, Petrol `#086B73`, Warmweiß `#F6F5EF`, Weiß, Limette `#CDF56B` (sparsam).
- Limette nur als Fläche hinter dunklem Text oder als Text auf Nachtblau/Petrol, nie als Text auf hellem Grund.
- Schriften: Space Grotesk (Überschriften), Inter (Text), selbst gehostet in `assets/fonts/`.
- Kontrast mindestens 4,5 : 1. Jede Änderung auch bei 390 px Breite prüfen.

## 8. Aufbau

- Die HTML-Dateien im Hauptordner sind die Quelle. Es gibt keinen Generator.
- `tools/pfadzeilen.py` prüft den Ticketbaum und setzt die Pfadzeilen neu. Ohne `--schreiben` zeigt es nur an. Es bricht ohne Schreibzugriff ab, wenn ein Ticket nicht ins Schema passt (fremdes Repository, Pull Request, Labels, Schlüssel).
- Kopf- und Fußbereich stehen in jeder HTML-Datei. Eine Änderung daran in **allen** Dateien machen.
- Gestaltung in `assets/css/style.css`, Skript in `assets/js/main.js`.

## 9. Nomenklatur

Die Nomenklatur folgt der des Leitstands.

| Ebene | Beispiel | Bedeutung |
|---|---|---|
| Epic | `WEB-E01 · Repo-Organisation und Zusammenarbeit der KIs` | Ziel, Label `typ::epic` |
| Task | `WEB-E01-T01 · Arbeitsweise und Nomenklatur festlegen` | Anforderung mit Nutzen und Abnahmekriterien, Sub-Issue des Epics, Label `typ::task` |
| Sub-Task | `WEB-E01-T01-A · AGENTS.md und Vorlagen anlegen` | eigenständig prüfbares Ergebnis, Sub-Issue des Tasks, Label `typ::subtask`; **einzige Arbeitsebene für Agenten** |
| Arbeitsschritte | `A1`, `A2` | Checkliste im Sub-Task, kein eigenes Ticket |

- Titel: Schlüssel, ` · `, Name ohne Ebenenwort. Dazu das Label `projekt::WEB`.
- **Pfadzeile (Pflicht):** Die Beschreibung jedes Tickets beginnt mit einer Zeile, die den Pfad im Klartext zeigt, das eigene Ticket fett:
  `**Pfad:** Epic #5 WEB-E02 · Website v1.0 Livegang › Task #16 WEB-E02-T01 · Erste Fassung der Website im neuen Design › **Sub-Task #17 WEB-E02-T01-A · Seiten, Design und Inhalte umsetzen**`
  Bei einem Epic steht nur das Epic, bei einem Task Epic und Task. Nach jedem Anlegen oder Umbenennen führt die Ticketpflege `tools/pfadzeilen.py` aus.
- Nummerierung je Elternteil: Epics E01–E99, Tasks T01–T99 (00 ist ungültig), Sub-Tasks mit Buchstaben. Der Schlüssel enthält alle Eltern und ist im Projekt eindeutig.
- Vergebene Schlüssel bleiben vergeben, Lücken sind zulässig, keine Umnummerierung.
- **Elternwechsel:** Ein Ticket wird nicht umgehängt. Gehört es woanders hin, wird es geschlossen (Grund: „verschoben nach …“) und unter dem neuen Elternteil als neues Ticket mit neuem Schlüssel angelegt. Im neuen Ticket steht „vormals WEB-…“. Der alte Schlüssel bleibt dauerhaft vergeben.
- Die GitHub-Issue-Nummer ist vom Schlüssel unabhängig. Maßgeblich ist die Sub-Issue-Verknüpfung.
- **PR-Titel und Commit-Nachrichten beginnen mit dem Sub-Task-Schlüssel**, danach ` · ` und eine Kurzbeschreibung: `WEB-E01-T01-A · AGENTS.md und Vorlagen anlegen`. In die PR-Beschreibung `Closes #<Issue-Nummer des Sub-Tasks>`.
- Ein Agent darf Schlüssel vorschlagen. Angelegt wird ein Ticket erst nach Bestätigung durch den Eigentümer.
- Sub-Tasks werden nach belegtem Merge geschlossen. Tasks und Epics nimmt der Eigentümer ab.
- **Neues Ticket anlegen** (Ticketpflege), mit der Vorlage der jeweiligen Ebene:
  1. Nächsten freien Schlüssel unter dem Elternteil bestimmen und vom Eigentümer bestätigen lassen.
  2. Ticket anlegen. Titel, `projekt::WEB` und Typ-Label kommen aus der Vorlage.
  3. Nur bei Task und Sub-Task: im Elternteil als Sub-Issue verknüpfen. Ein Epic hat keinen Elternteil.
  4. `tools/pfadzeilen.py --schreiben` ausführen. Das füllt die Pfadzeile mit der eigenen Nummer.
- Aktuelle Epics: #4 `WEB-E01` Repo-Organisation, #5 `WEB-E02` Livegang v1.0, #6 `WEB-E03` Ausbau nach v1.0.
- Themen-Labels zusätzlich: `inhalt`, `design`, `technik`, `rechtliches`, `livegang` (nötig vor v1.0).

### Status

Jedes **offene** Ticket hat genau ein Status-Label. Geschlossene Tickets haben keins.

| Label | Bedeutung |
|---|---|
| `status::offen` | beschrieben, noch nicht begonnen |
| `status::in-arbeit` | wird umgesetzt oder nachgebessert |
| `status::in-pruefung` | PR offen, der aktuelle Commit wartet auf Gegenprüfung |
| `status::wartet-auf-anton` | braucht eine Entscheidung, Angabe, Abnahme oder einen Merge des Eigentümers |

**Sub-Tasks und Tasks ohne Sub-Tasks.** Den Wechsel führt aus, wer das Ereignis auslöst. Er entfernt das alte Status-Label und setzt das neue im selben Schritt. Umsetzung, PR und Gegenprüfung gibt es nur bei Sub-Tasks, der einzigen Arbeitsebene für Agenten. Ein Task ohne Sub-Tasks wechselt nur über Anlegen, Frage, Antwort und Schließen.

| Ereignis | neuer Status | führt aus |
|---|---|---|
| Ticket angelegt | `status::offen` | Ticketpflege |
| Umsetzung nach Freigabe des Eigentümers begonnen | `status::in-arbeit` | Umsetzer |
| PR geöffnet oder neuer Commit auf einem offenen PR (eine Freigabe für einen älteren Commit verfällt damit) | `status::in-pruefung` | Umsetzer |
| FREIGABE für den aktuellen Commit | `status::wartet-auf-anton` (Merge) | Prüfer |
| FREIGABE MIT AUFLAGEN oder ABLEHNUNG, **solange noch keine Nachbesserung erfolgt ist** | `status::in-arbeit` (die eine erlaubte Nachbesserung) | Prüfer |
| FREIGABE MIT AUFLAGEN oder ABLEHNUNG, **nachdem bereits eine Nachbesserung erfolgt ist** | `status::wartet-auf-anton` (Eigentümer entscheidet, kein Agent beginnt von sich aus eine weitere Runde) | Prüfer |
| Eigentümer erlaubt eine weitere Nachbesserung | `status::in-arbeit` (diese gilt dann als erfolgte Nachbesserung) | Umsetzer |
| Frage an den Eigentümer | `status::wartet-auf-anton` | wer fragt |
| Antwort des Eigentümers liegt vor | zurück auf den Status vor der Frage | wer gefragt hat |
| Ticket geschlossen, auch automatisch über `Closes #…` | Status-Label entfernen | Ticketpflege |

**Tasks mit Sub-Tasks und Epics.** Ihr Status ergibt sich aus den Kindern. Die Ticketpflege setzt ihn neu nach jedem Statuswechsel eines Kindes, nach einer Frage an den Eigentümer am Ticket selbst und nach deren Beantwortung. Es gilt die erste zutreffende Regel:

1. Eine offene Frage an den Eigentümer am Ticket selbst, oder alle Kinder sind geschlossen (Abnahme fällig): `status::wartet-auf-anton`.
2. Alle offenen Kinder stehen auf `status::wartet-auf-anton`: `status::wartet-auf-anton`.
3. Mindestens ein Kind ist geschlossen oder steht auf `status::in-arbeit`, `status::in-pruefung` oder `status::wartet-auf-anton`: `status::in-arbeit`.
4. Sonst: `status::offen`.

### Branches

Bestand: `erste-fassung` (PR #1) und `claude/2-arbeitsweise` (PR #3) entstanden vor dieser Regel und behalten ihren Namen, ebenso die ersten Commits in PR #3 mit dem Präfix `#2`. Ab hier gilt der Schlüssel.

Solange der Leitstand die Branches nicht selbst vergibt: `<anbieter>/<sub-task-schlüssel in klein>-<kurzbeschreibung>`, zum Beispiel `claude/web-e01-t01-a-agents-md` oder `codex/web-e03-t02-a-kontaktformular`. Kleinbuchstaben, Bindestriche, keine Umlaute.

### Versionen

Git-Tags auf `main`, gesetzt vom Eigentümer: `v1.0` beim Livegang, danach `v1.1`, `v1.2` …, `v2.0` bei großem Umbau. Jeder PR trägt seine Änderung in `CHANGELOG.md` unter „Unveröffentlicht“ ein.
