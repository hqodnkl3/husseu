import subprocess,sys
from PIL import Image
ts=sys.argv[1:];W=5
subprocess.run(['node','r.js','s',*ts],timeout=110)
n=len(ts);r=-(-n//W);o=Image.new('RGB',(W*400,r*711))
for i in range(n):o.paste(Image.open(f's{i:02d}.jpg').resize((400,711)),(i%W*400,i//W*711))
o.save('cs.jpg')
