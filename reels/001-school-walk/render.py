"""Usage: render.py            full frames (4 workers) -> /tmp/reel/f/*.jpg
          render.py t1,t2,..   check stills"""
import sys, math, glob, os
from concurrent.futures import ProcessPoolExecutor
import rig
from rig import ease, lerp, P, O
from timeline import *
from still import EXE, page_html
T=lambda x,y,s,g,r=0:f'<g transform="translate({x:.1f},{y:.1f}) rotate({r:.2f}) scale({s})">{g}</g>'
R=lambda a,b,t:ease((t-a)/(b-a))
def pop(t,a):  # springy entrance
    u=(t-a)/.35; return 0 if u<=0 else 1 if u>=1.6 else 1-math.exp(-5*u)*math.cos(9*u)
def keyed(keys,t,d=.22):
    prev=keys[0][1]; cur=prev; k0=keys[0][0]
    for k,p in keys:
        if t>=k: prev,cur,k0=cur,p,k
    f=ease((t-k0)/d)
    out=[]
    for a,b in zip(prev,cur):
        kd=b if f>.45 else a
        out.append(([lerp(a[0][j],b[0][j],f) for j in(0,1)],[lerp(a[1][j],b[1][j],f) for j in(0,1)],kd[2],lerp(a[3],b[3],f) if a[2]==b[2] else kd[3],kd[4]))
    return out
def at(keys,t):
    v=keys[0][1]
    for k,x in keys:
        if t>=k: v=x
    return v
def talk(who,t):
    for i in S:
        if WHO[i]==who and S[i]<=t<E[i]:
            o,w=ENV[i]; f=min(len(o)-1,int((t-S[i])*FPS)); return {'talk':1,'m':(float(o[f]),float(w[f]))}
    return {}
def blink(t,off,per=2.7):
    u=(t+off)%per; return max(0,1-abs(u-.07)/.07) if u<.14 else 0
# --- poses ---
tR=rig.REST
TP=((-215,-440),(-238,-585),'point',-6,1); TO=((-150,-390),(-232,-476),'open',-38,-1); TOr=((150,-390),(232,-476),'open',38,1); TF=((205,-405),(98,-466),'fist',0,1)
GL=((-215,-590),(-140,-630),'glass',0,1); AR=rig.AREST[1]
AP=((250,-640),(236,-830),'point',4,-1); AO=((235,-650),(236,-790),'open',22,1); AS1=((250,-740),(290,-790),'open',62,1)
gR=rig.GREST; GC=((200,-520),(248,-690),'relax',10,1); GC2=((190,-520),(205,-690),'relax',0,1); GO_=((185,-440),(236,-560),'open',42,1)
TARM=[(0,(tR[0],tR[1])),(S['01']+1.0,(TO,TOr)),(E['01']+.1,tR),(S['03'],(TO,TOr)),(S['04'],tR),(S['05'],(TP,TF)),(SEG['05'][1][0],(TO,TOr)),(S['06'],tR),(S['07']+.3,(tR[0],TOr)),(E['07'],tR),(S['10'],(TO,TOr)),(SEG['10'][1][0],(TP,TF)),(E['10']+.05,(TO,TOr))]
AARM=[(0,(GL,AR)),(S['02'],(GL,AO)),(SEG['02'][1][0]+.9,(GL,AP)),(E['02'],(GL,AR)),(S['04'],(GL,AP)),(E['04'],(GL,AR)),(S['06'],(GL,AP)),(E['06']+.2,(GL,AR)),(S['09'],(GL,AO)),(E['09']+.2,(GL,AR))]
GARM=[(0,gR),(CURT-.25,(gR[0],GC)),(CURT+.05,(gR[0],GC2)),(REVEAL,(gR[0],GO_)),(E['08']+1.3,gR)]
TEX=[(0,'innocent'),(S['02']+1.2,'thinking'),(S['03']-.05,'shocked'),(S['04']+.8,'thinking'),(S['05'],'cheeky'),(S['06'],'shocked'),(E['06']+.2,'thinking'),(S['07'],'innocent'),(REVEAL,'shocked'),(S['09'],'cheeky'),(E['10']+.05,'laughing')]
AEX=[(0,'plain'),(S['02'],'shocked'),(SEG['02'][1][0],'proud'),(S['03'],'proud'),(S['05'],'shocked'),(S['06'],'sulking'),(S['07']+.2,'proud'),(REVEAL+.2,'shocked'),(E['09']+.2,'sulking')]
GEX=[(0,'plain'),(S['08'],'innocent'),(REVEAL,'plain'),(E['08']+.3,'laughing')]
def walk(t,a,b,rate=9):
    if not a<t<b: return dict(legs=(0,0)),0,0
    s=math.sin(t*rate*2); return dict(legs=(max(0,s)*30,max(0,-s)*30)),abs(math.cos(t*rate*2))*10,s*2.5
def nod(t,st): return -7*st['m'][0] if st.get('talk') else 0
def world(t):
    g=[]
    # Achan
    st={'e':at(AEX,t),'arms':keyed(AARM,t),'blink':blink(t,1.1),'look':(13,5) if t<S['08'] else (12,2),'turn':1,**talk('A',t)}
    if S['04']<=t<E['04']:   # acts out the swimming, then the big number
        sw=SEG['04'][1]
        if sw[0]+1.0<t<sw[1]+.1: a=math.sin((t-sw[0])*11); st['arms'][1]=((240,-700),(222+a*14,-860+a*30),'open',30+a*22,1)
    if S['06']<=t<E['06']: st['arms'][1]=(*st['arms'][1][:2],'point',4+13*math.sin(t*26),-1)
    if st['e'] in('proud',) and not(S['05']<t<S['06']): st['look']=(10,2)
    if S['09']-.1<t<E['09']:
        e,h,*r=st['arms'][0]; st['arms'][0]=(e,[h[0]+3*math.sin(t*50),h[1]+4*math.sin(t*61)],*r); st['look']=(13*math.sin((t-S['09'])*3.4),2)
    st['nod']=nod(t,st); st['tilt']=1.6*math.sin(t*2.1)+(-3 if st['e']=='sulking' else 0)
    a=T(330,1440,.78,rig.achan(st))
    if S['09']-.1<t<S['10']: # sweat drops
        for x,k in((-118,0),(128,.5)):
            u=((t*1.1+k)%1); a+=T(330+x,560+u*70,1,P('M0,-16 Q-12,6 0,12 Q12,6 0,-16','#8FD6F5',w=4))
    # Achamma walks in from the right
    ga=E['06']+.1; gb=ga+1.35
    gx=lerp(1980,1130,min(1,max(0,(t-ga)/(gb-ga)))); w,bob,tl=walk(t,ga,gb,5.2)
    st={'e':at(GEX,t),'arms':keyed(GARM,t),'blink':blink(t,.4,3.1),'look':(-12,3) if t<CURT-.3 or t>S['09'] else (13,-2),'turn':-1 if t<CURT-.3 or t>S['09'] else 1,**w,**talk('G',t)}
    st['nod']=nod(t,st)+(5*math.sin(t*22) if st['e']=='laughing' else 0); st['tilt']=1.5*math.sin(t*1.9+1)
    gm=T(gx,1440-bob,.74,rig.achamma(st),tl*.6) if t>ga else ''
    # Tintumon runs in past Achan
    x=lerp(-180,700,min(1,t/1.15)); w,bob,tl=walk(t,0,1.15,10)
    toA=t<E['06']+.25 or t>=S['09']-.1
    st={'e':at(TEX,t),'arms':keyed(TARM,t),'blink':blink(t,2.0,2.4),'look':(-13,-8) if toA else (13,-3),'turn':-1 if toA else 1,**w,**talk('T',t)}
    if t<.95: s=math.sin(t*20)*40; st['arms']=(((-140,-440),(-150-s*.4,-370-abs(s)),'relax',186,1),((140,-440),(150-s*.4,-370-abs(s)),'relax',174,-1))
    if SEG['10'][1][0]<=t<E['10'] : st['look']=(-10,-2)
    if S['05']<=t<SEG['05'][1][0]: st['look']=(-13,-2)
    if st['e']=='thinking': st['look']=(-11,-15)
    lau=st['e']=='laughing'
    st['nod']=nod(t,st)+(6*math.sin(t*24) if lau else 0); st['tilt']=2*math.sin(t*2.4+2)
    tm=T(x,1440-bob-(abs(math.sin(t*9))*10 if lau else 0),.72,rig.tintu(st),tl)
    sh=lambda x,r:f'<ellipse cx="{x:.0f}" cy="1441" rx="{r}" ry="15" fill="#6E2418" opacity=".55"/>'
    return sh(330,150)+(sh(gx,130) if gm else '')+sh(x,120)+a+gm+tm
def bubble(cx,cy,rx,ry,t,a,b,inner,tail):
    k=pop(t,a)*(1-R(b-.15,b,t))
    if k<=0.02: return ''
    c=rig.uid(); el=f'<ellipse cx="0" cy="0" rx="{rx}" ry="{ry}"'
    dots=''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{O}" stroke-width="6"/>' for x,y,r in tail)
    return dots+f'<g transform="translate({cx},{cy}) scale({k:.3f})"><clipPath id="{c}">{el}/></clipPath><g clip-path="url(#{c})">{inner}</g>{el} fill="none" stroke="{O}" stroke-width="8"/></g>'
def river(t):
    g='<rect x="-300" y="-250" width="600" height="500" fill="#9FB8C9"/><path d="M-300,-20 Q-150,-90 0,-30 T300,-40 V60 H-300Z" fill="#6FAE5B"/>'
    wv=lambda y,p,f:f'<path d="M-300,{y} '+' '.join(f'q19,{-14 if j%2 else 14} 38,0' for j in range(16))+f' V250 H-300Z" transform="translate({p:.1f},0)" fill="{f}"/>'
    g+=wv(40,(t*60)%76-38,'#3F86B5')
    m=P('M14,58 C-2,50 -28,54 -46,74 C-24,78 0,76 14,68 C30,76 52,78 74,74 C56,54 30,50 14,58 Z',rig.D['HR'])
    hd=rig.headbase(rig.KID)+rig.KHAIR+rig.eyes('shocked',0,(8,-4))+rig.mouth(0,0,y=92)+rig.NOSE+m
    s=math.sin(t*8)
    g+=rig.limbs([(f'M{-52},62 Q-100,{10-30*s:.0f} {-104},{44-52*max(0,s):.0f}',17),(f'M52,62 Q100,{10+30*s:.0f} 104,{44-52*max(0,-s):.0f}',17)],rig.SK)
    g+=f'<g transform="translate(0,{8+5*math.sin(t*5):.1f}) rotate({4*s:.1f}) scale(.44)">{hd}</g>'+wv(72,-(t*80)%76-38,'#5BA5D3')+wv(112,(t*50)%76-38,'#4A94C4')
    for i in range(26):
        x=(i*83)%560-280; y=((i*137+t*620)%520)-260; g+=f'<path d="M{x:.0f},{y:.0f} l-7,30" stroke="#E6F4FB" stroke-width="5"/>'
    return g
def walkschool(t):
    s=math.sin(t*13); x=-60+((t-SEG['05'][1][0])*46)
    g='<rect x="-300" y="-250" width="600" height="500" fill="#FFF3D6"/><rect x="-300" y="88" width="600" height="200" fill="#8CC07A"/><path d="M-300,88 H300" stroke="#2A1914" stroke-width="6"/>'
    b=rig.limbs([(f'M-34,40 L{-34-20*s:.0f},{100-max(0,s)*20:.0f}',14),(f'M34,40 L{34+20*s:.0f},{100-max(0,-s)*20:.0f}',14)],'#2D2A38')
    b+=P('M-104,-46 L0,-112 L104,-46 Z','#C8553D')+P('M-88,-46 H88 V46 H-88 Z','#FFE08A')+P('M-72,-38 H72 V-2 H-72 Z','#2F4FA8',w=5)+'<text x="0" y="-9" font-size="30" font-weight="700" fill="#fff" text-anchor="middle">സ്കൂൾ</text>'+P('M-16,46 V10 H16 V46','#8A5A33',w=5)+P('M-64,10 h32 v22 h-32Z M32,10 h32 v22 h-32Z','#6FB3C8',w=5)
    return g+f'<g transform="translate({x:.1f},{-6*abs(s):.1f}) rotate({3*s:.1f})">{b}</g>'+''.join(P(f'M{x-150-j*8:.0f},{-20+j*30} h-34',w=6) for j in range(3))
def milestone(x,y,n,k,s=1.0):
    if k<=.02: return ''
    return f'<g transform="translate({x},{y}) scale({k*s:.3f}) rotate(-5)">'+P('M-105,130 V-40 Q-105,-140 0,-140 Q105,-140 105,-40 V130 Z','#FFFDF6',w=9)+f'<path d="M-101,-42 Q-101,-136 0,-136 Q101,-136 101,-42 Z" fill="#F7C133"/>'+P('M-105,-40 H105',w=7)+f'<text x="0" y="-62" font-size="46" font-weight="700" text-anchor="middle" fill="{O}">സ്കൂൾ</text><text x="0" y="66" font-size="128" font-weight="800" text-anchor="middle" fill="#B3261E">{n}</text><text x="0" y="114" font-size="42" font-weight="700" text-anchor="middle" fill="{O}">കി.മീ.</text></g>'
FIVE=lerp(*SEG['02'][1][:2],.47); SEVEN=SEG['04'][2][0]
CAM=[ # start, (cx,cy,w) from, to
 (0,(470,1000,1000),(480,990,960)),(S['02']-.06,(345,880,660),(345,860,610)),(S['03']-.05,(700,990,580),(700,980,540)),
 (S['04']-.05,(450,800,780),(450,790,740)),(S['05']-.12,(755,860,740),(755,850,700)),(S['06']-.06,(330,850,700),(330,790,480)),
 (E['06']+.12,(910,940,1040),(930,935,990)),(S['08']-.05,(1290,930,880),(1300,900,840)),(REVEAL-.05,(1330,900,820),(1450,790,600)),
 (S['09']-.22,(345,870,640),(345,850,580)),(S['10']-.08,(700,980,640),(700,960,500)),(E['10']+.08,(720,870,1270),(720,880,1210))]
CUTS=[c[0] for c in CAM[1:]]
def cam(t):
    k=max(i for i,c in enumerate(CAM) if t>=c[0]); a=CAM[k]; b=CAM[k+1][0] if k+1<len(CAM) else END
    f=(t-a[0])/(b-a[0]); f=ease(f*4.5) if k==5 else ease(f*1.7) if k==8 else f
    x,y,w=[lerp(p,q,f) for p,q in zip(a[1],a[2])]
    if k==5: d=math.exp(-(t-a[0])*2.2)*9; x+=d*math.sin(t*70); y+=d*math.cos(t*83)
    if k==9: d=math.exp(-(t-a[0])*5)*12; x+=d*math.sin(t*75)
    h=w*16/9; return x-w/2,y-h/2,w,h
COL={'T':'#FFE14D','A':'#FFFFFF','G':'#FFC2D4'}
BRK={"നിന്റെ പ്രായത്തിൽ ഞാൻ, ഈ വീട്ടിൽ നിന്ന് അഞ്ച് കിലോമീറ്റർ നടന്നാ സ്കൂളിൽ പോയത്!":"നിന്റെ പ്രായത്തിൽ ഞാൻ, | ഈ വീട്ടിൽ നിന്ന് | അഞ്ച് കിലോമീറ്റർ നടന്നാ | സ്കൂളിൽ പോയത്!",
"അന്ന് വഴി കുറച്ച് വളഞ്ഞതായിരുന്നു!":"അന്ന് വഴി കുറച്ച് | വളഞ്ഞതായിരുന്നു!","വേണ്ട അച്ഛാ, ഞാൻ നടന്നോളാം.":"വേണ്ട അച്ഛാ, | ഞാൻ നടന്നോളാം."}   # breaks that keep phrases whole
def cut(a,b,qs):
    tot=sum(map(len,qs)); u=a; r=[]
    for q in qs: d=(b-a)*len(q)/tot; r.append((u,u+d,q)); u+=d
    return r
def chunks(a,b,s,n=25):
    s=BRK.get(s,s); ws=s.split(); out=[[]]
    if '|' in s: return cut(a,b,[x.strip() for x in s.split('|')])
    for w in ws:
        if len(' '.join(out[-1]+[w]))>n*1.0 and out[-1]: out.append([])
        out[-1].append(w)
    if len(out)>1 and len(out[-1])==1 and len(out[-2])>2: out[-1].insert(0,out[-2].pop())
    return cut(a,b,[' '.join(o) for o in out])
CAP=[(a,b,q,WHO[i]) for i in S for sg in SEG[i] for a,b,q in chunks(*sg)]
CAP=[(a,(CAP[j+1][0] if j+1<len(CAP) and CAP[j+1][0]-b<.5 and not any(b<=S[i]<=CAP[j+1][0] for i in S) else b+.12),q,w) for j,(a,b,q,w) in enumerate(CAP)]
def hud(t):
    g='<text x="48" y="236" font-size="46" font-weight="700" fill="#fff" stroke="#2A1914" stroke-width="9" paint-order="stroke" opacity=".85">ടിന്റുമോൻ</text>'
    for a,b,q,w in CAP:
        if a<=t<b:
            k=.86+.14*min(1,(t-a)/.1); fs=min(78,78*19.5/len(q))
            g+=f'<g transform="translate(540,1560) scale({k:.3f})"><text font-size="{fs}" font-weight="800" text-anchor="middle" fill="{COL[w]}" stroke="#1C100C" stroke-width="20" paint-order="stroke">{q}</text></g>'
    if S['02']<t<S['03']-.05: g+=milestone(850,420,5,pop(t,FIVE))
    if S['04']<t<S['05']-.12 and t>=SEVEN-.55:
        u=t-(SEVEN-.55); g+=milestone(850,430,5 if u<.2 else 6 if u<.55 else 7,(pop(t,SEVEN-.55) if u<.55 else 1+.35*math.exp(-(u-.55)*7)),1.1)
    return g
def frame(t):
    rig.D['n']=0; x,y,w,h=cam(t)
    g=rig.curtains(R(CURT,CURT+.55,t))
    if E['08']-.1<t<S['09']:
        k=pop(t,E['08']+.02); a=8*math.sin(t*30); g+=f'<g transform="translate(1490,640) scale({k:.2f}) rotate({a:.1f})"><text font-size="76" font-weight="800" text-anchor="middle" fill="#FFE14D" stroke="#1C100C" stroke-width="18" paint-order="stroke">ണിം ണിം!</text></g>'
    g+=world(t)
    b0,b1=SEG['04'][1][0],SEVEN-.6
    if b0<t<b1: g+=bubble(620,330,190,150,t,b0+.05,b1,river(t),[(455,520,14),(490,480,20)])
    if SEG['05'][1][0]<t<S['06']-.06: g+=bubble(815,520,215,160,t,SEG['05'][1][0]+.05,S['06'],walkschool(t),[(790,722,13),(800,692,17)])
    return f'{x:.2f} {y:.2f} {w:.2f} {h:.2f}',g,hud(t)
def run(job):
    ts,names,q=job
    from playwright.sync_api import sync_playwright
    pf=f'/tmp/reel/p{os.getpid()}.html'
    open(pf,'w').write(page_html().replace('id="v" width="1080" height="1920"','id="v" width="1080" height="1920" style="position:absolute;left:0;top:0"').replace('</svg>',f'<g>{rig.room()}</g><g id="d"></g></svg><svg id="h" viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0" stroke-linecap="round" stroke-linejoin="round"></svg>'))
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=EXE); pg=b.new_page(viewport={'width':1080,'height':1920}); pg.goto('file://'+pf); pg.evaluate('document.fonts.load("700 40px B","സ").then(()=>1)')
        for t,n in zip(ts,names):
            pg.evaluate('([v,d,h])=>{document.getElementById("v").setAttribute("viewBox",v);document.getElementById("d").innerHTML=d;document.getElementById("h").innerHTML=h}',list(frame(t)))
            pg.screenshot(path=n,type='jpeg',quality=q)
    return len(ts)
if __name__=='__main__':
    if len(sys.argv)>1:
        ts=[float(x) for x in sys.argv[1].split(',')]; run((ts,[f'/tmp/reel/chk{i:02d}.jpg' for i in range(len(ts))],85)); sys.exit()
    os.makedirs('/tmp/reel/f',exist_ok=True); [os.remove(f) for f in glob.glob('/tmp/reel/f/*.jpg')]
    N=int(END*FPS); js=[([i/FPS for i in range(k,N,4)],[f'/tmp/reel/f/{i:05d}.jpg' for i in range(k,N,4)],94) for k in range(4)]
    with ProcessPoolExecutor(4) as ex: print(sum(ex.map(run,js)),'frames',round(END,2),'s')
