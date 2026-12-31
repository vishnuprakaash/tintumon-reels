"""Second judge: Gemini scores the competing scripts blind, in shuffled order. One free request per run."""
import json, os, random, sys
from pathlib import Path
from google import genai
from google.genai import types
R = Path("reels") / Path(os.environ["REEL"]).name
cands = json.load(open(R / "candidates.json", encoding="utf-8"))
W = {"hook": 2, "relatable": 2, "laughs": 2, "punchline": 2, "shareable": 2, "talk_starter": 1, "fresh": 1, "visual": 1}
order = list(cands); random.shuffle(order); names = {f"Script {i+1}": n for i, n in enumerate(order)}
p = "You are a strict comedy editor for Malayalam Instagram Reels made for families in Kerala. Judge each script below by this standard. Be harsh: 7 is good, 9 is rare. Name any known joke it resembles.\n\n" + Path("CONTENT_CHECK.md").read_text(encoding="utf-8").split("## 3.")[0]
p += "\n\n" + "\n\n".join(f"### {k}\n{cands[n]}" for k, n in names.items())
p += "\n\nReturn a JSON list, one item per script: {script, gates_failed: [text], scores: {" + ", ".join(W) + "}, resembles: text or null, malayalam_fixes: [{line, better}], weakest: text, improve: text}"
c = genai.Client(api_key=os.environ["GEMINI_API_KEY"].strip(), http_options=types.HttpOptions(api_version='v1beta', timeout=120_000))
for m in ("gemini-flash-lite-latest", "gemini-3-flash-preview"):   # not the daily reel's first-choice model
    try: out = json.loads(c.models.generate_content(model=m, contents=p, config=types.GenerateContentConfig(response_mime_type="application/json", temperature=.2)).text); break
    except Exception as e: print("failed", m, str(e)[:250])
else: sys.exit("no judge available")
for o in out:
    o["script"] = names.get(o["script"], o["script"]); s = o["scores"]; o["total"] = round(sum(W[k] * s[k] for k in W) / sum(W.values()), 2); o["pass"] = o["total"] >= 8 and min(s.values()) >= 7 and not o["gates_failed"]
out.sort(key=lambda o: -o["total"]); json.dump({"judge": m, "results": out}, open(R / "check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for o in out: print(o["script"], o["total"], o["pass"])
