"""Write what 1Social answered into the vault. The only way an episode becomes "9 Published".

python3 tools/post_record.py "Nagata 4" receipt.json [receipt.json ...] [--link youtube=https://...]
python3 tools/post_record.py "Nagata 4" list_posts.json --not-sent youtube    frees a network whose post never reached 1Social

A receipt is the JSON that publish_post or list_posts returned, saved unchanged. An episode is
published only when every approved network succeeded, public, with the approved text and settings.
YouTube and Instagram also need a link: --link adds one that was opened on the channel itself. Anything else is written down as what it is and stays at stage 8.
"""
import datetime, json, pathlib, re, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from post_package import EPISODES, package
from vault_check import frontmatter

HISTORY = "# Publishing record\n\n| When (UTC) | Video | Network | Result | Link or reason | Posted by |\n|---|---|---|---|---|---|\n"
HOSTS = {"youtube": r"(youtube\.com|youtu\.be)", "tiktok": r"tiktok\.com", "instagram": r"instagram\.com"}


def link(value, network):
    """The first link to a post on the network anywhere in the delivery."""
    if isinstance(value, str):
        return value if re.match(rf"https://([\w-]+\.)?{HOSTS[network]}/.*[\w-]{{6}}", value) else ""
    values = value.values() if isinstance(value, dict) else value if isinstance(value, list) else []
    return next((u for u in (link(v, network) for v in values) if u), "")


def broadcasts(receipt):
    return [receipt["broadcast"]] if "broadcast" in receipt else receipt.get("broadcasts", [])


def classify(delivery):
    """posted, waiting, failed or unknown. Whatever is not clearly delivered is never 'posted'."""
    state, url = delivery.get("state"), link(delivery, delivery["platform"])
    if state in ("succeeded", "delivered"):
        # seen 2026-12-27: TikTok succeeds without returning a link. The others must have one
        return ("posted", url) if url or delivery["platform"] == "tiktok" else ("posted, link missing", "")
    if delivery.get("nextRetryAt") or state in ("scheduled", "pending", "queued", "in_progress", "in_flight", "publishing"):
        return "waiting", ""   # it can still go out by itself
    return ("failed", "") if state in ("failed", "cancelled") else ("unknown", "")


def mismatch(broadcast, wanted):
    """What differs between the post that was sent and the one Ernesto approved."""
    found = []
    if [s.get("text") for s in broadcast.get("segments", [])] != [wanted["text"]]:
        found.append("text")
    sent = broadcast.get(wanted["network"])
    if sent is None and wanted["network"] == "tiktok":
        return found   # 1Social does not repeat the TikTok settings in its answer; tools/guard.py checked them on the way out
    if sent is None and wanted["network"] == "youtube":
        sent = {"privacyStatus": "public"}   # seen 2026-12-28: 1Social names the privacy only when it is not its default, public
    sent = sent or {}
    if any(sent.get(k) != v for k, v in wanted["settings"].items()):
        found.append("settings")
    return found


def read(receipts, wanted, key="network"):
    results = {}
    for b in (b for r in receipts for b in broadcasts(r)):
        for d in b.get("deliveries", []):
            n = d.get("platform")
            if n not in wanted:
                continue
            state, url = classify(d)
            wrong = mismatch(b, wanted[n])
            if wrong and state == "posted":
                state = "wrong " + " and ".join(wrong)
            results[n] = {"state": state, "url": url, "post": b.get("id"), "delivery": d.get("id"),
                          "note": d.get("failureMessage") or "", "retry": d.get("nextRetryAt") or "",
                          "when": d.get("settledAt") or b.get("createdAt") or ""}
    return results


def set_field(text, key, value):
    line = f"{key}: {json.dumps(value, ensure_ascii=False)}"
    head, rest = re.match(r"(---\n.*?\n)(---\n.*)", text, re.S).groups()
    new, n = re.subn(rf"^{key}:.*$", lambda m: line, head, flags=re.M)
    return (new if n else head + line + "\n") + rest


def history(path, name, results):
    """One line per video and network in the publishing record, replaced when the answer changes."""
    text = path.read_text(encoding="utf8") if path.is_file() else HISTORY
    for n, r in results.items():
        when = str(r.get("when") or "")[:16].replace("T", " ")
        line = f"| {when} | {name} | {n} | {r['state']} | {r.get('url') or r.get('note') or ''} | 1Social |"
        old = re.search(rf"^\| [^|]*\| {re.escape(name)} \| {n} \|.*\| 1Social \|$", text, re.M)
        text = text.replace(old[0], line) if old else text.rstrip("\n") + "\n" + line + "\n"
    path.write_text(text, encoding="utf8")


def free(folder, network, receipt, now=None):
    """Allows one network again, only when 1Social's own list shows that the post was never made."""
    pub = folder / f"{folder.name} Publishing.md"
    results = frontmatter(pub.read_text(encoding="utf8")).get("results") or {}
    wanted = next(p for p in package(folder)[1]["posts"] if p["network"] == network)
    if results.get(network, {}).get("state") != "sent, no answer yet":
        return "only a post without any answer can be freed"
    sent = datetime.datetime.fromisoformat(results[network]["when"])
    if (now or datetime.datetime.now(datetime.timezone.utc)) - sent < datetime.timedelta(minutes=30):
        return "wait 30 minutes: a late post may still appear"
    if "broadcasts" not in receipt or receipt.get("nextCursor"):
        return "this needs the whole answer of list_posts"
    if any(d.get("platform") == network and [s.get("text") for s in b.get("segments", [])] == [wanted["text"]]
           for b in broadcasts(receipt) for d in b.get("deliveries", [])):
        return "1Social has this post. Record it, never post again"
    del results[network]
    pub.write_text(set_field(pub.read_text(encoding="utf8"), "results", results), encoding="utf8")
    return ""


def record(folder, receipts, today, links=None):
    name = folder.name
    note, pub = folder / f"{name}.md", folder / f"{name} Publishing.md"
    stop, post, _, _ = package(folder)
    stop = [s for s in stop if not s.startswith("1Social already has")]
    if stop:
        sys.exit("NOT RECORDED, the approval no longer matches\n" + "\n".join(f"- {s}" for s in stop))
    wanted = {p["network"]: p for p in post["posts"]}
    old = frontmatter(pub.read_text(encoding="utf8")).get("results") or {}
    results = {**old, **read(receipts, wanted)}
    for n, url in (links or {}).items():
        if results.get(n, {}).get("state") == "posted, link missing" and link(url, n):
            results[n].update(state="posted", url=url)
    pub.write_text(set_field(pub.read_text(encoding="utf8"), "results", results), encoding="utf8")

    history(folder.parent / "Publishing record.md", name, results)

    public = wanted.get("youtube", {}).get("settings", {}).get("privacyStatus", "public") == "public" \
        and wanted.get("tiktok", {}).get("settings", {}).get("privacyLevel", "PUBLIC_TO_EVERYONE") == "PUBLIC_TO_EVERYONE"
    done = public and all(results.get(n, {}).get("state") == "posted" for n in wanted)
    if done:
        text = note.read_text(encoding="utf8")
        first = "youtube" if "youtube" in wanted else next(iter(wanted))
        for k, v in {"stage": "9 Published", "owner": "Publisher", "waiting_on": "Publisher",
                     "next_step": "Note results at 48 hours and 7 days", "published": today,
                     "video_url": results[first]["url"], "updated": today}.items():
            text = set_field(text, k, v)
        note.write_text(text, encoding="utf8")
    return done, results, wanted


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    if "--not-sent" in sys.argv:
        why = free(EPISODES / sys.argv[1], sys.argv[sys.argv.index("--not-sent") + 1], json.loads(pathlib.Path(sys.argv[2]).read_text(encoding="utf8")))
        sys.exit(f"REFUSED: {why}" if why else print("free to post once more"))
    links = dict(a.split("=", 1) for f, a in zip(sys.argv, sys.argv[1:]) if f == "--link")
    files = [a for f, a in zip(sys.argv[1:], sys.argv[2:]) if a != "--link" and f != "--link"]
    done, results, wanted = record(EPISODES / sys.argv[1], [json.loads(pathlib.Path(p).read_text(encoding="utf8")) for p in files],
                                   datetime.date.today().isoformat(), links)
    for n in wanted:
        r = results.get(n, {"state": "no answer yet", "url": "", "note": ""})
        print(f"{n}: {r['state']} {r['url'] or r['note']}")
    print("PUBLISHED" if done else "NOT PUBLISHED, stays at stage 8")
