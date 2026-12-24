"""Cuts, rewinds, titles and sound of film 01.  python post.py [frames folder] [out.mp4]"""
from edit import *
av = sys.argv; OUT = av[2] if len(av) > 2 else str(VO / "who_started_this_01.mp4")
start(av[1] if len(av) > 1 else "/home/user/bl/fr", dict(hill=1.4, crash=2.7, wedding=3.35, sign=2.55, cabin=2.5, peck=2.75, culprit=4.4, again=3.9))
play("hill", 4); play("crash", hold=5); CAP.append((SEG["crash"] + 1.25, len(P) / FPS, "WHO STARTED|*THIS?*", 1430, 128)); rew([("hill", 4, N["hill"]), ("crash", 0, N["crash"])], 20, 0, 9)
prev = 9
for s, nxt, cap, at, y, z in (("wedding", 15, "*THE DONUT?*", 2.45, 1330, 150), ("sign", 18, "*THE CRANE?*", 1.35, 330, 150), ("cabin", 22, "*THE PIGEON?*", 1.35, 1500, 140), ("peck", 27, "*THE DOG?*", 1.95, 1470, 150)):
    play(s, hold=4); CAP.append((SEG[s] + at, len(P) / FPS, cap, y, z)); rew([(s, 0, N[s])], 15, prev, nxt); prev = nxt
play("culprit"); CAP.append((SEG["culprit"] + 3.42, len(P) / FPS, "*THE GROOM.*", 1420, 155))
FF = len(P) / FPS
for s, a, b, sp in (("peck", 40, 50, 1.7), ("cabin", 20, 32, 2), ("sign", 24, 48, 3.4), ("wedding", 50, 70, 2.8), ("hill", 14, 33, 3), ("crash", 6, 40, 4)): play(s, a, b, 0, sp)
FFE = len(P) / FPS; play("again"); CAP.append((SEG["again"] + 1.95, len(P) / FPS, "SO... WHOSE|*FAULT* IS IT?", 300, 128))
def sound(x):
    at = lambda k, u: SEG[k] + u; put, p, m = x.put, x.p, True
    br, br2 = scream(1.25, 760, 900, FA, .045, 1), scream(1.5, 980, 520, FA, .06, 2); c1, c2 = scream(.9, 300, 420, OO, .03, 3), scream(1.1, 420, 520, MA, .05, 4); cr = [scream(1.1, 620, 760, FA, .05, 5), scream(1.2, 340, 460, MA, .04, 6), scream(1., 820, 700, FA, .07, 7), scream(1.2, 260, 380, MA, .05, 8), scream(.9, 540, 640, MA, .05, 9)]
    w_ = tt(1.0); mm_ = nm(bp(sum(np.sin(2 * np.pi * h * np.cumsum(150 + 35 * np.sin(np.pi * w_ / 1.0)) / SR) / h for h in range(1, 7)), 90, 650) * np.sin(np.pi * w_) ** .7)
    # hill + crash
    p("hill", 0, "roll", 1.75, .9); put(.05, br, .5); p("hill", .12, "horn", .5, .16); p("hill", .15, "clang", .8, .35); p("hill", .55, "clang", .8, .4); p("hill", .5, "whoosh", .9, .4); put(.35, c2, .22)
    p("crash", .34, "crash", 2.2, 1.35); p("crash", .34, "boom", 1.2, 1.1); p("crash", .34, "clang", 1., .3); put(at("crash", .75), br, .55); put(at("crash", 1.7), br2, .3)
    for i in range(22): p("crash", .7 + .085 * i + RN.uniform(0, .04), "coin", .25, .13)
    p("crash", 1.25, "timp", .8, .7); put(0, band(at("crash", .34), 160), .34, m); put(at("crash", 1.25), band(1.5, 160, 0, 6), .26, m)
    # wedding
    w = SEG["wedding"]; put(w, band(2.0, 140, 12, 0) * .8, .16, m)
    for i in range(5): p("wedding", .1 + .42 * i, "chime", .5, .10)
    p("wedding", .55, "shutter" if False else "click", .15, .6); p("wedding", 1.0, "roll", 2.3, .8); p("wedding", 1.0, "riser", 1.05, .3)
    for i, c in enumerate(cr): put(w + 1.45 + .06 * i, c, .24)
    p("wedding", 2.05, "strike", .8, .7); p("wedding", 2.05, "boom", .7, .7); p("wedding", 2.4, "strike", .9, 1.1); put(w + 2.15, br, .45); p("wedding", 2.45, "timp", .8, .8); put(w + 2.05, band(1.45, 160, 0, 2), .3, m)
    # sign
    g = SEG["sign"]; put(g, band(1.1, 132, 0, 0), .24, m); p("sign", 0, "groan", 1.1, .28); p("sign", .3, "whoosh", .95, .5); p("sign", 1.15, "clang", 1.2, .8); p("sign", 1.15, "boom", .7, .9); p("sign", 1.3, "timp", .8, .6); put(g + 1.3, c1, .25); p("sign", 1.93, "boom", .8, 1.1); p("sign", 1.93, "roll", .8, .9); put(g + 1.3, band(1.35, 160, 0, 4), .3, m)
    # cabin
    c = SEG["cabin"]; put(c, band(.92, 118, 5, 3), .20, m); put(c + .3, mm_, .3); p("cabin", .55, "flap", .4, .5); p("cabin", .93, "stamp", .25, .9); p("cabin", .95, "squawk", .22, .5); p("cabin", 1.25, "squawk", .16, .35); p("cabin", 1.7, "squawk", .2, .35); p("cabin", 1.0, "flap", 1.6, .7); put(c + 1.05, c2, .4); p("cabin", 1.02, "clang", .5, .3); p("cabin", 1.35, "timp", .8, .7); p("cabin", 1.1, "groan", 1.2, .3); put(c + 1.0, band(1.6, 160, 0, 1), .3, m)
    # peck
    k = SEG["peck"]; put(k, band(1.6, 118, 7, 0), .15, m)
    for u in (.08, .32, .56, .8, 1.04): p("peck", u, "pop", .08, .16)
    p("peck", .2, "coo", .35, .3); p("peck", .8, "coo", .3, .25)
    for u in (1.0, 1.12, 1.24, 1.36, 1.48): p("peck", u, "stamp", .1, .14)
    for u in (1.72, 1.98, 2.3, 2.55): p("peck", u, "bark", .19, .75)
    p("peck", 1.78, "squawk", .2, .4); p("peck", 1.76, "flap", .9, .7); p("peck", 1.95, "timp", .8, .7); put(k + 1.75, band(1.15, 160, 0, 5), .28, m)
    # culprit: silence, one sprinkle
    p("culprit", 0, "whoosh", .8, .12); u0 = .85
    for u, g_ in ((u0, .9), (u0 + .5, .5), (u0 + .72, .3)): p("culprit", u, "tink", .5, g_)
    p("culprit", 1.45, "whoosh", .7, .3); p("culprit", 2.0, "chew", 1.3, .45); put(SEG["culprit"] + 2.3, mm_, .32); p("culprit", 1.5, "riser", 1.9, .22); p("culprit", 3.38, "timp", 1.2, 1.2); p("culprit", 3.38, "boom", .8, .6); p("culprit", 3.45, "chime", .8, .2)
    # recap
    put(FF, band(FFE - FF, 200, 2, 2), .42, m)
    for i, (z, nme, d) in enumerate((("peck", "bark", .2), ("cabin", "squawk", .2), ("sign", "clang", .5), ("wedding", "strike", .6), ("hill", "roll", .4), ("crash", "crash", 1.2))): put(FF + (FFE - FF) * (0, .16, .32, .5, .68, .84)[i], fx(nme, d), (.7, .5, .7, .9, .7, 1.1)[i])
    # again
    a = SEG["again"]
    for i in range(7): p("again", .15 + .23 * i, "coin", .2, .05)
    put(a + .1, br2, .07); p("again", 0, "siren", 1.9, .07); p("again", 0, "wind", 1.9, .10); p("again", .8, "whoosh", .3, .15); p("again", 1.38, "pop", .08, .2); p("again", 1.95, "womp", 1.5, .42); p("again", 2.98, "bite", .3, .9); p("again", 3.2, "chew", .7, .35); p("again", 3.12, "tink", .4, .25); p("again", 3.2, "riser", .7, .5)
if __name__ == "__main__": finish(sound, OUT)
