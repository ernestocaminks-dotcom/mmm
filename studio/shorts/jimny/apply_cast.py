"""Puts the people and one pose of the Jimny film into a COPY of the engine. Run after ../nagata1/apply_cast.py and before or after cinema.py: python3 apply_cast.py /tmp/eng2"""
import sys, pathlib
E = pathlib.Path(sys.argv[1]) / "engine/src/kit"; H = pathlib.Path(__file__).parent
def once(name, pairs):
    f = E / name; keep = f.with_suffix(".cpp.before_jimny")
    if not keep.exists(): keep.write_text(f.read_text())
    s = keep.read_text()
    for a, b in pairs: assert s.count(a) == 1, (name, a[:60], s.count(a)); s = s.replace(a, b)
    f.write_text(s)
fn, rows = (H / "cast.inc").read_text().split("//---ROWS---\n"); a = "// ------------------------------------------------------------------ the cast\n"; b = "    return m;\n  }();"
once("people_cast.cpp", [(a, fn + a), (b, rows + b)])
c = '    m["drive"] = m["driveL"]; return m;'
once("people_poses.cpp", [(c, '''    // seen from behind, both arms stretched to something in front of him: they lie behind the body
    { Pose p = arms(path({{-40, 20}, {-20, 10}, {40, 0}}), path({{44, 20}, {70, 8}, {110, 0}}), 4, 13); p.far = "LR"; p.legL = legPath({{-18, -6}, {-52, 96}, {-76, 206, 1}, {-56, 210}}); p.legR = legPath({{18, -6}, {30, 100}, {4, 206, 1}, {26, 210}}); m["shove"] = p; }
''' + c)])
print("people and pose added to", E)
