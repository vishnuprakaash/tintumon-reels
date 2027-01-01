# Acted Kunjappi comedy reels
Daily run: follow `DAILY.md`. Every reel comes with a cover image and a caption.
1. Write 3+ scripts in `reels/<id>/candidates.json`, run the "Check content" workflow, make the best one that passes `CONTENT_CHECK.md`.
2. Put its lines in `voices.json`, run "Record Gemini voices" (free: 3 a minute, 10 a day), then `engine/prep_voices.py <id>`.
3. `scene.py` draws the frames, `mix.py` the sound, `cover.py` the cover; ffmpeg joins them (H.264 4.1, 2 s keyframes, 128k stereo AAC).
The name on screen is set once, in `engine/brand.py`.
