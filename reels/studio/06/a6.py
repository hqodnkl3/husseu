# صوت ريلز 05: موسيقى واحدة متواصلة + مؤثرات ناعمة + جملة معلّق واحدة بلا قص
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfiltfilt,fftconvolve
R=48000;D=36.7;N=int(D*R);P=N+3*R;g=np.random.default_rng(6);MU=np.zeros((P,2));FX=np.zeros((P,2))
ar=lambda d:np.arange(int(d*R))/R
nz=lambda n:g.normal(size=n)
def flt(x,lo=None,hi=None):
    if lo:x=sosfiltfilt(butter(2,lo,'high',fs=R,output='sos'),x)
    if hi:x=sosfiltfilt(butter(2,hi,'low',fs=R,output='sos'),x)
    return x
def put(B,x,t,a,pan=0,at=.003,rl=.03):
    x=x.copy();n=len(x);k=min(int(at*R),n//2);r=min(int(rl*R),n//2);x[:k]*=np.sin(np.linspace(0,np.pi/2,k))**2;x[-r:]*=np.cos(np.linspace(0,np.pi/2,r))**2
    i=int(t*R);x=x[:P-i];B[i:i+len(x),0]+=x*a*np.cos((pan+1)*np.pi/4)*1.414;B[i:i+len(x),1]+=x*a*np.sin((pan+1)*np.pi/4)*1.414
b=60/120
# ---- الآلات
x=ar(.42);DM=np.sin(2*np.pi*(62*x+2.6*(1-np.exp(-x*32))))*np.exp(-x*8.5)
x=ar(.13);TK=(np.sin(2*np.pi*395*x)*.6*np.exp(-x*42)+flt(nz(len(x)),1200,7000)*.5*np.exp(-x*48))
x=ar(.07);SH=flt(nz(len(x)),5500,12000)*np.exp(-x*55)
def oud(f,d=.9):
    x=ar(d);s=sum(np.sin(2*np.pi*f*k*x*(1+.00025*k*k)+k)/k**1.35*np.exp(-x*(3.2+1.5*k)) for k in range(1,10));return s+.4*np.sin(2*np.pi*f*1.003*x)*np.exp(-x*4)
def bass(f,d): x=ar(d);return (np.sin(2*np.pi*f*x)+.28*np.sin(4*np.pi*f*x))*np.exp(-x*2.2)
def pad(f,d): x=ar(d);return sum(np.sin(2*np.pi*f*r*x+p)*(1+.12*np.sin(2*np.pi*.4*x+p)) for r,p in((1,0),(1.003,1),(1.5,2),(2.002,3)))/4
rt=130.81;H=[0,2,3.5,5,7,9,10,12];n=lambda k:rt*2**((H[k%7]+12*(k//7))/12)
A=[(0,4),(1,3),(1.5,4),(2,5),(3,4),(4,3),(5,2),(5.5,3),(6,4),(7,2)]
Bm=[(0,2),(.5,3),(1,4),(2,3),(2.5,2),(3,1),(4,2),(5,1),(5.5,2),(6,0)]
C_=[(0,7),(1,6),(1.5,5),(2,4),(3,5),(4,4),(4.5,3),(5,2),(6,3),(7,4)]
seq=[C_,A,Bm,A,C_,Bm,A,C_,A,Bm];roots=[0,3,0,4,0,3,0,4,3,0]
beats=int(D/b)+1
for i in range(beats*4):   # ست عشريات، بلا أي توقف من البداية للنهاية
    t=i*b/4;s=i%16
    if t>36.3:break
    if s in(0,6,8):put(MU,DM,t,.62 if s!=6 else .42)
    if s in(4,10,12):put(MU,TK,t,.30 if s!=10 else .19,.18)
    if s in(3,14,15):put(MU,TK,t,.09,.3)
    if i%2==0:put(MU,SH,t,.10 if i%4 else .065,-.3)
for p in range(10):
    t0=p*8*b
    for o,k in seq[p]:
        t=t0+o*b
        if t<36.1:put(MU,oud(n(k)*2),t,.17,-.15)
        if t<36.1 and p in(1,3,4,6,7,8):put(MU,oud(n(k)*4,.6),t+.012,.045,.35)
    r=n(roots[p])/2
    for o in(0,1.5,3,4,5.5,7):
        if t0+o*b<36.2:put(MU,bass(r,.62*b*1.6),t0+o*b,.25,0,.006,.06)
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

Q=lambda q:q/1.12
_p=put
def bang(q,a=.9): x=ar(1.5);put(FX,flt(nz(len(x)),50,2200)*np.exp(-x*3.2),Q(q),a,0,.004,.3);x=ar(.7);put(FX,np.sin(2*np.pi*(46*x+4*(1-np.exp(-x*14))))*np.exp(-x*5),Q(q),a*.9,0,.004,.1)
def thud(q,a=.6): x=ar(.32);put(FX,np.sin(2*np.pi*(70*x+2*(1-np.exp(-x*30))))*np.exp(-x*13)+flt(nz(len(x)),200,1500)*.3*np.exp(-x*35),Q(q),a,0,.002)
def chalk(q,d,a=.12):
    for i in range(int(d/.075)): x=ar(.05);put(FX,flt(nz(len(x)),1800,7000)*np.exp(-x*60),Q(q)+i*.075+g.uniform(0,.02),a*g.uniform(.5,1),-.2,.001)
def ding(q,f=1318,a=.12): x=ar(1.1);put(FX,(np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*f*2.76*x))*np.exp(-x*5),Q(q),a,.2,.002)
def buzz(q,d,a): x=ar(d);put(FX,(np.sign(np.sin(2*np.pi*100*x))*.4+np.sin(2*np.pi*200*x)*.4)*(.7+.3*np.sin(2*np.pi*13*x)),Q(q),a,0,.05,.08)
whoosh(0,.4,.2);buzz(.1,1.2,.045);meow(Q(1.5),.07,1.3,.45);click(Q(3.55),.5);bang(3.62,.95);whoosh(Q(3.65),1.1,.6,200,2600);meow(Q(3.95),.10,1.6,.7);slide(Q(4.1),900,300,.7,.05)
slide(Q(5.04),320,900,.5,.09);whoosh(Q(5.04),.55,.3)
for i in range(4): pop(Q(5.74+i*.45),620+i*110,.15)
chalk(5.8,1.4,.06);chalk(7.52,.72,.2);whoosh(Q(8.35),.3,.2)
for i in range(9): thud(8.55+i*.1,.34)
meow(Q(9.7),.07,-.6,.5)
whoosh(Q(10.3),.35,.25);thud(11.36,.85);ding(11.42)
whoosh(Q(12.36),.3,.25);thud(13.2,.75);slide(Q(13.25),420,150,.6,.10)
meow(Q(14.3),.06,-.7,.6);whoosh(Q(15.15),.5,.3);bang(15.72,.65);whoosh(Q(15.72),.8,.45)
whoosh(Q(17.15),.6,.4);ding(17.8,880,.09)
pop(Q(18.02),820,.16);whoosh(Q(18.77),.5,.35);pop(Q(19.27),700);buzz(19.25,.8,.03);thud(19.69,.8);click(Q(19.69),.5)
for i in range(6): pop(Q(20.15+i*.14),600+90*i,.10)
for q in (21.46,21.96,22.31): slide(Q(q),260,560,.3,.06)
click(Q(21.96),.4);click(Q(22.3),.4);click(Q(22.66),.45);pop(Q(22.75),900);click(Q(23.3),.45);pop(Q(23.35),1000)
click(Q(24.15),.6);thud(24.25,.5);fan(Q(24.5),Q(25.65),.14);x=ar(.6);put(FX,np.sin(2*np.pi*(150*x-70*x*x))*np.exp(-x*3),Q(25.62),.18,0,.02,.1);pop(Q(25.75),420,.2)
whoosh(Q(26.36),.3,.2);ding(26.45,1568,.08);pop(Q(26.98),330,.2);slide(Q(27.1),400,200,.3,.09)
fan(Q(27.5),Q(30.6),.08);meow(Q(29.9),.05,-.4,.6)
whoosh(Q(30.65),.4,.3);thud(30.95,.35);thud(31.15,.35);whoosh(Q(31.8),.4,.15)
for i in range(3): whoosh(Q(33.0+i*.38),.28,.16)
whoosh(Q(34.25),.7,.16);whoosh(Q(35.5),.4,.2);ding(36.45,1760,.10);whoosh(Q(36.52),.4,.22);pop(Q(37.0),700,.1)
whoosh(Q(38.35),.4,.22)
for q,f in((38.65,640),(38.8,800),(38.95,960)): pop(Q(q),f,.09)
# ---- صدى غرفة خفيف وتجميع
k=ar(.7);ir=np.stack([flt(nz(len(k)),300,5000)*np.exp(-k*9) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
rv=lambda B,w:B+w*np.stack([fftconvolve(B[:,c],ir[:,c])[:P] for c in(0,1)],1)
MU=rv(MU,.16)[:N];FX=rv(FX,.14)[:N];tt=np.arange(N)/R
v,_=sf.read('v.wav');VO=np.zeros(N);n_=min(N,len(v));VO[:n_]=v[:n_];VO*=10**(-17/20)/np.sqrt(np.mean(v[np.abs(v)>.01]**2))
env=np.convolve(np.abs(VO)[::480],np.ones(25)/25,'same');env=np.interp(np.arange(N),np.arange(len(env))*480,env);act=np.clip(env/.05,0,1);from scipy.ndimage import uniform_filter1d as uf
act=uf(act,int(.25*R));duck=1-.50*act
MU/=np.sqrt(np.mean(MU**2))/10**(-20.5/20)
FX*=.60;mu=MU*duck[:,None];fx=FX*(1-.30*act)[:,None]
end=np.clip((D-tt)/.35,0,1)**.7
M=(mu+fx+VO[:,None])*end[:,None]
# محدد ذروة ناعم مسبق النظر
pk=np.abs(M).max(1);M*=1.28;T=.80;pk=np.abs(M).max(1);need=np.minimum(1,T/np.maximum(pk,1e-9));from scipy.ndimage import minimum_filter1d,uniform_filter1d
w=int(.012*R);G=uniform_filter1d(minimum_filter1d(need,2*w+1),2*w+1);M*=G[:,None]
print('أقصى خفض dB',round(20*np.log10(G.min()),1))
sf.write('mix6.wav',M,R,subtype='PCM_24');sf.write('mu.wav',MU,R);sf.write('vo.wav',VO,R)
