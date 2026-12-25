# How we made an Otto Short

> **Older format.** Car history films follow the vault: `vault/Team/Orchestrator.md` for the procedure and `vault/Channel/` for the rules. "Machine notes" at the end still apply. `check.py` tests the Otto story formula, so do not run it on history scripts.

Built on 24 December 2026 from two videos, read line by line from their full transcripts, with one small frame looked at about every 5 seconds:
**A** = [EVERYONE IS LYING](https://youtu.be/JtFWx0ZAYkw) (Elves Work), **B** = [The No-BS Guide to AI Animations With Claude](https://youtu.be/BmPheKM-Jgc) (Baptiste O'Donovan).
B's two skills are the tools for steps 1 and 7: [reverse-video](https://github.com/kelano86/reverse-video) and [style-short](https://github.com/kelano86/style-short).

## The steps

1. **Study three videos of one channel, not one** (B). Run reverse-video on each. What repeats in all three is the style; the rest is that video's topic. Write the targets down as numbers.
2. **Sort it into two piles** (B). *Keep*: pace, story shape, words a minute, caption timing, a camera that keeps moving, the mix. *Ours*: characters, world, colours, font, music, voice. Nothing from the second pile comes from the other channel. A lookalike channel can lose monetization as a whole, not just one video.
3. **Write the script** (A), then run `python shorts/check.py shorts/<name>`.
   - Hook: one flowing sentence that gives a picture. No year, no date, no pauses in the first 5 seconds.
   - Five acts: absurd action with no explanation → somebody laughs at him → it escalates → **"You see,"** and the secret in about 5 seconds, as a cutaway → the sharpest twist.
   - Never explain the trick early. No moral or summary at the end. The last line is the twist, inside the final 3 seconds, and it runs back into the first word.
   - Facts are real and checked; invented parts are listed in `upload.md`.
4. **Plan the shots** (A).
   - First 5 seconds are one camera move, no hard cut: whole character already doing the thing, snap to the hand or object at about 0.5 s, to the key detail at about 1.2 s, back to the face.
   - Four sizes: tight medium for nearly half the film (head = a third of the frame), extreme close-up on emotional peaks, full body only for physical action, a macro insert of a prop every 6 to 8 seconds.
   - The camera always drifts. Join places with a flight instead of cutting on every line (B's first version failed on that).
   - Two contrasting light colours in every set, and the rim light tints the character's edge.
   - No face is held longer than 1.5 seconds; a small head pop on each beat.
5. **Six stills first** (A). Render six key moments and look at each one: arms, floating hands, framing, blown-out light, a character that looks pasted on. Fix, render the same six again.
6. **Draft with a free voice** (A). Judge pace, camera and cuts before paying for a voice or a full render.
7. **Loop** (B). Render, measure ours and theirs with the same tool, look at the frames side by side, name the single biggest gap, fix only that, log it in `REVISIONS.md`, score it, repeat. Undo a fix that does not move its number.
8. **Final sound.** Voice at natural speed, never sped up. Captions one word at a time, on the word. Music 15 to 20 dB under the voice, master at -14 LUFS.
9. **Ernesto listens before it goes out** (B). Claude measures sound but cannot hear it: B's voice was distorted and Claude still scored it 8.5 out of 10.
10. **After 48 hours, read Studio** (A). Under 70 % stayed to watch: change the hook. The second where the curve drops says which line to cut. Aim for an average of 95 % or more watched.

Where A and B differ: A opens wide, B opens on a mid shot because a wide opening read as weak. We open on a medium-wide: the whole character and the object, both big.

## Our two Shorts against these rules

Measured from the scripts, the shot lists and 50 frames rendered again from the code. The published Supra Short was also checked at one small frame a second. The sound was not checked.

| Rule | Supra (published) | Lawn chair (not finished) |
|---|---|---|
| Hook sentence | Good, one picture, no date | Good, the best of the two |
| Hard cuts in the first 5 s | **3** (0.8, 2.8, 5.0 s) | **2** (2.1, 3.6 s) |
| Cuts a minute (B's reference: 5.5 to 21) | **27.6** | **23.4** |
| First frame | **Very dark** (21 of 100), half of it is dashboard | Bright, face and problem visible |
| Somebody laughs at him | **Nobody** | **Only near the end** |
| "You see," secret | **Missing** | **Missing** |
| Ending | Good twist, then **1.15 s of silence** | Good line, then **1.3 s of silence** |
| Scripted pauses | 4.7 s | 5.5 s |
| Words a minute | 222 | 200 |
| Captions | **Up to 4 words** | **Up to 4 words** |
| Faces | Mostly change in time; held too long in 5 character shots | Held too long in 6 character shots |
| Macro inserts | One prop, the fine, shown twice | One, the fine |
| Heads | Often under a quarter of the frame | Same |
| Light | Two colours in most sets, good | Sky and garden shots are lit evenly |
| Music under the voice | **6 dB** | Was 6 dB, now 16 dB in `make.py` |
| Own look | **Same white bean head as Rick's Clips** | Same |

**Biggest gaps, in order:** no mockery and no secret, so nothing makes people wait; the cut-up opening; the silent tail that kills the replay; Otto still looks like Rick's characters.

## Machine notes

- Engine: the cartoon-shorts C++ engine plus `engine/engine.patch`. Without a graphics card it took about 1.6 s a frame at full quality; style-short's own kit took about 15 s a frame (over 6 hours for one 54 s render), so here we use its method and not its renderer.
- Cloud container: install `clang libegl-dev libopengl-dev zlib1g-dev` and set `EGL_PLATFORM=surfaceless`.
- reverse-video installs from PyPI without `--torch-backend cpu` when download.pytorch.org is blocked. Its models need huggingface.co and us.aws.cdn.hf.co, with `HF_HUB_DISABLE_XET=1`. YouTube video files (googlevideo.com) are blocked here, so reference videos have to be uploaded as MP4.
