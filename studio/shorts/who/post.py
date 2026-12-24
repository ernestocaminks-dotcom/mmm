"""Cuts, rewinds, titles and sound of film 01.  python post.py [frames folder] [out.mp4]"""
import sys, os, json, math, subprocess, importlib.util, pathlib, numpy as np, soundfile as sf, librosa
from PIL import Image, ImageDraw, ImageFont, ImageFilter
H = pathlib.Path(__file__).resolve().parent; ST = H.parent.parent; q = importlib.util.spec_from_file_location("base", H.parent / "smokey/make.py"); av = sys.argv; sys.argv = ["x", "x"]
try: B = importlib.util.module_from_spec(q); q.loader.exec_module(B)
except Exception: pass
sys.argv = av; fx0, nm, bp, nz, tt = B.fx, B.nm, B.bp, B.nz, B.tt
SR = 48000; FPS = 24; FR = pathlib.Path(av[1] if len(av) > 1 else "/home/user/bl/fr"); OUT = av[2] if len(av) > 2 else str(ST / "out/who/who_started_this_01.mp4"); VO = ST / "out/who"
N = {k: round(v * 24) for k, v in dict(hill=1.4, crash=2.7, wedding=3.35, sign=2.55, cabin=2.5, peck=2.75, culprit=4.4, again=3.9).items()}
AGO = dict(wedding=9, sign=15, cabin=18, peck=22, culprit=27)
# ---- picture list: (shot, frame index as float, mode) ----
P = []; SEG = {}; REW = []; CAP = []
def play(s, a=0, b=None, hold=0, sp=1.):
    b = N[s] if b is None else b; SEG.setdefault(s, len(P) / FPS - a / FPS)
    x = a
    while x < b: P.append((s, int(x), "")); x += sp
    P.extend([(s, b - 1, "")] * hold)
def rew(parts, n, ago0, ago1):
    src = [(s, f) for s, a, b in parts for f in range(a, b)]; t0 = len(P) / FPS
    for i in range(n): k = 1 - (i + 1) / n; k = k ** .8; s, f = src[int(k * (len(src) - 1))]; P.append((s, f, "rew"))
    REW.append((t0, n / FPS, ago0, ago1))
play("hill", 4); play("crash", hold=5); CAP.append((SEG["crash"] + 1.25, len(P) / FPS, "WHO STARTED|*THIS?*", 1430, 128)); rew([("hill", 4, N["hill"]), ("crash", 0, N["crash"])], 20, 0, 9)
prev = 9
for s, nxt, cap, at, y, z in (("wedding", 15, "*THE DONUT?*", 2.45, 1330, 150), ("sign", 18, "*THE CRANE?*", 1.35, 330, 150), ("cabin", 22, "*THE PIGEON?*", 1.35, 1500, 140), ("peck", 27, "*THE DOG?*", 1.95, 1470, 150)):
    play(s, hold=4); CAP.append((SEG[s] + at, len(P) / FPS, cap, y, z)); rew([(s, 0, N[s])], 15, prev, nxt); prev = nxt
play("culprit"); CAP.append((SEG["culprit"] + 3.42, len(P) / FPS, "*THE GROOM.*", 1420, 155))
FF = len(P) / FPS
for s, a, b, sp in (("peck", 40, 50, 1.7), ("cabin", 20, 32, 2), ("sign", 24, 48, 3.4), ("wedding", 50, 70, 2.8), ("hill", 14, 33, 3), ("crash", 6, 40, 4)): play(s, a, b, 0, sp)
FFE = len(P) / FPS; play("again"); CAP.append((SEG["again"] + 1.95, len(P) / FPS, "SO... WHOSE|*FAULT* IS IT?", 300, 128))
T = len(P) / FPS
# ---- titles ----
F = lambda z: ImageFont.truetype(str(ST / "assets/Rubik-Black.ttf"), z)
def title(txt, z, ang=-3):
    f = F(z); L = [[(w.replace("*", ""), "*" in w) for w in l.split(" ")] for l in txt.split("|")]; im = Image.new("RGBA", (1080, z * len(L) + 160)); d = ImageDraw.Draw(im); hot = [False]
    for r, l in enumerate(L):
        raw = txt.split("|")[r]; ws = [d.textlength(w + " ", font=f) for w, _ in l]; x = 540 - (sum(ws) - d.textlength(" ", font=f)) / 2; star = raw.startswith("*") and raw.endswith("*")
        for (w, h), q in zip(l, ws):
            for off, col, sw in ((10, "#12101A", z // 9), (0, "#12101A", z // 9), (0, "#FFD52E" if h or star else "#FFFFFF", 0)): d.text((x, 60 + r * z * .98 + off), w, font=f, fill=col, stroke_width=sw, stroke_fill="#12101A")
            x += q
    return im.rotate(ang, Image.BICUBIC)
TI = [(a, b, title(c, z, -3 if i % 2 == 0 else 2.5), y) for i, (a, b, c, y, z) in enumerate(CAP)]
def paste(im, t, tm, y, u):
    k = 1 + .55 * math.exp(-13 * u) * math.cos(26 * u) if u >= 0 else 0; k *= min(1, .35 + u * 9); g = tm.resize((int(tm.width * k), int(tm.height * k)), Image.BILINEAR); im.paste(g, (int(540 - g.width / 2), int(y - g.height / 2)), g)
def number(v): return title(f"*{v}* SECONDS|EARLIER", 118, 0)
NUM = {v: number(v) for v in range(0, 28)}
def frame(i):
    s, f, m = P[i]; t = i / FPS; im = Image.open(FR / s / f"{f:04d}.jpg").convert("RGB").resize((1080, 1920), Image.LANCZOS)
    if im.size and m != "rew": im = im.filter(ImageFilter.UnsharpMask(1.6, 45, 2))
    if m == "rew":
        a = np.asarray(im).copy(); r = np.random.default_rng(i); o = 14; a[:, o:, 0] = a[:, :-o, 0]; a[:, :-o, 2] = a[:, o:, 2]
        for _ in range(5): y = r.integers(0, 1850); h = r.integers(8, 60); a[y:y + h] = np.roll(a[y:y + h], int(r.integers(-90, 90)), 1); a[y:y + 5] = np.minimum(255, a[y:y + 5].astype(int) + 90)
        a[::4] = (a[::4] * .72).astype(np.uint8); im = Image.fromarray(a)
    for a, b, tm, y in TI:
        if a <= t < b: paste(im, t, tm, y, t - a)
    for t0, d, x, y in REW:
        if t0 <= t < t0 + d + .85:
            u = t - t0; v = round(x + (y - x) * min(1, u / d)); tm = NUM[v]; k = 1 + .18 * math.exp(-12 * max(0, u - d)) * (u >= d); g = tm.resize((int(1080 * k), int(tm.height * k))) if k != 1 else tm; im.paste(g, (int(540 - g.width / 2), int(330 - g.height / 2)), g)
            if u < d and int(u * 12) % 2 == 0:
                dr = ImageDraw.Draw(im)
                for j in (0, 1): X = 440 + j * 100; dr.polygon([(X, 1640), (X + 90, 1580), (X + 90, 1700)], fill="white", outline="#12101A")
    return im
# ---- sound ----
RN = np.random.default_rng(3)
def fx(n, d):
    x = tt(d); e = np.minimum(1, x * 60) * np.minimum(1, (d - x) * 14)
    if n == "wind": return nm(bp(nz(d), 150, 900) * (1 + .5 * np.sin(2 * np.pi * .7 * x)) * e)
    if n == "roll": return nm(bp(nz(d), 30, 170) * (1 + .6 * np.sin(2 * np.pi * 5.2 * x)) * e + .25 * bp(nz(d), 200, 900) * e)
    if n == "crash":
        y = nm(bp(nz(d), 60, 7000)) * np.exp(-x * 3.2) + .9 * np.sin(2 * np.pi * (38 * x + 3 * (1 - np.exp(-x * 18)))) * np.exp(-x * 3)
        for _ in range(26): a = int(RN.uniform(0, .75) ** 1.3 * d * SR); g = bp(RN.standard_normal(int(.09 * SR)), RN.uniform(200, 1500), RN.uniform(2500, 9000)); g = nm(g) * np.exp(-tt(.09)[:len(g)] * 45) * RN.uniform(.15, .5); m = min(len(g), len(y) - a); y[a:a + m] += g[:m]
        return nm(np.tanh(1.6 * y))
    if n == "coin": f = 2300 * RN.uniform(.85, 1.3); return nm(sum(np.sin(2 * np.pi * f * h * x) * np.exp(-x * (14 + 8 * j)) for j, h in enumerate((1, 1.51, 2.37))))
    if n == "bark":
        f = 330 * np.exp(-x * 4) + 170; p = 2 * np.pi * np.cumsum(f) / SR; g = np.sign(np.sin(p)) * .6 + np.sin(p) + .5 * nz(d) * .5; return nm((bp(g, 500, 1100) + .7 * bp(g, 1300, 2300)) * np.minimum(1, x * 90) * np.exp(-((x / d) ** 2) * 5))
    if n == "flap": return nm(bp(nz(d), 120, 1400) * np.maximum(0, np.sin(2 * np.pi * 13 * x)) ** 2 * e)
    if n == "coo": f = 430 + 60 * np.sin(2 * np.pi * 22 * x) * np.exp(-3 * x) + 40 * np.sin(np.pi * x / d); return nm(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * x / d))
    if n == "squawk": f = 900 + 500 * np.sin(np.pi * x / d) + 90 * np.sin(2 * np.pi * 60 * x); p = 2 * np.pi * np.cumsum(f) / SR; return nm(bp(np.sign(np.sin(p)), 900, 4500) * e)
    if n == "tink": return nm(sum(a * np.sin(2 * np.pi * 2900 * h * x) * np.exp(-x * k) for h, a, k in ((1, 1, 16), (2.76, .5, 26), (5.4, .25, 40))))
    if n == "chew": return nm(bp(nz(d), 300, 3200) * np.maximum(0, np.sin(2 * np.pi * 3.02 * x)) ** 6 * e + .3 * bp(nz(d), 100, 500) * np.maximum(0, np.sin(2 * np.pi * 3.02 * x)) ** 3)
    if n == "bite": return nm(bp(nz(d), 500, 6000) * (np.exp(-x * 22) + .8 * np.exp(-np.abs(x - .09) * 60)))
    if n == "strike":
        y = np.zeros(len(x))
        for _ in range(16): a = int(RN.uniform(0, .28) * SR); f = RN.uniform(750, 1500); g = np.sin(2 * np.pi * f * x) * np.exp(-x * RN.uniform(25, 45)) + .4 * np.sin(2 * np.pi * f * 2.3 * x) * np.exp(-x * 60); y[a:] += g[:len(y) - a] * RN.uniform(.4, 1)
        return nm(y)
    if n == "timp": return nm(np.sin(2 * np.pi * (82 * x + .8 * (1 - np.exp(-x * 25)))) * np.exp(-x * 3.2) + .5 * np.sin(2 * np.pi * 123 * x) * np.exp(-x * 5) + .2 * nm(bp(nz(d), 80, 900)) * np.exp(-x * 40))
    if n == "horn": p = 2 * np.pi * x; return nm(np.tanh(2 * (np.sin(p * 415) + np.sin(p * 523))) * e)
    if n == "groan": f = 75 + 30 * x / d; return nm(bp(np.sign(np.sin(2 * np.pi * np.cumsum(f * (1 + .15 * np.sin(2 * np.pi * 9 * x))) / SR)), 150, 1800) * e)
    if n == "rewind": f = 500 + 1900 * (x / d) ** 1.5; p = 2 * np.pi * np.cumsum(f * (1 + .08 * np.sin(2 * np.pi * 27 * x))) / SR; return nm((bp(np.sign(np.sin(p)), 600, 5000) * (.6 + .4 * np.sign(np.sin(2 * np.pi * 31 * x))) + .8 * bp(nz(d), 1500, 7000)) * e)
    if n == "womp":
        y = np.zeros(len(x))
        for i, m in enumerate((58, 57, 56, 55)): a = i * .24; w = .24 if i < 3 else .75; u = tt(w); f = 440 * 2 ** ((m - 69) / 12) * (1 + .012 * np.sin(2 * np.pi * 6 * u) * (i == 3)); p = 2 * np.pi * np.cumsum(f) / SR; g = bp(np.tanh(2.5 * (np.sin(p) + .5 * np.sin(2 * p) + .3 * np.sin(3 * p))), 150, 1700) * np.minimum(1, u * 40) * np.minimum(1, (w - u) * 12); k = int(a * SR); g = g[:len(y) - k]; y[k:k + len(g)] += g
        return nm(y)
    return fx0(n, d)
def scream(d, f0, f1, F, vib=.05, seed=0, close=0., breath=.35):
    """a voice from nothing: glottal pulses through the formants of an open A. close: mouth shuts at the end (M, O)"""
    x = tt(d); r = np.random.default_rng(seed); k = x / d; f = (f0 + (f1 - f0) * k) * (1 + .22 * np.exp(-k * 14) * -1) * (1 + vib * np.sin(2 * np.pi * 7.3 * x + seed)) * (1 + .02 * np.interp(x, np.linspace(0, d, int(d * 40) + 2), r.standard_normal(int(d * 40) + 2)))
    ph = np.cumsum(f) / SR % 1; g = np.where(ph < .6, np.sin(np.pi * ph / .6) ** 2, 0) - .3; g = np.diff(g, prepend=g[0]) * 60 + breath * r.standard_normal(len(x)) * (.3 + (ph < .6)); g = np.tanh(g * 1.3); X = np.fft.rfft(g); fr = np.fft.rfftfreq(len(g), 1 / SR); W = sum(a / (1 + ((fr - c) / b) ** 2) for c, b, a in F); y = np.fft.irfft(X * W, len(g))
    return nm(y * np.minimum(1, x * 35) * np.minimum(1, (d - x) * 9))
FA = [(980, 130, 1.), (1500, 150, .8), (3000, 250, .55), (4200, 400, .35)]; MA = [(760, 110, 1.), (1180, 130, .8), (2600, 230, .45), (3500, 350, .25)]; OO = [(480, 90, 1.), (860, 110, .6), (2600, 250, .15)]
def band(d, bpm=152, key=0, seed=0):
    """chase polka in A minor: tuba, off-beat chords, clarinet, drums"""
    bt = 60 / bpm; y = np.zeros(int((d + 1) * SR)); hz = lambda m: 440 * 2 ** ((m + key - 69) / 12)
    def put(a, s, v):
        i = int(a * SR)
        if 0 <= i < len(y): y[i:i + len(s)] += v * s[:len(y) - i]
    def tuba(m, w=.26): u = tt(w); p = 2 * np.pi * hz(m) * u; return np.tanh(1.7 * (np.sin(p) + .45 * np.sin(2 * p) + .2 * np.sin(3 * p))) * np.minimum(1, u * 120) * np.minimum(1, (w - u) * 25)
    def stab(m, w=.13): u = tt(w); return sum(np.sin(2 * np.pi * hz(m) * h * u) * a for h, a in ((1, 1), (2, .5), (3, .35), (4, .2))) * np.minimum(1, u * 200) * np.exp(-u * 16)
    def clar(m, w): u = tt(w); f = hz(m) * (1 + .006 * np.sin(2 * np.pi * 6 * u)); p = 2 * np.pi * np.cumsum(f * np.ones(len(u))) / SR; return (np.sin(p) + .45 * np.sin(3 * p) + .22 * np.sin(5 * p) + .08 * np.sin(2 * p)) * np.minimum(1, u * 90) * np.minimum(1, (w - u) * 30)
    x = tt(.25); kick = np.sin(2 * np.pi * (46 * x + 2.2 * (1 - np.exp(-x * 32)))) * np.exp(-x * 13); x = tt(.12); sn = nm(bp(nz(.12), 700, 6500)) * np.exp(-x * 28); x = tt(.04); hat = nm(bp(nz(.04), 6000, 15000)) * np.exp(-x * 90)
    ch = [(45, 40, (57, 60, 64)), (45, 40, (57, 60, 64)), (40, 47, (56, 59, 62)), (45, 40, (57, 60, 64)), (50, 45, (57, 62, 65)), (45, 40, (57, 60, 64)), (40, 47, (56, 59, 62)), (45, 40, (57, 60, 64))]
    mel = [[76, 75, 76, 72, 69, 72, 76, 81], [80, 81, 80, 76, 72, 76, 72, 69], [71, 74, 77, 76, 74, 71, 68, 71], [69, 72, 76, 75, 76, 0, 81, 0], [77, 76, 77, 74, 69, 74, 77, 81], [76, 75, 76, 72, 69, 72, 76, 84], [83, 80, 77, 76, 74, 71, 68, 64], [69, 0, 76, 0, 81, 0, 69, 0]]
    for b in range(int(d / (4 * bt)) + 1):
        r, f, c = ch[(b + seed) % 8]; ml = mel[(b + seed) % 8]
        for k in range(4):
            a = (b * 4 + k) * bt; put(a, tuba(r if k % 2 == 0 else f), .55); [put(a + bt / 2, stab(m + 0), .16) for m in c]; put(a, kick if k % 2 == 0 else sn, .7 if k % 2 == 0 else .30); put(a + bt / 2, sn, .15); [put(a + j * bt / 4, hat, .07) for j in range(4)]
            for j in (0, 1):
                m = ml[k * 2 + j]
                if m: put(a + j * bt / 2, clar(m, bt * .46), .20); put(a + j * bt / 2, clar(m + 12, bt * .3), .05)
    return np.tanh(y[:int(d * SR)] * 1.1)
def sound():
    n = int(T * SR); s = np.zeros(n + 4 * SR); m = np.zeros(n + 4 * SR); at = lambda k, u: SEG[k] + u
    def put(t, y, g, bus=None):
        b = s if bus is None else bus; i = max(0, int(t * SR)); b[i:i + len(y)] += g * y[:len(b) - i]
    def p(k, u, name, d, g): put(at(k, u), fx(name, d), g)
    br, br2 = scream(1.25, 760, 900, FA, .045, 1), scream(1.5, 980, 520, FA, .06, 2); c1, c2 = scream(.9, 300, 420, OO, .03, 3), scream(1.1, 420, 520, MA, .05, 4); cr = [scream(1.1, 620, 760, FA, .05, 5), scream(1.2, 340, 460, MA, .04, 6), scream(1., 820, 700, FA, .07, 7), scream(1.2, 260, 380, MA, .05, 8), scream(.9, 540, 640, MA, .05, 9)]
    x = tt(1.0); mm_ = nm(bp(sum(np.sin(2 * np.pi * h * np.cumsum(150 + 35 * np.sin(np.pi * x / 1.0)) / SR) / h for h in range(1, 7)), 90, 650) * np.sin(np.pi * x) ** .7)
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
    for t0, d, *_ in REW:                                  # a rewind plays what was just heard, backwards
        i = int(t0 * SR); L = int(d * SR); src = (s + m)[max(0, i - int(2.6 * SR)):i]; y = np.interp(np.linspace(len(src) - 1, 0, L), np.arange(len(src)), src); s[i:i + L] *= .25; m[i:i + L] = 0; s[i:i + L] += .55 * y + .22 * fx("rewind", d)[:L]; put(t0 + d - .03, fx("stamp", .2), .6)
    y = s[:n] + m[:n]; y = np.tanh(y * .9); e = int(.02 * SR); y[-e:] *= np.linspace(1, .3, e); sf.write(VO / "raw.wav", nm(y) * .9, SR)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(VO / "raw.wav"), "-af", "loudnorm=I=-14:TP=-1.5:LRA=9,volume=1.6dB,alimiter=limit=0.84:level=false", "-ar", str(SR), str(VO / "mix.wav")], check=True)
if __name__ == "__main__":
    sound()
    if os.environ.get("SND"): print(T); sys.exit()
    if os.environ.get("STILL"):
        for x in os.environ["STILL"].split(","): frame(int(float(x) * FPS)).resize((432, 768)).save(f"/tmp/ps_{float(x):05.2f}.png")
        print(T, SEG, FF, FFE); sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS), "-i", "-", "-i", str(VO / "mix.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
    for i in range(len(P)): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait(); print(OUT, T)
