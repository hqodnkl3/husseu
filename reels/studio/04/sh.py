import subprocess,sys
from PIL import Image
ts=sys.argv[2:];n=len(ts)
import time;a=time.time();subprocess.run(['node','r.js','s',*ts]);print(round(time.time()-a,1),'s')
W=6;r=-(-n//W);o=Image.new('RGB',(W*360,r*640))
for i in range(n):o.paste(Image.open(f's{i:02d}.jpg').resize((360,640)),(i%W*360,i//W*640))
o.save(sys.argv[1])
