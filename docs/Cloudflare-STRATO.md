# Website auf Cloudflare veröffentlichen, Domain bei STRATO behalten

Ziel: **appstadl.de** ist die Hauptadresse. `www.appstadl.de` und **appstadl.com** leiten dorthin weiter.
Die Website läuft als **Cloudflare Worker** und liefert die Dateien aus diesem Repository aus (Konfiguration: `wrangler.jsonc`, nicht veröffentlichte Dateien: `.assetsignore`).
Die Domains bleiben bei STRATO registriert. Nur die **DNS-Verwaltung** zieht zu Cloudflare um. Das ist nötig, weil Cloudflare die Hauptdomain ohne `www` nur bedienen kann, wenn es das DNS verwaltet ([Cloudflare Docs](https://developers.cloudflare.com/pages/platform/custom-domains/), [Workers Builds](https://developers.cloudflare.com/workers/ci-cd/builds/)). STRATO erlaubt auf der Hauptdomain keinen CNAME-Eintrag ([STRATO-FAQ](https://www.strato.de/faq/article/539/Kann-ich-bei-STRATO-meine-DNS-Eintr%C3%A4ge-auch-selbst-verwalten.html)).

> **E-Mail:** Die Postfächer bleiben bei STRATO. Damit sie weiter funktionieren, müssen die Mail-Einträge (MX, SPF und gegebenenfalls weitere) **vor** der Nameserver-Umstellung in Cloudflare stehen. Schritt 2 sorgt dafür.

Alle Schritte führt Anton selbst im Cloudflare-Dashboard und im STRATO-Kundenlogin aus. Keine Zugangsdaten an Claude oder in den Chat geben.

Diese Schritte gehören zum Livegang (Ticket WEB-E02-T07). Erst nach Antons Freigabe ausführen: Ab Schritt 4 ist die Seite öffentlich erreichbar.

---

## Reihenfolge

1. Aktuelle DNS-Einträge bei STRATO notieren.
2. appstadl.de in Cloudflare hinzufügen und Einträge prüfen.
3. Nameserver bei STRATO auf Cloudflare umstellen.
4. Worker mit dem Repository verbinden.
5. Domains am Worker eintragen, `www` weiterleiten.
6. appstadl.com weiterleiten.
7. Prüfen.

---

## Schritt 1: Aktuelle Einträge bei STRATO notieren

STRATO-Login → **Domains** → **Domainverwaltung** → bei `appstadl.de` das Zahnrad → **DNS**.
Notieren oder als Screenshot sichern: **MX-Record**, **TXT-Record** (vor allem SPF, beginnt mit `v=spf1`) und, falls vorhanden, **CNAME**-Einträge von Subdomains wie `autoconfig` oder `autodiscover`.
Dasselbe für `appstadl.com`, falls dort Postfächer oder Aliasse genutzt werden.

## Schritt 2: appstadl.de in Cloudflare hinzufügen

1. Cloudflare-Dashboard → **Domain hinzufügen** (Add a domain) → `appstadl.de` → Tarif **Free**.
2. Cloudflare liest die vorhandenen DNS-Einträge automatisch ein.
3. Mit den Notizen aus Schritt 1 vergleichen. Fehlt ein MX-, SPF- oder Mail-Eintrag, von Hand ergänzen.
4. Mail-Einträge (MX, und CNAMEs wie `autoconfig`) müssen auf **„Nur DNS“** (graue Wolke) stehen, nicht „Proxied“.
5. Alte Einträge für die Website selbst (A/AAAA von `appstadl.de` und `www`, die auf STRATO-Parkseiten zeigen) können gelöscht werden. Die Domains am Worker legt Cloudflare in Schritt 5 selbst an.
6. Cloudflare zeigt am Ende **zwei Nameserver** an (Namen wie `xxx.ns.cloudflare.com`). Notieren.

## Schritt 3: Nameserver bei STRATO umstellen

STRATO → Domainverwaltung → `appstadl.de` → **DNS** → **NS-Record** → „eigene Nameserver“ → die beiden Cloudflare-Nameserver eintragen.

Hinweis von STRATO: Eigene Nameserver lassen sich nicht setzen, solange bei STRATO ein eigener MX-, A- oder SPF-Eintrag gesetzt ist. Dann diese Einträge bei STRATO zuerst auf Standard zurücksetzen (sie stehen ja schon in Cloudflare). Auch eine aktive Zwei-Faktor-Sperre („Domain Guard“) kann die Änderung verhindern.

Die Umstellung dauert meist wenige Stunden, im Einzelfall bis zu 48 Stunden. Cloudflare meldet per E-Mail, sobald die Domain aktiv ist. In dieser Zeit funktioniert E-Mail weiter, weil die Mail-Einträge auf beiden Seiten gleich sind.

## Schritt 4: Worker mit dem Repository verbinden

1. Cloudflare → **Workers & Pages** → **Create application** → **GitHub** → mit GitHub anmelden und das Repository `appstadl-website` auswählen.
2. Produktions-Branch: `main`. Build-Befehl: leer lassen (es gibt keinen Build-Schritt). Deploy-Befehl: `npx wrangler deploy` (Vorgabe).
3. **Save and Deploy**. Danach ist die Seite unter einer Adresse `appstadl-website.<konto>.workers.dev` erreichbar.

Ab jetzt wird jeder Merge in `main` automatisch veröffentlicht. Für andere Branches erstellt Cloudflare **Vorschauen** (Bereich „Previews“ des Workers). So lässt sich ein PR vor dem Merge durchklicken.

## Schritt 5: Domains am Worker eintragen

Worker `appstadl-website` → **Settings** → **Domains & Routes** → **Add** → **Custom domain**:
- `appstadl.de`
- `www.appstadl.de`

Cloudflare legt die DNS-Einträge an und stellt die HTTPS-Zertifikate kostenlos aus.

Damit `www` auf die Hauptadresse umleitet: Domain `appstadl.de` → **Rules** → **Redirect Rules** → Vorlage „Redirect from WWW to root“ (Ziel `https://appstadl.de`, Status 301, Pfad und Parameter beibehalten).
Außerdem unter **SSL/TLS** → **Edge Certificates** „Always Use HTTPS“ einschalten.

## Schritt 6: appstadl.com weiterleiten

1. `appstadl.com` wie in Schritt 2 in Cloudflare hinzufügen (Free), Mail-Einträge übernehmen.
2. Nameserver bei STRATO wie in Schritt 3 umstellen.
3. Für `appstadl.com` und `www.appstadl.com` je einen DNS-Eintrag anlegen, der über Cloudflare läuft (orange Wolke). Üblich ist ein `A`-Eintrag auf `192.0.2.1` (Platzhalteradresse, die nie direkt aufgerufen wird).
4. **Rules** → **Redirect Rules**: alle Anfragen an `appstadl.com` und `www.appstadl.com` mit 301 auf `https://appstadl.de` und denselben Pfad umleiten.

## Schritt 7: Prüfen

- `https://appstadl.de` zeigt die Seite mit Schloss-Symbol
- `https://www.appstadl.de` → leitet auf `https://appstadl.de`
- `http://appstadl.de` → leitet auf `https://`
- `appstadl.com` → leitet auf `https://appstadl.de`
- Eine nicht vorhandene Adresse (z. B. `/test`) zeigt die eigene Fehlerseite
- `https://appstadl.de/AGENTS.md` liefert 404 (interne Dateien werden nicht veröffentlicht)
- **Test-Mail an info@appstadl.de und von dort nach außen** funktioniert

Menünamen im Cloudflare-Dashboard ändern sich gelegentlich. Wenn ein Punkt anders heißt, in der [Cloudflare-Dokumentation](https://developers.cloudflare.com/workers/configuration/routing/custom-domains/) nachsehen.
