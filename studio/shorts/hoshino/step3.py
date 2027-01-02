"""step3.py out.jpg fps shot shot ...   or   step3.py out.jpg fps film from to: rendered pictures as a contact sheet, times in the shot or in the film"""
import sys,subprocess,glob
from PIL import Image,ImageDraw
W,H,C=180,320,10;o,fps=sys.argv[1],float(sys.argv[2]);A=sys.argv[3:];I=[]
def grab(p,ss,d,n,t0):
    r=subprocess.run(["ffmpeg","-v","error","-ss",str(ss),"-t",str(d),"-i",p,"-vf",f"fps={fps},scale={W}:{H}","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
    for i in range(len(r)//(W*H*3)): im=Image.frombytes("RGB",(W,H),r[i*W*H*3:(i+1)*W*H*3]);ImageDraw.Draw(im).text((4,305),f"{n} {t0+i/fps:.2f}",fill=(255,255,0));I.append(im)
if A[0]=="film": grab("out/preview.mp4",float(A[1]),float(A[2])-float(A[1]),"",float(A[1]))
else:
    for s in A: grab([p for p in glob.glob(f"out/hoshino/shots_preview/*_{s}.mp4")][0],0,99,s,0)
S=Image.new("RGB",(C*W,-(-len(I)//C)*H));[S.paste(im,(i%C*W,i//C*H)) for i,im in enumerate(I)];S.save(o,quality=86);print(S.size)
