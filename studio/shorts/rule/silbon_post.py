"""Cuts, titles, whistle meter and sound of Horror 01.  python silbon_post.py [frames folder] [out.mp4]
SND=1 only the sound, STILL=3,8 only those pictures. All sound is made here, nothing is sampled."""
import sys, os, pathlib; HH = pathlib.Path(__file__).resolve().parent; sys.path.insert(0, str(HH.parent / "who"))
import edit; from edit import *
av = sys.argv; FRM = av[1] if len(av) > 1 else "/home/user/bl/silbon"; OUT = av[2] if len(av) > 2 else str(ST / "out/rule/whistler.mp4")
LEN = dict(hook=4.2, cab=4.4, far=2.6, stall=3.6, trunks=5.4, bone=3.2, reveal=3.8, scream=1.15, key=2.8, chase=4.6, grab=2.6, monster=3.5, roar=1.4, wake=2.6, bark=2.7, pour=1.9, burn=4.4, land=3.3, quiet=6.7, nextone=2.4)
start(FRM, LEN); 
CUT = dict(cab=(0, 91), far=(0, 55), stall=(8, None))      # the way to the danger, tightened: real numbers from the channel show viewers leave while the scene is being set
[play(s, *CUT.get(s, ())) for s in LEN]; TOT = now(); g = SEG
def cap(s, a, b, txt, y, z): CAP.append((g[s] + a, g[s] + b, txt, y, z))
cap("hook", .10, 2.05, "LOUD WHISTLE?|*HE'S FAR.*", 440, 112); cap("hook", 2.15, 4.2, "QUIET WHISTLE?|*HE'S BEHIND YOU.*", 440, 104)
cap("far", .35, 2.6, "LOUD. *SAFE.*", 1470, 128); cap("trunks", .45, 2.3, "QUIETER...", 1450, 112); cap("trunks", 2.75, 5.4, "*QUIETER...*", 1450, 100)
cap("quiet", 1.0, 2.75, "LOUD. *SAFE.*", 1370, 128); cap("quiet", 3.55, 5.85, "CAN YOU|*STILL HEAR HIM?*", 1380, 112)
cap("nextone", .10, 1.28, '"AM I|PRETTY?"', 440, 128); cap("nextone", 1.34, 2.36, "NEXT RULE:|*DON'T ANSWER.*", 440, 104)
# the whistle: (shot, second, loudness on the meter 0..7, gain, closeness)
WH = [("hook", .10, 7, 1., 0), ("hook", 2.15, 1, .10, .8), ("cab", 1.25, 7, 1., 0), ("far", .15, 7, 1., 0), ("stall", 1.35, 5, .50, .2), ("trunks", .30, 3, .24, .4), ("trunks", 2.70, 2, .13, .7), ("bone", .95, 1, .075, .9), ("reveal", .45, 1, .055, 1.), ("quiet", .75, 7, 1., 0), ("quiet", 2.95, 3, .26, .5), ("quiet", 4.55, 1, .06, 1.)]
NOTE = .27; PH = 7 * NOTE
# ---- meter: the same information for people who watch without sound ----
METER = [("hook", 0, "hook", 4.2), ("cab", 1.25, "bone", 3.2), ("reveal", 0, "reveal", 2.5), ("quiet", .75, "quiet", 6.05)]
def meter(im, t):
    if not any(g[a] + x <= t < g[b] + y for a, x, b, y in METER): return
    L = 0; tw = 9
    for s, a, l, *_ in WH:
        if g[s] + a <= t: L, tw = l, t - g[s] - a
    x0, y0, w, gap = 318, 300, 46, 12; ov = Image.new("RGBA", (560, 150)); d = ImageDraw.Draw(ov); live = tw < PH; n = int(tw / NOTE) if live else -1; col = "#FFD52E" if L >= 5 else "#FF9A2E" if L >= 3 else "#FF3B2E"
    d.ellipse((6, 92, 46, 124), fill="white", outline="#12101A", width=5); d.rectangle((38, 28, 47, 110), fill="white", outline="#12101A", width=2); d.polygon([(38, 28), (74, 46), (74, 66), (38, 50)], fill="white", outline="#12101A")
    for i in range(7):
        h = 34 + i * 13; on = i < L and (tw < PH + .5 or L > 1 or int(t * 4) % 2 == 0); b = 10 if live and i == n % 7 and on else 0; x = 92 + i * (w + gap); d.rounded_rectangle((x, 126 - h - b, x + w, 126), 9, fill=col if on else (18, 16, 26, 150), outline="#12101A", width=6)
    im.paste(ov, (x0 - 60, y0 - 150), ov)
base_frame = edit.frame
def frame(i):
    im = base_frame(i); meter(im, i / FPS); return im
edit.frame = frame
# ================= sound =================
TAU = 2 * np.pi; hz = lambda m: 440 * 2 ** ((m - 69) / 12); R_ = np.random.default_rng(12)
env = lambda x, d, a=60, r=20: np.minimum(1, x * a) * np.minimum(1, np.maximum(0, d - x) * r)
def mixin(y, a, q, v=1.):
    a = int(a * SR); n = min(len(q), len(y) - a)
    if n > 0 and a >= 0: y[a:a + n] += v * q[:n]
def room(y, d=2.6, wet=.5, lo=250, hi=6000, seed=1):
    r = np.random.default_rng(seed); x = tt(d); ir = bp(r.standard_normal(len(x)), lo, hi) * np.exp(-x * 5.5 / d) * np.minimum(1, x * 90); n = len(y) + len(ir); w = np.fft.irfft(np.fft.rfft(y, n) * np.fft.rfft(ir, n), n); return np.pad(y, (0, len(ir))) * (1 - wet * .4) + wet * nm(w) * np.abs(y).max()
def whistle(close=0.):
    """do re mi fa sol la si. far: big and echoing. close: dry, all breath, at your ear"""
    d = PH + .15; x = tt(d); m = np.array([84, 86, 88, 89, 91, 93, 95]); k = np.minimum(6, (x / NOTE).astype(int)); u = x / NOTE - k; pv = m[np.maximum(0, k - 1)]; f = pv + (m[k] - pv) * np.minimum(1, u / .28) ** .6; f = f + .22 * np.sin(TAU * 5.6 * x) * np.minimum(1, u * 1.2) + .10 * bp(R_.standard_normal(len(x)), 1, 9) / .02 * .02
    p = TAU * np.cumsum(hz(f)) / SR; a = (.35 + .65 * np.minimum(1, u * 9)) * (1 - .55 * np.maximum(0, u - .75) / .25) * env(x, d, 25, 7); y = (np.sin(p) + .10 * np.sin(2 * p) + .03 * np.sin(3 * p)) * a; br = bp(nz(d), 1500, 6500); br = nm(br) * a * (.10 + .55 * close); y = nm(y + br); return room(y, 3.2, .75 * (1 - close) + .04, 500, 5000)
def pluck(m, d=1.1, b=1.):
    x = tt(d); f = hz(m); return sum(np.sin(TAU * f * h * (1 + .0003 * h * h) * x + h) * np.exp(-x * (3.2 + 1.7 * h)) * abs(np.sin(h * .62)) / h ** (.75 / b) for h in range(1, 13) if f * h < 16000) * np.minimum(1, x * 500)
_pl = {}
def pk(m, d=1.1, b=1.):
    if (m, d, b) not in _pl: _pl[m, d, b] = pluck(m, d, b)
    return _pl[m, d, b]
def maraca(d=.07, v=1.): x = tt(d); return nm(bp(nz(d), 4500, 14000)) * np.sin(np.pi * np.minimum(1, x / d)) ** 2 * v
def joropo(d, bpm=208, key=0, minor=True, lead=True, drums=True, seed=0):
    """own tune on the plains' pattern: harp, cuatro and maracas, three against two"""
    e = 60 / bpm / 2 * 1.0; y = np.zeros(int((d + 1.5) * SR)); s = 0 if minor else 1; ch = [(45, (57, 60 + s, 64)), (50, (57, 62, 65 + s)), (40, (56, 59, 64)), (45, (57, 60 + s, 64))]
    ml = [[76, 0, 72 + s, 76, 81, 0], [77 + s, 76, 77 + s, 81, 77 + s, 74], [76, 74, 71, 68, 71, 74], [72 + s, 71, 72 + s, 76, 0, 76], [81, 0, 84 + s, 81, 76, 0], [86, 84 + s, 81, 77 + s, 81, 77 + s], [80, 83, 80, 76, 74, 71], [69, 0, 69, 0, 81, 0]]; x = tt(.22); bass = np.sin(TAU * (52 * x + 1.8 * (1 - np.exp(-x * 30)))) * np.exp(-x * 13); wood = lambda f: np.sin(TAU * f * tt(.06)) * np.exp(-tt(.06) * 60)
    for b in range(int(d / (6 * e)) + 1):
        r, c = ch[(b + seed) % 4]; m8 = ml[(b + seed) % 8]
        for k in range(6):
            a = (b * 6 + k) * e; k in (0, 3) and mixin(y, a, pk(r + key + (7 if k else 0), 1.1, .8), .55); k in (2, 4, 1, 5) and [mixin(y, a + j * .006, pk(q + key, .5, 1.3), .12 if k in (1, 5) else .20) for j, q in enumerate(c)]
            if lead and m8[k]: mixin(y, a, pk(m8[k] + key, .9, 1.4), .34)
            if drums: k % 2 == 0 and mixin(y, a, bass, .5 if k else .85); mixin(y, a, maraca(.06), .20 if k in (0, 3) else .11); mixin(y, a + e / 2, maraca(.04), .07); k in (2, 5) and mixin(y, a, wood(760), .16)
    return np.tanh(y[:int(d * SR)] * .9) * env(tt(d)[:int(d * SR)], d, 200, 14)
def drone(d, m=33, dark=1., seed=0):
    x = tt(d); r = np.random.default_rng(seed); y = sum(np.tanh(2 * np.sin(TAU * hz(m + q) * x * (1 + o) + r.uniform(0, 6))) * a for q, o, a in ((0, .0, 1), (0, .004, .9), (12, -.003, .4), (7, .002, .3), (13, .001, .16))); y = bp(y, 30, 420 / dark) * (1 + .3 * np.sin(TAU * .31 * x + seed)); return nm(y + .5 * bp(nz(d), 60, 260)) * env(x, d, 2.5, 3)
def cluster(d, lo=64, n=9, rise=0., seed=0, trem=13.):
    """a hall of nervous violins"""
    x = tt(d); r = np.random.default_rng(seed); y = np.zeros(len(x))
    for i in range(n): f = hz(lo + i * 1.03 + r.uniform(-.2, .2) + rise * (x / d) ** 1.6) * (1 + .006 * np.sin(TAU * r.uniform(5, 7) * x + i)); p = np.cumsum(f) / SR + r.uniform(); y += (2 * (p % 1) - 1) * (.6 + .4 * np.sin(TAU * trem * x + i))
    return nm(bp(y, 350, 5200))
def sting(d=1.6, lo=62): x = tt(d); return nm(cluster(d, lo, 11, 0, 3, 16) * np.exp(-x * 2.0) + 1.2 * np.sin(TAU * (41 * x + 2.6 * (1 - np.exp(-x * 20)))) * np.exp(-x * 2.6) + .6 * nm(bp(nz(d), 60, 5000)) * np.exp(-x * 16))
def brass_(m, d): x = tt(d); p = TAU * hz(m) * x; b = np.minimum(1, x * 12) * np.exp(-x * .9); return sum(np.sin(k * p + .2 * k) / k ** (1.7 - .8 * b) for k in range(1, 14)) * env(x, d, 40, 8)
def choir(ms, d, v=.02): return nm(sum(scream(d, hz(m), hz(m), OO if i % 2 else MA, v, i * 7 + m, 0, .25) for i, m in enumerate(ms)))
def roar(d, f0=62, f1=48, seed=0, big=1.5):
    x = tt(d); v = scream(d, f0 * 1.5, f1, [(520 / big, 120, 1.), (980 / big, 160, .8), (2300 / big, 350, .5)], .06, seed, 0, .9); v2 = scream(d, f0 * 2.27, f1 * 1.9, [(640 / big, 130, 1.), (1250 / big, 200, .7)], .09, seed + 5, 0, .8); return nm(np.tanh(2.2 * (v * (1 + .7 * np.sin(TAU * 31 * x)) + .6 * v2)) + .35 * nm(bp(nz(d), 60, 900)) * np.exp(-x * 1.5))
def growl(d, f=44, seed=0): x = tt(d); return nm(bp(np.maximum(0, np.sin(TAU * np.cumsum(f * (1 + .1 * np.sin(TAU * 3 * x + seed))) / SR)) ** 9 + .1 * nz(d), 90, 1100) * env(x, d, 4, 4))
def clack(f=900, d=.16, seed=0): x = tt(d); r = np.random.default_rng(seed); return nm(sum(np.sin(TAU * f * h * x) * np.exp(-x * k) for h, k in ((1, 38), (1.58, 48), (2.41, 60), (3.3, 80))) + .5 * nm(bp(nz(d), 1200, 9000)) * np.exp(-x * 130))
def bones(d, n, seed=0, lo=500, hi=1700):
    y = np.zeros(int((d + .3) * SR)); r = np.random.default_rng(seed); [mixin(y, r.uniform(0, d), clack(r.uniform(lo, hi), .14, i), r.uniform(.2, 1)) for i in range(n)]; return nm(y)
def creak(d, f0=90, f1=160, seed=0): x = tt(d); f = f0 + (f1 - f0) * np.sin(np.pi * x / d); p = np.cumsum(f * (1 + .25 * bp(R_.standard_normal(len(x)), 1, 14) / .02 * .1)) / SR; return nm(bp((p % 1 < .08) * 1., 500, 2600) * np.sin(np.pi * x / d) ** .7)
def step(big=1.): x = tt(1.); return nm(np.sin(TAU * (34 * x + 1.7 * (1 - np.exp(-x * 24)))) * np.exp(-x * 5) + .4 * nm(bp(nz(1.), 80, 900)) * np.exp(-x * 18) + .12 * nm(bp(nz(1.), 1500, 6000)) * np.exp(-x * 11))
def crickets(d, seed=0):
    y = np.zeros(int(d * SR)); r = np.random.default_rng(seed)
    for f, q in ((4300, .62), (3900, .83), (5100, .47)):
        a = r.uniform(0, .4)
        while a < d: 
            for j in range(3): x = tt(.035); mixin(y, a + j * .055, np.sin(TAU * f * x) * np.sin(np.pi * x / .035) ** 2, r.uniform(.4, 1))
            a += q * r.uniform(.9, 1.15)
    return nm(y + .35 * bp(r.standard_normal(len(y)), 200, 900) / 1)
def motor(d, r0, r1, c=1.): return B.engine(d, r0, r1, c)
def crank(d): x = tt(d); return nm(bp(np.sign(np.sin(TAU * 74 * x + 3 * np.sin(TAU * 8.2 * x))), 120, 2200) * (.35 + .65 * np.maximum(0, np.sin(TAU * 8.2 * x))) * env(x, d, 60, 25) + .2 * nm(bp(nz(d), 800, 5000)) * env(x, d))
def hiss(d): x = tt(d); return nm(bp(nz(d), 2200, 11000) * env(x, d, 6, 1.6) * (1 + .3 * np.sin(TAU * 4 * x)))
def yip(seed=0, f=760, d=.15): x = tt(d); k = x / d; p = TAU * np.cumsum(f * (1 + .55 * np.sin(np.pi * np.minimum(1, k * 1.5)) - .35 * k)) / SR; y = np.tanh(2.4 * (np.sin(p) + .5 * np.sin(2 * p + .5))) + .35 * nz(d); return room(nm(bp(y, 600, 4200) * np.minimum(1, x * 160) * np.exp(-(k ** 2) * 3.5)), .5, .18)
def heart(d, bpm):
    y = np.zeros(int((d + .5) * SR)); x = tt(.3); b = np.sin(TAU * (48 * x + 1.2 * (1 - np.exp(-x * 30)))) * np.exp(-x * 16)
    for i in range(int(d * bpm / 60) + 1): mixin(y, i * 60 / bpm, b, 1); mixin(y, i * 60 / bpm + .17, b, .6)
    return y[:int(d * SR)]
def fire_(d): x = tt(d); return nm(bp(nz(d), 60, 1400) * (1 + .6 * np.sin(TAU * 17 * x) * bp(R_.standard_normal(len(x)), 1, 12) / .02 * .3) * env(x, d, 25, 8) + .35 * bp(nz(d), 1500, 9000) * env(x, d, 12, 6))
def boil(d): x = tt(d); y = np.zeros(len(x)); a = 0; r = np.random.default_rng(2); \
    [mixin(y, u, np.sin(TAU * r.uniform(280, 620) * (1 + 3.5 * tt(.06)) * tt(.06)) * np.sin(np.pi * tt(.06) / .06) ** 2, r.uniform(.3, 1)) for u in np.sort(r.uniform(0, d - .07, int(d * 26)))]; return nm(y)
def kettle(d): x = tt(d); f = 700 + 1900 * (x / d) ** 1.4; p = TAU * np.cumsum(f * (1 + .012 * np.sin(TAU * 23 * x))) / SR; return nm((np.sin(p) + .5 * np.sin(1.505 * p)) * env(x, d, 3, 25) + .4 * bp(nz(d), 2500, 9000) * x / d)
def tumble(d, n, seed): 
    y = np.zeros(int((d + .2) * SR)); r = np.random.default_rng(seed)
    for u in r.uniform(0, d, n): f = r.uniform(240, 700); x = tt(.09); mixin(y, u, np.sin(TAU * f * (1 + np.exp(-x * 60)) * x) * np.exp(-x * 55) + .5 * nm(bp(nz(.09), 800, 5000)) * np.exp(-x * 90), r.uniform(.25, .9))
    return nm(y)
def nico(d, f0, f1, seed=0, F=FA, close=0): return scream(d, f0, f1, F, .04, seed, close)
def sound(x):
    put = x.put; at = lambda s, u, y, v, m=False: put(g[s] + u, y, v, m); f_ = lambda s, u, n, d, v: put(g[s] + u, fx(n, d), v)
    for s, a, l, v, c in WH: at(s, a, whistle(c), .62 * v)
    # beds
    put(0, crickets(g["reveal"] - .2, 1), .045); put(g["land"] + .8, crickets(3. + 4.9, 2), .045); put(0, drone(4.4, 33), .20, True); f_("hook", 0, "wind", 4.2, .05)
    at("hook", 0, motor(4.2, 1.5, 1.9), .16); at("hook", 0, sting(1.8, 58), .30); at("hook", 2.12, step(), .6); [at("hook", .55 + i * 2.02, step(), .35) for i in range(2)]; at("hook", 2.1, cluster(2.1, 76, 6, 1.5, 4), .05)
    # cab: radio, then the whistle
    rd = joropo(1.3, 168, 3, False); at("cab", 0, nm(bp(rd, 350, 3800)), .34, True); at("cab", 1.22, nm(bp(nz(.12), 800, 6000)) * np.exp(-tt(.12) * 40), .3); at("cab", 0, motor(4.4, 1.5, 1.6), .13); at("cab", 1.3, nico(.22, 330, 520, 1, OO), .35); at("cab", 1.25, sting(1.4, 60), .28); at("cab", 1.4, drone(3.1, 33, 1, 2), .22, True); at("cab", 3.0, heart(1.4, 84), .35, True); [at("cab", .3 + i * 2.6, growl(.7, 24, i), .05) for i in range(2)]
    at("far", 0, drone(2.7, 33, 1, 3), .24, True); f_("far", 0, "wind", 2.6, .12); at("far", 1.0, creak(.7, 60, 130), .16); at("far", 0, heart(2.6, 84), .22, True)
    # stall
    e = np.concatenate([motor(.75, 1.6, 1.6), motor(1.45, 1.4, .5)]); xx = tt(2.3)[:len(e)]; at("stall", 0, e * (1 - .85 * ((xx > .7) & (np.sin(TAU * 4.1 * xx) > .1))), .30); [at("stall", a, fx("boom", .4), .35) for a in (.85, 1.3, 1.75)]; at("stall", 1.0, hiss(2.6), .16); at("stall", 2.15, creak(.5, 120, 60), .25); [at("stall", 2.5 + i * .24, clack(260, .12), .30) for i in range(3)]; at("stall", 2.2, drone(1.5, 32, 1, 4), .22, True)
    # trunks
    at("trunks", 0, drone(5.5, 32, 1, 5), .24, True); at("trunks", .95, nico(.20, 200, 170, 2, OO), .22); at("trunks", 1.5, nm(bp(nz(.55), 500, 3500)) * np.sin(np.pi * tt(.55) / .55) ** 2, .16); at("trunks", 2.45, creak(.7, 50, 110, 1), .20); at("trunks", 3.17, step(), .85); at("trunks", 3.2, bones(.3, 5, 1), .10); at("trunks", 4.25, creak(.7, 45, 120, 2), .28); at("trunks", 4.93, step(), 1.2); at("trunks", 4.95, bones(.35, 7, 2), .16); at("trunks", 3.2, heart(2.2, 100), .45, True); at("trunks", 3.6, cluster(1.8, 74, 7, 1.2, 6), .05, True); at("trunks", 4.98, inhale(.25, 300, 420), .15)
    # bone
    at("bone", .42, clack(1250, .2, 3), .85); at("bone", .45, nico(.14, 330, 280, 3, OO), .28); at("bone", .86, clack(800, .1, 4), .28); at("bone", 0, drone(3.3, 32, 1, 6), .18, True); at("bone", .2, heart(3.0, 112), .50, True); at("bone", 1.7, inhale(.35, 260, 420), .25); at("bone", 1.95, creak(1.1, 40, 90, 3), .22); at("bone", 1.6, cluster(1.6, 76, 8, 2.5, 7), .09, True)
    # reveal: almost nothing, then everything
    at("reveal", .1, creak(1.0, 50, 110, 4), .26); at("reveal", 1.2, creak(.9, 60, 150, 5), .24); at("reveal", 0, heart(2.45, 126), .45, True); at("reveal", .9, bones(1.2, 9, 5), .07); at("reveal", 1.5, growl(1.05, 36), .13); at("reveal", 2.52, sting(2.0, 60), 1.15); at("reveal", 2.55, roar(1.25, 70, 52, 1), .95); f_("reveal", 2.55, "boom", 1.2, 1.1); at("reveal", 3.25, cluster(.55, 70, 9, 9, 8), .30)
    at("scream", .02, nico(1.05, 430, 700, 4), .80); at("scream", .02, nico(.9, 610, 820, 5), .22); at("scream", .50, clack(700, .2, 6), .3); at("scream", .1, joropo(1.1, 224, 0, True, False), .30, True); [at("scream", .95 + i * .07, clack(200, .05), .2) for i in range(3)]
    # key
    at("key", 0, joropo(2.8, 224, 0, True, False, seed=1), .30, True); [at("key", a, crank(.38), .50) for a in (.30, .95)]; at("key", 1.60, crank(.35), .55); at("key", 1.93, motor(.9, 1.5, 4.2, .6), .62); f_("key", 1.95, "boom", .5, .5); f_("key", 2.1, "screech", .6, .16); at("key", .05, growl(1.8, 40, 2), .20); at("key", .65, nico(.25, 300, 480, 6), .25); at("key", 1.38, nico(.25, 360, 560, 7), .32); at("key", 1.2, step(), .6); at("key", .5, step(), .45)
    # chase
    at("chase", 0, joropo(LEN["chase"] + .62, 224, 0, True), .62, True); at("chase", 0, motor(4.6, 3.6, 4.6), .34); [at("chase", a, step(), .62) for a in np.arange(.12, 4.5, .476)]; [at("chase", .30 + i * .476, bones(.12, 3, i), .10) for i in range(9)]; at("chase", .55, roar(.9, 74, 60, 3), .45); at("chase", 2.75, roar(1.2, 66, 84, 4), .62); at("chase", 1.55, nico(.7, 420, 620, 8), .42); at("chase", 3.6, nico(.8, 500, 680, 9), .36); f_("chase", 1.7, "screech", .5, .10); f_("chase", 0, "wind", 4.6, .12)
    # grab
    at("grab", 0, motor(.66, 4.6, 5.), .4); f_("grab", .60, "crash", 1.1, .80); at("grab", .60, sting(1.3, 57), .55); f_("grab", .66, "screech", 1.0, .30); at("grab", .66, motor(1.95, 5.6, 6.2), .30); at("grab", 1.3, creak(1.2, 60, 210, 7), .40); at("grab", 1.35, cluster(1.25, 60, 9, 7, 9), .20, True); at("grab", 1.4, nico(1.1, 380, 760, 10), .42); at("grab", 1.1, growl(1.4, 38, 4), .28); f_("grab", 1.2, "riser", 1.4, .25)
    # monster
    k = joropo(4.9, 224, 0, True, False, True, 2); at("monster", 0, k, .26, True); at("monster", 0, drone(4.9, 28, .8, 9), .45, True); at("monster", .2, growl(1.0, 40, 5), .3); at("monster", .85, bones(2.6, 60, 9), .42); f_("monster", .85, "whoosh", .8, .5); f_("monster", 1.4, "whoosh", 1.1, .5); f_("monster", 2.2, "whoosh", 1.0, .5); at("monster", 1.0, choir((57, 60, 64, 69), 2.6), .30, True)
    for a, m in ((.85, 33), (1.65, 36), (2.45, 40), (3.1, 41)): at("monster", a, nm(brass_(m, .75) + brass_(m + 7, .75) + .5 * brass_(m + 12, .75)), .42, True); f_("monster", a, "boom", .8, .55)
    at("monster", 2.55, bones(.7, 26, 10, 700, 2200), .55); at("monster", 3.55, roar(1.35, 62, 44, 6, 1.8), 1.15); f_("monster", 3.55, "boom", 1.3, 1.2); at("monster", 3.55, sting(1.3, 58), .55); at("monster", 3.55, choir((57, 61, 64, 68, 70), 1.3), .36, True); at("monster", 3.8, nico(.95, 520, 760, 11), .30)
    # wake: the band stops for the dog
    at("wake", 0, drone(2.6, 32, 1, 11), .16, True); at("wake", 0, growl(2.5, 36, 6), .10); at("wake", .10, growl(.30, 24, 3), .10); at("wake", .36, nm(bp(nz(.5), 700, 5000)) * np.sin(np.pi * tt(.5) / .5), .16); at("wake", .86, clack(330, .12, 8), .6); f_("wake", 1.12, "pop", .12, .85); at("wake", 1.36, fx("tink", .3), .14); at("wake", 1.40, fx("tink", .3), .10); at("wake", 1.66, fx("whoosh", .25), .18); at("wake", 1.95, nm(yip(2, 330, .30)), .16)
    # bark
    at("bark", .42, yip(0), .85); at("bark", .72, yip(1, 700), .75); at("bark", .46, nm(slide(.3, 420, 240)), .20); at("bark", 1.0, fx("wind", .7), .05); [at("bark", a, yip(i + 3, f), .95) for i, (a, f) in enumerate(((1.75, 800), (1.95, 840), (2.15, 890)))]; at("bark", 1.78, nico(.85, 230, 640, 12, OO), .62); at("bark", 1.80, sting(.8, 66), .25); at("bark", 1.9, bones(.6, 14, 12), .20); at("bark", 1.3, snare(.45), .12, True)
    # pour
    at("pour", 0, creak(.5, 80, 200, 9), .30); at("pour", .12, clack(300, .2, 9), .4); at("pour", .10, tumble(1.55, 70, 3), .60); [at("pour", .5 + i * .17, nm(boil(.12)), .20) for i in range(6)]; at("pour", 0, joropo(1.9, 200, 0, True, True, False, 4), .30, True); at("pour", .3, slide(1.2, 900, 300), .10); at("pour", 1.62, nm(np.sin(TAU * np.cumsum(170 * (1 + .8 * np.exp(-tt(.2) * 20))) / SR) * np.exp(-tt(.2) * 14)), .7)
    # burn
    [at("burn", i * .21, nm(bp(nz(.13), 300, 2600)) * np.sin(np.pi * tt(.13) / .13) ** 2, .60) for i in range(3)]; at("burn", .62, nm(np.sin(TAU * np.cumsum(140 + 260 * tt(.22) / .22) / SR) * np.sin(np.pi * tt(.22) / .22)), .75); at("burn", .95, boil(1.1), .50); at("burn", .95, kettle(1.12), .66); at("burn", 1.0, snare(1.05), .34, True); at("burn", 1.5, nico(.55, 170, 420, 13, OO), .35); f_("burn", 1.1, "riser", .95, .30)
    at("burn", 2.05, fire_(1.55), 1.05); at("burn", 2.05, roar(1.5, 90, 150, 8, 1.2), .70); f_("burn", 2.05, "boom", 1., .9); at("burn", 2.05, joropo(1.5, 224, 0, True, True, True, 4), .45, True); at("burn", 2.05, choir((57, 62, 65, 69), 1.5), .30, True); f_("burn", 3.55, "crash", 1.6, 1.3); f_("burn", 3.55, "boom", 1.6, 1.4); at("burn", 3.65, bones(.75, 34, 14), .30)
    # land
    at("land", 0, slide(.40, 1300, 380), .30); f_("land", .42, "crash", 1.0, .80); f_("land", .42, "boom", .9, .9); [at("land", .42 + i * .16, creak(.18, 220 - i * 20, 340, i), .24) for i in range(4)]; at("land", .35, bones(1.3, 34, 15), .42); at("land", .95, yip(7), .55); at("land", 1.25, yip(8, 720), .55); at("land", 1.75, nm(bp(nz(.25), 200, 2400)) * np.exp(-tt(.25) * 22), .42); at("land", 1.3, joropo(2.0, 176, 3, False, True, True, 0), .75, True); [at("land", 1.65 + i * .19, nico(.13, 300 + 25 * (i % 2), 250, 20 + i), .26) for i in range(5)]
    # the last road
    at("quiet", 0, nm(bp(joropo(.85, 168, 3, False), 350, 3800)), .32, True); at("quiet", 0, motor(6.0, 1.5, 1.55) * np.interp(tt(6.0), [0, 4.2, 5.2, 6], [1, .8, .15, .0]), .13); at("quiet", .8, nico(.18, 300, 420, 14, OO), .22); at("quiet", 1.5, nm(bp(nz(.5), 500, 3500)) * np.sin(np.pi * tt(.5) / .5) ** 2, .14); at("quiet", 3.2, drone(2.7, 32, 1, 12), .16, True); at("quiet", 3.9, heart(1.5, 80), .40, True)
    at("quiet", 4.35, fx("pop", .1), .22); at("quiet", 6.04, sting(.66, 63), 1.35); at("quiet", 6.05, roar(.64, 92, 70, 9), 1.15); f_("quiet", 6.05, "boom", .64, 1.1); at("quiet", 6.15, nico(.5, 520, 720, 15), .3)
    # the next one: a music box, a pair of scissors
    [at("nextone", .12 + i * .27, nm(sum(np.sin(TAU * hz(m) * h * tt(1.2)) * np.exp(-tt(1.2) * (3 + 2 * h)) / h for h in (1, 2.76, 5.4))), .30) for i, m in enumerate((81, 82, 77, 76))]; at("nextone", 0, drone(2.4, 30, 1, 21), .30, True); at("nextone", .85, slide(.35, 2400, 5200), .10); at("nextone", 1.34, sting(1.0, 64), .55); at("nextone", 1.40, cluster(.95, 78, 8, 3, 22), .14, True); [at("nextone", 1.64, clack(2600, .16, 9), .75), at("nextone", 1.62, nm(bp(nz(.09), 4000, 14000)) * np.exp(-tt(.09) * 30), .45)]
def close(s, wav):
    """one gain for the whole film, so quiet stays quiet, then a limiter"""
    n = s.n; y = s.s[:n] + s.m[:n] * .85; q = int((g["quiet"] + 5.55) * SR); q2 = int((g["quiet"] + 6.03) * SR); y[q:q2] *= .12; raw = VO / "raw_w.wav"; os.makedirs(VO, exist_ok=True); y = np.tanh(y * .8) / .8; e = int(.012 * SR); a0 = int(g['nextone'] * SR); y[a0:a0 + e] *= np.linspace(.3, 1, e); y[-e:] *= np.linspace(1, 0, e); sf.write(raw, y / np.abs(y).max() * .7, SR, subtype="FLOAT")
    def lufs(p): r = subprocess.run(["ffmpeg", "-i", str(p), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr; k = r[r.rindex("Summary"):]; return float(k.split("I:")[1].split()[0]), k
    v = 0.
    for _ in range(5):
        L = lufs(raw)[0] if _ == 0 else lufs(wav)[0]; v += -14 - L
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-af", f"volume={v}dB,alimiter=limit=0.82:level=false:attack=2:release=60", "-ar", str(SR), str(wav)], check=True)
    print("LUFS", lufs(wav)[1].replace("\n", " ")[:260])
Mix.close = close
if __name__ == "__main__": finish(sound, OUT)
