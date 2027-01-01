"""Reel 003: half for Achan. scene.py = all frames, scene.py t1,t2 = check stills."""
import sys; from pathlib import Path
H=Path(__file__).resolve().parent; sys.path.insert(0,str(H.parents[1]/'engine'))
from stage import *
LINES=[("01","A","മോനേ, എന്ത് കിട്ടിയാലും | പകുതി അച്ഛന്! | അതാണ് സ്നേഹം!"),("02","T","അച്ഛാ, അച്ഛാ! | ഇന്ന് എനിക്ക് | ഇരുപതെണ്ണം കിട്ടി!"),("03","A","ഇരുപതോ?! | വേഗം താ, | എന്റെ പകുതി താ!"),("04","T","ഇന്നാ! | കണക്ക് ഹോംവർക്ക്! | പത്തെണ്ണം അച്ഛന്!"),("05","A","ഏഴെട്ട്... | അമ്പത്തി... | രണ്ടോ?"),
("06","M","ഇരുപതിൽ പത്തോ?!"),("07","T","എന്റെ പത്തും | ശരിയാ അമ്മേ! | തെറ്റിയത് മുഴുവൻ | അച്ഛന്റെ പകുതിയാ!"),("08","M","ഓഹോ! എന്നാ ഇന്ന് | നല്ല വഴക്ക് കിട്ടും!"),("09","T","പകുതിയാക്കണ്ട അമ്മേ, | ഇത് മുഴുവൻ | അച്ഛന് കൊടുത്തോ! | അതാണ് സ്നേഹം!")]
GAP={"01":3.0,"02":.15,"03":.25,"04":3.5,"05":2.5,"06":.4,"07":.7,"08":.8,"09":2.1}
K=Talk(LINES,GAP,H/'voice',.45); S,E,C,END=K.S,K.E,K.CAPS,K.END
SNAP=C['01'][1][0]+.12; CH=E['01']+.1; D1=E['01']+1.75; D1E=D1+.85; GIVE=C['04'][1][0]-.05; N0=E['04']+1.05; N0E=N0+.85; ANS=C['05'][2][0]; D2=E['05']+.95; D2E=D2+.85
TURN=S['08']-.25; LAST=C['09'][3][0]
# things in the hand
sq=lambda x,y:P(f'M{x},{y} h30 v30 h-30 Z','#7A4424',s='#4A2614',w=4)
def bar(n,w0=-32): return ''.join(sq(w0+2+30*(i%2),-34-30*(i//2)) for i in range(n))+P(f'M{w0-4},-14 h72 v34 h-72 Z','#E5B93C',w=5)+P(f'M{w0-4},-14 l9,-10 l9,10 l9,-10 l9,10 l9,-10 l9,10 l9,-10 l9,10',w=5)
nb=lambda red:P('M-66,-150 H66 V20 H-66 Z','#2F4FA8',w=8)+P('M-46,-122 H46 V-66 H-46 Z','#fff',w=5)+(f'<text x="0" y="-80" font-size="{30 if red else 25}" font-weight="800" text-anchor="middle" fill="{red and "#E5322D" or "#2F4FA8"}">{red or "കണക്ക്"}</text>')+P('M-54,-148 V18',s='#1E3578',w=6)
rig.PROPS.update(choc=bar(8),big=bar(7),bit=sq(-20,-72)+P('M-20,-42 h30 v16 h-30 Z','#7A4424',s='#4A2614',w=4),book=nb(''),mark=nb('10/20'),pen=P('M-6,6 L-34,-84 L-20,-90 L6,0 Z','#F7C948',w=5)+P('M-36,-84 L-18,-90 L-24,-106 L-40,-100 Z','#E8707A',w=5))
tR,aR,mR=rig.REST,rig.AREST,rig.MREST
L=lambda k,x=-232,y=-610,r=0:((-218,-470),(x,y),k,r,1)
Rt=lambda k,x=238,y=-585,r=0:((212,-440),(x,y),k,r,-1)
UPL=((-235,-560),(-190,-760),'open',-16,-1); UPR=((235,-560),(190,-760),'open',16,1); HEART=((225,-400),(28,-456),'relax',-78,1); TOr=((150,-390),(232,-476),'open',38,1); PTL=((-215,-440),(-250,-570),'point',-34,1); SIDE=((-205,-400),(-160,-400),'fist',0,1)
AGL=((-250,-650),(-250,-610),'open',-60,-1); AGR=((240,-650),(120,-600),'open',-60,1); AO=((235,-650),(236,-790),'open',22,1); AOl=((-235,-650),(-236,-790),'open',-22,-1); AP=((250,-640),(232,-830),'point',8,-1)
GR=((230,-650),(222,-545),'relax',100,1); EAT=((262,-640),(232,-850),'big',-14,1); HOLD=((262,-640),(238,-740),'big',0,1)
TARM=[(0,(L('choc'),tR[1])),(SNAP,(L('bit'),tR[1])),(D1+.3,(UPL,UPR)),(C['02'][1][0],(SIDE,UPR)),(C['02'][2][0],(UPL,UPR)),(E['02']+.1,tR),(S['04']-.15,(tR[0],Rt('book'))),(GIVE+.25,(tR[0],TOr)),(C['04'][2][0],(tR[0],Rt('point',238,-585,6))),(N0+.3,tR),(ANS+.2,(SIDE,tR[1])),(D2+.3,tR),(S['07'],(SIDE,HEART)),(C['07'][2][0],(PTL,tR[1])),(E['07']+.2,tR),(S['09'],(SIDE,HEART)),(C['09'][1][0],(SIDE,TOr)),(LAST-.05,(SIDE,HEART)),(E['09']+.15,(SIDE,HEART))]
AARM=[(0,(aR[0],aR[1])),(SNAP-.32,(aR[0],GR)),(SNAP,(aR[0],HOLD)),(CH,(aR[0],EAT)),(D1+.3,aR),(S['03']-.1,(AGL,AGR)),(GIVE,(((-250,-650),(-226,-610),'book',-6,1),AGR)),(C['04'][2][0]+.1,(((-250,-650),(-226,-610),'book',-6,1),AO)),(N0+.3,(((-215,-690),(-128,-548),'fist',0,1),((215,-690),(118,-548),'pen',0,1))),(D2+.3,(((-205,-690),(-212,-600),'open',-60,-1),((205,-690),(212,-600),'open',60,1))),(TURN+.1,(AOl,AO)),(E['08']+.2,(((-205,-690),(-212,-600),'open',-60,-1),((205,-690),(212,-600),'open',60,1))),(LAST+.25,(AOl,AO))]
MB=((-232,-560),(-196,-640),'mark',-5,1); MHIP=((235,-590),(128,-470),'fist',0,1); MPT=((-240,-570),(-236,-720),'point',-16,1)
MARM=[(0,(MB,mR[1])),(S['06']-.05,(MB,((230,-560),(214,-690),'open',24,1))),(E['06']+.1,(MB,MHIP))]
TEX=[(0,'innocent'),(SNAP,'shocked'),(CH+.5,'sulking'),(D1+.3,'laughing'),(S['02'],'cheeky'),(S['04'],'cheeky'),(C['04'][2][0],'proud'),(E['04']+.3,'cheeky'),(N0+.3,'proud'),(ANS+.35,'cheeky'),(D2+.3,'innocent'),(S['07'],'proud'),(C['07'][2][0],'cheeky'),(E['08'],'thinking'),(S['09'],'innocent'),(LAST,'proud'),(E['09']+.15,'laughing')]
AEX=[(0,'proud'),(SNAP,'proud'),(D1+.3,'plain'),(S['03'],'shocked'),(C['03'][1][0],'proud'),(GIVE+.3,'plain'),(C['04'][2][0],'shocked'),(N0+.3,'thinking'),(S['05'],'sulking'),(ANS,'thinking'),(D2+.3,'plain'),(C['07'][3][0],'shocked')]
MEX=[(0,'sulking'),(S['06'],'shocked'),(E['06']+.2,'plain'),(C['07'][3][0],'sulking'),(E['09']+.3,'proud')]
sh=lambda x,r,y=1441:f'<ellipse cx="{x:.0f}" cy="{y}" rx="{r}" ry="15" fill="#6E2418" opacity=".55"/>'
def sweat(x,y,t,n=3): return ''.join(T(x+dx,y+u*70,1,P('M0,-16 Q-12,6 0,12 Q12,6 0,-16','#8FD6F5',w=4)) for dx,k in((-116,0),(128,.5),(-124,.72))[:n] for u in[(t*1.1+k)%1])
def desk():
    g=P('M470,1160 H1030 L1062,1204 H438 Z','#B97B45')+P('M452,1204 H1048 V1600 H452 Z','#8A5A33')+P('M480,1236 H1020 V1560 H480 Z','#9B6639',w=6)+f'<circle cx="750" cy="1262" r="11" fill="#E5B93C" stroke="{O}" stroke-width="5"/>'
    return g+P('M630,1166 L742,1172 L742,1196 L612,1190 Z','#fff',w=6)+P('M742,1172 L854,1166 L872,1190 L742,1196 Z','#fff',w=6)+P('M640,1178 L724,1182 M762,1182 L846,1178',s='#8FA6D8',w=4)
def kid(t,x,turn,look,bob=0,w={},tl=0):
    lau=at(TEX,t)=='laughing'
    st={'e':at(TEX,t),'arms':keyed(TARM,t),'blink':blink(t,2.0,2.4),'look':look,'turn':turn,**w,**K.mouth('T',t)}
    st['nod']=nod(st)+(6*math.sin(t*24) if lau else 0); st['tilt']=2*math.sin(t*2.4+2)
    return sh(x,120),T(x,1440-bob-(abs(math.sin(t*9))*10 if lau and not bob else 0),.72,rig.tintu(st),tl)
def dad(t,x,turn,look,y=1440,chew=0,w={},tl=0,j=0,shade=1):
    st={'e':at(AEX,t),'arms':keyed(AARM,t),'blink':blink(t,1.1),'look':look,'turn':turn,**w,**K.mouth('A',t)}
    if chew: st.update(talk=1,m=(.12+.26*abs(math.sin(t*9)),.35))
    st['nod']=nod(st); st['tilt']=1.5*math.sin(t*2.1)
    return sh(x,150) if shade else '',T(x+j,y,.78,rig.achan(st),tl)
def figs(t):
    if t<D1+.3:      # the chocolate
        a,b=dad(t,430,1,(13,6) if t<CH else (4,-4),chew=CH+.35<t); c,d=kid(t,780,-1,(-13,6) if t<SNAP else (-14,-12) if t<CH+.5 else (-14,6))
        if SNAP<t<SNAP+.3:
            r=30+(t-SNAP)*260; b+=''.join(P(f'M{600+r*math.cos(q):.0f},{985+r*math.sin(q):.0f} L{600+(r+30)*math.cos(q):.0f},{985+(r+30)*math.sin(q):.0f}',s='#FFE14D',w=10) for q in[i*.785 for i in range(8)])
        return a+c+d+b
    if t<N0+.3:      # twenty!
        t0=D1+.5; x=lerp(-420,260,min(1,(t-t0)/.85)); w,bob,tl=walk(t,t0,t0+.85,10); c,d=kid(t,x,1,(13,-8),bob,w,tl*.5)
        j=0; lk=(-13,6)
        if GIVE+.3<t<C['04'][2][0]: lk=(-14,10)
        if C['04'][2][0]<t: j=2*math.sin(t*60) if t<E['04']+.7 else 0; lk=(-10,8)
        hop=-34*max(0,math.sin((t-S['03'])/.3*math.pi)) if S['03']<t<S['03']+.3 else 0
        a,b=dad(t,700,-1,lk,1440+hop,j=j); return a+c+(d+b if t>GIVE else b+d)
    if t<D2+.3:      # eleven at night
        wr=6*math.sin(t*13) if t<S['05'] else 0
        lk=(4,13) if t<S['05'] else (10*math.sin(t*3),-15) if t<ANS else (-13,4)
        a,b=dad(t,750,0 if t<ANS else -1,lk,1590,shade=0); c,d=kid(t,255,1,(13,-2))
        px,py=750+118*.78+wr,1590-548*.78
        g='<rect x="-144" y="464" width="238" height="720" fill="#121A48" opacity=".78"/><circle cx="40" cy="560" r="30" fill="#FFF3C4"/>'+sh(750,330,1602)+c+b+desk()+f'<g transform="translate({px:.1f},{py+8:.1f}) scale(.78)">{rig.PROPS["pen"]}{rig.hand("fist",0,0,0,-1)}</g>'+f'<g transform="translate({750-128*.78:.1f},{py+8:.1f}) scale(.78)">{rig.hand("fist",0,0,0,1)}</g>'
        return g+sweat(750,720,t)+d
    # the marks
    g=''; fz=t>C['07'][3][0]; t1=S['07']+.3; u=min(1,max(0,(t-t1)/(C['07'][3][0]-t1))); x=lerp(70,-30,u); w,bob,tl=walk(t,t1,C['07'][3][0],5)
    j=2.2*math.sin(t*62) if TURN<t<E['08']+.5 or t>LAST+.3 else 0
    a,b=dad(t,x,-1 if not fz else 1,(-13,0) if not fz else (13,2),1440-bob*.6,w=w,tl=tl*.6,j=j); g+=a+b
    if fz: g+=sweat(x,570,t)
    tu=-1 if TURN<t<S['09']-.25 or t>E['09']+.3 else 1
    st={'e':at(MEX,t),'arms':keyed(MARM,t),'blink':blink(t,.2,3.4),'look':(-10,13) if t<E['06'] else (13*tu,2),'turn':-1 if t<E['06'] else tu,**K.mouth('M',t)}; st['nod']=nod(st); st['tilt']=1.2*math.sin(t*1.8)+(-4 if TURN<t<S['09']-.25 else 0)
    c,d=kid(t,850,-1,(-13,-8) if not LAST<t else (-5,-3)); g+=sh(455,130,1428)+c
    return g+T(455,1427,.76,rig.amma(st))+d
CAM=[(0,(610,960,800),(610,950,760),1,0),(SNAP-.02,(600,930,780),(590,920,740),2,7),(CH,(430,800,660),(430,790,600),1,0),(CH+.85,(770,970,600),(770,960,500),1.3,0),
 (D1+.3,(340,900,1180),(330,900,1120),1,0),(C['02'][2][0]-.05,(270,960,640),(270,950,590),1,0),(S['03']-.07,(690,820,720),(690,810,620),1.6,8),(S['04']-.1,(470,930,980),(470,930,930),1,0),(C['04'][2][0]-.05,(270,960,620),(270,950,560),1,0),(E['04']+.05,(700,800,680),(700,780,500),1.6,6),
 (N0+.3,(560,930,1120),(590,920,1010),1,0),(S['05']-.1,(750,840,720),(750,820,640),1,0),(ANS-.03,(750,810,640),(750,800,560),2,4),(E['05']+.25,(260,960,620),(260,950,560),1,0),
 (D2+.3,(440,900,1220),(440,900,1140),1,0),(S['06']-.06,(420,870,720),(420,850,620),2.4,8),(S['07']-.08,(850,960,620),(850,950,580),1,0),(C['07'][2][0]-.04,(420,900,1240),(410,900,1180),1,0),(C['07'][3][0]+.25,(-20,760,720),(-20,740,560),1.5,6),
 (TURN,(440,850,640),(430,830,500),1.2,0),(E['08']+.12,(0,780,700),(0,770,620),1,0),(S['09']-.1,(660,930,920),(680,930,880),1,0),(C['09'][1][0]-.04,(850,960,640),(850,950,590),1,0),(LAST-.06,(850,960,560),(850,940,450),2.2,0),(E['09']+.15,(420,890,1300),(410,890,1240),1,0)]
def slide(t,a,txt,bg,fg='#1C100C'):
    """a coloured card that sweeps across and hides the change of scene"""
    u=t-a
    if not 0<u<.85: return ''
    x=lerp(-1500,0,ease(u/.2)) if u<.3 else lerp(0,1500,ease((u-.65)/.2)) if u>.65 else 0
    return f'<g transform="translate({x:.0f},0)"><path d="M-160,-10 H1240 L1140,1930 H-260 Z" fill="{bg}"/><g transform="translate(540,930) rotate(-4) scale({.9+.1*pop(t,a+.08):.3f})"><text font-size="150" font-weight="800" text-anchor="middle" fill="{fg}">{txt}</text></g></g>'
def big(x,y,s,f,q,t,a,r=0):
    k=pop(t,a); return '' if k<=.02 else f'<text transform="translate({x},{y}) rotate({r}) scale({k:.3f})" font-size="{s}" font-weight="800" text-anchor="middle" fill="{f}" stroke="#1C100C" stroke-width="24" paint-order="stroke">{q}</text>'
def frame(t):
    h=''
    if N0+.3<t<D2+.3: h+='<rect width="1080" height="1920" fill="#101A4A" opacity=".3"/>'
    h+=WATERMARK
    if C['02'][2][0]<t<S['03']-.07: h+=big(800,470,190,'#FFE14D','20!',t,C['02'][2][0]+.05,8)
    if S['05']-.1<t<E['05']+.25: h+=f'<g transform="translate(540,390) rotate(-3) scale({pop(t,S["05"]-.05):.3f})"><rect x="-370" y="-130" width="740" height="210" rx="34" fill="#2C5E4C" stroke="#8A5A33" stroke-width="18"/></g>'+big(540,440,150,'#fff','7 × 8 = '+('?' if t<ANS+.1 else '52?'),t,S['05']-.05,-3)
    if S['06']-.06<t<S['07']-.08:
        k=pop(t,S['06']+.1); h+=f'<g transform="translate(872,345) rotate(7) scale({k:.3f})"><circle r="150" fill="#fff" stroke="#1C100C" stroke-width="12"/><circle r="128" fill="none" stroke="#E5322D" stroke-width="9"/><text y="28" font-size="92" font-weight="800" text-anchor="middle" fill="#E5322D">10/20</text></g>' if k>.02 else ''
    h+=caption(K.CAP,t)+slide(t,D1,'പിറ്റേന്ന്...','#F7C948')+slide(t,N0,'രാത്രി 11 മണി','#27357A','#fff')+slide(t,D2,'റിസൾട്ട്!','#E5322D','#fff')
    return view(CAM,END,t),rig.curtains(0)+figs(t),h
if __name__=='__main__': main(frame,END)
