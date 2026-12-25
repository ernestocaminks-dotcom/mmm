"""Adds this film's characters to a copy of the cartoon-shorts engine. usage: python apply_cast.py <copy>/engine"""
import sys,pathlib
f=pathlib.Path(sys.argv[1])/"src/kit/people_cast.cpp"; b=f.with_suffix(".orig"); t=(b if b.exists() else f).read_text(); b.write_text(t)
mark="// ------------------------------------------------------------------ the cast\n"; assert t.count(mark)==1 and t.count("    return m;\n")==1
t=t.replace(mark,(pathlib.Path(__file__).parent/"cast.inc").read_text()+"\n"+mark)
t=t.replace("    return m;\n",'''    { Cast c; c.name = "smokey"; c.body = {.wt = 55, .wm = 61, .wb = 63, .h = 180, .col = "#26263a"}; c.hair = quiff(); c.hair.col = "#2b2836"; c.hair.dark = "#14121c"; c.hair.hi = "#5d5878"; c.legs = 236; c.outfit = raceJacket; add(c); }
    { Cast c; c.name = "cop"; c.body = {.wt = 66, .wm = 84, .wb = 86, .h = 196, .cr = 0.64, .ch = 0.18, .col = "#d6e52c"}; c.legs = 240; c.outfit = policeVest; c.extra = [](Canvas& k, double y, double p) { darkMoustache(k, y, p); policeCap(k, y, p); }; c.mouthY = 11; c.browTop = -22; add(c); }
    { Cast c; c.name = "prince"; c.body = {.wt = 58, .wm = 72, .wb = 88, .h = 236, .cr = 0.8, .ch = 0.08, .col = "#7a4cc0"}; c.hair = bob(); c.hair.on = false; c.legs = 200; c.outfit = royalRobe; c.extra = [](Canvas& k, double y, double p) { crown(k, y, p); }; add(c); }
    return m;
'''); f.write_text(t); print("cast added")
