"""Runs CONTENT_CHECK.md with Gemini: first guesses each ending with the last line hidden, then scores. Three free requests per run."""
import json, os, random, sys
from pathlib import Path
from google import genai
from google.genai import types
R = Path("reels") / Path(os.environ["REEL"]).name
cands = json.load(open(R / "candidates.json", encoding="utf-8"))
V = {"hook": 2, "laughs": 2, "shareable": 3, "talk_starter": 2, "visual": 1}
COM = ["surprise", "punch", "freshness", "relatability", "simplicity"]
GATES = ["in_style", "clear_punchline", "one_step", "fair_target", "not_stock", "real_observation", "logical", "family_friendly"]
order = list(cands); random.shuffle(order); names = {f"Script {i+1}": n for i, n in enumerate(order)}
c = genai.Client(api_key=os.environ["GEMINI_API_KEY"].strip(), http_options=types.HttpOptions(api_version="v1beta", timeout=180_000))
def rows(d, keys):   # the model may wrap the list, or key it by script name
    if isinstance(d, dict): d = next((v for v in d.values() if isinstance(v, list) and v and isinstance(v[0], dict)), None) or [{"script": k, **(v if isinstance(v, dict) else {"endings": v})} for k, v in d.items()]
    if {x["script"] for x in d} != set(names) or not all(k in x for x in d for k in keys): raise ValueError("incomplete answer: " + str(d)[:300])
    return d
def ask(p, temp, keys):
    for m in ("gemini-flash-lite-latest", "gemini-3-flash-preview"):   # not the daily reel's first-choice model
        try: return m, rows(json.loads(c.models.generate_content(model=m, contents=p, config=types.GenerateContentConfig(response_mime_type="application/json", temperature=temp)).text), keys)
        except Exception as e: print("failed", m, str(e)[:250])
    sys.exit("no judge available")
def split(s):   # everything before Kunjappi's last line, and that line
    k = s.rindex("\nKunjappi"); return s[:k], s[k + 1:]
_, g = ask("You watch Malayalam family comedy reels. Each script below stops just before the boy Kunjappi's last line. For each, write the 3 endings most viewers would expect, most expected first, one short sentence each in English.\n\n" +
    "\n\n".join(f"### {k}\n{split(cands[n])[0]}" for k, n in names.items()) + "\n\nReturn a JSON list: {script (exactly as in its heading, such as \"Script 1\"), endings: [3 texts]}", .6, ["endings"])
ends = {x["script"]: x["endings"] for x in g}
_, mt = ask("For each Malayalam comedy script you get the boy's real last line and 3 endings that viewers guessed. Mark a guess true if a viewer who guessed it would say 'I saw that coming': the same idea, trick or reveal, even in other words or with other details. Be strict.\n\n" +
    "\n\n".join(f"### {k}\n{cands[n]}\nGuesses: {json.dumps(ends[k], ensure_ascii=False)}" for k, n in names.items()) + "\n\nReturn a JSON list: {script (exactly as in its heading), same: [3 x true/false], why: text}", .1, ["same"])
seen = {x["script"]: x for x in mt}
p = "You are a strict comedy editor for Malayalam Instagram Reels made for families in Kerala. Judge each script by this standard. Be harsh: most scripts should fail.\n\n" + Path("CONTENT_CHECK.md").read_text(encoding="utf-8").split("## 4.")[0]
p += "\n\n## Topics already used\n" + Path("reels/joke-log.md").read_text(encoding="utf-8") + "\n(Lines that say \"scored but not made\" are unused ideas, not repeats.)"
p += "\n\n" + "\n\n".join(f"### {k}\n{cands[n]}\nEndings viewers guessed before seeing the last line: {json.dumps(ends.get(k, []), ensure_ascii=False)}" for k, n in names.items())
p += "\n\nReturn a JSON list, one item per script: {script (exactly as in its heading), real_ending: short English meaning of the last line, gates: {" + ", ".join(f"{x}: true/false" for x in GATES) + "}, gate_reason: text, comedy: {" + ", ".join(COM) + "} (1 to 5), viral: {" + ", ".join(V) + "} (1 to 10), same_joke_known_as: text or null (only the same joke with the same ending), malayalam_fixes: [{line, better}], weakest: text, improve: text}"
m, out = ask(p, .2, ["gates", "comedy", "viral"])
for o in out:
    k = o["script"]; o["script"] = names.get(k, k); o["guesses"] = ends.get(k, []); o["guessed"] = any(seen[k]["same"]); o["guess_why"] = seen[k]["why"]; s, v = o["comedy"], o["viral"]
    o["comedy_total"] = sum(s[x] for x in COM); o["viral_total"] = round(sum(V[x] * v[x] for x in V) / sum(V.values()), 2); why = []
    if o["guessed"]: why.append("ending was guessed")
    why += [x for x in GATES if not o["gates"][x]] + [f"{x} {s[x]}" for x in ("surprise", "punch", "relatability") if s[x] < 4]
    if o["comedy_total"] < 20: why.append(f"comedy {o['comedy_total']}/25")
    if o["viral_total"] < 8 or min(v.values()) < 7: why.append(f"viral {o['viral_total']}, lowest {min(v.values())}")
    o["fails"] = why; o["pass"] = not why
out.sort(key=lambda o: (-o["pass"], -o["comedy_total"], -o["viral_total"])); json.dump({"judge": m, "results": out}, open(R / "check.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for o in out: print("PASS" if o["pass"] else "FAIL", o["script"], f"{o['comedy_total']}/25", o["viral_total"], "; ".join(o["fails"]))
if len(out) != len(cands): sys.exit("the judge skipped a script")
