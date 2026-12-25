"""Shared by every film: timeline, rewinds, titles, sound effects, chase band, final mix. Used by post.py and post02.py"""
import sys, os, json, math, subprocess, importlib.util, pathlib, numpy as np, soundfile as sf, librosa
from PIL import Image, ImageDraw, ImageFont, ImageFilter
H = pathlib.Path(__file__).resolve().parent; ST = H.parent.parent; q = importlib.util.spec_from_file_location("base", H.parent / "smokey/make.py"); av = sys.argv; sys.argv = ["x", "x"]
try: B = importlib.util.module_from_spec(q); q.loader.exec_module(B)
except Exception: pass
sys.argv = av; fx0, nm, bp, nz, tt = B.fx, B.nm, B.bp, B.nz, B.tt
SR = 48000; FPS = 24; VO = ST / "out/who"; FR = pathlib.Path("."); N = {}
# ---- picture list: (shot, frame index as float, mode) ----
P = []; SEG = {}; REW = []; CAP = []; TI = []; NUM = {}
def start(frames, lengths):
    """frames folder, seconds of each shot"""
    global FR; FR = pathlib.Path(frames); N.update({k: round(v * 24) for k, v in lengths.items()})
def now(): return len(P) / FPS
def play(s, a=0, b=None, hold=0, sp=1.):
    b = N[s] if b is None else b; SEG.setdefault(s, len(P) / FPS - a / FPS)
    x = a
    while x < b: P.append((s, int(x), "")); x += sp
    P.extend([(s, b - 1, "")] * hold)
def rew(parts, n, ago0, ago1):
    src = [(s, f) for s, a, b in parts for f in range(a, b)]; t0 = len(P) / FPS
    for i in range(n): k = 1 - (i + 1) / n; k = k ** .8; s, f = src[int(k * (len(src) - 1))]; P.append((s, f, "rew"))
    REW.append((t0, n / FPS, ago0, ago1))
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
def paste(im, t, tm, y, u):
    k = 1 + .55 * math.exp(-13 * u) * math.cos(26 * u) if u >= 0 else 0; k *= min(1, .35 + u * 9); g = tm.resize((int(tm.width * k), int(tm.height * k)), Image.BILINEAR); im.paste(g, (int(540 - g.width / 2), int(y - g.height / 2)), g)
def number(v): return title(f"*{v}* SECONDS|EARLIER", 118, 0)
def ready():
    TI[:] = [(a, b, title(c, z, -3 if i % 2 == 0 else 2.5), y) for i, (a, b, c, y, z) in enumerate(CAP)]; NUM.update({v: number(v) for v in range(0, 31)})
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
# ---- voices, animals and bands made for single films, free to reuse ----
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
class Mix:
    def __init__(s, T): s.n = int(T * SR); s.s = np.zeros(s.n + 4 * SR); s.m = np.zeros(s.n + 4 * SR)
    def put(s, t, y, g, music=False): b = s.m if music else s.s; i = max(0, int(t * SR)); b[i:i + len(y)] += g * y[:len(b) - i]
    def p(s, k, u, name, d, g): s.put(SEG[k] + u, fx(name, d), g)
    def close(s, wav):
        s, m, n, put, o = s.s, s.m, s.n, s.put, s
        raw = VO / "raw.wav"
        for t0, d, *_ in REW:                                  # a rewind plays what was just heard, backwards
            i = int(t0 * SR); L = int(d * SR); src = (s + m)[max(0, i - int(2.6 * SR)):i]; y = np.interp(np.linspace(len(src) - 1, 0, L), np.arange(len(src)), src); s[i:i + L] *= .25; m[i:i + L] = 0; s[i:i + L] += .55 * y + .22 * fx("rewind", d)[:L]; put(t0 + d - .03, fx("stamp", .2), .6)
        y = s[:n] + m[:n]; y = np.tanh(y * .9); e = int(.02 * SR); y[-e:] *= np.linspace(1, .3, e); sf.write(raw, nm(y) * .9, SR)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-af", "loudnorm=I=-14:TP=-1.5:LRA=9,volume=1.6dB,alimiter=limit=0.84:level=false", "-ar", str(SR), str(wav)], check=True)
def finish(sound, out):
    """env SND=1: only the sound. STILL=sec,sec: only those pictures in /tmp"""
    ready(); T = now(); wav = pathlib.Path(out).with_suffix(".wav"); os.makedirs(wav.parent, exist_ok=True); x = Mix(T); sound(x); x.close(wav)
    if os.environ.get("SND"): print(T); return
    if os.environ.get("STILL"):
        for t in os.environ["STILL"].split(","): frame(int(float(t) * FPS)).resize((432, 768)).save(f"/tmp/ps_{float(t):05.2f}.png")
        print(T, SEG); return
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS), "-i", "-", "-i", str(wav), "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "256k", "-shortest", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for i in range(len(P)): p.stdin.write(frame(i).tobytes())
    p.stdin.close(); p.wait(); print(out, T)
