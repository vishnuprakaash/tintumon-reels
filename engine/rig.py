"""Tintumon (approved v1 look), Achan, Achamma and the house, as poseable vector rigs. Imports the approved drawing code."""
import math
from pathlib import Path
_s=(Path(__file__).resolve().parents[1]/'character/draw.py').read_text(); D={}
exec(_s[:_s.index("open('sheet.html'")],D)
P,limbs,uid,eye,O,SK,SKD,W=(D[k] for k in('P','limbs','uid','eye','O','SK','SKD','W'))
lerp=lambda a,b,t:a+(b-a)*t
ease=lambda t:(lambda t:t*t*(3-2*t))(min(1,max(0,t)))
def hand(kind,x,y,rot,flip):
    if kind=='relax':
        g=limbs([('M0,-4 L0,4',44)],SK)+limbs([(f'M{-15+i*10},-18 L{-13+i*9},{-46-(i in(1,2))*7}',12) for i in range(4)],SK)+limbs([('M20,2 L27,-22',13)],SK)
        return f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.1f}) scale({-flip},1)">{g}</g>'
    return D['hand'](kind,round(x,1),round(y,1),round(rot,1),flip)
def arm(s,e,h,col,pat=None,w=34,sw=56,cutat=.43):
    g=limbs([(f'M{s[0]},{s[1]} Q{e[0]:.1f},{e[1]:.1f} {h[0]:.1f},{h[1]:.1f}',w)],SK)
    a=[lerp(s[i],e[i],cutat) for i in(0,1)]; b=[lerp(e[i],h[i],cutat) for i in(0,1)]; p=[lerp(a[i],b[i],cutat) for i in(0,1)]
    d=f'M{s[0]},{s[1]} Q{a[0]:.1f},{a[1]:.1f} {p[0]:.1f},{p[1]:.1f}'; B='stroke-linecap="butt"'; c=lambda r,f:f'<circle cx="{s[0]}" cy="{s[1]}" r="{r}" fill="{f}"/>'
    g+=c(sw/2+W,O)+P(d,w=sw+2*W,x=B)+c(sw/2,col)+P(d,s=col,w=sw,x=B)
    # hem line closes the sleeve
    l=math.hypot(b[0]-a[0],b[1]-a[1]) or 1; nx,ny=-(b[1]-a[1])/l*(sw/2+3),(b[0]-a[0])/l*(sw/2+3)
    if pat: g+=c(sw/2,f'url(#{pat})')+P(d,s=f'url(#{pat})',w=sw,x=B)
    return g+P(f'M{p[0]-nx:.1f},{p[1]-ny:.1f} L{p[0]+nx:.1f},{p[1]+ny:.1f}')
PROPS={}  # held things a reel adds: name -> drawing, upright, with the fist at 0,0
# ---- faces ----
EX={ # ry,dx,dy,lidL,lidR,pr, brows
 'cheeky':(38,9,2,18,30,20,'M-88,-50 Q-55,-66 -20,-46','M36,-70 Q70,-92 100,-66'),
 'innocent':(45,0,-3,0,0,26,'M-86,-62 Q-50,-88 -22,-70','M38,-70 Q66,-88 100,-62'),
 'thinking':(38,12,-15,8,8,19,'M-86,-54 Q-52,-62 -20,-46','M36,-76 Q70,-94 100,-70'),
 'shocked':(47,0,0,0,0,12,'M-88,-56 Q-52,-80 -20,-62','M36,-64 Q68,-84 102,-58'),
 'sulking':(34,-12,4,22,22,18,'M-90,-54 Q-52,-52 -18,-30','M34,-30 Q68,-52 104,-54'),
 'proud':(36,0,-2,20,20,20,'M-88,-60 Q-52,-84 -20,-64','M36,-64 Q68,-84 102,-60'),
 'plain':(38,0,0,8,8,21,'M-86,-56 Q-52,-74 -22,-58','M38,-58 Q68,-74 100,-56'),
 'laughing':None}
def eyes(e,blink,look,brow=O):
    br=lambda a,b:P(a,s=brow,w=15)+P(b,s=brow,w=15)
    if e=='laughing': return P('M-84,12 Q-50,-34 -16,12',w=10)+P('M34,12 Q66,-34 98,12',w=10)+br('M-88,-54 Q-52,-80 -20,-60','M36,-60 Q68,-80 102,-54')
    ry,dx,dy,l1,l2,pr,a,b=EX[e]
    if look: dx,dy=look
    f=lambda l:l+(1.72*ry-l)*blink
    return eye(-50,35,ry,dx,dy,f(l1),pr)+eye(66,32,ry,dx,dy,f(l2),pr)+br(a,b)
def mouth(o,w,gap=False,cx=16,y=78,smile=0):
    """o = how open 0..1, w = rounded 0 .. wide 1"""
    if o<.1:
        return P(f'M{cx-30},{y+6-smile*6} Q{cx},{y+8+smile*14} {cx+30},{y+6-smile*6}')
    hw=20+26*w+6*o; top=y-5*o; bot=y+12+40*o; c=uid(); s=smile*8
    d=f'M{cx-hw:.1f},{top+4-s:.1f} Q{cx},{top-3+s:.1f} {cx+hw:.1f},{top+4-s:.1f} Q{cx+hw*.86:.1f},{bot:.1f} {cx},{bot:.1f} Q{cx-hw*.86:.1f},{bot:.1f} {cx-hw:.1f},{top+4-s:.1f} Z'
    g=f'<clipPath id="{c}"><path d="{d}"/></clipPath><g clip-path="url(#{c})"><rect x="-120" y="0" width="300" height="200" fill="#6B1620"/><ellipse cx="{cx}" cy="{bot+2:.1f}" rx="{hw*.6:.1f}" ry="{6+12*o:.1f}" fill="#E8707A"/>'
    g+=f'<path d="M{cx-60},{top-20} h120 v{25+7*o:.1f} h-120 Z" fill="#fff"/>'+(f'<rect x="{cx+2}" y="{top-20:.1f}" width="9" height="{27+8*o:.1f}" fill="#6B1620"/>' if gap else '')
    return g+'</g>'+P(d)
def shut(e,m):  # resting mouth for each expression
    if e in('cheeky','laughing','shocked'):
        f=D['face'](e); k=f.index('<clipPath',f.rindex('stroke-width="15"')); return f[k:f.rindex('<path')]
    return {'innocent':P('M-10,80 Q12,96 36,80'),'thinking':P('M-14,86 Q14,72 48,82'),'sulking':P('M-18,94 Q12,70 46,92')+P('M0,106 Q14,101 28,106',w=5),'proud':P('M-18,78 Q18,102 54,74'),'plain':P('M-14,82 Q14,90 42,82')}[e]
NOSE=P('M4,24 Q-6,43 12,45 Q28,45 25,34',w=6)
def headbase(hd,cheek=.45):
    c=uid(); g=''
    for s in(-1,1): g+=f'<ellipse cx="{s*154}" cy="12" rx="31" ry="38" fill="{SK}" stroke="{O}" stroke-width="{W}"/>'+P(f'M{s*170},-4 Q{s*150},4 {s*160},30',s=SKD,w=6)
    return g+f'<clipPath id="{c}"><path d="{hd}"/></clipPath>'+P(hd,SK)+f'<g clip-path="url(#{c})"><path d="M-170,-60 C-130,60 -70,118 60,142 L-170,190 Z" fill="{SKD}" opacity=".55"/><path d="M-150,-60 C-60,-52 40,-70 150,-50 L150,-180 L-150,-180Z" fill="{SKD}" opacity=".55"/><ellipse cx="-92" cy="58" rx="24" ry="15" fill="#D9664F" opacity="{cheek}"/><ellipse cx="112" cy="58" rx="20" ry="15" fill="#D9664F" opacity="{cheek}"/></g>'+P(hd)
KID='M-150,-20 C-150,-130 -80,-172 0,-172 C80,-172 150,-130 150,-20 C152,62 100,134 8,138 C-96,134 -152,62 -150,-20 Z'
MAN='M-148,-30 C-148,-140 -80,-176 0,-176 C80,-176 148,-140 148,-30 C152,60 128,142 66,164 C28,176 -28,176 -64,164 C-126,142 -152,60 -148,-30 Z'
_h=D['head']('innocent'); _a=_h.index('<path d="M-160,4'); _b=_h.index('<g><',_a) if '<g><' in _h[_a:] else None
KHAIR=P('M-160,4 C-194,-70 -180,-165 -104,-202 C-64,-224 -22,-228 4,-218 C6,-256 44,-284 92,-266 C66,-258 54,-240 60,-216 C130,-206 186,-126 160,4 C150,-8 146,-30 142,-58 C132,-74 122,-92 116,-112 C104,-96 90,-88 70,-84 C74,-100 70,-114 60,-128 C36,-98 0,-84 -42,-80 C-30,-94 -28,-108 -34,-122 C-62,-90 -100,-72 -138,-62 C-146,-40 -150,-16 -160,4 Z',D['HR'])+P('M-122,-150 C-96,-184 -60,-196 -28,-194',s=D['HRL'],w=12)+P('M92,-172 C116,-156 130,-134 136,-112',s=D['HRL'],w=10)
def fc(st,brow=O,extra='',gap=False,over=''):
    e=st['e']; o,w=st.get('m',(0,0)); t=st.get('turn',0)
    talk=mouth(o,w,gap,smile={'cheeky':1,'laughing':1,'proud':.6,'innocent':.3}.get(e,0)) if st.get('talk') else mouth({'cheeky':.45,'laughing':.85}[e],.85,smile=1) if not gap and e in('cheeky','laughing') else shut(e,0)   # the gap tooth is Kunjappi's alone
    return f'<g transform="translate({t*15:.1f},0)">{eyes(e,st.get("blink",0),st.get("look"),brow)}{talk}{extra}{NOSE}{over}</g>'
def wrap(st,neck,inner): return f'<g transform="translate(0,{st.get("nod",0):.1f}) rotate({st.get("tilt",0):.1f},0,{neck})">{inner}</g>'
def arms(st,sh,col,pat,**k):
    g=''
    for side,(e,h,kind,rot,fl) in zip((-1,1),st['arms']):
        a=arm((side*sh[0],sh[1]),e,h,col,pat,**k)
        if kind=='glass':
            a+=f'<g transform="translate({h[0]:.1f},{h[1]:.1f})">'+P('M-24,-74 L26,-74 L20,20 L-18,20 Z','#C9D3DA')+P('M-12,-62 L-8,8',s='#fff',w=7)+f'<ellipse cx="1" cy="-74" rx="25" ry="7" fill="#A8652F" stroke="{O}" stroke-width="5"/></g>'+hand('fist',h[0],h[1],0,-side)
        elif kind=='phone':
            a+=f'<g transform="translate({h[0]:.1f},{h[1]:.1f}) rotate({rot:.1f})">'+P('M-30,-96 Q-30,-106 -20,-106 L20,-106 Q30,-106 30,-96 L30,14 L-30,14 Z','#23242E')+'<rect x="-22" y="-94" width="44" height="92" rx="3" fill="#7FD3F0"/></g>'+hand('fist',h[0],h[1],0,-side)
        elif kind in PROPS: a+=f'<g transform="translate({h[0]:.1f},{h[1]:.1f}) rotate({rot:.1f})">{PROPS[kind]}</g>'+hand('fist',h[0],h[1],0,-side)
        else: a+=hand(kind,h[0],h[1],rot,fl)
        g+=a
    return g
# ---- Tintumon ----
_src=_s[_s.index('def figure('):_s.index('def page(')]
_src=_src.replace("def figure(e,pose='hero',legs=True):","def kidbody(st):\n    legs=True; pose='x'")
_i=_src.index("    if pose=='hero':\n"); _src=_src[:_i]+"    return g,k\n"
_src=_src.replace("            g+=limbs([(f'M{x},-270","            g+=f'<g transform=\"translate(0,{-st[\"legs\"][s>0]:.1f})\">'\n            g+=limbs([(f'M{x},-270",1)
_src=_src.replace("s='#F6F1E6',w=5)\n        # plaster","s='#F6F1E6',w=5)+'</g>'\n        # plaster",1)
_src=_src.replace("""g+='<g transform="translate(-46,-178) rotate(-18)">'""","""g+=f'<g transform="translate(-46,{-178-st["legs"][0]:.1f}) rotate(-18)">'""",1)
exec(_src,D); assert "+'</g>'\n        # plaster" in _src and 'st["legs"][0]' in _src
REST=((( -128,-440),(-126,-352),'relax',184,1),((128,-440),(126,-352),'relax',176,-1))
def tintu(st):
    st={'legs':(0,0),'arms':REST,**st}; g,k=D['kidbody'](st)
    g+=arms(st,(98,-530),D['SH'],k)
    return g+wrap(st,-580,f'<g transform="translate(0,-705)">{headbase(KID)}{KHAIR}{fc(st,gap=True)}</g>')
# ---- Achan: same ears, nose and family curl (thinning), moustache, orange shirt, white mundu ----
AREST=(((-165,-690),(-160,-545),'relax',184,1),((165,-690),(160,-545),'relax',176,-1))
SHA,SHAD='#E98B4A','#C96C31'
def achan(st):
    st={'legs':(0,0),'arms':AREST,**st}; g=''; c=uid(); k=uid()
    for s in(-1,1):
        x=s*52; g+=f'<g transform="translate(0,{-st["legs"][s>0]:.1f})">'+limbs([(f'M{x},-90 L{x+s*4},-28',42)],SK)+P(f'M{x-32+s*8},-22 Q{x+s*8},-50 {x+34+s*8},-22 Q{x+46+s*10},-4 {x+34+s*10},-2 L{x-32+s*6},-2 Q{x-44+s*6},-6 {x-32+s*8},-22 Z',SK)+P(f'M{x-28+s*8},-26 Q{x+s*8},-50 {x+30+s*8},-26',s='#5A3322',w=14)+P(f'M{x-38+s*8},-2 H{x+42+s*8}',s='#5A3322',w=10)+'</g>'
    md='M-116,-500 L116,-500 L134,-84 Q0,-62 -134,-84 Z'
    g+=P(md,'#FBF7EC')+P('M30,-498 Q48,-280 34,-76',s='#D9CFB8',w=6)+P('M-60,-400 Q-70,-240 -76,-90 M84,-380 Q94,-240 96,-92',s='#E6DEC9',w=6)+P('M-131,-108 Q0,-86 131,-108',s='#2F7D5B',w=13)+P('M34,-498 Q56,-290 44,-88',s='#2F7D5B',w=9)+P(md)
    sh='M-42,-830 L42,-830 Q112,-818 130,-776 L120,-640 L126,-462 Q60,-440 0,-440 Q-60,-440 -126,-462 L-120,-640 L-130,-776 Q-112,-818 -42,-830 Z'
    g+=f'<clipPath id="{c}"><path d="{sh}"/></clipPath><pattern id="{k}" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M12,0V40" stroke="{SHAD}" stroke-width="5" opacity=".55"/></pattern>'
    g+=P(sh,SHA)+f'<g clip-path="url(#{c})"><rect x="-140" y="-840" width="280" height="420" fill="url(#{k})"/><path d="M-140,-840 h56 Q-66,-600 -58,-420 h-90Z" fill="{SHAD}" opacity=".5"/></g>'+P(sh)
    g+=P('M0,-790 L0,-444',s=SHAD,w=6)+''.join(f'<circle cx="0" cy="{y}" r="6" fill="#fff" stroke="{O}" stroke-width="3"/>' for y in(-740,-670,-600,-530))
    g+=P('M34,-720 h52 v52 q-26,16 -52,0 Z',SHA,w=5)
    g+=limbs([('M0,-836 L0,-806',54)],SKD)+P('M-44,-832 L-2,-790 L-42,-764 L-70,-808 Z','#F4B07C')+P('M44,-832 L2,-790 L42,-764 L70,-808 Z','#F4B07C')
    g+=arms(st,(118,-772),SHA,k,w=40,sw=68)
    hair=P('M-158,2 C-184,-80 -166,-168 -96,-192 C-40,-212 60,-212 104,-190 C166,-166 184,-80 158,2 C148,-14 144,-46 138,-76 C128,-112 96,-134 62,-140 C10,-148 -50,-138 -84,-122 C-116,-108 -136,-80 -140,-56 C-144,-30 -150,-14 -158,2 Z',D['HR'])+P('M8,-198 C10,-226 36,-242 64,-230 C48,-226 42,-214 46,-196',D['HR'])+P('M-150,-40 L-146,-74 M150,-40 L146,-74',s='#8B8798',w=8)
    mus=P('M14,52 C-6,44 -40,48 -62,74 C-36,78 -8,76 14,66 C36,76 66,78 92,74 C70,48 34,44 14,52 Z',D['HR'])
    face=f'<g transform="translate(0,10)">{fc({**st},over=mus)}</g>'
    # mouth sits a little lower, under the moustache
    return g+wrap(st,-820,f'<g transform="translate(0,-990)">{headbase(MAN,.25)}{hair}{face}</g>')
# ---- Achamma: white hair, bun, round glasses, set-mundu ----
GREST=(((-135,-450),(-120,-365),'relax',184,1),((135,-450),(120,-365),'relax',176,-1))
def achamma(st):
    st={'legs':(0,0),'arms':GREST,**st}; g=''; CR,CRD,GO='#FBF3DF','#DCCDA8','#D9A130'
    for s in(-1,1):
        x=s*42; g+=f'<g transform="translate(0,{-st["legs"][s>0]:.1f})">'+P(f'M{x-28+s*6},-20 Q{x+s*6},-46 {x+30+s*6},-20 Q{x+38+s*8},-4 {x+28+s*8},-2 L{x-28+s*6},-2 Q{x-38+s*4},-6 {x-28+s*6},-20 Z',SK)+P(f'M{x-32+s*6},-2 H{x+36+s*6}',s='#3B4668',w=9)+'</g>'
    sk='M-100,-400 L100,-400 Q124,-220 130,-44 Q0,-22 -130,-44 Q-124,-220 -100,-400 Z'
    g+=P(sk,CR)+P('M-20,-390 Q-30,-200 -34,-36 M50,-390 Q62,-200 70,-40',s=CRD,w=6)+P('M-128,-66 Q0,-44 128,-66',s=GO,w=14)+P(sk)
    bl='M-36,-590 L36,-590 Q96,-580 112,-540 L104,-440 L108,-376 Q0,-352 -108,-376 L-104,-440 L-112,-540 Q-96,-580 -36,-590 Z'
    g+=P(bl,'#8E3148')+limbs([('M0,-596 L0,-574',46)],SKD)+P('M-34,-590 Q0,-548 34,-590',SKD)
    dr='M-108,-376 L-104,-440 Q-40,-470 30,-592 L78,-586 Q100,-578 106,-556 Q60,-420 -30,-362 Q-70,-364 -108,-376 Z'
    g+=P(dr,CR)+P('M-86,-392 Q0,-440 58,-580',s=GO,w=10)+P(dr)+P('M-108,-376 Q0,-350 108,-376')
    g+=arms(st,(102,-536),'#8E3148',None,w=34,sw=56)
    WH,WHD='#EFECE8','#BDB8B6'
    bun=f'<circle cx="104" cy="-172" r="52" fill="{WH}" stroke="{O}" stroke-width="{W}"/>'+P('M80,-190 Q104,-212 130,-186 M84,-160 Q106,-180 128,-158',s=WHD,w=6)
    hair=P('M-158,6 C-190,-80 -168,-190 0,-196 C168,-190 190,-80 158,6 C150,-40 120,-110 4,-150 C-112,-110 -150,-40 -158,6 Z',WH)+P('M-128,-84 Q-90,-138 -20,-164 M128,-84 Q94,-138 28,-164',s=WHD,w=7)
    wr=P('M-108,34 q8,12 20,16 M124,34 q-8,12 -20,16 M-28,62 q-10,14 -6,28 M62,62 q10,14 6,28',s=SKD,w=5)
    gl=''.join(f'<circle cx="{x}" cy="2" r="52" fill="#fff" fill-opacity=".12" stroke="#5B3A7A" stroke-width="8"/>' for x in(-50,66))+P('M2,-2 Q8,-10 14,-2',s='#5B3A7A',w=8)
    ear=''.join(f'<circle cx="{s*156}" cy="50" r="10" fill="{GO}" stroke="{O}" stroke-width="4"/>' for s in(-1,1))
    return g+wrap(st,-585,f'<g transform="translate(0,-715)">{bun}{headbase(KID,.35)}{hair}{ear}{fc(st,brow="#8F8A8A",extra=wr,over=gl)}</g>')
# ---- the house ----
def room():
    R=lambda x,y,w,h,f,s=O,sw=W,rx=0:f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{s}" stroke-width="{sw}"/>'
    g=R(-400,-700,2700,1900,'#F8E3BC','none')+R(-400,1000,2700,190,'#EBCB95','none')+R(-400,985,2700,16,'#C99A5B','none')
    g+=R(-400,1190,2700,900,'#A9442F','none')+R(-400,1176,2700,22,'#7E2F20','none')
    for i in range(1,8): g+=P(f'M-400,{1198+i*i*13} H2300',s='#8F3525',w=4)
    for i in range(-8,24): g+=P(f'M{300+(i*150-300)*.9:.0f},1198 L{800+(i*150-800)*2.2:.0f},2090',s='#8F3525',w=4)
    # doorway to the sit-out on the left
    g+=R(-190,420,330,770,'#8A5A33')+R(-150,460,250,730,'#BFE3EE')+f'<path d="M-150,960 Q-60,900 100,950 V1190 H-150Z" fill="#6FAE5B"/>'+P('M-150,960 Q-60,900 100,950',s='#4E8A44',w=6)
    g+=limbs([('M-40,955 Q-60,760 -20,620',20)],'#9A6B40')+''.join(P(f'M-20,620 Q{-20+dx*.6:.0f},{620+dy-40} {-20+dx},{620+dy}',s='#3F8A4A',w=16) for dx,dy in((-110,50),(-90,-20),(-40,-90),(50,-90),(100,-10),(110,60)))
    g+=R(-190,420,330,40,'#6E4526')+P('M-150,1190 V460 H100 V1190')
    # clock, photo of the house's garden, sofa
    g+=R(770,380,250,180,'#6E4526')+R(792,402,206,136,'#BFE3EE',sw=5)+'<path d="M795,500 Q860,450 995,505 V535 H795Z" fill="#6FAE5B"/><circle cx="950" cy="438" r="18" fill="#F7C948"/>'+P('M850,515 V470 L888,440 L926,470 V515 Z','#E98B4A',w=5)
    g+=R(330,900,760,150,'#A56A3A',rx=22)
    for i in range(3): g+=R(356+i*238,870,232,170,'#3E8C84',rx=30)
    g+=R(320,1040,780,90,'#2F736C',rx=26)
    for x in(300,1060): g+=R(x,980,62,190,'#8A5A33',rx=18)
    for x in(312,1072): g+=R(x,1165,38,46,'#5E3A20')
    # window frame and the view: a compound wall and, right behind it, Achan's old school
    c='vw'; g+=R(1262,470,456,470,'#8A5A33')+f'<clipPath id="{c}"><rect x="1290" y="498" width="400" height="414"/></clipPath><g clip-path="url(#{c})"><rect x="1290" y="498" width="400" height="414" fill="#BFE3EE"/><ellipse cx="1340" cy="545" rx="50" ry="17" fill="#fff"/><ellipse cx="1650" cy="560" rx="46" ry="15" fill="#fff"/>'
    g+=P('M1310,660 L1490,575 L1670,660 Z','#C8553D')+R(1330,660,320,190,'#FFE08A')+R(1348,672,284,54,'#2F4FA8',sw=5)+'<text x="1490" y="713" font-size="40" font-weight="700" fill="#fff" text-anchor="middle">സ്കൂൾ</text>'
    for x in(1350,1560): g+=R(x,746,66,60,'#6FB3C8',sw=5)+P(f'M{x+33},746 v60',w=5)
    g+=R(1456,744,68,110,'#8A5A33',sw=5)
    g+=R(1270,818,440,110,'#C98F6B')+''.join(P(f'M1270,{y} H1710',s='#A56E4E',w=4) for y in(848,878))+''.join(P(f'M{1290+i*56+(j%2)*28},{820+j*30} v28',s='#A56E4E',w=4) for j in range(3) for i in range(8))+R(1270,808,440,20,'#E2B08E',sw=5)+'</g>'
    g+=R(1290,498,400,414,'none')
    return g
def curtains(t,bell=0):
    """t: 0 closed .. 1 open"""
    g=''
    for s in(-1,1):
        o=1258 if s<0 else 1722; w=lerp(238,66,t); x0,x1=(o,o+w) if s<0 else (o-w,o)
        d=f'M{x0:.1f},462 H{x1:.1f} L{x1+s*-4*(1-t):.1f},958 Q{(x0+x1)/2:.1f},{972:.1f} {x0:.1f},958 Z'
        g+=P(d,'#D9657A')+''.join(P(f'M{lerp(x0,x1,f):.1f},470 V956',s='#B84A60',w=6) for f in(.2,.4,.6,.8))+P(d)
    return g+limbs([('M1236,456 H1744',14)],'#6E4526')

# ---- Amma: maxi with little flowers, kitchen towel on the shoulder, long plait ----
MREST=(((-150,-590),(-138,-470),'relax',184,1),((150,-590),(138,-470),'relax',176,-1))
MFOLD=(((-190,-560),(52,-560),'fist',0,1),((190,-530),(-52,-525),'fist',0,1))
def amma(st):
    st={'legs':(0,0),'arms':MREST,**st}; g=''; c=uid(); k=uid(); V,VD='#7E57A8','#5F3E86'
    g+=limbs([('M96,-790 Q150,-700 132,-600 Q124,-540 140,-500',34)],D['HR'])+P('M112,-740 l32,-10 M118,-690 l32,-6 M112,-640 l34,0 M108,-590 l32,4',s=D['HRL'],w=6)+P('M124,-520 h30',s='#D9657A',w=16)
    for s in(-1,1):
        x=s*42; g+=f'<g transform="translate(0,{-st["legs"][s>0]:.1f})">'+P(f'M{x-28+s*6},-20 Q{x+s*6},-46 {x+30+s*6},-20 Q{x+38+s*8},-4 {x+28+s*8},-2 L{x-28+s*6},-2 Q{x-38+s*4},-6 {x-28+s*6},-20 Z',SK)+P(f'M{x-32+s*6},-2 H{x+36+s*6}',s='#2F7D5B',w=9)+'</g>'
    b='M-38,-750 L38,-750 Q100,-740 118,-698 L106,-560 Q112,-300 138,-46 Q0,-22 -138,-46 Q-112,-300 -106,-560 L-118,-698 Q-100,-740 -38,-750 Z'
    fl=''.join(f'<circle cx="{25+7*math.cos(a*1.2566):.1f}" cy="{25+7*math.sin(a*1.2566):.1f}" r="5" fill="#F3C6DD"/>' for a in range(5))+'<circle cx="25" cy="25" r="4" fill="#F7C948"/>'
    g+=f'<clipPath id="{c}"><path d="{b}"/></clipPath><pattern id="{k}" width="62" height="62" patternUnits="userSpaceOnUse">{fl}</pattern>'
    g+=P(b,V)+f'<g clip-path="url(#{c})"><rect x="-150" y="-760" width="300" height="740" fill="url(#{k})"/><path d="M-150,-760 h50 Q-70,-400 -90,-20 h-70Z" fill="{VD}" opacity=".45"/><path d="M-150,-80 Q0,-52 150,-80 V0 H-150Z" fill="#F3C6DD"/></g>'+P('M-30,-420 Q-40,-200 -44,-60 M40,-400 Q52,-200 58,-60',s=VD,w=6)+P(b)
    g+=limbs([('M0,-756 L0,-734',48)],SKD)+P('M-36,-750 Q0,-700 36,-750',SKD)+P('M-44,-748 Q0,-684 44,-748',s='#F3C6DD',w=10)
    a=arms(st,(106,-694),V,k,w=36,sw=60)
    tw=P('M-104,-742 Q-78,-762 -46,-748 L-40,-600 L-108,-596 Z','#FBF7EC')+P('M-106,-622 L-42,-626 M-106,-644 L-42,-648',s='#D9543F',w=7)
    hair=P('M-158,24 C-192,-80 -168,-192 0,-198 C168,-192 192,-80 158,24 C150,-34 128,-104 10,-152 C-108,-112 -150,-40 -158,24 Z',D['HR'])+P('M-122,-96 Q-88,-142 -26,-166 M122,-96 Q92,-140 38,-164',s=D['HRL'],w=9)
    ear=''.join(f'<circle cx="{s*156}" cy="52" r="10" fill="#D9A130" stroke="{O}" stroke-width="4"/>' for s in(-1,1))
    lash=''.join(P(q,w=6) for q in('M-82,-14 l-14,-10 M-86,2 l-15,-4','M95,-14 l14,-10 M99,2 l15,-4')) if st['e']!='laughing' else ''
    return g+tw+a+wrap(st,-745,f'<g transform="translate(0,-876)">{headbase(KID,.4)}{hair}{ear}{fc(st,extra=lash)}</g>')
# ---- delivery man: plain red cap and T-shirt, no brand, a parcel in both hands ----
def courier(st):
    st={'legs':(0,0),**st}; g=''; c=uid(); C,CD='#D64533','#A93225'
    for s in(-1,1):
        x=s*50; g+=f'<g transform="translate(0,{-st["legs"][s>0]:.1f})">'+limbs([(f'M{x},-430 L{x+s*6},-46',62)],'#3B4668')+P(f'M{x-30+s*4},-48 Q{x+s*6},-32 {x+32+s*4},-48 Q{x+48+s*14},-36 {x+46+s*14},-4 L{x-42+s*14},-4 Q{x-44+s*12},-34 {x-30+s*4},-48 Z','#F6F1E6')+'</g>'
    sh='M-42,-810 L42,-810 Q110,-798 126,-756 L116,-620 L120,-430 Q60,-408 0,-408 Q-60,-408 -120,-430 L-116,-620 L-126,-756 Q-110,-798 -42,-810 Z'
    g+=f'<clipPath id="{c}"><path d="{sh}"/></clipPath>'+P(sh,C)+f'<g clip-path="url(#{c})"><path d="M-140,-820 h56 Q-66,-580 -58,-390 h-90Z" fill="{CD}" opacity=".5"/></g>'+P(sh)
    g+=limbs([('M0,-816 L0,-794',52)],SKD)+P('M-40,-812 Q0,-762 40,-812',SKD)+P('M-46,-810 Q0,-748 46,-810',s='#F6F1E6',w=10)
    j=st.get('box',0)
    g+=f'<g transform="translate(0,{j:.1f})">'+P('M-120,-640 H120 V-480 H-120 Z','#C9935A')+P('M-120,-640 L-96,-672 H144 L120,-640 Z','#DDAE78')+P('M120,-640 L144,-672 V-510 L120,-480 Z','#A8743F')+P('M-16,-640 H16 V-560 H-16 Z','#F1DDB8',w=5)+P('M-94,-520 h54 M-94,-502 h34',s='#7A4F28',w=6)+'</g>'
    for s in(-1,1): g+=arm((s*114,-752),(s*205,-600),(s*128,-545+j),C,None,w=38,sw=66)+hand('fist',s*122,-545+j,0,-s)
    hair=P('M-154,8 C-170,-50 -160,-90 -146,-104 L146,-104 C160,-90 170,-50 154,8 C146,-16 140,-40 136,-62 L-136,-62 C-140,-40 -146,-16 -154,8 Z',D['HR'])
    cap=P('M-156,-74 C-160,-196 -70,-226 6,-226 C90,-226 164,-196 156,-74 Q0,-112 -156,-74 Z',C)+P('M-150,-84 Q0,-122 150,-84 L176,-52 Q10,-96 -168,-52 Z',CD)+P('M4,-226 V-112',s=CD,w=6)+f'<circle cx="4" cy="-228" r="10" fill="{CD}" stroke="{O}" stroke-width="5"/>'
    beard=''.join(f'<circle cx="{x}" cy="{y}" r="3.4" fill="#3A2A20" opacity=".55"/>' for x,y in((-30,118),(-10,128),(12,132),(36,130),(58,120),(-48,104),(76,104),(2,142),(26,144)))
    return g+wrap(st,-800,f'<g transform="translate(0,-962)">{headbase(MAN,.3)}{hair}{cap}{fc(st,extra=beard)}</g>')

# ---- Friends and teacher, approved 2027-01-01: Ammini (friend), Pappan (buddy), Teacher ----
def band(st,side,col,face=None):   # something worn on the wrist, set across the forearm
    e,h=st['arms'][side][:2]; l=math.hypot(h[0]-e[0],h[1]-e[1]) or 1; u=((e[0]-h[0])/l,(e[1]-h[1])/l); x,y=h[0]+u[0]*36,h[1]+u[1]*36; r=math.degrees(math.atan2(u[1],u[0]))+90
    return f'<g transform="translate({x:.1f},{y:.1f}) rotate({r:.1f})">'+P('M-21,-8 H21 V8 H-21 Z',col,w=5)+(f'<circle r="14" fill="{face}" stroke="{O}" stroke-width="5"/>'+P('M0,-7 V0 H5',w=3) if face else '')+'</g>'
# Kunjappi's best friend: same school, everything neat where his is not. Fringe, two folded plaits with ribbons, watch, two pens
def friend(st):
    st={'legs':(0,0),'arms':REST,**st}; g=''; c=uid(); k=uid(); MR,MRD,SH,SHD='#7A2B3F','#5B1D2E','#7CC7B8','#57A495'; BL,BLD='#5B7FD0','#3F5FA8'
    g+=P('M-118,-530 Q-124,-560 -88,-562 L88,-562 Q124,-560 118,-530 L126,-376 Q126,-354 100,-354 L-100,-354 Q-126,-354 -126,-376 Z',BLD)
    for s in(-1,1):
        x=s*42; g+=f'<g transform="translate(0,{-st["legs"][s>0]:.1f})">'+limbs([(f'M{x},-250 L{x+s*4},-50',42)],SK)+P(f'M{x-24+s*4},-136 Q{x+s*4},-128 {x+24+s*4},-136 L{x+22+s*4},-34 L{x-22+s*4},-34 Z','#F6F1E6')+P(f'M{x-23+s*4},-122 Q{x+s*4},-114 {x+23+s*4},-122',s=MR,w=6)
        g+=P(f'M{x-25+s*2},-44 Q{x+s*6},-26 {x+25+s*6},-44 Q{x+40+s*16},-34 {x+40+s*16},-4 L{x-36+s*16},-4 Q{x-38+s*14},-32 {x-25+s*2},-44 Z','#2D2A38')+P(f'M{x-20+s*5},-36 Q{x+s*6},-48 {x+22+s*5},-36',s='#2D2A38',w=9)+P(f'M{x-32+s*16},-12 h68',s='#F6F1E6',w=5)+'</g>'
    sk='M-84,-366 L84,-366 L124,-206 L84,-194 L44,-202 L0,-190 L-44,-202 L-84,-194 L-124,-206 Z'
    g+=P(sk,MR)+P('M-54,-350 L-84,-200 M-26,-350 L-44,-206 M0,-350 V-196 M26,-350 L44,-206 M54,-350 L84,-200',s=MRD,w=5)+P(sk)
    sh='M-34,-584 L34,-584 Q90,-574 104,-536 L92,-430 L92,-356 Q46,-342 0,-342 Q-46,-342 -92,-356 L-92,-430 L-104,-536 Q-90,-574 -34,-584 Z'
    g+=f'<clipPath id="{c}"><path d="{sh}"/></clipPath><pattern id="{k}" width="34" height="34" patternUnits="userSpaceOnUse"><path d="M17,0V34M0,17H34" stroke="{SHD}" stroke-width="4" opacity=".7"/></pattern>'
    g+=P(sh,SH)+f'<g clip-path="url(#{c})"><rect x="-120" y="-600" width="240" height="280" fill="url(#{k})"/><path d="M-120,-600 h44 Q-60,-440 -50,-320 h-80Z" fill="{SHD}" opacity=".5"/><path d="M-120,-600H120V-566Q0,-520 -120,-566Z" fill="{SHD}" opacity=".8"/></g>'+P(sh)
    g+=limbs([('M0,-590 L0,-570',42)],SKD)+''.join(P(f'M{x},-506 V-470',s=q,w=8) for x,q in((32,'#2F4FA8'),(46,'#D64533')))+P('M24,-486 h34 v32 q-17,12 -34,0 Z',SH,w=5)
    g+=P('M-8,-540 L10,-540 L18,-420 L2,-400 L-14,-420 Z',MR)+P('M-9,-500 L14,-484 M-12,-456 L17,-440',s='#EFA52F',w=7)+P('M-14,-560 L14,-560 L10,-536 L-10,-536 Z',MR)+P('M-34,-586 L-2,-556 L-32,-530 L-54,-566 Z','#A5DED2')+P('M34,-586 L2,-556 L32,-530 L54,-566 Z','#A5DED2')
    for s in(-1,1): g+=limbs([(f'M{s*70},-566 Q{s*80},-470 {s*78},-386',17)],BL)
    g+=arms(st,(96,-530),SH,k)+band(st,1,'#D9657A','#fff')
    HR,HL=D['HR'],D['HRL']; pl=''
    for s in(-1,1):   # a plait folded up into a loop, tied with a ribbon beside the ear
        pl+=limbs([(f'M{s*150},40 Q{s*214},72 {s*206},136 Q{s*196},182 {s*164},170 Q{s*138},154 {s*150},96',32)],HR)+P(f'M{s*178},58 l{s*18},-14 M{s*192},84 l{s*24},-8 M{s*190},112 l{s*28},2 M{s*186},138 l{s*22},14 M{s*166},150 l{s*4},24 M{s*136},124 l{s*22},-4',s=HL,w=6)
        pl+=f'<g transform="translate({s*158},52) rotate({s*12})">'+P('M0,0 L-42,-24 Q-52,0 -42,24 Z','#D9364F')+P('M0,0 L42,-24 Q52,0 42,24 Z','#D9364F')+'<circle r="12" fill="#D9364F" stroke="'+O+'" stroke-width="6"/></g>'
    hair=P('M-158,14 C-192,-80 -172,-196 0,-202 C172,-196 192,-80 158,14 C148,-10 144,-34 140,-58 Q122,-84 102,-92 L96,-110 L86,-95 Q40,-104 6,-102 L-2,-120 L-14,-102 Q-52,-102 -86,-93 L-96,-110 L-104,-90 Q-126,-82 -140,-58 C-144,-34 -148,-10 -158,14 Z',HR)+P('M-124,-112 C-100,-154 -60,-172 -22,-176 M58,-172 C96,-160 120,-136 130,-112',s=HL,w=10)
    lash=P('M-82,-14 l-13,-9 M95,-14 l13,-9',w=6) if st['e']!='laughing' else ''
    return g+wrap(st,-580,f'<g transform="translate(0,-705)">{headbase(KID,.55)}{hair}{pl}{fc(st,extra=lash)}</g>')
# the class teacher: cotton saree, bun with a pen stuck in it, oblong glasses, school badge
def teacher(st):
    st={'legs':(0,0),'arms':MREST,**st}; g=''; c=uid(); S_,SD,CR,BL='#4E9A63','#37754A','#FBF0D3','#B5512F'
    for s in(-1,1):
        x=s*40; g+=f'<g transform="translate(0,{-st["legs"][s>0]:.1f})">'+P(f'M{x-28+s*6},-20 Q{x+s*6},-46 {x+30+s*6},-20 Q{x+38+s*8},-4 {x+28+s*8},-2 L{x-28+s*6},-2 Q{x-38+s*4},-6 {x-28+s*6},-20 Z',SK)+P(f'M{x-32+s*6},-2 H{x+36+s*6}',s='#5A3322',w=9)+'</g>'
    bl='M-38,-750 L38,-750 Q100,-740 116,-698 L104,-580 L108,-500 H-108 L-104,-580 L-116,-698 Q-100,-740 -38,-750 Z'
    g+=P(bl,BL)
    sk='M-106,-520 Q0,-500 106,-520 Q124,-300 134,-44 Q0,-22 -134,-44 Q-124,-300 -106,-520 Z'
    g+=f'<clipPath id="{c}"><path d="{sk}"/></clipPath>'+P(sk,S_)+f'<g clip-path="url(#{c})"><path d="M-150,-530 h56 Q-80,-280 -92,-20 h-70Z" fill="{SD}" opacity=".5"/><path d="M-150,-92 Q0,-64 150,-92 V0 H-150Z" fill="{CR}"/><path d="M-150,-92 Q0,-64 150,-92 M-150,-74 Q0,-46 150,-74" fill="none" stroke="#C9872B" stroke-width="6"/></g>'+P('M-30,-500 L-42,-76 M0,-498 L-6,-74 M30,-500 L30,-76',s=SD,w=6)+P(sk)
    g+=limbs([('M0,-756 L0,-734',48)],SKD)+P('M-36,-750 Q0,-700 36,-750',SKD)
    dr='M-108,-520 L-106,-584 Q-20,-622 44,-752 L96,-740 Q112,-728 116,-700 Q84,-566 -10,-496 Q-60,-500 -108,-520 Z'
    g+=P(dr,S_)+P('M-104,-572 Q-4,-614 62,-746',s=CR,w=13)+P('M-60,-520 Q40,-580 92,-720',s=SD,w=5)+P(dr)
    g+=P('M-52,-640 H-8 V-584 H-52 Z','#fff',w=5)+f'<circle cx="-30" cy="-620" r="8" fill="{SK}" stroke="{O}" stroke-width="3"/>'+P('M-44,-598 h28',s='#2F4FA8',w=5)
    g+=arms(st,(104,-694),BL,None,w=36,sw=60)+band(st,1,'#D9A130')
    HR,HL=D['HR'],D['HRL']
    bun=limbs([('M-18,-246 L148,-162',12)],'#4F7FE0')+limbs([('M-18,-246 L2,-236',12)],'#D64533')+f'<circle cx="62" cy="-206" r="52" fill="{HR}" stroke="{O}" stroke-width="{W}"/>'+P('M34,-224 Q62,-248 92,-222 M40,-196 Q62,-216 88,-194',s=HL,w=7)
    hair=P('M-158,24 C-192,-80 -168,-192 0,-198 C168,-192 192,-80 158,24 C150,-30 134,-92 62,-140 C-30,-120 -128,-70 -158,24 Z',HR)+P('M-116,-98 Q-60,-142 40,-160',s='#BDB8B6',w=10)+P('M-96,-128 Q-50,-158 20,-172 M118,-92 Q100,-130 74,-150',s=HL,w=8)
    gl=''.join(P(f'M{x-50},-34 H{x+50} Q{x+56},-34 {x+55},-24 L{x+48},30 Q{x+46},40 {x+36},40 H{x-36} Q{x-46},40 {x-48},30 L{x-55},-24 Q{x-56},-34 {x-50},-34 Z','#fff',s='#2A1914',w=8,x='fill-opacity=".14"') for x in(-50,66))+P('M4,-14 Q8,-20 12,-14',w=8)
    ear=''.join(f'<circle cx="{s*156}" cy="52" r="9" fill="#D9A130" stroke="{O}" stroke-width="4"/>' for s in(-1,1))
    line=P('M-104,70 q6,12 16,16 M122,70 q-6,12 -16,16',s=SKD,w=5)
    return g+wrap(st,-745,f'<g transform="translate(0,-876)">{bun}{headbase(KID,.3)}{hair}{ear}{fc(st,extra=line,over=gl)}</g>')
# the other friend: curly hair, believes everything he hears, green bag and a steel water bottle
import re as _re
def buddy(st):
    st={'legs':(0,0),'arms':REST,**st}; g,k=D['kidbody'](st); DK,DKD='#9A5F38','#7C4828'
    for u in(limbs([('M120,-390 L226,-590',26)],'#3B4668'),limbs([('M228,-594 L252,-640 Q272,-684 302,-664 Q318,-650 306,-630',12)],'#9A5B2C'),'<circle cx="38" cy="-452" r="7" fill="#2F4FA8"/><circle cx="47" cy="-444" r="3.5" fill="#2F4FA8"/>'): assert u in g; g=g.replace(u,'')
    g,n=_re.subn(r'<g transform="translate\(-46,[^>]*rotate\(-18\)">.*?</g>','',g); assert n==1
    tie=P('M-9,-500 L16,-484 M-13,-456 L20,-440',s=D['BG'],w=7); assert tie in g; g=g.replace(tie,'@TIE@').replace('#EFA52F','#6FAE5B').replace('#C97F17','#4C8540').replace('@TIE@',tie)
    g=P('M122,-470 h44 v96 q0,12 -12,12 h-20 q-12,0 -12,-12 Z','#C9D3DA')+P('M130,-494 h28 v24 h-28 Z','#8E9AA3')+P('M134,-456 v70',s='#fff',w=7)+g
    g+=arms(st,(98,-530),D['SH'],k)
    HR,HL=D['HR'],D['HRL']; pts=[(-150,-34,34),(-158,-88,38),(-132,-142,42),(-88,-184,44),(-34,-206,46),(24,-210,46),(80,-190,44),(126,-148,42),(156,-92,38),(150,-36,34),(-108,-108,32),(-56,-128,32),(0,-134,32),(56,-128,32),(108,-108,32)]
    h=''.join(f'<circle cx="{x}" cy="{y}" r="{r+W}" fill="{O}"/>' for x,y,r in pts)+''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{HR}"/>' for x,y,r in pts)+f'<path d="M-130,-110 Q0,-230 130,-110 L96,-110 Q0,-150 -96,-110 Z" fill="{HR}"/>'
    h+=''.join(P(f'M{x-r*.5:.0f},{y+r*.1:.0f} q{r*.1:.0f},-{r*.6:.0f} {r*.7:.0f},-{r*.55:.0f}',s=HL,w=7) for x,y,r in pts[1:9])
    g+=wrap(st,-580,f'<g transform="translate(0,-705)">{headbase(KID,.3)}{h}{fc(st)}</g>')
    return g.replace(SK,DK).replace(SKD,DKD)

# ---- clinic nurse (2027-01-02): white tunic with teal trim, badge, top bun with a teal band. No cross emblem ----
def nurse(st):
    st={'legs':(0,0),'arms':MREST,**st}; g=''; c=uid(); V,VD,TL='#FBFBF8','#CFDCE2','#2F9C95'
    for s in(-1,1):
        x=s*44; g+=f'<g transform="translate(0,{-st["legs"][s>0]:.1f})">'+limbs([(f'M{x},-330 L{x+s*4},-50',60)],'#8CC9D6')+P(f'M{x-28+s*4},-50 Q{x+s*6},-34 {x+30+s*4},-50 Q{x+44+s*14},-36 {x+42+s*14},-4 L{x-38+s*14},-4 Q{x-40+s*12},-34 {x-28+s*4},-50 Z','#F6F1E6')+'</g>'
    b='M-38,-750 L38,-750 Q100,-740 118,-698 L102,-560 Q108,-400 126,-250 Q0,-226 -126,-250 Q-108,-400 -102,-560 L-118,-698 Q-100,-740 -38,-750 Z'
    g+=f'<clipPath id="{c}"><path d="{b}"/></clipPath>'+P(b,V)+f'<g clip-path="url(#{c})"><path d="M-150,-760 h54 Q-72,-500 -84,-220 h-70Z" fill="{VD}" opacity=".7"/><path d="M-150,-284 Q0,-258 150,-284 V-200 H-150Z" fill="{TL}"/></g>'+P('M0,-690 V-250',s=VD,w=6)+''.join(f'<circle cx="0" cy="{y}" r="6" fill="{TL}" stroke="{O}" stroke-width="3"/>' for y in(-660,-590,-520))+P(b)
    g+=P('M26,-420 h60 v66 q-30,12 -60,0 Z',V,w=5)+P('M26,-404 h60',s=TL,w=8)+P('M30,-652 h54 v36 h-54 Z',TL,w=5)+P('M42,-634 h30',s='#fff',w=6)
    g+=limbs([('M0,-756 L0,-734',48)],SKD)+P('M-34,-750 Q0,-704 34,-750',SKD)+P('M-44,-750 L-4,-694 L-46,-676 L-72,-724 Z',TL)+P('M44,-750 L4,-694 L46,-676 L72,-724 Z',TL)
    g+=arms(st,(104,-694),V,None,w=36,sw=60); HR,HL=D['HR'],D['HRL']
    bun=f'<circle cx="8" cy="-226" r="58" fill="{HR}" stroke="{O}" stroke-width="{W}"/>'+P('M-24,-244 Q6,-274 38,-246 M-20,-220 Q8,-244 36,-218',s=HL,w=7)+P('M-46,-194 Q8,-170 62,-194',s=TL,w=17)
    hair=P('M-158,20 C-190,-80 -168,-192 0,-198 C168,-192 190,-80 158,20 C150,-34 132,-88 96,-118 C30,-96 -60,-104 -98,-124 C-132,-92 -150,-38 -158,20 Z',HR)+P('M-122,-104 Q-88,-148 -26,-168 M122,-104 Q92,-144 38,-166',s=HL,w=9)
    ear=''.join(f'<circle cx="{s*156}" cy="52" r="8" fill="#fff" stroke="{O}" stroke-width="4"/>' for s in(-1,1))
    lash=''.join(P(q,w=6) for q in('M-82,-14 l-14,-10 M-86,2 l-15,-4','M95,-14 l14,-10 M99,2 l15,-4')) if st['e']!='laughing' else ''
    return g+wrap(st,-745,f'<g transform="translate(0,-876)">{bun}{headbase(KID,.5)}{hair}{ear}{fc(st,extra=lash)}</g>')
