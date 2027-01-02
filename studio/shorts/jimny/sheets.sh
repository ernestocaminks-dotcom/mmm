cd /tmp; i=0; for r in 1,5 6,10 11,15 16,20 21,25 26,30; do i=$((i+1)); [ -n "$1" ] && [[ " $* " != *" $i "* ]] && continue; /tmp/st.sh jimny.cpp $(sed -n ${r}p /tmp/sme.txt | paste -sd,); python3 - $i <<'P'
import sys
from PIL import Image
im=Image.open('/tmp/prod/studio/shorts/jimny/out/jimny/stills/sheet_stills.jpg'); im.save(f'/tmp/jimny_sheets/sheet_{sys.argv[1]}.jpg',quality=88); print(im.size)
P
done
