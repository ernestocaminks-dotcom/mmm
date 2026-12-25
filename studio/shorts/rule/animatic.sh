# all shots small and rough, 8 pictures a second, two lanes
cd "$(dirname "$0")"; export OUT=${OUT:-/home/user/bl/an} NOBLUR=1 PCT=${PCT:-18} SPP=4 STEP=${STEP:-3} TH=2; [ -n "$KEEP" ] || rm -rf $OUT
printf '%s\n' ${@:-monster burn quiet chase hook cab trunks reveal key land stall bone bark grab wake far pour scream} | xargs -P 2 -I{} sh -c 'python3 -W ignore silbon.py render {} 2>&1 | grep -E "DONE|Error|line [0-9]"'
