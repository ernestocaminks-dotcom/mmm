#!/bin/bash
# render.sh [--half] [shots...]   every shot of the film, four at a time. Shots that did not change are kept.
cd "$(dirname "$0")"; export EGL_PLATFORM=surfaceless LP_NUM_THREADS=${LP_NUM_THREADS:-2}; H=""; [ "$1" = "--half" ] && { H="--half"; shift; }
S="$*"; [ -z "$S" ] && S=$(grep -v '^#' hoshino_timing.txt | awk '{print $1}'); ENG=${ENG:-/tmp/eng_hos}
set -- $S; mkdir -p out/logs; python3 $ENG/scripts/short.py shot hoshino.cpp $1 $H 2>&1 | tail -1; shift   # the first one compiles the scene
[ $# -gt 0 ] && printf '%s\n' "$@" | xargs -P "${JOBS:-4}" -I{} sh -c "python3 $ENG/scripts/short.py shot hoshino.cpp {} $H > out/logs/{}.log 2>&1; tail -1 out/logs/{}.log"
