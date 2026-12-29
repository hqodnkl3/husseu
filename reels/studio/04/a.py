import numpy as np,soundfile as sf,subprocess
R=48000;D=36.3;N=int(D*R);g=np.random.default_rng(9);m=np.zeros(N+4*R)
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
b=60/108
H=[0,1,4,5,7,8,11,12]
mel=[0,2,1,0,2,3,4,None,4,3,2,1,2,1,0,None]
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
groove(0,2.75,.95);put(wh(.5),1.35,.5);sneak(2.8,3.85);clk(3.62,.9);hum(3.62,3.93,50,.2)
# انفجار
y=ar(1.6);put(np.convolve(nz(len(y)),np.ones(9)/9,'same')*np.exp(-y*3.4)*2.2,3.93,.75);put(doum(),3.93,1.6);y=ar(.6);put(nz(len(y))*(np.sin(2*np.pi*50*y)>.3)*np.exp(-y*6),3.95,.3)
for i in range(5): clk(4.4+i*.11,.25)
for t in(5.05,5.14,5.23): hum(t,t+.05,50,.25)
y=ar(.9);put(np.sin(2*np.pi*(190*y-85*y*y))*np.exp(-y*2.4),5.42,.35);put(doum(),5.42,1)
y=ar(.7);put(np.sin(2*np.pi*4300*y)*(np.sin(2*np.pi*17*y)>.2)*np.minimum(1,(.7-y)*8),5.5,.03)
y=ar(.65);put(np.sin(2*np.pi*(300*y+900*y*y))*(np.sin(2*np.pi*24*y)*.5+.5)+.25*nz(len(y)),6.15,.2)
sneak(6.85,10.1);pop(7.75,600);y=ar(.7);put(np.sin(2*np.pi*(210*y+70*y*y)+3*np.sin(2*np.pi*9*y))*np.sin(np.pi*y/.7)*.5,8.75,.18)
for i,n in enumerate((0,4,7,12,16)): put(oud(293.7*2**(n/12),1.2),10.2+i*.05,.24)
pop(10.2,900,.4);put(wh(.8),11.6,.6);clk(13.0,1);put(doum(),13.0,.6)
groove(12.72,17.2,.6,False);hum(13.6,18.4,50,.045)
for i in range(22): pop(13.65+i*.16,1100+90*(i%5),.09)
pop(13.85,800);pop(14.75,900);y=ar(1.6);put(np.sin(2*np.pi*(120*y+60*y*y))*(.6+.4*np.sin(2*np.pi*7*y))*np.minimum(1,(1.6-y)*5)*np.minimum(1,y*5),15.45,.3);pop(16.2,950)
y=ar(.85);put(np.sin(2*np.pi*(500*y-190*y*y)+2*np.sin(2*np.pi*14*y))*np.minimum(1,y*8),17.55,.13)
put(doum(),18.4,2);clk(18.4,1.6);y=ar(.5);put(sum(np.sin(2*np.pi*f*y)*np.exp(-y*k) for f,k in((820,16),(1930,22),(3110,30))),18.4,.35)
pop(19.2,900);put(wh(.6),20.0,.6);groove(20.15,25.75);y=ar(2);put((np.sign(np.sin(2*np.pi*100*y))*.4+.3*nz(len(y)))*np.minimum(1,y*4)*np.minimum(1,(2-y)*4),20.15,.09)
pop(20.4,600);spin(20.9,23.9);pop(22.25,900);pop(22.75,650)
y=ar(.45);put(np.sin(2*np.pi*(620*y+260*np.sin(np.pi*y/.45)*y)+1.2*np.sin(2*np.pi*620*2*y))*np.sin(np.pi*y/.45)**.7,24.12,.13)
clk(24.98,1.2);put(doum(),24.98,1);spin(25.05,26.3,.16)
put(wh(.35),25.75,.5);groove(25.85,35.9,.8);put(wh(.3),26.95,.4);pop(27.05);pop(27.2,850)
y=ar(.14);put(np.sign(np.sin(2*np.pi*1850*y))*.4,30.32,.35)
for i,n in enumerate((0,4,7,11,14)): put(oud(440*2**(n/12),1),30.5+i*.05,.18)
put(wh(.35),32.15,.4)
for t,f in((32.3,600),(32.4,700),(32.6,800),(32.75,900),(33.0,1050)): pop(t,f,.35)
y=ar(.4);put(np.sin(2*np.pi*(700*y+240*np.sin(np.pi*y/.4)*y))*np.sin(np.pi*y/.4)**.7,34.75,.12)
v,_=sf.read('v.wav');v=v[:N];V=np.zeros(N);V[:len(v)]=v*.9/np.abs(v).max()
q=np.sqrt(np.convolve(V**2,np.ones(9600)/9600,'same'));V*=np.clip(.16/np.maximum(q,.03),.8,1.7)
m=np.tanh(m[:N]);e=np.convolve(np.abs(V),np.ones(4800)/4800,'same');m*=1-.55*np.clip(e*9,0,1);k=int(.2*R);m[-k:]*=np.linspace(1,0,k)
sf.write('mix.wav',np.tanh(V+m*.4)*.85,R)
