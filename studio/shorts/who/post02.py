"""Cuts, rewinds, titles and sound of film 02 (elephant and pepper).  python post02.py [frames folder] [out.mp4]"""
from edit import *
import edit
av = sys.argv; OUT = av[2] if len(av) > 2 else str(VO / "who_started_this_02.mp4")
start(av[1] if len(av) > 1 else "/home/user/bl/fr2", dict(sky=1.35, dinner=3.1, seesaw=2.75, sneeze=2.7, shutter=2.45, lastshake=4.2, again=3.35))
play("sky", 2); play("dinner", hold=4); CAP.append((SEG["dinner"] + 1.2, now(), "WHO STARTED|*THIS?*", 1500, 128)); rew([("sky", 2, N["sky"]), ("dinner", 0, N["dinner"])], 20, 0, 8)
prev = 8
for s, nxt, cap, at, y, z in (("seesaw", 11, "*THE*|*ELEPHANT?*", 1.45, 1450, 140), ("sneeze", 16, "*THE*|*STRONGMAN?*", 1.95, 1450, 128), ("shutter", 21, "*THE WAITER?*", 1.4, 1480, 148)):
    play(s, hold=4); CAP.append((SEG[s] + at, now(), cap, y, z)); rew([(s, 0, N[s])], 15, prev, nxt); prev = nxt
play("lastshake"); CAP.append((SEG["lastshake"] + 3.28, now(), "*THE CHEF.*", 1440, 165))
FF = now()
for s, a, b, sp in (("shutter", 13, 31, 2.4), ("sneeze", 36, 58, 3), ("seesaw", 20, 46, 3.2), ("sky", 8, 28, 3), ("dinner", 4, 34, 3.6)): play(s, a, b, 0, sp)
FFE = now(); play("again"); CAP.append((SEG["again"] + 1.72, now(), "SO... WHOSE|*FAULT* IS IT?", 250, 120))
# ---- sounds only this film needs ----
def trumpet(d, f0, f1, seed=0, rough=.5):
    """elephant: brassy lips, rough and shaking, pitch rises then falls away"""
    x = tt(d); k = x / d; r = np.random.default_rng(seed); f = (f0 + (f1 - f0) * np.sin(np.pi * np.minimum(1, k * 1.15) * .62)) * (1 + .035 * np.sin(2 * np.pi * 11 * x)) * (1 + .03 * np.interp(x, np.linspace(0, d, int(d * 60) + 2), r.standard_normal(int(d * 60) + 2)))
    p = 2 * np.pi * np.cumsum(f) / SR; y = np.tanh(3 * (np.sin(p) + .7 * np.sin(2 * p + .4) + .5 * np.sin(3 * p))) * (1 + rough * np.sin(2 * np.pi * 47 * x)) + .25 * r.standard_normal(len(x)); return nm((bp(y, 380, 1500) + .9 * bp(y, 1500, 4200)) * np.minimum(1, x * 30) * np.minimum(1, (d - x) * 7))
def slide(d, f0, f1):
    x = tt(d); f = f0 * (f1 / f0) ** (x / d) * (1 + .012 * np.sin(2 * np.pi * 7 * x)); return nm((np.sin(2 * np.pi * np.cumsum(f) / SR) + .06 * nz(d)) * np.minimum(1, x * 30) * np.minimum(1, (d - x) * 20))
def inhale(d, f0, f1, big=1.):
    """aah: voiced breath in, rising"""
    x = tt(d); return nm(scream(d, f0, f1, [(720 / big, 120, 1.), (1150 / big, 140, .8), (2500 / big, 260, .4)], .02, 11, 0, .8) * (.25 + .75 * x / d) + .35 * bp(nz(d), 700, 4000) * (x / d) ** 1.5)
def choo(d, f0, big=1.):
    x = tt(d); a = nm(bp(nz(d), 1800 / big, 9000)) * np.exp(-x * 9) * np.minimum(1, x * 200); v = scream(d, f0 * 1.6, f0 * .55, [(430 / big, 110, 1.), (950 / big, 140, .6), (2300 / big, 260, .3)], .02, 12, 0, .6) * np.exp(-x * 4); return nm(a + 1.1 * v + .7 * np.sin(2 * np.pi * (60 * x + 2.5 * (1 - np.exp(-x * 22)))) * np.exp(-x * 9))
def cough(f0, seed):
    d = .2; x = tt(d); return nm(scream(d, f0 * 1.25, f0 * .7, MA, .02, seed, 0, 1.4) * np.exp(-x * 13) + .7 * nm(bp(nz(d), 500, 4500)) * np.exp(-x * 24))
def shake_(d=.13): x = tt(d); return nm(bp(nz(d), 4200, 13000) * np.sin(np.pi * x / d) ** 2)
def snare(d):
    x = tt(d); return nm(bp(nz(d), 500, 7000) * (.35 + .65 * np.maximum(0, np.sin(2 * np.pi * 14.5 * x)) ** 3) * (.35 + .65 * x / d))
def brk(d=1.3):
    """plates and glasses"""
    y = np.zeros(int(d * SR)); r = np.random.default_rng(5)
    for _ in range(34): a = int(r.uniform(0, .6) ** 1.4 * d * SR); f = r.uniform(1700, 5200); u = tt(.3); g = sum(np.sin(2 * np.pi * f * h * u) * np.exp(-u * k) for h, k in ((1, 22), (1.47, 30), (2.09, 38))); g = g + .8 * nm(bp(nz(.3), 3000, 12000)) * np.exp(-u * 70); y[a:a + len(g)] += (g * r.uniform(.2, .8))[:len(y) - a]
    return nm(y)
def waltz(d, seed=0):
    """soft restaurant music box in C"""
    y = np.zeros(int((d + 1) * SR)); bt = .34; hz = lambda m: 440 * 2 ** ((m - 69) / 12); ch = [(48, 64, 67), (53, 65, 69), (43, 62, 71), (48, 64, 72)]; ml = [79, 0, 76, 81, 79, 77, 79, 0, 74, 76, 0, 0]
    def nt(m, w): u = tt(w); return sum(np.sin(2 * np.pi * hz(m) * h * u) * a * np.exp(-u * k) for h, a, k in ((1, 1, 4), (2, .4, 7), (4, .15, 12)))
    for i in range(int(d / bt) + 1):
        c = ch[(i // 3 + seed) % 4]; a = int(i * bt * SR); L = [(c[i % 3], .5), (ml[i % 12], .7)]
        for m, g in L:
            if m: q = nt(m, .9); y[a:a + len(q)] += g * q[:len(y) - a]
    return nm(y[:int(d * SR)] * np.minimum(1, (d - tt(d)) * 12)[:int(d * SR)])
def circus(d, seed=0, bpm=176):
    """own circus gallop in C: oompah, chromatic whistle run, cymbals"""
    bt = 60 / bpm; y = np.zeros(int((d + 1) * SR)); hz = lambda m: 440 * 2 ** ((m - 69) / 12); C = [(36, (60, 64, 67)), (43, (59, 62, 65)), (36, (60, 64, 67)), (41, (60, 65, 69))]
    M = [[84, 83, 82, 81, 80, 79, 80, 81], [79, 78, 77, 76, 75, 74, 77, 79], [84, 83, 84, 88, 86, 84, 79, 76], [81, 80, 81, 86, 84, 81, 77, 72]]
    def put(a, s, v): i = int(a * SR); y[i:i + len(s)] += v * s[:max(0, len(y) - i)]
    u = tt(.2); tub = lambda m: np.tanh(1.8 * (np.sin(2 * np.pi * hz(m) * u) + .5 * np.sin(4 * np.pi * hz(m) * u))) * np.minimum(1, u * 120) * np.exp(-u * 7); w = tt(.12); st = lambda m: (np.sin(2 * np.pi * hz(m) * w) + .4 * np.sin(4 * np.pi * hz(m) * w) + .25 * np.sin(6 * np.pi * hz(m) * w)) * np.exp(-w * 18); v = tt(bt * .5); wh = lambda m: (np.sin(2 * np.pi * hz(m) * v) + .35 * np.sin(6 * np.pi * hz(m) * v) + .12 * np.sin(4 * np.pi * hz(m) * v)) * np.minimum(1, v * 150) * np.exp(-v * 5)
    cy = nm(bp(nz(.3), 4000, 14000)) * np.exp(-tt(.3) * 14)
    for b in range(int(d / (2 * bt)) + 1):
        r, c = C[(b // 2 + seed) % 4]; ml = M[(b // 2 + seed) % 4][(b % 2) * 4:][:4]
        for k in range(2):
            a = (b * 2 + k) * bt; put(a, tub(r + 12 * 0 + (7 if k else 0)), .6); [put(a + bt / 2, st(m), .17) for m in c]; put(a + bt / 2, cy[:3000], .10); k == 0 and put(a, cy, .16)
            for j in (0, 1): put(a + j * bt / 2, wh(ml[k * 2 + j]), .20)
    return np.tanh(y[:int(d * SR)] * 1.1)
def sound(x):
    put, p, m = x.put, x.p, True; at = lambda k, u: SEG[k] + u
    lady, man, crowd = scream(1.3, 800, 960, FA, .05, 21), scream(1.1, 330, 450, OO, .03, 22), [scream(1.2, f, g, F_, .05, i) for i, (f, g, F_) in enumerate(((620, 760, FA), (340, 430, MA), (860, 720, FA), (260, 360, MA), (520, 640, MA)))]
    ooh = sum(scream(1.3, f, f * 1.35, OO, .02, 30 + i)[:int(1.3 * SR)] for i, f in enumerate((210, 260, 330, 410, 190))) / 5; ooh = nm(ooh)
    # sky + dinner
    put(.02, trumpet(1.0, 420, 880, 1), .62); put(.05, slide(.95, 1500, 380), .16); p("sky", 0.08, "wind", 1.2, .35); p("sky", 1.0, "crash", .9, .7); p("sky", 1.0, "boom", .5, .8)
    d = SEG["dinner"]; put(d, waltz(.3), .22, m); p("dinner", .06, "crash", 1.6, .7); p("dinner", .28, "boom", 1.2, 1.2); p("dinner", .28, "crash", 1.8, 1.1); put(d + .3, brk(), .75); put(d + .42, lady, .5); put(d + .5, man, .32); [put(d + .5 + .05 * i, c, .13) for i, c in enumerate(crowd)]
    put(d + .32, slide(.6, 700, 1900), .10); p("dinner", 1.53, "tink", .6, .75); p("dinner", 1.2, "timp", .9, .75); put(d + 1.85, trumpet(.42, 520, 640, 3, .2), .30); p("dinner", 2.25, "pop", .08, .5); put(d + .3, band(1.0, 160), .3, m); put(d + 1.2, band(1.9, 160, 0, 6), .2, m)
    # seesaw
    g = SEG["seesaw"]; put(g, circus(1.02), .40, m); put(g + .38, man, .28); put(g + .5, slide(.52, 1700, 500), .3); p("seesaw", 1.05, "clang", 1.2, .9); p("seesaw", 1.05, "boom", .9, 1.2); p("seesaw", 1.07, "stamp", .3, .8); put(g + 1.1, slide(1.3, 420, 2300), .28); put(g + 1.12, trumpet(1.2, 480, 930, 4), .6); p("seesaw", 1.1, "whoosh", .8, .6); put(g + 1.25, ooh, .34); p("seesaw", 1.45, "timp", .9, .8); put(g + 1.12, band(1.6, 170, 3, 0), .26, m)
    # sneeze
    z = SEG["sneeze"]; put(z, snare(1.55), .16, m); p("sneeze", .3, "whoosh", .8, .35); put(z + .92, inhale(.26, 190, 250), .4); put(z + 1.24, inhale(.33, 230, 330), .55); put(z + 1.60, choo(.8, 210), 1.15); p("sneeze", 1.62, "pop", .1, .3); put(z + 1.68, slide(.75, 1500, 520), .22); put(z + 1.72, ooh, .3); p("sneeze", 1.95, "timp", .9, .8); put(z + 1.85, band(.95, 160, 0, 4), .28, m)
    # shutter
    w = SEG["shutter"]
    for u in (.02, .15, .28, .41): p("shutter", u, "stamp", .12, .35)
    for i, u in enumerate((.06, .3)): put(w + u, cough(170, 40 + i), .22)
    p("shutter", .52, "stamp", .3, 1.); p("shutter", .53, "click", .15, .7); p("shutter", .56, "whoosh", 1.1, .75); p("shutter", .6, "wind", 1.2, .25)
    for i, u in enumerate((.8, 1.02, 1.3, 1.62, 1.84, 2.12)): put(w + u, cough(165 + 12 * (i % 2), 50 + i), .75)
    p("shutter", 1.4, "timp", .9, .75); put(w + .55, band(1.95, 160, 0, 1), .24, m)
    # the chef: soft waltz, shaker, silence before the kiss
    c = SEG["lastshake"]; put(c, waltz(2.2), .16, m)
    for i in range(5): put(c + .10 + i * math.pi / 9, shake_(), .42 if i < 4 else .2)
    for i in range(9): p("lastshake", .5 + .1 * i, "tink", .25, .05)
    p("lastshake", 1.45, "whoosh", .8, .22); put(c + 2.42, scream(.42, 170, 230, [(280, 70, 1.), (900, 90, .15)], .02, 60, 0, .1), .4); p("lastshake", 2.93, "pop", .1, .9); p("lastshake", 2.96, "chime", .6, .3); p("lastshake", 2.3, "riser", .95, .16); p("lastshake", 3.25, "timp", 1.2, 1.2); p("lastshake", 3.25, "boom", .8, .6); put(c + 3.4, waltz(.78, 1), .2, m)
    # recap
    L = FFE - FF; put(FF, band(L, 200, 2, 2), .42, m); [put(FF + L * k, y, v) for k, y, v in ((0, fx("whoosh", .4), .5), (.02, cough(170, 70), .6), (.2, choo(.4, 210), .8), (.42, fx("clang", .5), .7), (.62, trumpet(.4, 480, 900, 6), .5), (.78, fx("crash", 1.), 1.), (.8, brk(.7), .5))]
    # again: everybody holds their breath
    a = SEG["again"]
    for u in (.32, .52, .7, .86): put(a + u, nm(bp(nz(.12), 900, 5000) * np.sin(np.pi * tt(.12) / .12) ** 2), .30)
    put(a + 1.02, inhale(.55, 150, 230, 1.5), .75); p("again", 1.72, "pop", .08, .35); put(a + 1.95, inhale(.98, 150, 330, 1.5), 1.); put(a + 1.95, snare(1.0), .16); p("again", 2.0, "riser", .98, .3); put(a + 2.94, choo(.45, 130, 1.6), 1.5); put(a + 2.97, trumpet(.4, 520, 980, 8), .6); p("again", 2.96, "boom", .45, 1.2)
if __name__ == "__main__": finish(sound, OUT)
