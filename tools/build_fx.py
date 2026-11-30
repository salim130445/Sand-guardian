import os,glob,base64,json,io
from PIL import Image
B='ASSETS_DIR/'
def frames(pat,key=None):
  fs=[f for f in glob.glob(pat,recursive=True) if '__MACOSX' not in f and not os.path.basename(f).startswith('._') and 'spritesheet' not in f.lower() and 'Combined' not in f and 'converted' not in f]
  import re
  fs.sort(key=lambda f:[int(x) for x in re.findall(r'\d+',os.path.basename(f))] or [0])
  return fs
def strip(fs,n,cell,start=0,end=None,trim=True):
  fs=fs[start:end];sel=[fs[round(i*(len(fs)-1)/(n-1))] for i in range(n)]
  ims=[Image.open(f).convert('RGBA') for f in sel]
  # common square crop: union bbox across frames, centered
  W,H=ims[0].size;bb=[W,H,0,0]
  for im in ims:
    b=im.getbbox()
    if b:bb=[min(bb[0],b[0]),min(bb[1],b[1]),max(bb[2],b[2]),max(bb[3],b[3])]
  cx,cy=(bb[0]+bb[2])/2,(bb[1]+bb[3])/2;s=max(bb[2]-bb[0],bb[3]-bb[1])*1.04
  out=Image.new('RGBA',(cell*n,cell))
  for i,im in enumerate(ims):
    c=im.crop((int(cx-s/2),int(cy-s/2),int(cx+s/2),int(cy+s/2))).resize((cell,cell),Image.LANCZOS);out.paste(c,(i*cell,0))
  return out
E={
 'fven':(frames(B+'x_explosion/explosion/greenexplosion/**/*.png'),8,64,0,None),
 'fboom':(frames(B+'x_anims/firespell2/*.png'),8,128,0,None),
 'fzap':(frames(B+'x_FX/fx8_lighteningBall/**/*.png'),8,64,0,None),
 'fshell':(frames(B+'x_explosion/explosion/yellowexplosiojn/**/*.png'),8,96,0,None),
 'fslam':(frames(B+'x_explosion/explosion/Explosion_725/purpleexplosion/*.png'),8,128,0,None),
 'fsmk':(frames(B+'x_FX/fx10_blackExplosion/**/*.png'),8,48,0,None),
}
out={};tot=0
for k,(fs,n,cell,a,b) in E.items():
  im=strip(fs,n,cell,a,b);im.save(f'/home/claude/fx/{k}.png')
  bio=io.BytesIO();im.save(bio,'WEBP',quality=78,method=6);d=bio.getvalue();tot+=len(d)
  out[k]='data:image/webp;base64,'+base64.b64encode(d).decode();print(k,len(fs),'frames src',im.size,len(d))
json.dump(out,open('/home/claude/fx/fx.json','w'));print('total',tot)
# preview sheet
P=Image.new('RGBA',(1024,sum(Image.open(f'/home/claude/fx/{k}.png').size[1] for k in E)+10*len(E)),(60,48,36,255));y=0
for k in E:
  im=Image.open(f'/home/claude/fx/{k}.png');P.paste(im,(0,y),im);y+=im.size[1]+10
P.save('/home/claude/fx/preview.png')
