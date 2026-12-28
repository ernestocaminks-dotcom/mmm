"""Runs by itself before certain tools in Claude Code (see .claude/settings.json). Exit code 2 stops the tool.

- Posting through 1Social: only a post that matches a package Ernesto approved, including the uploaded film itself.
- Forced re-posting, and posting through vidIQ: never.
- git commit: not while the vault check fails.
"""
import hashlib, json, pathlib, re, subprocess, sys, urllib.request

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
CHANNELS = {"828cdfce-2279-447d-aa8f-2a7fdb9765b2": "youtube", "e3eb8fd3-d06a-4902-b5fd-19e0f52952a7": "tiktok",
            "46aad694-c9d4-4e83-b1a9-b556908b19a0": "instagram"}


def download_sha(url):
    h = hashlib.sha256()
    # 1Social's storage answers 403 to Python's default name, and a guard that cannot look stops the post
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "shorts-guard/1.0"}), timeout=120) as r:
        while chunk := r.read(1 << 20):
            h.update(chunk)
    return h.hexdigest()


def post_fault(args, episodes, fetch=download_sha):
    """Why this publish_post call must not run, or an empty string."""
    from post_package import package
    networks = [CHANNELS.get(c) for c in args.get("channelIds") or []]
    if len(networks) != 1 or not networks[0]:
        return "send one known channel per call"
    n, reasons = networks[0], []
    for folder in sorted(p for p in episodes.iterdir() if (p / f"{p.name} Publishing.md").is_file()):
        stop, post, film, _ = package(folder, with_gates=True)
        want = next((p for p in post["posts"] if p["network"] == n), None)
        if not want or want["idempotencyKey"] != args.get("idempotencyKey"):
            continue
        if stop:
            return f"{folder.name}: " + "; ".join(stop)
        if [s.get("text") for s in args.get("segments") or []] != [want["text"]]:
            return f"{folder.name}: the text is not the approved one"
        if (args.get(n) or {}) != want["settings"]:
            return f"{folder.name}: the {n} settings are not the approved ones"
        if args.get("scheduledAt") or args.get("cover"):
            return f"{folder.name}: a schedule or cover was not part of the approval"
        urls = args.get("mediaUrls") or []
        if len(urls) != 1 or args.get("media"):
            return f"{folder.name}: send exactly one film, by its upload link"
        if fetch(urls[0]) != film:
            return f"{folder.name}: the uploaded film is not the approved film"
        return ""
    return "no approved package matches this post. Run tools/post_package.py"


def fault(tool, args):
    if tool.endswith("__publish_post"):
        return post_fault(args, HERE.parent / "vault" / "Episodes")
    if tool.endswith("__update_post"):
        return "a post is not changed after the approval"
    if tool.endswith("__retry_delivery") and args.get("force"):
        return "forcing an uncertain post can publish it twice. Ernesto has to look first"
    if tool.endswith(("vidiq_social_post_publish", "vidiq_video_upload")):
        return "posts go out through 1Social only"
    if tool == "Bash" and re.search(r"\bgit\b[^\n;&|]*\bcommit\b", args.get("command") or ""):
        r = subprocess.run([sys.executable, str(HERE / "vault_check.py")], capture_output=True, text=True)
        return "the vault check fails:\n" + r.stdout[-1500:] + r.stderr[-500:] if r.returncode else ""
    return ""


if __name__ == "__main__":
    call = json.load(sys.stdin)
    try:
        why = fault(call.get("tool_name", ""), call.get("tool_input") or {})
    except Exception as e:   # a guard that breaks must stop the post, not wave it through
        why = f"the guard itself failed: {e!r}"
    if why:
        print(f"BLOCKED: {why}", file=sys.stderr)
        sys.exit(2)
