// "Kojima" (Fuji 1976). Every shot is cut to the words of the voice (kojima_timing.txt). Script: /tmp/next/Kojima Script.md, locked
// Signs, stamps and captions are laid on afterwards.
#include "koj_sets.h"
#include <cstdio>
#include <cstdlib>
#include <cstring>
namespace {
#include "part_track.inc"
#include "part_garage.inc"
#include "part_end.inc"
}
RK_SCENE(kojima) { return joinShots({
  {"crash", 80 / 30., crashShot}, {"step", 52 / 30., stepShot}, {"hold", 69 / 30., holdShot}, {"rewind", 47 / 30., rewindShot}, {"flash", 40 / 30., flashShot},
  {"board", 61 / 30., boardShot}, {"roof", 30 / 30., roofShot}, {"pencil", 74 / 30., pencilShot}, {"visit", 31 / 30., visitShot}, {"sheet", 37 / 30., sheetShot},
  {"chief", 84 / 30., chiefShot}, {"lights", 51 / 30., lightsShot}, {"join", 65 / 30., joinShot}, {"friday", 22 / 30., fridayShot}, {"saturday", 20 / 30., saturdayShot},
  {"satnight", 24 / 30., satnightShot}, {"back", 74 / 30., backShot}, {"notice", 112 / 30., noticeShot}, {"secret", 82 / 30., secretShot}, {"row", 65 / 30., rowShot},
  {"start", 30 / 30., startShot}, {"wander", 60 / 30., wanderShot}, {"eleventh", 83 / 30., eleventhShot}, {"talk", 85 / 30., talkShot}, {"drop", 85 / 30., dropShot},
  {"turns", 43 / 30., turnsShot}, {"looks", 90 / 30., looksShot}, {"helpers", 35 / 30., helpersShot}, {"climb", 33 / 30., climbShot}, {"visor", 34 / 30., visorShot}}); }
