---
type: production
episode: "[[Jimny]]"
---
# Jimny Production

Made from the locked script in [[Jimny Script]], after [[Production method]] and [[Visual style]]. Everything is drawn by us in code (cartoon-shorts engine, 1080x1920, 30 frames a second). No paid tool, no AI picture generator, no footage, no photo. Length 56.8 s, 1,704 frames.

## Files

Work folder: `studio/shorts/jimny` in the repository. The finished film is in the project files, `shorts/jimny/`.

| What | Path in the work folder |
|---|---|
| Scene | `jimny.cpp`, `part_*.inc`, `jimny_cars.h`, `jimny_sets.h`, `cast.inc` |
| Shot lengths | `jimny.cpp`, copied by `timing.py` into `jimny_timing.txt` |
| Voice | `voice/mk.py`, `voice/takes.py`, `voice/takes2.py`, `voice/takes3.py` (a clearer "The" in "The boss"); takes in `out/voice/` |
| Render | `render.sh` (`--half` for a draft), pictures in `out/jimny/shots/` |
| Cut, signs, captions, sound | `make.py`; film `out/jimny.mp4`, subtitles `out/jimny.srt`, draft `out/preview.mp4` |
| Speech check | `hear.py` |

## Shots

The prompt is what the scene file draws. Start and length come from `jimny_timing.txt`. Signs and stamps are laid on in `make.py`, spelled as in the script.

| # | Name | Start, length (s) | Prompt | On-screen text | Stamp | Sound |
|---|---|---|---|---|---|---|
| 1 | push | 0.00, 0.90 | Seen from above and behind: a big empty blue sedan, nose down in a ditch with brown earth and water, tail up. Ono, brown jacket and flat cap, from behind, both hands on its boot. Beside them, much smaller, a sand-coloured open car, driver's back to us | HIS OWN CAR. ON PURPOSE. | HIS WORDS, REENACTMENT | shove, two-stroke starts |
| 2 | land | 0.90, 0.97 | Same move. The sedan drops nose first, mud flies, Ono throws up his arms | same | same | metal crunch and mud slap at 1.0 s |
| 3 | rope | 1.87, 0.70 | Same move, close along the rope as it snaps tight | ONE ROPE | same | rope twang |
| 4 | dig | 2.57, 0.93 | Same move, low at the back wheel: it spins, dirt flies | same | same | two-stroke strains |
| 5 | lurch | 3.50, 1.77 | Same move pulls back: the sedan comes up on the road behind the small car | same | same | mud, engine eases |
| 6 | pat | 5.27, 3.10 | Ono from behind, bigger than the bonnet, stands at the nose and pats it twice, then steps out of frame; quarter circle round the small car, the canvas roof drops on. No doors, two seats | SADAYOSHI ONO, HOPE MOTOR, then 360 CC, 4 WHEELS DRIVEN | REENACTMENT | hand on tin, canvas |
| 7 | badly | 8.37, 1.37 | Locked. A customer looks at a blank tag, turns and leaves; the car stays | same | same | steps going away |
| 8 | boss | 9.73, 1.50 | Suzuki drops a suitcase on a desk, push to his face | OSAMU SUZUKI, MANAGING DIRECTOR | none | suitcase thud |
| 9 | loss | 11.23, 1.57 | The case is open, a red line falls out of it to the floor | AMERICA: LOSS | none | falling note |
| 10 | still | 12.80, 2.47 | High view. One arm shoves the telephone off, draws back, shoves the papers off and goes, its hand in view all the time; he sits at a bare desk | TOKYO | HIS WORDS, REENACTMENT, OUR TRANSLATION | paper, clock |
| 11 | count | 15.27, 2.27 | He counts the wheels of a parked sedan; 1, 2, 3, 4 light up on them | numbers in the picture | HIS WORDS | four ticks |
| 12 | two | 17.53, 1.17 | Only the two back wheels glow, his finger stops | DRIVEN: 2 | HIS WORDS | flat clunk |
| 13 | toy | 18.70, 2.33 | A hand from the left, clear of his face, sets a toy of the car on a paper Fuji, below the top; he shakes his head | 8TH STATION, ABOVE 3,000 M | HIS WORDS, REENACTMENT | paper tap, low string |
| 14 | tail | 21.03, 1.23 | The car drives off towards the mountain, driver dark from behind, a little dust beside the wheels. No snow on Fuji | same | same | engine fades |
| 15 | spring | 22.27, 1.97 | He sits chest-deep in a hot spring, a ring of foam round him, and sinks to his chin, the mountain behind him | none | same | water |
| 16 | lamp | 24.23, 1.20 | A projector lamp fires in a dark room and lights his face | 8 MM FILM, FOOTAGE NOT FOUND | same | projector |
| 17 | crawl | 25.43, 1.20 | On film: the car creeps up a steep bare slope | same | same | slow two-stroke |
| 18 | cicada | 26.63, 1.23 | Match cut: a cicada takes the same slow steps up a trunk | same | same | one cicada call |
| 19 | buy | 27.87, 1.77 | Two-shot: Ono from behind hands rolled drawings over the table, Suzuki takes them to his chest | SUZUKI BUYS THE DESIGN | same | paper slide |
| 20 | one | 29.63, 3.87 | An engineer sets down three toy cars with his own arm (one toy is 50 cars), nods, squares the stack | ENGINEERS: 150 A YEAR | same | small clicks |
| 21 | him | 33.50, 2.13 | Suzuki pushes a stack of six beside it | HIM: 300 A MONTH, small HIS BOOK: 500 A MONTH | same | heavier click |
| 22 | month | 35.63, 0.77 | Eleven more stacks slam down behind, fast pull back | same | same | eleven in a fast roll |
| 23 | why | 36.40, 1.77 | The rope snaps tight, whip along it to Suzuki, the camera rises first so that his face stays below the sign | THE MAIN REASON | same | silence under "Why?", rope twang |
| 24 | snow | 38.17, 2.47 | The road turns white; car after car nose down beside it. The only snow in the film | SNOW COUNTRY | same | wind |
| 25 | jimny | 40.63, 1.83 | The car passes a pillar and comes out as the first Jimny, yellow, open sides; the engine drops in | JIMNY, ON SALE APRIL 1970, only once the yellow car is out | none | light two-stroke fires |
| 26 | pour | 42.47, 3.03 | Yellow, green and beige Jimnys pour over the table | 4,926 SOLD IN JAPAN, 1970 | REPORTED | many engines |
| 27 | topple | 45.50, 3.40 | The short stack, tag 150, falls over | 150 on the tag | HIS WORDS | stack rattles |
| 28 | line | 48.90, 2.33 | The red line whips back up past where it began | LOSS PAID BACK | HIS WORDS | rising note |
| 29 | gate | 51.23, 4.03 | The muddy small car rolls up to a shut gate and rocks to a stop, its headlights flash twice, the gate lamp goes out and then the headlights too. The view swings round behind it | MITSUBISHI: PASSED | REPORTED | idle, gate clunk |
| 30 | last | 55.27, 1.53 | From the rope at Ono's feet up to the exact first frame of shot 1 | WHICH HIT GOT TURNED DOWN? | REENACTMENT | rope drags, music rises into the first crunch |

## Editing

- Shots 1 to 5 are one camera move without a cut. All other cuts are hard and sit on the words.
- Captions: one or two words, on the word, at 70 percent of the height. Signs stand in the top quarter.
- The last frame of shot 30 is the first frame of shot 1, so the film loops.

## Sound

- Voice: Kokoro-82M, voice am_puck, speed 1.18 chosen in the model, never stretched afterwards. New takes for "Sadayoshi Ono's", "Then", "It's", "A month" and "Reworked" so that they are clearer. Not one word differs from the locked script.
- Music: ours, written in `make.py`, 112 beats a minute. About 17 dB under the voice.
- Master: aim -14 LUFS, peaks under -1 dB. Measured on the draft mix: -14.2 LUFS, highest peak -1.5 dB, 56.8 s. Speech recognition of the whole mix heard every word of the script.
- The engine is not a recording of the Hope car or of a Jimny. It is a Trabant, also a two-stroke, played faster or slower.

## Licences

| Part | Source | Licence |
|---|---|---|
| Engine of both small cars | "two-stroke Trabant engine 01.wav" by blukotek, https://freesound.org/people/blukotek/sounds/412819/ (we use the public MP3 preview) | CC0 1.0 |
| All other effects and the music | made by us in `make.py`, no samples | ours |
| Voice model | Kokoro-82M by hexgrad, https://huggingface.co/hexgrad/Kokoro-82M | Apache 2.0 |
| Letters | Archivo Black, https://github.com/Omnibus-Type/ArchivoBlack | SIL Open Font License 1.1 |
| Pictures | drawn by us in code | ours |

For the description:

> Engine sound: "two-stroke Trabant engine 01.wav" by blukotek on Freesound (CC0). It is a Trabant, not a recording of the Hope car or the Jimny.
> All pictures are our own drawings. The scenes are reenactments; no original footage was found.

## Our design, not a fact

- The look of Suzuki, Ono (never shown from the front), the customer, the engineer and the driver. The colour of the sedan, and that it is a plain sedan of no make. The sand colour of the Hope car.
- The driver of the small car is a nobody: the source does not say who drove.
- The place: road, ditch, village, office, gate, bath. The road in the snow. The projector room.
- One toy car stands for 50 cars.

## What we could not do

- The rope in shot 29 is not drawn; it is only heard, and shot 30 starts at the rope.
- No recording of a Hope ON360 or a first Jimny with a free licence was found, so a Trabant stands in.
- Nobody has listened to this film. Levels and words were checked by machine only. A person has to listen to the whole of it before it goes out.
