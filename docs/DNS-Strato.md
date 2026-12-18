# Domain bei STRATO auf GitHub Pages umstellen

Ziel: **appstadl.de** ist die Hauptadresse. `www.appstadl.de` und **appstadl.com** leiten dorthin weiter.
Warum `.de` als Hauptdomain: Zielgruppe sind Betriebe in Deutschland, `.de` wirkt dort vertrauter. Die `.com` sichert den Namen ab.

> Die E-Mail-Postfächer bei STRATO bleiben unberührt, solange die **MX-Einträge** nicht verändert werden. Nur A-, AAAA- und CNAME-Einträge anfassen.

Keine Zugangsdaten an Claude oder in den Chat geben. Alle Schritte im STRATO-Kundenlogin bzw. in GitHub selbst durchführen.

---

## Reihenfolge

1. Repository ist öffentlich, GitHub Pages ist aktiviert (Branch `main`, Ordner `/`).
2. Domain in GitHub verifizieren (Schutz vor Übernahme durch Fremde).
3. DNS bei STRATO für appstadl.de setzen.
4. In GitHub „Enforce HTTPS“ einschalten.
5. appstadl.com weiterleiten.

---

## Schritt 2: Domain in GitHub verifizieren

1. GitHub → Profilbild → **Settings** → **Pages** (in den Konto-Einstellungen, nicht im Repository).
2. **Add a domain** → `appstadl.de` eingeben.
3. GitHub zeigt einen TXT-Eintrag an, etwa `_github-pages-challenge-antonmueller174` mit einem Code.
4. Diesen TXT-Eintrag bei STRATO anlegen (siehe unten, „TXT-Record“ der Subdomain bzw. Domain, so wie GitHub ihn anzeigt).
5. In GitHub auf **Verify** klicken (kann einige Minuten bis Stunden dauern).

## Schritt 3: DNS für appstadl.de bei STRATO

STRATO-Login → **Domains** → **Domainverwaltung** → bei `appstadl.de` das Zahnrad → **DNS**.

**A-Record** (für `appstadl.de` selbst) → „andere IP-Adresse“, alle vier eintragen:

```
185.199.108.153
185.199.109.153
185.199.110.153
185.199.111.153
```

**AAAA-Record** (IPv6) → „andere IP-Adresse“, alle vier eintragen:

```
2606:50c0:8000::153
2606:50c0:8001::153
2606:50c0:8002::153
2606:50c0:8003::153
```

Wichtig: Wenn dort noch STRATO-Standard-IPv6-Adressen stehen, ersetzen. Sonst landen manche Besucher auf einer STRATO-Parkseite.

**www-Subdomain:** Unter „Subdomains“ `www.appstadl.de` anlegen (falls nicht vorhanden) → DNS → **CNAME-Record**:

```
antonmueller174.github.io
```

GitHub leitet `www.appstadl.de` dann automatisch auf `appstadl.de` um.

**Nicht ändern:** MX-Record, SPF-/TXT-Einträge für E-Mail.

Die Umstellung braucht in der Regel einige Minuten bis wenige Stunden, im Einzelfall bis zu 48 Stunden.

## Schritt 4: HTTPS

Repository → **Settings** → **Pages**:
- Custom domain: `appstadl.de` (ist über die Datei `CNAME` bereits gesetzt)
- Sobald der DNS-Check grün ist: Haken bei **Enforce HTTPS**. GitHub stellt das Zertifikat (Let’s Encrypt) kostenlos aus. Bei STRATO muss dafür kein SSL gebucht werden.

## Schritt 5: appstadl.com weiterleiten

GitHub Pages kann pro Repository nur **eine** Domain bedienen. Für die `.com` gibt es zwei Wege:

**Weg A – Weiterleitung bei STRATO (einfach, zuerst probieren)**
STRATO → Domainverwaltung → `appstadl.com` → **Weiterleitung** → Ziel `https://appstadl.de`, Art „permanent (301)“. Für `www.appstadl.com` ebenso.
Danach testen: `http://appstadl.com` **und** `https://appstadl.com` im Browser aufrufen.
Unsicher ist, ob die STRATO-Weiterleitung über `https://` ohne Zertifikatswarnung funktioniert, solange bei STRATO für die `.com` kein SSL aktiv ist. Wenn eine Warnung kommt: entweder SSL bei STRATO für die `.com` aktivieren (falls im Paket enthalten) oder Weg B.

**Weg B – zweites Mini-Repository bei GitHub**
Ein Repository `appstadl-com-weiterleitung` mit nur einer `index.html`, die auf `https://appstadl.de` weiterleitet, Custom Domain `appstadl.com`, DNS wie in Schritt 3 (nur für die `.com`). Vorteil: kostenloses HTTPS auch für die `.com`. Kann Claude vorbereiten.

---

## Prüfen

- `https://appstadl.de` zeigt die Seite mit Schloss-Symbol
- `https://www.appstadl.de` → leitet auf `https://appstadl.de`
- `http://appstadl.de` → leitet auf `https://`
- `appstadl.com` → leitet auf `https://appstadl.de`
- Eine Test-Mail an und von der STRATO-Adresse funktioniert weiterhin

Quelle der IP-Adressen: [GitHub Docs – Managing a custom domain](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site). Vor dem Eintragen dort kurz gegenprüfen, falls GitHub die Adressen ändert.
