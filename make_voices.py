"""One Gemini TTS call per line (free tier). Never uses gemini-3.8-flash-tts, which the daily Pottum Podiyum reel needs."""
import base64, io, json, os, re, sys, time
from pathlib import Path
import numpy as np, soundfile as sf
from google import genai
from google.genai import types
R = Path("reels") / Path(os.environ["REEL"]).name
OUT = R / "gemini"; OUT.mkdir(exist_ok=True)
req = json.load(open(R / "voices.json", encoding="utf-8"))
stretched = [j[0] for j in req["lines"] if re.search(r"([A-Za-z\u0d00-\u0d7f])\1\1", j[3])]
if stretched: sys.exit(f"stretched letters may be spelled out, write Hmm, not Hmmmm: {stretched}")
only = [x for x in os.environ.get("ONLY", "").split(",") if x]
key = os.environ.get("GEMINI_API_KEY", "").strip()
if not key: sys.exit("GEMINI_API_KEY secret is missing in this repository")
c = genai.Client(api_key=key, http_options=types.HttpOptions(api_version="v1beta", timeout=30_000, retry_options=types.HttpRetryOptions(attempts=1)))
MODELS = ["gemini-3.8-flash-lite-tts", "gemini-3.1-flash-tts-preview"]; dead = set()   # free tier: 3 requests a minute, 10 a day per model
def decode(d):
    if isinstance(d, str): d = base64.b64decode(d)
    if d[:4] == b"RIFF": a, sr = sf.read(io.BytesIO(d), dtype="float32"); return (a.mean(1) if a.ndim > 1 else a), sr
    return np.frombuffer(d, dtype=np.int16).astype("float32") / 32768, 24000
def say(m, text, voice, style):
    if "3.1" in m:   # this model takes the acting direction inside the prompt
        r = c.models.generate_content(model=m, contents=f"Read this aloud. Delivery: {style}\n\n{text}", config=types.GenerateContentConfig(response_modalities=["AUDIO"],
            speech_config=types.SpeechConfig(voice_config=types.VoiceConfig(prebuilt_voice_config=types.PrebuiltVoiceConfig(voice_name=voice)))))
        return decode(r.candidates[0].content.parts[0].inline_data.data)
    it = c.interactions.create(model=m, input=[{"type": "user_input", "content": [{"type": "text", "text": text, "annotations": [{"type": "speech_metadata", "style": style}]}]}],
        response_format={"type": "audio"}, generation_config={"speech_config": [{"voice": voice}]})
    o = it.output_audio; return decode(o.data if hasattr(o, "data") else o["data"])
PACE = "Brisk, natural everyday pace, no long pauses, every word spoken as a word."
bad = []
def one(job):
    i, who, style, text = job; f = OUT / f"{i}.wav"; voice, base = req["cast"][who]
    for m in MODELS:
        for k in range(4):
            if m in dead: break
            try: a, sr = say(m, text, voice, f"{base} {style} {PACE}"); sf.write(f, a, sr); print(i, who, m, round(len(a) / sr, 2), "s", flush=True); return
            except Exception as e:
                print("failed", i, m, str(e)[:250], flush=True)
                if "PerDay" in str(e) or "per day" in str(e) or "404" in str(e): dead.add(m)
                else: time.sleep(31 if "429" in str(e) else 2)
    bad.append(i)
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(3) as ex: list(ex.map(one, [j for j in req["lines"] if (j[0] in only if only else not (OUT / f"{j[0]}.wav").exists())]))
if bad: sys.exit(f"missing lines: {bad}")
