"""Puts the people of the Hoshino film into a COPY of the engine that already holds the Jimny cast: python3 apply_cast.py /tmp/eng_hos"""
import sys, pathlib
f = pathlib.Path(sys.argv[1]) / "engine/src/kit/people_cast.cpp"; H = pathlib.Path(__file__).parent; keep = f.with_suffix(".cpp.before_hoshino")
if not keep.exists(): keep.write_text(f.read_text())
s = keep.read_text(); fn, rows = (H / "cast.inc").read_text().split("//---ROWS---\n"); a = "static const std::map<std::string, Cast>& cast() {"; b = "    return m;\n  }();"
assert s.count(a) == 1 and s.count(b) == 1, (s.count(a), s.count(b)); f.write_text(s.replace(a, fn + a).replace(b, rows + b)); print("ok")
