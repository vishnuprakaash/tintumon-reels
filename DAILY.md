# Daily reel run (Vishnu, 2027-01-01: every evening from about 7 PM IST)
**Rule: a reel is never delivered alone. Every daily reel comes with its cover image and its caption.**
Nothing is posted to Instagram. Posting starts only when Vishnu says so.

1. **Start clean.** Update from `main`. Read `/mnt/project-files/tintumon-project-context.md`, `CONTENT_CHECK.md`, `reels/joke-log.md` and Vishnu's latest feedback in the project. If today's reel already exists, finish or deliver that one; never make a second.
   `pip install -q playwright numpy soundfile scipy pillow; mkdir -p /tmp/reel` (Chromium and ffmpeg are already there; don't install a browser).
2. **Script.** New folder `reels/<next number>-<short-name>/`. Put 3+ fresh scripts in `candidates.json` (joke patterns: `/mnt/project-files/research/joke-findings.md`). At most 10 lines, 30 to 60 s. Start from `reels/idea-bank.md`. Run "Check content" and use the best one that passes both Gemini and your own reading of `CONTENT_CHECK.md`.
   **If nothing passes after two rounds of fixes, make no reel: tell Vishnu, with the best score and what it missed.**
   Use only characters already drawn in `engine/rig.py`. Kunjappi's friend stays out until Vishnu has approved a name and look. Never use the names Tintumon or Dundumol.
3. **Voices.** `voices.json`, then "Record Gemini voices", then `engine/prep_voices.py <id>`. Free limit: 3 a minute, 10 a day per model, reset about 1:30 PM IST. Never use `gemini-3.8-flash-tts`; Pottum Podiyum's daily reel needs it. Get the lines right first, because retakes use up the limit.
   Before recording, audit the script (`CONTENT_CHECK.md` part 5). After it, run `engine/check_speech.py <id>` for the transcript and speaker check.
4. **Video.** (things held in the hand: `rig.PROPS`, see `reels/003-half/`) Write `scene.py` and `mix.py` (model: `reels/002-otp/`). Check stills with `scene.py t1,t2,...`, covering every shot, for anything abnormal: hands, faces, floating things, sizes, captions, logic. Fix only the faulty part. Then render all frames, run `mix.py`, and join:
   `ffmpeg -y -framerate 30 -i /tmp/reel/f/%05d.jpg -i /tmp/reel/mix.wav -c:v libx264 -profile:v high -level 4.1 -pix_fmt yuv420p -b:v 3500k -maxrate 6000k -bufsize 8000k -g 60 -keyint_min 60 -sc_threshold 0 -c:a aac -b:a 128k -ar 48000 -ac 2 -shortest -movflags +faststart <reel>.mp4`
5. **Cover (required).** `cover.py` makes `cover.png`, 1080x1920: same characters, Kunjappi on it, a curiosity hook in big Malayalam text, face and text inside the centre grid crop. Use a different layout and colour from the last covers. Look at it.
6. **Caption (required).** `caption.txt`: a hook line that doesn't give away the punchline, a question people want to answer, then about 5 hashtags including #kunjappi. Natural Malayalam, no "like/share" ask.
7. **Save.** Copy the mp4, `cover.png` and `caption.txt` to `/mnt/project-files/reels/<id>/`. Add the joke to `reels/joke-log.md` here and in the project files. Commit (not the mp4) and merge to `main`.
8. **Deliver** in one message: the reel and cover attached, the caption in its own code box, one line on the joke, its check score, and anything Vishnu should look at. If a step fails (often the voice limit), say what failed and deliver what is ready; never pay for anything and never send an incomplete reel as finished.
