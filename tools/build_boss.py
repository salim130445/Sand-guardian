import numpy as np,glob,os,json,io,base64,sys
from PIL import Image
import scipy.ndimage as nd
S='assets/boss_src/';O='OUT_DIR/'
def fgmask(a):
  al=a[...,3].astype(float);rgb=a[...,:3].astype(float)
  if (al<10).mean()>0.3:            # true alpha
    return al
  if (al<10).mean()>0.05:
    rgb_=a[...,:3].astype(float);wt=np.clip((rgb_.min(2)-150)/80,0,1)*np.clip(1-(rgb_.max(2)-rgb_.min(2))/50,0,1);return np.where(al>235,al,al*(1-wt)**2)*(al>18)
  # baked light background: near-white connected to border
  bgc=np.median(np.r_[rgb[0],rgb[-1],rgb[:,0],rgb[:,-1]],axis=0)
  wh=(np.abs(rgb-bgc).max(2)<28)|((rgb.min(2)>215)&((rgb.max(2)-rgb.min(2))<22))
  lab,n=nd.label(wh);border=set(np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]]))-{0}
  bg=np.isin(lab,list(border))
  bgd=nd.binary_dilation(bg,iterations=2)
  out=np.where(bg,0,255).astype(float)
  soft=bgd&~bg;lum=rgb.min(2);out[soft]=np.clip((250-lum[soft])/40,0,1)*255
  # peel light rim (sticker outline / halo) next to transparency
  for _ in range(7):
    tr=out<20;nb=nd.binary_dilation(tr)&~tr;lite=(rgb.min(2)>190)&((rgb.max(2)-rgb.min(2))<40)
    kill=nb&lite
    if not kill.any():break
    out[kill]=0
  out=nd.uniform_filter(out,3)*(out>0)
  return out
def segments(prof,thr,minlen):
  on=prof>thr;segs=[];i=0;n=len(on)
  while i<n:
    if on[i]:
      j=i
      while j<n and on[j]:j+=1
      if j-i>=minlen:segs.append((i,j))
      i=j
    else:i+=1
  return segs
def frames(path,rows,cols):
  a=np.asarray(Image.open(path).convert('RGBA'));H,W=a.shape[:2];al=fgmask(a)
  rgba=np.dstack([a[...,:3],al]).astype(np.uint8)
  ch,cw=H/rows,W/cols;out=[]
  for r in range(rows):
    for c in range(cols):
      y0,y1,x0,x1=int(r*ch),int((r+1)*ch),int(c*cw),int((c+1)*cw)
      sub=al[y0:y1,x0:x1];m=sub>40
      if m.sum()<50:out.append(None);continue
      lab,n=nd.label(nd.binary_dilation(m,iterations=3));sz=nd.sum(m,lab,range(1,n+1));keep=np.isin(lab,[i+1 for i,s in enumerate(sz) if s>sz.max()*0.04])
      ys,xs=np.where(keep&m)
      edge=int(max(sub[:2].max(),sub[-2:].max(),sub[:,:2].max(),sub[:,-2:].max()))
      fr=rgba[y0:y1,x0:x1].copy();fr[...,3]=np.where(keep,fr[...,3],0)
      out.append(dict(img=fr,bb=(xs.min(),ys.min(),xs.max()+1,ys.max()+1),edge=edge,foot=ys.max()+1))
  return out
SPEC={
 'bossZ':{'move':('bossZ-walk-v2-15f',3,5),'strike':('bossZ-claw-15f',3,5),'death':('bossZ-death-15f',3,5),'summon':('bossZ-summon-15f',3,5,0,9)},
 'bossT':{'move':('bossT-move-15f',3,5),'strike':('bossT-fire-15f',3,5),'death':('bossT-death-15f',3,5),'artillery':('bossT-artillery-15f',3,5,0,15)},
 'bossR':{'move':('bossR-walk-v2-15f',3,5),'strike':('bossR-slam-15f',3,5),'death':('bossR-death-15f',3,5),'laser':('bossR-laser-15f',3,5,0,7),'flight':('bossR-flight-15f',3,5,0,15)},
 'bossG':{'move':('bossG-move-5f',1,5),'strike':('bossG-strike-5f',1,5),'death':('bossG-death-10f',2,5),'cast':('bossG-cast-10f',2,5,0,10)},
}
PICK={'move':8,'strike':8,'death':8,'summon':8,'artillery':8,'laser':6,'flight':8,'cast':8};CELL=160
rep={};J={}
for boss,anims in SPEC.items():
  F={k:frames(S+v[0]+'.png',v[1],v[2]) for k,v in anims.items()}
  # shared scale from move frames body height
  mv=[f for f in F['move'] if f];hb=np.median([f['bb'][3]-f['bb'][1] for f in mv]);wb=np.median([f['bb'][2]-f['bb'][0] for f in mv])
  sc=(CELL*0.62)/max(hb,wb*0.75)
  rep[boss]={}
  for k,fl in F.items():
    good=[f for f in fl if f]
    v=anims[k]
    if len(v)>3:good=good[v[3]:v[4]]
    h0=np.median([g['bb'][3]-g['bb'][1] for g in good[:2]]);sck=sc*(hb/h0 if k!='move' else 1)
    n=PICK[k];sel=[good[round(i*(len(good)-1)/(n-1))] for i in range(n)]
    strip=Image.new('RGBA',(CELL*n,CELL))
    for i,f in enumerate(sel):
      cx=np.median([(g['bb'][0]+g['bb'][2])/2 for g in good[:3]])
      im=Image.fromarray(f['img']);w,h=im.size;im=im.resize((max(1,int(w*sck)),max(1,int(h*sck))),Image.LANCZOS)
      x=int(CELL/2-cx*sck);y=int(CELL*0.86-f['foot']*sck)
      cell=Image.new('RGBA',(CELL,CELL));cell.paste(im,(x,y),im);strip.paste(cell,(i*CELL,0))
    strip.save(O+f'{boss}_{k}.png')
    b=io.BytesIO();strip.save(b,'WEBP',quality=72,method=6);d=b.getvalue()
    J[f'{boss}_{k}']='data:image/webp;base64,'+base64.b64encode(d).decode()
    rep[boss][k]=dict(found=len(good),expected=len(fl),edges=[f['edge'] for f in good],bytes=len(d))
json.dump(J,open(O+'boss.json','w'));json.dump(rep,open(O+'report.json','w'),indent=1)
for b,v in rep.items():
  for k,x in v.items():print(b,k,x['found'],'/',x['expected'],'edges>20:',sum(e>20 for e in x['edges']),x['bytes'])
print('total',sum(len(v) for v in J.values()))
