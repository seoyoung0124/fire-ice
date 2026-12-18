# VOICE OF WIND

A single-song rhythm game built around the supplied **Voice Of Wind** track.

## Run locally

```bash
pip install -r requirements.txt
streamlit run main.py
```

## Audio file

The app automatically loads `assets/Voice Of Wind.mp3` when that file exists in the repository. If it is not present, upload the MP3 through the in-app uploader when the game opens.

## Gameplay

- Press **Play**, then tap/click or press **Space** as the planets reach the next tile.
- The map contains one fixed route aligned to the analyzed beat timestamps of the song.
- The route's turns are placed around stronger musical accents.
- Early valid inputs use a short position tween so the moving planet settles onto the tile instead of snapping.
