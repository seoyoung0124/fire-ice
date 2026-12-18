# VOICE OF WIND

A single-song rhythm game built around the supplied **Voice Of Wind** track.

## Run locally

```bash
pip install -r requirements.txt
streamlit run main.py
```

## Add the soundtrack

Place the MP3 at `assets/Voice Of Wind.mp3` in this repository. The app loads it automatically from that path. The uploader remains as a fallback if the asset is missing.

## Map and rhythm

- One fixed map, synchronized to the analyzed beat timestamps of the song.
- Connected square tiles form continuous routes with loops, bends, and zigzag sections.
- Cyan `»` tiles split a beat into two half-beat steps for faster passages.
- Purple `Ⅱ` tiles span two beats for slower passages.
- Gold `↱` tiles mark direction changes.
- The moving planets and camera use smooth interpolation to avoid snapping between tiles.

## Controls

Press **Play**, then tap/click or press **Space** as the planets reach the next tile.
