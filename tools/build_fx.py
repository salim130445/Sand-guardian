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
 'fshell':(frames(B+'x_explosion/explosion/yellowexplosiojn/**/*.png'),8,96,0,None),
 'fslam':(frames(B+'x_explosion/explosion/Explosion_725/purpleexplosion/*.png'),8,128,0,None),
}
KP='/tmp/kp/x/PNG (Transparent)/'
def kseq(files,cell,tint,scales,alphas):
  out=Image.new('RGBA',(cell*8,cell))
  for i in range(8):
    im=Image.open(KP+files[i%len(files)]).convert('RGBA');sc=scales[i];sz=max(2,int(cell*sc));im=im.resize((sz,sz),Image.LANCZOS)
    r,g,b=tint;px=im.load()
    L=Image.new('RGBA',im.size)
    lp=L.load()
    for y in range(sz):
      for x in range(sz):
        R,G,Bb,A=px[x,y];v=R/255;lp[x,y]=(int(r*.75+255*.25*v),int(g*.75+255*.25*v),int(b*.75+255*.25*v),int(min(255,A*2.2*alphas[i])))
    out.paste(L,(i*cell+(cell-sz)//2,(cell-sz)//2),L)
  return out
EXTRA={'fzap':kseq(['spark_01.png','spark_02.png','spark_03.png','spark_04.png','spark_02.png','spark_01.png','spark_04.png','spark_03.png'],64,(120,220,255),[.55,.8,.95,1,.95,.9,.8,.7],[1,1,1,.95,.85,.65,.4,.2]),
       'fsmk':kseq(['smoke_01.png','smoke_02.png','smoke_03.png','smoke_04.png','smoke_05.png','smoke_06.png','smoke_07.png','smoke_08.png'],48,(70,64,60),[.45,.6,.72,.82,.9,.96,1,1],[.8,.85,.8,.7,.55,.4,.25,.1])}
out={};tot=0
for k,(fs,n,cell,a,b) in E.items():
  im=strip(fs,n,cell,a,b);im.save(f'/home/claude/fx/{k}.png')
  bio=io.BytesIO();im.save(bio,'WEBP',quality=78,method=6);d=bio.getvalue();tot+=len(d)
  out[k]='data:image/webp;base64,'+base64.b64encode(d).decode();print(k,len(fs),'frames src',im.size,len(d))
for k,im in EXTRA.items():
  im.save(f'/home/claude/fx/{k}.png');bio=io.BytesIO();im.save(bio,'WEBP',quality=78,method=6);d=bio.getvalue();tot+=len(d);out[k]='data:image/webp;base64,'+base64.b64encode(d).decode();print(k,im.size,len(d))
E.update({k:None for k in EXTRA})
json.dump(out,open('/home/claude/fx/fx.json','w'));print('total',tot)
# preview sheet
P=Image.new('RGBA',(1024,sum(Image.open(f'/home/claude/fx/{k}.png').size[1] for k in E)+10*len(E)),(60,48,36,255));y=0
for k in E:
  im=Image.open(f'/home/claude/fx/{k}.png');P.paste(im,(0,y),im);y+=im.size[1]+10
P.save('/home/claude/fx/preview.png')
