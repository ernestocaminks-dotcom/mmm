"""film6.py from to name: the finished preview at 6 frames a second"""
import sys,subprocess
from PIL import Image,ImageDraw
a,b,n=float(sys.argv[1]),float(sys.argv[2]),sys.argv[3];W,H=180,320;C=12
r=subprocess.run(["ffmpeg","-v","error","-ss",str(a),"-t",str(b-a),"-i","/tmp/prod/studio/shorts/kojima/out/preview.mp4","-vf",f"fps=6,scale={W}:{H}","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout;k=len(r)//(W*H*3);o=Image.new("RGB",(C*W,-(-k//C)*H))
for i in range(k): im=Image.frombytes("RGB",(W,H),r[i*W*H*3:(i+1)*W*H*3]);ImageDraw.Draw(im).text((4,305),f"{a+i/6:.2f}",fill=(255,255,0));o.paste(im,(i%C*W,i//C*H))
o.save(f"/tmp/kojima_sheets/film_{n}.jpg",quality=88);print(o.size)
