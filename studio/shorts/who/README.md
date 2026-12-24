# Who started this?

Our own format. Every film opens on a huge, absurd disaster, then rewinds one step at a time, one suspect at a time, to a tiny cause. The last picture leads back into the first. No narrator.

**Rules**
- First frame: the disaster is already happening. The question is on screen before second 4.
- Each step shows the *cause* of the step before. One suspect each, named in yellow: "THE CRANE?"
- The cause is the smallest thing in the film, and it belongs to somebody who was in the picture all along.
- It ends on "whose fault is it?" and the culprit doing it again.
- New place, new people and new kind of disaster every time. Never a second giant thing rolling down a hill.
- Hide the culprit in an earlier scene (film 01: the groom is eating outside the shop when the crane hits the sign).

**Look:** bowling-pin people, vinyl toy surfaces, hard sun, saturated toy town. Real 3D, path traced in Blender. Nothing from the Otto engine.

**Make it**
- `pip install bpy` in a Python 3.13 environment (no graphics card needed).
- `python film01.py still wedding 0.6,2.3` for test pictures in /tmp/who.
- `SPP=6 ./render.sh` for all frames: resumable, 8 to 12 s a frame on 4 cores, 24 pictures a second.
- Another film: `FILM=film02 SPP=6 ./render.sh sky dinner seesaw sneeze shutter lastshake again`. Quick motion check: add `OUT=/tmp/an NOBLUR=1 PCT=18 SPP=4 STEP=3` (about a minute for a whole film).
- `python post.py <frames folder>` (film 02: `post02.py`) cuts, rewinds, titles, sound and music, writes the MP4. `SND=1` makes only the sound, `STILL=3,8` only those pictures.

| File | What |
|---|---|
| `kit.py` | people, animals, donut, town, light, camera |
| `film01.py` | the eight shots of film 01 |
| `film02.py` | the seven shots of film 02: elephant, circus, restaurant, kitchen |
| `edit.py` | shared: timeline, rewinds, titles, sound effects, chase band, final mix |
| `post.py`, `post02.py` | cuts and sounds of each film |
| `upload_01.md`, `upload_02.md` | texts for each network |
