# Konzept: Anfrage-Assistent

Ticket: WEB-E04-T01 (Konzept), Umsetzung WEB-E04-T02. Stand: Entwurf vom 19.12.2026.
Offene Entscheidungen des Eigentümers sind mit **❓ Frage** markiert.

## 1. Ziel

Interessenten sollen ihr Anliegen in wenigen Klicks schildern können, auch wenn sie nicht wissen, wie man eine Softwareanfrage formuliert. Am Ende hinterlassen sie Namen und Telefon oder E-Mail. Die Anfrage kommt geordnet im Postfach von appstadl an, der Eigentümer bewertet sie und meldet sich.

Nebenbedingungen:

- Der Assistent ist zugleich der **zweite Kontaktweg** nach § 5 DDG. Deshalb gibt es einen kurzen direkten Weg ohne Pflicht zum Durchklicken.
- Keine Cookies, kein Tracking, keine Speicherung auf dem Server. Die Anfrage wird nur per E-Mail zugestellt.
- Funktioniert auch ohne JavaScript, dann als einfaches Formular auf einer Seite.
- Anrede „Sie“, kurze Sätze, keine Fachbegriffe.

## 2. Einstieg

Auf der Kontaktseite (`kontakt.html`) und als Schaltfläche auf der Startseite:

| Weg | Für wen | Inhalt |
|---|---|---|
| **Anfrage starten** (geführt) | Wer sein Anliegen sortieren möchte | Schritte 1–6 |
| **Direkt schreiben** | Wer schon weiß, was er sagen will, oder nur eine Frage hat | Name, Telefon oder E-Mail, Nachricht |

Die E-Mail-Adresse info@appstadl.de bleibt sichtbar.

## 3. Ablauf

Fortschrittsanzeige „Schritt 2 von 6“. Jeder Schritt hat „Zurück“ und „Weiter“. Bei Einfachauswahl geht es mit dem Klick auf eine Karte direkt weiter.

### Schritt 1: Wer sind Sie? (Einfachauswahl)

| Auswahl | Hinweis |
|---|---|
| Handwerk | z. B. Schreiner, Elektriker, Maler |
| Kfz-Werkstatt | |
| Immobilien / Makler | |
| Handel / Laden | auch Großhandel, Lager |
| Dienstleistung / Büro | z. B. Service, Pflege, Agentur |
| Etwas anderes | freies Textfeld „Ihre Branche“ |

**❓ Frage 1:** Passen die sechs Branchen, oder soll eine dazu (z. B. Landwirtschaft, Gastronomie, Industrie)?

### Schritt 2: Was soll einfacher werden? (Mehrfachauswahl, abhängig von Schritt 1)

| Branche | Auswahl |
|---|---|
| Handwerk | Aufträge und Anfragen erfassen · Termine und Einsätze planen · Material und Lager · Aufmaß, Angebote und Rechnungen · Arbeitszeiten erfassen · Auswertungen |
| Kfz-Werkstatt | Auftragsannahme · Werkstattplanung (Hebebühnen, Termine) · Teile und Lager · Fahrzeug- und Kundenhistorie · Rechnungen · Auswertungen |
| Immobilien / Makler | Objekte und Exposés · Interessenten und Suchprofile · Besichtigungen planen · Unterlagen und Dokumente · Berichte für Eigentümer · Auswertungen |
| Handel / Laden | Warenbestand · Bestellungen · Kunden und Stammkunden · Anbindung an Kasse oder Shop · Auswertungen |
| Dienstleistung / Büro | Anfragen und Kunden · Termine und Einsätze · Angebote und Rechnungen · Dokumente und Ablage · Arbeitszeiten erfassen · Auswertungen |
| Etwas anderes | Aufträge oder Anfragen · Termine · Lager oder Material · Kunden · Rechnungen · Auswertungen |

Immer zusätzlich: „Etwas anderes“ mit Textfeld. Mindestens eine Auswahl.

### Schritt 3: Wie läuft das heute? (Einfachauswahl)

Papier und Zettel · Excel oder Tabellen · Eine vorhandene Software (Textfeld „Welche?“) · Gemischt · Weiß nicht genau

### Schritt 4: Rahmen (je eine Einfachauswahl)

| Frage | Auswahl |
|---|---|
| Wie viele Personen arbeiten damit? | Nur ich · 2–5 · 6–20 · Mehr als 20 |
| Soll es unterwegs auf dem Handy oder Tablet laufen? | Ja · Nein · Weiß nicht |
| Soll es mit vorhandener Software zusammenarbeiten (z. B. Buchhaltung)? | Ja · Nein · Weiß nicht |
| Sollen vorhandene Daten übernommen werden? | Ja · Nein · Weiß nicht |
| Wann soll es losgehen? | Möglichst bald · In den nächsten 3 Monaten · Ich informiere mich erst |

Alle Fragen sind optional, „Weiß nicht“ ist eine gültige Antwort. Diese Angaben liefern später auch die Aufschläge der Preisspanne (Abschnitt 6).

### Schritt 5: In Ihren Worten (optional)

Textfeld: „Was ist das größte Ärgernis im Moment? Was wäre die ideale Lösung?“ Höchstens 2.000 Zeichen.

### Schritt 6: Kontakt

| Feld | Pflicht |
|---|---|
| Name | ja |
| Firma | nein |
| E-Mail | eins von beiden |
| Telefon | eins von beiden |
| Wie dürfen wir Sie erreichen? | E-Mail · Anruf · Egal |

Darunter der Hinweis: „Ihre Angaben verwende ich nur, um Ihre Anfrage zu beantworten. Mehr in der Datenschutzerklärung.“ Es gibt keine Einwilligungs-Checkbox. Rechtsgrundlage ist die Anbahnung eines Vertrags (Art. 6 Abs. 1 lit. b DSGVO).

Schaltfläche: **Anfrage senden**.

## 4. Abschluss (nach dem Senden)

1. **Bestätigung:** „Vielen Dank, <Name>. Ihre Anfrage ist angekommen.“
2. **Zusammenfassung** der Angaben, damit der Interessent sieht, was angekommen ist.
3. **Passendes Beispiel** je Branche, als Link auf `beispiele.html`:
   Handwerk → `#auftraege`, Kfz-Werkstatt → `#werkstatt`, Immobilien → `#makler`, Handel → `#material`, Dienstleistung → `#einsatz`, Etwas anderes → Übersicht.
4. **Nächster Schritt:** „Ich melde mich <Antwortzeit>. Im kostenlosen Erstgespräch (ca. 60 Minuten) klären wir, ob und wie ich helfen kann. Wenn es konkreter wird, folgt der Prozess-Check für 199 € (wird bei Auftrag angerechnet).“
5. **Optional: Preisspanne** (Abschnitt 6), vorerst ausgeschaltet.

Bei einem Fehler beim Senden: Hinweis und die Bitte, direkt an info@appstadl.de zu schreiben. Die Angaben bleiben im Formular erhalten.

**❓ Frage 2:** Antwortzeit. „Zwei Werktage“ ist derzeit Platzhalter (Ticket WEB-E02-T05). Damit das Formular als schneller Kontaktweg gilt, wäre „in der Regel am selben oder nächsten Werktag“ besser.

## 5. E-Mail an appstadl

- **An:** info@appstadl.de
- **Von:** das STRATO-Postfach, das für den Versand eingerichtet wird (z. B. formular@appstadl.de)
- **Antwort an:** E-Mail des Interessenten, falls angegeben
- **Betreff:** `Anfrage: Handwerk · Termine, Material · 2–5 Personen · bald`
- **Inhalt:** reiner Text, alle Antworten in der Reihenfolge der Schritte, Telefonnummer als anklickbarer Link, darunter Datum und Uhrzeit. Bei „Direkt schreiben“ Betreff `Nachricht: <Name>`.

Keine Kopie an den Interessenten. Eine Bestätigungsmail an fremde Adressen könnte missbraucht werden, um Spam über das Formular zu verschicken.

## 6. Option: Preisspanne (ausgeschaltet)

Entscheidung des Eigentümers 19.12.: Die Logik wird vorbereitet, aber erst eingeschaltet, wenn der Eigentümer die Zahlen festgelegt hat. Bis dahin endet der Abschluss mit dem Prozess-Check.

Aufbau (Zahlen bewusst leer):

| Regel | Wert |
|---|---|
| Grundspanne je Hauptbedarf aus Schritt 2 (z. B. „Aufträge erfassen“, „Werkstattplanung“) | von … bis … € — **legt der Eigentümer fest** |
| Aufschlag mehrere Personen (2–5 / 6–20 / mehr) | … % — **legt der Eigentümer fest** |
| Aufschlag Handy / Tablet | … % |
| Aufschlag Anbindung vorhandener Software | … % |
| Aufschlag Datenübernahme | … % |
| „Weiß nicht“ | wie „Ja“, damit die Spanne nicht zu niedrig ausfällt |

Ausgabe: gerundet auf volle Tausend, immer als Spanne, mit dem festen Satz „Unverbindliche Orientierung. Den Festpreis nenne ich nach dem Prozess-Check.“
Die Regeln liegen in einer eigenen Datei, damit Zahlen ohne Codeänderung angepasst werden können. Ein Schalter (`preisspanne: aus/an`) steuert die Anzeige.

## 7. Technik (für WEB-E04-T02)

- Seite `kontakt.html` enthält das vollständige Formular (alle Schritte als Abschnitte). Ohne JavaScript ist es ein langes Formular. Mit JavaScript zeigt es Schritt für Schritt.
- Versand an eine Funktion des Cloudflare Workers (`POST /api/anfrage`). Sie prüft die Eingaben (Pflichtfelder, Längen, gültige Auswahlwerte) und sendet die E-Mail per SMTP über `smtp.strato.de`, Port 465. Das Passwort liegt nur als Cloudflare-Secret vor.
- Spamschutz: verstecktes Feld (Honeypot) und Cloudflare Turnstile im unsichtbaren Modus. **❓ Frage 3:** Turnstile ja oder zunächst nur Honeypot? Turnstile hält Bots zuverlässiger ab, braucht aber einen eigenen Absatz im Datenschutz.
- Keine Datenbank, keine Speicherung. Was nicht zugestellt wird, ist weg (der Interessent sieht die Fehlermeldung).
- Barrierefreiheit: echte Formularelemente (`fieldset`, `legend`, Radio-Buttons und Checkboxen als Karten gestaltet), Fokus springt beim Schrittwechsel auf die Überschrift, Fehlermeldungen am Feld.
- Datenschutz: neuer Abschnitt „Anfrage-Assistent“ (Daten, Zweck, Rechtsgrundlage, Speicherdauer wie bei E-Mail, Verarbeitung durch Cloudflare und STRATO). Impressum nennt den Assistenten als zweiten Kontaktweg.

## 8. Klickbare Vorschau

Eine Vorschau im Seitendesign (ohne echten Versand) zeigt den Ablauf. Sie liegt außerhalb des Repositorys. Die Umsetzung in WEB-E04-T02 übernimmt Aufbau und Texte, sobald das Konzept freigegeben ist.
