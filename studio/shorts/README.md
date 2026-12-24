# Weekly Shorts (English + Spanish)

**Start with [WORKFLOW.md](WORKFLOW.md)**: the rules every Short follows, and `check.py`, which tests a script and shot list against them.
The engine copy also needs `engine/engine.patch` (`patch -p1` in the copied skill folder).

Picture: the cartoon-shorts skill's engine. Voice: Kokoro (free). Cut, captions, dial, music and effects: `make.py`.

1. `script.json`: per language the spoken lines `[shot, text, pause after, captions]`. Captions: `|` splits, `said>SHOWN`, `*` = yellow.
2. `python src/voice.py shorts/<name>/script.json en out/<name>/en` (same with `es`).
3. Copy the skill's `engine` and `scripts`, add the film's own characters: `python shorts/<name>/apply_cast.py <copy>/engine`.
4. `python shorts/<name>/make.py plan` writes the shot lengths (the longer language wins).
5. Render every shot once into `shorts/<name>/out/<name>/shots/NN_shot.mp4`. On a machine without a graphics card use the engine's `--draft` (no supersampling): it looks the same and is more than twice as fast.
6. `python shorts/<name>/make.py en` and `... es` give `out/<name>/<name>_en.mp4` and `_es.mp4`.

The motorway shots are mirrored in the cut (British traffic keeps left), so lettering in them is drawn mirrored.
Needs: ffmpeg, espeak-ng, onnxruntime, huggingface_hub, faster-whisper, librosa, soundfile.
