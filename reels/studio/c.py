import numpy as np
from PIL import Image
bad=[]
for i in range(0,855,6):
    a=np.asarray(Image.open(f'o/{i:05d}.jpg').convert('RGB').resize((270,480)),int)
    for n,s in(('L',a[:,:4]),('R',a[:,-4:]),('T',a[:4]),('B',a[-4:])):
        if s.max(2).mean()<30: bad.append((i,n))
print('dark edges',bad)
W=Image.new('RGB',(2000,2133))
for k in range(18): W.paste(Image.open(f'o/{min(854,10+k*49):05d}.jpg').resize((333,592)),(k%6*333,k//6*600))
W.save('cs.jpg')
