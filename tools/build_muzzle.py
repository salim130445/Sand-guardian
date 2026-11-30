import numpy as np,colorsys
from PIL import Image
a=np.asarray(Image.open('assets/fx_src/laser_muzzle_concept.png').convert('RGBA')).astype(float)
cx=[115,337,557,779,995,1229,1450,1670];cy=213;R=100
out=Image.new('RGBA',(96*8,96));edges=[]
for i,x in enumerate(cx):
  c=a[cy-R:cy+R,x-R:x+R].copy()
  lum=c[...,:3].max(axis=2)/255.0
  al=c[...,3]/255*np.clip((lum-.12)/.5,0,1)          # drop the dark baked halo
  yy,xx=np.mgrid[0:2*R,0:2*R];d=np.hypot(xx-R,yy-R)/R;al*=np.clip((1-d)/.2,0,1)
  # hue shift violet -> cyan (match beam), keep lightness
  rgb=c[...,:3]/255;h=np.zeros_like(lum)
  import numpy as _n
  mx=rgb.max(2);mn=rgb.min(2)
  hsv=np.array([colorsys.rgb_to_hsv(*p) for p in rgb.reshape(-1,3)]).reshape(rgb.shape)
  hsv[...,0]=(hsv[...,0]+(0.53-0.74))%1.0
  rgb2=np.array([colorsys.hsv_to_rgb(*p) for p in hsv.reshape(-1,3)]).reshape(rgb.shape)
  img=Image.fromarray(np.dstack([rgb2*255,al*255]).clip(0,255).astype(np.uint8),'RGBA')
  edges.append(int((al[:3].max()+al[-3:].max()+al[:,:3].max()+al[:,-3:].max())*255/4))
  out.paste(img.resize((96,96),Image.LANCZOS),(i*96,0))
out.save('OUT_DIR/laser_muzzle_8f_96.png')
P=Image.new('RGBA',(768,200),(52,44,36,255));P.paste(out,(0,0),out)
B=Image.new('RGBA',(768,96),(232,196,140,255));B.paste(out,(0,0),out);P.paste(B,(0,100))
P.save('OUT_DIR/muzzle_check.png');print('edges',edges)
