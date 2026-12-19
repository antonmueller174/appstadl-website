# appstadl – Firmenwebseite

Statische Webseite für **appstadl** (appstadl.de). HTML und CSS mit einem kleinen Skript, auch ohne JavaScript nutzbar. Kein Build-Schritt, keine externen Schriften oder Tracker.

Ausgeliefert als **Cloudflare Worker** mit statischen Dateien (`wrangler.jsonc`). Jeder Merge in `main` wird nach der Einrichtung automatisch veröffentlicht; für andere Branches erstellt Cloudflare Vorschauen. Welche Dateien nicht veröffentlicht werden (Doku, Werkzeuge, Repository-Dateien), steht in `.assetsignore`. Einrichtung: `docs/Cloudflare-STRATO.md`.

## Aufbau

| Datei | Inhalt |
|---|---|
| `index.html` | Startseite mit Software-Vorschau, interaktiver Vorher/Nachher-Darstellung, Leistungen, Beispielen, Ablauf, Über mich |
| `leistungen.html` | Fünf Leistungsbereiche (Anker `#software`, `#automatisierung`, `#ki`, `#systeme`, `#betreuung`) und Preise & Ablauf (`#preise`) |
| `beispiele.html` | Anwendungsbeispiele (Anker `#auftraege`, `#material`, `#einsatz`, `#werkstatt`, `#makler`) |
| `ueber-mich.html` | Person und Arbeitsweise (ohne Foto, mit Monogramm) |
| `kontakt.html` | Kontaktdaten (kein Formular) |
| `impressum.html`, `datenschutz.html` | Rechtstexte (noch mit Checklisten, keine Rechtsberatung) |
| `404.html` | Fehlerseite (nutzt absolute Pfade `/…`) |
| `assets/css/style.css` | Gestaltung nach Corporate Design |
| `assets/js/main.js` | Reiter der Vorher/Nachher-Darstellung und dezente Einblendungen; Seite funktioniert auch ohne |
| `assets/fonts/` | Space Grotesk und Inter, selbst gehostet (SIL Open Font License) |
| `wrangler.jsonc`, `.assetsignore` | Cloudflare-Konfiguration und Liste der nicht veröffentlichten Dateien |
| `docs/Cloudflare-STRATO.md` | Anleitung: Cloudflare einrichten, DNS von STRATO umziehen, E-Mail erhalten |

## Corporate Design

Nachtblau `#102631` · Petrol `#086B73` · Warmweiß `#F6F5EF` · Weiß · Limette `#CDF56B` (nur als Fläche mit dunkler Schrift oder als Schrift auf Nachtblau/Petrol). Überschriften Space Grotesk, Fließtext Inter. Inhaltsbreite 1.280 px.

Kopf- und Fußzeile stehen in jeder HTML-Datei. Bei Änderungen an Navigation oder Footer alle Seiten anpassen.

## Lokal ansehen

`index.html` im Browser öffnen genügt. Oder: `python3 -m http.server` im Ordner starten und `http://localhost:8000` aufrufen. Wie bei Cloudflare (Fehlerseite, Adressen ohne `.html`): `npx wrangler dev`.

## Platzhalter

Alle Annahmen sind als `<mark class="annahme">` gelb markiert. Suchen mit: `grep -n 'class="annahme"' *.html`

## Checkliste vor dem Livegang

- [ ] Alle `annahme`-Markierungen ersetzt
- [ ] Impressum vollständig, Checkliste auf der Seite entfernt
- [ ] Datenschutzerklärung fertig, Checkliste entfernt
- [ ] Entwurfs-Banner (`draft-banner`) in allen Seiten entfernt
- [ ] `<meta name="robots" content="noindex, nofollow">` in allen Seiten entfernt
- [ ] `robots.txt` und `sitemap.xml` ergänzen
- [ ] Cloudflare eingerichtet, DNS umgestellt, HTTPS aktiv, E-Mail getestet (siehe `docs/Cloudflare-STRATO.md`)
- [ ] Mobil und am Desktop durchgeklickt
