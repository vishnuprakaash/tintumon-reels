"""Shared by every reel: voice timing, lips, poses, camera, captions and the frame renderer."""
import json, math, os, sys, glob
import numpy as np, soundfile as sf
from pathlib import Path
from concurrent.futures import ProcessPoolExecutor
import rig
from rig import ease, lerp, P, O
from still import EXE, page_html
from brand import NAME
SR=24000; FPS=30; TMP=Path('/tmp/reel')
T=lambda x,y,s,g,r=0:f'<g transform="translate({x:.1f},{y:.1f}) rotate({r:.2f}) scale({s})">{g}</g>'
R=lambda a,b,t:ease((t-a)/(b-a))
def pop(t,a):
    u=(t-a)/.35; return 0 if u<=0 else 1 if u>=1.6 else 1-math.exp(-5*u)*math.cos(9*u)
def at(keys,t):
    v=keys[0][1]
    for k,x in keys:
        if t>=k: v=x
    return v
def keyed(keys,t,d=.22):
    prev=cur=keys[0][1]; k0=keys[0][0]
    for k,p in keys:
        if t>=k: prev,cur,k0=cur,p,k
    f=ease((t-k0)/d); out=[]
    for a,b in zip(prev,cur):
        kd=b if f>.45 else a
        out.append(([lerp(a[0][j],b[0][j],f) for j in(0,1)],[lerp(a[1][j],b[1][j],f) for j in(0,1)],kd[2],lerp(a[3],b[3],f) if a[2]==b[2] else kd[3],kd[4]))
    return out
def blink(t,off,per=2.7):
    u=(t+off)%per; return max(0,1-abs(u-.07)/.07) if u<.14 else 0
def walk(t,a,b,rate=9):
    if not a<t<b: return dict(legs=(0,0)),0,0
    s=math.sin(t*rate*2); return dict(legs=(max(0,s)*30,max(0,-s)*30)),abs(math.cos(t*rate*2))*10,s*2.5
class Talk:
    """lines: [id, who, 'caption | caption'], gaps: silence after each line"""
    def __init__(s,lines,gaps,folder,start=.3):
        s.S,s.E,s.ENV,s.CAPS,s.WHO,s.AUD={}, {}, {}, {}, {}, {}; t=start
        for i,w,txt in lines:
            a,_=sf.read(Path(folder)/f'{i}.wav'); s.AUD[i]=a; s.S[i]=t; s.WHO[i]=w; d=len(a)/SR
            hop=240; e=np.array([np.sqrt((a[k:k+480]**2).mean()) for k in range(0,len(a),hop)]); e=np.convolve(e,np.ones(5)/5,'same')
            qs=[q.strip() for q in txt.split('|')]; tot=sum(map(len,qs)); c=[0]; acc=0
            for q in qs[:-1]:      # snap each caption change to the quietest moment near its estimate
                acc+=len(q); g=int(acc/tot*len(e)); lo=max(int(c[-1]/d*len(e))+15,g-45); hi=min(len(e)-10,g+45); c.append((lo+int(np.argmin(e[lo:hi]+abs(np.arange(lo,hi)-g)*e.mean()*.006)))*hop/SR)
            c.append(d); s.CAPS[i]=[(t+c[k],t+c[k+1],q) for k,q in enumerate(qs)]
            n=int(d*FPS)+1; o=[];wd=[]
            for f in range(n):
                x=a[int(f*SR/FPS):int((f+1.3)*SR/FPS)]
                if len(x)<64: o.append(0);wd.append(.5);continue
                o.append(np.sqrt((x**2).mean())); sp=abs(np.fft.rfft(x*np.hanning(len(x)),1024))[8:200]; wd.append((sp*np.arange(8,200)).sum()/(sp.sum()+1e-6)*SR/1024)
            o=np.array(o); o=np.clip((o/np.percentile(o,92)-.12)*1.05,0,1); o=np.maximum(o,np.r_[0,o[:-1]]*.45); wd=np.convolve(np.clip((np.array(wd)-600)/1100,0,1),[.25,.5,.25],'same')
            s.ENV[i]=(o,wd); t+=d; s.E[i]=t; t+=gaps[i]
        s.END=t
        al=[(a,b,q,s.WHO[i],i) for i in s.S for a,b,q in s.CAPS[i]]
        s.CAP=[(a,b if k+1<len(al) and al[k+1][4]==i else b+.12,q,w) for k,(a,b,q,w,i) in enumerate(al)]
    def mouth(s,who,t):
        for i in s.S:
            if s.WHO[i]==who and s.S[i]<=t<s.E[i]:
                o,w=s.ENV[i]; f=min(len(o)-1,int((t-s.S[i])*FPS)); return {'talk':1,'m':(float(o[f]),float(w[f]))}
        return {}
def nod(st): return -7*st['m'][0] if st.get('talk') else 0
COL={'T':'#FFE14D','A':'#FFFFFF','G':'#FFC2D4','M':'#FFB3E0','D':'#A8F0E0','N':'#A9E8FF'}
def caption(cap,t,y=1560):
    for a,b,q,w in cap:
        if a<=t<b:
            k=.86+.14*min(1,(t-a)/.1); fs=min(78,78*19.5/len(q))
            return f'<g transform="translate(540,{y}) scale({k:.3f})"><text font-size="{fs:.1f}" font-weight="800" text-anchor="middle" fill="{COL[w]}" stroke="#1C100C" stroke-width="20" paint-order="stroke">{q}</text></g>'
    return ''
WATERMARK=f'<text x="48" y="236" font-size="46" font-weight="700" fill="#fff" stroke="#2A1914" stroke-width="9" paint-order="stroke" opacity=".85">{NAME}</text>'
def view(CAM,END,t):
    """CAM: [start,(cx,cy,w) from,(cx,cy,w) to, speed, shake]"""
    k=max(i for i,c in enumerate(CAM) if t>=c[0]); a=CAM[k]; b=CAM[k+1][0] if k+1<len(CAM) else END
    f=ease((t-a[0])/(b-a[0])*a[3]); x,y,w=[lerp(p,q,f) for p,q in zip(a[1],a[2])]
    d=math.exp(-(t-a[0])*3)*a[4]; x+=d*math.sin(t*70); y+=d*math.cos(t*83); h=w*16/9
    return f'{x-w/2:.2f} {y-h/2:.2f} {w:.2f} {h:.2f}'
def run(job):
    frame,ts,names,q=job
    from playwright.sync_api import sync_playwright
    pf=TMP/f'p{os.getpid()}.html'; st='style="position:absolute;left:0;top:0"'
    pf.write_text(page_html().replace('id="v" width="1080" height="1920"',f'id="v" width="1080" height="1920" {st}').replace('</svg>',f'<g>{rig.room()}</g><g id="d"></g></svg><svg id="h" viewBox="0 0 1080 1920" width="1080" height="1920" {st} stroke-linecap="round" stroke-linejoin="round"></svg>'))
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=EXE); pg=b.new_page(viewport={'width':1080,'height':1920}); pg.goto(f'file://{pf}'); pg.evaluate('document.fonts.load("700 40px B","സ").then(()=>1)')
        for t,n in zip(ts,names):
            rig.D['n']=0; pg.evaluate('([v,d,h])=>{document.getElementById("v").setAttribute("viewBox",v);document.getElementById("d").innerHTML=d;document.getElementById("h").innerHTML=h}',list(frame(t))); pg.screenshot(path=str(n),type='jpeg',quality=q)
    return len(ts)
def main(frame,END):
    if len(sys.argv)>1:
        ts=[float(x) for x in sys.argv[1].split(',')]; [os.remove(f) for f in glob.glob('/tmp/reel/chk*.jpg')]; run((frame,ts,[TMP/f'chk{i:02d}.jpg' for i in range(len(ts))],85)); return
    (TMP/'f').mkdir(exist_ok=True); [os.remove(f) for f in glob.glob('/tmp/reel/f/*.jpg')]; N=int(END*FPS)
    with ProcessPoolExecutor(4) as ex: print(sum(ex.map(run,[(frame,[i/FPS for i in range(k,N,4)],[TMP/f'f/{i:05d}.jpg' for i in range(k,N,4)],94) for k in range(4)])),'frames',round(END,2),'s')
