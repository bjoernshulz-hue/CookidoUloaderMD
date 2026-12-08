# Anleitung: HelloFresh-Karten nach Cookidoo übertragen

So lief die Übertragung der 45 Karten, damit sie sich wiederholen lässt. Gedacht als Briefing für Claude (Claude Code Desktop mit Browser-Pane), die Schritte stehen aber auch für dich lesbar da.

## 0. Voraussetzungen

- Fotos der Kartenvorderseiten, mehrere Karten pro Foto (hier 3×3 pro Foto, Querformat). Gut ausgeleuchtet, Karten nicht überlappend.
- Claude Code Desktop mit dem eingebauten Browser-Pane. Du meldest dich selbst bei cookidoo.de an. Zugangsdaten gibt Claude nie ein.
- Dein Gerät ist ein TM7, also immer `tools: ["TM7"]`.
- Bei Cloudflare-Blockade bei der Anmeldung: Cookies und Websitedaten für cookidoo.de im Browser löschen, ggf. VPN/Werbeblocker aus, Inkognito oder anderes Netz probieren.
- Claude in Chrome wird für den Bild-Upload nicht gebraucht, der Browser-Pane reicht (siehe Schritt 6).

## 1. Liste der Gerichte

1. Claude liest die Namen von allen Fotos und legt `rezepte.csv` an: `Nr, Name, HelloFresh-Link, Status, Notiz`.
2. Jedes Gericht nur einmal eintragen, auch bei doppelt fotografierten Karten. In der Notiz Foto und Position merken (z. B. `IMG_0533 Z1S2` = Foto, Zeile 1, Spalte 2). Das braucht man später für den Bildzuschnitt.
3. Liste zeigen und bestätigen lassen, bevor es weitergeht. Unleserliches markieren.

## 2. HelloFresh-Rezepte finden

- Kandidaten-Links über die Suche sammeln, dann die Seite mit `curl` holen. Ein normaler Browser-User-Agent ist nötig:

  ```bash
  curl -sS -L -m 40 -A "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15" \
    https://www.hellofresh.de/recipes/<slug>
  ```

- Die Daten stehen in `<script id="__NEXT_DATA__">` unter `props.pageProps.ssrPayload.recipe`: `name`, `headline`, `totalTime` (ISO), `nutrition`, `ingredients`, `yields[]` (Mengen je Personenzahl) und `steps[].instructionsMarkdown`.
- Bei mehreren ähnlichen Treffern den nehmen, der zu Titel, Untertitel und kcal auf der Karte passt. Abweichungen in die Notiz.
- Stolpersteine, die aufgetreten sind:
  - Schritttexte enthalten „300 ml [450 ml | 600 ml]“ für 2|3|4 Portionen. Für 2 Personen den ersten Wert nehmen.
  - Manche Seiten sind schon Thermomix-Fassungen (Mixtopf/Varoma im Text), manche haben HTML-Tags in den Schritten.
  - Manche Seiten sind falsch befüllt (Schritte eines anderen Gerichts, unplausible Mengen). Dann Schritte selbst aus der Zutatenliste schreiben und es in der Notiz festhalten.
  - Fehlende Zeit auf der Seite: Zeit von der Karte nehmen.

## 3. Rezepte in Cookidoo anlegen (per API statt Handeingabe)

Der Linkimport scheitert, die Handeingabe im Editor ist langsam und fehleranfällig. Schneller und sauberer geht es über die interne API aus dem eingeloggten Cookidoo-Tab (z. B. über `javascript_tool` im Browser-Pane). Header immer: `Accept: application/json`, `Content-Type: application/json`, `X-Requested-With: xmlhttprequest`.

1. Duplikate prüfen: Die Seite `/created-recipes/de-DE` enthält die Rezept-IDs, per `GET /created-recipes/de-DE/<id>` die Namen lesen. Vorhandene überspringen, fremde Rezepte nie ändern oder löschen.
2. Anlegen: `POST /created-recipes/de-DE` mit `{"recipeName":"…"}` liefert die `recipeId`.
3. Füllen: `PATCH /created-recipes/de-DE/<id>` mit dem vollständigen Inhalt:

   ```json
   {
     "totalTime": 2100,
     "prepTime": 0,
     "yield": {"value": 2, "unitText": "portion"},
     "hints": "Aus HelloFresh übernommen. Thermomix-Einstellungen sind noch nicht ausprobiert. <HelloFresh-Link>",
     "tools": ["TM7"],
     "ingredients": [{"type": "INGREDIENT", "text": "250 g Hähnchenbrustfilet"}],
     "instructions": [{"type": "STEP", "text": "…", "annotations": []}]
   }
   ```

   Ein PATCH nur mit `hints` wird abgelehnt (Schema). Eine reine Bild- oder Namensänderung dagegen geht einzeln.
4. Die Antwort enthält den gespeicherten Inhalt. Anzahl Zutaten, Schritte und Thermomix-Chips mit dem Gesendeten vergleichen.

### Thermomix-Einstellungen als Chips (annotations)

Ein Chip ist eine Annotation vom Typ `TTS` am Schritttext:

```json
{"type": "TTS",
 "data": {"speed": "1", "time": 300, "temperature": {"value": "100", "unit": "C"}, "direction": "CCW"},
 "position": {"offset": 41, "length": 33}}
```

- `time` in Sekunden, `speed` als Text (`"0.5"`, `"1"`, `"3.5"`, …), Linkslauf = `"direction": "CCW"`, Varoma = `"temperature": {"value": "varoma"}` (ohne `unit`). Ohne Temperatur gibt es kein `temperature`.
- Im Text steht der Chip so: `5 Min./100°C/Linkslauf/Stufe 1` (Varoma: `18 Min./Varoma/Stufe 1`). `offset`/`length` müssen exakt auf diesen Text zeigen.
- Den Schritttext nach dem Berechnen der Offsets nie mehr ändern, sonst verrutschen die Chips (so passiert bei einem Rezept). Textersetzungen vorher machen.
- Ungültige Werte geben HTTP 400, unbekannte Felder werden verworfen.
- Prüfen: `GET` liefert keine Annotationen. In der HTML-Ansicht (`Accept: text/html`) stehen die Chips als `<nobr class="recipe-content__accent">…</nobr>`. Dort Anzahl und Text kontrollieren.

### Umstellung auf den Thermomix

Richtwerte, alle ungetestet (das steht auch im Tipp-Text jedes Rezepts):

| Was | Einstellung |
| --- | --- |
| Zwiebel/Knoblauch zerkleinern | 3 Sek./Stufe 5 |
| Gemüse grob hacken | 3–5 Sek./Stufe 4 |
| Andünsten | 3 Min./120 °C/Stufe 1 |
| Soßen köcheln | Zeit wie Original, 100 °C, Linkslauf, Stufe 1 |
| Alles, was nicht zerfallen soll | Linkslauf, Stufe 1 |
| Reis/Kartoffeln | Gareinsatz oder Varoma, Zeit wie Original plus einige Minuten (Reis: 1200 g Wasser, 17–20 Min./Varoma) |
| Hackfleisch/Hähnchen im Mixtopf anbraten | 120 °C, Linkslauf, Stufe 1, Gareinsatz als Spritzschutz |

- Scharfes Anbraten, Ofen, Grill, Panieren und Frittieren bleiben Pfannen- oder Ofenschritte. Der Schritt beginnt dann mit „Außerhalb des Thermomix:“.
- Eignet sich ein Gericht kaum, trotzdem anlegen und in der Notiz „kaum Thermomix-Schritte“ vermerken.
- Wasser, das HelloFresh unter „Vorrat“ listet, als eigene Zutat mit Gramm eintragen, wenn der Mixtopf es braucht (z. B. „1200 g Wasser (zum Dampfgaren)“). Ist eine Wassermenge in der Zutatenliste, aber im Schritt eine andere, ist die Liste zu korrigieren.
- Kleinigkeiten, die auffielen: „Reverse“ heißt in Cookidoo „Linkslauf“, „Guten Appetit!“ am Ende weglassen.

### Arbeitsweise

- In Blöcken von etwa 10 Rezepten. Nach jedem Block kurz melden: wie viele fertig, übersprungen, Probleme.
- Nach jedem Block `rezepte.csv` aktualisieren (Status, Notiz) und die Cookidoo-IDs in `cookidoo-ids.csv` (`Nr, Name, Cookidoo-ID, Cookidoo-URL`) festhalten.
- Praktisch bei vielen Rezepten: Text und Chips zuerst in einem Skript (Python) erzeugen, die Daten dann in den Cookidoo-Tab bringen und dort per `POST`/`PATCH` abschicken. Die Seite blockiert `fetch` auf `localhost` (CSP), Bilder von `127.0.0.1` lädt sie aber. Der Trick: Die JSON-Daten als PNG kodieren (3 Bytes pro Pixel, 4-Byte-Länge vorne), über einen kleinen lokalen Server ausliefern, in der Seite per `<img crossOrigin>` und Canvas wieder dekodieren. So muss nichts durch die Unterhaltung getippt werden. Den Server am Ende beenden.

## 4. Titel mit Präfix

Cookidoo kann Kreationen weder filtern noch gruppieren. Deshalb beginnen alle Titel mit „HF “ (z. B. „HF Pasta nach Carbonara Art“). Das geht nachträglich per `PATCH /created-recipes/de-DE/<id>` mit `{"name": "HF …"}`. Besser gleich beim Anlegen so benennen.

## 5. Bilder zuschneiden

- Aus den Originalfotos pro Karte nur das Gerichtsfoto ausschneiden (Rand etwas einrücken, damit keine Kartenkante oder Tisch auftaucht). Die Position steht in der Notiz.
- Mit `sips` (macOS, kein Python-Paket nötig). Koordinaten vom verkleinerten Lesefoto auf das Original hochrechnen:

  ```bash
  sips -c <Höhe> <Breite> --cropOffset <y> <x> original.jpeg --out tmp.jpg
  sips -Z 1000 -s format jpeg -s formatOptions 80 tmp.jpg --out bilder/NN-name.jpg
  ```

- Ergebnis: etwa 1000 px breit, 200–300 kB. Zur Kontrolle eine Übersichtsseite (Kontaktbogen) mit allen Zuschnitten bauen und ansehen.
- Dateinamen `NN-name.jpg` mit der Nr aus `rezepte.csv`.

## 6. Bilder hochladen (ohne Dateidialog)

Das Upload-Widget in Cookidoo ist ein Iframe von Cloudinary und braucht einen echten Dateidialog. Das geht auch ohne, direkt über die API aus dem angemeldeten Tab:

1. Signatur holen: `POST /created-recipes/de-DE/image/signature` mit `{"timestamp": <Unix-Sekunden>, "source": "uw"}` liefert `{"signature": "…"}`. Es gibt ein Rate-Limit (HTTP 429 mit `retry-after`, nach wenigen Anfragen). Abwarten und dann weitermachen, ca. alle paar Sekunden eine Anfrage.
2. Hochladen: `POST https://api-eu.cloudinary.com/v1_1/vorwerk-users-gc/image/upload` als FormData mit `file`, `api_key=993585863591145`, `timestamp`, `source=uw`, `signature`, `upload_preset=prod-customer-recipe-signed`. Antwort enthält `public_id` und `format`.
3. Zuweisen: `PATCH /created-recipes/de-DE/<id>` mit `{"image": "<public_id>.<format>", "isImageOwnedByUser": false}`. Der Eigentümer-Haken (`true`) wird nur bei veröffentlichten Rezepten abgefragt, hier sind alle privat.
4. Die Bilddatei kommt wie in Schritt 3 beschrieben als PNG-kodierte Bytes in den Tab (die JPEG-Bytes unverändert, Magic Bytes `ff d8` prüfen).
5. Danach per `GET` kontrollieren, dass kein Rezept mehr das Platzhalterbild hat (`recipe_image_placeholder` in der Bild-URL).

Die Konstanten (api_key, Preset, Cloud-Name) stammen aus dem `<core-upload-modal>`-Element auf der Bearbeitungsseite. Falls Cookidoo etwas ändert, dort nachsehen.

## 7. Abschluss

- `rezepte.csv`: Status `fertig`, Notizen mit unsicheren Umsetzungen.
- Kurze Übersicht: wie viele angelegt, welche nicht gefunden (Status `Rückseite nötig`), bei welchen ist die Thermomix-Umsetzung unsicher.
- Zugriffe beenden: lokalen Hilfsserver stoppen, Zwischendateien löschen.
- Optional: dieselben HelloFresh-Links in Mealie über „Rezept importieren“ einlesen (braucht die Mealie-Adresse).
- Eine leere Rezeptliste in Cookidoo (falls zum Testen angelegt) selbst löschen. Cookidoo-Rezeptlisten können eigene Kreationen ohnehin nicht aufnehmen.

## Stolpersteine auf einen Blick

- Cloudflare blockt die Anmeldung: Websitedaten löschen, andere Verbindung probieren.
- Chips verrutscht: Text nach dem Berechnen der Offsets verändert.
- Speed-Wert ungültig: Satzzeichen hinter „Stufe 3,5.“ nicht mit einlesen.
- PATCH 400: Schema verletzt, z. B. nur `hints` gesendet oder ein ungültiger Enum-Wert.
- 429 bei Signatur: `retry-after` abwarten.
- Cookie-Banner auf Cookidoo (OneTrust) verdeckt die Seite im schmalen Browser-Pane: „Alle ablehnen“ wählen.
