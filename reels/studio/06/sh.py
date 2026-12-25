import subprocess,sys
from PIL import Image
ts=sys.argv[2:];n=len(ts)
import time;a=time.time();subprocess.run(['node','r6.js','s',*ts]);print(round(time.time()-a,1),'s')
W=8;r=-(-n//W);o=Image.new('RGB',(W*240,r*427))
for i in range(n):o.paste(Image.open(f's{i:02d}.jpg').resize((240,427)),(i%W*240,i//W*427))
o.save(sys.argv[1])
