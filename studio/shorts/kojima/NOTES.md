# Kojima production notes
- Repo /home/user/mmm is READ ONLY. Work here only. Production note: /tmp/next/Kojima Production.md. Sheets: /tmp/kojima_sheets
- Engine /tmp/eng2 (must not be changed for others: own copy /tmp/eng_koj with our cast added).
- 1 started: voice (voice/mk.py takes the words straight from the locked script)
- 1 DONE: voice chosen (voice/variants.py), total 56.43 s, words in voice/words.json.
- 2 DONE: sounds chosen, see sound/CREDITS.md. (DFV on Commons = CC BY-SA, not allowed.)
- 3: koj_cars.h (car, tub, wheel) and cast.inc (apply_cast.py on /tmp/eng_koj) written; stills with /tmp/stk.sh shot:t,...
- 4: part_track.inc (1-6, 20) and part_garage.inc (7-17) written, first stills looked at. To write: part_end.inc (18,19,21-30), make.py

## Step 4: all 30 shots written (kojima.cpp in script order, 1698 frames = 56.6 s)
timing.py -> kojima_timing.txt and /tmp/sme_k.txt; render.sh [--half] [shots]; engine copy /tmp/eng_koj (shaders.h: the fake house blocks in reflections are now a soft tree line). Sheets /tmp/kojima_sheets/sheet_*.jpg
first.rgba = frame 0 of crash at 540x960 for the visor. Redo it if crash changes.
## Step 5: all 30 half-size shots rendered (rhalf.sh, out/kojima/shots_preview). Next: make.py (signs, sound, film), step6.py sheets, hear.py, Production note.
## Step 6 (round 2, coordinator's nine notes): crash, hold, start, eleventh, drop, secret, sheet/chief chins, pencil, visor. make.py written, one bug left: w("one",1).
Round 2 written and seen as stills: all nine notes done. visorpic.py makes first.rgba + vwide.rgba (needs wide.png, flat.png: KOJ_WIDE=1 KOJ_FLAT=1 stills of crash:0). If crash frame 0 changes: redo first.png, flat.png, wide.png, visorpic.py. Next: half renders of crash hold pencil friday saturday satnight notice secret start eleventh drop visor; make.py half; step6.py; hear.py; full-size stills; Production note.
## Step 7: signs fixed (4TH FASTEST after KOJIMA, no blinking years, talk/fuel signs under the stamps), film_3..5 and all 90 full stills opened. Fixed after them: hold arms reach the body, no smile in sheet, join camera higher (chin), helmets on the grid in row and no three-spoke star on steering wheels, hands whole in climb/visor. Re-rendering those 8 at half size; then make.py half, full timing, Production note.
## Step 8 DONE: half film rebuilt (56.6 s, -14.3 LUFS, TP -1.2), hear.py ok, sheets opened, /tmp/kojima_sheets/preview.mp4, /tmp/next/Kojima Production.md written. Full render about 90-105 min: JOBS=4 LP_NUM_THREADS=1 bash render.sh; python3 make.py
## Round 3 (coordinator's 7 fixes) written and seen as stills: rewind = 13 steps of dent, low dust; crash camera wider after the hit; board further away and higher; pencil pad and letters up; no oil smear on the old men (kOldLines); rivals k_riv0..5 plain helmets; visor ends at scale 1. Frame 0 of crash unchanged, so visorpic not redone. Full shots deleted. Next: half renders crash rewind flash board pencil talk turns start wander eleventh visor, make.py half, hear.py.
## Round 3 DONE: all 7 fixes in the half film (56.6 s, -14.3 LUFS, TP -1.2), hear.py ok, checks in /tmp/kojima_sheets/r3_full.jpg and film_r3_a..c.jpg. out/kojima/shots is deleted: render.sh makes all 30. Full render: JOBS=4 LP_NUM_THREADS=1 bash render.sh && python3 make.py

2027-01-01: the engine pass from freesound 751867 was NonCommercial: removed; flyby() in make.py now uses 472610. Full render started 23:25 UTC.
2027-01-02, round 1 sent back, fixed: shots 18/19 hands stay at his sides; shot 25 drop falls from under the sill, flat rings; voice line "last": a 45 ms gap and its own s between "cars" and "still" (out/voice/last.wav is edited, mk.py alone gives the old one), words.json moved by 93 ms. Film v2.
