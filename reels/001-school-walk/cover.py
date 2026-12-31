import rig, render
from still import shot
from rig import P,O
T=render.T
bg='<rect width="1080" height="1920" fill="#1F9E8F"/>'+''.join(f'<path d="M540,1080 L{540+2200*render.math.cos(a*.2618):.0f},{1080+2200*render.math.sin(a*.2618):.0f} L{540+2200*render.math.cos(a*.2618+.131):.0f},{1080+2200*render.math.sin(a*.2618+.131):.0f} Z" fill="#27B3A2"/>' for a in range(24))
tx=lambda x,y,s,f,q,r=0,sw=26,a='middle':f'<text transform="translate({x},{y}) rotate({r})" font-size="{s}" font-weight="800" text-anchor="{a}" fill="{f}" stroke="#1C100C" stroke-width="{sw}" paint-order="stroke">{q}</text>'
ac=rig.achan({'e':'shocked','look':(10,8),'turn':1,'arms':(rig.AREST[0],rig.AREST[1]),'tilt':-3})
tk=rig.tintu({'e':'cheeky','look':(-10,-6),'arms':(render.TP,render.TF),'tilt':2})
sw=''.join(T(330+x,y,1.7,P('M0,-16 Q-12,6 0,12 Q12,6 0,-16','#8FD6F5',w=4)) for x,y in((-150,930),(135,905)))
g=bg+T(300,2300,1.25,ac)+sw+T(715,2090,1.2,tk)
g+=render.milestone(915,690,7,1,1.1)+tx(735,780,190,'#FFE14D','?',-8,26)
g+=tx(540,430,112,'#FFE14D','അച്ഛൻ കുടുങ്ങി!',-3,30)
g+='<g transform="translate(540,1600) rotate(-2)"><rect x="-440" y="-82" width="880" height="128" rx="26" fill="#FFE14D" stroke="#1C100C" stroke-width="10"/><text y="10" font-size="62" font-weight="800" text-anchor="middle" fill="#7A1F1A">സ്കൂൾ ശരിക്കും എവിടെയാ?</text></g>'
g+=tx(540,1745,44,'#fff','ടിന്റുമോൻ',0,9)
shot([g],['0 0 1080 1920'])
