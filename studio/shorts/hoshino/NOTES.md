# Hoshino production notes
- Engine: /tmp/eng_hos (copy of eng_koj). Changes: cast.inc through apply_cast.py; shaders.h: cine.refl above 1 = wet road, lights drawn out towards the lens (strength = refl - 1).
- Script locked 2027-01-02. Voice: voice/mk.py (words from the vault), voice.py (all), takes.py + variants.py (better takes: angry=3 cancel=3 decision=3 pits=2 float=3 few=1 press=2 sooner=4 hours=0 first=0 call=3 accidents=1 leads=0 no=4). voicetrack.py = check by speech recognition. Total 60.33 s.

## Voice trimmed (after the usage limit)
- `voice/trim.py` run once after takes.py (originals in out/voice/full). Whole voice 58.79 s. Joined track rechecked with the small model: all words back, only "He lades" for "He leads".
- Word times come from voice/words.json; film = 1764 frames at 30.

## Shots
- Frame counts: in hoshino.cpp. part_a.inc = shots 1-7, part_b.inc = 8-17, part_c.inc = 18-24. `/tmp/stk_h.sh out.jpg shot:t,...` stills. All of a and b compile and were seen as stills (sheet b1); fixes after that are marked in the code only.
- All 24 shots written and compile (part_c.inc too). Hair on the back of the head lowered in /tmp/eng_hos people_cast.cpp (backOfHead). Stills sheets: /tmp/hos_sheets/c1, c2. Next: rhalf.sh all, make.py.
- make.py rewritten for Hoshino (signs, stamps, duo signs, sound, music in D minor, film loop). `python3 make.py cards|sound|film half`. First full half render started with rhalf.sh; mates and out must be rendered again (lamp, helmet behind the hand changed after).
- Half render running (rhalf.sh, log /tmp/rhalf.log, about 45 min for all). /tmp/fixa.py = fixes for finish, puddle, boxes to apply after it, then render these again. step3.py = contact sheets.
- All 24 half shots rendered once (44m52, 144 cpu-min). Fixes a and b applied to the source; render again: finish puddle boxes pace accidents pull order mates map out press (crowd too if finish changes).
- Second half render done (rhalf2). Next: make.py half, film sheets with step3.py at 3 fps, fixes.
- Third round: signs were over his face, clock under caption, map and grid under signs, film lost 6 frames (still of 2 s): fixed; render angry press puddle map order accidents.
- Whole film seen at 3 fps (g1-g3), no fault left that I see. Word "Two" lifted in the mix and effects ducked at shot mates. preview_half.mp4 copied. Next: full render (part B): JOBS=4 LP_NUM_THREADS=1 bash render.sh, then python3 make.py.
- Fourth round (coordinator's notes), rendered half size: accidents (listeners closer, shorter push), float and grooves (grey-green water), out (crossing umbrella removed, plain cut at 2.16), pace (square lamps, black bumper and side strips). Voice: `voice/swap.py leads=0 anger=2` after trim.py; slots unchanged, no cut moved. All words of both lines right in the full mix. Full render is run by the coordinator.
- Full size v1 was sent back by the Quality Controller (round 1). v2: one clock for shots 5 and 6 (`waitClock`, 11:00 to 13:54 in nine ticks, also in the puddle); RE stamp on leads, others, flag; no green car in fork and others; eyes: `ProtoOpt.open` = real cockpit, own arms and fists on the wheel. Rendered full size again: clock puddle fork others eyes (about 27 min on 4 cores); the other 19 files unchanged. Anger line: ten takes and the old one checked with four recognisers, whole and cut short; the present take is right every time, so kept.
