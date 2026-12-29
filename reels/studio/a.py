import numpy as np,soundfile as sf
R=48000;D=28.5;N=int(D*R);g=np.random.default_rng(5);m=np.zeros(N+3*R)
def put(x,t,a): i=int(t*R);m[i:i+len(x)]+=x*a
def ar(d): return np.arange(int(d*R))/R
def kick(): x=ar(.3);return np.sin(2*np.pi*(50*x+4.5*(1-np.exp(-x*32))))*np.exp(-x*11)
def hat(d=60): x=ar(.09);n=np.diff(g.normal(size=len(x)+1));return n*np.exp(-x*d)*.35
def clap(): x=ar(.2);n=np.diff(g.normal(size=len(x)+1));return n*np.exp(-x*22)*.5
def pl(f,d=.8):
    x=ar(d);return sum(np.sin(2*np.pi*f*k*x)/k**1.6*np.exp(-x*(4+2*k)) for k in range(1,7))
def bass(f,d): x=ar(d);return np.tanh(2*np.sin(2*np.pi*f*x))*np.minimum(1,(d-x)*30)*np.minimum(1,x*200)
def tick(f): x=ar(.07);return np.sin(2*np.pi*f*x)*np.exp(-x*70)+.3*g.normal(size=len(x))*np.exp(-x*400)
def wh(d): x=ar(d);n=np.convolve(g.normal(size=len(x)),np.ones(12)/12,'same');return n*np.sin(np.pi*x/d)**2*2
def mar(f,d=.4): x=ar(d);return (np.sin(2*np.pi*f*x)+.35*np.sin(2*np.pi*f*3.9*x)*np.exp(-x*18))*np.exp(-x*9)
b=60/128
def groove(a,z,g0=1):
    ch=[(146.8,[0,4,7]),(110,[0,4,7]),(123.5,[0,3,7]),(98,[0,4,7])];t=a;k=0
    while t<z-.05:
        f,c=ch[(k//4)%4];put(kick(),t,.75*g0)
        if k%2: put(clap(),t,.32*g0)
        put(hat(),t+b/2,.3*g0);put(bass(f/2,b*.8),t,.13*g0)
        for j in range(2): put(mar(f*4*2**(c[(k+j)%3]/12)),t+j*b/2,.2*g0)
        k+=1;t+=b
def sneak(a,z):
    s=[0,None,3,None,7,6,3,None,0,None,-2,None,-5,-2,0,None];t=a;i=0
    while t<z-.05:
        n=s[i%16]
        if n is not None: put(mar(293.7*2**(n/12)),t,.26)
        if i%4==0: put(pl(73.4 if i%8==0 else 98,.5),t,.3)
        t+=b/2;i+=1
def pop(t,f=700,a=.45): y=ar(.12);put(np.sin(2*np.pi*(f*y+1800*y*y))*np.exp(-y*26),t,a)
def horn(t,d=.22,a=.16): y=ar(d);put(sum(np.sign(np.sin(2*np.pi*f*y)) for f in(392,494))*np.minimum(1,(d-y)*60)*np.minimum(1,y*200),t,a)
def eng(t0,t1,a=.12):
    y=ar(t1-t0);f=62+4*np.sin(2*np.pi*3*y);ph=2*np.pi*np.cumsum(f)/R;put(np.tanh(2*np.sin(ph)+np.sin(2.01*ph))*np.minimum(1,(t1-t0-y)*10)*np.minimum(1,y*20),t0,a)
off=3.8+(1.48-.15)/1.15
groove(0,off);eng(0,off,.07)
for i in range(9): pop(.1+i*.19,800+110*(i%4),.16)
put(wh(.35),1.6,.35);put(wh(.35),3.65,.35);horn(4.0);horn(4.3)
# انطفاء
y=ar(1.1);put(np.tanh(3*np.sin(2*np.pi*(75*y-28*y*y)))*(np.sin(2*np.pi*(14*y-4*y*y))>-.2)*np.exp(-y*1.8),off,.4);put(kick(),off,1);put(kick(),off+.25,.8)
y=ar(1.2);put(np.convolve(g.normal(size=len(y)),np.ones(4)/4,'same')*np.exp(-y*2.2),off+.35,.22)
sneak(6.35,10.8)
for i,n in enumerate((0,4,7,12)): put(pl(587*2**(n/12),1),9.1+i*.07,.2)
put(wh(.35),10.65,.4);y=ar(.16);put(np.sign(np.sin(2*np.pi*1850*y))*.4,11.62,.3)
for i,n in enumerate((0,4,7,11,14)): put(pl(440*2**(n/12),1),11.88+i*.06,.18)
groove(11.85,13.65,.6)
y=ar(1.0);put(g.normal(size=len(y))*np.exp(-y*3),13.75,.10);sneak(13.75,15.6)
y=ar(.5);put(g.normal(size=len(y))*(np.sin(2*np.pi*50*y)>.2)*np.exp(-y*7),14.78,.3);put(kick(),14.78,1)
for i in range(6): pop(15.85+i*.17,800+110*(i%4),.2)
put(wh(.3),16.95,.4);put(kick(),17.23,1.1);put(tick(900),17.23,.8);put(tick(300),17.24,1)
for i,n in enumerate((0,4,7,12,16)): put(pl(587*2**(n/12),1.4),17.3+i*.06,.22)
eng(17.6,23,.09);groove(17.3,19.9);horn(18.1,.12);horn(18.27,.3)
put(wh(.4),21.1,.35)
sneak(20.4,21.2);groove(21.25,28.1)
for tt in(23.05,): put(wh(.4),tt,.45)
for tt,f in((23.35,600),(24.65,760),(25.07,860),(25.97,980)): pop(tt,f,.4)
horn(27.95,.12);horn(28.1,.2)
V=np.zeros(N)
for i,t in enumerate((0,3.77,6.35,8.37,15.77,18.48,20.5,23.23)):
    x,_=sf.read(f'v{i}.wav');j=int(t*R);x=x[:N-j];V[j:j+len(x)]+=x*(.9/np.abs(x).max());print(i,t,round(t+len(x)/R,2))
m=np.tanh(m[:N]);e=np.convolve(np.abs(V),np.ones(4800)/4800,'same');m*=1-.55*np.clip(e*9,0,1);q=int(.15*R);m[-q:]*=np.linspace(1,0,q)
sf.write('mix.wav',np.tanh(V+m*.34)*.85,R)
