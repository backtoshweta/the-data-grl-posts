# Reel studio (3D motion + scored audio)
- `page.html`, `core.js`, `reels/*.js`: three.js scenes plus a kinetic-text overlay, rendered headless at 1080x1920.
- `render.py <reel> [stills t1,t2|video]`: renders frames and encodes video to H.264.
- `cover.py`: makes the Reel cover from a 3D frame plus a title.
- `sound/build.py <reel> [--voice vo.wav]`: original score synced to the timeline, plus SFX, mastered to -14 LUFS and attached with -c:v copy.
Setup: `npm i three@0.170`, then serve this folder on port 8765.
