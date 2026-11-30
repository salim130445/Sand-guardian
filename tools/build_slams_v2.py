import numpy as np,io,base64,json
from PIL import Image,ImageFilter
SRC='assets/fx_src/';OUT='OUT_DIR/'
import os;os.makedirs(OUT,exist_ok=True)
report={}
def proc(n):
  a=np.asarray(Image.open(SRC+n+'.png')).astype(float);H,W=a.shape[:2];cw=W/4;ch=H/2
  al=a[...,3]
  floor=np.percentile(al,45)+6          # remove the background haze
  al2=np.clip((al-floor)/(255-floor),0,1)*255
  frames=[];info=[]
  S=int(round(max(cw,ch)))
  for i in range(8):
    r,c=divmod(i,4);x0=int(round(c*cw));y0=int(round(r*ch))
    cwi,chi=int(round(cw)),int(round(ch));cell=np.zeros((S,S,4));ca=np.zeros((S,S));oy=(S-chi)//2;ox=(S-cwi)//2;cell[oy:oy+chi,ox:ox+cwi]=a[y0:y0+chi,x0:x0+cwi];ca[oy:oy+chi,ox:ox+cwi]=al2[y0:y0+chi,x0:x0+cwi]
    # soft elliptical mask: kills neighbour bleed at the cell edges
    yy,xx=np.mgrid[0:ca.shape[0],0:ca.shape[1]];cx,cy=ca.shape[1]/2,ca.shape[0]/2
    d=np.sqrt(((xx-cx)/(ca.shape[1]*.5))**2+((yy-cy)/(ca.shape[0]*.5))**2)
    m=np.clip((1.12-d)/0.25,0,1)
    edge=float(max(ca[oy:oy+chi,ox:ox+3].max(),ca[oy:oy+chi,ox+cwi-3:ox+cwi].max(),ca[oy:oy+3,ox:ox+cwi].max(),ca[oy+chi-3:oy+chi,ox:ox+cwi].max()))
    lost=float((ca*(1-m)).sum()/(ca.sum()+1e-9))
    ca=ca*m
    # pivot: x = alpha centroid; y = centroid of lower 55% of mass rows
    w=ca.sum()
    px=(ca.sum(axis=0)*np.arange(ca.shape[1])).sum()/w
    rows=ca.sum(axis=1);cum=np.cumsum(rows)/rows.sum();ylo=np.searchsorted(cum,.45)
    py=(rows[ylo:]*np.arange(ylo,len(rows))).sum()/rows[ylo:].sum()
    info.append(dict(frame=i+1,edge_alpha=round(edge),lost_frac=round(lost,3),pivot=(round(px),round(py))))
    rgba=np.dstack([cell[...,:3],ca]).astype(np.uint8)
    frames.append((Image.fromarray(rgba,'RGBA'),px,py))
  # one shared pivot target; translate only (no per-frame scaling)
  pv=np.median([[f[1],f[2]] for f in frames[1:5]],axis=0);frames=[(im,pv[0],pv[1]) for im,_,_ in frames]
  T=(S/2,S*.60);out256=Image.new('RGBA',(256*8,256));out128=Image.new('RGBA',(128*8,128))
  for i,(im,px,py) in enumerate(frames):
    canvas=Image.new('RGBA',(S,S));canvas.paste(im,(int(round(T[0]-px)),int(round(T[1]-py))),im)
    out256.paste(canvas.resize((256,256),Image.LANCZOS),(i*256,0))
    out128.paste(canvas.resize((128,128),Image.LANCZOS),(i*128,0))
  out256.save(OUT+f'slam_{n}_256.png');out128.save(OUT+f'slam_{n}_128.png')
  b=io.BytesIO();out128.save(b,'WEBP',quality=80,method=6);d=b.getvalue()
  report[n]=dict(cell=S,floor=round(floor,1),bytes128=len(d),frames=info)
  return 'data:image/webp;base64,'+base64.b64encode(d).decode()
J={('fsl_'+n):proc(n) for n in ['sand','electric','zombie','ghost']}
json.dump(J,open(OUT+'slams.json','w'));json.dump(report,open(OUT+'report.json','w'),indent=1)
# previews on light and dark terrain
for bgc,nm in [((232,196,140),'light'),((52,44,36),'dark')]:
  P=Image.new('RGBA',(128*8,128*4+30),bgc+(255,))
  for r,n in enumerate(['sand','electric','zombie','ghost']):
    im=Image.open(OUT+f'slam_{n}_128.png');P.paste(im,(0,r*128+ (r*10)),im)
  P.save(OUT+f'preview_{nm}.png')
for n,v in report.items():print(n,v['floor'],v['bytes128'],[(f['frame'],f['edge_alpha'],f['lost_frac'],f['pivot']) for f in v['frames']])
