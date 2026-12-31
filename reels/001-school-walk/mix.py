"""Voices + original synthesized music and effects -> /tmp/reel/mix.wav"""
from timeline import *
from scipy.signal import butter, sosfilt, resample_poly, fftconvolve
from render import FIVE, SEVEN, CUTS, SEG, CURT, REVEAL
F=48000; N=int((END+.05)*F); rng=np.random.default_rng(3)
vo=np.zeros(N+F); mu=np.zeros(N+F); fx=np.zeros(N+F)
def put(b,x,t,g=1):
    i=int(t*F); x=x[:max(0,len(b)-i)]; b[i:i+len(x)]+=x*g
T=lambda d:np.arange(int(d*F))/F
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=F,output='sos'),x)
VG={'01':1.0,'02':1.05,'06':1.25,'09':.95}
for i in S:
    a,_=sf.read(H/f'voice/{i}.wav'); a=resample_poly(a,320,147); a=sosfilt(butter(2,90,'high',fs=F,output='sos'),a); a=a+.35*bp(a,2500,6000)
    put(vo,np.tanh(a*2.2*VG.get(i,1))/1.6,S[i])
ir=rng.normal(size=int(.22*F))*np.exp(-T(.22)*22); ir=bp(ir,300,5000); ir/=np.sqrt((ir**2).sum()); vo=vo+.07*fftconvolve(vo,ir)[:len(vo)]
# music: plucked strings and a soft bass, 116 bpm
beat=60/116; nt=lambda m:440*2**((m-69)/12)
def pluck(m,d=.5):
    t=T(d); f=nt(m); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(7+3*k))/k**1.3 for k in range(1,6))*np.minimum(1,t*400)
prog=[(48,[60,64,67]),(45,[57,60,64]),(50,[57,62,65]),(43,[59,62,65])]
mel=[76,None,79,76,74,None,72,None,72,76,None,74,69,None,71,None,74,None,77,74,72,None,69,None,71,74,None,79,77,None,74,None]
quiet=[(E['08']-.05,S['09']+.5),(SEG['10'][0][1]-.05,E['10']+.05)]   # drop out for the reveal and the punchline
k=0; t=.0
while t<END-.4:
    if not any(a<t<b for a,b in quiet):
        bass,ch=prog[(k//8)%4]
        if k%4==0: put(mu,pluck(bass if k%8==0 else bass+7,.7),t,.55)
        if k%4==2: [put(mu,pluck(c,.3),t,.2) for c in ch]
        m=mel[k%32]
        if m: put(mu,pluck(m,.4),t,.26)
        if k%2: x=T(.04); put(mu,bp(rng.normal(size=len(x)),6000,12000)*np.exp(-x*110),t,.12)
    k+=1; t=k*beat/2
# effects
def noise(d,a,b,env): x=T(d); return bp(rng.normal(size=len(x)),a,b)*env(x/d)
def popx(f=520): x=T(.13); return np.sin(2*np.pi*(f*x+f*4*x**2))*np.exp(-x*26)
def boing(f=170): x=T(.5); return np.sin(2*np.pi*f*x+5*np.sin(2*np.pi*13*x)*np.exp(-x*4))*np.exp(-x*7)
def bell(f=1180,d=1.0): x=T(d); return sum(a*np.sin(2*np.pi*f*r*x)*np.exp(-x*q) for r,a,q in((1,1,4),(2.01,.6,6),(2.74,.45,8),(4.1,.25,12)))
def brass(m,d): x=T(d); f=nt(m)*(1-.03*x/d); ph=2*np.pi*np.cumsum(f)/F+.25*np.sin(2*np.pi*6*x); s=sum(np.sin(j*ph)/j for j in range(1,8)); return bp(s,250,1500)*np.minimum(1,x*25)*np.minimum(1,(d-x)*18)
for j in range(8): put(fx,noise(.06,150,900,lambda u:np.exp(-u*6)),.05+j*.142,.9)
for j in range(9): put(fx,noise(.05,150,700,lambda u:np.exp(-u*6)),E['06']+.15+j*.15,.45)
for c in (S['02'],S['05']-.1,S['07']): put(fx,noise(.22,700,4000,lambda u:np.sin(np.pi*u)**2),c-.12,.22)
put(fx,popx(),FIVE,.4); put(fx,boing(),SEG['05'][1][0]+.02,.3)
b0,b1=SEG['04'][1][:2]; put(fx,noise(b1-b0+.2,900,7000,lambda u:np.minimum(1,np.minimum(u*8,(1-u)*8))),b0,.09)
for j in range(4): put(fx,noise(.3,300,1800,lambda u:np.sin(np.pi*u)**2),b0+.25+j*.39,.28)
for j,f in enumerate((480,600,800)): put(fx,popx(f),SEVEN-.55+[0,.2,.55][j],.42)
put(fx,noise(.25,60,300,lambda u:np.exp(-u*5)),S['06']-.03,1.1)
put(fx,noise(.5,1500,8000,lambda u:np.sin(np.pi*u)),CURT,.3)
for j in range(9): put(fx,bell(),E['08']+.02+j*.125,.13)
for m,d,o in((62,.24,0),(61,.24,.26),(60,.55,.52)): put(fx,brass(m,d),S['09']-.30+o-.0,.14) if 0 else None
p=E['10']+.08   # sting: ba-dum tss, then the tune's last two notes
x=T(.18)
for o in(0,.16): put(fx,np.sin(2*np.pi*(150*x-180*x**2))*np.exp(-x*18),p+o,.7)
put(fx,noise(.7,5000,13000,lambda u:np.exp(-u*5)),p+.34,.35)
for j,m in enumerate((67,71,72)): put(mu,pluck(m,.8)+pluck(m-12,.8),p+.75+j*.17,.4)
env=np.convolve(abs(vo),np.ones(4800)/4800,'same'); duck=1-.55*np.clip(env/.05,0,1)
m=vo+mu*.17*duck+fx*.42; m=m[:N]; m[-3000:]*=np.linspace(1,0,3000)
m=np.tanh(m*1.15)*.9; sf.write('/tmp/reel/mix.wav',np.stack([m,m],1),F,subtype='PCM_16')
print('len',round(N/F,2),'peak',abs(m).max().round(2))
