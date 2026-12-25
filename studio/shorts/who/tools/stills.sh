cd /home/user/mmm/studio/shorts/who; mkdir -p /tmp/who; rm -f /tmp/who/*
for a in "$@"; do timeout 280 /home/user/bl/v/bin/python -W ignore ${FILM:-film01}.py still ${a%%:*} ${a##*:} 2>&1 | grep -E "Error|error|line|not " | head; done
/home/user/bl/v/bin/python - <<'P'
import glob;from PIL import Image,ImageDraw
F=sorted(glob.glob("/tmp/who/*.jpg"));I=[Image.open(f) for f in F]
if I:
    w,h=I[0].size;c=min(5,len(I));r=-(-len(I)//c);S=Image.new("RGB",(c*w,r*h))
    for k,(i,f) in enumerate(zip(I,F)): ImageDraw.Draw(i).text((5,5),f.split("/")[-1][:-4],fill="red");S.paste(i,(k%c*w,k//c*h))
    S.save("/tmp/who_sheet.png")
P
