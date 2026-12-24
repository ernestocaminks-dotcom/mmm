#!/bin/bash
# all shots, resumable: finished frames are skipped. PY = python with bpy installed
cd "$(dirname "$0")"; PY=${PY:-/home/user/bl/v/bin/python}
for s in ${@:-hill crash wedding sign cabin peck culprit again}; do $PY -W ignore ${FILM:-film01}.py render $s 2>&1 | grep -E "DONE|Error"; done
