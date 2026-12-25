"""Who started this? 05: the loudest sweet in the world. A cinema, a silent film, and somebody opens a wrapper.
python film05.py still SHOT sec[,sec..]   |   python film05.py render SHOT"""
import os, sys, random, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import kit; from kit import *
import film01 as f1; from film01 import Puffs, Bits, flail, fly, guest, fontset
RED, GOLD = "#D3202F", "#FFC533"
# ---- popcorn ----
def kernels(key, n, rad, seed, part, size=.12):
    """a heap of popcorn as one mesh. part 0: the white, part 1: the buttery hearts"""
    r = random.Random(seed); K = []
    for i in range(n):
        d = V((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1))).normalized() * (rad * r.uniform(.72, 1.05) if n > 1 else 0); K.append((d, [V((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1))).normalized() for _ in range(5)], r.uniform(.8, 1.2) * size))
    def f(b):
        for d, L, z in K:
            if part: [bmesh.ops.create_icosphere(b, subdivisions=1, radius=z * .34, matrix=T(d + q * z * .62)) for q in (L[0] - L[1], L[2])]
            else: [bmesh.ops.create_icosphere(b, subdivisions=2, radius=z * (.56 + .08 * (i % 3)), matrix=T(d + q * z * .55)) for i, q in enumerate(L)]
    return kit._bm(("krn", key, n, rad, seed, part, size), f)
def cream(): return mat("#FFF6DC", .75, coat=0)
def butter(): return mat("#FFC02E", .35)
def heap(seed, n=34, rad=.52, size=.12): return Prop([(kernels("h", n, rad, seed, 0, size), cream(), S(1)), (kernels("h", n, rad, seed, 1, size), butter(), S(1))])
def corn(seed): return kernels("one", 1, 0, seed, 0, 1.)
class Flood:
    """a carpet of heaps that rides on a height field"""
    def __init__(s, xs, ys, seed=1, sz=1.):
        r = random.Random(seed); s.a = [(heap(i % 7), V((x + r.uniform(-.25, .25), y + r.uniform(-.25, .25), 0)), r.uniform(0, 6), r.uniform(.85, 1.25) * sz) for i, (x, y) in enumerate((x, y) for x in xs for y in ys)]
    def put(s, h, spin=0.):
        """h(x, y) -> (place, height) or None"""
        for p, q, ph, z in s.a: k = h(q.x, q.y); p.put(ZERO if k is None else T(k[0]) @ R('X', ph + spin) @ R('Z', ph * 2) @ S(z * k[1], z * k[1], z * k[1]))
def bits(n, seed, t0, src, vel, spread, sz=.12, **k): return [Bits(corn(20 + i), cream() if i < 3 else butter(), n // 4 if i < 3 else n // 5, seed + i, t0, src, vel, spread, 9, .1, sz=sz, **k) for i in range(4)]
# ---- things ----
def seat(c=RED): m = mat(c, .75, coat=.1); g = mat(GOLD, .25, metal=.7); return Prop([(box(1.02, .22, 1.35, .10, 5), m, T((0, .42, 1.05)) @ R('X', -.10)), (box(.92, .80, .22, .09, 5), m, T((0, .0, .52))), (box(.14, .80, .16, .06, 4), g, T((.56, .0, .84))), (box(.14, .80, .16, .06, 4), g, T((-.56, .0, .84))), (box(.10, .66, .8, .03), mat("#5A0F1C", .6), T((.56, .05, .42))), (box(.10, .66, .8, .03), mat("#5A0F1C", .6), T((-.56, .05, .42))), (cyl(24), g, T((0, .28, 1.52)) @ R('X', math.pi / 2 - .1) @ S(.12, .12, .05))])
SEAT_Z = .30; GL = ((.16, -.50, .03), (-.16, -.50, .03)); LEGS = ((.18, -.62, -.12), (-.18, -.62, -.12))
def stripes_v(name, a, b, n=14): return cloth(name, a, lambda d: [d.rectangle((i * 2048 / n, 0, (i + .5) * 2048 / n, 1024), fill=b) for i in range(n)])
def bucket(full=True):
    st = stripes_v("bkt", "#FFFFFF", RED, 12); it = [(lathe(("bkt",), [(0, 0), (.14, 0), (.155, .05), (.20, .30), (.21, .36), (.19, .36), (.18, .30), (0, .29)]), mat("#FFFFFF", .5, img=st), S(1))]
    if full: it += [(kernels("b", 26, .12, 3, 0, .055), cream(), T((0, 0, .36)) @ S(1.35, 1.35, .8)), (kernels("b", 26, .12, 3, 1, .055), butter(), T((0, 0, .36)) @ S(1.35, 1.35, .8))]
    return Prop(it)
def specs(): g = mat(GOLD, .15, metal=.8); return [(tube(("spec",), [V((math.cos(a) * .108, 0, math.sin(a) * .108)) for a in np.linspace(0, 6.35, 40)], .013), g, T((sx * .115, -.285, .315))) for sx in (1, -1)] + [(capsule(.012, .05), g, T((-.025, -.295, .325)) @ R('Y', math.pi / 2))]
def granny():
    w = mat("#F1EEF7", .85, coat=0); p = Pin(3, cloth("gran", "#9B5DE5", lambda d: [d.ellipse((x - 26, y - 26, x + 26, y + 26), fill="#FFD6F0") for x in range(40, 2048, 150) for y in range(60 + (x // 150 % 2) * 75, 1024, 150)]), hair=bun("#F1EEF7") + specs(), nose=(.06, .13), gown=True, sleeve="#9B5DE5", brow="#D8D3E6", eyes=1.05)
    p.attach([(sphere(16), mat("#FFFFFF", .15, coat=1.), T((.21 * math.cos(a), -.02 + .21 * math.sin(a), 1.04 - .03 * math.sin(-a))) @ S(.038)) for a in np.arange(3.3, 6.2, .24)], "b"); return p
def wig(): return Prop([(a, b, c) for a, b, c in quiff("#C8611C")])
def man(): return Pin(0, cloth("mann", "#19A974", lambda d: [d.rectangle((0, y, 2048, y + 50), fill="#FFE156") for y in range(160, 1024, 190)]), hair=[], nose=(.075, .19), sleeve="#19A974", legs="#2B3A67", brow="#C8611C", eyes=1.1)
def paperhat(): return [(box(.46, .30, .17, .02), mat("#FFFFFF", .6), T((0, .02, .57)) @ R('Y', .10)), (box(.47, .31, .05, .01), mat(RED, .5), T((0, .02, .53)) @ R('Y', .10))]
def seller(): return Pin(2, stripes_v("sell", "#FFFFFF", RED, 26), hair=hair_cap("#2A1710") + paperhat(), nose=(.05, .22), sleeve="#FFFFFF", legs="#22242E", bow=RED, tash="#2A1710", brow="#2A1710")
class Candy:
    """a sweet in a paper twist: u 0 closed, 1 open"""
    def __init__(s): w = stripes_v("cand", "#FFFFFF", "#FF3D8B", 10); s.b = add(sphere(32), mat("#FFFFFF", .15, coat=1., img=None)); s.c = add(tube(("cs",), [V((.09 * math.cos(a) * math.cos(a / 9 - 1.4), .09 * math.sin(a), .09 * math.sin(a / 9 - 1.4))) for a in np.linspace(0, 25, 160)], .018), mat("#FF3D8B", .2, coat=1.)); s.w = [add(pleats(("twist",), .015, .13, 0, .15, 7, .035, 84, 5), mat("#FF3D8B", .12, metal=.35, coat=1.)) for _ in "12"]
    def put(s, a, b, u=0., z=1.):
        """between two hands"""
        a, b = V(a), V(b); c = (a + b) / 2; Q = T(c) @ (b - a).to_track_quat('Z', 'Y').to_matrix().to_4x4(); put(s.b, Q @ S(.085 * z, .085 * z, .10 * z)); put(s.c, Q @ S(1.02 * z)); L = max(.10, (b - a).length / 2 - .06)
        for i, o in enumerate(s.w): sg = 1 if i else -1; put(o, Q @ T((0, 0, sg * .085 * z)) @ (S(1) if i else R('X', math.pi)) @ S(1.15 * z, 1.15 * z, z * L / .15))
    def hide(s): [put(o, ZERO) for o in [s.b, s.c] + s.w]
class Cart:
    """popcorn machine: red box on wheels, glass room, roof with a sign, a lever and a dial"""
    def __init__(s, sign=True):
        r, g, w = mat(RED, .3, coat=.8), mat(GOLD, .2, metal=.75), mat("#FFFFFF", .4); s.p = Prop([(box(1.7, 1.1, 1.0, .06, 4), r, T((0, 0, .75))), (box(1.8, 1.2, .10, .03), g, T((0, 0, 1.27))), (box(1.8, 1.2, .10, .03), g, T((0, 0, 2.62))), (box(1.6, 1.0, .5, .08, 4), r, T((0, 0, 2.90))), (box(1.0, .1, .5, .03), w, T((0, -.56, .78)))] + [(cyl(16), g, T((x, y, 1.95)) @ S(.045, .045, 1.32)) for x in (-.84, .84) for y in (-.54, .54)] + [(cyl(40), mat("#22242E", .5), T((x, -.62, .30)) @ R('X', math.pi / 2) @ S(.30, .30, .08)) for x in (-.6, .6)] + [(cyl(32), g, T((x, -.67, .30)) @ R('X', math.pi / 2) @ S(.12, .12, .06)) for x in (-.6, .6)] + [(cyl(40), g, T((0, -.40, 3.42)) @ R('X', math.pi / 2) @ S(.40, .40, .16)), (cyl(40), w, T((0, -.47, 3.42)) @ R('X', math.pi / 2) @ S(.34, .34, .08))] + [(sphere(16), mat(c, .4, emit=.6), T((.25 * math.cos(a), -.52, 3.42 + .25 * math.sin(a))) @ S(.045, .02, .045)) for a, c in ((3.6, "#36C75A"), (2.6, "#36C75A"), (1.57, "#FFC533"), (.5, "#FF2A2A"), (-.4, "#FF2A2A"))] + [(cyl(40, .75), mat("#C9CED8", .15, metal=.9), T((-.25, .1, 2.35)) @ S(.26, .26, .30))])
        gl = mat("#DDF3FF", .02, coat=1., alpha=.13); s.gl = [(add(box(1.6, .02, 1.26, 0), gl), T((0, -.55, 1.95))), (add(box(.02, 1.0, 1.26, 0), gl), T((.84, 0, 1.95))), (add(box(.02, 1.0, 1.26, 0), gl), T((-.84, 0, 1.95)))]
        s.t = text("POPCORN", mat("#FFFFFF", .4, emit=.5), S(1), .30, .012); s.ht = text("HOT!", mat(RED, .4), S(1), .40, .01); s.nd = add(box(.045, .03, .26, 0), mat("#22242E", .4)); s.lv = Prop([(cyl(16), mat("#C9CED8", .15, metal=.9), T((0, 0, .22)) @ S(.03, .03, .46)), (sphere(24), mat("#22242E", .2, coat=1.), T((0, 0, .48)) @ S(.085))]); s.hp = [(heap(30 + i, 34, .34, .075), V(((i % 5 - 2) * .30, (i // 5 - 1) * .30, 0))) for i in range(15)]
    def put(s, M, fill=.35, lever=0., need=0., glass=True, brk=None):
        """lever 0 up .. 1 down, brk: matrix of the lever once it has snapped"""
        s.p.put(M); [put(o, M @ c if glass else ZERO) for o, c in s.gl]; put(s.t, M @ T((0, -.52, 2.92)) @ R('X', math.pi / 2)); put(s.ht, M @ T((0, -.62, .77)) @ R('X', math.pi / 2)); put(s.nd, M @ T((0, -.54, 3.42)) @ R('Y', -1.7 + 3.2 * min(1, need) + (need > 1) * .1) @ T((0, 0, .10))); s.lv.put(M @ T((1.0, -.2, 1.15)) @ R('Y', .35) @ R('X', .2 + 1.6 * lever) if brk is None else brk)
        for i, (h, p) in enumerate(s.hp): z = 1.34 + 1.12 * fill * (.75 + .25 * math.sin(i * 2.1)); h.put(M @ T((p.x, p.y, z - .28)) @ S(1, 1, .4 + fill * .9) if fill > .02 else ZERO)
def purse(): return Prop([(sphere(40), mat("#FF5DB1", .35, coat=.6), S(.30, .20, .24)), (box(.42, .10, .06, .02), mat(GOLD, .2, metal=.7), T((0, 0, .20))), (sphere(16), mat(GOLD, .15, metal=.8), T((0, -.05, .25)) @ S(.05)), (tube(("bagh",), [V((.17 * math.cos(a), 0, .2 + .26 * math.sin(a))) for a in np.linspace(0, math.pi, 24)], .022), mat(GOLD, .2, metal=.7), S(1))])
BAG = T((0, -.52, .30)) @ S(.82)
# ---- places ----
def street(title="SILENCE"):
    wl, g, wh = mat("#E8476A", .7), mat(GOLD, .2, metal=.7), mat("#FFF8E8", .5); add(box(80, 60, .2, 0), mat("#5B5F86", .8), T((0, -10, -.12))); add(box(40, 5.0, .16, .03), mat("#C9C3DA", .7), T((0, 3.3, .02)))
    for i in range(9): add(box(.35, 2.0, .02, 0), mat("#FFFFFF", .7), T((-10 + i * 2.6, -7.5, 0)) @ R('Z', math.pi / 2))
    Y = 6; D = 3.0
    for sx in (1, -1): add(box(6, .6, 10, 0), wl, T((sx * (D + 3), Y, 5))); add(box(.5, .9, 3.9, .05), g, T((sx * (D + .1), Y - .1, 1.95))); add(box(6.2, .8, .9, .03), mat("#7A2BC9", .5), T((sx * (D + 3.2), Y - .1, .45))); [add(box(1.5, .1, 2.2, .04), mat(c, .4), T((sx * (4.35 + i * 1.9), Y - .36, 2.3))) for i, c in enumerate(("#2EC4B6", "#FFB03A", "#8E5BFF"))]; [add(box(1.65, .06, 2.35, .04), g, T((sx * (4.35 + i * 1.9), Y - .33, 2.3))) for i in range(3)]; [add(sphere(24), mat("#FFFFFF", .3, emit=.4), T((sx * (4.35 + i * 1.9), Y - .44, 2.5)) @ S(.42, .05, .42)) for i in range(3)]
    add(box(2 * D + .1, .6, 6.2, 0), wl, T((0, Y, 7.0))); add(box(14, 6, .2, 0), mat("#8E1226", .8), T((0, Y + 3.5, 4.1))); add(box(14, .2, 5, 0), mat("#C81E3A", .7), T((0, Y + 6, 2)))
    add(box(7.6, 2.2, 1.5, .08), wh, T((0, Y - 1.2, 4.95))); add(box(7.9, 2.4, .16, .04), g, T((0, Y - 1.2, 5.75))); add(box(7.9, 2.4, .16, .04), g, T((0, Y - 1.2, 4.16))); text(title, mat("#22242E", .4), T((0, Y - 2.32, 4.93)) @ R('X', math.pi / 2), 1.05, .02)
    for i in range(20): [add(sphere(16), mat("#FFE28A", .3, emit=3.2), T((-3.8 + i * .4, Y - 2.42, z)) @ S(.075)) for z in (5.75, 4.16)]
    add(box(1.5, .8, 5.2, .1), mat("#7A2BC9", .5), T((0, Y - .7, 8.4))); 
    for i, ch in enumerate("CINEMA"): text(ch, mat("#FFE28A", .3, emit=1.6), T((0, Y - 1.13, 10.45 - i * .80)) @ R('X', math.pi / 2), .82, .05)
    for i, (x, h, c) in enumerate(((-13, 9, "#3E7CC9"), (13, 11, "#F2A24A"), (-20, 14, "#6A4BC4"), (20, 8, "#3FB5A5"))):
        add(box(7.6, 5, h, .05), mat(c, .7), T((x, Y + 1.5, h / 2))); it = [(0, 0)]; it.clear(); [window(it, T((x + dx, Y - 1.02, z)), 1.0, 1.4, "#FFFFFF", (dx + z) % 3 > 1) for dx in (-2.2, 0, 2.2) for z in np.arange(2.2, h - 1, 2.4)]; group(it, S(1))
    for x in (-5.6, 5.6): group([(cyl(20, .8), mat("#2B2E4A", .4), T((0, 0, 2.2)) @ S(.09, .09, 4.4)), (sphere(), mat("#FFF0B8", .3, emit=2.5), T((0, 0, 4.6)) @ S(.32))], T((x, 1.6, 0)))
    for i, (p, s_) in enumerate((((-14, 60, 26), 4), ((13, 60, 33), 4.5), ((2, 64, 42), 3.6))): cloud(p, s_, i)
EVE = ("#3B6BFF", "#FFC2D6"); ESUN = (.42, .72, -.55)
def hall(front=0, rows=3, n=7, cam_side=True):
    """seen from the screen: rows of red seats, purple walls, gold lamps. people(t) moves the audience"""
    wl, g = mat("#6A2FB5", .7), mat(GOLD, .2, metal=.75); add(box(30, 30, .2, 0), mat("#8E1530", .85, coat=0), T((0, 5, -.1))); add(box(22, .4, 11, 0), wl, T((0, 9.2, 5.5))); [add(box(.4, 24, 11, 0), wl, T((sx * 6.2, 0, 5.5))) for sx in (1, -1)]
    [add(box(.16, .2, 9, .02), g, T((x, 8.95, 4.5))) for x in np.arange(-5.4, 5.5, 1.8)]; add(box(22, .3, .22, .03), g, T((0, 8.9, 3.0)))
    for x in (-3.6, 0, 3.6): add(sphere(), mat("#FFE28A", .3, emit=2.6), T((x, 8.7, 4.6)) @ S(.34, .2, .42)); add(cyl(24, .6), g, T((x, 8.72, 4.1)) @ S(.2, .2, .25))
    add(box(1.7, .3, 1.0, .06), mat("#22242E", .4), T((-1.8, 8.9, 6.3))); add(cyl(32), mat("#FFFFFF", .3, emit=6), T((-1.8, 8.72, 6.3)) @ R('X', math.pi / 2) @ S(.24, .24, .06))
    A = []
    for r in range(1, rows + 1):
        z = .55 * r; y = front + 1.75 * r; add(box(13, 1.76, z, .02), mat("#A81D3B", .85, coat=0), T((0, y + .1, z / 2)))
        for i in range(n):
            x = (i - (n - 1) / 2) * 1.32 + (.45 if r % 2 else 0) - .2; q = seat(); q.put(T((x, y, z)))
            if (i * 3 + r * 5) % 7 != 0 and len(A) < 14: A.append((guest((i * 2 + r * 3) % 9), V((x, y, z)), i + r * 1.7))
    area((0, -7, 6), (0, 3, 1.2), 5, 900, "#FFF1DC"); area((-5, -2, 7), (0, 3, 1), 3, 420, "#FF9CD6"); area((4.5, 6, 7), (0, 2, 1), 3, 380, "#FFD27A"); return A
def sit(P, p, yaw=0, **k): k.setdefault('feet', LEGS); P.pose((p[0], p[1] - .06, p[2] + SEAT_Z), yaw, hip=-.10, **k)
def shush(): return ((.05, -.42, 1.17), (-.42, -.30, .72))
REST = ((.40, -.38, .66), (-.40, -.38, .66))
# 1 ------------------------------------------------------------------------------------------
def flood():
    scene(sun=ESUN, sky=EVE); fontset(); street(); fl = Flood(np.arange(-4.9, 5, .70), np.arange(0, 13, .62), 3, 1.18); g, m, s = granny(), man(), seller(); sg, sm = seat(), seat(); ct = Cart(); fs = [guest(i) for i in (1, 6, 0, 8, 4, 3)]; B = bits(110, 5, -.35, (0, 3.2, 3.4), (0, -2.8, 6.0), (3.4, 1.4, 1.8), .14, floor=.06, spreadp=1.6, jit=1.6, spin=9); cd = Candy(); w = wig(); bk = bucket()
    area((0, 8, 3.6), (0, 0, 1), 4, 500, "#FFD27A")
    def yf(t): return lerp(.7, -5.2, 1 - (1 - cl(t / 2.1)) ** 2.2)
    def H(x, s_, t): W = 2.7 + 2.3 * cl((6 - (yf(t) + s_)) / 7); e = 1 - cl(abs(x) / W) ** 3; return max(0, (1.75 * cl(s_ / 1.7) ** .55 + .75 * math.exp(-((s_ - 2.2) / 1.1) ** 2) * (1 - ss(1.2, 2.2, t))) * e + .10 * math.sin(2.2 * x + 3 * s_ - 7 * t) * (1 - ss(1.4, 2.2, t)))
    def pose(t):
        F = yf(t); mv = 1 - .78 * ss(1.5, 2.2, t); sq = lambda x, y: (x * (.56 + .44 * cl((6 - (F + y)) / 6)) if F + y > 0 else x)
        fl.put(lambda x, y: (V((sq(x, y), F + y, H(x, y, t) - .32)), 1.) if H(x, y, t) > .12 else None, spin=3 * (F - .7) * -.35); up = lambda x, s_: V((x, F + s_, H(x, s_, t))); bob = .12 * math.sin(9 * t) * mv
        a = up(-.95, 2.7); Mg = T(a + V((0, 0, bob - .15))) @ R('X', .10 * math.sin(8 * t) * mv + .06) @ R('Y', .05 * math.sin(6 * t) * mv); sg.put(Mg); chew_ = math.sin(15 * t); g.pose(root=Mg @ T((0, -.06, SEAT_Z)), hip=-.10, feet=GL, arms=((.34, -.42, .95), (-.34, -.42, .95)), smile=1, mouth=(.05, .07 + .05 * chew_), look=(.0, .1) if t < 2.0 else (-.7, 0), head=(0, 0, .06 * math.sin(7 * t)), brow=(.4, .3), blink=1 if 1.2 < t < 1.32 else 0); cd.hide()
        b = up(.62, 2.5); Mm = T(b + V((0, 0, -bob - .15))) @ R('X', .14 * math.sin(8 * t + 1) * mv) @ R('Y', -.08 * math.sin(7 * t) * mv - .1); sm.put(Mm); m.pose(root=Mm @ T((0, -.06, SEAT_Z)), hip=-.10, feet=LEGS, arms=flail(t, 1, 4) if t < 2.0 else ((.52, -.2, .5), (-.52, -.2, .5)), mouth=(.8, 1) if t < 2.1 else (0, .16), smile=-1, eye=1.3 if t < 2.1 else 1.05, brow=(1, -.8), look=(0, 0) if t < 2.2 else (.8, .1), head=(.2 * math.sin(6 * t) * mv + .35 * ss(2.1, 2.3, t), 0, 0)); w.put(ZERO)
        c = up(2.45, 3.6); Mc = T(c + V((0, 0, bob * .8 - .75))) @ R('Z', -.25) @ R('Y', .10 * math.sin(6 * t + 2) * mv + .10) @ R('X', .08 * math.sin(7 * t) * mv); ct.put(Mc, 1., 1, 1.1, False, ZERO); d = up(-2.5, 3.7); s.pose(d + V((0, 0, .1 - bob)), .3, hip=-.05, lean=(.1 * math.sin(7 * t) * mv, .12 * math.sin(9 * t) * mv), arms=((.62, -.2, 1.45 + .15 * math.sin(12 * t) * mv), (-.62, -.2, 1.45 - .15 * math.sin(12 * t) * mv)), mouth=(.8, 1) if t < 2.2 else (.2, .3), eye=1.25, brow=(1, -.6), look=(.3, 0)); ct.lv.put(s.QL)
        for i, (P, x, s_) in enumerate(zip(fs, (-1.85, 1.75, -.2, -3.1, 3.3, 1.95), (4.9, 5.6, 5.4, 6.4, 5.9, 1.7))):
            q = up(x, s_) + V((0, 0, -.95 + .14 * math.sin(8 * t + i * 1.3) * mv - (.35 if i == 5 else 0))); P.pose(q, .3 * math.sin(i * 2), lean=(.12 * math.sin(7 * t + i) * mv, .1 * math.sin(6 * t + i) * mv), arms=((.42, -.15, 1.75 + .1 * math.sin(11 * t + i)), (-.42, -.15, 1.75 - .1 * math.sin(11 * t + i))) if t < 2.3 or i % 2 else ((.5, -.3, 1.0), (-.5, -.3, 1.0)), mouth=(.8, 1) if t < 2.2 else (.3, .35), eye=1.25, brow=(1, -.7), look=(0, .2), blink=1 if 2.4 + .1 * i < t < 2.52 + .1 * i else 0)
        [x.put(t) for x in B]; bk.put(ZERO); k = ss(0, 1.9, t); cam(V((lerp(.5, 0, k), lerp(-7.6, -9.3, k), lerp(1.9, 2.9, k))) + f1.shake(t, 0, .10, 3), V((lerp(-.1, -.05, k), 1, lerp(3.3, 3.0, k))), lerp(29, 30, k), .03 * math.sin(3 * t) * mv)
    return 3.0, pose
# 2 ------------------------------------------------------------------------------------------
def lobby():
    scene(sun=(.5, .7, -.7), power=1.2, sky=("#6FA8FF", "#FFE3EE")); fontset(); wl = mat("#19A5A0", .7); g = mat(GOLD, .2, metal=.7); [add(box(.98, .98, .1, 0), mat("#FFF6E6" if (i + j) % 2 else "#E8476A", .25, coat=.6), T((-6.5 + i, 4 - j, -.05))) for i in range(14) for j in range(14)]
    for sx, w_ in ((-1, 3.0), (1, 6.2)): add(box(w_, .3, 8, 0), wl, T((-1.38 + sx * (1.1 + w_ / 2), 3.6, 4)))
    add(box(2.3, .3, 5, 0), wl, T((-1.38, 3.6, 5.6 + .2))); add(box(3.4, .1, 5, 0), mat("#4A1470", .8), T((-1.38, 6, 2))); [add(box(.16, .4, 3.3, .02), g, T((-1.38 + sx * 1.15, 3.5, 1.6))) for sx in (1, -1)]; add(box(2.5, .4, .16, .02), g, T((-1.38, 3.5, 3.3))); add(box(1.9, .1, .62, .04), mat("#22242E", .4), T((-1.38, 3.4, 3.9))); text("SCREEN 1", mat("#FFE28A", .3, emit=1.5), T((-1.38, 3.33, 3.9)) @ R('X', math.pi / 2), .32, .01)
    add(box(18, .1, .9, 0), mat("#0E6E72", .6), T((2.4 + 5.5, 3.42, .45))); [(add(box(1.35, .08, 1.95, .03), g, T((x, 3.42, 2.5))), add(box(1.2, .1, 1.8, .02), mat(c, .4), T((x, 3.40, 2.5))), add(sphere(24), mat("#FFFFFF", .4), T((x, 3.35, 2.7)) @ S(.36, .03, .36))) for x, c in ((.6, "#FFB03A"), (2.5, "#8E5BFF"), (4.4, "#FF5DB1"))]
    area((0, -5, 6.5), (0, 1, 1.2), 5, 800, "#FFF1DC"); area((5, 0, 6), (0, 1, 1), 3, 300, "#FFB6DA")
    add(box(3.5, .3, 1.15, .06), mat("#7A2BC9", .4), T((.9, 3.3, 5.35))); text("SNACKS", mat("#FFE28A", .3, emit=1.6), T((.9, 3.12, 5.32)) @ R('X', math.pi / 2), .85, .03); [add(sphere(16), mat("#FFE28A", .3, emit=3.), T((.9 + x, 3.12, 5.35 + z)) @ S(.06)) for x in np.arange(-1.6, 1.7, .32) for z in (.5, -.5)]
    s, m = seller(), man(); ct = Cart(); drs = [Prop([(box(1.08, .10, 3.2, .03), mat("#8E1226", .5), T((sx * -.54, 0, 1.6))), (cyl(24), g, T((sx * -.85, -.08, 1.6)) @ R('X', math.pi / 2) @ S(.10, .10, .06)), (cyl(32), mat("#BFE6FF", .1, coat=1.), T((sx * -.54, -.055, 2.35)) @ R('X', math.pi / 2) @ S(.24, .24, .02))]) for sx in (1, -1)]; H_, BR = .62, 1.62; bk = bucket(); fl = Flood(np.arange(-3.2, 3.3, .72), np.arange(-2.6, 1.6, .72), 8); B = bits(130, 4, BR, (.62, .0, 2.3), (-.2, -2.6, 4.6), (2.4, 1.6, 1.8), .13, floor=.06, spreadp=.4, jit=.9, spin=9); pre = bits(40, 9, H_ + .25, (.62, -.3, 2.6), (0, -1.0, 3.2), (1.3, .6, .8), .11, floor=.06, spreadp=.3, jit=.9)
    def pose(t):
        u = t - H_; op = out(.30, .42, t) - .6 * ss(.9, 1.6, t) + .05 * math.sin(14 * t) * math.exp(-3 * max(0, t - .42)); [d.put(T((-1.38 + sx * 1.08, 3.5, 0)) @ R('Z', sx * 1.7 * op)) for d, sx in zip(drs, (1, -1))]
        sw = ss(H_, BR, t); sh = .05 * math.sin(60 * t) * sw * (t < BR) + .12 * spring(t - BR, 5, 5); br = t > H_ + .16; sc = S(1 + .10 * sw * (t < BR) + .05 * math.sin(26 * t) * sw * (t < BR), 1 + .06 * sw * (t < BR), 1 + .06 * sw * math.sin(19 * t) * (t < BR)); Mc = T((.62 + sh, .3, 0)) @ R('Y', sh * .5) @ sc
        s.pose((1.95 + .15 * out(H_, H_ + .15, t), -.35, 0), lerp(-.55, -.1, out(H_, H_ + .2, t)), lean=(.05 + .16 * math.exp(-6 * max(0, u)) * (u > 0), .1 * spring(u, 3, 4)), arms=(((.34, -.50, 1.05), (-.52, -.30, 1.35)) if t < H_ else ((.34, -.5, .9 + .3 * out(H_ + .3, H_ + .6, t)), (-.45, -.42, lerp(1.35, .85, out(H_, H_ + .10, t)) + .62 * ss(H_ + .35, H_ + .6, t)))), smile=1 if t < H_ else -1, mouth=(.3, .1 + .1 * max(0, math.sin(12 * t))) if t < H_ else (.7, .9), eye=1 + .3 * (u > 0), brow=(.2 + .8 * (u > 0), -.7 * (u > 0)), look=(-.3, -.2) if t < H_ + .3 else (-.6, .5) if t < H_ + .85 else (-.9, .3), blink=1 if .15 < t < .28 or 0 < u < .08 else 0)
        snap = s.QR @ T((0, -.05, -.1)) @ R('X', .3); ct.put(Mc, .30 + .70 * sw, out(H_, H_ + .10, t), ss(H_, H_ + .5, t) * 1.15 + .04 * math.sin(40 * t) * sw, t < BR, snap if br else None)
        # the man flies out of the hall, hits the seller, and runs on
        w = t * 24; p = (V((-1.38, 5.6, 0)).lerp(V((-.75, -1.0, 0)), cl((t - .20) / .24)) if t < .44 else V((-.75, -1.0, 0)).lerp(V((1.42, -1.0, 0)), cl((t - .44) / .19))) if t < H_ + .02 else V((1.42, -1.0, 0)).lerp(V((5.4, -1.5, 0)), cl((t - H_ - .05) / .55)); yaw = (.15 if t < .42 else 1.2); stop = H_ < t < H_ + .06; m.pose(p + V((0, 0, .1 * abs(math.sin(w / 2)) * (not stop))), yaw, lean=(.22 * (not stop) - .2 * stop, .1 * math.sin(w / 2) * (not stop)), arms=((.42, -.2, 1.62), (-.42, -.2, 1.62)) if not stop else flail(t), feet=((.16, -.36 * math.sin(w / 2), .28 * max(0, math.cos(w / 2))), (-.16, .36 * math.sin(w / 2), .28 * max(0, -math.cos(w / 2)))) if not stop else None, mouth=(.8, 1), eye=1.3, brow=(1, -.8))
        bk.put(s.QL @ T((0, -.05, -.12)) if t < H_ + .1 else T(fly(s.B @ V((.34, -.6, .9)), (.6, -1.4, 2.6), t - H_ - .1, 9)) @ R('X', 6 * (t - H_)) if t < H_ + .75 else ZERO)
        k = out(BR + .12, 2.7, t); fl.put(lambda x, y: (V((.62 + x * (.35 + .65 * k), y, 1.1 * k * math.exp(-(x * x + (y + .4) ** 2) / (1.2 + 5 * k)) - .34 + .02)), 1.) if k > .02 and math.exp(-(x * x + (y + .4) ** 2) / (1.2 + 5 * k)) * k > .22 else None, spin=2.5 * k); [x.put(t) for x in B + pre]; z = ss(H_ + .1, BR, t); cam(V((.30, lerp(-7.1, -6.5, z), 1.9)) + f1.shake(t, H_, .08, 6) + f1.shake(t, BR, .2, 4), V((.30, 0, 2.15)), 27, .03 * math.sin(3 * t) + .03 * z)
    return 2.75, pose
# 3 ------------------------------------------------------------------------------------------
def shh():
    scene(sun=(0, .5, -1), power=.5, sky=("#5A3FA0", "#C98BD8")); fontset(); A = hall(); g, m = granny(), man(); sg, sm = seat(), seat(); sg.put(T((-.80, 0, 0))); sm.put(T((.55, 0, 0))); w = wig(); bk = bucket(); bag = purse(); B1 = .62; B = bits(44, 3, B1, (.55, -.8, .8), (.5, -3.4, 1.2), (1.5, 1.0, .6), .07, floor=.05, spreadp=.12, jit=.5); r = random.Random(4); lines = [(add(capsule(.014, .8), mat("#FFFFFF", .5, emit=1.6)), r.uniform(-2.6, 2.6), r.uniform(.8, 3.4), r.uniform(0, .5), r.uniform(.8, 1.3)) for _ in range(34)]; sp = Bits(sphere(10), mat("#CFF1FF", .1, coat=1.), 26, 5, B1 + .05, (0, 1.4, 2.0), (0, -5, .6), (1.4, 1, .5), 6, life=.8, spreadp=1.2, jit=.8, sz=.025)
    def pose(t):
        ih = ss(.12, B1 - .06, t); bl = ss(B1 - .04, B1 + .04, t) * (1 - ss(1.55, 1.75, t)); run_ = t > 1.72
        for i, (P, p, ph) in enumerate(A): sit(P, p, .0, lean=(-.16 * ih * (1 - bl) + .34 * bl, .02 * math.sin(30 * t + ph) * bl), arms=((.05 + 0 * ph, -.42, 1.17), (-.40, -.40, .70)) if bl > .1 or ih > .5 else REST, look=(-p.x * .22 + .12, -.35), head=(-.10 * p.x + .05, .10 * ih, .03 * math.sin(40 * t + ph) * bl), mouth=(-.6, .10 + .05 * ih) if t < B1 or bl > .1 else (0, 0), smile=-1, brow=(-.35, .9), eye=1.05, sq=1 + .05 * ih * (1 - bl))
        sit(g, (-.80, 0, 0), .25 * ih, feet=GL, lean=(-.10 * ih * (1 - bl) + .22 * bl, -.10 * bl), arms=shush() if t > .3 else REST, look=(.8, 0), head=(.45 * ih, 0, 0), mouth=(-.6, .10) if t < 1.75 else (.2, 0), smile=1 if t > 1.8 else -1, brow=(-.2, .9) if t < 1.8 else (.5, .3), eye=1.05, blink=1 if 2.05 < t < 2.17 else 0)
        sk = .05 * math.sin(70 * t) * bl
        if not run_: sit(m, (.55, -.25 * bl, 0), sk * .4, lean=(.30 * bl, sk), arms=((.42, -.42, .70), (-.36, -.44, .74)) if t < B1 else ((.62, -.55 - .1 * bl, .95 + sk), (-.62, -.55 - .1 * bl, .95 - sk)), look=(.7 * math.sin(9 * t) * (t < B1), .5 * (t < B1)), head=(.35 * math.sin(9 * t) * (t < B1), .1 * bl, sk), mouth=(0, .10) if t < B1 else (.9, 1), smile=-1, eye=1.15 + .15 * bl, brow=(1, -.9), sq=1 - .08 * ih * (1 - bl))
        else: q = (t - 1.72) / .6; f = t * 26; m.pose((.55 + 5.2 * q * q + .5 * q, -.8 - .5 * q, .35 * math.sin(math.pi * cl(q * 2.2))), 1.2 * ss(0, .25, q), lean=(.25, 0), arms=((.42, -.2, 1.62), (-.42, -.2, 1.62)), feet=((.16, -.36 * math.sin(f / 2), .28 * max(0, math.cos(f / 2))), (-.16, .36 * math.sin(f / 2), .28 * max(0, -math.cos(f / 2)))), mouth=(.8, 1), eye=1.3, brow=(1, -.8))
        lift = t - B1 - .22; w.put(m.H @ R('X', .25 * bl * (1 + .3 * math.sin(50 * t))) if lift < 0 else T(fly(m.H.translation + V((0, -.1, 0)), (-.9, -2.2, 4.6), lift, 5)) @ R('X', 5 * lift) @ R('Y', 3 * lift)); bk.put(m.B @ T((.02, -.48, .62)) if t < B1 else T(fly((.55, -.6, .7), (1.7, -2.0, 1.4), t - B1, 9)) @ R('X', 5 * (t - B1)))
        for o, x, z, d, v in lines: u = (t * v * 2.2 + d * 3) % 1; put(o, T((x * (1 + .25 * u), 4.2 - 7.5 * u, z)) @ R('X', math.pi / 2) @ S(.7, .7, .8) if bl > .3 and abs(x * (1 + .25 * u) - .55) > .45 and 4.2 - 7.5 * u > .2 else ZERO)
        bag.put(g.B @ BAG); [x.put(t) for x in B]; sp.put(t); z = ss(.05, B1, t); cam(V((-.05, lerp(-5.6, -5.0, z), 2.05)) + f1.shake(t, B1, .10, 1.8) * (t < 1.75), V((0, 1, lerp(1.72, 1.80, z))), 30, .03 * math.sin(4 * t) * bl)
    return 2.05, pose
# 4 ------------------------------------------------------------------------------------------
def two(cx, gl=True):
    scene(sun=(0, .5, -1), power=.5, sky=("#5A3FA0", "#C98BD8")); fontset(); A = hall(); g, m = granny(), man(); sg, sm = seat(), seat(); sg.put(T((-.80, 0, 0))); sm.put(T((.55, 0, 0))); return A, g, m, wig(), bucket()
def blame():
    A, g, m, w, bk = two(0); K = Bits(corn(20), cream(), 5, 3, 1.02, (.52, -.42, 1.22), (0, -.7, .3), (.25, .2, .2), 9, floor=.06, spreadp=.03, jit=.35, sz=.05); one = add(corn(21), cream()); C = .50; bag = purse()
    def pose(t):
        h = ss(C + .05, C + .18, t); f = .5 + .5 * math.sin(11 * t)
        for i, (P, p, ph) in enumerate(A): hh = ss(C + .05 + .02 * (i % 5), C + .17 + .02 * (i % 5), t); sit(P, p, 0, lean=(.10 * hh, 0), arms=REST, look=(lerp(.1 * math.sin(ph), -p.x * .25 + .12, hh), lerp(.25, -.35, hh)), head=(lerp(0, -.12 * p.x + .06, hh), lerp(-.06, .10, hh), 0), mouth=(0, .12) if hh < .5 else (0, 0), smile=lerp(.4, -1, hh), brow=(lerp(.4, -.3, hh), lerp(0, .9, hh)), eye=1.05, blink=1 if .15 + .03 * i < t < .25 + .03 * i else 0)
        pt = out(1.18, 1.34, t); sit(g, (-.80, 0, 0), .22 * pt, feet=GL, arms=((lerp(.30, .66, pt), lerp(-.44, -.46, pt), lerp(.62, 1.02, pt)), (-.30, -.44, .62)), look=(lerp(0, .9, pt) if t < 2.1 else 0, 0 if pt > .3 else .2), head=(.40 * pt * (1 - ss(2.0, 2.15, t)), -.03, 0), smile=1, mouth=(.05, .02), brow=(.7, .5), eye=1.05, blink=1 if .85 < t < .95 or 2.3 < t < 2.4 else 0)
        eat = t < C; sit(m, (.55, 0, 0), 0, arms=((.36, -.44, .74), lerp3((-.18, -.46, .95), (-.06, -.44, 1.20), f if eat else 1.) if t < 1.55 else (-.10, -.44, lerp(1.20, .98, out(1.55, 1.7, t)))), mouth=(.3, .35 + .3 * f) if eat else (.1, .55) if t < 1.6 else (0, .22), smile=-1 if t > C else 1, eye=1.05 + .25 * h, look=(0, .25) if t < C + .1 else (-.9, .3) if t < .95 else (.9, .3) if t < 1.3 else (-.9, 0) if t < 1.85 else (0, 0), brow=(.4 + .6 * h, -.8 * h), head=(0 if t < .7 else -.22 if t < .95 else .22 if t < 1.3 else -.28 if t < 1.85 else 0, 0, 0), lean=(.0 - .06 * h, 0)); w.put(m.H); bag.put(g.B @ BAG); bk.put(m.B @ T((.20, -.52, .60))); put(one, T(m.QR @ V((0, -.03, .08))) @ S(.055) if t < 1.6 else ZERO); K.put(t)
        z = ss(C + .1, 1.9, t); cam(V((.0, lerp(-4.7, -3.75, z), 1.95)), V((lerp(-.05, .12, z), 1, lerp(1.72, 1.70, z))), 30, .015 * math.sin(3 * t))
    return 2.6, pose
def lerp3(a, b, k): return tuple(lerp(x, y, k) for x, y in zip(a, b))
# 5 ------------------------------------------------------------------------------------------
def candy():
    A, g, m, w, bk = two(0); cd = Candy(); bag = purse(); CR = (1.12, 1.62, 2.10); EN = 2.55; rg = [[add(tube(("rng",), [V((math.cos(a), 0, math.sin(a))) for a in np.linspace(0, 6.35, 60)], .018), mat("#FFE156", .4, emit=1.2)) for _ in "12"] for _ in CR]
    def pose(t):
        n = sum(t > c for c in CR); jr = sum(math.exp(-7 * (t - c)) * (t > c) for c in CR); tw = sum(ss(c, c + .28, t) for c in CR) / 3; turn = ss(EN, EN + .10, t); hid = t > EN + .10
        for i, (P, p, ph) in enumerate(A): j = .10 * jr * math.sin(45 * t + ph) * (n > 0); hh = ss(EN + .02 * (i % 4), EN + .10 + .02 * (i % 4), t); sit(P, p, 0, sq=1 + .04 * jr * (n > 1), lean=(.10 * hh, j * .3), arms=REST, look=(lerp(.05 * math.sin(ph) + (.0 if n < 2 else -p.x * .14 - .05), -p.x * .25 + .12, hh), lerp(.25 if n < 2 else 0, -.35, hh)), head=(-.12 * p.x * hh, lerp(-.05, .10, hh), j), mouth=(0, .10 if n < 1 else 0), smile=lerp(.3 - .4 * n, -1, hh), brow=(lerp(.3, -.3, max(hh, n / 4)), lerp(0, .9, max(hh, n / 3.5))), eye=1.05, blink=1 if (0 < t - CR[min(2, max(0, n - 1))] < .10 and n > 0) or .3 + .04 * i < t < .4 + .04 * i else 0)
        dip = ss(.10, .35, t) * (1 - ss(.55, .85, t)); hold = ss(.60, .90, t); pull = .02 * math.sin(50 * t) * jr; wd = .13 + .10 * tw; ha = V((wd + pull, -.54, .84)); hb = V((-wd - pull, -.54, .84)); bg = V((-.04, -.46, .50)); dn = V((.20, -.45, .60)); pt = out(EN + .16, EN + .30, t)
        L = V((.30, -.44, .62)).lerp(ha, hold); Rr = V((-.30, -.44, .62)).lerp(bg, dip).lerp(hb, hold)
        if t > EN + .02: k = out(EN + .02, EN + .12, t); L = ha.lerp(V((.28, -.45, .62)), k).lerp(V((.66, -.46, 1.02)), pt); Rr = hb.lerp(V((-.28, -.45, .62)), k)
        sit(g, (-.80, 0, 0), .20 * pt, feet=GL, arms=(L, Rr), look=(0, -.9) if t < .85 else (.9 if t < .95 else -.9 if t < 1.05 else 0, 0) if t < 1.1 else (0, -.8) if t < EN else (.9, 0) if t < 3.15 else (0, 0), head=((.25 if .85 < t < .95 else -.25 if .95 < t < 1.05 else 0) + .38 * pt * (1 - ss(3.05, 3.2, t)), .12 * (t < .85 or 1.1 < t < EN) , .05 * jr), smile=1, mouth=(-.2, .06) if 1.05 < t < EN else (.1, .02), brow=(.3 + .5 * pt, .4), eye=1. + .1 * pt, blink=1 if 2.95 < t < 3.05 else 0)
        cd.put(g.QR @ V((0, -.03, .06)), g.QL @ V((0, -.03, .06)), tw) if .62 < t < EN + .08 else cd.hide(); bag.put(g.B @ BAG)
        f = .5 + .5 * math.sin(6 * t); eat = t < CR[2]; sit(m, (.55, 0, 0), 0, arms=((.36, -.44, .74), lerp3((-.18, -.46, .95), (-.06, -.44, 1.20), f if eat else 1.)), mouth=(.3, .25 + .25 * f) if eat else (.1, .5), smile=1 if t < EN else -1, look=(0, .25) if t < 1.75 else (-.8, 0) if t < EN + .1 else (-.9, .3) if t < 3.2 else (0, 0), eye=1.05 + .2 * turn, brow=(.4 + .6 * turn, -.8 * turn), head=(-.25 * (t > 1.75) * (t < 3.2), 0, 0)); w.put(m.H); bk.put(m.B @ T((.20, -.52, .60)))
        for i, (c, q) in enumerate(zip(CR, rg)):
            for j, o in enumerate(q): u = t - c - .07 * j; sz = .15 + (3.0 + 1.2 * i) * u; put(o, T((-.80, -.60, 1.36)) @ S(sz, 1, sz) if 0 < u < .30 else ZERO)
        z = ss(.0, 1.0, t); z2 = ss(EN, EN + .22, t); e = V((-.62, lerp(-3.9, -3.0, z), 1.85)).lerp(V((-.08, -3.95, 1.95)), z2); a = V((-.62, 1, lerp(1.62, 1.55, z))).lerp(V((-.05, 1, 1.70)), z2); cam(e + V((.05 * jr * math.sin(60 * t), 0, .05 * jr * math.cos(53 * t))) * (n * .6), a, 30, 0)
    return 3.9, pose
# 6 ------------------------------------------------------------------------------------------
def again():
    scene(sun=ESUN, sky=EVE); fontset(); street(); fl = Flood(np.arange(-5.6, 5.7, .72), np.arange(-5.4, 7.4, .72), 3, 1.05); g, m, s = granny(), man(), seller(); sg = seat(); ct = Cart(); fs = [guest(i) for i in (1, 6, 0, 8, 4, 3)]; cd = Candy(); B = bits(46, 5, -1.2, (0, 0, 7.5), (0, 0, -1.0), (2.4, 2.2, .3), .14, floor=1.35, spreadp=2.2, jit=2.4); top = [heap(60 + i, 9, .17, .085) for i in range(8)]; C = 1.35; rg = [add(tube(("rng",), [V((math.cos(a), 0, math.sin(a))) for a in np.linspace(0, 6.35, 60)], .018), mat("#FFE156", .4, emit=1.2)) for _ in "12"]
    P_ = [V((-1.9, .9, .15)), V((1.75, 1.4, .2)), V((-.05, 1.9, .30)), V((-3.0, 2.0, .1)), V((3.0, 2.3, .15)), V((-2.45, -.9, -.25))]; lev = lambda x, y: .95 + .75 * math.exp(-((x + .7) ** 2 + (y + .3) ** 2) / 1.8) + .10 * math.sin(1.7 * x + 2.1 * y) + .12 * cl((y + 1) / 5)
    def pose(t):
        rum = ss(2.75, 3.25, t); fl.put(lambda x, y: (V((x, y, lev(x, y) - .45 + .05 * rum * math.sin(40 * t + x * 5 + y * 3))), 1.)); turn = lambda i: ss(C + .14 + .10 * i, C + .50 + .10 * i, t); ih = ss(2.55, 3.2, t); j = math.exp(-6 * max(0, t - C)) * (t > C)
        Mg = T((-.75, -.55, 1.18)); sg.put(Mg); wd = .13 + .09 * ss(C, C + .3, t); L, Rr = V((.30, -.44, .62)).lerp(V((wd, -.52, .98)), ss(.75, 1.0, t)), V((-.30, -.44, .62)).lerp(V((-wd, -.52, .98)), ss(.75, 1.0, t)); pt = out(2.12, 2.28, t); L = L.lerp(V((.66, -.46, .92)), pt); Rr = Rr.lerp(V((-.28, -.45, .62)), out(2.0, 2.1, t))
        g.pose(root=Mg @ T((0, -.06, SEAT_Z)) @ R('Z', .2 * pt), hip=-.10, feet=GL, arms=(L, Rr), smile=1, look=(0, -.7) if .7 < t < 1.6 else (-.7 if t < 1.85 else .7, .1) if t < 2.05 else (.8, -.1) if t > 2.1 else (0, 0), head=(.35 * pt, .10 * (.7 < t < 1.6), .04 * j), mouth=(.1, .02), brow=(.5 + .3 * pt, .4), blink=1 if .3 < t < .42 or 2.45 < t < 2.55 else 0); cd.put(g.QR @ V((0, -.03, .06)), g.QL @ V((0, -.03, .06))) if .78 < t < 2.06 else cd.hide()
        for i, (P, p) in enumerate(zip(fs + [s], P_ + [V((-.9, 2.9, .4))])): h = turn(i % 4); tx = -.75 - p.x if t < 2.3 else .95 - p.x; q = cl(tx * .30, -.8, .8); P.pose(p + V((0, 0, .16)), q * .5 * h, arms=((.55, -.35, 1.15), (-.55, -.35, 1.15)) if ih < .2 else ((.05, -.42, 1.17), (-.5, -.3, 1.1)), look=(q * h, -.1), head=(q * .5 * h, 0, 0), lean=(-.12 * ih, 0), mouth=(0, .14) if h < .5 else ((0, 0) if ih < .2 else (-.6, .14)), smile=-1, brow=(.6 - .9 * h, -.4 + 1.3 * h), eye=1.05 + .15 * (0 < t - C < .4), blink=1 if .5 + .13 * i < t < .62 + .13 * i else 0); top[i].put(P.H @ T((.05 * (-1) ** i, 0, .60)))
        h = turn(1); m.pose((.95, -.35, .10), -.1, arms=((.55, -.35, 1.15), (-.55, -.35, 1.15)) if t < 2.3 else ((.50, -.40, 1.30), (-.50, -.40, 1.30)), look=(-.8 * h, .1) if t < 2.35 else (0, 0), head=(-.4 * h * (1 - ss(2.35, 2.5, t)), 0, .03 * math.sin(50 * t) * rum), mouth=(0, .12) if t < 2.3 else (.8, 1), smile=-1, brow=(1, -.8), eye=1.1 + .2 * (t > 2.3), blink=1 if .8 < t < .9 else 0); top[7].put(m.H @ T((.02, 0, .56))); Mc = T((2.75, 1.0, .1)) @ R('Z', -.3) @ R('Y', .30); ct.put(Mc, 1., 1, 1.1, False, ZERO)
        for i, o in enumerate(rg): u = t - C - .07 * i; z = .15 + 5 * u; put(o, T((-.75, -1.2, 2.5)) @ S(z, 1, z) if 0 < u < .32 else ZERO)
        [x.put(t) for x in B]; z = ss(0, 2.4, t); cam(V((lerp(0, .05, z), lerp(-8.4, -5.9, z), lerp(3.0, 2.75, z))) + V((.04 * math.sin(47 * t), 0, .04 * math.cos(41 * t))) * rum, V((0, 1, lerp(2.9, 2.45, z))), 29, .02 * math.sin(2 * t))
    return 3.3, pose
SHOTS = dict(flood=flood, lobby=lobby, shh=shh, blame=blame, candy=candy, again=again)
if __name__ == "__main__": run(SHOTS, "/home/user/bl/fr5")
