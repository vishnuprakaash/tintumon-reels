import sys; from pathlib import Path
H=Path(__file__).resolve().parent; sys.path.insert(0,str(H.parents[1]/'engine')); sys.argv=['x']
import rig, scene; from scene import T,P,O,PX; from still import shot; from brand import NAME
bg='<rect width="1080" height="1920" fill="#1FA39A"/>'+''.join(f'<circle cx="{x*120+(y%2)*60}" cy="{y*104}" r="15" fill="#fff" opacity=".13"/>' for y in range(20) for x in range(11))+'<path d="M-20,1500 H1100 V1940 H-20 Z" fill="#F4E3B8" stroke="#1C100C" stroke-width="12"/>'
ac=rig.achan({'e':'shocked','look':(-14,2),'turn':-1,'tilt':3,'arms':(((-225,-640),(-120,-600),'leaf',-10,1),((225,-640),(120,-600),'leaf',10,1))})
tk=rig.tintu({'e':'cheeky','look':(13,-3),'turn':1,'tilt':-4,'arms':rig.REST})
g=bg+T(800,1700,.93,ac)+''.join(T(x,y,1.8,P('M0,-16 Q-12,6 0,12 Q12,6 0,-16','#8FD6F5',w=4)) for x,y in((652,742),(958,722)))
g+=f'<g transform="translate({800-PX*1.35:.0f},{1760-1436*1.35:.0f}) scale(1.35)">{scene.plant()}</g>'
g+=T(310,1790,1.12,tk)
tx=lambda x,y,s,f,q,sw:f'<text transform="translate({x},{y}) rotate(-3)" font-size="{s}" font-weight="800" text-anchor="middle" fill="{f}" stroke="#1C100C" stroke-width="{sw}" paint-order="stroke">{q}</text>'
g+=tx(540,395,102,'#FFE14D','പേടിക്കണ്ട മോനേ!',28)+tx(540,512,74,'#fff','എന്നിട്ട് അച്ഛൻ എവിടെ?',20)+f'<text x="540" y="1872" font-size="46" font-weight="700" text-anchor="middle" fill="#fff" stroke="#1C100C" stroke-width="10" paint-order="stroke">{NAME}</text>'
shot([g],['0 0 1080 1920']); import shutil; shutil.copy('/tmp/reel/still0.png',H/'cover.png')
