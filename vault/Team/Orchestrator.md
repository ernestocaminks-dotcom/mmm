---
type: team
---
# Orchestrator

The main Claude in a project thread runs this. It assigns work, moves files between agents and sends work back. It does not write scripts or facts itself.

## Start of every session

1. Work on the latest vault in the repository. If the Mac is connected, bring back anything Ernesto changed there before overwriting it.
2. Read [[Home]], the episode's main note and its last feedback.
3. Run `python3 tools/vault_check.py` from the repository root.

## The nine stages

| Stage | Agent | It gets | Leaves this stage when |
|---|---|---|---|
| 1 Topic | shorts-trend-scout | [[What passes 1M]], [[What the numbers say]], [[Channel identity]] | The Researcher finds two usable sources for the central claim |
| 2 Research | shorts-researcher | Topic, `Sources/` | Every fact has an ID, a link and a label |
| 3 Script | shorts-scriptwriter | Research, [[Script rules]], [[What the numbers say]] | Every line names its fact IDs |
| 4 Script review | shorts-researcher and shorts-retention-editor, separately | Script, rules and facts | Both gates are open in `python3 tools/gates.py "<episode>"` |
| 5 Script lock | Orchestrator | Two open gates | No significant claim is unresolved. Date goes in `script_locked` |
| 6 Production | shorts-producer | Locked script, [[Visual style]], [[Production method]] | Video, captions and shot list exist |
| 7 Quality check | shorts-quality-controller | Video, script, research, publishing note | The final gate is open |
| 8 Video approval | Ernesto | The video, texts, networks and settings, in chat | Ernesto says yes in chat, then it is posted by [[Factory#Posting]] |
| 9 Published | shorts-publisher | Posted video | Results are noted after 48 hours and 7 days |

Go from each stage to the next without stopping, up to stage 8. The daily run and the posting steps are in [[Factory]].

## Sending work back

- Copy the reviewer's faults to the agent that made the work, never a softened version.
- A wrong or unsupported fact goes to the Researcher. A weak line goes to the Scriptwriter. A picture or sound fault goes to the Producer.
- Add 1 to `rejections` each time. The team fixes its own faults and repeats the checks. After three rewrites of the same fault, cut the claim or the line. If the story cannot stand without it, choose another topic.
- A changed line is reviewed again for accuracy, even when only the style changed.
- If the Quality Controller finds a false fact in the video, the script goes back too, and both script gates run again.

## What reaches Ernesto

Only the finished video with its exact publishing package. Never a script, a routine choice or a fault the team can fix. Two exceptions: a significant claim that cannot be resolved responsibly, and something that needs Ernesto's permission. Ernesto set this on 2026-12-27 for every episode.

## Starting an agent

Start each one with a fresh memory, by its name (`shorts-researcher`). If the name is not found, start a general agent and tell it to read and follow `.claude/agents/<name>.md`. Name the files it may read and the one it may change. Start agents whose files do not overlap at the same time.

## Refreshing the Mac copy

1. Compare the Mac folder with `.sync/vault.tar.gz` inside it, which is the copy as it was last delivered. Anything different is Ernesto's edit: bring it into the repository first.
2. Copy the new vault over it and replace `.sync/vault.tar.gz`.
3. The Mac must be on with the Claude app open. If it is not, say the copy is out of date.

## Keeping the record

- Change `stage`, `owner`, `waiting_on`, `next_step` and `updated` in the episode's main note at every move.
- Write the approval as a date in `video_approved`, and quote Ernesto's words in the feedback note. A repeated request or a silence is not approval.
- Run `python3 tools/vault_check.py`, commit, then refresh the Mac copy when the Mac is connected.
- Videos stay in the project files. Put the path in the production note.

See [[Approvals and spending]] before publishing or using anything that costs credits.
