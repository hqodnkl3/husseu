# يجمع صور الموقع بصورة طويلة واحدة (عرض 970) ويخلط الباركودات
from PIL import Image
import glob,random
g=lambda k:Image.open(glob.glob(f'/tmp/claude-tool-results/*/*{k}*')[0]).convert('RGB')
W=970
def fit(i):return i.resize((W,round(i.height*W/i.width)),Image.LANCZOS)
hero=fit(g('f700gu'));det=g('cprhse');smp=g('fl148e');buy=fit(g('mzp6o7'))
random.seed(3)
for x,y in((69,84),(427,84),(60,645)):   # الباركودات
    q=smp.crop((x-18,y,x+22,y+40)).copy() if 0 else None
    bx=(x,y,x+38,y+38);c=smp.crop(bx).resize((13,13),Image.BOX);p=list(c.getdata());random.shuffle(p);c.putdata(p);smp.paste(c.resize((38,38),Image.NEAREST),bx)
bar=det.crop((0,1448,771,1559));bar=fit(bar);bar.save('bar.png')
det=fit(det.crop((0,0,771,1225)));smp=fit(smp.crop((0,30,765,1150)))
yel=hero.getpixel((5,5));gry=smp.getpixel((4,300));print(yel,gry)
P=[('hero',hero,yel,36,80),('det',det,(255,255,255),90,60),('smp',smp,gry,50,40),('buy',buy,(255,255,255),90,260)]
H=sum(i.height+a+b for _,i,_,a,b in P);o=Image.new('RGB',(W,H));y=0
for n,i,c,a,b in P:
    o.paste(c,(0,y,W,y+a+i.height+b));o.paste(i,(0,y+a));print(n,y,y+a,i.height);y+=a+i.height+b
o.save('site.png');print(o.size);smp.crop((0,60,970,260)).save('qr.png')
