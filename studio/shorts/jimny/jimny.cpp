// "Jimny". Every shot is cut to the words of the voice (jimny_timing.txt). Script: vault/Episodes/Jimny/Jimny Script.md
// Signs, stamps and captions are laid on afterwards; here only what belongs to a thing: the numbers on the wheels and the tag on the short stack.
#include "jimny_sets.h"
namespace {
#include "part_ditch.inc"
#include "part_home.inc"
#include "part_fuji.inc"
#include "part_deal.inc"
#include "part_end.inc"
}
RK_SCENE(jimny) { return joinShots({
  {"push", .9, pushShot}, {"land", 29 / 30., landShot}, {"rope", 21 / 30., ropeShot}, {"dig", 28 / 30., digShot}, {"lurch", 53 / 30., lurchShot},
  {"pat", 93 / 30., patShot}, {"badly", 41 / 30., badlyShot}, {"boss", 45 / 30., bossShot}, {"loss", 47 / 30., lossShot}, {"still", 74 / 30., stillShot}, {"count", 68 / 30., countShot}, {"two", 35 / 30., twoShot},
  {"toy", 70 / 30., toyShot}, {"tail", 37 / 30., tailShot}, {"spring", 59 / 30., springShot}, {"lamp", 36 / 30., lampShot}, {"crawl", 36 / 30., crawlShot}, {"cicada", 37 / 30., cicadaShot},
  {"buy", 53 / 30., buyShot}, {"one", 116 / 30., oneShot}, {"him", 64 / 30., himShot}, {"month", 23 / 30., monthShot},
  {"why", 53 / 30., whyShot}, {"snow", 74 / 30., snowShot}, {"jimny", 55 / 30., jimnyShot}, {"pour", 91 / 30., pourShot}, {"topple", 102 / 30., toppleShot}, {"line", 70 / 30., lineShot},
  {"gate", 121 / 30., gateShot}, {"last", 46 / 30., lastShot}}); }
