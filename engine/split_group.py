"""Usage: HF_HUB_DISABLE_XET=1 python3 engine/split_group.py <reel id>   Cuts each two-voice take (gemini/group-N.wav) into gemini/<line>.wav.
A pause inside a line can be longer than one between lines, so every piece between pauses is heard by speech-to-text and given to the line it matches.
Then run engine/check_speech.py: a bad cut shows there as WORDS."""
import json, re, sys
from difflib import SequenceMatcher
from itertools import combinations
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
R=Path(__file__).resolve().parents[1]/'reels'/sys.argv[1]; req=json.load(open(R/'voices.json')); txt={j[0]:j[3] for j in req['lines']}
norm=lambda s:re.sub(r'[^\u0d00-\u0d7fA-Za-z0-9]','',s)
m=WhisperModel("smcproject/vegam-whisper-medium-ml-int8",device="cpu",compute_type="int8",cpu_threads=4)
for n,g in enumerate(req['groups'],1):
    a,sr=sf.read(R/f'gemini/group-{n}.wav'); h=sr//100; on=np.where(np.array([abs(a[k:k+h]).max() for k in range(0,len(a),h)])>.02)[0]
    gaps=sorted(sorted([(c/100,b/100) for c,b in zip(on,on[1:]) if b-c>30],key=lambda x:x[0]-x[1])[:14]); ed=[on[0]/100]+[x for y in gaps for x in y]+[on[-1]/100+.01]
    cut=lambda s,e:a[int(max(0,s-.08)*sr):int((e+.12)*sr)]; P=[(ed[i],ed[i+1]) for i in range(0,len(ed),2)]
    hear=[norm(''.join(x.text for x in m.transcribe(resample_poly(cut(*p),2,3).astype("float32"),language="ml",beam_size=1,temperature=0,max_new_tokens=60,condition_on_previous_text=False)[0])) for p in P]
    def fit(c): b=(0,*c,len(P)); return sum(SequenceMatcher(None,norm(txt[k]),''.join(hear[b[i]:b[i+1]]),autojunk=False).ratio() for i,k in enumerate(g))/len(g)
    r=sorted(((fit(c),c) for c in combinations(range(1,len(P)),len(g)-1)),reverse=True); b=(0,*r[0][1],len(P)); print(f'group {n}: {len(P)} pieces, match {r[0][0]:.2f}, next best {r[1][0] if len(r)>1 else 0:.2f}')
    for i,k in enumerate(g): s,e=P[b[i]][0],P[b[i+1]-1][1]; sf.write(R/f'gemini/{k}.wav',cut(s,e),sr); print(' ',k,round(s,2),round(e,2))
