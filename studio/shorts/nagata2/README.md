# Smokey Nagata, part 2: 310 km/h on the Display, 130 mph in Court

69.7 seconds, 32 shots (version 4: opens on the car, signs corrected), vertical. The script is locked: `vault/Episodes/Nagata 2/Nagata 2 Script.md`. Nobody changes a word, sign or stamp without Ernesto's yes.

1. Engine copy as in part 1: copy the skill folder to `/tmp/eng`, then `python3 ../nagata1/apply_cast.py /tmp/eng` and `python3 ../nagata1/cinema.py /tmp/eng`. The cast has two new people: `nagata_2020` (older) and `wpc` (policewoman).
2. `EGL_PLATFORM=surfaceless python3 /tmp/eng/scripts/short.py shot nagata2.cpp <shot>` for each shot in `nagata2_timing.txt` (about 1 h 45 min for all on 4 cores, four at a time).
3. Voice: `voice/mk.py`, then `voice/voice.py` (Kokoro, free, local). `voice/words.json` holds the time of every word and is the clock for shots, captions and cards. The finished takes are in the project files under `shorts/nagata-part2/voice/`: copy them to `out/voice/`.
4. `python3 make.py` makes captions, stamps, number cards, music, effects and the film.

`nagata2_sets.h` has the motorway, cabin, police car, gauges, cassette and hands. `../nagata1/nagata1_supra.h` has a `hood` option for the lifting bonnet.
Always run speech recognition on the final mix: it caught "read" spoken as "reed" and "Then" heard as "In".
