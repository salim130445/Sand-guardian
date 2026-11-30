import numpy as np,json
from PIL import Image
S='assets/fx_src/';O='OUT_DIR/'
def load(n):
  a=np.asarray(Image.open(S+n+'.png').convert('RGBA')).astype(float);fl=np.percentile(a[...,3],45)+6
  a[...,3]=np.clip((a[...,3]-fl)/(255-fl),0,1)*255;return a,fl
def cells(a):
  H,W=a.shape[:2];cw,ch=W/4,H/2;out=[]
  for i in range(8):
    r,c=divmod(i,4);out.append(a[int(r*ch):int((r+1)*ch),int(c*cw):int((c+1)*cw)])
  return out
def edge(c):
  al=c[...,3];return int(max(al[:3].max(),al[-3:].max(),al[:,:3].max(),al[:,-3:].max()))
def img(c):return Image.fromarray(c.astype(np.uint8),'RGBA')
rep={}
# 1) sky lightning: bottom ground anchor = centroid x of lowest 25% alpha rows
a,fl=load('lightning');C=cells(a);ch,cw=C[0].shape[:2]
px=[];py=[]
for c in C[:6]:
  al=c[...,3];rows=np.where(al.max(axis=1)>40)[0];yb=rows.max();band=al[max(0,yb-60):yb+1]
  px.append((band.sum(axis=0)*np.arange(cw)).sum()/band.sum());py.append(yb-25)
PX,PY=np.median(px),np.median(py)
strip=Image.new('RGBA',(128*8,192))
for i,c in enumerate(C):
  can=Image.new('RGBA',(cw,int(cw*1.5)));can.paste(img(c),(int(cw/2-PX),int(cw*1.5*.86-PY)),img(c));strip.paste(can.resize((128,192),Image.LANCZOS),(i*128,0))
strip.save(O+'sky_lightning_128x192.png')
rep['sky_lightning']=dict(floor=round(fl,1),edges=[edge(c) for c in C],pivot='bottom-centre (0.5,0.86)',note='frames 4-6: bolt touches top of cell (clipped tip)')
# 2) laser: beam slice (frame 3, mid section) + impact burst (frame 4 right part); emitter is a baked device -> not used
a,fl=load('laser');C=cells(a);c3=C[2];al=c3[...,3];cy=int((al.sum(axis=1)*np.arange(al.shape[0])).sum()/al.sum())
beam=c3[cy-22:cy+22,int(c3.shape[1]*.62):int(c3.shape[1]*.80)];img(beam).resize((64,24),Image.LANCZOS).save(O+'laser_beam_tile_64x24.png')
c4=C[3];x0=int(c4.shape[1]*.72);al4=c4[:,x0:,3];bx=x0+int((al4.sum(axis=0)*np.arange(al4.shape[1])).sum()/al4.sum());R=105;pad=np.zeros((c4.shape[0]+2*R,c4.shape[1]+2*R,4));pad[R:-R,R:-R]=c4;imp=pad[cy:cy+2*R,bx:bx+2*R].copy();yy,xx=np.mgrid[0:2*R,0:2*R];dd=np.hypot(xx-R,yy-R)/R;imp[...,3]*=np.clip((1-dd)/.25,0,1);im=img(imp);s=max(im.size);can=Image.new('RGBA',(s,s));can.paste(im,((s-im.size[0])//2,(s-im.size[1])//2),im);can.resize((96,96),Image.LANCZOS).save(O+'laser_impact_96.png')
rep['robot_laser']=dict(floor=round(fl,1),edges=[edge(c) for c in C],beam='64x24 stretchable slice (length via drawImage width, thickness fixed)',impact='single 96px burst (frame 4); 1 frame only',muzzle='rejected: baked mechanical emitter disc, does not match our robots')
# 3) tank: projectile sprite (frame 2) + impact (frames 4-8)
a,fl=load('tank');C=cells(a)
c2=C[1];al=c2[...,3];ys,xs=np.where(al>30);pr=img(c2[ys.min():ys.max()+1,xs.min():xs.max()+1]);pr.thumbnail((96,96),Image.LANCZOS);pr.save(O+'tank_shell_projectile.png')
imp=Image.new('RGBA',(128*5,128))
for i,c in enumerate(C[3:8]):
  im=img(c);w,h=im.size;s=max(w,h);can=Image.new('RGBA',(s,s));can.paste(im,((s-w)//2,int(s*.92-h*.93)),im);imp.paste(can.resize((128,128),Image.LANCZOS),(i*128,0))
imp.save(O+'tank_shell_impact_5f_128.png')
rep['tank_shell']=dict(floor=round(fl,1),edges=[edge(c) for c in C],projectile='frame 2 shell+trail, points down-right (~40deg); rotate at runtime',impact='frames 4-8 (5 frames), ground anchor near bottom')
json.dump(rep,open(O+'report.json','w'),indent=1);print(json.dumps(rep))
P=Image.new('RGBA',(1024,520),(52,44,36,255));y=0
for f in ['sky_lightning_128x192.png','tank_shell_impact_5f_128.png']:
  im=Image.open(O+f);P.paste(im,(0,y),im);y+=im.size[1]+6
x=0
for f in ['tank_shell_projectile.png','laser_impact_96.png','laser_beam_tile_64x24.png']:
  im=Image.open(O+f);P.paste(im,(660+x,200),im);x+=im.size[0]+20
b=Image.open(O+'laser_beam_tile_64x24.png').resize((300,24));P.paste(b,(660,320),b)
P.save(O+'preview.png')
