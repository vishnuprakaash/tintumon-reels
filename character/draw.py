"""Tintumon: original vector character. Every part is code, so the look never drifts."""
import sys
O='#2A1914'; SK='#BE7F50'; SKD='#A0643B'; HR='#211C30'; HRL='#3F3858'
SH='#7CC7B8'; SHD='#57A495'; MR='#7A2B3F'; MRD='#5B1D2E'; BG='#EFA52F'; BGD='#C97F17'
W=7; n=0
def uid():
    global n; n+=1; return f'i{n}'
def P(d,f='none',s=O,w=W,x=''): return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" {x}/>'
def limbs(ls,f):
    a=''.join(P(d,s=O,w=w+2*W) for d,w in ls); return a+''.join(P(d,s=f,w=w) for d,w in ls)
def hand(kind,x,y,rot=0,flip=1):
    if kind=='point':   # index up, three curled fingers, thumb across
        g=limbs([('M-3,-2 L10,-2',44),('M-16,-20 L-19,-80',18)],SK)
        for fx in(4,18,32): g+=limbs([(f'M{fx},-24 L{fx},-10',12)],SK)
        g+=limbs([('M-17,4 L8,2',14)],SK)+P('M3,14 L2,24',s=SK,w=33)
    elif kind=='open':  # four fingers and a thumb
        g=limbs([('M0,0 L0,-8',46),('M-19,-20 L-32,-62',15),('M-6,-24 L-10,-74',15),('M8,-24 L13,-72',15),('M20,-16 L35,-56',14),('M20,4 L50,-14',15)],SK)
        g+=P('M-10,4 C0,-6 12,-4 16,2',s=SKD,w=4)
    else:               # fist round the bag strap: four knuckles and a thumb
        g=limbs([('M0,0 L4,0',46)],SK)
        for i in range(4): g+=limbs([(f'M-14,{-21+i*14} L-2,{-21+i*14}',10)],SK)
        g+=limbs([('M12,-24 L-2,-34',13)],SK)
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({flip},1)">{g}</g>'
def arm(s,e,h,k): # shoulder, elbow, wrist, check pattern: a short sleeve follows the arm's own curve
    g=limbs([(f'M{s[0]},{s[1]} Q{e[0]},{e[1]} {h[0]},{h[1]}',34)],SK)
    def cut(t,ext=0):
        a=[s[i]+(e[i]-s[i])*t for i in(0,1)]; b=[e[i]+(h[i]-e[i])*t for i in(0,1)]
        p=[a[i]+(b[i]-a[i])*t for i in(0,1)]; d=[b[i]-a[i] for i in(0,1)]; l=(d[0]**2+d[1]**2)**.5
        return f'M{s[0]},{s[1]} Q{a[0]:.1f},{a[1]:.1f} {p[0]:.1f},{p[1]:.1f}'+f' L{p[0]+d[0]/l*ext:.1f},{p[1]+d[1]/l*ext:.1f}'*(ext>0)
    B='stroke-linecap="butt"'; c=lambda rr,f:f'<circle cx="{s[0]}" cy="{s[1]}" r="{rr}" fill="{f}"/>'
    g+=c(28+W,O)+P(cut(.43,W),w=56+2*W,x=B)+c(28,SH)+P(cut(.43),s=SH,w=56,x=B)+c(28,f'url(#{k})')+P(cut(.43),s=f'url(#{k})',w=56,x=B)
    return g
def eye(cx,rx,ry,dx,dy,lid,pr):
    c=uid(); y=2
    g=f'<clipPath id="{c}"><ellipse cx="{cx}" cy="{y}" rx="{rx}" ry="{ry}"/></clipPath>'
    g+=f'<g clip-path="url(#{c})"><rect x="{cx-60}" y="-70" width="120" height="140" fill="#fff"/><circle cx="{cx+dx}" cy="{y+dy}" r="{pr}" fill="#3A2013"/><circle cx="{cx+dx}" cy="{y+dy}" r="{pr*.55}" fill="#120A08"/><circle cx="{cx+dx+pr*.35}" cy="{y+dy-pr*.4}" r="{pr*.32}" fill="#fff"/>'
    if lid: g+=f'<rect x="{cx-60}" y="{y-ry-20}" width="120" height="{20+lid}" fill="{SKD}"/>'+P(f'M{cx-60},{y-ry+lid} h120')
    return g+f'</g><ellipse cx="{cx}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="{O}" stroke-width="{W}"/>'
def mouthfill(d,inner):
    c=uid(); return f'<clipPath id="{c}"><path d="{d}"/></clipPath><g clip-path="url(#{c})"><rect x="-150" y="0" width="300" height="200" fill="#6B1620"/>{inner}</g>'+P(d)
T='<ellipse cx="14" cy="{}" rx="34" ry="20" fill="#E8707A"/>'
def face(e):
    L,R=-50,66; br=lambda a,b:P(a,w=15)+P(b,w=15)
    E=lambda ry=40,dx=0,dy=0,lid=0,pr=20,lr=None:eye(L,35,ry,dx,dy,lid,pr)+eye(R,32,ry,dx,dy,lid if lr is None else lr,pr)
    if e=='cheeky':
        g=E(38,9,2,18,20,30)+br('M-88,-50 Q-55,-66 -20,-46','M36,-70 Q70,-92 100,-66')
        m=mouthfill('M-46,66 Q20,88 86,48 Q74,112 18,114 Q-28,110 -46,66 Z','<path d="M-50,60 Q20,88 90,44 L88,64 Q20,106 -44,82 Z" fill="#fff"/><path d="M19,70 h11 l-2,34 h-8 z" fill="#6B1620"/>'+T.format(116))
    elif e=='innocent':
        g=E(45,0,-3,0,26)+br('M-86,-62 Q-50,-88 -22,-70','M38,-70 Q66,-88 100,-62')
        m=P('M-10,80 Q12,96 36,80')
    elif e=='thinking':
        g=E(38,12,-15,8,19)+br('M-86,-54 Q-52,-62 -20,-46','M36,-76 Q70,-94 100,-70')
        m=P('M-14,86 Q14,72 48,82')
    elif e=='laughing':
        g=P('M-84,12 Q-50,-34 -16,12',w=10)+P('M34,12 Q66,-34 98,12',w=10)+br('M-88,-54 Q-52,-80 -20,-60','M36,-60 Q68,-80 102,-54')
        m=mouthfill('M-52,58 Q14,72 82,58 Q78,120 15,122 Q-46,120 -52,58 Z','<path d="M-56,50 Q14,66 86,50 L84,70 Q14,86 -52,70 Z" fill="#fff"/><path d="M10,58 h11 l-2,24 h-8 z" fill="#6B1620"/>'+T.format(118))
        g+=P('M-108,14 q-16,22 0,28 q16,-6 0,-28',f='#8FD6F5',w=5)
    elif e=='shocked':
        g=E(47,0,0,0,12)+br('M-88,-56 Q-52,-80 -20,-62','M36,-64 Q68,-84 102,-58')
        m=mouthfill('M14,66 C42,66 44,118 14,118 C-16,118 -14,66 14,66 Z',T.format(118))
    else: # sulking
        g=E(34,-12,4,22,18)+br('M-90,-54 Q-52,-52 -18,-30','M34,-30 Q68,-52 104,-54')
        m=P('M-18,94 Q12,70 46,92')+P('M0,106 Q14,101 28,106',w=5)
    nose=P('M4,24 Q-6,43 12,45 Q28,45 25,34',w=6)
    return g+m+nose
def head(e):
    c=uid(); hd='M-150,-20 C-150,-130 -80,-172 0,-172 C80,-172 150,-130 150,-20 C152,62 100,134 8,138 C-96,134 -152,62 -150,-20 Z'
    g=''
    for s in(-1,1): g+=f'<ellipse cx="{s*154}" cy="12" rx="31" ry="38" fill="{SK}" stroke="{O}" stroke-width="{W}"/>'+P(f'M{s*170},-4 Q{s*150},4 {s*160},30',s=SKD,w=6)
    g+=f'<clipPath id="{c}"><path d="{hd}"/></clipPath>'+P(hd,SK)
    g+=f'<g clip-path="url(#{c})"><path d="M-170,-60 C-130,60 -70,118 60,142 L-170,160 Z" fill="{SKD}" opacity=".55"/><path d="M-150,-60 C-60,-52 40,-70 150,-50 L150,-180 L-150,-180Z" fill="{SKD}" opacity=".55"/><ellipse cx="-92" cy="58" rx="24" ry="15" fill="#D9664F" opacity=".45"/><ellipse cx="112" cy="58" rx="20" ry="15" fill="#D9664F" opacity=".45"/></g>'+P(hd)
    g+=P('M-160,4 C-194,-70 -180,-165 -104,-202 C-64,-224 -22,-228 4,-218 C6,-256 44,-284 92,-266 C66,-258 54,-240 60,-216 C130,-206 186,-126 160,4 C150,-8 146,-30 142,-58 C132,-74 122,-92 116,-112 C104,-96 90,-88 70,-84 C74,-100 70,-114 60,-128 C36,-98 0,-84 -42,-80 C-30,-94 -28,-108 -34,-122 C-62,-90 -100,-72 -138,-62 C-146,-40 -150,-16 -160,4 Z',HR)
    g+=P('M-122,-150 C-96,-184 -60,-196 -28,-194',s=HRL,w=12)+P('M92,-172 C116,-156 130,-134 136,-112',s=HRL,w=10)
    return f'<g transform="translate(0,-705)">{g}{face(e)}</g>'
def figure(e,pose='hero',legs=True):
    c=uid(); k=uid(); g=''
    # umbrella and school bag, behind
    if legs: g+=limbs([('M120,-390 L226,-590',26)],'#3B4668')+limbs([('M228,-594 L252,-640 Q272,-684 302,-664 Q318,-650 306,-630',12)],'#9A5B2C')
    g+=P('M-122,-530 Q-128,-560 -90,-562 L90,-562 Q128,-560 122,-530 L132,-372 Q132,-350 104,-350 L-104,-350 Q-132,-350 -132,-372 Z',BGD)
    if legs:
        for s in(-1,1):
            x=s*44; top=-128 if s<0 else -88
            g+=limbs([(f'M{x},-270 L{x+s*4},-50',44)],SK)
            g+=P(f'M{x-25+s*4},{top} Q{x+s*4},{top+8} {x+25+s*4},{top} L{x+23+s*4},-34 L{x-23+s*4},-34 Z','#F6F1E6')
            g+=P(f'M{x-24+s*4},{top+14} Q{x+s*4},{top+22} {x+24+s*4},{top+14}',s=MR,w=6)
            if s>0: g+=P(f'M{x-20},-72 Q{x+4},-62 {x+28},-72',w=4)
            g+=P(f'M{x-26+s*2},-46 Q{x+s*6},-30 {x+26+s*6},-46 Q{x+42+s*16},-34 {x+42+s*16},-4 L{x-38+s*16},-4 Q{x-40+s*14},-32 {x-26+s*2},-46 Z','#2D2A38')+P(f'M{x-34+s*16},-12 h72',s='#F6F1E6',w=5)
        # plaster on one knee
        g+='<g transform="translate(-46,-178) rotate(-18)">'+f'<rect x="-19" y="-8" width="38" height="16" rx="8" fill="#F3CFA3" stroke="{O}" stroke-width="4"/><path d="M-4,-3v6M4,-3v6" stroke="{SKD}" stroke-width="3"/></g>'
    g+=P('M-88,-372 L88,-372 L98,-232 Q54,-220 8,-232 L0,-296 L-8,-232 Q-54,-220 -98,-232 Z',MR)
    g+=P('M-62,-350 L-72,-250',s=MRD,w=5)+P('M62,-350 L72,-250',s=MRD,w=5)
    if pose!='hero': g+=''
    sh='M-34,-584 L34,-584 Q92,-574 106,-536 L96,-430 L98,-356 Q50,-338 0,-338 Q-50,-338 -98,-356 L-96,-430 L-106,-536 Q-92,-574 -34,-584 Z'
    g+=f'<clipPath id="{c}"><path d="{sh}"/></clipPath><pattern id="{k}" width="34" height="34" patternUnits="userSpaceOnUse"><path d="M17,0V34M0,17H34" stroke="{SHD}" stroke-width="4" opacity=".7"/></pattern>'
    g+=P(sh,SH)+f'<g clip-path="url(#{c})"><rect x="-120" y="-600" width="240" height="280" fill="url(#{k})"/><path d="M-120,-600 h44 Q-60,-440 -50,-320 h-80Z" fill="{SHD}" opacity=".5"/><path d="M-120,-600H120V-566Q0,-520 -120,-566Z" fill="{SHD}" opacity=".8"/></g>'+P(sh)
    g+=limbs([('M0,-590 L0,-570',44)],SKD)
    # pocket with ink blot, tie, collar, straps
    g+=P('M24,-486 h34 v32 q-17,12 -34,0 Z',SH,w=5)+'<circle cx="38" cy="-452" r="7" fill="#2F4FA8"/><circle cx="47" cy="-444" r="3.5" fill="#2F4FA8"/>'
    g+=P('M-8,-540 L10,-540 L22,-420 L4,-398 L-16,-420 Z',MR)+P('M-9,-500 L16,-484 M-13,-456 L20,-440',s=BG,w=7)+P('M-14,-560 L14,-560 L10,-536 L-10,-536 Z',MR)
    g+=P('M-34,-586 L-2,-556 L-32,-530 L-54,-566 Z','#A5DED2')+P('M34,-586 L2,-556 L32,-530 L54,-566 Z','#A5DED2')
    for s in(-1,1): g+=limbs([(f'M{s*70},-566 Q{s*80},-470 {s*78},-386',17)],BG)
    if pose=='hero':
        g+=arm((-98,-530),(-215,-440),(-238,-585),k)+hand('point',-240,-606,-6)
        g+=arm((98,-530),(205,-405),(98,-466),k)+hand('fist',82,-472,0)
    elif pose=='shrug':
        g+=arm((-98,-530),(-150,-390),(-232,-476),k)+hand('open',-246,-494,-38,-1)
        g+=arm((98,-530),(150,-390),(232,-476),k)+hand('open',246,-494,38,1)
    else:
        for s in(-1,1): g+=arm((s*98,-530),(s*132,-440),(s*120,-340),k)
    return g+head(e)
def page():
    o='<rect width="1600" height="2500" fill="#FFF6E3"/><rect y="250" width="1600" height="1010" fill="#FFE3A8"/><rect y="1130" width="1600" height="130" fill="#F6C870"/>'
    o+='<text x="80" y="126" font-size="112" font-weight="800" fill="#7A2B3F">ടിന്റുമോൻ</text><text x="84" y="222" font-size="42" font-weight="600" fill="#2A1914">Tintumon · character sheet</text>'
    for x,e,p in((430,'cheeky','hero'),(1170,'innocent','shrug')):
        o+=f'<ellipse cx="{x}" cy="1196" rx="210" ry="24" fill="#D79C3C"/><g transform="translate({x},1200) scale(.93)">{figure(e,p)}</g>'
    cols=['#BFE6DC','#FFD27A','#CFC9F2','#FFB9A3','#BFDDF7','#E9C3CE']
    for i,(e,t) in enumerate([('cheeky','Cheeky'),('innocent','Innocent'),('thinking','Thinking'),('laughing','Laughing'),('shocked','Shocked'),('sulking','Sulking')]):
        x=80+(i%3)*490; y=1310+(i//3)*585; c=uid()
        o+=f'<clipPath id="{c}"><rect x="{x}" y="{y}" width="460" height="490" rx="36"/></clipPath><g clip-path="url(#{c})"><rect x="{x}" y="{y}" width="460" height="490" fill="{cols[i]}"/><g transform="translate({x+225},{y+985}) scale(.96)">{figure(e,"rest",False)}</g></g>'
        o+=f'<text x="{x+230}" y="{y+545}" text-anchor="middle" font-size="46" font-weight="700" fill="#2A1914">{t}</text>'
    return o
open('sheet.html','w').write(f'<meta charset=utf8><style>@font-face{{font-family:B;src:url(baloo.ttf);font-weight:400 800}}body{{margin:0}}text{{font-family:B}}</style><svg width="1600" height="2500" stroke-linecap="round" stroke-linejoin="round">{page()}</svg>')
