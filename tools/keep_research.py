"""Runs by itself after every Tavily call in Claude Code (see .claude/settings.json).
Saves the question and the untouched answer, so another agent can audit the finding.
Goes to the project files, not to the repository: it holds other people's text."""
import datetime, json, os, pathlib, re, sys

FOLDER = pathlib.Path(os.environ.get("RESEARCH_FOLDER", "/mnt/project-files/research/tavily"))


def keep(call, folder=FOLDER):
    now = datetime.datetime.now(datetime.timezone.utc)
    args = call.get("tool_input") or {}
    about = args.get("query") or args.get("urls") or "call"
    about = re.sub(r"\W+", "-", " ".join(about) if isinstance(about, list) else str(about)).strip("-")[:50]
    tool = str(call.get("tool_name", "")).rpartition("__")[2]
    path = folder / f"{now:%Y-%m-%d}" / f"{now:%H%M%S%f} {tool} {about}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"saved": now.isoformat(), "tool": call.get("tool_name"), "asked": args,
                                "raw_answer": call.get("tool_response")}, ensure_ascii=False, indent=1), encoding="utf8")
    return path


if __name__ == "__main__":
    call = json.load(sys.stdin)
    try:
        note = f"Raw answer saved: {keep(call)}. Put this path beside the finding."
    except OSError as e:
        note = f"RAW ANSWER NOT SAVED ({e}). Write the query, address, date and the lines used in the research note, marked as copied by hand."
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PostToolUse", "additionalContext": note}}))
