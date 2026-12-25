import numpy as np,soundfile as sf,subprocess
R=48000;D=33.4;N=int(D*R);g=np.random.default_rng(9);m=np.zeros(N+4*R)
subprocess.run('ffmpeg -v error -y -i n.mp3 -ar 48000 -ac 1 v.wav',shell=True)
def put(x,t,a):
    i=int(t*R);m[i:i+len(x)]+=x*a
def ar(d): return np.arange(int(d*R))/R
nz=lambda n:g.normal(size=n)
def doum(): x=ar(.35);return np.sin(2*np.pi*(72*x+3*(1-np.exp(-x*30))))*np.exp(-x*9)
def tek(k=1): x=ar(.12);return (np.sin(2*np.pi*410*x)*.5+np.diff(nz(len(x)+1))*.5)*np.exp(-x*38)*k
def rq(): x=ar(.09);return np.diff(nz(len(x)+1))*np.exp(-x*50)*.4
def oud(f,d=.6): x=ar(d);return sum(np.sin(2*np.pi*f*k*x*(1+.0004*k*k))/k**1.2*np.exp(-x*(5+2.4*k)) for k in range(1,9))*np.minimum(1,x*900)
def bass(f,d): x=ar(d);return np.tanh(2*np.sin(2*np.pi*f*x))*np.minimum(1,(d-x)*30)*np.minimum(1,x*200)
def wh(d,a=1): x=ar(d);n=np.convolve(nz(len(x)),np.ones(14)/14,'same');return n*np.sin(np.pi*x/d)**2*2.2
def pop(t,f=700,a=.4): y=ar(.12);put(np.sin(2*np.pi*(f*y+1800*y*y))*np.exp(-y*26),t,a)
def clk(t,a=1): y=ar(.05);put(nz(len(y))*np.exp(-y*160)+np.sin(2*np.pi*1500*y)*np.exp(-y*110),t,a)
def hum(t0,t1,f=50,a=.1): y=ar(t1-t0);put((np.sin(2*np.pi*f*2*y)+.5*np.sin(2*np.pi*f*4*y)+.25*np.sign(np.sin(2*np.pi*f*2*y)))*np.minimum(1,y*12)*np.minimum(1,(t1-t0-y)*12),t0,a)
b=60/114
H=[0,1,4,5,7,8,11,12]
mel=[4,3,4,5,4,3,2,None,3,2,3,4,3,2,1,None]
def groove(a,z,gn=1,full=True,root=146.8):
    t=a;i=0
    while t<z-.05:
        s=i%8
        if s in(0,3,4): put(doum(),t,(.8 if s!=3 else .5)*gn)
        if s in(1,2,6): put(tek(),t,.4*gn)
        put(rq(),t,.25*gn)
        if s in(0,4): put(bass(root/2*(1 if (i//8)%4!=2 else 2**(1/12)),b*.9),t,.16*gn)
        n=mel[i%16]
        if full and n is not None: put(oud(root*2*2**(H[n]/12)),t,.2*gn)
        t+=b/2;i+=1
def sneak(a,z):
    t=a;i=0;s=[0,None,4,None,1,None,0,-1]
    while t<z-.05:
        n=s[i%8]
        if n is not None: put(oud(146.8*2**(n/12),.5),t,.3)
        if i%2: put(rq(),t,.2)
        t+=b/2;i+=1
def spin(t0,t1,a=.13):
    y=ar(t1-t0);f=38+95*(1-np.exp(-y*2.2));ph=2*np.pi*np.cumsum(f)/R;put((np.tanh(1.6*np.sin(ph))+.4*np.sin(3*ph)+.12*nz(len(y)))*np.minimum(1,(t1-t0-y)*9)*np.minimum(1,y*9),t0,a)

def meow(t,up=1,a=.16,d=.5): y=ar(d);f=(620+300*np.sin(np.pi*(y/d)**.7)*up);ph=2*np.pi*np.cumsum(f)/R;put((np.sin(ph)+.45*np.sin(2*ph)+.2*np.sin(3*ph))*np.sin(np.pi*y/d)**.6,t,a)
def slide(t,f0,f1,d,a=.2): y=ar(d);f=np.linspace(f0,f1,len(y));put(np.sin(2*np.pi*np.cumsum(f)/R)*np.sin(np.pi*y/d)**.5,t,a)
def boomn(t,a=1): y=ar(1.3);put(np.convolve(nz(len(y)),np.ones(13)/13,'same')*np.exp(-y*2.6)*2.4,t,.8*a);put(doum(),t,1.6*a)
def siz(t0,t1,a=.035): y=ar(t1-t0);put(np.diff(nz(len(y)+1))*np.minimum(1,(t1-t0-y)*8)*np.minimum(1,y*8)*(.7+.3*np.sin(2*np.pi*7*y)),t0,a)
siz(0,3.6);groove(0,2.6,1);meow(.35,1,.12);clk(2.05,1.3);put(doum(),2.05,.8);spin(2.15,3.6,.2);sneak(2.65,3.55);slide(2.7,200,900,.85,.12)
boomn(3.6,1.3);put(wh(1.0),3.6,1.2);hum(3.6,3.7,50,.1)
for i in range(3): put(wh(.35),3.75+i*.28,.6)
for t in(5.05,5.32): pop(t,1200,.35)
y=ar(.25);put(nz(len(y))*np.exp(-y*16)*.5+np.sin(2*np.pi*260*y)*np.exp(-y*14),5.45,.4);slide(5.45,500,180,.35,.15)
sneak(5.92,6.85)
for i,t in enumerate((5.98,6.12,6.26,6.4,6.54,6.68)): put(tek(),t,.7);clk(t+.05,.3)
put(doum(),6.88,1.5);clk(6.88,1);meow(7.2,-1,.1,.4)
y=ar(.6);put(np.sin(2*np.pi*(300*y+900*y*y))*(np.sin(2*np.pi*24*y)*.5+.5)+.25*nz(len(y)),7.8,.2)
sneak(8.45,10.0);meow(9.05,1.3,.12,.4);pop(8.7,800);pop(9.35,900)
put(wh(.9),10.3,.9);clk(10.35,.8);groove(10.05,11.4,.55,False)
for t,f in((11.4,0),(11.9,4),(12.4,7)): put(oud(293.7*2**(f/12),1.0),t,.5);put(doum(),t,.9);clk(t,.5)
for i in range(6): put(oud(293.7*2**((0,4,7)[i%3]/12),.4),12.9+i*.13,.3)
groove(13.7,17.75,.85);hum(13.7,17.7,50,.03)
for i in range(8): put(wh(.25),14.25+i*.44,.22)
meow(15.85,1.4,.13,.45)
for i in range(16): put(tek(),15.85+i*.118,.22)
clk(18.35,1.6);put(doum(),18.35,1.9);y=ar(.9);put(np.sin(2*np.pi*(180*y-70*y*y))*np.exp(-y*2.6),18.4,.3);pop(18.6,900)
sneak(18.95,19.3);slide(19.3,300,1100,.7,.2);put(wh(.7),19.3,.6);clk(20.05,1.5);clk(20.13,1.5);put(doum(),20.08,1.3);pop(20.2,1000)
groove(20.85,21.3,.7,False)
y=ar(.42);put(np.sin(2*np.pi*(1500*y-900*y*y)+2*np.sin(2*np.pi*31*y))*np.minimum(1,(.42-y)*8),21.25,.2);meow(21.3,-1,.14,.4)
groove(21.7,24.65,1)
for i in range(11): put(tek(),21.75+i*.118,.2)
spin(23.15,24.7,.1);put(wh(1.2),23.2,.45);siz(23.15,24.7);meow(23.7,1.2,.13)
spin(24.7,26.15,.22);slide(24.7,250,1300,1.3,.13)
for i in range(6): slide(24.8+.12*i,700+90*i,1500,.18,.16);clk(25.3+.12*i,.6)
meow(24.95,1.8,.2,1.0);pop(25.75,500,.5)
put(wh(.35),26.2,.5);groove(26.25,33.0,.75);pop(27.2);pop(27.35,850);put(wh(.3),28.4,.4)
y=ar(.14);put(np.sign(np.sin(2*np.pi*1850*y))*.4,29.3,.35)
for i,n in enumerate((0,4,7,11,14)): put(oud(440*2**(n/12),1),29.45+i*.05,.18)
put(wh(.35),31.05,.4)
for t,f in((31.2,600),(31.4,800),(31.5,900),(31.65,1050)): pop(t,f,.35)
meow(32.7,1,.12)
v,_=sf.read('v.wav');v=v/np.abs(v).max()*.95;V=np.zeros(N)
def say(a0,a1,t,sp=1.0):
    x=v[int(a0*R):int(a1*R)].copy();f=int(.012*R);x[:f]*=np.linspace(0,1,f);x[-f*2:]*=np.linspace(1,0,f*2)
    if sp!=1:
        sf.write('q.wav',x,R);subprocess.run(f'ffmpeg -v error -y -i q.wav -af atempo={sp} q2.wav',shell=True);x,_=sf.read('q2.wav')
    i=int(t*R);x=x[:N-i];V[i:i+len(x)]+=x;print(t,round(t+len(x)/R,2))
say(2.83,3.88,1.5);say(6.28,6.74,7.84);say(7.33,7.64,8.48);say(11.24,12.60,10.02);say(15.40,17.22,13.66,1.1);say(27.02,29.42,26.25,1.12);say(29.42,32.30,28.42,1.12);say(32.30,34.5,31.1,1.1)
q=np.sqrt(np.convolve(V**2,np.ones(9600)/9600,'same'));V*=np.clip(.16/np.maximum(q,.03),.8,1.7)
m=np.tanh(m[:N]);e=np.convolve(np.abs(V),np.ones(4800)/4800,'same');m*=1-.55*np.clip(e*9,0,1);k=int(.2*R);m[-k:]*=np.linspace(1,0,k)
sf.write('mix.wav',np.tanh(V+m*.52)*.85,R)
