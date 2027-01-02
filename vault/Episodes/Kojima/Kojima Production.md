---
type: production
episode: "[[Kojima]]"
---
# Kojima KE007 Production

State on 2027-01-01: half-size draft film with voice, captions, signs and mix. No full render yet. Not reviewed, not approved, not published. The maker does not pass his own film.

## Measured

| What | Value | How |
|---|---|---|
| Length | 56.60 s, 1698 frames, 30 a second | ffprobe |
| Draft size | 540 x 960 (stills also made at 1080 x 1920) | ffprobe |
| Loudness | -14.3 LUFS, range 1.7 LU, true peak -1.2 dBFS | ebur128 |
| Against the voice | music -17.0 dB, effects -15.3 dB | make.py |
| Words | every sentence recognised in the final mix by faster-whisper small. One slip: "last of the cars still running" was written as "last of the car is still running" | hear.py |
| Full render | 86 to 105 minutes on this machine (estimate: 12.2 processor seconds a picture over 75 full-size stills, 1698 pictures, 4 cores) | timed |

Sound was measured, not heard. **A person has to listen to the whole film**, above all to "last of the cars still running", to "Kyoto", and to the engine under lines 3, 10 and 11.

## Files

| What | Where |
|---|---|
| Work folder | `/tmp/prod/studio/shorts/kojima/` |
| Scene, in script order | `kojima.cpp`, `part_track.inc`, `part_garage.inc`, `part_end.inc` |
| Car, sets, people | `koj_cars.h`, `koj_sets.h`, `cast.inc` (added to the engine copy by `apply_cast.py`) |
| Engine copy | `/tmp/eng_koj` (cartoon-shorts engine; one change: soft tree line instead of blocks in reflections, `shaders.h`) |
| Cut list | `timing.py`, `kojima_timing.txt` |
| Voice | `voice/mk.py` (takes the words from the locked script), `voice/words.json` |
| Signs, sound, film | `make.py [sound\|cards\|film] [half]` |
| Check | `hear.py`, `step6.py`, `film6.py` |
| Picture in the visor | `visorpic.py`, `first.png`, `flat.png`, `wide.png`, `vwide.*`, `first.rgba` |
| Draft film | `/tmp/kojima_sheets/preview.mp4` (same as `out/preview.mp4`) |
| Captions | `out/kojima.srt` |
| Picture sheets | `/tmp/kojima_sheets/full_00..11.jpg` (start, middle, end of all 30 shots, from full-size pictures), `film_0..5.jpg` and `film_new_a..d.jpg` (six pictures a second). `film_new_*` replaces the older `film_` sheets where they overlap |

**To finish:** `JOBS=4 LP_NUM_THREADS=1 bash render.sh`, then `python3 make.py` gives `out/kojima.mp4` at 1080 x 1920. `EGL_PLATFORM=surfaceless` must be set for single stills and shots (render.sh sets it). If the first picture of shot 1 changes, make `first.png`, `flat.png`, `wide.png` and run `visorpic.py` again, then shot 30.

## Look, for every prompt

Inked cut-out people in real 3D sets, warm key light against blue shade, soft shadows, lacquered metal with reflections, light film grain; never photorealistic. Black car, low wide nose, white 51 on nose and sides, black wing, open wheels, no sponsor, tyre or Formula 1 marks.

## Shots

Times are from the draft. REENACTMENT is shortened to RE.

| # | Name, start, length | Picture prompt | Camera | Sign and stamp | Sound |
|---|---|---|---|---|---|
| 1 | crash 0.00, 2.67 | Sunny right-hander. Black 51 already slides straight on, front wheels turned right, dust behind; left front meets a steel rail; dust swallows the nose and clears on a crumpled corner and bent wheel | One low move from the infield, no cut | RACE: IN 2 DAYS, then TODAY: FRIDAY. RE | Sliding tyres, metal hit at 0.74 s, debris, dust |
| 2 | step 2.67, 1.73 | Driver in dark helmet with white stripes walks out of the dust on both feet, wrecked car behind | Low, he walks to the lens | DRIVER: MASAHIRO HASEMI. RE | Boots on gravel |
| 3 | hold 4.40, 2.30 | Dark studio. Bare riveted metal body; front wheels, seat and engine fly in and attach; the left front corner folds and pushes its wheel back | Half circle, ends on the fold | RE | Four clunks, creak, fold |
| 4 | rewind 6.70, 1.57 | The bent nose unfolds back to whole in morning sun, low dust running backwards; three crew push the car out | Pull back from the nose | KOJIMA. FUJI, JAPAN, OCTOBER 1976 | Reversed rush, steps |
| 5 | flash 8.27, 1.33 | 51 passes painted rivals in plain coloured helmets, grandstand, mountain | Whip pan with the car | Same sign | Engine pass |
| 6 | board 9.60, 2.03 | Board with four shelves; three blank white cars slide in, the black one clicks into 4 and lights up | Front on, slow push | 4TH FASTEST. ON RECORD | Clicks, one clunk |
| 7 | roof 11.63, 1.00 | The bent metal body strapped on a cream estate car, row of garages | Car drives under a high camera | REPORTED, RE | Straps, car |
| 8 | pencil 12.63, 2.47 | Notepad on a wooden desk; a pencil draws a new metal body with its front wheels | Over the pad, slow push | Pencil letters SPARE BODY: READY FOR ASSEMBLY. REPORTED, RE | Pencil strokes |
| 9 | visit 15.10, 1.03 | Night. Shutter rises on a lit garage; visitors as dark outlines from behind; chief mechanic at the sheet | Follows their backs, rises with the door | FRIDAY EVENING. REPORTED, RE | Shutter, steps, then silence |
| 10 | sheet 16.13, 1.23 | One flat shining sheet on trestles; a mechanic lifts its far edge; nobody smiles | Fast push, dead stop | SPARE BODY: 1 SHEET. REPORTED, RE | Only the sheet wobbling |
| 11 | chief 17.37, 2.80 | Men hammer the sheet; the chief mechanic looks at the crushed body, then at a calendar with SUNDAY two squares away | One pan | CHIEF MECHANIC: KIKUO KAIRA. HIS WORDS, RE | Lamp hum, two taps, a tick |
| 12 | lights 20.17, 1.70 | Blue night lane; workshop lamps go on one by one; people walk over | Slide along the lane | A GARAGE BESIDE THE TRACK. RE | Switches, steps |
| 13 | join 21.87, 2.17 | People in different work clothes join round the sheet with spanner, hammer, toolbox | Bench height, then rising to a high angle | UNPAID. HIS WORDS, RE | Steps, tools |
| 14 | friday 24.03, 0.73 | Night window; the sheet folds into a long tub | Locked | FRIDAY NIGHT. RE | Hammer beat, getting faster |
| 15 | saturday 24.77, 0.67 | Same frame, bright window; rivets run along, suspension goes on | Locked | SATURDAY. RE | Same beat |
| 16 | satnight 25.43, 0.80 | Same frame, night; seat, engine and front wheels go on | Locked | SATURDAY NIGHT. RE | Beat stops |
| 17 | back 26.23, 2.47 | Shutter opens on grey light; black car pushed out on wet ground, strip of bare new metal beside the front wheel | Back in front of the nose | SUNDAY MORNING, then ABOUT 40 HOURS. RE | Shutter, rolling tyres |
| 18 | notice 28.70, 3.73 | Chief mechanic walks along the car, stops, looks at something below the frame, face falls | Push to his face | HE NOTICED SOMETHING. REPORTED, RE | Thins to one low note |
| 19 | secret 32.43, 2.73 | Same face, alone. He looks at the car's side, then over his shoulder, hand sinks | Slow pull back | 1976 running to 2012. HIS WORDS, RE | Number clicks |
| 20 | row 35.17, 2.17 | Grid from above, rain begins; blank white cars with drivers; 51 rolls into the second place of row five, a gold frame closes | High, drifting down | STARTS 10TH. ON RECORD | Rain, one click |
| 21 | start 37.33, 1.00 | Heavy rain and spray; 51 comes out of the white and passes the lens | Wheel height | none | Downpour, many engines |
| 22 | wander 38.33, 2.00 | Over the driver's shoulder; the nose drifts across a white line, two cars ahead in spray | Tilts with the car | WON'T GO STRAIGHT. HIS WORDS, RE | One engine up and down |
| 23 | eleventh 40.33, 2.77 | Low evening sun, drying track with puddles; 51 crosses the line and passes; cars already slow far ahead | Low at the line, turns with it | 11TH. LAST OF THE FINISHERS. ON RECORD | Engine passes, fades |
| 24 | talk 43.10, 2.83 | Two older men on two chairs before a blue curtain; the mechanic turns and speaks | Slow push between them | AT A TALK, 2012. HIS WORDS, OUR TRANSLATION, RE | Quiet room |
| 25 | drop 45.93, 2.83 | Rain 1976. One drop falls in front of the car's side and spreads as a rainbow on wet ground; up to the worried mechanic | Down with the drop, up to his face | A LITTLE FUEL. HIS WORDS, OUR TRANSLATION, RE | One close drop, soft rain |
| 26 | turns 48.77, 1.43 | The older driver, surprised, turns his head | Close | HE DIDN'T KNOW ABOUT THE LEAK. HIS WORDS, RE | Room |
| 27 | looks 50.20, 3.00 | Same turn of the head, young, in the rain by the car; front wheels very slightly out of line | Same angle, then back | HE KNEW THE CAR WASN'T RIGHT. HIS WORDS, RE | Soft rain |
| 28 | helpers 53.20, 1.17 | Tired helpers along a shutter in the rain, some smiling | Along the faces | HE COULDN'T REFUSE. HIS WORDS, RE | Rain, no music |
| 29 | climb 54.37, 1.10 | In helmet he steps over the side and sinks into the cockpit | High, closing in | Same sign | Cloth, clunk, thud |
| 30 | visor 55.47, 1.13 | Driver in the cockpit; in his visor the sunny corner and the sliding car; push in until it is shot 1 | One push | WOULD YOU RACE IT? RE | Rain cuts to sliding tyres |

## Editing

- Cuts sit on the words (`voice/words.json`), on whole frames. The last seven frames melt into the real first frame, so the film closes on itself.
- Captions of one or two words at 70 percent of the height, gold for the word that matters. Signs in the top quarter, stamps above them. Every sign word comes from the script.
- Music: our own, E minor, 120 beats. It is out at "one sheet", under "the car is back", and under "couldn't refuse".

## Licences

| What | Source | Licence | Use |
|---|---|---|---|
| Engine pass | the same recording as below, driven past the microphone by `make.py` | CC0 1.0 | The first choice, freesound 751867, was wrongly noted as CC BY; its page says NonCommercial. Removed 2027-01-01 |
| Engine running | "Ignition Starting and Engine Rev on a Vintage Race Car", timothyd4y, freesound.org/s/472610 | CC0 1.0 | Cut, speed changed, filtered, mixed |
| Rain, tyres, metal, tools, steps, music | made by `make.py` | own work | |
| Voice | Kokoro-82M, voice am_puck, speed 1.18, run here | Apache 2.0 by the model's own card, as known to the maker; not read again today | AI voice, to be disclosed |
| Word check | faster-whisper small | not in the film | |
| Lettering | Archivo Black, from the nagata1 assets | SIL Open Font License, as known to the maker; not read again today | |
| Pictures | drawn by our own code | own work | No photo, footage or 3D model of others |

**Credit line for the description:** Engine sound: a vintage race car recorded by timothyd4y on Freesound (https://freesound.org/s/472610/, CC0), edited. It is not a recording of the Kojima.

No paid tool and no credits were used.

## Our design, not sourced

All faces, builds, hair and clothes; that one of the crew is a woman; the driver's striped helmet beyond what the script gives; the garage, its colours and the lane; the estate car; colours and blank shapes of the rivals and their plain helmets; the curtain, chairs and table of the talk; the shape and place of the fold; the strip of new metal; the calendar; the older men's suits. The car is a simplified KE007, not a measured model.

## Not done, or not as the script says

1. **No recording of a real DFV.** Those found on Wikimedia Commons are CC BY-SA with a contradicting NonCommercial tag. Not used.
2. **Shot 8:** no hand holds the pencil (accepted by the coordinator).
3. **Shot 13:** ends at a high angle, not straight down: the people are flat cut-outs and vanish from above. It starts at bench height, not low, because the sheet hid a chin.
4. **Shot 15:** the workers change sides; no separate faces look in at the door.
5. **Shot 17:** the bare seam shows only beside the front wheel.
6. **Shot 20:** the board of shot 6 does not come back; the painted grid drops into place instead.
7. **Shot 22:** the driver's hands are bare, and the steering wheel is mostly hidden. The turned wheel is told by the hand and the drifting line.
8. **Shots 4 and 5** carry no stamp, as in the script's table.

## Weak points still in the draft

- Shot 1: between 0.2 and 0.7 s the nose touches the right edge.
- Shots 14 to 16: the picture changes up to 0.15 s before the word.
- Only the draft is stepped through. The full-size film has to be stepped through again.
