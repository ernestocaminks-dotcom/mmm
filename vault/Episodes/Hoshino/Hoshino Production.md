---
type: production
episode: "[[Hoshino]]"
---
# Hoshino Production

State on 2027-01-02: full-size version 2 (sha256 a1b0eb9c), made after round 1 of the final gate. Version 2 is not reviewed yet, not approved, not published. The maker does not pass his own film.

## Measured

| What | Value | How |
|---|---|---|
| Length | 58.80 s, 1764 frames | ffprobe |
| Size | 1080 x 1920, 30 a second | ffprobe |
| Loudness | -14.5 LUFS, peak -1.4 dBFS, range 1.9 LU | ebur128 |
| Against the voice | music 18.7 dB and effects 14.2 dB under the voice | make.py |
| Words | Every sentence comes back from the finished mix. Slips of the check: "the paced car" for "the pace car" | hear.py |
| Full render | Done. For version 2 only shots 5, 6, 9, 17 and 19 were rendered again, about 27 min on 4 cores | timed |

Sound was measured, not heard. **A person has to listen to the whole film**, above all to "He leads" and "he drove on in anger" (both new takes), "Both Porsches", "Two teammates" and "undriveable".

## Files

| What | Where |
|---|---|
| Work folder | `/tmp/prod/studio/shorts/hoshino/`, source copy in `studio/shorts/hoshino/` |
| Scene, in script order | `hoshino.cpp`, `part_a.inc` (1 to 7), `part_b.inc` (8 to 17), `part_c.inc` (18 to 24) |
| Car, sets, people | `hos_cars.h`, `hos_sets.h`, `cast.inc` (added to the engine copy by `apply_cast.py`) |
| Engine copy | `/tmp/eng_hos` (cartoon-shorts engine; changes: lights drawn out on wet road in `shaders.h`, longer hair in `backOfHead`, the cast). `engine.patch` holds them |
| Cut list | `timing.py`, `hoshino_timing.txt` |
| Voice | `voice/mk.py` (takes the words from the locked script), `takes.py`, `trim.py`, `swap.py` (second takes of "He leads" and the anger line), `words.json` |
| Signs, sound, film | `make.py [sound\|cards\|film] [half]` |
| Checks | `hear.py`, `step3.py` (contact sheets) |
| Film, version 2 | `/mnt/project-files/shorts/hoshino/hoshino_v2.mp4` and `hoshino_v2_captions.srt` (version 1 beside it) |
| Draft film | `/mnt/project-files/shorts/hoshino/preview_half.mp4` (half size, before version 1) |
| Captions | `out/hoshino.srt` |

**To finish:** `JOBS=4 LP_NUM_THREADS=1 bash render.sh`, then `python3 make.py` gives `out/hoshino.mp4` at 1080 x 1920.

## Look, for every prompt

Inked cut-out people in real 3D sets. Cold grey-green afternoon, steady rain, spray lit by yellow headlights, long lights on black asphalt, soft ink lines; never photorealistic. His car: closed 1985 endurance prototype, number 28, white with a dark and a light blue band low on the sides, yellow strip across the top of the windscreen, dark blue rear wing, covered headlights, one wiper, gold wheels. No sponsor, tyre or maker's lettering. Hoshino: cream overalls with dark blue panels. Every other car is the same body in one plain colour.

## Shots

Times are from the draft. REENACTMENT is shortened to RE. ON RECORD stands for facts, RE for how we drew them.

| # | Name, start, length | Picture prompt | Camera | Sign and stamp | Sound |
|---|---|---|---|---|---|
| 1 | finish 0.00, 1.03 | White 28 comes out of spray, headlights on, crosses a chequered line under a chequered flag held out from the pit wall, and throws water over the lens | At water height on the line, turns with the car | THE WINNER. REPORTED, RE | Engine pass, slap of water |
| 2 | angry 1.03, 2.43 | The water clears: only his face, jaw set, brows down, microphone in front of him, green board behind | Slow push | ANGRY. REPORTED, RE | Quiet room |
| 3 | spin 3.47, 1.83 | Plain green car turns one and a half times on standing water and stops facing us. Touches nothing | Straight down, turning against the spin, then down in front of its nose | FUJI, JAPAN. 6 OCTOBER 1985. REPORTED: MOTOR SPORT, 1985, RE | Tyres hissing in circles, engine dies |
| 4 | shake 5.30, 1.77 | Its driver, green helmet under his arm, shakes his head between two crew in rain coats | Chest height through the rain | Same sign and stamps | Rain |
| 5 | clock 7.07, 1.47 | Plain round pit clock in the rain; the hands jump about twenty minutes at a time, from 11:00 | Close, falls with the rain | ABOUT 3 HOURS. RE | A tick at each jump, rain. No music |
| 6 | puddle 8.53, 1.73 | 28 parked, crew with umbrella behind it; the same clock runs on, without a jump at the cut, and stops at 13:54, also in the water beside it; the water climbs the wheel | Water height, creeping in | RACE? and CANCEL?, neither lit. RE | Ticks, rain louder |
| 7 | boxes 10.27, 2.17 | A long wall of lit boxes runs by; on "shorter" most go dark at one stroke, the rest tip over and become the wet road | Along the wall, then down to the road | RACE lit, SHORTER under it. ON RECORD | Clicks, one hard click, engines wake |
| 8 | pace 12.43, 2.67 | Low red pace car, square lamps, black bumper strip, two blue roof lamps, leads pairs of headlights through spray | In front of it, moving back, then higher | ON RECORD, RE | Engines held low |
| 9 | fork 15.10, 1.77 | The road splits round a barrier; one plain car turns right, then another; others stay left. None is green, the colour of the fastest man's car | High and still | TRACK, PITS. ON RECORD, RE | Engines go quiet one by one |
| 10 | float 16.87, 1.70 | Cut through the road: a tyre with shallow grooves climbs onto a sheet of grey-green water and turns slower | At the water line | TYRE, WATER, ROAD. RE | Tyre note lifts, goes hollow |
| 11 | accidents 18.57, 3.83 | Grey-haired driver in a plain brown jacket speaks at a wooden table, hands still, two listeners, rain on the window | Slow push to his face | 3 SERIOUS ACCIDENTS, then RECENT RACES. REPORTED: MOTOR SPORT, 1985, RE | Quiet room |
| 12, 13 | pull 22.40, 2.73 | Two cars turn right at the fork; 28 comes from behind and stays left | Low at the fork, leaves the two and goes with him | SOME JAPANESE CARS TOO. ON RECORD, RE | Two engines cut, one climbs |
| 14 | grooves 25.13, 1.80 | Same cut: deep grooves throw water to the side; the tyre touches, lifts once, touches | As shot 10 | DEEP GROOVES. RE | Water torn away |
| 15 | order 26.93, 2.57 | Painted grid places from above: 1 and 2 empty, 28 in 3; it rolls to 1 | Straight down, back from first to third, then wide | 3RD, LEFT ON LAP 1, 3RD to 1ST. ON RECORD | Two clicks, engine |
| 16 | leads 29.50, 0.73 | Two headlights in grey, then the car | Low, moving back | Same sign. ON RECORD, RE | Engine |
| 17 | others 30.23, 1.17 | He passes; several pairs of headlights follow, none a green car | Stays and turns to them | ON RECORD, RE | Many engines |
| 18 | mates 31.40, 2.67 | Two men in race overalls from behind in the garage; 28 passes three times, each time the light is lower | One locked frame, three times of day | HIS 2 TEAMMATES, DROVE: 0 LAPS. ON RECORD, RE | One engine, three times |
| 19 | eyes 34.07, 3.03 | Through the wet windscreen: his eyes in the open helmet, shoulders, both hands on the wheel, one wiper | Push to the glass | ANGER? REPORTED, ACCOUNTS DIFFER, RE | Wiper |
| 20 | map 37.10, 1.93 | From the roof straight up: the circuit as a dark ribbon, pale puddles, the car between them | Straight up | KNEW THE TRACK? Same stamps | Wind, rain |
| 21 | flag 39.03, 1.67 | The flag from the pit wall, he crosses; the next headlights are far behind | Along the wall | WINS BY 1 LAP. ON RECORD, RE | Engine passes |
| 22 | out 40.70, 3.97 | Helmet off, brought under his arm, beside 28; crew and umbrellas; a cut, and we are behind him | Half circle, cut in the middle | FIRST JAPANESE WINNER, then WORLD CHAMPIONSHIP RACE ON 4 WHEELS. RE | Engine stops, crew voices without words |
| 23 | press 44.67, 9.40 | The face of shot 2; pull back to table, board and the two teammates. On "decided sooner" the clock comes up on the board, runs and stops. On "tense" it is gone and his brows lift | Back, stop on the clock, in again | KAZUYOSHI HOSHINO; DECIDE SOONER: RACE, OR CANCEL; UNDERSTAND HOW TENSE DRIVERS ARE. REPORTED, OUR TRANSLATION, RE | Room, ticks that stop dead |
| 24a | chalk 54.07, 2.53 | 83,100 in chalk comes into focus; push into the chalk | One push | ORGANISERS' COUNT. RE | Chalk, rain on umbrellas |
| 24b | crowd 56.60, 2.20 | Dim bank of umbrellas behind a wire fence, flooded straight, two headlights come: shot 1 | Turns to the camera place of shot 1 | RACE? and CANCEL?, neither lit. RE | One engine, cut into the slap of shot 1 |

## Editing and sound

- Cuts sit on the words (`voice/words.json`), on whole frames. The last five frames melt into the first frame, so the film closes on itself.
- Captions of one or two words at 70 percent of the height, gold for the word that matters. Signs in the top quarter, stamps above them.
- Music: our own, D minor, slow six-eight, low bowed note, wooden mallets, one tom. It is out under the wait, from "It should be decided sooner" to the end of his words, and under the last question.
- The engine is one real recording of another race car. It is not his car.

## Licences

| What | Source | Licence | Use |
|---|---|---|---|
| Engine | "Ignition Starting and Engine Rev on a Vintage Race Car", timothyd4y, freesound.org/s/472610 | CC0 1.0 (read on its page 2027-01-01 for Kojima) | Cut, speed changed, filtered, mixed; the pass is computed |
| Rain, water, tyres, wiper, clock, chalk, voices without words, music | made by `make.py` | own work | |
| Voice | Kokoro-82M, voice am_puck, run here | Apache 2.0 by the model's own card, as known to the maker; not read again today | AI voice, to be disclosed |
| Word check | faster-whisper small | not in the film | |
| Lettering | Archivo Black, from the nagata1 assets | SIL Open Font License, as known to the maker; not read again today | |
| Pictures | drawn by our own code | own work | No photo, footage or 3D model of others |

**Credit line for the description:** Engine sound: a vintage race car recorded by timothyd4y on Freesound (https://freesound.org/s/472610/, CC0), edited. It is not a recording of this car.

No paid tool, no credits and no new download were used.

## Our design, not sourced

All faces, builds and hair; the helmet and its bands; the look of the overalls beyond cream with dark blue; the teammates' overalls; the green car of the fastest man, its driver and his fair hair; the plain colours of all other cars (none stands for a real team); the pace car's shape; the clock and its place; the grid places' spacing; the speaker's room and listeners; the press table and board; the shape of the fence, bank, pit and fork; the circuit drawn from above, which is our own line and not Fuji's; where the puddles lay; umbrella colours; the number of cars in any picture. The car is a simplified prototype, not a measured March 85G.

## Not done, or not as the script says

1. **Shot 1:** the car comes out of its own spray; there is no separate wall of water to break through.
2. **Shot 6:** the real clock is partly seen behind the car as well as in the water.
3. **Shot 7:** the boxes stand in three rows, not one strip.
4. **Shots 10 and 14:** only the wheel is shown, not the car, so that tyre, water and road can be read.
5. **Shot 22:** he does not climb out; it starts with the helmet in his hands beside the car.
6. **Shot 24:** the chalk turns into the crowd through a white smear, not by tracing the figure.
7. The pace car now has square lamps and black bumper and side strips, but its wheels and roofline are still newer than 1985.
8. In shot 22 the back of his head is mostly hair. The umbrella that crossed the lens was taken out, because it blanked the picture: there is a plain cut from his front to his back instead.
9. In shot 23 the sign's lower edge touches the speaker's hair for part of the line. Faces stay clear.
10. "Two" in shot 18 is a very short word. It was lifted in the mix and the effects pulled down under it, because the check first heard "New".
11. The clock in the puddle of shot 6 is not mirrored, so that it shows the same time as the real one.
12. The remarks of round 1 that were not faults (the white coat in shot 11, the teammate's hair in shots 18 and 23) are unchanged. The European yellow car of shot 9 is now brown.

## Version 2, after round 1 of the final gate

| Fault | Now |
|---|---|
| Clock ran four hours and jumped back | One movement from 11:00 to 13:54 over shots 5 and 6, on the clock and in the water |
| REENACTMENT missing | On shots 16, 17 and 21 |
| Green car on TRACK | Another colour. The same green car was also in shot 17 and was taken out there |
| Floating helmet | The car of shot 19 has a real cockpit: body, arms, and hands closed round the wheel |

"In anger": ten other takes were compared with four recognisers, whole and cut short. The take in the film came back right every time and none was clearly better, so it stays. A person has to listen.
