---
type: team
---
# Factory

How a Short goes from topic to posted with Ernesto only approving. The [[Orchestrator]] runs it; the nine stages do not change.

## What Ernesto does

1. **Script:** approves or asks for changes.
2. **Finished video:** watches it with sound, then approves the post. That one approval covers the film, the texts, the networks and the settings shown with it, and the post goes out.
3. **Pinned comment:** pastes it and pins it in the YouTube app. No connected tool can do this.

Everything else runs without asking, except credits, and anything that would change the channel's direction.

## The daily run

Once a day the Orchestrator:

1. Reads Ernesto's new messages and runs `python3 tools/vault_check.py`.
2. Records public views of every video that reached 48 hours or 7 days, free. Missing Studio numbers stay empty.
3. Moves the current episode one step forward, or finishes the step that is stuck.
4. Starts a new topic only when no episode is in stages 1 to 7 and no approval is waiting.
5. Writes to Ernesto only when something needs a yes, was posted, or is broken. Otherwise it stays silent.

**Limits:** one episode in production at a time, no credits, and never a post without the approval below. If the same step fails on two runs in a row, it stops and says so.

## Posting

1. The Publisher fills the note from the Publishing template. The Quality Controller passes that exact file.
2. The Orchestrator runs `python3 tools/post_package.py "<episode>" --stamp` and sends Ernesto the film, every text, the networks, who can see it, the TikTok choices and TikTok's music sentence. The question says that yes means it is posted.
3. After the yes: put the date in `video_approved`, the two fingerprints in the Publishing note, and Ernesto's words in the feedback note. If the film or a text changed since the question, ask again.
4. Run `python3 tools/post_package.py "<episode>"`. Anything other than a printed post means stop.
5. Look at the channel's page and 1Social's list first, in case Ernesto already posted it.
6. Upload the film to 1Social, run its preview, then publish each network with the printed `idempotencyKey`.
7. Report each network as returned. "Unknown" is not success and is never repeated blindly.
8. Record the link and date, move the episode to stage 9, and send Ernesto the pinned comment to paste.

## What stays outside

- **Pinned comment, caption file and cover on YouTube:** by hand. The captions are already burned into the film.
- **Studio numbers** such as "stayed to watch": a screenshot, or vidIQ at 5 credits a lookup, with a yes.
- **Listening:** Claude cannot hear the film.

## Why not ten a day

YouTube does not pay for mass-produced or template videos ([source](https://support.google.com/youtube/answer/1311392?hl=en)). Each film keeps its own story, research and pictures. The factory removes waiting and hand work, not the checks.
