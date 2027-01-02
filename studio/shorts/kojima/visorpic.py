"""flat.png + wide.png + /tmp/vis.png (the visor seen straight on from 0.72) -> first.rgba (540x960, soft edges) and vwide.rgba + vwide.txt: the same corner, seen wider, cut to the shape of the visor"""
import numpy as np, math
from PIL import Image, ImageFilter, ImageDraw
H='/tmp/prod/studio/shorts/kojima/'; PH=.135; t=math.tan(math.radians(24))
Image.open(H+'flat.png').convert('RGBA').resize((540,960),Image.LANCZOS).save('/tmp/f.png'); open(H+'first.rgba','wb').write(Image.open('/tmp/f.png').tobytes())
w,h=1080,1920; P=[(107,452),(140,436),(200,421),(270,417),(340,419),(400,431),(460,461),(457,549),(400,569),(340,577),(270,578),(190,568),(150,556),(107,541)]   # the inside of the white rim, read off /tmp/vis.png at half size
mm=Image.new('L',(w,h),0); ImageDraw.Draw(mm).polygon([(2*x,2*y) for x,y in P],fill=255); k=np.asarray(mm)>0; ys,xs=np.where(k); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
px=2*.72*t/h*1.381   # the card stands .16 behind the measuring plane
#                                  # metres for one pixel of vis.png at the visor
W=960; HH=round(W*(y1-y0)/(x1-x0)); mk=Image.fromarray((k[y0:y1,x0:x1]*255).astype(np.uint8)).resize((W,HH),Image.LANCZOS).filter(ImageFilter.GaussianBlur(3))
wd=Image.open(H+'wide.png').convert('RGB'); ww,wh=wd.size; s=4.5*PH/wh   # wide.png: height 4.5 times the portrait picture
cx=cy=0.; hw=(x1-x0)*px/2; hh=(y1-y0)*px/2
def X(u): return ww/2+u/s
def Y(u): return wh/2+u/s
c=wd.transform((W,HH),Image.QUAD,(X(cx-hw),Y(cy-hh),X(cx-hw),Y(cy+hh),X(cx+hw),Y(cy+hh),X(cx+hw),Y(cy-hh)),Image.BICUBIC)
pad=(X(cx-hw)<0,X(cx+hw)>ww); print('reach',X(cx-hw),X(cx+hw),ww,pad)
c.putalpha(mk); c.save('/tmp/vw.png'); open(H+'vwide.rgba','wb').write(c.tobytes()); open(H+'vwide.txt','w').write(f"{W} {HH} {cx:.5f} {cy:.5f} {2*hw:.5f} {2*hh:.5f}\n"); print(open(H+'vwide.txt').read())
