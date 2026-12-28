"""The quality gates. A stage opens only when its independent reviews passed the exact current version.

python3 tools/gates.py "Nagata 4"                 which gates are open, and why a closed one is closed
python3 tools/gates.py "Nagata 4" facts           one gate only, so a reviewer does not see the others
python3 tools/gates.py "Nagata 4" --form editor   print an empty review to fill in (facts, editor or final)

A review is a JSON file in "<episode>/Reviews/<gate> <round>.json". The highest round counts.
Its fingerprint covers what was reviewed, so any later change closes the gate until it is reviewed again.
"""
import hashlib, json, pathlib, re, sys

EPISODES = pathlib.Path(__file__).resolve().parent.parent / "vault" / "Episodes"
REVIEWERS = {"facts": "shorts-researcher", "editor": "shorts-retention-editor", "final": "shorts-quality-controller"}
SCRIPT_GATES = ("facts", "editor")
SCORES = ("hook", "clarity", "escalation", "payoff", "next_one")
FINAL_CHECKS = ("picture", "captions", "audio", "listening", "speech", "sources", "audio_rights", "publishing_package")
MIN_SCORE = 8


def sha(value):
    return hashlib.sha256(value if isinstance(value, bytes) else json.dumps(value, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def rows(folder, kind, first):
    from vault_check import table
    p = folder / f"{folder.name} {kind}.md"
    return table(p.read_text(encoding="utf8"), first) if p.is_file() else []


def script_print(folder):
    """Every column of the script, plus every row of the fact table."""
    return sha([rows(folder, "Script", "#"), rows(folder, "Research", "ID")])


def noted_film(folder):
    """The film's fingerprint as written in the publishing note, for machines that do not have the film (GitHub)."""
    from vault_check import frontmatter
    p = folder / f"{folder.name} Publishing.md"
    return str(frontmatter(p.read_text(encoding="utf8")).get("final_sha") or "") if p.is_file() else ""


def final_print(folder):
    from post_package import package
    _, _, film, texts = package(folder)   # posting itself always needs the real film
    film = film or noted_film(folder)
    return sha([script_print(folder), film, texts]) if film else ""


def latest(folder, gate):
    found = {int(m[1]): p for p in (folder / "Reviews").glob(f"{gate} *.json") if (m := re.fullmatch(rf"{gate} (\d+)", p.stem))}
    return json.loads(found[max(found)].read_text(encoding="utf8")) if found else None


def faults(folder, gate):
    """Why the gate is closed. An empty list means it is open."""
    try:
        r = latest(folder, gate)
    except ValueError as e:
        return [f"the review cannot be read: {e}"]
    if not r:
        return ["no review yet"]
    out = []
    if r.get("reviewer") != REVIEWERS[gate]:
        out.append(f"reviewed by '{r.get('reviewer')}', not by {REVIEWERS[gate]}")
    if r.get("fingerprint") != (final_print(folder) if gate == "final" else script_print(folder)) or not r.get("fingerprint"):
        out.append("something changed after the review, it must be repeated")
    if r.get("verdict") != "PASS":
        out.append(f"the verdict is '{r.get('verdict')}'")
    out += [f"unresolved claim: {c}" for c in r.get("unresolved") or []]
    out += [f"open fault: {c}" for c in r.get("faults") or []]

    lines = r.get("lines") or {}
    for row in rows(folder, "Script", "#"):
        n = row["#"]
        if n not in lines:
            out.append(f"line {n} was not checked")
            continue
        if lines[n].get("verdict") != "TRUE AS WORDED":
            out.append(f"line {n}: '{lines[n].get('verdict')}'")
        if row.get("Facts", "").lower() != "none" and not any(str(u).startswith("http") for u in lines[n].get("opened") or []):
            out.append(f"line {n}: no source was opened")
    if gate == "editor":
        for s in SCORES:
            v = (r.get("scores") or {}).get(s)
            if not isinstance(v, (int, float)) or v < MIN_SCORE:
                out.append(f"{s} scores {v}, below {MIN_SCORE}")
    if gate == "final":
        from post_package import package
        film, noted = package(folder)[2], noted_film(folder)
        if film and noted != film:
            out.append(f"final_sha in the publishing note must be {film}")
        for c in FINAL_CHECKS:
            k = (r.get("checks") or {}).get(c) or {}
            if k.get("verdict") != "PASS" or not str(k.get("evidence") or "").strip():
                out.append(f"{c}: not passed, or no evidence written")
    return out


def script_faults(folder):
    return [f"{g}: {f}" for g in SCRIPT_GATES for f in faults(folder, g)]


def form(folder, gate):
    f = {"gate": gate, "reviewer": REVIEWERS[gate], "date": "", "verdict": "PASS or SEND BACK",
         "fingerprint": final_print(folder) if gate == "final" else script_print(folder),
         "lines": {r["#"]: {"verdict": "TRUE AS WORDED, NEEDS WORDING or NOT SUPPORTED", "opened": [], "note": ""}
                   for r in rows(folder, "Script", "#")},
         "faults": [], "unresolved": []}
    if gate == "editor":
        f["scores"] = dict.fromkeys(SCORES)
    if gate == "final":
        f["checks"] = {c: {"verdict": "PASS or SEND BACK", "evidence": ""} for c in FINAL_CHECKS}
    return f


if __name__ == "__main__":
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    folder = EPISODES / sys.argv[1]
    if "--form" in sys.argv:
        print(json.dumps(form(folder, sys.argv[sys.argv.index("--form") + 1]), indent=1, ensure_ascii=False))
    else:
        closed = False
        for g in [sys.argv[2]] if len(sys.argv) > 2 else REVIEWERS:
            f = faults(folder, g)
            closed |= bool(f)
            print(f"{g}: {'CLOSED' if f else 'open'}" + "".join(f"\n  - {x}" for x in f))
        sys.exit(1 if closed else 0)
