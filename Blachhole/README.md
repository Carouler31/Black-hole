
# Black Hole WOW (Interview Demo)

**Une petite simu visuelle de trou noir** — stylisée mais impressionnante, faite pour un pitch d’entretien.
- Disque d’accrétion animé (effet Doppler stylisé)
- Rayons/photons courbés et avalés s’ils passent trop près
- ~150 lignes Python, propre et documenté

## Aperçu
![preview](preview.png)

## Installation
```bash
python3 -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Lancer l’animation
```bash
python3 blackhole_wow.py
```

## Exporter un GIF (optionnel)
Ouvre `blackhole_wow.py` et **décommente** le bloc `Save a GIF (optional)` en bas (nécessite Pillow).

## Licence
MIT
