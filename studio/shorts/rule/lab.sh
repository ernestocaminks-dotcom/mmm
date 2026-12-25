# lab.sh "who view" ... : look tests side by side in /tmp/s.png
cd "$(dirname "$0")"; L=""; for a in "$@"; do set -- $a; L="$L $1_$2"; python3 -W ignore lab.py $1 /tmp/$1_$2.png $2 2>&1 | grep -E "Error|line|^[0-9.]+$" & [ $(jobs -r | wc -l) -ge 2 ] && wait -n; done; wait
python3 -c "
import sys;from PIL import Image;a=[Image.open(f'/tmp/{v}.png') for v in sys.argv[1:]];w,h=a[0].size;c=min(4,len(a));s=Image.new('RGB',(w*c,h*-(-len(a)//c)));[s.paste(i,(k%c*w,k//c*h)) for k,i in enumerate(a)];s.save('/tmp/s.png')" $L
