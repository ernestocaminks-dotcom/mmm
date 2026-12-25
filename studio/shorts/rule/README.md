# The rule (horror series)

Stylised 3D folklore horror, 60 to 70 seconds, no narrator. **One creature, one rule from its real legend, one person who gets it wrong.** The rule is on screen in the first four seconds, so the viewer knows more than the hero and shouts at the screen.

**Rules**
- The legend's own rule drives the plot, the scare and the last line. Film 01: El Silbón's whistle is loud when he is far and quiet when he is close.
- The rule must work with sound and without it (film 01: the whistle meter).
- What beats the creature also comes from the legend, and is in the picture from the start (dog asleep on the dashboard, chilli in the truck).
- Order: rule, calm, wrong relief, reveal, chase, transformation, small hero, big payoff, quiet ending that turns on the viewer. The last cut leads into the first picture.
- New creature, country, place, people and kind of rule every time. YouTube does not pay for the same film twice.
- Over 60 seconds: TikTok pays only above one minute. YouTube has no minimum.

**Make it** (needs `pip install bpy scikit-image soundfile librosa pillow scipy`, ffmpeg)
- `bash stills.sh hook:.5,3 reveal:3` test pictures in /tmp/s.jpg. `bash animatic.sh` whole film, small, about 6 minutes; `sheet.py` puts it on one page.
- `bash render.sh` final pictures. `python silbon_post.py` cut, titles, sound, MP4. `SND=1` only sound, `STILL=3,8` only those pictures.

| File | What |
|---|---|
| `sculpt.py` | clay: shapes as distance fields, melted into one mesh, cached in /tmp/rule_clay |
| `cast.py` | El Silbón, Nico, Pulga the dog, the truck, night, grass, palms, fog, dust, fire |
| `silbon.py` | the 18 shots of film 01 |
| `silbon_post.py` | cut, titles, whistle meter, all sound and music |

**Learned:** view transform must be `Standard`, the others turn fire pink. Fog is in the materials, so it costs nothing. No light cones when the lamps point at the lens. Captions between y 350 and 1500, the rest is under YouTube's buttons. Mix with one gain for the whole film: automatic loudness would lift the quiet whistle and kill the idea.

## Learned from the channel's own numbers (2026-12-25, a narrated 41 s Short, 7,241 views in 23 h)
- 80% stayed to watch, 94.6% average viewed, but only 4 subscribers: people enjoyed it and had no reason to come back. So every film ends on about 2 s of the next creature and its rule (`nextone`).
- The biggest loss was seconds 5 to 10, while the scene was being set. So the way to the danger is cut tight (`CUT` in `silbon_post.py`).
- Next film: Kuchisake-onna, the masked woman. "Am I pretty?" Neither yes nor no is safe.
