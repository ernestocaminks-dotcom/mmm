#!/bin/bash
# rhalf.sh shots...   half-size shots, four at a time, one core each (the scene is already compiled by a stills run)
cd "$(dirname "$0")"; export EGL_PLATFORM=surfaceless LP_NUM_THREADS=1; mkdir -p out/logs
printf '%s\n' "$@" | xargs -P 4 -I{} sh -c "python3 /tmp/eng_hos/scripts/short.py shot hoshino.cpp {} --half > out/logs/{}.log 2>&1; tail -1 out/logs/{}.log"
