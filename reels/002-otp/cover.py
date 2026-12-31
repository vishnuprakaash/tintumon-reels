import sys; from pathlib import Path
H=Path(__file__).resolve().parent; sys.path.insert(0,str(H.parents[1]/'engine'))
import rig, math; from still import shot; from rig import P,O; from brand import NAME
T=lambda x,y,s,g:f'<g transform="translate({x},{y}) scale({s})">{g}</g>'
bg='<rect width="1080" height="1920" fill="#5B2A86"/><rect y="1180" width="1080" height="740" fill="#47206B"/>'+''.join(f'<circle cx="{(i*211)%1080}" cy="{(i*347)%1900}" r="{26+(i*7)%30}" fill="#fff" opacity=".05"/>' for i in range(26))
tx=lambda x,y,s,f,q,r=0,sw=26:f'<text transform="translate({x},{y}) rotate({r})" font-size="{s}" font-weight="800" text-anchor="middle" fill="{f}" stroke="#1C100C" stroke-width="{sw}" paint-order="stroke">{q}</text>'
hug=((-205,-400),(-160,-500),'phone',-8,1); pt=((205,-440),(238,-585),'point',6,-1)
am=rig.amma({'e':'sulking','look':(10,-6),'arms':rig.MFOLD,'tilt':3}); ac=rig.achan({'e':'shocked','look':(12,8),'turn':1,'arms':(rig.AREST[0],((235,-650),(236,-800),'open',22,1)),'tilt':3})
tk=rig.tintu({'e':'cheeky','look':(-8,-6),'arms':(hug,pt),'tilt':-3})
g=bg+T(150,2150,1.05,am)+T(420,2230,1.12,ac)
for x,y in((268,985),(588,1000)): g+=T(x,y,1.7,P('M0,-16 Q-12,6 0,12 Q12,6 0,-16','#8FD6F5',w=4))
g+=T(765,2170,1.2,tk)
g+=tx(540,410,138,'#FFE14D','OTP തരില്ല!',-3,30)
g+='<g transform="translate(540,560) rotate(-3)"><rect x="-390" y="-66" width="780" height="112" rx="24" fill="#fff" stroke="#1C100C" stroke-width="10"/><text y="14" font-size="66" font-weight="800" text-anchor="middle" fill="#B3261E">അച്ഛൻ ചോദിച്ചാലും!</text></g>'
g+='<g transform="translate(880,770) rotate(9)"><circle r="118" fill="#E5322D" stroke="#1C100C" stroke-width="10"/><text y="4" font-size="74" font-weight="800" text-anchor="middle" fill="#fff">4719</text><text y="68" font-size="60" font-weight="800" text-anchor="middle" fill="#FFE14D">???</text></g>'
g+=tx(540,1760,46,'#fff',NAME,0,10)
shot([g],['0 0 1080 1920']); import shutil; shutil.copy('/tmp/reel/still0.png',H/'cover.png')
