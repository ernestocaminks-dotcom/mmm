# Jimny production notes
- Engine: use /tmp/eng2 (fresh skill copy + engine.patch + nagata1 apply_cast/cinema + jimny/apply_cast). Stills: /tmp/st.sh jimny.cpp shot:sec,...
- Done and looked at: ditch 1-5, home 6-12, fuji 13-18 (toy hand exit and lamp beam just changed, look again).
- Written, not yet compiled: part_deal.inc (19-22, 26-28). To write: part_end.inc (23, 24, 25, 29, 30), jimny_timing.txt, contact sheets, sound search, render estimate.
- Frame starts: push0 land27 rope56 dig77 lurch105 pat158 badly255 boss296 loss341 still388 count462 two530 toy565 tail635 spring672 lamp731 crawl767 cicada801 buy836 one889 him1005 month1069 why1092 snow1145 jimny1219 pour1274 topple1365 line1467 gate1537 last1658 end1704
- 02:37 all 30 shots written, jimny_timing.txt written; camera uses glide() (engine cameraPath jumps). Next: start/middle/end sheets in /tmp/jimny_sheets, fixes, sound search, estimate.
- faults of first sheets fixed (rope/hand out of caption band etc.). Next: timing test, sound search, final sheets, report.
- SOUND FOUND: "two-stroke Trabant engine 01.wav" by blukotek, CC0, https://freesound.org/people/blukotek/sounds/412819/ (two-cylinder two-stroke car). Timing: push 95 s for 27 frames, month 243 s for 23 frames.
- 6 final start/middle/end sheets in /tmp/jimny_sheets, all opened. Stills phase finished. st.sh, sheets.sh, sme.txt are the helper scripts. Open: make.py (stamps, captions, sound), full render, Jimny Production.md.

## Round 2 (coordinator fixes) started; list: push/land restage, white hill, lamp suit, buy two-shot, him hand, one ending, badly, snow expo, still window, mud. Then voice takes, make.py, preview, Production.md
Round 2: picture fixes 1-9 done (cast helper_back, timing.py). Next: make.py, half preview
render.sh = all shots in parallel (--half for drafts); make.py [sound|cards|half|film]; half render started
- Round 2 done: 30 half-size shots, out/preview.mp4 (copy /tmp/jimny_sheets/preview.mp4) looked at as contact sheets. Mix -14.2 LUFS, -1.5 dBTP. Production.md in the vault. voice/takes2.py = third pass (It's, A month, Reworked).
- Full film: apply_cast.py must have run on the engine (/tmp/eng2 has it). ./render.sh ; python3 make.py ; python3 hear.py
- Round 3: ditch opening and gate restaged (part_ditch.inc, part_end.inc only); sheet fix3.jpg
- Round 4: pat (part_home.inc) with Ono himself instead of the giant hand; spring (part_fuji.inc, suzuki_bath in cast.inc) lower, matt skin, foam ring. Both rendered full size, film rebuilt; sheet fix4.jpg. Old files: /tmp/jimny_old/r4
- Round 5 (final check faults 1-8): all source edits and the voice splice (voice/takes3.py) done, stills looked at; next: full renders tail still toy why one jimny pour topple line, make.py, hear.py, sheets fix5_*
- R5: sound re-mixed with the new The; renders done: tail why toy still jimny; running one pour topple line
- R5: all nine shots rendered, film built; now sheets fix5_*
- Round 5 done: nine shots rendered, film and sound rebuilt, sheets fix5_* opened, no fault found. Old files: /tmp/jimny_old/r5
- Round 6: oneShot() only: one unbroken path for car and hand, third toy lower, first car in view from frame 1; sheets fix6_1/2 (every frame). Old files: /tmp/jimny_old/r6
