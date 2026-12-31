"""Reel 002: the OTP. scene.py = all frames, scene.py t1,t2 = check stills."""
import sys; from pathlib import Path
H=Path(__file__).resolve().parent; sys.path.insert(0,str(H.parents[1]/'engine'))
from stage import *
LINES=[("01","A","മോനേ, എന്റെ ഫോൺ പിടിച്ചോ. | OTP ആര് ചോദിച്ചാലും | പറയരുത്! | ആര് ചോദിച്ചാലും!"),("02","T","ശരി അച്ഛാ!"),("03","D","സാർ, പാഴ്സൽ! | OTP പറയാമോ?"),("04","A","മോനേ, ആ OTP | ഒന്ന് പറഞ്ഞേ!"),
("05","T","പറയില്ല! | ആര് ചോദിച്ചാലും | പറയരുതെന്നാ അച്ഛൻ പറഞ്ഞത്!"),("06","A","എടാ, ഞാനാടാ | നിന്റെ അച്ഛൻ!"),("07","T","തട്ടിപ്പുകാരും | ഇതുതന്നെയാ പറയാറ്! | അച്ഛനാണെങ്കിൽ പറ... | അമ്മയുടെ പിറന്നാൾ എന്നാ?"),
("08","A","പിറന്നാളോ? അത്... | മാർച്ച്... | അല്ല, മെയ്..."),("09","M","മെയ് മാസമോ?!"),("10","M","മോനേ, | ഇനി കല്യാണം കഴിച്ച | ദിവസം ചോദിക്ക്!"),("11","T","ചേട്ടാ, പാഴ്സൽ | തിരിച്ചു കൊണ്ടുപൊയ്ക്കോ. | ഇത് അച്ഛനല്ല!")]
GAP={"01":.15,"02":1.25,"03":.2,"04":.2,"05":.12,"06":.15,"07":.3,"08":.75,"09":.4,"10":1.7,"11":1.9}
K=Talk(LINES,GAP,H/'voice'); S,E,C,END=K.S,K.E,K.CAPS,K.END
GIVE=C['01'][0][1]-.1; BELL=E['02']+.12; DIN=BELL+.35; SMS=S['04']-.1
MAR=C['08'][1][0]+.05; MAY=C['08'][2][0]+.35; MIN=C['08'][1][0]; TICK=E['10']+.15; LAST=C['11'][2][0]
XD,XM,XA,XT=-125,122,440,810
# poses
tR,aR,mR=rig.REST,rig.AREST,rig.MREST
FI=((205,-405),(98,-466),'fist',0,1); GET=((-215,-560),(-232,-680),'relax',0,-1); GOT=((-215,-560),(-232,-680),'phone',-6,1); PH=((-190,-420),(-150,-470),'phone',-8,1); HUG=((-205,-400),(-14,-430),'phone',10,1)
SAL=((235,-560),(172,-672),'relax',-42,1); TOr=((150,-390),(232,-476),'open',38,1); PTR=((205,-440),(238,-585),'point',6,-1); PTL=((-215,-440),(-238,-585),'phone',-6,1)
AG=((225,-640),(238,-640),'phone',6,1); AN=((225,-640),(238,-640),'relax',90,1); AP=((250,-640),(236,-830),'point',4,-1); AO=((235,-650),(236,-790),'open',22,1); AL=((-235,-650),(-236,-790),'open',-22,-1); AC=((215,-660),(60,-600),'open',-8,1)
SW=((-235,-650),(-196,-905),'relax',20,-1)
TARM=[(0,(tR[0],tR[1])),(.45,(GET,tR[1])),(GIVE,(GOT,tR[1])),(GIVE+.35,(PH,tR[1])),(S['02']-.05,(PH,SAL)),(E['02']+.35,(PH,tR[1])),(S['05']-.1,(HUG,tR[1])),(C['05'][1][0],(HUG,TOr)),(E['05'],(HUG,tR[1])),(S['07'],(HUG,FI)),(C['07'][2][0],(HUG,PTR)),(E['07'],(HUG,tR[1])),(S['11'],(PH,PTR)),(LAST,(PH,TOr)),(E['11']+.1,(PH,SAL))]
AARM=[(0,(aR[0],AG)),(GIVE+.05,(aR[0],AN)),(C['01'][1][0],(aR[0],AP)),(E['01'],aR),(S['04'],(aR[0],AO)),(E['04'],aR),(S['06'],(aR[0],AC)),(E['06'],aR),(S['08'],(aR[0],AO)),(MAR,(SW,AO)),(E['08'],aR)]
MARM=[(0,mR),(E['08'],rig.MFOLD)]
TEX=[(0,'innocent'),(S['02'],'cheeky'),(BELL,'innocent'),(S['05']-.1,'sulking'),(S['06'],'thinking'),(S['07'],'thinking'),(C['07'][2][0],'cheeky'),(S['08'],'innocent'),(S['09'],'cheeky'),(S['11'],'plain'),(LAST,'proud'),(E['11']+.1,'laughing')]
AEX=[(0,'plain'),(C['01'][1][0],'proud'),(BELL,'plain'),(S['05']+.5,'shocked'),(S['06'],'sulking'),(E['06'],'proud'),(C['07'][3][0]+.3,'shocked'),(S['11'],'shocked'),(E['11']+.1,'sulking')]
MEX=[(0,'plain'),(MIN+.8,'sulking'),(S['10'],'cheeky'),(TICK,'cheeky'),(E['11']+.1,'laughing')]
DEX=[(0,'innocent'),(S['05']+.3,'thinking'),(S['08'],'innocent'),(S['09'],'shocked'),(S['10'],'innocent'),(C['11'][1][0],'shocked')]
def figs(t):
    sh=lambda x,r,y=1441:f'<ellipse cx="{x:.0f}" cy="{y}" rx="{r}" ry="15" fill="#6E2418" opacity=".55"/>'; g=''; out=''
    if t>DIN:
        a=DIN; x=lerp(-420,XD,min(1,(t-a)/.7)); w,bob,tl=walk(t,a,a+.7,8); st={'e':at(DEX,t),'blink':blink(t,.9,3.3),'look':(12,0),'turn':1,**w,**K.mouth('D',t)}; st['nod']=nod(st); st['tilt']=1.4*math.sin(t*2)
        g+=sh(x,125,1412); out+=T(x,1411-bob,.75,rig.courier(st),tl*.5)
    if t>MIN:
        a=MIN; x=lerp(-420,XM,min(1,(t-a)/1.25)); w,bob,tl=walk(t,a,a+1.25,6); st={'e':at(MEX,t),'arms':keyed(MARM,t),'blink':blink(t,.2,3.4),'look':(12,-6) if t<S['10'] else (13,4),'turn':1,**w,**K.mouth('M',t)}
        st['nod']=nod(st)+(5*math.sin(t*22) if st['e']=='laughing' else 0); st['tilt']=1.2*math.sin(t*1.8)+(4 if S['09']-.1<t<E['09']+.2 else 0); g+=sh(x,130,1428); out+=T(x,1427-bob,.76,rig.amma(st),tl*.5)
    toD=BELL+.1<t<S['04']-.05
    st={'e':at(AEX,t),'arms':keyed(AARM,t),'blink':blink(t,1.1),'look':(-13,0) if toD else (13,6),'turn':-1 if toD else 1,**K.mouth('A',t)}
    if C['01'][1][0]<=t<E['01']: st['arms'][1]=(*st['arms'][1][:2],'point',4+11*math.sin(t*19),-1)
    if S['08']<=t<S['11']: st['look']=(12*math.sin(t*3.1),-4)
    if S['09']-.15<t<S['10']: st['look']=(-14,3); st['turn']=-1
    j=0
    if TICK-.1<t<S['11']: st['look']=(0,0); j=2.2*math.sin(t*62)
    st['nod']=nod(st); st['tilt']=1.5*math.sin(t*2.1) if not j else 0; hop=-26*max(0,math.sin((t-S['09'])/.28*math.pi)) if S['09']<t<S['09']+.28 else 0
    g+=sh(XA,150); out+=T(XA+j,1440+hop,.78,rig.achan(st))
    if MAR<t<S['11']:
        for x,k in((-116,0),(128,.5),(-124,.72)): u=(t*1.1+k)%1; out+=T(XA+x,570+u*70,1,P('M0,-16 Q-12,6 0,12 Q12,6 0,-16','#8FD6F5',w=4))
    toD2=t>=S['11'] and t<LAST or BELL+.1<t<S['04']
    st={'e':at(TEX,t),'arms':keyed(TARM,t),'blink':blink(t,2.0,2.4),'look':(-14,-3) if toD2 else (-13,-8),'turn':-1,**K.mouth('T',t)}
    if S['07']<=t<C['07'][2][0]: st['look']=(-13,-4)
    if t>=LAST: st['look']=(-4,0); st['turn']=0
    lau=st['e']=='laughing'; st['nod']=nod(st)+(6*math.sin(t*24) if lau else 0); st['tilt']=2*math.sin(t*2.4+2)+(-5 if S['07']<=t<C['07'][2][0] else 0)
    g+=sh(XT,120); out+=T(XT,1440-(abs(math.sin(t*9))*10 if lau else 0),.72,rig.tintu(st))
    if SMS<t<S['05']-.06:
        k=pop(t,SMS); out+=f'<g transform="translate(800,610) scale({k:.3f}) rotate(-3)">'+P('M-190,-78 H190 Q214,-78 214,-54 V54 Q214,78 190,78 H20 L-40,128 L-24,78 H-190 Q-214,78 -214,54 V-54 Q-214,-78 -190,-78 Z','#fff',w=8)+f'<text x="0" y="-18" font-size="46" font-weight="700" text-anchor="middle" fill="#2F7D5B">OTP വന്നു</text><text x="0" y="52" font-size="74" font-weight="800" text-anchor="middle" letter-spacing="8" fill="{O}">4719</text></g>'
    return g+out
def card(x,y,txt,t,a,r):
    k=pop(t,a); x2=pop(t,a+.5)
    if k<=.02: return ''
    g=f'<g transform="translate({x},{y}) rotate({r}) scale({k:.3f})">'+P('M-125,-105 H125 V115 H-125 Z','#fff',w=9)+P('M-125,-105 H125 V-45 H-125 Z','#D64533',w=9)+P('M-70,-122 v34 M70,-122 v34',w=10)+f'<text y="58" font-size="{70 if len(txt)<5 else 60}" font-weight="800" text-anchor="middle" fill="{O}">{txt}</text>'
    if x2>.02: g+=f'<g transform="translate(92,88) scale({x2*.62:.3f})">'+P('M-95,-60 L95,90 M95,-60 L-95,90',s='#1C100C',w=34)+P('M-95,-60 L95,90 M95,-60 L-95,90',s='#E5322D',w=20)+'</g>'
    return g+'</g>'
CAM=[(0,(630,990,980),(640,980,930),1,0),(C['01'][3][0]-.05,(450,850,640),(450,840,560),2.5,5),(S['02']-.07,(800,980,620),(800,970,580),1,0),(BELL+.1,(150,960,960),(150,960,920),1,0),(S['04']-.12,(620,980,960),(630,970,900),1,0),
 (S['05']-.07,(800,980,600),(800,970,540),1,0),(S['06']-.07,(440,850,680),(440,820,540),3,7),(S['07']-.07,(800,980,640),(800,950,440),1,0),(S['08']-.12,(400,860,760),(390,850,730),1,0),(S['09']-.1,(170,900,640),(140,840,470),3.5,8),
 (S['10']-.2,(300,930,880),(300,920,830),1,0),(TICK-.05,(440,850,620),(440,800,440),1,0),(S['11']-.1,(350,890,1340),(365,890,1290),1,0),(LAST-.06,(800,970,600),(800,940,470),2.5,0),(E['11']+.12,(350,880,1350),(350,880,1300),1,0)]
def frame(t):
    h=WATERMARK+caption(K.CAP,t)
    if MAR<t<S['09']-.1: h+=card(250,430,'മാർച്ച്',t,MAR,-7)+card(830,430,'മെയ്',t,MAY,6)
    if TICK<t<S['11']-.1: h+=f'<text transform="translate(860,440) rotate(8)" font-size="{92}" font-weight="800" text-anchor="middle" fill="#FFE14D" stroke="#1C100C" stroke-width="20" paint-order="stroke">{"ടിക്..." if int((t-TICK)/.4)%2==0 else "ടോക്..."}</text>'
    return view(CAM,END,t),rig.curtains(0)+figs(t),h
if __name__=='__main__': main(frame,END)
