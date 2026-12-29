# صوت ريلز 05: موسيقى واحدة متواصلة + مؤثرات ناعمة + جملة معلّق واحدة بلا قص
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfiltfilt,fftconvolve
R=48000;D=33.4;N=int(D*R);P=N+3*R;g=np.random.default_rng(5);MU=np.zeros((P,2));FX=np.zeros((P,2))
ar=lambda d:np.arange(int(d*R))/R
nz=lambda n:g.normal(size=n)
def flt(x,lo=None,hi=None):
    if lo:x=sosfiltfilt(butter(2,lo,'high',fs=R,output='sos'),x)
    if hi:x=sosfiltfilt(butter(2,hi,'low',fs=R,output='sos'),x)
    return x
def put(B,x,t,a,pan=0,at=.003,rl=.03):
    x=x.copy();n=len(x);k=min(int(at*R),n//2);r=min(int(rl*R),n//2);x[:k]*=np.sin(np.linspace(0,np.pi/2,k))**2;x[-r:]*=np.cos(np.linspace(0,np.pi/2,r))**2
    i=int(t*R);x=x[:P-i];B[i:i+len(x),0]+=x*a*np.cos((pan+1)*np.pi/4)*1.414;B[i:i+len(x),1]+=x*a*np.sin((pan+1)*np.pi/4)*1.414
b=60/114
# ---- الآلات
x=ar(.42);DM=np.sin(2*np.pi*(62*x+2.6*(1-np.exp(-x*32))))*np.exp(-x*8.5)
x=ar(.13);TK=(np.sin(2*np.pi*395*x)*.6*np.exp(-x*42)+flt(nz(len(x)),1200,7000)*.5*np.exp(-x*48))
x=ar(.07);SH=flt(nz(len(x)),5500,12000)*np.exp(-x*55)
def oud(f,d=.9):
    x=ar(d);s=sum(np.sin(2*np.pi*f*k*x*(1+.00025*k*k)+k)/k**1.35*np.exp(-x*(3.2+1.5*k)) for k in range(1,10));return s+.4*np.sin(2*np.pi*f*1.003*x)*np.exp(-x*4)
def bass(f,d): x=ar(d);return (np.sin(2*np.pi*f*x)+.28*np.sin(4*np.pi*f*x))*np.exp(-x*2.2)
def pad(f,d): x=ar(d);return sum(np.sin(2*np.pi*f*r*x+p)*(1+.12*np.sin(2*np.pi*.4*x+p)) for r,p in((1,0),(1.003,1),(1.5,2),(2.002,3)))/4
rt=146.83;H=[0,1,4,5,7,8,11,12];n=lambda k:rt*2**((H[k%7]+12*(k//7))/12)
A=[(0,4),(1,3),(1.5,4),(2,5),(3,4),(4,3),(5,2),(5.5,3),(6,4),(7,2)]
Bm=[(0,2),(.5,3),(1,4),(2,3),(2.5,2),(3,1),(4,2),(5,1),(5.5,2),(6,0)]
C_=[(0,7),(1,6),(1.5,5),(2,4),(3,5),(4,4),(4.5,3),(5,2),(6,3),(7,4)]
seq=[A,Bm,A,C_,Bm,A,C_,Bm];roots=[0,1,0,3,0,0,3,0]
beats=int(D/b)+1
for i in range(beats*4):   # ست عشريات، بلا أي توقف من البداية للنهاية
    t=i*b/4;s=i%16
    if t>33.1:break
    if s in(0,6,8):put(MU,DM,t,.62 if s!=6 else .42)
    if s in(4,10,12):put(MU,TK,t,.30 if s!=10 else .19,.18)
    if s in(3,14,15):put(MU,TK,t,.09,.3)
    if i%2==0:put(MU,SH,t,.10 if i%4 else .065,-.3)
for p in range(8):
    t0=p*8*b
    for o,k in seq[p]:
        t=t0+o*b
        if t<32.9:put(MU,oud(n(k)*2),t,.17,-.15)
        if t<32.9 and p in(2,3,5,6):put(MU,oud(n(k)*4,.6),t+.012,.045,.35)
    r=n(roots[p])/2
    for o in(0,1.5,3,4,5.5,7):
        if t0+o*b<33:put(MU,bass(r,.62*b*1.6),t0+o*b,.25,0,.006,.06)
    L=min(8*b+.35,D-t0)
    if L>.5:put(MU,pad(r*2,L),max(0,t0-.12),.21,0,.3,.35)
# ---- مؤثرات ناعمة
def whoosh(t,d,a,lo=250,hi=3200,pan=0): x=ar(d);put(FX,flt(nz(len(x)),lo,hi)*np.sin(np.pi*x/d)**2,t,a,pan,.02,.05)
def pop(t,f=700,a=.16,pan=0): x=ar(.14);put(FX,np.sin(2*np.pi*(f*x+1500*x*x))*np.exp(-x*24),t,a,pan)
def click(t,a=.3): x=ar(.09);put(FX,(np.sin(2*np.pi*1100*x)*.6+np.sin(2*np.pi*240*x))*np.exp(-x*55),t,a,0,.001)
def slide(t,f0,f1,d,a): x=ar(d);f=np.linspace(f0,f1,len(x));put(FX,np.sin(2*np.pi*np.cumsum(f)/R)*np.sin(np.pi*x/d)**.8,t,a,0,.02,.06)
def meow(t,a=.1,up=1,d=.55):
    x=ar(d);u=x/d;f=(560+260*np.sin(np.pi*u**.8)*up)*(1+.012*np.sin(2*np.pi*6*x));ph=2*np.pi*np.cumsum(f)/R;put(FX,(np.sin(ph)+.5*np.sin(2*ph)+.22*np.sin(3*ph))*np.sin(np.pi*u)**.8,t,a,.1,.03,.08)
def fan(t0,t1,a): x=ar(t1-t0);f=60+70*(1-np.exp(-x*2.5));ph=2*np.pi*np.cumsum(f)/R;put(FX,np.sin(ph)*.6+.25*np.sin(2*ph)+flt(nz(len(x)),150,900)*.35,t0,a,0,.35,.35)
meow(.45,.07);click(2.05,.4);fan(2.2,3.9,.10)
x=ar(1.5);put(FX,flt(nz(len(x)),60,1800)*np.exp(-x*2.6),3.6,.95,0,.02,.3);x=ar(.7);put(FX,np.sin(2*np.pi*(48*x+4*(1-np.exp(-x*14))))*np.exp(-x*5),3.6,.8,0,.004,.1);whoosh(3.6,1.2,.7,200,2600)
pop(5.05,900,.13);pop(5.32,900,.13);whoosh(5.5,.5,.18,300,1500)
whoosh(5.85,.6,.25);x=ar(.3);put(FX,np.sin(2*np.pi*95*x)*np.exp(-x*16)+flt(nz(len(x)),400,1800)*.3*np.exp(-x*30),6.88,.6)
slide(7.8,320,900,.55,.09);whoosh(7.8,.6,.3)
meow(9.0,.07,1.2,.45);pop(8.7,700);pop(9.35,820);whoosh(10.25,1.0,.4)
for t,f,p in((11.4,587.3,0),(11.9,740,.4),(12.4,880,-.4)):put(FX,oud(f,1.0),t,.2,p)
whoosh(14.2,.5,.22);meow(15.8,.08,1.3)
click(18.35,.5);x=ar(.8);put(FX,np.sin(2*np.pi*(150*x-55*x*x))*np.exp(-x*3.2),18.36,.22,0,.004,.1);pop(18.6,820)
slide(19.3,300,720,.7,.08);whoosh(19.3,.75,.28);click(20.05,.42);pop(20.2,900)
slide(21.25,1050,620,.42,.10);meow(21.35,.07,-1,.45)
fan(23.15,26.3,.08);meow(23.6,.08,1.2);slide(24.75,280,1000,1.3,.07);whoosh(24.75,1.5,.42,300,2400);meow(25.0,.11,1.5,.9);pop(25.75,520,.18)
whoosh(26.15,.4,.24);pop(27.2,640,.12);pop(27.35,760,.12);whoosh(28.35,.4,.16);pop(29.32,1300,.12);whoosh(31.0,.4,.18)
for t,f in((31.35,640),(31.6,800)):pop(t,f,.08)
# ---- صدى غرفة خفيف وتجميع
k=ar(.7);ir=np.stack([flt(nz(len(k)),300,5000)*np.exp(-k*9) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
rv=lambda B,w:B+w*np.stack([fftconvolve(B[:,c],ir[:,c])[:P] for c in(0,1)],1)
MU=rv(MU,.16)[:N];FX=rv(FX,.14)[:N];tt=np.arange(N)/R
VS,VT=29.20,28.20                       # بداية من سكتة طبيعية، بلا قص ولا تسريع
v,_=sf.read('v.wav');v=v[int(VS*R):];v=np.concatenate([v,np.zeros(R)])[:N-int(VT*R)];f=int(.03*R);v=v.copy();v[:f]*=np.linspace(0,1,f)
VO=np.zeros(N);VO[int(VT*R):int(VT*R)+len(v)]=v*(10**(-17/20)/np.sqrt(np.mean(v[np.abs(v)>.01]**2)))
duck=1-.56*np.clip((tt-27.9)/.45,0,1)**2*(3-2*np.clip((tt-27.9)/.45,0,1))   # انخفاض واحد ناعم تحت الكلام
MU/=np.sqrt(np.mean(MU**2))/10**(-19.5/20)
FX*=.62;mu=MU*duck[:,None];fx=FX*(1-.35*np.clip((tt-27.9)/.45,0,1))[:,None]
end=np.clip((D-tt)/.35,0,1)**.7
M=(mu+fx+VO[:,None])*end[:,None]
# محدد ذروة ناعم مسبق النظر
pk=np.abs(M).max(1);M*=1.28;T=.80;pk=np.abs(M).max(1);need=np.minimum(1,T/np.maximum(pk,1e-9));from scipy.ndimage import minimum_filter1d,uniform_filter1d
w=int(.012*R);G=uniform_filter1d(minimum_filter1d(need,2*w+1),2*w+1);M*=G[:,None]
print('أقصى خفض dB',round(20*np.log10(G.min()),1))
sf.write('mix5.wav',M,R,subtype='PCM_24');sf.write('mu.wav',MU,R);sf.write('vo.wav',VO,R)
