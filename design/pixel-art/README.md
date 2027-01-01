# Pixel art

Ontwerp en bronnen van het thema "16-bit dorp". Alle cijfers en klantnamen in de beelden zijn voorbeelddata.

| Pad | Inhoud |
|---|---|
| `vier-stijlen-canvas/` | Het ontwerp van 2026-12-30: Command Center en Uren in Arcade, 1-bit desktop, 16-bit dorp en Nachtstad. `Main` is Arcade. De afbeeldingslinks (`/_blob/...`) werken alleen in het oorspronkelijke Claude-artifact; `bron/build.py` maakt versies met lokale afbeeldingen. |
| `schermen/` | Schermafbeeldingen van ontwerp en gebouwde app. `app-in-dorpstijl.png` toont Uren nog met de vervangen moestuin. |
| `bron/` | Python-scripts die alle beelden tekenen |

## Beelden opnieuw maken

```bash
pip install pillow numpy          # gemaakt met Pillow 13.0 en NumPy 2.5
cd design/pixel-art/bron
python3 wide.py       # dorp, gras, handschoen, kaders
python3 ring.py       # boksring en voortgangssprites
python3 schermen.py   # borden, crud, km, content, instellingen
python3 art.py        # sprites van de vier ontwerpstijlen, naar bron/art/
python3 build.py      # ontwerpschermen, naar bron/uit/ (niet in git)
```

De eerste drie schrijven naar `public/pixel/` en geven exact de bestanden die daar staan. `wide.py` maakt ook `kader-*`, `plant-*` en `veld-*`; die gebruikt de app niet als bestand en horen niet in git. De kaders staan als data-URI in `src/app/globals.css`.

Besluiten: `decisions/2026-12-30-pixelthema-16-bit-dorp.md`.
