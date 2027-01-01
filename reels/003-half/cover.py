import sys; from pathlib import Path
H=Path(__file__).resolve().parent; sys.path.insert(0,str(H.parents[1]/'engine')); sys.argv=['x']
import math, rig, scene; from still import shot; from rig import P,O; from brand import NAME
T=lambda x,y,s,g:f'<g transform="translate({x},{y}) scale({s})">{g}</g>'
bg='<rect width="1080" height="1920" fill="#FFC93C"/>'+''.join(f'<path d="M540,860 L{540+1700*math.cos(a):.0f},{860+1700*math.sin(a):.0f} L{540+1700*math.cos(a+.16):.0f},{860+1700*math.sin(a+.16):.0f} Z" fill="#FF9F1C" opacity=".55"/>' for a in[i*math.pi/10 for i in range(20)])
ac=rig.achan({'e':'shocked','look':(-13,8),'turn':-1,'arms':(((-235,-650),(-225,-800),'open',-16,-1),((235,-650),(216,-800),'open',16,1)),'tilt':4})
tk=rig.tintu({'e':'cheeky','look':(12,-4),'turn':0,'arms':(((-225,-400),(-236,-520),'mark',-7,1),((225,-400),(28,-456),'relax',-78,1)),'tilt':-4})
g=bg+T(800,1830,1.12,ac)
for x,y in((640,640),(960,620)): g+=T(x,y,1.9,P('M0,-16 Q-12,6 0,12 Q12,6 0,-16','#8FD6F5',w=4))
g+=T(392,1800,1.28,tk)
g+='<path d="M-20,1265 L1100,1205 V1560 L-20,1620 Z" fill="#C81D25" stroke="#1C100C" stroke-width="14"/>'
tx=lambda x,y,s,f,q,sw:f'<text transform="translate({x},{y}) rotate(-3)" font-size="{s}" font-weight="800" text-anchor="middle" fill="{f}" stroke="#1C100C" stroke-width="{sw}" paint-order="stroke">{q}</text>'
g+=tx(540,1388,122,'#FFE14D','പകുതി അച്ഛന്!',28)+tx(540,1520,78,'#fff','പണി കിട്ടിയത് ആർക്ക്?',18)+f'<text x="540" y="1672" font-size="46" font-weight="700" text-anchor="middle" fill="#fff" stroke="#1C100C" stroke-width="10" paint-order="stroke">{NAME}</text>'
shot([g],['0 0 1080 1920']); import shutil; shutil.copy('/tmp/reel/still0.png',H/'cover.png')
