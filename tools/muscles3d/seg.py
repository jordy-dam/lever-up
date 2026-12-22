import numpy as np
from PIL import Image,ImageDraw
from skimage import measure
im=Image.open('in.png').convert('RGB');a=np.asarray(im).astype(float)
print(a[5,5],a[100,130])
bg=a[5,5];fg=a[100,130];g=((a-bg)@(fg-bg))/((fg-bg)@(fg-bg));g=np.clip(g,0,1)
np.save('g.npy',g)
from scipy.ndimage import zoom
G=zoom(g,4,order=1)
L=measure.label(G>.62,connectivity=1)
out=Image.fromarray((np.clip(zoom(a,(4,4,1),order=1),0,255)).astype('uint8'));d=ImageDraw.Draw(out)
rng=np.random.default_rng(1);o=np.asarray(out).copy();n=0
rs=[r for r in measure.regionprops(L) if r.area>16*12]
for i,r in enumerate(rs): o[L==r.label]=rng.integers(70,230,3)
out=Image.fromarray(o);d=ImageDraw.Draw(out)
for i,r in enumerate(rs):
  y,x=r.centroid;d.text((x-6,y-6),str(i),fill='white',font_size=22,stroke_width=2,stroke_fill='black');print(i,int(r.area/16),round(x/4),round(y/4),end=' | ')
out.crop((100,100,1180,1940)).save('segF.png');out.crop((1620,100,2640,1940)).save('segB.png')
