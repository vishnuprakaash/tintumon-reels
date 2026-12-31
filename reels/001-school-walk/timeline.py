import json, numpy as np, soundfile as sf
from pathlib import Path
H=Path(__file__).parent; SR=22050; FPS=30
LINES=json.load(open(H/'lines.json'))
GAP={'01':.22,'02':.15,'03':.12,'04':.35,'05':.4,'06':1.25,'07':.25,'08':1.7,'09':.45,'10':1.7}
S,E,SEG,ENV={}, {}, {}, {}
t=.3
for i,w,parts in LINES:
    a,_=sf.read(H/f'voice/{i}.wav'); S[i]=t; u=t; SEG[i]=[]
    for p,d in zip(parts,json.load(open(H/f'voice/{i}.json'))):
        if isinstance(p,str): SEG[i].append((u,u+d,p))
        u+=d
    # mouth shape per frame: loudness opens the jaw, brightness widens the lips
    n=int(len(a)/SR*FPS)+1; o=[];wd=[]
    for f in range(n):
        x=a[int(f*SR/FPS):int((f+1.3)*SR/FPS)]
        if len(x)<64: o.append(0);wd.append(.5);continue
        o.append(np.sqrt((x**2).mean())); sp=abs(np.fft.rfft(x*np.hanning(len(x)),1024))[8:200]; wd.append((sp*np.arange(8,200)).sum()/(sp.sum()+1e-6)*SR/1024)
    o=np.array(o); o=np.clip((o/np.percentile(o,92)-.12)*1.05,0,1)
    o=np.maximum(o,np.r_[0,o[:-1]]*.45); wd=np.clip((np.array(wd)-600)/1100,0,1); wd=np.convolve(wd,[.25,.5,.25],'same')
    ENV[i]=(o,wd); t+=len(a)/SR; E[i]=t; t+=GAP[i]
END=t; WHO={i:w for i,w,_ in LINES}
CURT=SEG['08'][0][1]+.12      # curtain opens
REVEAL=SEG['08'][1][0]
