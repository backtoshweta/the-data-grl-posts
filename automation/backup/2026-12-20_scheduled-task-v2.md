# Backup: scheduled task before the Dec 2026 rebuild

- Name: The Data Girl: 3 Instagram Reels a day
- ID: trig_013oCb55JP65U4Ky8bhytvKS
- Schedule: CRON_TZ=America/Chicago 40 7,11,18 * * *  (7:40 AM, 11:40 AM, 6:40 PM Central)
- Created 2026-12-09; prompt v2 (Reels with generated music + cover) set 2026-12-09 ~11:58 CT
- Output: 33 Reels, Dec 9 to Dec 20 2026 (see log/posted.md)

## What it did (v2)
1. Picked slot by time: morning = AI/data news (Pillars 1/4), lunch = tips/tools (2/3), evening = healthcare or career (4/5).
2. Cloned this repo, read log/posted.md to avoid repeats; least-used pillar first.
3. Researched with WebSearch; every fact from a source read in the run.
4. Built 5-7 slides with tools/brand.py (dark teal template), a cover with tools/cover.py.
5. tools/make_reel.py: slides -> 1080x1920 slideshow (6.5 s per slide, 1.5 s static cover first) + generated music (tools/music.py).
6. Uploaded to reels/<date>-<slot>-<slug>/, published via Zapier raw Graph API (container -> poll -> media_publish), logged permalink.

## Why it is being replaced
Audit 2026-12-20: avg 0.4 likes per automated Reel vs 2.9 before; 23/33 zero likes; one template; static first second; topic sprawl; no human presence.
