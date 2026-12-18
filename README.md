# appstadl – Firmenwebseite

Statische Webseite für **appstadl** (appstadl.de). Reines HTML und CSS, kein Build-Schritt, kein JavaScript, keine externen Schriften oder Tracker.

Gehostet über **GitHub Pages** (Branch `main`, Ordner `/`). Ein Umzug auf normalen Webspace (z. B. STRATO) geht ohne Umbau: alle Dateien per SFTP in das Web-Verzeichnis kopieren. Die Dateien `CNAME` und `.nojekyll` sind GitHub-spezifisch und werden dort einfach ignoriert.

## Aufbau

| Datei | Inhalt |
|---|---|
| `index.html` | Startseite |
| `leistungen.html` | Leistungen, Zielgruppe, Preise |
| `ueber-mich.html` | Person, Arbeitsweise, Referenzen |
| `kontakt.html` | Kontaktdaten (kein Formular) |
| `impressum.html` | Impressum (Platzhalter mit Checkliste) |
| `datenschutz.html` | Datenschutzerklärung (Platzhalter mit Checkliste) |
| `404.html` | Fehlerseite (nutzt absolute Pfade `/…`) |
| `assets/css/style.css` | Gestaltung, inkl. Dunkelmodus |
| `assets/img/logo.svg`, `favicon.svg` | Logo (Entwurf) |
| `CNAME` | Custom Domain für GitHub Pages |
| `docs/DNS-Strato.md` | Anleitung DNS-Umstellung bei STRATO |

Kopf- und Fußzeile stehen in jeder HTML-Datei. Bei Änderungen an Navigation oder Footer alle Seiten anpassen.

## Lokal ansehen

`index.html` im Browser öffnen genügt. Oder: `python3 -m http.server` im Ordner starten und `http://localhost:8000` aufrufen.

## Platzhalter

Alle Annahmen sind als `<mark class="annahme">` gelb markiert. Suchen mit: `grep -n 'class="annahme"' *.html`

## Checkliste vor dem Livegang

- [ ] Alle `annahme`-Markierungen ersetzt
- [ ] Impressum vollständig, Checkliste auf der Seite entfernt
- [ ] Datenschutzerklärung fertig, Checkliste entfernt
- [ ] Entwurfs-Banner (`draft-banner`) in allen Seiten entfernt
- [ ] `<meta name="robots" content="noindex, nofollow">` in allen Seiten entfernt
- [ ] `robots.txt` und `sitemap.xml` ergänzen
- [ ] DNS umgestellt und „Enforce HTTPS“ aktiv (siehe `docs/DNS-Strato.md`)
- [ ] Mobil und am Desktop durchgeklickt
