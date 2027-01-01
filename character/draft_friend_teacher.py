"""Draft sheet for Vishnu's approval: Kunjappi's two friends and the teacher."""
import sys; from pathlib import Path
H=Path(__file__).resolve().parent; sys.path.insert(0,str(H.parent/'engine'))
import rig; from rig import P,O; from still import shot
T=lambda x,y,s,g:f'<g transform="translate({x},{y}) scale({s})">{g}</g>'
rig.PROPS['reg']=P('M-58,-130 H58 V24 H-58 Z','#B3261E',w=8)+P('M-36,-100 H36 V-56 H-36 Z','#fff',w=5)+P('M-24,-78 h48',s='#2F4FA8',w=6)
def sheet():
    o='<rect width="1600" height="2920" fill="#FFF6E3"/><rect y="230" width="1600" height="1080" fill="#FFE3A8"/><rect y="1180" width="1600" height="130" fill="#F6C870"/>'
    o+='<text x="80" y="118" font-size="84" font-weight="800" fill="#7A2B3F">കൂട്ടുകാരും ടീച്ചറും</text><text x="84" y="192" font-size="42" font-weight="600" fill="#2A1914">Draft: best friend, second friend and teacher, with Kunjappi</text>'
    fr={'e':'proud','look':(9,0),'arms':(((-205,-410),(-262,-486),'point',-10,1),rig.REST[1]),'tilt':-2}
    tk={'e':'cheeky','look':(-12,-2),'turn':-1,'arms':(((-205,-400),(-98,-466),'fist',0,1),rig.REST[1]),'tilt':2}
    bd={'e':'laughing','turn':0,'arms':(((-205,-400),(-98,-466),'fist',0,1),rig.REST[1])}
    te={'e':'plain','look':(-13,10),'turn':-1,'arms':(((-235,-590),(-205,-640),'reg',-6,1),((235,-590),(128,-470),'fist',0,1))}
    for x,f,st,s in((240,rig.friend,fr,.74),(610,rig.tintu,tk,.75),(980,rig.buddy,bd,.75),(1350,rig.teacher,te,.8)): o+=f'<ellipse cx="{x}" cy="1246" rx="165" ry="20" fill="#D79C3C"/>'+T(x,1250,s,f(st))
    cols=['#BFE6DC','#FFD27A','#CFC9F2']+['#CFC9F2','#FFD27A','#FFB9A3','#BFE6DC','#BFDDF7','#E9C3CE']
    L=[(rig.friend,e,t) for e,t in(('thinking','Counting'),('shocked','Shocked'),('laughing','Laughing'))]+[(rig.buddy,e,t) for e,t in(('innocent','Believes it'),('shocked','Shocked'),('thinking','Confused'))]+[(rig.teacher,e,t) for e,t in(('sulking','Strict'),('shocked','Caught out'),('cheeky','Amused'))]
    for i,(f,e,t) in enumerate(L):
        x=80+(i%3)*490; y=1350+(i//3)*520; c=rig.uid(); tch=f is rig.teacher
        o+=f'<clipPath id="{c}"><rect x="{x}" y="{y}" width="460" height="430" rx="36"/></clipPath><g clip-path="url(#{c})"><rect x="{x}" y="{y}" width="460" height="430" fill="{cols[i]}"/>'+T(x+225,y+(985 if tch else 850),.86,f({'e':e}))+'</g>'
        o+=f'<text x="{x+230}" y="{y+482}" text-anchor="middle" font-size="42" font-weight="700" fill="#2A1914">{t}</text>'
    return o
import still; still.page_html0=still.page_html; still.page_html=lambda:still.page_html0().replace('width="1080" height="1920"','width="1600" height="2920"')
from playwright.sync_api import sync_playwright
Path('/tmp/reel').mkdir(exist_ok=True); open('/tmp/reel/p.html','w').write(still.page_html())
with sync_playwright() as p:
    pg=p.chromium.launch(executable_path=still.EXE).new_page(viewport={'width':1600,'height':2920}); pg.goto('file:///tmp/reel/p.html'); pg.evaluate('s=>{document.getElementById("v").innerHTML=s;return document.fonts.ready.then(()=>1)}',sheet()); pg.wait_for_timeout(300); pg.screenshot(path=str(H/'friend-teacher-draft-v1.png'))
