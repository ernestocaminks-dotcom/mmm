"""Viewer comments and our replies. Nothing here can send: it keeps the log and says whether a reply may go out.

python3 tools/comments.py read instagram answer.json      save the comments a connector returned (instagram or youtube)
python3 tools/comments.py list                            comments that still need something
python3 tools/comments.py draft <key> <kind> "text" [--facts "Nagata 2 F14"]
python3 tools/comments.py skip <key>                      no answer needed
python3 tools/comments.py approve <key> "Ernesto's words" only after a yes to that exact text in chat
python3 tools/comments.py not-sent <key> answer.json      frees an uncertain reply, from a fresh list that does not show it

The log holds what viewers wrote, and the repository is public, so it lives in the project files.
The words are wiped 30 days after they were read; ids and our own replies stay.
"""
import datetime, hashlib, json, os, pathlib, re, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
LOG = pathlib.Path(os.environ.get("COMMENT_LOG", "/mnt/project-files/community/comments.json"))
RULES = pathlib.Path(__file__).resolve().parent.parent / "vault" / "Channel" / "Comment replies.md"
OUR_YOUTUBE = "UCpN1Y1l43-4RZhU4Q2oLmtQ"
KINDS = {"thanks", "opinion", "question", "correction", "request", "criticism", "sensitive", "spam"}
NEVER = {"sensitive", "spam"}       # these get no reply, only a note to Ernesto
AUTO_OK = {"thanks", "opinion"}     # the most that Ernesto can ever switch to automatic here
KEEP_DAYS = 30
MAX_LENGTH = 300
PROMISE = re.compile(r"\b(promise|guarantee|we will|we'll|i will|i'll|will be|going to|gonna|coming soon|next (week|month|video|part)|tomorrow|"
                     r"giveaway|discount|refund|free|send you|dm (me|us)|sponsor)", re.I)


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds")


def age_days(stamp):
    return (datetime.datetime.now(datetime.timezone.utc) - datetime.datetime.fromisoformat(stamp)).total_seconds() / 86400


def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()


def load(path=None):
    path = path or LOG
    return json.loads(path.read_text(encoding="utf8")) if path.is_file() else {}


def save(log, path=None):
    path = path or LOG
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(log, ensure_ascii=False, indent=1), encoding="utf8")
    tmp.replace(path)


def rules(path=None):
    from vault_check import frontmatter
    r = frontmatter((path or RULES).read_text(encoding="utf8"))
    return {"mode": r.get("mode"), "auto_kinds": set(r.get("auto_kinds") or []) & AUTO_OK, "daily_limit": r.get("daily_limit") or 0}


def instagram(answer):
    """(comment, replies) pairs. from is 'you' for our own. A reply without an author is unclear: seen 2026-12-27, it was ours."""
    who = lambda c: "us" if c.get("from") == "you" else "viewer" if c.get("author") else "unclear"
    text = lambda c: c.get("third_party_content") or c.get("text") or ""
    for post in answer["posts"]:
        for c in post["comments"]:
            yield ({"id": c["comment_id"], "post": post["permalink"], "when": c["created_time"], "by": who(c), "text": text(c)},
                   [{"by": who(r), "text": text(r), "id": r["reply_id"], "when": r["created_time"]} for r in c.get("replies") or []])


def youtube(answer):
    """The official commentThreads.list answer, part=snippet,replies."""
    def one(c):
        s = c["snippet"]
        return {"id": c["id"], "when": s["publishedAt"], "text": s.get("textOriginal") or s["textDisplay"],
                "by": "us" if (s.get("authorChannelId") or {}).get("value") == OUR_YOUTUBE else "viewer"}
    for t in answer["items"]:
        top = one(t["snippet"]["topLevelComment"])
        yield {**top, "post": f"https://www.youtube.com/shorts/{t['snippet']['videoId']}"}, [one(c) for c in t.get("replies", {}).get("comments", [])]


READERS = {"instagram": instagram, "youtube": youtube}


def read(log, network, answer):
    """Adds new comments and notices which ones we already answered. Returns the new keys."""
    new = []
    for c, replies in READERS[network](answer):
        if c["by"] == "us":
            continue
        key = f"{network}:{c['id']}"
        if key not in log:
            log[key] = {"network": network, "post": c["post"], "when": c["when"], "read": now(), "text": c["text"], "state": "new"}
            new.append(key)
        entry = log[key]
        ours = [r for r in replies if r["by"] == "us" or (r["by"] == "unclear") or r["text"].strip() == (entry.get("reply") or "\0").strip()]
        if ours and entry["state"] != "sent":     # an unclear author counts as ours: missing a reply beats answering twice
            entry.update(state="sent", reply=ours[0]["text"], reply_id=ours[0]["id"], seen=now())
        known = {e.get("reply_id") for e in log.values()}
        for r in replies:                         # what came after our reply: a viewer's answer, or the proof of our own next one
            under = f"{network}:{r['id']}"
            if r["by"] == "us" or r["id"] in known or under in log or entry["state"] != "sent":
                continue
            mine = next((e for e in log.values() if e.get("under") == key and e["state"] == "sending" and e["reply"].strip() == r["text"].strip()), None)
            if mine:
                mine.update(state="sent", reply_id=r["id"], seen=now())
            else:
                log[under] = {"network": network, "post": c["post"], "when": r.get("when", ""), "read": now(), "text": r["text"], "state": "new",
                              "under": key, "author_unclear": r["by"] == "unclear"}
                new.append(under)
    for entry in log.values():
        if entry.get("text") and age_days(entry["read"]) > KEEP_DAYS:
            entry["text"] = ""
    return new


def text_faults(text, facts=""):
    """What a program can see in a reply. It cannot judge whether a claim is true: that is the reviewer's job."""
    out = []
    if not text.strip() or len(text) > MAX_LENGTH:
        out.append(f"the reply must have 1 to {MAX_LENGTH} characters")
    if re.search(r"https?://|www\.|\b[\w-]+\.(com|net|org|io)\b", text, re.I):
        out.append("it has a link")
    if PROMISE.search(text):
        out.append(f"it sounds like a promise or an offer: '{PROMISE.search(text)[0]}'")
    if re.search(r"\d", text) and not facts:
        out.append("it has a figure but names no fact")
    return out


def draft(log, key, kind, text, facts=""):
    e = log[key]
    if kind not in KINDS:
        return [f"kind must be one of {sorted(KINDS)}"]
    if kind in NEVER:
        return [f"'{kind}' comments get no reply. Skip it and tell Ernesto"]
    if e["state"] not in ("new", "drafted"):
        return [f"this comment is '{e['state']}'"]
    if faults := text_faults(text, facts):
        return faults
    e.update(state="drafted", kind=kind, reply=text, facts=facts)
    e.pop("approved", None)                       # a changed draft needs a new yes
    return []


def approve(log, key, words):
    e = log[key]
    if e["state"] != "drafted" or not words.strip():
        return ["only a drafted reply can be approved, with Ernesto's own words"]
    e.update(approved=sha(e["reply"]), approved_words=words, approved_at=now())
    return []


def reply_fault(log, rule, network, comment_id, text):
    """Why this public reply must not go out, or an empty string."""
    e = log.get(f"{network}:{comment_id}")
    if rule["mode"] not in ("approve", "auto"):
        return "public replies are switched off until Ernesto approves the reply workflow"
    if not e:
        return "this comment is not in the log. Read the comments first"
    if e["state"] != "drafted":
        return f"this comment is '{e['state']}', so a reply could be a second one"
    if e.get("reply") != text:
        return "the text is not the drafted one"
    if any(o is not e and o.get("reply") == text and o["state"] in ("sending", "sent") for o in log.values()):
        return "the same words were already used under another comment, which looks like spam"
    if e.get("approved") == sha(text):
        return ""
    if rule["mode"] != "auto":
        return "Ernesto has not approved this exact reply"
    if e.get("kind") not in rule["auto_kinds"]:
        return f"'{e.get('kind')}' comments are not on the automatic list"
    if e.get("facts") or re.search(r"\d", text) or text_faults(text):
        return "an automatic reply states no facts, figures, links or promises"
    today = sum(1 for o in log.values() if o.get("auto") and age_days(o["sent_at"]) < 1)
    return "" if today < rule["daily_limit"] else "the daily limit of automatic replies is reached"


def mark_sending(log, network, comment_id):
    e = log[f"{network}:{comment_id}"]            # written before the call, so a lost answer can never lead to a second reply
    e.update(state="sending", sent_at=now(), auto="approved" not in e)


def not_sent(log, key, answer):
    e = log[key]
    if e["state"] != "sending":
        return [f"this comment is '{e['state']}', not 'sending'"]
    if age_days(e["sent_at"]) * 1440 < 10:
        return ["wait 10 minutes: a late reply may still appear"]
    found = {f"{e['network']}:{c['id']}": replies for c, replies in READERS[e["network"]](answer)}
    if key not in found:
        return ["the list does not show this comment, so it proves nothing"]
    if any(r["by"] != "viewer" or r["text"].strip() == e["reply"].strip() for r in found[key]):
        return ["the reply is there. Run read, not not-sent"]
    e.update(state="drafted")
    return []


def main(a):
    if not a:
        sys.exit(__doc__)
    log, faults = load(), []
    facts = a[a.index("--facts") + 1] if "--facts" in a else ""
    if a[0] == "read":
        for k in read(log, a[1], json.loads(pathlib.Path(a[2]).read_text(encoding="utf8"))):
            print("new", k, log[k]["post"], "|", log[k]["text"])
    elif a[0] == "list":
        for k, e in log.items():
            if e["state"] in ("new", "drafted", "sending"):
                print(e["state"], k, e["post"], "|", e["text"], "| reply:", e.get("reply", ""), "| author not shown, may be us" if e.get("author_unclear") else "", "| approved" if e.get("approved") else "")
        return
    elif a[0] == "draft":
        faults = draft(log, a[1], a[2], a[3], facts)
    elif a[0] == "skip":
        if log[a[1]]["state"] in ("new", "drafted"):
            log[a[1]]["state"] = "skipped"
        else:
            faults = [f"this comment is '{log[a[1]]['state']}'"]
    elif a[0] == "approve":
        faults = approve(log, a[1], a[2])
    elif a[0] == "not-sent":
        faults = not_sent(log, a[1], json.loads(pathlib.Path(a[2]).read_text(encoding="utf8")))
    else:
        sys.exit(__doc__)
    if faults:
        sys.exit("REFUSED\n" + "\n".join(f"- {f}" for f in faults))
    save(log)
    print("saved")


if __name__ == "__main__":
    main(sys.argv[1:])
