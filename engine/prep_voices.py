"""Usage: prep_voices.py <reel>. gemini/*.wav -> voice/*.wav: trims silence, shortens long pauses, keeps Tintumon's pitch childlike."""
import sys, json, numpy as np, soundfile as sf, subprocess
from pathlib import Path
# father kept in a grown man's range
SR=24000; R=Path(__file__).resolve().parents[1]/'reels'/sys.argv[1]; (R/'voice').mkdir(exist_ok=True); req=json.load(open(R/'voices.json'))
def f0(a):
    r=[]
    for i in range(0,len(a)-1200,600):
        x=a[i:i+1200]
        if np.sqrt((x**2).mean())<.03: continue
        x=x-x.mean(); c=np.correlate(x,x,'full')[1199:]; lo,hi=60,340; k=lo+c[lo:hi].argmax()
        if c[k]>.45*c[0]: r.append(SR/k)
    return float(np.median(r)) if r else 0
for i,w,_,txt in req['lines']:
    a,sr=sf.read(R/f'gemini/{i}.wav'); assert sr==SR
    hop=240; loud=np.array([abs(a[k:k+hop]).max()>.015*max(abs(a).max(),.3)/.6 for k in range(0,len(a),hop)]); on=np.where(loud)[0]; loud=loud[:on[-1]+8]; keep=[]; q=0; mx=req.get('pause',{}).get(i,.32)
    for k in range(max(0,on[0]-4),len(loud)):
        q=0 if loud[k] else q+1
        if q*.01<=mx: keep.append(k)
    a=np.concatenate([a[k*hop:(k+1)*hop] for k in keep]); f=f0(a); up=min(1.14,max(1,290/f)) if w=='T' and f else max(.84,min(1,190/f)) if w=='A' and f else 1; sp=req.get('speed',{}).get(i,1.05)
    tmp=R/'voice/_.wav'; sf.write(tmp,a,SR); subprocess.run(['ffmpeg','-v','error','-y','-i',tmp,'-af',f'asetrate={SR*up:.0f},aresample={SR},atempo={max(.5,sp/up):.4f}',R/f'voice/{i}.wav'],check=True); tmp.unlink()
    b,_=sf.read(R/f'voice/{i}.wav'); print(i,w,'pitch',round(f),'x',round(up,2),'len',round(len(b)/SR,2))
