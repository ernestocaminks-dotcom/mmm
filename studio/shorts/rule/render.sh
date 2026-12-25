#!/bin/bash
# final pictures: resumable, two shots at a time, finished frames are skipped (about 3.5 hours on 4 cores)
cd "$(dirname "$0")"; export TH=2 SPP=${SPP:-8} PCT=${PCT:-67}
printf '%s\n' ${@:-hook reveal monster roar burn quiet trunks chase cab key bone land grab stall bark wake far pour scream nextone} | xargs -P 2 -I{} sh -c 'python3 -W ignore silbon.py render {} 2>&1 | grep -E "DONE|Error|line [0-9]"'
