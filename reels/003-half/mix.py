from scene import *; from sound import *
m=Mix(END); m.voices(K,{"06":1.1}); m.music([(SNAP-.05,C['01'][2][0]),(CH+.8,D1+.1),(C['04'][2][0]-.1,N0E),(N0E,D2+.1),(S['06']-.3,S['07']),(C['07'][3][0],S['09']-.1),(LAST-.1,E['09']+.05)],END-1.0)
for a in(D1,N0,D2): m.f(whoosh(),a,.35); m.f(whoosh(),a+.62,.3)
for c in(C['02'][2][0]-.05,S['05']-.1,C['07'][2][0]-.04,S['09']-.1): m.f(whoosh(),c-.1,.16)
m.f(noise(.09,1500,7000,lambda u:np.exp(-u*9)),SNAP,1.6); m.f(thud(),SNAP,.5)
for j in range(5): m.f(noise(.07,900,4000,lambda u:np.exp(-u*7)),CH+.4+j*.27,.35)
m.f(boing(),CH+.9,.22)
for j in range(6): m.f(step(),D1+.55+j*.14,.5)
m.f(chime(1046,.8),C['02'][2][0]+.05,.25); m.f(chime(1568,.6),C['02'][2][0]+.14,.18); m.f(boing(),S['03'],.2)
m.f(popx(600),GIVE+.1,.35); m.f(thud(),E['04']+.02,1.2); m.f(boing(120),E['04']+.06,.25)
k=N0E
while k<S['05']-.1: m.f(tick(1900 if int((k-N0E)/.4+.5)%2==0 else 1450),k,.55); k+=.4
for j in range(7): m.f(noise(.05,2500,8000,lambda u:np.sin(np.pi*u)),N0E+.15+j*.19,.12)
m.f(popx(500),S['05']-.05,.3); m.f(buzz(),ANS+.15,.3); m.f(popx(900),E['05']+.3,.2)
m.f(thud(),S['06']-.05,1.3); m.f(popx(420),S['06']+.1,.4)
for j in range(4): m.f(tick(700),S['07']+.45+j*.42,.3)
m.f(boing(),C['07'][3][0]+.27,.28); m.f(thud(),TURN,1.4); m.f(noise(.6,80,500,lambda u:np.exp(-u*3)),TURN+.05,.6); m.f(boing(120),E['08']+.15,.2)
m.sting(E['09']+.14); m.save()
