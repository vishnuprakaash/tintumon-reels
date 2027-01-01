"""Usage: HF_HUB_DISABLE_XET=1 python3 engine/check_speech.py <reel id>   (pip install faster-whisper)
Transcript check: speech-to-text against the script. Speaker check: the cast's fixed voice, and that character's usual pitch.
The recogniser misspells Malayalam, so a flag means "look at this line", not "record it again"."""
import json, re, sys
from difflib import SequenceMatcher
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
from faster_whisper import WhisperModel
E=Path(__file__).resolve().parent; R=E.parent/'reels'/sys.argv[1]; req=json.load(open(R/'voices.json')); CAST=json.load(open(E/'cast.json'))
SOFT=str.maketrans({'ാ':'','ീ':'ി','ൂ':'ു','േ':'െ','ോ':'ൊ','ന':'ൻ','ണ':'ൺ','ര':'ർ','ല':'ൽ','ള':'ൾ','്':'','ം':''})   # sounds the recogniser mixes up
norm=lambda s:re.sub(r'[^\u0d00-\u0d7fA-Za-z0-9]','',s).translate(SOFT)
def pitch(a,sr):
    r=[]
    for i in range(0,len(a)-1200,600):
        x=a[i:i+1200]
        if np.sqrt((x**2).mean())<.03: continue
        x=x-x.mean(); c=np.correlate(x,x,'full')[1199:]; lo,hi=sr//400,sr//70; k=lo+c[lo:hi].argmax()
        if c[k]>.45*c[0]: r.append(sr/k)
    return float(np.median(r)) if r else 0
def pause(a,sr):   # longest silence inside the line
    h=sr//100; l=np.array([abs(a[k:k+h]).max() for k in range(0,len(a),h)])>.02; on=np.where(l)[0]; return float(np.diff(on).max()/100) if len(on)>1 else 0
m=WhisperModel("smcproject/vegam-whisper-medium-ml-int8",device="cpu",compute_type="int8",cpu_threads=2); bad=0
for i,who,_,txt in req['lines']:
    a,sr=sf.read(R/f'gemini/{i}.wav'); s,_=m.transcribe(resample_poly(a,2,3).astype("float32"),language="ml",beam_size=3); hear=''.join(x.text for x in s).strip()
    sim=SequenceMatcher(None,norm(txt),norm(hear)).ratio(); p=pitch(a,sr); q=pause(a,sr); c=CAST[who]; w=[]
    if sim<.75: w.append('WORDS')
    if req['cast'][who][0]!=c['voice']: w.append('WRONG VOICE '+req['cast'][who][0])
    if not c['pitch'][0]<=p<=c['pitch'][1]: w.append('PITCH')
    if q>.9: w.append('LONG PAUSE')
    bad+=bool(w); print(i,c['name'],f'match {sim:.2f} pitch {p:.0f} pause {q:.2f}',' '.join(w) or 'ok','|',hear if w else '',flush=True)
print('lines to look at:',bad)
