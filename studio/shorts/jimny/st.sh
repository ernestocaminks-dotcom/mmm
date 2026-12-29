#!/bin/bash
cd /tmp/prod/studio/shorts/jimny; rm -f out/${1%.cpp}/stills/sheet_stills.jpg; EGL_PLATFORM=surfaceless python3 /tmp/eng2/scripts/short.py stills $1 $2 2>&1 | grep -v "^ .*|\|warning\|^/tmp.*png" | grep -E "error|Side|Error|terminate|what|no " | head -20
