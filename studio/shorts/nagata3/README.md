# Smokey Nagata, part 3: The Apology at 222 mph

58.4 seconds, 31 shots, vertical. The script is approved by the script reviewers (draft 6): `vault/Episodes/Nagata 3/Nagata 3 Script.md`. Nobody changes a word, sign or stamp without Ernesto's yes.

1. Engine copy as in part 1 and 2 (`../nagata2/README.md`, step 1).
2. `EGL_PLATFORM=surfaceless python3 /tmp/eng/scripts/short.py shot nagata3.cpp <shot>` for each shot in `nagata3_timing.txt` (about 1 h 15 min for all on 4 cores).
3. Voice: `voice/mk.py`, then `voice/voice.py` (Kokoro, free, local) and `voice/question.py` for the last line. `voice/words.json` holds the time of every word and is the clock for shots, captions and signs. The finished takes are in the project files under `shorts/nagata-part3/voice/`: copy them to `out/voice/`.
4. `python3 make.py` makes captions, stamps, cards, music, effects, the heat haze and the film. It uses the tools of `../nagata2/make.py`.

- `nagata3_gtr.h`: the gold 2013 GT-R (dark windows, nobody inside). `nagata3_sets.h`: track, speed board, bars, workshop, V12, turbos, radiators.
- Two Supras, never swap them: `supra()` is the 1998 RB26 car, `v12()` the gold wide-body car of 2008.
- Both engines are built from the one real RB26 recording (`../nagata1/sound/CREDITS.md`): the V12 is layered higher and smoother, the GT-R lower with an added turbo whistle. Neither is a recording of the real car.
- The recogniser hears "in Italy" as "and early" in every take; the word is spoken and the caption shows it.
