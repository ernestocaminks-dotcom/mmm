import subprocess,sys;from PIL import Image,ImageDraw
v,o,st=sys.argv[1],sys.argv[2],float(sys.argv[3]);subprocess.run(f"rm -rf /tmp/sh; mkdir /tmp/sh; ffmpeg -v error -i {v} -vf fps={1/st},scale=234:416 /tmp/sh/%04d.png",shell=True)
import glob;F=sorted(glob.glob('/tmp/sh/*'));c=10;S=Image.new('RGB',(c*234,-(-len(F)//c)*416))
for i,f in enumerate(F): im=Image.open(f);ImageDraw.Draw(im).text((4,400),f"{(i+.5)*st:.2f}",fill="yellow");S.paste(im,(i%c*234,i//c*416))
S.save(o,quality=88)
