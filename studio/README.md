# Shorts studio

One JSON story in, one 1080x1920 30 fps Short out. No paid services.

```bash
npm install
pip install faster-whisper librosa soundfile
node src/tts.mjs stories/ice-test.json out/ice-test      # voice (Kokoro)
python src/audio.py stories/ice-test.json out/ice-test   # word timing, music, effects, mix
node src/render.mjs stories/ice-test.json out/ice-test 3 # frames + video.mp4
```

Needs Node 22, ffmpeg and Playwright with Chromium. Check single frames with `stills:20,90` in place of `3`.

- `stories/*.json`: cast, spoken lines, and per shot the set, camera, poses and sounds. Shot times come from the words.
- `src/character.js`: characters, poses, faces. `src/scene.js`: sets, light, camera, captions.
