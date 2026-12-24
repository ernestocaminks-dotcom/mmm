"""Who started this? 01: the donut, the bank and the bride.
python film01.py still SHOT sec[,sec..]   |   python film01.py render SHOT [first last]"""
import sys, os, random, math; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import kit; from kit import *
FPS = 24; Z3 = V((0, 0, 0)); GR = 9.8; RAD = 2.0 + .85
def fontset(): kit.FONT = os.path.join(HERE, "../../assets/Rubik-Black.ttf")
def big(): return Prop(donut(2., .85, n=210, seed=2, spr=.075))
def roll(p, yaw, ang, tilt=0): return T(p) @ R('Z', yaw) @ R('Y', tilt) @ R('X', ang) @ R('Y', math.pi / 2)
def fly(p, v, t, g=GR): return V(p) + V(v) * t - V((0, 0, g / 2 * t * t))
def flail(t, k=1, f=5): return ((.55 + .2 * math.sin(f * 6 * t), -.35, 1.15 + .35 * k * math.sin(f * 5 * t)), (-.55 + .2 * math.cos(f * 6 * t), -.35, 1.15 - .35 * k * math.sin(f * 5.3 * t + 1)))
class Puffs:
    def __init__(s, p, n, seed, t0, sp=4, size=.8, c="#FFFFFF", life=1.6, up=1.5):
        r = random.Random(seed); s.t0, s.life = t0, life; s.a = []
        for i in range(n):
            a = r.uniform(0, 6.283); v = V((math.cos(a) * r.uniform(.4, 1) * sp, math.sin(a) * r.uniform(.4, 1) * sp, r.uniform(.2, 1) * up)); s.a.append((add(sphere(28), smoke(c)), V(p), v, r.uniform(.5, 1) * size, r.uniform(0, .15)))
    def put(s, t):
        for o, p, v, z, d in s.a:
            u = t - s.t0 - d
            if u <= 0 or u > s.life: put(o, ZERO); continue
            k = u / s.life; put(o, T(p + v * (1 - math.exp(-3 * u)) / 3 * 1.6) @ S(max(1e-4, z * out(0, .25, k) * (1 - k * k))))
class Bits:
    """money, coins, crumbs: thrown objects with flutter"""
    def __init__(s, me, m, n, seed, t0, src, vel, spread, g=9.8, drag=0., life=9, floor=None, spin=8, spreadp=.5, jit=.3, sz=1.):
        r = random.Random(seed); s.g, s.d, s.t0, s.life, s.fl, s.z = g, drag, t0, life, floor, sz; s.a = []
        for i in range(n):
            s.a.append((add(me, m[i % len(m)] if isinstance(m, list) else m), V(src) + V([r.uniform(-1, 1) * spreadp for _ in "123"]), V(vel) + V([r.gauss(0, 1) * q for q in spread]), V([r.uniform(-1, 1) for _ in "123"]).normalized(), r.uniform(.5, 1) * spin, r.uniform(0, jit), r.uniform(0, 6)))
    def put(s, t):
        for o, p, v, ax, w, d, ph in s.a:
            u = t - s.t0 - d
            if u <= 0: put(o, ZERO); continue
            if s.d: k = (1 - math.exp(-s.d * u)) / s.d; q = p + v * k + V((.35 * math.sin(3 * u + ph), .35 * math.cos(2.6 * u + ph), 0)) * min(1, u) - V((0, 0, s.g / s.d * (u - k)))
            else: q = fly(p, v, u, s.g)
            a = w * u + ph
            if s.fl is not None:
                f = s.fl(q) if callable(s.fl) else s.fl
                if q.z < f: q.z = f; a = ph
            put(o, T(q) @ Matrix.Rotation(a, 4, ax) @ S(s.z * (.6 + ph * .13)) if s.z != 1. else T(q) @ Matrix.Rotation(a, 4, ax))
def guest(i):
    c = ["#2EC4B6", "#FFB03A", "#8E5BFF", "#FF6B6B", "#2E9BE6", "#7BC043", "#F06EAA", "#F7D23E", "#3D5A98"][i]; sk = [1, 0, 4, 3, 2, 0, 1, 3, 2][i]; h = ["#1B1210", "#D9A441", "#1B1210", "#B5482A", "#3A2218", "#EDEDED", "#1B1210", "#7A3414", "#1B1210"][i]
    H = [curls, bun, hair_cap, bun, quiff, curls, bun, hair_cap, quiff][i](h)
    dress = i in (1, 3, 6); im = None if dress else cloth(f"g{i}", c, suit("#00000040"[:7], ["#E3263A", "#2B2B33", "#FFD23F"][i % 3]) if i % 2 == 0 else stripes("#FFFFFF"))
    return Pin(sk, im, c, hair=H, nose=[(.06, .12), (.04, .2), (.075, .08), (.045, .14), (.06, .22), (.08, .10), (.04, .1), (.05, .16), (.065, .13)][i], gown=dress, legs=["#22242E", "#5A3A28", "#2B3A67"][i % 3], sleeve=None if dress else c, tash=h if i in (4, 5) else None, eyes=[1, 1.1, .9][i % 3], brow=h)
def full_bride(): b = bride(); b.attach([(m, k, T((0, -.02, .02)) @ M) for m, k, M in bouquet()], "L"); b.attach(veil(), "h"); return b
def ride(b, p, t, yaw=0, up=0):
    """the bride runs backwards on top of the donut to stay on it"""
    w = t * 15; b.pose((p[0], p[1], p[2] + RAD - .05 + abs(math.sin(w)) * .10 + up), yaw, lean=(.12 * math.sin(w / 2) - .1, .14 * math.sin(7 * t)), hip=.22, arms=flail(t), feet=((.17, -.32 * math.sin(w), max(0, math.cos(w)) * .28), (-.17, .32 * math.sin(w), max(0, -math.cos(w)) * .28)), head=(.25 * math.sin(6 * t), -.05, 0), mouth=(.8, 1), brow=(.9, -.6), eye=1.2, look=(.3 * math.sin(5 * t), -.4))

# 1a: down the hill at us ------------------------------------------------------------------
def hill():
    scene(sun=(-.36, .62, -.72)); fontset(); town(); Crane().pose(.9, 17, (0, 56, 40)); church(); shop(); d = big(); b = full_bride()
    c1, c2 = car(Z3.copy() and T(Z3), "#2EC4B6", True), car(T(Z3), "#FFD23F", True); ex = [guest(i) for i in (0, 3, 4)]; pf = [Puffs((-.6, y, slope(y) + .3), 6, i, t0, 3, .7, "#EADFCB", .8) for i, (y, t0) in enumerate(((19, .35), (13, .75), (7.5, 1.1)))]
    def pose(t):
        y = 25 - 14.5 * t - 1.2 * t * t; p = V((-.7 + .25 * math.sin(3 * t), y, slope(y) + RAD + .35 * abs(math.sin(5.2 * t)))); d.put(roll(p, -.62, (27 - y) / RAD * 1.1 + .4, .06 * math.sin(6 * t))); ride(b, p, t + .2, .1)
        u = max(0, t - .12); q = fly((3.0, 21, slope(21) + .1), (1.8, -7, 7.5), u, 11); c1.put(T(q) @ R('Y', 3.4 * u) @ R('X', 2.0 * u))
        u = max(0, t - .5); q = fly((-3.3, 14.5, slope(14.5) + .1), (-2.6, -4, 8.5), u, 11); c2.put(T(q) @ R('Y', -4.2 * u) @ R('X', -2 * u))
        for i, e in enumerate(ex):
            x, y0, s = ((3.9, 9.5, 1), (-4.2, 8.5, -1), (4.3, 14, 1))[i]; k = ss(.1 + i * .15, .7 + i * .15, t); w = t * 20 + i
            e.pose((x + s * 2.4 * k, y0 - 3.0 * t, slope(y0 - 3 * t) + abs(math.sin(w)) * .12), s * .9 * k, lean=(-.25, 0), arms=flail(t + i, 1, 4), feet=((.16, -.3 * math.sin(w), max(0, math.cos(w)) * .2), (-.16, .3 * math.sin(w), max(0, -math.cos(w)) * .2)), mouth=(.7, 1), brow=(.8, -.5), eye=1.15, head=(-s * .5, 0, 0))
        for f in pf: f.put(t)
        cam(V((2.9, -2.6 - .6 * t, 1.25)) + shake(t, .7, .05 + .08 * t, 0), (-.35, lerp(20, 10, t / 1.4), lerp(6.6, 4.4, ss(0, 1.4, t))), 30, .05 * math.sin(4 * t))
    return 1.4, pose
# 1b: the bank -----------------------------------------------------------------------------
NOTE = lambda: mesh(("note",), [(x * .3, y * .14, .05 * math.sin(x * 3.1)) for x in np.linspace(-1, 1, 9) for y in (-1, 1)], [(i * 2, i * 2 + 2, i * 2 + 3, i * 2 + 1) for i in range(8)])
def money(t0, src, n=170):
    g = [mat(c, .7, coat=0) for c in ("#5FBF5A", "#7ED474", "#4AA84C")]
    return [Bits(NOTE(), g, n, 5, t0, src, (.8, 9, 8), (3.2, 3.6, 3.4), 2.4, 1.1, floor=.2, spin=7, spreadp=1.4, jit=.7), Bits(cyl(24), None, 0, 1, t0, src, (0, 0, 0), (0, 0, 0)), Bits(_coin(), mat("#FFC21A", .2, metal=.9), 70, 6, t0, src, (.6, 8, 8), (2.6, 3, 2.4), 10, floor=.38, spin=16, jit=.35)]
def _coin(): return lathe(("coin",), [(0, 0), (.15, 0), (.17, .02), (.15, .05), (0, .05)], 24, 10)
def crash():
    scene(sun=(-.04, -.62, -.78)); fontset(); town(crane=False, near=False); church(); bank(True); d = big(); b = full_bride(); H = .34; W = mat("#F3EAD6", .6); pcs = []; r = random.Random(3)
    for x in (-2.4, 2.4):
        for k in range(4): pcs.append((add(cyl(32), W), V((x, -4, 1.5 + k * 1.72)), S(.48, .48, 1.72)))
    for i in range(4):
        for k in range(4): pcs.append((add(box(1.62, .5, 1.62, .06), W), V((-2.45 + i * 1.63, -5.4, 1.2 + k * 1.63)), S(1)))
    pcs = [(o, p, m, V((r.uniform(-4, 4) + p.x * .9, r.uniform(1, 7) if r.random() < .7 else -3, r.uniform(3, 9))), V([r.uniform(-1, 1) for _ in "123"]).normalized(), r.uniform(3, 9)) for o, p, m in pcs]
    mo = money(H, (0, -5, 4)); pf = [Puffs((0, -3.5, 2.5), 46, 1, H, 11, 1.25, "#F6EBD8", 1.3, 6), Puffs((0, -2.5, .4), 28, 2, H, 12, 1.0, "#EADFCB", 1.2, 1)]; cr = [Bits(sphere(12), mat(c, .5), 26, 8 + i, H, (0, -2.6, 4.6), (0, 5, 5), (4, 3, 3), 10, floor=.1, spreadp=1, sz=.2) for i, c in enumerate(("#FF4FA0", "#D98A3D"))]
    def pose(t):
        y = 7.5 - 21 * t if t < H else -3.05 - .55 * out(0, .25, t - H) + .5 * spring(t - H, 2.2, 5); y0 = 7.5 - 21 * min(t, H); z = RAD + .15 + .25 * spring(t - H, 3, 5); sq = 1 - .22 * spring(t - H + .02, 3.2, 6) if t > H else 1
        p = V((0, y, z)); d.put(T(p) @ S(1, sq, 2 - sq) @ T(-p) @ roll(p, .28 * ss(0, .3, t - H) + .12, (7.5 - y0) / RAD + .4, .1 * ss(0, .4, t - H)))
        if t < H: ride(b, p, t + 1.6, .3)
        else:
            u = t - H; k = 1 - (1 - cl(u / 2.5)) ** 2.4; q = V((0, y0, RAD * 2 + .1)).lerp(V((2.55, 8.0, .75)), k) + V((0, 0, 3.1 * math.sin(math.pi * k)))
            a = 6.283 * ss(0, 1.5, u); b.pose(root=T(q) @ R('Z', lerp(.3, 2.72, ss(0, .7, u))) @ T((0, 0, 1)) @ R('X', a * -1 + .25) @ T((0, 0, -1)), arms=flail(t, 1, 4), feet=((.2, -.35 * math.sin(16 * t), .05), (-.2, .35 * math.sin(16 * t), .05)), hip=.15, mouth=(.9, 1), brow=(1, -.7), eye=1.25, head=(0, .1, .15 * math.sin(9 * t)))
        for o, p0, m, v, ax, w in pcs:
            u = max(0, t - H); q = fly(p0, v, u, 12) if u else p0
            if q.z < .3: q.z = .3; u = min(u, .8)
            put(o, T(q) @ Matrix.Rotation(w * u, 4, ax) @ m)
        for f in mo + pf + cr: f.put(t)
        cam(V((4.1, 11.4, 1.7)) + shake(t, H, .4, 4), V((.3, -3.4, 4.7)) + V((.4, 1, 1.0)) * ss(.4, 1.6, t) + shake(t, H, .3, 4), 26, .03 * math.sin(t * 3))
    return 2.7, pose
# 2: wedding photo = ten pins --------------------------------------------------------------
def wedding():
    scene(sun=(-.36, .62, -.72)); fontset(); town(); church(); shop(); Crane().pose(.9, 17, (0, 56, 40)); d = big(); b = full_bride(); G = [guest(i) for i in range(9)]; HT = 2.05; Y0 = 25.; r = random.Random(7)
    spots = [(sx, Y0 - 1.5 * (rw + 1)) for rw in range(3) for sx in [(-.5 * (rw + 1) + j) * 1.32 for j in range(rw + 2)]]
    fl = [(V((x * 3.4 + r.uniform(-1.2, 1.2), r.uniform(-7, -2.), r.uniform(6.5, 9.5))), V([r.uniform(-1, 1), r.uniform(-.5, .5), r.uniform(-1, 1)]).normalized(), r.uniform(5, 9) * r.choice((-1, 1))) for x, y in spots]
    PD = .95; group([(cyl(48), mat('#FFFFFF', .4), T((0, 0, PD / 2 - .2)) @ S(.95, .95, PD + .4)), (cyl(48), mat('#FF8FB8', .4), T((0, 0, PD - .06)) @ S(1.02, 1.02, .12))] + [(sphere(20), mat(['#FF4F79', '#FFFFFF', '#FFB03A'][i % 3], .5), T((1.0 * math.cos(i * .33), 1.0 * math.sin(i * .33), PD - .16)) @ S(.13)) for i in range(19)], T((0, Y0, slope(Y0))))
    pf = [Puffs((-.4, Y0, slope(Y0) + .3), 20, 4, HT, 7, .7, "#EADFCB", 1.1, 2)]; pet = Bits(sphere(10), None, 0, 1, 0, (0, 0, 0), (0, 0, 0), (0, 0, 0)); conf = Bits(mesh(("pt",), [(-.06, -.04, 0), (.06, -.04, .02), (.06, .04, 0), (-.06, .04, .02)], [(0, 1, 2, 3)]), [mat(c, .7, coat=0) for c in ("#FF8FB8", "#FFFFFF", "#FFD23F", "#7FD6FF")], 130, 3, -1.2, (0, 23, slope(23) + 7), (0, 0, 0), (2.6, 2.6, 1), 1.6, 1.4, floor=lambda q: slope(q.y) + .05, spreadp=3.5, jit=1.6)
    def pose(t):
        t = t if t < 2.3 else 2.3 + (t - 2.3) * .6
        y = Y0 + RAD + (HT - t) * 11.5 if t < HT else Y0 + RAD - 11.5 * (t - HT); p = V((-.3, y, slope(y) + RAD + .15 + .5 * abs(math.sin(4.2 * (t - HT))))); d.put(roll(p, -.72, (60 - y) / RAD, .05 * math.sin(8 * t)))
        alarm = ss(1.25, 1.5, t); tap = max(0, math.sin(t * 14)) * .09 * (1 - alarm)
        if t < HT: b.pose((0, Y0, slope(Y0) + PD), .45 * alarm * 0, arms=((.42, -.35, .78), (-.12, -.5, 1.0) if t < 1.25 else (-.6, -.3, 1.2)), head=(lerp(.35, 2.2, alarm), .22 * (1 - alarm), 0), look=(-.4, -.8 * (1 - alarm)), brow=(0, 1.) if alarm < .5 else (1, -.6), smile=-1, mouth=(.6, alarm * .9 if t > 1.35 else 0), eye=.9 + .3 * alarm, lean=(0, .03 * math.sin(t * 7)), sq=1 + .02 * math.sin(14 * t) * (1 - alarm))
        else:
            u = t - HT; k = ss(0, .32, u); up = lerp(-RAD * 2 + 1, 0, k) + 1.3 * math.sin(math.pi * cl(u / .5)); ride(b, p + V((0, -RAD * .9 * (1 - k), 0)), t, 0, up)
        for i, g in enumerate(G):
            x, yy = spots[i]; al = ss(1.35 + .05 * i, 1.6 + .05 * i, t); th = HT + .06 + (Y0 - yy) / 11.5 * .8; u = t - th; wob = .025 * math.sin(3 * t + i)
            if u < 0: g.pose((x, yy, slope(yy)), 0, lean=(0, wob), arms=((.42, -.1, .35), (-.42, -.1, .35)) if al < .5 else ((.55, -.3, 1.5), (-.55, -.3, 1.5)), head=(lerp(0, (1 if i % 2 else -1) * 2.0, al), 0, wob), smile=1, mouth=(.7, .9 * al if al > .3 else 0), brow=(.9 * al, -.5 * al), eye=1 + .2 * al, sq=1 + .04 * spring(t - 1.3, 3, 4))
            else:
                v, ax, w = fl[i]; q = fly((x, yy, slope(yy)), v, u, 9.5); g.pose(root=T(q + V((0, 0, 1))) @ Matrix.Rotation(w * u, 4, ax) @ T((0, 0, -1)), arms=((.7, -.1, 1.3), (-.7, -.1, 1.3)), feet=((.35, 0, 0), (-.35, 0, 0)), mouth=(.8, 1), brow=(1, -.5), eye=1.25)
        for f in pf: f.put(t)
        conf.put(t); s = ss(0, 2, t); cam(V((.7, lerp(12.6, 13.6, s), slope(14) + 4.7)) + shake(t, HT, .3, 4) + shake(t, 1.2, .03, 0) * (t < HT), (0, 24, slope(24) + lerp(1.2, 3.9, ss(1.5, 2.5, t))), 29)
    return 3.35, pose
# 3: the donut shop sign --------------------------------------------------------------------
def sign():
    scene(sun=(-.70, .5, -.55)); fontset(); town(); shop(); church(); c = Crane(); d = big(); g = groom(); bit = Prop(donut(.15, .068, n=34, spr=.009, seed=4)); zs = slope(SY); home = V((-8.9, SY, zs + 5.0 + RAD)); HT = 1.15; k0 = Pin(4, cloth("apr", "#FFFFFF", stripes("#FF9CC6")), hair=hair_cap("#1B1210"), hat=[(cyl(40, 1.15), mat("#FFFFFF", .5), T((0, .03, .62)) @ S(.24, .24, .16)), (sphere(), mat("#FFFFFF", .5), T((0, .03, .74)) @ S(.31, .31, .14))], sleeve="#FFFFFF", tash="#1B1210")
    pf = [Puffs(home + V((0, 0, -RAD)), 16, 3, HT, 6, .75, "#FFFFFF", .8, 2), Puffs((-1.6, 38.6, slope(38.6) + .2), 22, 5, HT + .78, 7, .65, "#EADFCB", 1., 1)]; sp = Bits(capsule(.075, .21, 12), [mat(c, .3) for c in SPR], 40, 4, HT, home, (6, -4, 3), (3, 3, 3), 10, spreadp=1.8, floor=lambda q: slope(q.y) + .08 if q.x > -7 else -99)
    def pose(t):
        a = 1.7 * (t - HT); u = t - HT; hit = home + V((-1.6, 2.6, .5))
        bl = hit + (V((1.5, 7.0, 15)) * (1 - math.cos(min(1.5, -u * 1.5))) * 1.1 if u < 0 else V((3.6, -5.4, .6)) * math.sin(min(2.6, u * 1.5)) * .8 + V((0, 0, .9 * math.sin(min(2.6, u * 1.5)) ** 2)))
        jy = math.atan2(bl.x - c.b.x, -(bl.y - c.b.y)); c.pose(jy, math.hypot(bl.x - c.b.x, bl.y - c.b.y), bl)
        if u < 0: p = home.copy(); d.put(roll(p, -.55, .2, 0))
        else:
            F = .78; land = V((-1.6, 38.6, 0)); land.z = slope(land.y) + RAD
            if u < F: k = u / F; p = home.lerp(land, k); p.z += 2.6 * 4 * k * (1 - k) * .55; d.put(roll(p, lerp(-.55, -.35, k), .2 + 3.2 * k, .5 * math.sin(math.pi * k)))
            else: w = u - F; y = land.y - 7.5 * w - 4 * w * w; p = V((land.x + .5 * w, y, slope(y) + RAD + 1.1 * abs(math.sin(4.6 * w)) * math.exp(-1.4 * w))); d.put(roll(p, -.35, 3.4 + (land.y - y) / RAD))
        ch = .5 + .5 * math.sin(t * 16); g.pose((-6.1, 41.9, slope(41.9) + .16), .75, arms=((.16, -.42, 1.13), (-.45, -.05, .35)), mouth=(.3, .25 * ch), head=(.0, .05, .05 * math.sin(8 * t)), look=(0, -.3), blink=.35); bit.put(g.QL @ T((0, -.04, .10)) @ R('X', 1.2) @ S(1.25))
        al = ss(HT, HT + .2, t); k0.pose((-5.9, 45.6, slope(45.6) + .16), .5 - .4 * al, arms=((.6, -.3, 1.35 + .15 * math.sin(12 * t)), (-.45, -.1, .4)) if al < .5 else ((.35, -.2, 1.9), (-.35, -.2, 1.9)), smile=1, mouth=(.7, al), head=(0, -.45 * al, 0), brow=(al, -.5 * al), eye=1 + .2 * al, sq=1 - .1 * spring(t - HT, 3, 5))
        for f in pf: f.put(t)
        sp.put(t); cam(V((3.9, 31.2, slope(31.2) + 1.7)) + shake(t, HT, .22, 5) + shake(t, HT + .78, .4, 5), V((-5.6, 44, zs + lerp(6.0, 6.6, ss(0, 1, t)))).lerp(V((-3.2, 40, zs + 3.4)), ss(HT + .1, HT + .9, t)), 27)
    return 2.55, pose
# 4: crane cabin -----------------------------------------------------------------------------
def cabin():
    scene(sun=(-.45, .75, -.5)); fontset(); y, dk = mat("#FFC21A", .4), mat("#3A3F4C", .6)
    for i, (p, s) in enumerate((((-9, 40, 2), 2.6), ((10, 46, 9), 3.2), ((0, 60, -6), 4), ((-16, 50, 14), 3))): cloud(p, s, i)
    for i in range(16): x = (i - 7.5) * 3.4; h = 5 + (i * 7 % 5) * 1.6; add(box(3, 3, 14, .1), mat(["#F26D5B", "#F7B733", "#4DB6AC", "#6C8AE4", "#F48FB1", "#8BC34A"][i % 6], .8), T((x, 30 + (i % 3) * 4, h - 14)))
    cabp = Prop([(box(.2, 1.9, .2, .05), y, T((sx * 1.18, .5, 2.75))) for sx in (1, -1)] + [(box(.2, .2, 2.9, .05), y, T((sx * 1.18, yy, 1.35))) for sx in (1, -1) for yy in (-.45, 1.4)] + [(box(2.7, 2.2, .22, .08), y, T((0, .5, 2.9))), (box(2.56, .24, .95, .08), y, T((0, -.45, .25))), (box(2.4, .1, 1.3, .03), dk, T((0, 1.42, .5))), (box(2.3, .5, .14, .05), dk, T((0, -.35, .8))), (box(.95, .25, 1.4, .12), mat("#B23A48", .6), T((0, .75, 1.15))), (box(.95, .8, .22, .1), mat("#B23A48", .6), T((0, .4, .45))), (cyl(24), mat("#E3263A", .3), T((.75, -.4, .92)) @ S(.09, .09, .1)), (cyl(24), mat("#7BE04B", .3, emit=.4), T((.5, -.4, .92)) @ S(.07, .07, .1))] + [(sphere(20), mat(c, .4), T((-.95 + i * .0, -.42, .9 + .0)) @ S(.07)) for i, c in enumerate(("#2EC4F0",))])
    lev = Prop([(capsule(.035, .42), mat("#E9EEF2", .2, metal=.8), S(1)), (sphere(), mat("#E3263A", .2, coat=1.), T((0, 0, .46)) @ S(.095))]); mug = Prop([(cyl(32), mat("#FFFFFF", .3), S(.095, .095, .2)), (cyl(32), mat("#4A2412", .2), T((0, 0, .096)) @ S(.08, .08, .02)), (tube(("mh",), [V((.1 + .06 * math.sin(a), 0, .06 * math.cos(a))) for a in np.linspace(0, math.pi, 12)], .018), mat("#FFFFFF", .3), S(1))])
    o = Pin(1, cloth("vest", "#FF7A1A", vest), hat=hardhat("#FFFFFF"), nose=(.075, .12), tash="#1B1210", legs="#2F5FD0", sleeve="#2F5FD0"); p = Pigeon(); HT = .95
    fe = Bits(mesh(("fea",), [(-.08, 0, 0), (0, -.025, .01), (.08, 0, .02), (0, .025, .01)], [(0, 1, 2, 3)]), [mat("#8FA3BD", .7), mat("#FFFFFF", .7)], 26, 3, HT, (0, -.4, 2.0), (0, -1.5, 1.5), (1.5, 1, 1.3), 1.6, 1.8, spreadp=.15); cof = Bits(sphere(12), mat("#5A2D16", .2), 14, 9, HT + .05, (.5, -.5, 1.5), (.8, -1.5, 3), (.9, .8, .9), 9, spreadp=.06, sz=.035)
    for q in cof.a: pass
    def pose(t):
        u = t - HT; k = out(0, .12, u); rock = .10 * spring(u, 1.6, 2.); C = R('Y', rock); cabp.put(C); L = T((-.52, -.38, .86)); hv = lerp(-.12, .85, k); LM = C @ L @ R('X', hv); lev.put(LM); hl = LM @ V((0, 0, .46)); inv = (C @ T((0, .35, .25 + Pin.LEG))).inverted()
        sip = ss(.1, .4, t) * (1 - ss(.7, .85, t)); hR = inv @ hl; ml = V((lerp(.42, .10, sip), lerp(-.5, -.42, sip), lerp(.55, 1.17, sip)))
        fl_ = flail(t, 1, 5)[0]; o.pose(root=C @ T((0, .35, .25)), lean=(-.35 * k * math.exp(-1.5 * max(0, u)) * 0 + .12 * k, .1 * math.sin(14 * t) * k), arms=((ml if u < 0 else (.55 + .1 * math.sin(20 * t), -.35, 1.35 + .15 * math.cos(23 * t))), hR), feet=((.2, -.35, 0), (-.2, -.35, 0)), head=(.35 * math.sin(17 * t) * k, -.12 * sip - .15 * k, 0), blink=.95 * sip, smile=1, mouth=(.8, k), brow=(.2 + .8 * k, 0), eye=1 + .2 * k, look=(.3 * math.sin(3 * t), -.2), grip=1)
        if u < 0: mug.put(o.QL @ T((0, -.07, .06)) @ R('X', -1.4 - .4 * sip) @ T((0, 0, .0)))
        else: q = fly((.35, -.65, 1.75), (1.3, -2.2, 3.4), u, 9); mug.put(T(q) @ R('Y', 9 * u) @ R('X', 5 * u))
        hd = o.H @ V((0, -.36, .27)); a = V((-2.6, -5.0, 3.6)); m = ss(.45, HT, t) ** 1.3
        if u < 0: q = a.lerp(hd, m); p.pose(T(q) @ R('Z', math.pi - .45) @ R('X', -.2), flap=.9 * math.sin(38 * t), head=(0, 0, 0))
        else: p.pose(o.H @ T((0, -.36, .30)) @ R('Z', math.pi + .1 * math.sin(23 * t)) @ R('X', -1.25 + .1 * math.sin(31 * t)), flap=.35 + .75 * math.sin(40 * t), head=(2.95 + .45 * math.sin(12 * t), -.35, .06))
        for f in (fe, cof): f.put(t)
        cam(V((lerp(.35, .15, ss(0, 2.5, t)), lerp(-3.45, -2.95, ss(0, HT, t)), 1.95)) + shake(t, HT, .10, 4), V((0, .3, 1.83)) + shake(t, HT, .06, 4), 33, rock * .5)
    return 2.5, pose
# 5: a pigeon, a dog, one sprinkle -----------------------------------------------------------
PX, PY = -6.0, 41.0
def ground(): return T((PX, PY, slope(PY) + .162)) @ R('X', sl(PY))
def sprinkle(k=1.): return Prop([(capsule(.02 * k, .062 * k), mat("#FF2E8A", .2, coat=1.), T((0, 0, -.031 * k)))])
def peck():
    scene(sun=(-.62, .72, -.55)); fontset(); town(); shop(); church(); Crane().pose(.9, 17, (0, 56, 40)); G = ground(); s = sprinkle(1.25); p = Pigeon(); d = Dog(); HT = 1.75
    pf = Puffs(G @ V((0, .3, .1)), 9, 3, HT, 1.3, .13, "#EADFCB", .5, .4); fe = Bits(mesh(("fea",), [(-.05, 0, 0), (0, -.016, .01), (.05, 0, .02), (0, .016, .01)], [(0, 1, 2, 3)]), [mat("#8FA3BD", .7), mat("#FFFFFF", .7)], 14, 3, HT, G @ V((-.05, .3, .4)), (0, 0, 1.2), (.7, .5, .6), 1.4, 2., spreadp=.1)
    def pose(t):
        s.put(G @ T((.05, 0, .026)) @ R('Z', .9) @ R('Y', math.pi / 2)); st = ss(.0, 1.2, t); w = t * 13 * (t < 1.2)
        x, y = lerp(-.75, -.18, st), lerp(1.25, .42, st); u = t - HT
        if u < 0: pk = ss(1.45, 1.6, t) * .75; p.pose(G @ T((x, y, .305)) @ R('Z', lerp(.75, .55, st)), head=(lerp(.0, -.2, st) + (.0 if t < 1.0 else 0), 0, .03 * abs(math.sin(w))), peck=pk, step=math.sin(w))
        else: q = V((x, y, .305)) + V((-.10 * u - .1 * u * u, -1.1 * u - 1.2 * u * u, 1.5 * u + 1.6 * u * u)); p.pose(G @ T(q) @ R('Z', .15) @ R('X', .35), flap=.15 + 1.05 * math.sin(36 * t), head=(.5 * math.sin(20 * t), -.2, 0))
        e = ss(.9, 1.65, t); lunge = out(HT - .12, HT + .1, t); bk = max(0, math.sin((t - HT) * 17)) if u > 0 else 0; run = t * 24 if .9 < t < 1.75 else None
        d.pose(G @ T((lerp(1.5, .62, e) - .12 * lunge, lerp(3.4, 1.35, e) - .42 * lunge, .315 + .05 * bk + (.05 * abs(math.sin(t * 24)) if run else 0))) @ R('Z', -.42) @ R('X', -.10 * lunge - .08 * bk), jaw=.15 + 1.2 * bk + (.4 if t < HT else 0), head=(-.05, .18 - .2 * bk), ear=.5 * bk + (.4 * abs(math.sin(t * 20)) if run else 0), tail=.7 * math.sin(t * 22), run=run)
        pf.put(t); fe.put(t); cam(G @ V((.10, -1.55 + .12 * ss(0, 2, t), .34)) + shake(t, HT, .03, 4), G @ V((.02, .5, .40 + .28 * ss(HT, HT + .5, t))), 30)
    return 2.75, pose
# 6: the one who dropped it ------------------------------------------------------------------
def bitten(k=1.):
    it = donut(.15, .068, n=60, spr=.0085, seed=4); r = random.Random(1); return Prop(it), Prop([(sphere(24), mat("#E8B36A", .8), S(.001))])
def culprit():
    scene(sun=(-.55, .75, -.6)); fontset(); town(); shop(); church(); Crane().pose(.9, 17, (0, 56, 40)); G = T((PX, PY, slope(PY) + .162)); s = sprinkle(1.25); g = groom(); D = Prop(donut(.17, .078, n=60, spr=.0095, seed=4)); H1 = .85
    g.attach([(sphere(20), mat(c, .5), T((.17 + .035 * math.cos(a), -.285 - .01, .80 + .035 * math.sin(a))) @ S(.03)) for c, a in (("#FF4F79", 0), ("#FFFFFF", 2.1), ("#FFB03A", 4.2))], "b")
    cru = Bits(sphere(10), mat("#E8B36A", .8), 0, 1, 0, (0, 0, 0), (0, 0, 0), (0, 0, 0))
    def pose(t):
        if t < H1: k = t / H1; z = .03 + .36 * (1 - k * k); x = 0
        elif t < H1 + .5: k = (t - H1) / .5; z = .03 + .13 * 4 * k * (1 - k); x = .05 * k
        elif t < H1 + .72: k = (t - H1 - .5) / .22; z = .03 + .025 * 4 * k * (1 - k); x = .05 + .02 * k
        else: z, x = .03, .07
        sp = min(t, H1 + .72); s.put(G @ T((x, 0, z)) @ R('Z', .6 + sp * 2) @ R('Y', sp * 7.5 if t < H1 + .5 else math.pi / 2) if t < H1 + .5 else G @ T((x, 0, z)) @ R('Z', .6 + sp * 2) @ R('Y', math.pi / 2))
        up = ss(1.5, 2.15, t); ch = abs(math.sin(t * 9.5)); lk = ss(3.35, 3.55, t)
        g.pose(G @ V((-.04, 1.0, .27)), 0, arms=((.20, -.52, .95 + .03 * math.sin(4 * t)), (-.46, -.08, .34)), mouth=(.25 + .15 * ch, .16 + .22 * ch) if t < 3.3 else (0, 0), smile=1.15, head=(.12 * math.sin(2 * t) * (1 - lk), .05 - .06 * ch * (1 - lk), .07 * math.sin(3 * t)), blink=.85 * (1 - ss(3.2, 3.35, t)) , look=(0, .1), brow=(-.05 + .5 * lk, 0), sq=1 + .015 * math.sin(9.5 * t))
        D.put(g.QL @ T((0, -.05, .13)) @ R('X', 1.75 + math.pi) @ R('Z', .4))
        e = G @ V((lerp(.12, .30, up), lerp(-.62, -1.75, up), lerp(.12, 1.75, up))); a = G @ V((lerp(.02, .0, up), lerp(.05, .95, up), lerp(.18, 1.72, up))); cam(e, a, lerp(30, 38, up), 0, G @ V((0, lerp(0, .75, up), lerp(.03, 1.9, up))), lerp(1.6, 5.5, up))
    return 4.4, pose
# 7: he looks at what he did, and bites again ------------------------------------------------
def again():
    scene(sun=(.04, -.66, -.75)); fontset(); town(crane=False); church(); shop(); bank(True); big().put(roll((0, -3.6, RAD + .15), .55, 1.2, .1)); GY = 45.6; G = T((-.2, GY, slope(GY))); g = groom(); D = Prop(donut(.17, .078, n=60, spr=.0095, seed=4)); s = sprinkle(1.4)
    pf = [Puffs((x, -6, 7), 7, i, -.9 + i * .55, 2.2, 2.0, "#77747E", 3.2, 13) for i, x in enumerate((-3, 2, 0, -1, 3))]; mo = Bits(NOTE(), [mat(c, .7, coat=0) for c in ("#5FBF5A", "#7ED474")], 140, 5, -3, (0, 4, 13), (0, 0, 2), (5, 5, 2.5), .8, 1.0, spin=5, spreadp=6, jit=3)
    r = random.Random(5); W = []
    for i, (x, y, c) in enumerate(((2.4, 33, "#E3263A"), (-2.8, 24, "#FFD23F"), (2.2, 14, "#2EC4B6"))): car(T((x, y, slope(y) + 1.35)) @ R('X', sl(y)) @ R('Z', .8 + i * 1.7) @ R('Y', math.pi), c)
    gs = [guest(i) for i in range(5)]
    def pose(t):
        turn = ss(.75, 1.15, t); lk = ss(1.55, 1.75, t); sh = ss(2.0, 2.2, t) * (1 - ss(2.75, 2.95, t)); bt = ss(2.95, 3.15, t); ch = bt * abs(math.sin((t - 3.0) * 10))
        hy = lerp(-.05, 0, turn); yw = lerp(.35, math.pi, turn)
        low = V((.30, -.45, .80)); mo_ = V((.09, -.44, 1.20)); wide = V((.62, -.25, .98)); L = low.lerp(wide, sh).lerp(mo_, bt); Rr = V((-.46, -.08, .36)).lerp(V((-.62, -.25, .98)), sh)
        g.pose(root=G @ R('Z', yw), arms=(L, Rr), head=(.0, .12 * lk * (1 - sh) - .05 * bt, .16 * sh), look=(0, 0) if lk < .5 else ((.55, -.9) if sh < .3 and bt < .3 else (0, .1)), brow=(.75 - .5 * bt, -.75 * (1 - bt)), eye=1.12 - .1 * bt, smile=-.6 if bt < .5 else 1, mouth=(.35, .8 * ss(2.9, 3.0, t) * (1 - ss(3.05, 3.15, t)) + .3 * ch), sq=1 + .05 * sh - .03 * ch, blink=.9 if 1.35 < t < 1.45 or bt > .9 else 0)
        D.put(g.QL @ T((0, -.05, .13)) @ R('X', 1.75 + math.pi) @ R('Z', .4)); u = t - 3.12; o = G @ R('Z', math.pi) @ V((.10, -.62, 1.62)); s.put(T(fly(o, (0, .12, .25), u, 4.2)) @ R('Y', 8 * u) @ R('X', 1 + 5 * u) if u > 0 else ZERO)
        for i, q in enumerate(gs):
            x, y = ((1.9, 27.5), (-1.7, 21), (.8, 18.5), (-2.4, 30.5), (3.3, 22))[i]; q.pose(root=T((x, y, slope(y) + .35)) @ R('X', sl(y)) @ R('Z', i * 1.3) @ R('X', -math.pi / 2 + .1 * math.sin(6 * t + i)), arms=((.6, 0, 1.3 + .1 * math.sin(9 * t + i)), (-.6, 0, 1.2)), mouth=(.3, .4), blink=.6)
        for f in pf: f.put(t)
        mo.put(t); f = ss(3.05, 3.8, t); cam(V((.5, GY + lerp(3.9, 3.35, ss(0, 3, t)), slope(GY + 3.5) + 1.35)) , V((-.1, GY, slope(GY) + 1.45)).lerp(V((-.1, GY - .3, slope(GY) + 1.1)), f), 31, 0, G @ V((0, 0, 1.5)), 11)
    return 3.9, pose
SHOTS = dict(hill=hill, crash=crash, wedding=wedding, sign=sign, cabin=cabin, peck=peck, culprit=culprit, again=again)
if __name__ == "__main__":
    mode, name = sys.argv[1:3]; dur, pose = SHOTS[name](); s = bpy.context.scene
    if mode == "still":
        ts = [float(x) for x in sys.argv[3].split(",")]
        for i, t in enumerate(ts): FR[0] = i + 1; pose(t); 
        bake(); quality(int(os.environ.get("PCT", 30)), int(os.environ.get("SPP", 8)))
        for i, t in enumerate(ts): s.frame_set(i + 1); s.render.filepath = f"/tmp/who/{name}_{t:.2f}.jpg"; bpy.ops.render.render(write_still=True)
    else:
        n = round(dur * FPS); a, b = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, n)
        for f in range(-1, n + 1): FR[0] = f + 1; pose(max(0, f / FPS))
        bake(); quality(int(os.environ.get("PCT", 67)), int(os.environ.get("SPP", 8))); s.render.use_motion_blur = 'NOBLUR' not in os.environ; s.render.motion_blur_shutter = .4; od = os.environ.get("OUT", "/home/user/bl/fr"); os.makedirs(f"{od}/{name}", exist_ok=True)
        for f in range(a, b):
            fp = f"{od}/{name}/{f:04d}.jpg"
            if os.path.exists(fp) and os.path.getsize(fp) > 1000: continue
            s.frame_set(f + 1); s.render.filepath = fp + ".tmp.jpg"; bpy.ops.render.render(write_still=True); os.replace(fp + ".tmp.jpg", fp)
        print("DONE", name, n)
