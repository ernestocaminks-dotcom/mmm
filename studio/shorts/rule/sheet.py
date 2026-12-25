"""sheet.py folder out.jpg step shot...: frames of a shot in rows"""
import sys,glob;from PIL import Image,ImageDraw
A,o,st=sys.argv[1],sys.argv[2],int(sys.argv[3]);F=[f for s in sys.argv[4:] for f in sorted(glob.glob(f"{A}/{s}/*.jpg"))[::st]];w,h=180,320;c=11;S=Image.new("RGB",(c*w,-(-len(F)//c)*h))
for k,f in enumerate(F): i=Image.open(f).resize((w,h));ImageDraw.Draw(i).text((4,4),f"{f.split('/')[-2]} {int(f[-8:-4])/24:.2f}",fill="yellow");S.paste(i,(k%c*w,k//c*h))
S.save(o,quality=88);print(len(F))
