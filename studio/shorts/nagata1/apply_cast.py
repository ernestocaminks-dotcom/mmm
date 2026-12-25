"""Puts cast.inc into a copy of the cartoon-shorts engine (which already has engine.patch). Usage: python3 apply_cast.py <engine folder>"""
import sys, pathlib
f = pathlib.Path(sys.argv[1]) / "engine/src/kit/people_cast.cpp"; keep = f.with_suffix(".cpp.before_nagata")
if not keep.exists(): keep.write_text(f.read_text())
s = keep.read_text(); fn, rows = (pathlib.Path(__file__).parent / "cast.inc").read_text().split("//---ROWS---\n")
a = "// ------------------------------------------------------------------ the cast\n"; b = "    return m;\n  }();"
assert s.count(a) == 1 and s.count(b) == 1; f.write_text(s.replace(a, fn + a).replace(b, rows + b)); print("cast added to", f)

g = pathlib.Path(sys.argv[1]) / "engine/src/kit/car_body.cpp"; t = g.read_text(); i = t.index("Tex plateTex("); j = t.index("\n}\n", i)
t = t[:i] + 'Tex plateTex(const std::string&) {\n  return tex(256, 128, [&](Canvas& c) { c.fillStyle("#e4e7f2"); c.fillRect(0, 0, 256, 128); });' + t[j:]; g.write_text(t); print("plates are blank")
