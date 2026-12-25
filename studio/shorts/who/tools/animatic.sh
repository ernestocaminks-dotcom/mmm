# $1 film number
cd /home/user/mmm/studio/shorts/who; A=/home/user/bl/an$1; rm -rf $A; export OUT=$A NOBLUR=1 PCT=18 SPP=4 STEP=3; shift; F=$1; shift
for lane in "$@"; do (for s in $lane; do /home/user/bl/v/bin/python -W ignore $F.py render $s 2>&1 | grep -E "Error|line [0-9]"; done) & done; wait
/home/user/bl/v/bin/python - $A "$@" <<'P'
import glob,sys;from PIL import Image,ImageDraw
A=sys.argv[1];n=0
for f in glob.glob("/tmp/st_*.jpg"): __import__("os").remove(f)
for lane in sys.argv[2:]:
    F=[f for s in lane.split() for f in sorted(glob.glob(f"{A}/{s}/*.jpg"))];I=[Image.open(f) for f in F];w,h=I[0].size;c=12;r=-(-len(I)//c);S=Image.new("RGB",(c*w,r*h))
    for k,(i,f) in enumerate(zip(I,F)): ImageDraw.Draw(i).text((4,4),f"{f.split('/')[-2][:6]} {int(f[-8:-4])/24:.2f}",fill="yellow");S.paste(i,(k%c*w,k//c*h))
    S.save(f"/tmp/st_{n}.jpg",quality=88);n+=1
P
