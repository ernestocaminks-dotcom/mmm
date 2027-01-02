"""Checks the vault: links, board, canvas, and that no episode skipped a gate.
usage: python3 tools/vault_check.py [vault folder]      exit code 1 when something is wrong"""
import json, os, pathlib, re, sys
import yaml

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import gates

STAGES = ["1 Topic", "2 Research", "3 Script", "4 Script review", "5 Script lock",
          "6 Production", "7 Quality check", "8 Video approval", "9 Published"]
LABELS = {"confirmed", "corroborated", "disputed", "unverified", "unknown"}
REQUIRED = ["title", "stage", "owner", "waiting_on", "next_step", "rejections", "updated"]
# field that must hold a date once an episode is past the stage
GATES = [("retention_pass", 4), ("accuracy_pass", 4), ("script_locked", 5), ("quality_pass", 7), ("video_approved", 8), ("published", 8), ("video_url", 8)]
WORDS_PER_SECOND = 3.5


def number_words(n):
    """How many words a figure under a million takes when read aloud in full."""
    if n >= 2010 and n < 2100:
        return 1 + number_words(n % 100)  # a year: "twenty thirteen"
    if n >= 1000:
        return number_words(n // 1000) + 1 + (number_words(n % 1000) if n % 1000 else 0)
    if n >= 100:
        return 2 + (1 + number_words(n % 100) if n % 100 else 0)
    return 1 if n <= 20 or n % 10 == 0 else 2


def spoken_words(text):
    """Words as heard: 222 is five words, GT-R is three."""
    total = 0
    for word in text.split():
        core = word.strip(".,?!:;\"'“”").replace(",", "")
        if core.isdigit():
            total += number_words(int(core))
        elif core == "GT-R":
            total += 3
        else:
            total += 1
    return total



def frontmatter(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    return (yaml.safe_load(m[1]) or {}) if m else {}


def table(text, first):
    """Rows of the first table whose header starts with `first`, as dicts."""
    rows = []
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if line.startswith(f"| {first} |"):
            split = lambda l: [c.strip() for c in re.split(r"(?<!\\)\|", l.strip())[1:-1]]
            head = split(line)
            for l in lines[i + 2:]:
                if not l.startswith("|"):
                    break
                rows.append(dict(zip(head, split(l))))
            break
    return rows


def check(vault):
    errors, notes = [], []
    files = [p for p in vault.rglob("*") if p.is_file() and ".obsidian" not in p.parts and ".trash" not in p.parts]
    names = {p.name for p in files} | {p.stem for p in files if p.suffix == ".md"}
    paths = {p.relative_to(vault).as_posix() for p in files}
    md = {p: p.read_text(encoding="utf8") for p in files if p.suffix == ".md"}

    stems = [p.stem for p in md]
    errors += [f"two notes are called '{s}', links to it are ambiguous" for s in {s for s in stems if stems.count(s) > 1}]
    for p, text in md.items():
        try:
            fm = frontmatter(text)
        except yaml.YAMLError as e:
            errors.append(f"{p.name}: broken properties: {str(e).splitlines()[0]}")
            continue
        for target in re.findall(r"\[\[([^\]]+?)\]\]", text):
            target = re.split(r"\\?\||#", target)[0].strip()
            if target and target not in names and target not in paths and target + ".md" not in paths:
                errors.append(f"{p.name}: link to '{target}' leads nowhere")
        if fm.get("type") == "source" and "Templates" not in p.parts:
            errors += [f"{p.name}: source without {k}" for k in ("url", "limits") if not fm.get(k)]

    for p in files:
        if p.suffix == ".base":
            views = (yaml.safe_load(p.read_text()) or {}).get("views", [])
            if not views:
                errors.append(f"{p.name}: no views")
        if p.suffix == ".canvas":
            c = json.loads(p.read_text())
            ids = [x["id"] for x in c["nodes"] + c["edges"]]
            nodes = {n["id"] for n in c["nodes"]}
            if len(ids) != len(set(ids)):
                errors.append(f"{p.name}: repeated id")
            errors += [f"{p.name}: arrow to a missing box" for e in c["edges"] if not {e["fromNode"], e["toNode"]} <= nodes]
            errors += [f"{p.name}: missing file {n['file']}" for n in c["nodes"] if n["type"] == "file" and n["file"] not in paths]

    for p, text in md.items():
        fm = frontmatter(text)
        if fm.get("type") != "episode" or "Templates" in p.parts:
            continue
        name = p.stem
        errors += [f"{name}: '{k}' is empty" for k in REQUIRED if fm.get(k) in (None, "")]
        if fm.get("stage") not in STAGES:
            errors.append(f"{name}: unknown stage '{fm.get('stage')}'")
            continue
        stage = STAGES.index(fm["stage"]) + 1
        if not fm.get("legacy"):
            errors += [f"{name}: is at '{fm['stage']}' but {g} is empty" for g, s in GATES if stage > s and not fm.get(g)]
        elif stage == 9 and not fm.get("video_url"):
            errors.append(f"{name}: published without a video link")
        if fm.get("legacy") or stage < 3:
            continue
        part = lambda kind: md.get(p.parent / f"{name} {kind}.md", "")
        facts = {r["ID"]: r for r in table(part("Research"), "ID")}
        if not facts:
            errors.append(f"{name}: no fact table")
        for i, r in facts.items():
            if r.get("Label") not in LABELS:
                errors.append(f"{name} {i}: label '{r.get('Label')}' is not one of {sorted(LABELS)}")
            if r.get("Label") != "unknown" and not re.search(r"http|\[\[|\bF\d+\b", r.get("Sources", "")):   # a calculation cites its input fact
                errors.append(f"{name} {i}: no source link")
        if stage < 4:
            continue
        script = table(part("Script"), "#")
        if not script:
            errors.append(f"{name}: no script table")
        for r in script:
            ids = re.findall(r"\bF\d+\b", r.get("Facts", ""))
            if not ids and r.get("Facts", "").lower() != "none":
                errors.append(f"{name} line {r['#']}: no fact ID, and not marked 'none'")
            for i in ids:
                if i not in facts:
                    errors.append(f"{name} line {r['#']}: {i} is not in the fact table")
                elif facts[i].get("Label") == "unknown":
                    errors.append(f"{name} line {r['#']}: uses {i}, which is labelled unknown")
        # Nagata 2 was made before the gates existed; every other episode needs them
        if name != "Nagata 2":
            if stage > 5:
                errors += [f"{name}: is past the script lock but {f}" for f in gates.script_faults(p.parent)]
            if stage == 8:
                errors += [f"{name}: waits for Ernesto but final: {f}" for f in gates.faults(p.parent, "final")]
                film = frontmatter(part("Publishing")).get("final_file")
                if not film or not pathlib.Path(str(film)).is_file():
                    notes.append(f"VIDEO FILE NOT CHECKED HERE, {name}: only its recorded fingerprint was compared with the review")
        words = sum(spoken_words(r["Narration"]) for r in script)
        seconds = words / WORDS_PER_SECOND
        notes.append(f"{name}: {words} spoken words, about {seconds:.0f} s")
        if script and not 53 <= seconds <= 72:
            errors.append(f"{name}: about {seconds:.0f} s, outside 55 to 70 s")
    return errors, notes, len(files)


if __name__ == "__main__":
    vault = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent / "vault"
    errors, notes, count = check(vault)
    for n in notes:
        print("::warning::" + n if n.startswith("VIDEO FILE") and os.environ.get("GITHUB_ACTIONS") else f"      {n}")
    for e in errors:
        print("FIX  ", e)
    print(f"{count} files, {len(errors)} problems")
    sys.exit(bool(errors))
