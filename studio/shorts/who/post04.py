"""Cuts, rewinds, titles and sound of film 04 (the royal bubble).  python post04.py [frames folder] [out.mp4]"""
from edit import *
from post03 import note, hz, squeak, clank
av = sys.argv; OUT = av[2] if len(av) > 2 else str(VO / "who_started_this_04.mp4")
for l in (P, REW, CAP): l.clear()
SEG.clear(); N.clear()
start(av[1] if len(av) > 1 else "/home/user/bl/fr4", dict(float=3.5, tuba=2.85, drum=2.6, guard=2.95, royal=3.3, again=3.0))
play("float", 0); CAP.append((1.75, now(), "WHO STARTED|*THIS?*", 1600, 128)); rew([("float", 0, N["float"])], 18, 0, 7); prev = 7
for s, nxt, cap, at, y, z in (("tuba", 11, "*THE TUBA?*", 1.75, 800, 150), ("drum", 14, "*THE DRUMMER?*", 1.45, 1650, 114), ("guard", 18, "*THE GUARD?*", 2.10, 1600, 146)):
    play(s, hold=4 if s != "tuba" else 0); CAP.append((SEG[s] + at, now(), cap, y, z)); rew([(s, 0, N[s])], 14, prev, nxt); prev = nxt
play("royal"); CAP.append((SEG["royal"] + 2.42, now(), "*THE KING.*", 1580, 165)); FF = now()
for s, a, b, sp in (("guard", 40, 56, 1.8), ("drum", 18, 48, 3), ("tuba", 8, 62, 5), ("float", 0, 26, 2.6)): play(s, a, b, 0, sp)
FFE = now(); play("again"); CAP.append((SEG["again"] + 1.20, SEG["again"] + 2.54, "SO... WHOSE|*FAULT* IS IT?", 300, 120))
env = lambda x, d, a=60, r=20: np.minimum(1, x * a) * np.minimum(1, (d - x) * r)
def brass(m, w, g=1., vib=.0):
    x = tt(w); p = 2 * np.pi * np.cumsum(hz(m) * (1 + vib * np.sin(2 * np.pi * 5.5 * x))) / SR; b = np.minimum(1, x * 25) * np.exp(-x * .8); return sum(np.sin(k * p) / k ** (1.9 - .7 * b) for k in range(1, 9)) * env(x, w, 90, 25) * g
def add_(y, a, q, g):
    a = int(a * SR); n = min(len(q), len(y) - a)
    if n > 0: y[a:a + n] += q[:n] * g
def march(d, seed=0, bpm=136, lead=True):
    """own pompous parade tune in B flat: tuba, off-beat horns, two trumpets, drums"""
    b = 60 / bpm; y = np.zeros(int((d + .6) * SR)); T = [(70, 1), (70, .5), (70, .5), (74, 1), (77, 1), (79, .5), (77, .5), (75, .5), (74, .5), (72, 2), (72, 1), (72, .5), (72, .5), (75, 1), (79, 1), (77, .5), (75, .5), (74, .5), (72, .5), (70, 2)]; bs = [34, 41, 34, 41, 39, 41, 36, 41, 36, 41, 39, 41, 41, 36, 34, 34]; ch = [(58, 62, 65)] * 4 + [(58, 63, 67), (57, 60, 65), (57, 60, 65), (57, 60, 65)] + [(57, 63, 65)] * 4 + [(57, 60, 65), (57, 63, 65), (58, 62, 65), (58, 62, 65)]
    for i in range(int(d / b) + 1):
        j = (i + seed * 8) % 16; add_(y, i * b, np.tanh(1.5 * brass(bs[j] + 12, b * .55)), .42); add_(y, i * b, nm(bp(nz(.18), 40, 150)) * np.exp(-tt(.18) * 20), .5)
        for m in ch[j]: add_(y, (i + .5) * b, brass(m, b * .26), .10)
        for h, g in ((.5, .28), (.75, .14), (1, .1)): add_(y, (i + h) * b, nm(bp(nz(.08), 1400, 7500)) * np.exp(-tt(.08) * 50), g)
        if i % 4 == 0: add_(y, i * b, nm(bp(nz(.7), 3500, 14000)) * np.exp(-tt(.7) * 6), .16)
    if lead:
        k = 0; off = seed * 8
        for r in (0, 16, 32):
            k = r
            for m, w in T:
                if 0 <= k - off < d / b: add_(y, (k - off) * b, brass(m, w * b * .86, 1, .004) + .5 * brass(m - 4 if m in (74, 79, 72) else m - 5, w * b * .86), .15)
                k += w
    return np.tanh(y[:int(d * SR)] * 1.1)
def rubber(d, f0, f1):
    """a balloon that fills: squeaky skin over a low swelling hum"""
    x = tt(d); r = np.random.default_rng(4); f = (f0 + (f1 - f0) * (x / d) ** 1.4) * (1 + .09 * np.sin(2 * np.pi * 7 * x) + .04 * np.sin(2 * np.pi * 23 * x)); p = np.cumsum(f) / SR; return nm((bp(np.sign(np.sin(2 * np.pi * p)), 300, 4200) * (.4 + .6 * np.abs(np.sin(2 * np.pi * 9 * x))) + .3 * bp(r.standard_normal(len(x)), 500, 2500)) * env(x, d, 12, 12))
def toot(ms, bt=.16): return nm(np.concatenate([np.tanh(1.8 * brass(m, bt * k)) for m, k in ms]))
def pop(big=1.): x = tt(.9); return nm(nm(bp(nz(.9), 200, 15000)) * np.exp(-x * 38) + .9 * np.sin(2 * np.pi * (60 + 130 * np.exp(-x * 30)) * x) * np.exp(-x * 9) * big + .25 * bp(nz(.9), 600, 5000) * np.exp(-x * 7))
def splat(seed, d=.28): r = np.random.default_rng(seed); x = tt(d); f = r.uniform(180, 320) * (1 + 1.8 * np.exp(-x * 34)); return nm(nm(bp(nz(d), 250, 2600)) * np.exp(-x * 26) + .8 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 17))
def boing(d=.8, f=150): x = tt(d); return nm(np.sin(2 * np.pi * np.cumsum(f * (1 + .9 * np.exp(-x * 5) + .22 * np.sin(2 * np.pi * 15 * x) * np.exp(-x * 3))) / SR) * np.exp(-x * 5) + .3 * bp(nz(d), 100, 600) * np.exp(-x * 30))
def chewy(n, bt=.2):
    y = np.zeros(int((n * bt + .2) * SR)); r = np.random.default_rng(6)
    for i in range(n): x = tt(.12); add_(y, i * bt + r.uniform(0, .02), nm(bp(nz(.12), 350, 1900)) * np.sin(np.pi * x / .12) ** 3 * (.6 + .4 * np.sin(2 * np.pi * 60 * x)), r.uniform(.6, 1))
    return nm(y)
def sound(x):
    put, p, m = x.put, x.p, True
    k3 = lambda s: (scream(1.0, 420, 640, FA, .05, s), scream(1.0, 300, 450, OO, .06, s + 1), scream(1.0, 700, 880, FA, .05, s + 2)); tu, ki, gu = k3(80); oh = nm(sum(scream(.9, f, f * 1.25, OO, .02, 90 + i, .3) for i, f in enumerate((190, 240, 310, 420)))); gasp = nm(sum(inhale(.35, f, f * 1.4) for f in (180, 260, 330)))
    # float
    put(0, oh, .35); put(0, ki[:int(.9 * SR)], .45); put(.08, tu[:int(.8 * SR)], .28); put(0, rubber(.92, 300, 900), .32); p("float", .42, "riser", .5, .3); put(.92, pop(), 1.35); put(.98, slide(.75, 1500, 260), .35); put(1.0, gu[:int(.72 * SR)], .4); p("float", 1.72, "boom", .9, 1.2); p("float", 1.72, "crash", 1.0, .55); put(1.74, clank(3, .5), .5); put(1.76, toot(((36, 3.2),)), .5)
    r = np.random.default_rng(2); [put(1.72 + r.uniform(0, 1.0) * (i / 13) ** .6, splat(i), .22 + .2 * r.uniform()) for i in range(13)]; put(2.35, squeak(.10, 1700, 2300), .25); put(2.62, toot(((46, 1), (41, 1), (34, 3)), .17), .5); put(1.72, march(1.5, 0, lead=False), .22, m)
    # tuba
    k = SEG["tuba"]; put(k, march(2.0, 0), .40, m); put(k + .05, rubber(.30, 260, 420), .4); put(k + .5, rubber(.36, 300, 620), .45); put(k + 1.0, rubber(.62, 360, 980), .55); put(k + 1.0, toot(((34, 3.6),)), .42); put(k + 1.18, gasp, .6); p("tuba", 1.62, "timp", .9, .75); put(k + 1.62, slide(1.15, 320, 950), .30); put(k + 1.66, ki, .55); put(k + 1.9, tu[:int(.9 * SR)], .30); [put(k + 1.6 + i * .055, nm(bp(nz(.05), 300, 1800)) * np.exp(-tt(.05) * 60), .2) for i in range(8)]; put(k + 2.0, circus(.85), .22, m)
    # drum
    d = SEG["drum"]; put(d, march(1.05, 1), .40, m); put(d + .05, slide(.30, 1500, 700), .16); put(d + .34, splat(20), .75); p("drum", .62, "riser", .48, .28); put(d + 1.12, boing(), .95); p("drum", 1.12, "boom", 1.0, 1.35); put(d + 1.16, slide(.45, 380, 1500), .34); put(d + 1.60, slide(.42, 1500, 420), .24); p("drum", 1.45, "timp", .8, .65); put(d + 2.02, toot(((38, .9),)), .55); put(d + 2.02, fx("pop", .1), .6); put(d + 1.2, march(1.5, 2, lead=False), .18, m)
    # guard: silence, then a nose
    g = SEG["guard"]; [put(g + .1 + i * .33, nm(bp(nz(.03), 2500, 8000)) * np.exp(-tt(.03) * 150), .10) for i in range(7)]; put(g + .05, slide(.27, 1400, 800), .16); put(g + .34, splat(30), .95); [put(g + u, nm(bp(nz(.06), 2500, 12000)) * np.exp(-tt(.06) * 60), .35) for u in (.93, 1.28)]; put(g + .62, inhale(.26, 330, 420), .28); put(g + 1.02, inhale(.28, 370, 500), .36); put(g + 1.44, inhale(.44, 420, 720), .5); put(g + .5, snare(1.35), .12, m); put(g + 1.88, choo(.62, 330), 1.15); put(g + 1.90, slide(.35, 600, 1700), .28); p("guard", 2.10, "timp", .9, .75); put(g + 2.62, squeak(.09, 1900, 2300), .22)
    # royal
    c = SEG["royal"]; put(c, march(1.0, 0), .34, m); put(c, chewy(5, .2), .55); put(c + 1.04, chewy(1), .4); put(c + 1.24, squeak(.40, 500, 1500), .34); put(c + 1.66, inhale(.2, 300, 420), .16); put(c + 2.01, nm(bp(nz(.05), 1200, 6000)) * np.exp(-tt(.05) * 90), .7); put(c + 2.02, fx("pop", .1), .9); put(c + 2.03, slide(.5, 700, 1900), .26); p("royal", 2.40, "timp", 1.1, 1.1)
    for i, (n_, w) in enumerate(((74, 1), (77, 1), (72, 1), (70, 2))): put(c + 2.44 + i * .15, nm(brass(n_ + 12, .13 * w)), .15)
    # recap
    L = FFE - FF; put(FF, band(L, 200, 2, 2), .38, m); [put(FF + L * q, y, v) for q, y, v in ((.02, choo(.35, 330), .8), (.28, boing(.4), .8), (.5, rubber(.32, 300, 950), .5), (.86, pop(), 1.1))]
    # again
    a = SEG["again"]; put(a, waltz(1.05), .24, m); put(a + .25, squeak(.40, 420, 1100), .32); put(a + .70, fx("pop", .1), .3); put(a + 1.02, gasp, .45); put(a + 1.18, chewy(4, .175), .75); put(a + 1.9, inhale(.2, 300, 420), .2); put(a + 2.08, gasp, .55); put(a + 2.10, nm(tu + ki + gu)[:int(.9 * SR)], .7); p("again", 2.05, "riser", .57, .4); put(a + 2.61, nm(bp(nz(.05), 1200, 6000)) * np.exp(-tt(.05) * 90), .7); put(a + 2.62, fx("pop", .1), .9); put(a + 2.63, slide(.37, 700, 1500), .28)
if __name__ == "__main__": finish(sound, OUT)
