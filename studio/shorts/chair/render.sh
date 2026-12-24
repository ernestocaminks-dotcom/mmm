# bash render.sh <shot> [shot ...]   from the folder with chair.cpp, after `short.py stills` has built it. About 1.8 s a picture on 4 cores without a graphics card.
H=$(cd "$(dirname "$0")"; pwd); D=$H/out; export EGL_PLATFORM=surfaceless; mkdir -p "$D/chair/shots"; cp "$D/.build/chair" "$D/chairbin"
i=0; for n in $(awk '{print $1}' "$H/chair_timing.txt"); do i=$((i+1)); printf -v p "$D/chair/shots/%02d_%s.mp4" $i $n; [[ " $* " == *" $n "* ]] || continue
  (cd "$RK_ROOT" && "$D/chairbin" video chair "$p.tmp.mp4" --shot $n --fps 60 --crf 14 --scale 1.5) >"/tmp/f_$n.log" 2>&1 && mv "$p.tmp.mp4" "$p" || tail -2 "/tmp/f_$n.log"; echo $n; done
