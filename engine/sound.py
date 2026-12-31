"""Original synthesized music and effects, and the final mix."""
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly, fftconvolve
F=48000; rng=np.random.default_rng(3)
X=lambda d:np.arange(int(d*F))/F
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=F,output='sos'),x)
nt=lambda m:440*2**((m-69)/12)
def pluck(m,d=.5): t=X(d); f=nt(m); return sum(np.sin(2*np.pi*f*k*t)*np.exp(-t*(7+3*k))/k**1.3 for k in range(1,6))*np.minimum(1,t*400)
def noise(d,a,b,env): x=X(d); return bp(rng.normal(size=len(x)),a,b)*env(x/d)
def popx(f=520): x=X(.13); return np.sin(2*np.pi*(f*x+f*4*x**2))*np.exp(-x*26)
def boing(f=170): x=X(.5); return np.sin(2*np.pi*f*x+5*np.sin(2*np.pi*13*x)*np.exp(-x*4))*np.exp(-x*7)
def chime(f,d=1.1): x=X(d); return sum(a*np.sin(2*np.pi*f*r*x)*np.exp(-x*q) for r,a,q in((1,1,3.5),(2,.4,6),(3.01,.2,9)))
def tick(f=1900): x=X(.05); return np.sin(2*np.pi*f*x)*np.exp(-x*120)
def buzz(): x=X(.3); return np.sign(np.sin(2*np.pi*140*x))*np.minimum(1,(.3-x)*20)*.5
def thud(): return noise(.25,60,300,lambda u:np.exp(-u*5))
def whoosh(): return noise(.22,700,4000,lambda u:np.sin(np.pi*u)**2)
def step(): return noise(.06,150,900,lambda u:np.exp(-u*6))
class Mix:
    def __init__(s,END): s.N=int((END+.05)*F); s.vo,s.mu,s.fx=(np.zeros(s.N+F) for _ in range(3)); s.END=END
    def put(s,b,x,t,g=1):
        i=max(0,int(t*F)); x=x[:max(0,len(b)-i)]; b[i:i+len(x)]+=x*g
    def f(s,x,t,g): s.put(s.fx,x,t,g)
    def voices(s,talk,gain={}):
        for i,a in talk.AUD.items():
            a=resample_poly(a,2,1); a=sosfilt(butter(2,85,'high',fs=F,output='sos'),a); a=a/np.sqrt((a[abs(a)>.03]**2).mean())*.13*gain.get(i,1); a=a+.2*bp(a,2500,6000); s.put(s.vo,np.tanh(a*2.2)/1.6,talk.S[i])
        ir=rng.normal(size=int(.2*F))*np.exp(-X(.2)*24); ir=bp(ir,300,5000); ir/=np.sqrt((ir**2).sum()); s.vo=s.vo+.05*fftconvolve(s.vo,ir)[:len(s.vo)]
    def music(s,quiet,end,bpm=112):
        prog=[(45,[57,60,64]),(50,[57,62,65]),(43,[59,62,67]),(48,[60,64,67])]; mel=[69,None,72,71,69,None,76,None,74,None,77,76,74,None,69,None,71,74,None,79,77,None,74,71,72,None,76,79,76,None,72,None]
        k=0; t=0.
        while t<end:
            if not any(a<t<b for a,b in quiet):
                b,ch=prog[(k//8)%4]
                if k%4==0: s.put(s.mu,pluck(b if k%8==0 else b+7,.7),t,.55)
                if k%4==2: [s.put(s.mu,pluck(c,.3),t,.2) for c in ch]
                if mel[k%32]: s.put(s.mu,pluck(mel[k%32],.4),t,.26)
                if k%2: x=X(.04); s.put(s.mu,bp(rng.normal(size=len(x)),6000,12000)*np.exp(-x*110),t,.12)
            k+=1; t=k*30/bpm
    def sting(s,p):
        x=X(.18)
        for o in(0,.16): s.f(np.sin(2*np.pi*(150*x-180*x**2))*np.exp(-x*18),p+o,.7)
        s.f(noise(.7,5000,13000,lambda u:np.exp(-u*5)),p+.34,.35)
        for j,m in enumerate((67,71,72)): s.put(s.mu,pluck(m,.8)+pluck(m-12,.8),p+.75+j*.17,.4)
    def save(s,path='/tmp/reel/mix.wav'):
        env=np.convolve(abs(s.vo),np.ones(4800)/4800,'same'); duck=1-.55*np.clip(env/.05,0,1)
        m=(s.vo+s.mu*.16*duck+s.fx*.42)[:s.N]; m[-3000:]*=np.linspace(1,0,3000); m=np.tanh(m*1.15)*.9; sf.write(path,np.stack([m,m],1),F,subtype='PCM_16'); print('sound',round(s.N/F,2),'peak',abs(m).max().round(2))
