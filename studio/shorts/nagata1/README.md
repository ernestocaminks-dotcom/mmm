# Smokey Nagata, part 1: The Secret Two Men Kept

70.6 seconds, 25 shots, vertical, made with a copy of the `cartoon-shorts` engine.

1. Copy the skill folder to `/tmp/eng`, then `python3 apply_cast.py /tmp/eng` (adds the characters, blanks every number plate), then `python3 cinema.py /tmp/eng` (window light, contact shadows, flake paint, mirrored floor, light shafts, background blur, surface and cloth texture; each shot sets its strength in `World::cine`).
2. `EGL_PLATFORM=surfaceless python3 /tmp/eng/scripts/short.py shot nagata1.cpp <shot>` for each shot in `nagata1_timing.txt` (about 95 minutes for all on 4 cores).
3. Voice: `voice/mk.py` writes the lines, `voice/voice.py` speaks them (Kokoro, free, local). `voice/words.json` holds the time of every word. Two lines use better takes, kept in `voice/takes/`: copy them over `out/voice/` and do not overwrite `words.json`.
4. `python3 make.py` makes captions, stamps, music, effects and the film (`make.py half` uses the half-size preview).
5. `python3 package.py` writes the nine-part production package from the same timing.

`out/` is not in the repository. The finished film is in the project files under `shorts/nagata-part1/`.
Part 2 (`../nagata2/`) is a script draft only: nothing is animated until Ernesto has reacted to part 1.
