"""Checks a Short's script and shot list against WORKFLOW.md before anything is rendered.
usage: python shorts/check.py shorts/<name> [language]      exit code 1 when a rule is broken"""
import json, pathlib, re, sys

folder = pathlib.Path(sys.argv[1])
lang = sys.argv[2] if len(sys.argv) > 2 else "en"
lines = json.loads((folder / "script.json").read_text())[lang]["lines"]
timing = next(folder.glob("*_timing.txt"))
shots = [(p[0], float(p[1])) for p in (l.split() for l in timing.read_text().splitlines()) if len(p) > 1]

total = sum(s for _, s in shots)
text = " ".join(l[1] for l in lines)
wpm = len(text.split()) / total * 60
cuts, t = [], 0
for _, seconds in shots[:-1]:
    t += seconds
    cuts.append(t)
early = [round(c, 1) for c in cuts if c < 5]
per_minute = len(cuts) / total * 60
captions = [c.replace("*", "").split(">")[-1].split() for l in lines for c in l[3].split("|")]   # "said>SHOWN": count what is shown
longest = max(captions, key=len)
hook = lines[0][1]
you_see = text.lower().find("you see")
silence = sum(l[2] for l in lines[:-1])

rules = [
    ("Hook has no year or date", not re.search(r"\b(1[5-9]|20)\d\d\b|\b(January|February|March|April|May|June|July|August|September|October|November|December) \d", hook), hook),
    ("Hook has no comma pause", "," not in hook.rstrip(","), hook),
    ("No hard cut in the first 5 s", not early, f"cuts at {early}" if early else "none"),
    ("12 to 22 cuts a minute", 12 <= per_minute <= 22, f"{per_minute:.1f}"),
    ("200 to 225 words a minute over the whole film", 200 <= round(wpm) <= 225, f"{wpm:.0f}"),
    ("Scripted pauses under 2 s in total", silence < 2, f"{silence:.1f} s"),
    ("'You see' at 55 to 85 % of the script", 0.55 <= you_see / len(text) <= 0.85, f"at {you_see / len(text):.0%}" if you_see >= 0 else "missing"),
    ("Captions one or two words", len(longest) <= 2, f"longest: {' '.join(longest)}"),
    ("No silence after the last word", lines[-1][2] <= 0.1, f"{lines[-1][2]} s"),
]
print(f"{folder.name} ({lang}): {total:.1f} s, {len(shots)} shots")
for name, ok, found in rules:
    print(f"  {'ok  ' if ok else 'FIX '} {name}: {found}")
sys.exit(not all(ok for _, ok, _ in rules))
