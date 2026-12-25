# مونتاج ريلز اللوحات: python3 edit.py <media dir> <text dir> <work dir> <out.mp4>
import subprocess as S,sys,numpy as np
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
M,T,W,OUT=sys.argv[1:5];SRC=__file__.rsplit('/',1)[0]+'/src/'
FPS=30;w,h=1080,1920;END=33.9
# بداية، ملف، بداية القص، سرعة، زوم من، زوم إلى، مركز x، مركز y، سطوع
SH=[(0,'man.mp4',0,1,1,1.05,.5,.5,1.35),(2.0,'man.mp4',3.0,1,1.22,1.3,.55,.62,1.35),
(3.5,'grid.png',0,1,1.05,1.2,.5,.4,1),(4.05,'gen.png',0,1,1.05,1.2,.5,.55,1),(4.8,'solar.png',0,1,1.05,1.2,.5,.5,1),
(6.03,'run.mp4',.2,1.15,1,1.05,.5,.4,1.25),(8.15,'old.mp4',None,1,1,1.02,.5,.5,1.15),(9.6,'old.mp4',None,1,1.18,1.25,.65,.5,1.05),
(10.85,'calc.mp4',.3,1,1,1.04,.5,.5,1),(12.85,'calc.mp4',2.9,1,1.55,1.6,.25,.45,1),(13.55,'door.mp4',.05,1,1.2,1.32,.95,.85,1),(14.7,'pv.png',0,1,1.05,1.15,.5,.4,1),
(15.7,'real1.mp4',0,1,1.05,1.12,.6,.5,1),(16.53,'real2.mp4',0,1,1.5,1.55,.7,.38,1),(17.48,'real3.mp4',0,1,1.6,1.75,.3,.8,1),
(18.7,'family.mp4',0,1,1,1.04,.5,.5,1),(21.2,'factory.mp4',.1,1,1,1,.5,.5,1),(22.27,'factory.mp4',1.0,1,1.5,1.55,.0,.12,1),(22.79,'factory.mp4',1.8,1,1.7,1.8,.0,.86,1),(23.8,'factory.mp4',2.9,1,1,1.05,.6,.4,1),
(25.08,'install.mp4',.2,1,1,1.05,.6,.4,1),(27.63,'truck.mp4',.3,1.1,1,1.06,.6,.6,1),
(29.7,'family.mp4',2.9,1,1.12,1.18,.6,.45,1),(31.33,'man.mp4',2.75,.85,1.05,1.0,.5,.5,1.35)]
# بداية، نهاية، نص
TX=[(0,3.45,'hook'),(3.5,4.05,'w1'),(4.05,4.8,'w2'),(4.8,6.0,'w3'),(6.08,8.12,'run'),(8.2,9.55,'e1'),(9.6,10.83,'e2'),
(10.87,11.72,'a0'),(11.74,12.85,'a1'),(12.87,13.55,'a2'),(13.6,15.68,'a3'),(14.72,15.68,'chips'),(15.8,16.52,'s3'),(16.55,17.46,'s4'),(17.5,18.68,'n'),
(18.78,19.64,'sw'),(19.66,21.18,'sit'),(21.27,22.25,'f1'),(22.28,22.78,'f2'),(22.8,23.78,'f3'),(23.82,25.05,'f4'),(25.12,27.6,'i1'),(27.68,29.67,'d1'),
(29.74,END,'card'),(31.38,END,'end'),(10.9,END,'brand')]
FL=[3.5,9.6,10.85,18.7]
def onset():
    a=np.frombuffer(S.run(['ffmpeg','-v','error','-i',M+'/old.mp4','-vf','fps=30,scale=54:96','-pix_fmt','gray','-f','rawvideo','-'],capture_output=True).stdout,np.uint8).reshape(-1,96*54).astype(float).mean(1)
    return int(np.argmax(np.diff(a)>6))/30
def shot(i,on):
    s,f,ss,sp,z0,z1,cx,cy,br=SH[i];e=SH[i+1][0] if i+1<len(SH) else END
    a,b=round(s*FPS),round(e*FPS);n=b-a
    if ss is None: ss=on-1.45 if i==6 else on
    vf='scale=1080:1920:flags=lanczos'
    if f.endswith('png'): cmd=['-loop','1','-t','4','-i',M+'/'+f]
    else: cmd=['-ss',str(max(0,ss)),'-i',M+'/'+f];vf=f'setpts=PTS/{sp},'+vf
    p=S.Popen(['ffmpeg','-v','error',*cmd,'-vf',vf+',fps=30,format=rgb24','-frames:v',str(n),'-f','rawvideo','-'],stdout=S.PIPE)
    o=S.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','12','-pix_fmt','yuv420p',f'{W}/{i:02}.mp4'],stdin=S.PIPE)
    tx={k:Image.open(f'{T}/{k}.png') for u,v,k in TX if u<e and v>s};box={k:t.getbbox() for k,t in tx.items()}
    tx={k:t.crop(box[k]) for k,t in tx.items()}
    last=None;lut=[min(255,int(255*(x/255)**(1/br))) for x in range(256)]*3;got=0
    for j in range(n):
        r=p.stdout.read(w*h*3)
        if len(r)==w*h*3: last=Image.frombytes('RGB',(w,h),r);got+=1
        im=last;k=j/max(1,n-1);z=z0+(z1-z0)*k+.10*max(0,1-j/5)**2*(i>0)
        if z>1.001:
            cw,ch=w/z,h/z;x0=(w-cw)*cx;y0=(h-ch)*cy;im=im.resize((w,h),Image.BICUBIC,box=(x0,y0,x0+cw,y0+ch))
        im=im.point(lut) if br!=1 else im.copy()
        t=(a+j)/FPS
        for u,v,q in TX:
            if q in tx and round(u*FPS)<=a+j<round(v*FPS):
                d=a+j-round(u*FPS);sc=1 if u==0 or d>5 or q=='brand' else [.72,.9,1.05,1.07,1.03,1.01][d]
                g=tx[q];bx=box[q]
                if sc!=1: g=g.resize((int(g.width*sc),int(g.height*sc)),Image.BILINEAR)
                im.paste(g,(int((bx[0]+bx[2]-g.width)/2),int((bx[1]+bx[3]-g.height)/2)),g)
        for x in FL:
            d=a+j-round(x*FPS)
            if 0<=d<4: im=Image.blend(im,Image.new('RGB',(w,h),'white'),[.75,.45,.2,.08][d])
        o.stdin.write(im.tobytes())
    o.stdin.close();o.wait();p.kill();return i,n,got,round(ss,2)
if __name__=='__main__':
    on=onset();print('spark',on)
    with ProcessPoolExecutor(4) as ex:
        todo=[int(x) for x in sys.argv[5].split(',') if x] if len(sys.argv)>5 else range(len(SH))  # أرقام لقطات محددة لإعادة رندرها فقط
        for r in ex.map(shot,todo,[on]*len(todo)): 
            if r[2]<r[1]: print('SHORT CLIP',r)
    open(W+'/l.txt','w').write(''.join(f"file '{W}/{i:02}.mp4'\n" for i in range(len(SH))))
    # موسيقى قطعة وحدة من أول ثانية؛ وقفتها (17.7) وضربتها (18.7) تطابق تبديل البورد
    fx=[('cut',0,1.1),('spark',9.4,1.3),('clack',15.75,1.6),('clack',16.45,1.6),('clack',18.55,3),('pump',21.6,.35)]
    inp=['-i',SRC+'voice.mp3','-ss','0.3','-i',SRC+'music.mp3']
    for n,_,_ in fx: inp+=['-i',SRC+n+'.mp3']
    fc='[0]aresample=48000,highpass=f=75,acompressor=threshold=-24dB:ratio=3:attack=8:release=120:makeup=2,equalizer=f=3200:t=q:w=1.2:g=2.5,volume=7dB,apad,atrim=0:%s,asplit[v][k];'%END
    fc+='[1]aresample=48000,volume=-6dB,apad,atrim=0:%s[m];[k]anull[kk];[m][kk]sidechaincompress=threshold=0.03:ratio=2.5:attack=60:release=900[md];'%END
    for j,(n,t,g) in enumerate(fx): fc+=f'[{j+2}]aresample=48000,volume={g},adelay={int(t*1000)}:all=1[f{j}];'
    fc+='[v][md]'+''.join(f'[f{j}]' for j in range(len(fx)))+f'amix=inputs={len(fx)+2}:normalize=0:duration=longest,atrim=0:{END},afade=t=out:st={END-.35}:d=0.35'
    S.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc,'-ac','2',W+'/mix.wav'],check=True)
    r=S.run(['ffmpeg','-i',W+'/mix.wav','-af','loudnorm=I=-14:TP=-2:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
    import json;q=json.loads(r[r.rindex('{'):r.rindex('}')+1]);print(q['input_i'],q['input_tp'])
    g=-14-float(q['input_i'])
    S.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',W+'/l.txt','-i',W+'/mix.wav','-af',f'volume={g}dB,aresample=192000,alimiter=limit=0.68:level=0:attack=3:release=60,aresample=48000','-c:v','libx264','-preset','medium','-b:v','4000k','-maxrate','6500k','-bufsize','9000k','-pix_fmt','yuv420p','-r','30','-c:a','aac','-b:a','192k','-movflags','+faststart',OUT],check=True)
