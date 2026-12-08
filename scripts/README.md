# Skripte HelloFresh → Cookidoo

Alle Skripte laufen im Ordner `scripts/` (relative Pfade `pages/`, `serve/`). `rezepte.csv`, `cookidoo-ids.csv` und `bilder/` werden eine Ebene darüber erwartet (`BASE`). Ablauf und Hintergründe stehen in `Anleitung-HelloFresh-nach-Cookidoo.md`.

| Datei | Zweck |
| --- | --- |
| `cands.py`, `fetch.py`, `choose.py`, `chosen.json`, `pages/` | Kandidaten-Links dieses Durchlaufs, HelloFresh-Seiten per curl holen (`pages/<slug>.json`), passende Seite je Gericht wählen und Link in `rezepte.csv` schreiben. Beispielhaft, bei neuen Karten anpassen. |
| `show.py` | Zutaten (für 2 Personen) und bereinigte Schritte einer Nr ausgeben: `python3 -I show.py 22 23` |
| `gen.py` | Generator: baut Cookidoo-Payload (Zutaten, Schritte, TTS-Chips), `make(...)`, `auto_steps` für HelloFresh-Thermomix-Seiten, `emit(...)` schreibt `serve/<block>.json` und `.png` |
| `block1.py` … `block5.py` | Rezepte dieses Durchlaufs je Block (Beispiele für Schrittformulierung und `{5 Min./100°C/Linkslauf/Stufe 1}`-Marker). Für neue Karten eigene Blöcke nach demselben Muster schreiben. |
| `cors_server.py` | Lokaler Server (127.0.0.1:8777) für `serve/`; nach der Arbeit beenden (`pkill -f cors_server.py`) |
| `js/create-recipes.js` | Im Cookidoo-Tab: Block laden, Duplikate prüfen, anlegen und füllen |
| `upd.py` | `rezepte.csv` und `cookidoo-ids.csv` nach einem Block aktualisieren |
| `crop.py` | Gerichtsfotos aus den Kartenfotos zuschneiden (Boxen für dieses Fotoset, bei neuen Fotos neu festlegen); Quelle als Argument |
| `make_image_pngs.py`, `js/upload-images.js` | Bilder zu PNG-Datenträgern, dann Upload (Signatur → Cloudinary → Zuweisung) im Cookidoo-Tab |
| `js/rename-prefix.js` | Präfix „HF “ vor alle Titel setzen |

Typischer Ablauf pro Block (im Ordner `scripts/`):

```bash
python3 -I show.py 22 23 ...          # Daten ansehen, Block schreiben (blockN.py)
python3 -I blockN.py                  # erzeugt serve/blockN.json und .png
nohup python3 -I cors_server.py &     # lokaler Server
```

Dann im Cookidoo-Tab `js/create-recipes.js` ausführen und `await window.postBlock('blockN')` aufrufen, danach `upd.py` mit den zurückgegebenen IDs.
