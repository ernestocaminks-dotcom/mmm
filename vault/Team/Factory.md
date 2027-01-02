---
type: team
---
# Factory

How a Short goes from topic to posted with Ernesto approving only the finished video. The [[Orchestrator]] runs it; the nine stages do not change.

## What Ernesto does

1. **Finished video:** watches it with sound, then approves it with its texts, networks and settings. That yes posts it.
2. **Pinned comment:** pastes it and pins it in the YouTube app. No connected tool can do this.

The team finds, fixes and rechecks its own faults first. See [[Orchestrator#What reaches Ernesto]].

## Quality gates

| Gate | Who, never the author | Opens when |
|---|---|---|
| facts | Researcher, started fresh | Every line is TRUE AS WORDED and a source was opened for it |
| editor | Script Editor | Its own check of every line passes, and hook, clarity, escalation, payoff and next one score 8 or more |
| final | Quality Controller | Every spoken line, plus picture, captions, audio, speech, sources, audio rights and publishing package pass, each with written evidence |
| approval | Ernesto | The yes matches the exact film, texts, networks and settings |

Each review is a file in the episode's `Reviews` folder with a fingerprint of what was reviewed. Change one word, one fact or the film and the gate closes until the review is repeated.

**Enforced by a program, tested:**
- `gates.py` opens a gate only for a complete review of the exact current version, by the right agent.
- `post_package.py` prints a post only when all four gates are open.
- `post_record.py` marks an episode published only when every approved network reports success.
- GitHub runs the vault check and the tests on every pull request. A closed gate shows as a red check.

**Written, not yet proven in a live session:** `guard.py` runs before every commit and every post, and refuses the ones that do not match. It loads when a session starts, so it can be proven only in a thread started after this is merged. Until then the Orchestrator runs it by hand.

**What GitHub does with the video:** nothing with the file itself. The repository is public and the film is not published, so the film is not there. GitHub only compares the fingerprint written in the note with the one in the review, and shows a warning that says so. The real file is opened by `post_package.py`, which refuses a missing, changed or damaged film, and by the guard, which compares the uploaded file.

**Rests on the agents doing their job:** opening the page they list, judging whether a line is true and a story is good, looking at the frames, and running these programs where the guard is not loaded. Two audio models listen to the film (`tools/listen.py`); they catch a wrong or cut-off word, not taste and not a hole of a quarter of a second, so a person's ears are still better. Nothing blocks a post made by hand.

## No stops between stages

Every Short runs from topic to finished film and posting package without a pause: research, script, fact check, story review, picture, voice, sound, edit and full quality check. Ordinary faults are fixed inside the team. Every gate still has to open, and nothing is posted without Ernesto's yes. The daily run is a safety net that restarts work that stopped, not the pace of the work. Set by Ernesto on 2026-12-28.

## The daily run

Once a day the Orchestrator:

1. Reads Ernesto's new messages and runs `python3 tools/vault_check.py`.
2. Records public views of every video that reached 48 hours or 7 days, free. Missing Studio numbers stay empty.
3. Takes the current episode as far as it goes: every remaining stage, one after another, until the finished film and package are in front of Ernesto. It never stops between stages to ask or report.
4. Starts a new topic only when no episode is in stages 1 to 7 and no approval is waiting, and takes that one straight through too.
5. Writes to Ernesto only when something needs a yes, was posted, or is broken. Otherwise it stays silent.

**Limits:** one episode in production at a time, no credits, and never a post without the approval below. If the same step fails on two runs in a row, it stops and says so.

## Posting

1. The Publisher fills the note from the Publishing template. Defaults for TikTok: public, comments, Duets and Stitches on, promotional off unless the post needs the disclosure.
2. Check the licence of every voice, song and effect on its own page and fill `audio_rights_checked`. Only then may `consent` for TikTok's music terms be true.
3. Write the film's `sha256sum` as `final_sha` in the publishing note, because GitHub checks the gate without having the film. Run `python3 tools/film_check.py "<episode>"`, which decodes the real file to the end, and `tools/listen.py`. The Quality Controller reviews that exact film and package.
4. Run `python3 tools/post_package.py "<episode>" --stamp`. Send Ernesto the film, every text, the networks, who can see it, the TikTok settings and TikTok's music sentence. The question says that yes means it is posted.
5. After the yes: date in `video_approved`, the two fingerprints in the Publishing note, Ernesto's words in the feedback note.
6. Run `python3 tools/post_package.py "<episode>"`. Anything other than a printed post means stop. It leaves out every network that was already tried.
7. Look at the channel's page and 1Social's list, in case Ernesto already posted it.
8. Upload the film, run the preview, then publish one network per call with the printed `idempotencyKey`.
9. Save each answer as a file and run `python3 tools/post_record.py "<episode>" <files>`. Read again with `list_posts` until nothing is waiting. Never post a second time because an answer is late. If no answer came at all, `--not-sent` frees that network only when 1Social's list shows no such post after 30 minutes.
10. When it says PUBLISHED, send Ernesto the links and the pinned comment.

**Found in the test of 27 December 2026:**
- The private YouTube post was held back because 1Social's shared daily upload allowance was used up. It retries by itself after midnight Pacific time, so a YouTube post can land hours after the yes.
- It went out by itself on 28 December at 08:56 UTC, about 14 hours late, private, once, with its link and the exact text. Checked: YouTube refuses the page to strangers.
- 1Social's answer names YouTube's privacy only when it is not public. Open the link from outside the account to confirm that a public post is public.
- TikTok reported success for a private post but returned no link and did not repeat the settings.
- Instagram has no private option, so its first real post is its first full test.

## Comments

Rules and who approves: [[Comment replies]]. Every post and its result: [[Publishing record]].

1. In the daily run, read Instagram with `list_post_comments`, save the answer as a file and run `python3 tools/comments.py read instagram <file>`. YouTube the same way once its read-only key exists. TikTok is read by hand until a connection is chosen.
2. Start `shorts-community`. A second agent, `shorts-researcher`, checks every draft that names a fact.
3. Show Ernesto the drafts beside the comments, in one message, only when there are any.
4. After a yes: `approve` with Ernesto's words, then send one reply per call. The guard writes the attempt down before it goes.
5. Read the comments again. The reply showing under the comment is the only proof that it went out. An uncertain reply is never sent again until `not-sent` accepts a fresh list.

## What stays outside

- **Pinned comment, caption file and cover on YouTube:** by hand. The captions are already burned into the film.
- **Studio numbers** such as "stayed to watch": a screenshot, or vidIQ at 5 credits a lookup, with a yes.
- **Listening:** Claude cannot hear the film itself. `tools/listen.py` has two free audio models do it, on a machine with 15 GB of memory. The older take with a known fault and a clip with its end cut off are played too, to prove the listener notices.

## Why not ten a day

YouTube does not pay for mass-produced or template videos ([source](https://support.google.com/youtube/answer/1311392?hl=en)). Each film keeps its own story, research and pictures. The factory removes waiting and hand work, not the checks.
