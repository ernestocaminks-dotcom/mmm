# stills.sh shot:sec,sec ... : contact sheet in /tmp/s.jpg
cd "$(dirname "$0")"; rm -f /tmp/rule/*; for a in "$@"; do TH=2 timeout 300 python3 -W ignore silbon.py still ${a%%:*} ${a##*:} 2>&1 | grep -E "Error|line [0-9]" & [ $(jobs -r | wc -l) -ge 2 ] && wait -n; done; wait
python3 - "$@" <<'P'
import glob,sys;from PIL import Image,ImageDraw
F=[f for a in sys.argv[1:] for f in sorted(glob.glob(f"/tmp/rule/{a.split(':')[0]}_*.jpg"))];I=[Image.open(f) for f in F];w,h=I[0].size;c=min(6,len(I));S=Image.new("RGB",(c*w,-(-len(I)//c)*h))
for k,(i,f) in enumerate(zip(I,F)): ImageDraw.Draw(i).text((5,5),f.split("/")[-1][:-4],fill="yellow");S.paste(i,(k%c*w,k//c*h))
S.save("/tmp/s.jpg",quality=90)
P
