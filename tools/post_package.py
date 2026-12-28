"""Is this episode ready to post? Prints the exact post, or why it must not go out. It never posts.

python3 tools/post_package.py "Nagata 4"            check, then print the post as JSON
python3 tools/post_package.py "Nagata 4" --stamp    print the two fingerprints to show with the approval request

The fingerprints go into the Publishing note only after Ernesto's yes. If the film or one word of
the texts changes afterwards, they no longer match and the post is refused.
"""
import hashlib, json, pathlib, re, subprocess, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import gates
from vault_check import frontmatter

EPISODES = pathlib.Path(__file__).resolve().parent.parent / "vault" / "Episodes"
NETWORKS = {"youtube": 5000, "tiktok": 2200, "instagram": 2200}   # longest text each one takes through 1Social
MAX_BYTES = 200 * 1024 * 1024
MAX_SECONDS = 179
TIKTOK_KEYS = {"privacyLevel", "allowComment", "allowDuet", "allowStitch", "brandOrganic", "brandedContent", "consent"}


def block(text, label):
    """The text under a bold label, up to the next bold label or heading."""
    m = re.search(rf"^\*\*{re.escape(label)}:\*\*[ \t]*(.*?)(?=^\*\*[^*\n]+:\*\*|^#+ |\Z)", text, re.S | re.M)
    return m[1].strip() if m else ""


def sha(data):
    return hashlib.sha256(data).hexdigest()


def probe(film):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                          "stream=width,height:format=duration", "-of", "json", str(film)],
                         capture_output=True, text=True, check=True).stdout
    d = json.loads(out)
    return d["streams"][0]["width"], d["streams"][0]["height"], float(d["format"]["duration"])


def package(folder, with_gates=False):
    name = folder.name
    note = frontmatter((folder / f"{name}.md").read_text(encoding="utf8"))
    raw = (folder / f"{name} Publishing.md").read_text(encoding="utf8")
    pub = frontmatter(raw)
    title, description = block(raw, "Title"), block(raw, "Description")
    results = pub.get("results") or {}
    caption, comment = block(raw, "TikTok and Instagram caption"), block(raw, "Pinned comment")
    networks = pub.get("networks") or []
    tiktok = pub.get("tiktok") or {}
    texts = {"youtube": f"{title}\n\n{description}", "tiktok": block(raw, "TikTok caption") or caption,
             "instagram": block(raw, "Instagram caption") or caption}   # a network's own caption wins over the shared one
    # settings are part of what Ernesto approves, so they are in the fingerprint too
    texts_sha = sha(json.dumps([texts, comment, networks, tiktok, pub.get("youtube_privacy"), str(pub.get("audio_rights_checked"))],
                               sort_keys=True).encode())

    stop = []
    film = pathlib.Path(str(pub.get("final_file") or ""))
    film_sha = ""
    if film.is_file():
        film_sha = sha(film.read_bytes())
        w, h, seconds = probe(film)
        if film.stat().st_size > MAX_BYTES:
            stop.append("the film is over 200 MB")
        if w > h:
            stop.append(f"the film is not vertical ({w}x{h})")
        if seconds > MAX_SECONDS:
            stop.append(f"the film is {seconds:.0f} s, too long")
    else:
        stop.append("final_file is empty or missing")

    if note.get("stage") != "8 Video approval":
        stop.append(f"the stage is '{note.get('stage')}', not '8 Video approval'")
    if note.get("published") or note.get("video_url"):
        stop.append("it is already published")
    stop += [f"{g} is empty" for g in ("script_locked", "quality_pass", "video_approved") if not note.get(g)]
    if not pub.get("audio_rights_checked"):
        stop.append("audio_rights_checked is empty: check the licence of every voice, song and effect first")
    if results and set(networks) <= set(results):   # a second post of the same film is worse than a late one
        stop.append(f"1Social already has an answer for {sorted(results)}: read it again with post_record.py, never post again")
    if film_sha and pub.get("approved_film") != film_sha:
        stop.append("Ernesto has not approved this exact film")
    if pub.get("approved_texts") != texts_sha:
        stop.append("Ernesto has not approved these exact texts and settings")

    if with_gates:
        stop += gates.script_faults(folder) + [f"final: {f}" for f in gates.faults(folder, "final")]

    if not networks or set(networks) - set(NETWORKS):
        stop.append(f"networks must be some of {sorted(NETWORKS)}")
    if not title or "\n" in title or len(title) > 100:
        stop.append("the title must be one line of 100 characters at most")
    for n in set(networks) & set(NETWORKS):
        if not texts[n].strip():
            stop.append(f"no text for {n}")
        elif len(texts[n]) > NETWORKS[n]:
            stop.append(f"the {n} text is over {NETWORKS[n]} characters")
    if "youtube" in networks and pub.get("youtube_privacy") not in ("public", "unlisted", "private"):
        stop.append("youtube_privacy is not set")
    if "tiktok" in networks and set(tiktok) != TIKTOK_KEYS:
        stop.append(f"tiktok needs Ernesto's choice for each of {sorted(TIKTOK_KEYS)}")
    elif "tiktok" in networks and tiktok["consent"] is not True:
        stop.append("Ernesto has not agreed to TikTok's music terms")

    post = {"film": str(film), "sizeBytes": film.stat().st_size if film.is_file() else 0,
            "posts": [{"network": n, "text": texts[n], "idempotencyKey": f"{name}-{n}-{film_sha[:12]}".replace(" ", "-").lower(),
                       "settings": {"youtube": {"privacyStatus": pub.get("youtube_privacy")}, "tiktok": tiktok}.get(n, {})}
                      for n in networks if n in NETWORKS],
            "after": {"pinned_comment": comment}}
    return stop, post, film_sha, texts_sha


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    stop, post, film_sha, texts_sha = package(EPISODES / sys.argv[1], with_gates=True)
    if film_sha:
        from film_check import film_faults   # opens the real file, every frame and every sound sample
        stop += [f"the film: {f}" for f in film_faults(post["film"])]
    if "--stamp" in sys.argv:
        if not film_sha or any(s.startswith("the film: ") for s in stop):
            sys.exit("NO STAMP\n" + "\n".join(f"- {s}" for s in stop))
        print(f"approved_film: {film_sha}\napproved_texts: {texts_sha}")
    elif stop:
        sys.exit("DO NOT POST\n" + "\n".join(f"- {s}" for s in stop))
    else:
        done = frontmatter((EPISODES / sys.argv[1] / f"{sys.argv[1]} Publishing.md").read_text(encoding="utf8")).get("results") or {}
        post["posts"] = [p for p in post["posts"] if p["network"] not in done]   # never offer a network that was already tried
        print(json.dumps(post, indent=1, ensure_ascii=False))
