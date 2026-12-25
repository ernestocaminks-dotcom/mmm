"""Cuts, rewinds, titles and sound of film 03 (dinosaur and bone).  python post03.py [frames folder] [out.mp4]"""
from edit import *
av = sys.argv; OUT = av[2] if len(av) > 2 else str(VO / "who_started_this_03.mp4")
start(av[1] if len(av) > 1 else "/home/user/bl/fr3", dict(gala=3.2, knights=2.85, guardshot=2.6, scare=2.35, tailbone=3.7, again=3.0))
play("gala", 0); play("gala", N["gala"] - 1, hold=3); SEG["gala"] = 0; CAP.append((1.35, now(), "WHO STARTED|*THIS?*", 1600, 128)); rew([("gala", 0, N["gala"])], 18, 0, 8)
prev = 8
for s, nxt, cap, at, y, z in (("knights", 12, "*THE KNIGHT?*", 1.75, 1500, 142), ("guardshot", 15, "*THE GUARD?*", 1.62, 1560, 146), ("scare", 19, "*THE JANITOR?*", 1.5, 1560, 134)):
    play(s, hold=4); CAP.append((SEG[s] + at, now(), cap, y, z)); rew([(s, 0, N[s])], 14, prev, nxt); prev = nxt
play("tailbone"); CAP.append((SEG["tailbone"] + 2.55, now(), "*THE DOG.*", 1500, 175))
FF = now()
for s, a, b, sp in (("scare", 24, 44, 2.6), ("guardshot", 14, 40, 3.4), ("knights", 6, 44, 4), ("gala", 0, 26, 2.6)): play(s, a, b, 0, sp)
FFE = now(); play("again"); CAP.append((SEG["again"] + 1.40, SEG["again"] + 2.46, "SO... WHOSE|*FAULT* IS IT?", 300, 120))
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
def note(m, w=.35, k=14):
    """xylophone bar: bones are tuned"""
    u = tt(w); return (np.sin(2 * np.pi * hz(m) * u) * np.exp(-u * k) + .45 * np.sin(2 * np.pi * hz(m) * 3.0 * u) * np.exp(-u * k * 1.8) + .2 * np.sin(2 * np.pi * hz(m) * 6.1 * u) * np.exp(-u * 60)) * np.minimum(1, u * 900)
def bones(d, n, seed=0, lo=60, hi=96, down=True):
    y = np.zeros(int((d + .5) * SR)); r = np.random.default_rng(seed)
    for i in range(n): k = i / n; a = int((k * d * .9 + r.uniform(0, .05)) * SR); m = lerp_(hi, lo, k) if down else lerp_(lo, hi, k); q = note(round(m + r.integers(-3, 4)), .25, 22) * r.uniform(.4, 1); y[a:a + len(q)] += q[:len(y) - a]
    return nm(y)
def lerp_(a, b, k): return a + (b - a) * k
def xylo(d, seed=0, bpm=148, bass=True):
    """own skeleton dance in D minor"""
    bt = 60 / bpm; y = np.zeros(int((d + 1) * SR)); ml = [74, 0, 77, 74, 81, 80, 81, 0, 79, 77, 76, 73, 74, 0, 69, 0, 74, 77, 81, 86, 85, 82, 79, 76, 77, 74, 73, 76, 74, 0, 62, 0]; bs = [50, 57, 50, 57, 45, 52, 50, 57, 50, 57, 55, 52, 45, 52, 50, 50]
    u = tt(.28); lowf = lambda m: np.tanh(1.6 * (np.sin(2 * np.pi * hz(m - 12) * u) + .5 * np.sin(2 * np.pi * hz(m) * u))) * np.exp(-u * 9) * np.minimum(1, u * 200); cl_ = nm(bp(nz(.05), 1800, 6000)) * np.exp(-tt(.05) * 90)
    for i in range(int(d / (bt / 2)) + 1):
        a = int(i * bt / 2 * SR); m = ml[(i + seed * 8) % 32]
        for q, g in (((note(m), .5) if m else (cl_, 0)), ((lowf(bs[(i // 2 + seed * 4) % 16]), .55) if bass and i % 2 == 0 else (cl_, .28))): y[a:a + len(q)] += g * q[:len(y) - a]
    return np.tanh(y[:int(d * SR)] * 1.1)
def creak(d, f0=95, f1=190):
    x = tt(d); r = np.random.default_rng(8); f = f0 + (f1 - f0) * (.5 + .5 * np.sin(2 * np.pi * 1.4 * x - 1)); p = np.cumsum(f * .22) / SR % 1; g = np.exp(-p * 26) * (1 + .3 * r.standard_normal(len(x))); return nm((bp(g, 380, 1100) + .7 * bp(g, 1500, 3200)) * np.minimum(1, x * 8) * np.minimum(1, (d - x) * 12))
def squeak(d, f0, f1):
    x = tt(d); f = (f0 + (f1 - f0) * x / d) * (1 + .05 * np.sin(2 * np.pi * 31 * x)); p = 2 * np.pi * np.cumsum(f) / SR; return nm((np.sin(p) + .5 * np.sin(2 * p) + .25 * nz(d)) * (.55 + .45 * np.sin(2 * np.pi * 9 * x)) * np.minimum(1, x * 20) * np.minimum(1, (d - x) * 12))
def splash(d): x = tt(d); return nm(bp(nz(d), 300, 7000) * np.minimum(1, x * 14) * np.exp(-x * 4) + .5 * bp(nz(d), 900, 2600) * np.maximum(0, np.sin(2 * np.pi * 17 * x + 4 * np.sin(9 * x))) * np.exp(-x * 2.5))
def whistle(ms, bt=.13):
    y = []
    for m, k in ms: x = tt(bt * k); f = hz(m) * (1 + .01 * np.sin(2 * np.pi * 6 * x)); y.append((np.sin(2 * np.pi * np.cumsum(f) / SR) + .05 * nz(bt * k)[:len(x)]) * np.minimum(1, x * 60) * np.minimum(1, (bt * k - x) * 40))
    return nm(np.concatenate(y))
def growl(d): x = tt(d); f = 88 + 24 * x / d; p = 2 * np.pi * np.cumsum(f * (1 + .1 * np.sin(2 * np.pi * 23 * x))) / SR; return nm(bp(np.tanh(3 * np.sin(p)) * (1 + .6 * np.sin(2 * np.pi * 27 * x)), 140, 1300) * np.minimum(1, x * 10) * (.5 + .5 * x / d))
def clank(seed, f=1.): r = np.random.default_rng(seed); x = tt(.45); return nm(sum(np.sin(2 * np.pi * q * f * x) * np.exp(-x * k) for q, k in ((r.uniform(380, 520), 12), (r.uniform(900, 1250), 14), (r.uniform(1900, 2600), 18), (r.uniform(3200, 4300), 26))) + .8 * nm(bp(nz(.45), 1200, 9000)) * np.exp(-x * 45))
def sound(x):
    put, p, m = x.put, x.p, True
    man, wom, may = scream(1.0, 330, 450, OO, .03, 71), scream(1.2, 780, 940, FA, .05, 72), scream(.55, 300, 420, FA, .05, 73); jan = scream(1.15, 560, 900, FA, .07, 74); grd = scream(1.05, 260, 520, OO, .05, 75); gasp = nm(sum(inhale(.35, f, f * 1.4) for f in (180, 260, 330)))
    # gala
    put(0, wom, .4); put(0, man, .3); put(.05, may, .35); put(0, bones(.75, 26, 1), .55); p("gala", 0, "whoosh", .6, .5); p("gala", .5, "crash", 1.6, .95); p("gala", .56, "boom", 1.1, 1.25); put(.56, clank(1, .5), .3); put(.62, bones(1.1, 22, 2, 55, 90), .6); p("gala", 1.10, "pop", .1, .5); put(1.10, note(67), .6); p("gala", 1.32, "timp", .9, .8); put(.6, xylo(2.7, 0), .30, m)
    for i in range(6): put(1.80 + i * .185, note(48 + i % 2 * 3, .12, 40), .7)
    put(1.8, scream(.9, 210, 260, [(420, 90, 1.), (800, 120, .5)], .09, 76, 0, .1) * (.5 + .5 * np.sin(2 * np.pi * 5.4 * tt(.9))), .35); put(2.18, note(79, .5, 9), .9); p("gala", 2.18, "stamp", .12, .5)
    # knights: each one falls a note higher
    k = SEG["knights"]; [put(k + .10 + i * .10, clank(10 + i, .75 + .07 * i), .20 + .05 * i) for i in range(9)]; p("knights", 1.10, "boom", .8, 1.0); put(k + 1.10, clank(30, .6), .8); put(k + 1.12, bones(1.0, 16, 4, 62, 84, False), .35); put(k + 1.35, creak(1.45), .75); p("knights", 1.75, "timp", .9, .75); put(k + 1.2, xylo(1.65, 1), .28, m); put(k, snare(1.05), .10, m)
    # guard
    g = SEG["guardshot"]; [p("guardshot", .02 + i * .15, "stamp", .1, .55) for i in range(3)]; put(g + .40, squeak(.98, 1500, 900), .32); put(g + .45, grd, .55); put(g + .45, slide(.95, 900, 1700), .12); put(g + 1.42, clank(40, .7), 1.1); p("guardshot", 1.42, "boom", .6, .9); p("guardshot", 1.62, "timp", .9, .7); [put(g + 1.66 + i * .13, note(91 + (i % 3) * 2, .3, 12), .13) for i in range(6)]; put(g + 1.6, creak(.6, 120, 240), .45); put(g + 2.32, clank(41, .55), .9); p("guardshot", 2.32, "crash", .5, .4); put(g + 1.5, xylo(1.25, 2), .28, m); put(g, band(.42, 176, 5, 0), .2, m)
    # janitor
    j = SEG["scare"]; put(j + .02, whistle(((81, 1), (83, 1), (84, 1.4), (81, 1.2))), .34); [put(j + .1 + .14 * i, note(72 + i % 2 * 4, .15, 30), .16) for i in range(7)]; put(j + .78, inhale(.34, 300, 520), .35); p("scare", .8, "riser", .38, .3); put(j + 1.16, jan, .6); put(j + 1.24, clank(50, 1.2), .45); put(j + 1.30, splash(1.0), .5); p("scare", 1.5, "timp", .9, .75); put(j + 1.15, xylo(1.3, 3), .26, m)
    # the dog: almost silence
    c = SEG["tailbone"]; [put(c + .04 + i * .14, nm(bp(nz(.05), 700, 3500)) * np.exp(-tt(.05) * 70), .28) for i in range(4)]
    for u in (.62, .74, .86): put(c + u, nm(bp(nz(.09), 1200, 6000) * np.sin(np.pi * tt(.09) / .09) ** 2), .30)
    put(c + 1.12, growl(.54), .55); put(c + 1.2, creak(.44, 150, 300), .3); p("tailbone", 1.66, "pop", .12, 1.1); put(c + 1.67, note(84, .8, 5), .55); put(c + 1.95, note(79, .8, 5), .3)
    for u in (2.05, 2.25): p("tailbone", u, "bark", .14, .32)
    [p("tailbone", 2.5 + .17 * i, "stamp", .08, .18) for i in range(7)]; p("tailbone", 2.52, "timp", 1.2, 1.2); p("tailbone", 2.52, "boom", .8, .6); put(c + 2.62, xylo(1.05, 0, 132, False), .30, m)
    # recap
    L = FFE - FF; put(FF, band(L, 200, 2, 2), .40, m); [put(FF + L * q, y, v) for q, y, v in ((0, jan[:int(.4 * SR)], .5), (.05, splash(.4), .4), (.27, squeak(.35, 1500, 900), .3), (.45, clank(41), .8), (.55, clank(42, 1.2), .7), (.66, bones(.6, 16, 8), .6), (.8, fx("crash", .8), .9))]
    # again: they saw it too
    a = SEG["again"]; put(a, waltz(1.0), .22, m); [put(a + .12 + i * .39, nm(bp(nz(.09), 3000, 12000)) * np.exp(-tt(.09) * 40), .4) for i in range(3)]; [put(a + .5 + i * .14, nm(bp(nz(.05), 700, 3500)) * np.exp(-tt(.05) * 70), .26) for i in range(7)]
    put(a + 1.02, gasp, .7); put(a + 1.62, squeak(.10, 1900, 2400), .25); put(a + 1.98, note(72, .5, 9), .15); put(a + 2.36, note(84, .5, 8), .4); put(a + 2.42, creak(.58, 110, 230), 1.); put(a + 2.5, bones(.5, 12, 9, 60, 88, False), .45); put(a + 2.52, wom[:int(.48 * SR)], .5); put(a + 2.52, man[:int(.48 * SR)], .35); p("again", 2.42, "riser", .58, .5)
if __name__ == "__main__": finish(sound, OUT)
