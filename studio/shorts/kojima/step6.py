"""step6.py name cols shot...   every shot at 6 frames a second on one sheet"""
import sys,subprocess,pathlib
from PIL import Image,ImageDraw
H=pathlib.Path(__file__).parent;D=H/"out/kojima/shots_preview";W=150;HH=267;rows=[]
for s in sys.argv[3:]:
    p=[x for x in D.glob("*.mp4") if x.stem.split("_")[-1]==s][0];b=subprocess.run(["ffmpeg","-v","error","-i",p,"-vf",f"select=not(mod(n\\,5)),scale={W}:{HH}","-vsync","0","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout;n=len(b)//(W*HH*3)
    f=[Image.frombytes("RGB",(W,HH),b[i*W*HH*3:(i+1)*W*HH*3]) for i in range(n)]
    for i,im in enumerate(f): ImageDraw.Draw(im).text((4,4),f"{s} {i/6:.2f}",fill=(255,255,0));rows.append(im)
C=int(sys.argv[2]);R=-(-len(rows)//C);o=Image.new("RGB",(C*W,R*HH))
for i,im in enumerate(rows): o.paste(im,(i%C*W,i//C*HH))
o.save(f"/tmp/kojima_sheets/step_{sys.argv[1]}.jpg",quality=88);print(o.size,len(rows))
