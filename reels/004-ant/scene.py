"""Reel 004: only an ant bite. scene.py = all frames, scene.py t1,t2 = check stills."""
import sys; from pathlib import Path
H=Path(__file__).resolve().parent; sys.path.insert(0,str(H.parents[1]/'engine'))
from stage import *
LINES=[("01","A","പേടിക്കണ്ട മോനേ! | ഇൻജക്ഷൻ എന്ന് വെച്ചാൽ | ഒരു ഉറുമ്പ് കടിക്കുന്ന | പോലെയേ ഉള്ളൂ!"),("02","T","ശരിയാ അച്ഛാ! | ഉറുമ്പ് തന്നെ!"),("03","N","മോൻ മിടുക്കൻ! | ഇനി അച്ഛൻ!"),("04","A","ഞാനോ?! എനിക്ക്... | എനിക്കൊരു | അത്യാവശ്യ ഫോൺ!"),
("05","N","ഇത്ര വലിയ ആളായിട്ട് | ഇൻജക്ഷൻ പേടിയാണോ?"),("06","A","ഏയ്! എനിക്കോ? | ഇൻജക്ഷൻ പേടിയോ? | ഒട്ടുമില്ല!"),("07","T","സത്യമാ സിസ്റ്ററേ! | അച്ഛന് ഇൻജക്ഷൻ | പേടിയില്ല. | ഉറുമ്പിനെയാ പേടി!")]
GAP={"01":2.3,"02":.5,"03":.8,"04":6.5,"05":.35,"06":.7,"07":2.9}
K=Talk(LINES,GAP,H/'voice',.5); S,E,C,END=K.S,K.E,K.CAPS,K.END
POKE=E['01']+1.35; BIG=C['03'][1][0]; RUN=E['04']+.05; R2=RUN+1.25; PL=RUN+3.1; UP=RUN+4.95; LAST=C['07'][3][0]; ANT=E['07']+.35
TX,NX,AX=800,1090,500            # before the chase
TX2,NX2,AX2=1010,1250,1490; AY2=850   # at the cupboard
PX=2130                          # the tiny plant
def syr(k): return f'<g transform="scale({k})">'+P('M0,-84 V-136',s=O,w=7)+P('M0,-86 V-132',s='#DDE6EA',w=3)+P('M-16,-84 H16 V24 H-16 Z','#EAF6FA',w=6)+'<rect x="-12" y="-52" width="24" height="72" fill="#7FD3F0"/>'+P('M-16,-60 h12 M-16,-38 h12 M-16,-16 h12',w=4)+P('M-7,-98 H7 V-84 H-7 Z','#2F9C95',w=5)+P('M0,24 V62 M-18,64 H18',w=9)+P('M-26,24 H26',w=9)+'</g>'
rig.PROPS.update(syr=syr(1),sbig=syr(1.45),leaf=P('M0,10 Q-46,-40 0,-104 Q46,-40 0,10 Z','#4FA35A',w=7)+P('M0,0 V-80',s='#37754A',w=5))
# ---- the clinic ----
def clinic():
    Q=lambda x,y,w,h,f,s=O,sw=8,rx=0:f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>'
    g=Q(-900,-900,3900,2100,'#DFF1EA','none')+Q(-900,930,3900,262,'#A8D8C9','none')+Q(-900,918,3900,14,'#6FB3A3','none')+Q(-900,1190,3900,900,'#E9E2D0','none')+Q(-900,1176,3900,20,'#7FA89C','none')
    for i in range(1,8): g+=P(f'M-900,{1198+i*i*13} H3000',s='#D2C8B0',w=4)
    for i in range(-14,34): g+=P(f'M{300+(i*150-300)*.9:.0f},1198 L{800+(i*150-800)*2.2:.0f},2090',s='#D2C8B0',w=4)
    # window on the left
    g+=Q(-330,430,330,400,'#8A5A33')+Q(-304,456,278,348,'#BFE3EE',sw=6)+'<path d="M-301,700 Q-180,640 -29,690 V801 H-301Z" fill="#6FAE5B"/>'+rig.limbs([('M-110,700 Q-130,600 -90,545',14)],'#9A6B40')+''.join(P(f'M-90,545 Q{-90+dx*.6:.0f},{525+dy} {-90+dx},{545+dy}',s='#3F8A4A',w=12) for dx,dy in((-70,40),(-60,-10),(40,-30),(58,20)))+P('M-165,456 V804 M-304,630 H-26',s=O,w=9)
    # banner
    g+=P('M660,90 V170 M1090,90 V170',w=6)+P('M610,166 H1140 V366 H610 Z','#2F9C95')+P('M626,182 H1124 V350 H626 Z',s='#BDEBE2',w=5)+'<text x="875" y="268" font-size="78" font-weight="800" fill="#fff" text-anchor="middle">വാക്സിൻ ദിനം</text><text x="875" y="328" font-size="32" font-weight="700" fill="#FFE14D" text-anchor="middle">കുട്ടികൾക്കും മുതിർന്നവർക്കും</text>'
    # waiting chairs
    for x in(-40,140,320): g+=P(f'M{x+14},1120 V1206 M{x+136},1120 V1206',w=12)+Q(x,900,150,140,'#5B7FD0',rx=18)+Q(x-6,1068,162,54,'#3F5FA8',rx=16)+P(f'M{x+22},1040 V1068 M{x+128},1040 V1068',w=10)
    # poster: wash your hands
    g+=Q(620,590,190,250,'#FFF6DC')+T(712,735,1.25,rig.hand('open',0,0,0,1))+''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#BFE3EE" stroke="{O}" stroke-width="4"/>' for x,y,r in((652,640,15),(776,632,19),(784,690,12),(648,700,10)))+'<text x="715" y="820" font-size="36" font-weight="700" fill="#2F4FA8" text-anchor="middle">കൈ കഴുകാം</text>'
    # nurse's table
    g+=P('M900,990 H1230 V1030 H900 Z','#fff')+P('M918,1030 V1236 M1212,1030 V1236',w=16)+P('M918,1034 V1232 M1212,1034 V1232',s='#B9C6CC',w=8)+P('M918,1150 H1212',s='#8E9AA3',w=10)
    g+=P('M930,962 H1040 L1030,990 H940 Z','#B9C6CC',w=6)+Q(1130,915,70,75,'#fff',sw=6,rx=8)+'<circle cx="1165" cy="905" r="26" fill="#fff" stroke="'+O+'" stroke-width="6"/>'+P('M1068,990 V938 h34 V990 Z','#4FA35A',w=6)+P('M1074,938 v-18 h22 v18',w=6)
    return g+cupboard(0)+plant()
def cupboard(boxes):
    Q=lambda x,y,w,h,f,s=O,sw=8,rx=0:f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>'
    if boxes:
        g=Q(1296,452,180,110,'#D9AE74')+Q(1484,432,214,130,'#C9935A')
        return g+P('M1372,452 h28 v42 h-28 Z','#F1DDB8',w=5)+P('M1576,432 h30 v46 h-30 Z','#F1DDB8',w=5)+'<text x="1386" y="540" font-size="38" font-weight="700" fill="#5A3322" text-anchor="middle">പഞ്ഞി</text><text x="1591" y="536" font-size="38" font-weight="700" fill="#5A3322" text-anchor="middle">മരുന്ന്</text>'+P('M1266,548 H1720 V580 H1266 Z','#6E8F9C')
    g=Q(1280,570,426,650,'#9FBBC6')+P('M1310,1220 v24 M1676,1220 v24',w=18)
    for x in(1300,1498): g+=Q(x,600,188,360,'#D6EEF5',sw=6,rx=8)+Q(x,985,188,212,'#8AA9B5',sw=6,rx=8)
    for y in(715,835,955): g+=P(f'M1306,{y} h176 M1504,{y} h176',s='#6E8F9C',w=8)
    for x,y,w,h,f in((1318,655,34,56,'#D9657A'),(1360,640,30,71,'#4FA35A'),(1402,664,60,47,'#F7C948'),(1318,780,50,51,'#fff'),(1380,764,32,67,'#7E57A8'),(1424,774,40,57,'#E98B4A'),(1516,650,40,61,'#5B7FD0'),(1566,662,56,49,'#fff'),(1634,640,30,71,'#D9657A'),(1520,770,30,61,'#F7C948'),(1560,780,46,51,'#4FA35A'),(1618,766,44,65,'#8CC9D6'),(1322,900,70,51,'#E98B4A'),(1410,890,36,61,'#fff'),(1524,896,36,55,'#7E57A8'),(1576,906,76,45,'#D9657A')): g+=Q(x,y,w,h,f,sw=5,rx=5)
    g+=P('M1316,640 L1356,612 M1514,640 L1554,612',s='#fff',w=7)+''.join(f'<circle cx="{x}" cy="1085" r="9" fill="#E5B93C" stroke="{O}" stroke-width="5"/>' for x in(1470,1516))
    return g
def plant():
    g=''.join(T(PX,1355,1,P('M0,0 Q-27,-62 0,-132 Q27,-62 0,0 Z','#4FA35A',w=6)+P('M0,-8 V-100',s='#37754A',w=4),a) for a in(-52,52,-27,27,0))
    return sh(PX,62,1438)+g+P(f'M{PX-46},1356 H{PX+46} L{PX+34},1436 H{PX-34} Z','#C8553D')+P(f'M{PX-54},1346 H{PX+54} V1370 H{PX-54} Z','#D9744F',w=7)
rig.room=clinic
# ---- poses ----
tR,aR,mR=rig.REST,rig.AREST,rig.MREST
AHIP=((-240,-640),(-128,-540),'fist',0,1); ACH=((220,-620),(40,-640),'fist',0,1); APAT=((255,-650),(262,-560),'open',80,1); ANTY=((240,-640),(212,-800),'fist',0,1)
AO=((235,-650),(216,-800),'open',16,1); AOl=((-235,-650),(-216,-800),'open',-16,-1); FON=((240,-650),(190,-880),'phone',-12,1); PTME=((220,-600),(40,-650),'point',-80,1)
COVER=((-235,-760),(-150,-860),'open',20,-1)
GL,GRR=((-225,-660),(-176,-520),'fist',0,1),((225,-660),(176,-520),'fist',0,1); WV=((240,-680),(232,-820),'open',18,1); WVl=((-240,-680),(-232,-820),'open',-18,-1)
RUNA=(((-215,-690),(-190,-600),'fist',0,1),((215,-690),(190,-600),'fist',0,1))
AARM=[(0,(AHIP,ACH)),(C['01'][1][0],(AHIP,AO)),(C['01'][2][0],(AHIP,ANTY)),(E['01']+.25,(AHIP,aR[1])),(POKE-.35,(AOl,AO)),(S['02'],(AHIP,aR[1])),(C['02'][1][0]+.3,(AHIP,ACH)),(BIG+.25,aR),(S['04']-.1,(aR[0],PTME)),(C['04'][1][0]-.1,(aR[0],FON)),(RUN,RUNA),(PL-.05,(((-225,-640),(-120,-600),'leaf',-10,1),((225,-640),(120,-600),'leaf',10,1))),(UP,(GL,GRR)),(S['06']-.05,(WVl,WV)),(C['06'][1][0],(GL,WV)),(C['06'][2][0],(WVl,WV)),(E['06']+.2,(GL,GRR)),(C['07'][1][0],(GL,GRR)),(ANT+.95,(WVl,WV))]
AEX=[(0,'proud'),(E['01']+.5,'plain'),(POKE-.35,'shocked'),(S['02']+.25,'plain'),(C['02'][1][0]+.2,'proud'),(BIG+.25,'shocked'),(C['04'][1][0],'plain'),(RUN,'shocked'),(PL-.05,'innocent'),(PL+1.15,'shocked'),(UP,'shocked'),(S['06'],'proud'),(C['06'][1][0],'plain'),(C['06'][2][0],'proud'),(C['07'][1][0]-.1,'proud'),(LAST+.35,'shocked'),(E['07']+.1,'sulking'),(ANT+.9,'shocked')]
SL=((-205,-400),(-160,-400),'fist',0,1); ARMOUT=((150,-420),(150,-352),'relax',176,-1); HEART=((225,-400),(28,-456),'relax',-78,1); THUMB=((-225,-400),(-232,-500),'fist',0,1); TPU=((212,-440),(236,-600),'point',10,-1); TOP=((-200,-400),(-220,-480),'open',-38,-1)
TARM=[(0,tR),(S['02']-.05,(TOP,tR[1])),(C['02'][1][0],(THUMB,tR[1])),(E['02']+.2,tR),(UP,tR),(S['07']-.05,(SL,HEART)),(C['07'][1][0],(SL,TPU)),(C['07'][2][0],(TOP,((200,-400),(220,-480),'open',38,1))),(LAST-.05,(SL,HEART)),(E['07']+.2,tR)]
TEX=[(0,'innocent'),(E['01']+.4,'plain'),(POKE+.1,'innocent'),(S['02'],'cheeky'),(BIG,'thinking'),(C['04'][0][0],'innocent'),(RUN,'shocked'),(R2,'cheeky'),(UP,'innocent'),(S['06'],'thinking'),(S['07'],'innocent'),(LAST,'innocent'),(E['07']+.15,'cheeky'),(ANT+1.0,'laughing')]
NUP=((-210,-560),(-196,-660),'syr',0,1); NPK=((-205,-470),(-139,-498),'syr',-90,1); NPB=((-205,-470),(-112,-498),'syr',-90,1); NBG=((-225,-580),(-214,-700),'sbig',0,1); NHIP=((235,-590),(122,-440),'fist',0,1); NRUN=((-230,-600),(-210,-790),'sbig',8,1); NHL=((-235,-590),(-122,-440),'fist',0,1); NBR=((225,-580),(214,-690),'sbig',0,-1)
NARM=[(0,(NUP,mR[1])),(E['01']+.5,(NPB,mR[1])),(POKE-.06,(NPK,mR[1])),(POKE+.5,(NUP,mR[1])),(S['03'],(NUP,((230,-560),(214,-690),'open',24,1))),(BIG-.12,(NBG,NHIP)),(RUN,(NRUN,((215,-620),(190,-540),'fist',0,1))),(PL-.05,(NHL,NBR)),(UP,(NHL,NBR))]
NEX=[(0,'plain'),(S['03'],'laughing'),(BIG-.05,'cheeky'),(RUN,'sulking'),(PL-.05,'thinking'),(PL+1.15,'cheeky'),(UP,'plain'),(S['05'],'thinking'),(E['06']+.1,'cheeky'),(S['07'],'plain'),(LAST+.3,'shocked'),(E['07']+.1,'laughing')]
sh=lambda x,r,y=1441:f'<ellipse cx="{x:.0f}" cy="{y}" rx="{r}" ry="15" fill="#A79B7C" opacity=".6"/>'
def sweat(x,y,t,n=3): return ''.join(T(x+dx,y+u*70,1,P('M0,-16 Q-12,6 0,12 Q12,6 0,-16','#8FD6F5',w=4)) for dx,k in((-122,0),(130,.5),(-130,.72))[:n] for u in[(t*1.1+k)%1])
def kid(t,x,turn,look):
    lau=at(TEX,t)=='laughing'; st={'e':at(TEX,t),'arms':keyed(TARM,t),'blink':blink(t,2.0,2.4),'look':look,'turn':turn,**K.mouth('T',t)}
    st['nod']=nod(st)+(6*math.sin(t*24) if lau else 0); st['tilt']=2*math.sin(t*2.4+2)
    return sh(x,120)+T(x,1440-(abs(math.sin(t*9))*10 if lau else 0),.72,rig.tintu(st))
def dad(t,x,turn,look,y=1440,w={},tl=0,j=0,shade=1):
    st={'e':at(AEX,t),'arms':keyed(AARM,t),'blink':blink(t,1.1),'look':look,'turn':turn,**w,**K.mouth('A',t)}; st['nod']=nod(st); st['tilt']=1.5*math.sin(t*2.1)
    return (sh(x,150) if shade else '')+T(x+j,y,.78,rig.achan(st),tl)
def sister(t,x,turn,look,y=1440,w={},tl=0):
    lau=at(NEX,t)=='laughing'; st={'e':at(NEX,t),'arms':keyed(NARM,t),'blink':blink(t,.5,3.1),'look':look,'turn':turn,**w,**K.mouth('N',t)}; st['nod']=nod(st)+(5*math.sin(t*22) if lau and not st.get('talk') else 0); st['tilt']=1.4*math.sin(t*1.9)
    return sh(x,125,y+1)+T(x,y,.76,rig.nurse(st),tl)
def pals(t,xa,xp,turn,look,ex):   # Ammini and Pappan in the queue
    g=''
    for x,f,o in((xp,rig.buddy,.9),(xa,rig.friend,0)):
        lau=ex=='laughing'; g+=sh(x,110)+T(x,1440-(abs(math.sin(t*9+o))*9 if lau else 0),.72,f({'e':ex,'look':look,'turn':turn,'blink':blink(t,o+.4,2.9),'tilt':1.6*math.sin(t*2+o*3)}))
    return g
def ant(x,y,t,s=1,go=1):
    l=''.join(P(f'M{a},0 l{b+(5*math.sin(t*30+i*2) if go else 0):.1f},22',w=5) for i,(a,b) in enumerate(((-12,-12),(-2,-2),(8,10),(-7,-9),(3,4),(12,16))))
    return T(x,y,s,l+f'<ellipse cx="-30" cy="-8" rx="22" ry="15" fill="#7A2A1C" stroke="{O}" stroke-width="5"/><ellipse cx="0" cy="-5" rx="13" ry="10" fill="#7A2A1C" stroke="{O}" stroke-width="5"/><circle cx="28" cy="-14" r="18" fill="#93382A" stroke="{O}" stroke-width="5"/><circle cx="34" cy="-18" r="6" fill="#fff"/><circle cx="36" cy="-18" r="3" fill="{O}"/>'+P(f'M34,-30 q4,-18 {16+3*math.sin(t*14):.1f},-20 M24,-31 q0,-18 {8+3*math.sin(t*14+1):.1f},-24',w=4)+P('M26,-6 q6,5 12,0',w=3))
def top(t):   # Achan on the cupboard, lower half behind the boxes
    j=1.8*math.sin(t*58) if t<S['06']-.1 or C['06'][1][0]<t<C['06'][2][0] or LAST+.35<t<E['07']+.1 or t>ANT+.95 else 0
    tl=at([(0,(-10,13)),(C['06'][0][0],(-8,10)),(C['06'][1][0],(11,6)),(C['06'][2][0],(-10,8)),(E['06']+.1,(-12,13)),(ANT+.55,(13,14))],t)
    hop=-46*max(0,math.sin((t-ANT-.95)/.34*math.pi)) if ANT+.95<t<ANT+1.29 else 0
    g='<clipPath id="topc"><rect x="900" y="-900" width="1300" height="1450"/></clipPath><g clip-path="url(#topc)">'+dad(t,AX2,-1 if t<ANT+.55 else 1,tl,AY2+hop,j=j,shade=0)+'</g>'+cupboard(1)
    if t<S['07'] or t>LAST+.3: g+=sweat(AX2,40+hop,t)
    if t>ANT-.1: g+=ant(lerp(1750,1655,R(ANT,ANT+.95,t)),430,t,1,t<ANT+.95).replace('scale(1)','scale(-1,1)',1)
    return g
def figs(t):
    if t<RUN:
        ex='plain' if t<POKE-.35 else 'shocked' if t<S['02'] else 'laughing' if S['02']+.2<t<BIG-.1 else 'plain' if t<BIG else 'innocent' if t<S['04'] else 'shocked'
        g=pals(t,262,70,1,(13,0),ex)
        back=-26*R(BIG+.3,S['04'],t); j=2*math.sin(t*60) if BIG+.3<t<S['04'] else 0
        g+=dad(t,AX+back,1,(13,9) if t<E['02'] else (14,-2) if t<C['04'][1][0] else (-14,-6) if t<C['04'][2][0] else (13,-2),j=j)
        if POKE-.35<t<S['02'] or t>BIG+.3: g+=sweat(AX+back,540,t)
        tl,tt=((-12,-10),-1) if t<E['01']+.3 or t>BIG or S['02']-.1<t<E['02']+.15 else ((13,0),1)
        g+=kid(t,TX,tt,tl)
        g+=sister(t,NX,-1,(-13,10) if t<BIG-.1 else (-14,-2))
        if POKE<t<POKE+.35:
            r=26+(t-POKE)*220; g+=''.join(P(f'M{872+r*math.cos(q):.0f},{1060+r*math.sin(q):.0f} L{872+(r+26)*math.cos(q):.0f},{1060+(r+26)*math.sin(q):.0f}',s='#FFE14D',w=9) for q in[i*.785 for i in range(8)])
        if POKE+.35<t: g+=T(872,1036,1,P('M-15,-9 H15 V9 H-15 Z','#F3C9A0',w=4)+P('M-4,0 H4',w=3),20)
        return g
    if t<PL:       # round and round
        def run(t0,x0,x1,d): u=(t-t0)/d; return lerp(x0,x1,min(1,max(0,u))),walk(t,t0,t0+d,11)
        if t<R2: (xa,wa),(xn,wn),tu=run(RUN,AX-26,-900,1.0),run(RUN+.12,NX,-700,1.15),-1
        else: (xa,wa),(xn,wn),tu=run(R2+.05,-500,1900,1.45),run(R2+.38,-500,1700,1.45),1
        lk=(max(-14,min(14,(xa-700)/40)),0)
        nx=lambda: sister(t,xn,tu,(13*tu,0),1400-wn[1],wn[0],wn[2])
        g=nx()+dad(t,xa,tu,(-13*tu,0),1400-wa[1],w=wa[0],tl=wa[2]+tu*5)
        return g+pals(t,262,70,1 if lk[0]>0 else -1,lk,'shocked')+kid(t,TX,1 if lk[0]>0 else -1,lk)
    if t<UP:       # behind a very small plant
        x,(w,bob,tl)=lerp(1540,1812,R(PL+.2,PL+.95,t)),walk(t,PL+.2,PL+.95,6)
        seen=t>PL+1.15; g=dad(t,PX,-1,(0,-15) if not seen else (-14,0),1400,j=2*math.sin(t*60) if seen else 0)+plant()
        return g+(sweat(PX,500,t) if seen else '')+sister(t,x,1,(13,-4) if not seen else (14,2),1430-bob,w,tl)
    look=(-13,-14); ex='laughing' if t>LAST+.45 else 'plain' if t<S['06'] else 'thinking' if t<S['07'] else 'plain'
    g=top(t)+pals(t,1740,1930,-1,look if t<S['07']-.2 or t>E['07']+.2 else (-14,0),ex)
    down=S['07']-.1<t<E['07']+.15
    g+=sister(t,NX2,-1 if down else 1,(-13,9) if down else (12,-15))
    return g+kid(t,TX2,1,(13,-9) if down else (12,-15))
CAM=[(0,(565,900,1180),(560,910,1090),1,0),(C['01'][2][0]-.05,(520,800,700),(520,790,640),1,0),(E['01']+.1,(830,960,760),(840,970,620),1.2,0),(POKE+.45,(520,760,620),(520,750,570),1.2,0),(S['02']-.06,(790,950,640),(790,945,600),1,0),(S['03']-.08,(1010,915,760),(1020,905,720),1,0),(BIG-.06,(1020,820,640),(1010,830,540),1.6,0),(E['03']+.12,(495,790,640),(485,770,480),1.5,5),(S['04']-.02,(480,800,700),(480,800,660),1,0),
 (RUN-.05,(520,930,1220),(520,930,1240),1,0),(PL,(2000,900,860),(2020,900,760),1,0),(PL+1.12,(2090,880,720),(2095,880,660),2,5),(UP,(1440,1000,900),(1440,660,1150),2.2,10),(S['05']-.08,(1260,865,720),(1260,850,670),1,0),(S['06']-.08,(1490,250,620),(1490,240,590),1,0),(E['06']+.15,(1420,660,1150),(1410,660,1130),1,0),
 (S['07']-.08,(1060,960,720),(1050,955,660),1,0),(C['07'][1][0]+.55,(1490,245,620),(1490,240,590),1,0),(LAST-.08,(1010,950,600),(1010,930,460),2,0),(E['07']+.06,(1480,690,1180),(1480,680,1160),1,0),(ANT+.35,(1560,330,600),(1560,300,520),1.6,0),(ANT+1.3,(1470,690,1160),(1470,680,1180),1,6)]
def big(x,y,s,f,q,t,a,r=0):
    k=pop(t,a); return '' if k<=.02 else f'<text transform="translate({x},{y}) rotate({r}) scale({k:.3f})" font-size="{s}" font-weight="800" text-anchor="middle" fill="{f}" stroke="#1C100C" stroke-width="24" paint-order="stroke">{q}</text>'
def frame(t):
    h=WATERMARK
    if C['01'][2][0]<t<E['01']+.1: k=pop(t,C['01'][2][0]+.1); h+=ant(800,500,t,max(.01,k*3.2))
    if POKE<t<POKE+.45: h+=big(540,1570,130,'#FFE14D','കുത്ത്!',t,POKE,-4)
    return view(CAM,END,t),figs(t),h+caption(K.CAP,t)
if __name__=='__main__': main(frame,END)
