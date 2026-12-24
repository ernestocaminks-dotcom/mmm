"""Cuts, rewinds, titles and sound of film 05 (the sweet in the cinema).  python post05.py [frames folder] [out.mp4]"""
from edit import *
from post04 import march, pop, boing, brass, hz, note, squeak, clank, toot, add_
av = sys.argv; OUT = av[2] if len(av) > 2 else str(VO / "who_started_this_05.mp4")
for l in (P, REW, CAP): l.clear()
SEG.clear(); N.clear()
start(av[1] if len(av) > 1 else "/home/user/bl/fr5", dict(flood=3.0, lobby=2.75, shh=2.35, blame=2.6, candy=3.9, again=3.3))
play("flood", 0); CAP.append((1.25, now(), "WHO STARTED|*THIS?*", 1560, 128)); rew([("flood", 0, N["flood"])], 18, 0, 6); prev = 6
for s, nxt, cap, at, y, z in (("lobby", 9, "*THE SELLER?*", 1.72, 1600, 138), ("shh", 12, "*THE AUDIENCE?*", .95, 1660, 106), ("blame", 15, "*THE MAN?*", 1.62, 1640, 150)):
    play(s, hold=3); CAP.append((SEG[s] + at, now(), cap, y, z)); rew([(s, 0, N[s])], 14, prev, nxt); prev = nxt
play("candy"); CAP.append((SEG["candy"] + 3.02, now(), "*THE GRANNY.*", 1640, 140)); FF = now()
for s, a, b, sp in (("shh", 12, 40, 3), ("lobby", 8, 62, 5), ("flood", 0, 28, 2.6)): play(s, a, b, 0, sp)
FFE = now(); play("again"); CAP.append((SEG["again"] + 2.12, now(), "SO... WHOSE|*FAULT* IS IT?", 1600, 120))
def crinkle(d, seed=0, dens=95):
    """cellophane right next to the ear: hundreds of tiny sharp cracks"""
    r = np.random.default_rng(seed); y = np.zeros(int((d + .1) * SR)); n = int(dens * d)
    for a in np.sort(r.beta(1.2, 1.5, n)) * d: w = r.uniform(.002, .012); q = nm(bp(nz(.02), r.uniform(1600, 4200), r.uniform(7000, 16000))) * np.exp(-tt(.02) / w * 2.2); add_(y, a, q, r.uniform(.15, 1) ** 1.6)
    return nm(y + .10 * bp(nz(d + .1)[:len(y)], 3000, 12000) * np.interp(np.arange(len(y)), [0, .2 * len(y), .7 * len(y), len(y)], [0, 1, .6, 0]))
def hush(d, seed=0): x = tt(d); return nm((bp(nz(d), 1900, 8500) + .55 * bp(nz(d), 2600, 3900)) * np.minimum(1, x * 14) * np.minimum(1, (d - x) * 7) * (1 + .15 * np.sin(2 * np.pi * 5 * x + seed)))
def popping(d, n, seed=0, ramp=1.5):
    r = np.random.default_rng(seed); y = np.zeros(int((d + .2) * SR)); x = tt(.07)
    for a in d * r.uniform(0, 1, n) ** (1 / ramp): f = r.uniform(420, 1300); add_(y, a, nm(np.sin(2 * np.pi * f * (1 + 1.2 * np.exp(-x * 90)) * x) * np.exp(-x * r.uniform(50, 95)) + .5 * bp(nz(.07), 1200, 8000) * np.exp(-x * 160)), r.uniform(.25, 1))
    return np.tanh(y)
def pouring(d): x = tt(d); return nm(bp(nz(d), 500, 5200) * (.7 + .3 * np.abs(bp(nz(d), 8, 60))) * np.minimum(1, x * 9) * np.minimum(1, (d - x) * 4) + .6 * bp(nz(d), 60, 260) * np.minimum(1, x * 9) * np.minimum(1, (d - x) * 4))
def projector(d): x = tt(d); return nm(bp(nz(d), 900, 4200) * np.exp(-(x * 24 % 1) * 9))
def piano(ms, bt=.2):
    y = np.zeros(int((len(ms) * bt + 1) * SR))
    for i, m in enumerate(ms):
        if m: x = tt(.9); add_(y, i * bt, sum(np.sin(2 * np.pi * hz(m) * k * (1 + .0004 * k * k) * x) * np.exp(-x * (3 + 1.6 * k)) / k for k in range(1, 7)) * np.minimum(1, x * 400), .5)
    return nm(y)
def tense(d): x = tt(d); return nm(sum(np.sin(2 * np.pi * f * x * (1 + .002 * np.sin(2 * np.pi * 6 * x))) + .4 * np.sin(4 * np.pi * f * x) for f in (220, 233.1, 311.1)) * (.6 + .4 * np.sin(2 * np.pi * 9 * x)) * np.minimum(1, x * 1.2) * np.minimum(1, (d - x) * 12))
def sound(x):
    put, p, m = x.put, x.p, True
    man, wom, sel = scream(1.2, 380, 620, FA, .06, 101), scream(1.3, 760, 930, FA, .05, 102), scream(1.1, 300, 430, OO, .05, 103); crowd = nm(sum(scream(1.5, f, f * 1.2, FA, .05, 110 + i) for i, f in enumerate((260, 420, 620)))); gasp = nm(sum(inhale(.35, f, f * 1.4) for f in (180, 260, 330)))
    # flood
    put(0, pouring(2.3), .75); p("flood", 0, "boom", .9, 1.0); put(0, popping(2.3, 110, 1, .8), .5); put(0, crowd, .5); put(0, man, .45); put(.7, scream(1.2, 420, 660, FA, .08, 104), .4); put(.0, band(2.9, 176, 5, 0), .34, m); p("flood", 1.25, "timp", 1., .8); [put(1.5 + i * .19, nm(bp(nz(.09), 350, 1900)) * np.sin(np.pi * tt(.09) / .09) ** 2, .22) for i in range(7)]; put(2.38, squeak(.09, 1700, 2200), .2)
    # lobby
    l = SEG["lobby"]; put(l, circus(.62), .30, m); put(l, popping(.6, 7, 2, 1), .35); p("lobby", .30, "stamp", .12, .9); put(l + .22, man[:int(.40 * SR)], .55); [put(l + .34 + .07 * i, nm(bp(nz(.05), 200, 1500)) * np.exp(-tt(.05) * 60), .4) for i in range(4)]; p("lobby", .62, "stamp", .14, 1.1); put(l + .66, clank(5, .9), .9); put(l + .72, toot(((46, 1), (52, 1), (58, 2)), .07), .3); put(l + .80, sel[:int(.6 * SR)], .4); put(l + .95, scream(.55, 420, 700, FA, .06, 105), .4); p("lobby", .85, "riser", .78, .5); put(l + .7, popping(.95, 60, 3, 2.4), .75); put(l + .7, squeak(.9, 300, 1100), .18); put(l + 1.62, pop(), 1.2); put(l + 1.62, popping(1.1, 100, 4, .7), .7); put(l + 1.65, pouring(1.1), .6); p("lobby", 1.72, "timp", .9, .8); put(l + 1.7, band(1.05, 176, 5, 1), .28, m)
    # shh
    q = SEG["shh"]; put(q, projector(.6), .10); put(q + .12, gasp, .55); put(q + .14, inhale(.44, 200, 420), .6); put(q + .58, hush(1.12, 1), 1.25); put(q + .60, hush(1.06, 2) * (1 + .4 * np.sin(2 * np.pi * 17 * tt(1.06))), .45); p("shh", .58, "boom", .9, .9); p("shh", .58, "wind", 1.1, .7); put(q + .66, man[:int(1.0 * SR)], .30); put(q + .84, fx("pop", .1), .7); put(q + .86, slide(.55, 700, 1900), .2); p("shh", .95, "timp", .8, .6); put(q + 1.72, scream(.6, 460, 760, FA, .07, 106), .55); [put(q + 1.74 + .06 * i, nm(bp(nz(.05), 200, 1500)) * np.exp(-tt(.05) * 60), .4) for i in range(7)]; put(q + 2.05, piano((60, 59, 58), .1), .25)
    # blame: we only hear it
    b = SEG["blame"]; put(b, projector(2.6), .12); put(b, piano((64, 0, 67, 0)), .28); put(b + .12, crinkle(.40, 3, 150), 1.1); put(b + .55, fx("whoosh", .2), .35); put(b + .60, nm(brass(46, .5)), .35); put(b + .7, tense(1.0), .16, m); put(b + 1.20, slide(.16, 700, 1300), .3); put(b + 1.34, note(86, .5, 9), .3); [put(b + 1.40 + .09 * i, note(79 - 2 * i, .1, 40), .16) for i in range(5)]; put(b + 1.62, nm((sum(np.sin(2 * np.pi * 150 * k * tt(.18)) / k for k in range(1, 6))) * np.sin(np.pi * tt(.18) / .18)), .28); p("blame", 1.62, "timp", .9, .8)
    # the sweet
    c = SEG["candy"]; put(c, projector(2.6), .10); put(c, piano((60, 0, 64, 0, 67)), .22); put(c + .15, nm(bp(nz(.2), 800, 4000)) * np.sin(np.pi * tt(.2) / .2), .12); put(c + .55, squeak(.07, 1500, 1900), .14)
    for i, (u, g, d) in enumerate(((1.12, .75, .26), (1.62, 1.0, .32), (2.10, 1.35, .40))): put(c + u, crinkle(d, 10 + i, 150 + 60 * i), g); put(c + u, boing(.3, 90 + 20 * i), .12 * i); i and p("candy", u, "boom", .5, .35 * i)
    put(c + .95, tense(1.6), .17, m); put(c + 2.55, fx("whoosh", .2), .45); put(c + 2.58, nm(brass(41, .5)), .35); put(c + 2.72, slide(.14, 700, 1400), .3); put(c + 2.86, note(88, .6, 8), .35); p("candy", 3.02, "timp", 1.1, 1.1); put(c + 3.06, piano((72, 71, 72, 0), .12), .4); put(c + 3.45, piano((60, 48), .02), .3)
    # recap
    L = FFE - FF; put(FF, band(L, 200, 2, 2), .38, m); [put(FF + L * k, y, v) for k, y, v in ((0, hush(.40), 1.), (.30, clank(5), .7), (.40, popping(.5, 45, 6, 1.6), .7), (.70, pop(), 1.), (.72, pouring(.6), .7))]
    # again
    a = SEG["again"]; put(a, piano((67, 0, 64, 0, 60, 0)), .22); [put(a + .15 + i * .23, nm(bp(nz(.05), 900, 5000)) * np.exp(-tt(.05) * 80), .16) for i in range(12)]; put(a + 1.35, crinkle(.34, 20, 230), 1.35); put(a + 1.52, squeak(.45, 700, 420), .14); put(a + 2.13, slide(.14, 700, 1400), .3); put(a + 2.27, note(88, .6, 8), .3); p("again", 2.12, "timp", .8, .6); put(a + 2.36, scream(.92, 420, 720, FA, .07, 107), .42); put(a + 2.55, nm(sum(inhale(.7, f, f * 1.6) for f in (170, 230, 320))), .7); p("again", 2.45, "riser", .85, .55); p("again", 2.7, "roll", .6, .5)
if __name__ == "__main__": finish(sound, OUT)
