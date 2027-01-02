// "Hoshino" (Fuji 1985). Every shot is cut to the words of the voice (hoshino_timing.txt). Signs, stamps and captions are laid on afterwards.
#include "hos_sets.h"
#include <cstdio>
#include <cstdlib>
#include <cstring>
namespace {
#include "part_a.inc"
#include "part_b.inc"
#include "part_c.inc"
}
RK_SCENE(hoshino) { return joinShots({
  {"finish", 31 / 30., finishShot}, {"angry", 73 / 30., angryShot}, {"spin", 55 / 30., spinShot}, {"shake", 53 / 30., shakeShot}, {"clock", 44 / 30., clockShot}, {"puddle", 52 / 30., puddleShot}, {"boxes", 65 / 30., boxesShot},
  {"pace", 80 / 30., paceShot}, {"fork", 53 / 30., forkShot}, {"float", 51 / 30., floatShot}, {"accidents", 115 / 30., accidentsShot}, {"pull", 82 / 30., pullShot}, {"grooves", 54 / 30., groovesShot}, {"order", 77 / 30., orderShot}, {"leads", 22 / 30., leadsShot}, {"others", 35 / 30., othersShot},
  {"mates", 80 / 30., matesShot}, {"eyes", 91 / 30., eyesShot}, {"map", 58 / 30., mapShot}, {"flag", 50 / 30., flagShot}, {"out", 119 / 30., outShot}, {"press", 282 / 30., pressShot}, {"chalk", 76 / 30., chalkShot}, {"crowd", 66 / 30., crowdShot}}); }
