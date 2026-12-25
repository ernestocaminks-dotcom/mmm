"""Who started this? 02: the elephant and the pepper. The last picture causes the first one.
python film02.py still SHOT sec[,sec..]   |   python film02.py render SHOT"""
import os, sys, random, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import kit; from kit import *
import film01 as f1; from film01 import Puffs, Bits, flail, fly, guest, fontset
DUSK = ("#4B49B8", "#FFB490"); SUN = (-.55, .62, -.55)
def wood(c="#8A4B22"): return mat(c, .45)
# ---- places ----
def dining(hole=False):
    """dining room, open towards -y. ceiling at 4.6 with a 3.2 m square that can break"""
    red, gold, cr = mat("#A3263A", .7), mat("#E2A93B", .35, metal=.5), mat("#F6E7CB", .6)
    for i in range(14):
        for j in range(12): add(box(.99, .99, .1, .0), mat("#F3E3C6" if (i + j) % 2 else "#7A2E3A", .25, coat=.5), T((-6.5 + i, -5.5 + j, -.05)))
    add(box(14, .2, 4.8, 0), red, T((0, 5, 2.3))); [add(box(.2, 12, 4.8, 0), red, T((sx * 4.6, 0, 2.3))) for sx in (1, -1)]
    add(box(14, .3, 1.1, .02), wood(), T((0, 4.9, .55))); add(box(14, .4, .1, .02), gold, T((0, 4.88, 1.12))); add(box(14, .5, .25, .05), gold, T((0, 4.8, 4.45)))
    for sx in (1, -1): add(box(.3, 12, 1.1, .02), wood(), T((sx * 4.5, 0, .55))); add(box(.4, 12, .1, .02), gold, T((sx * 4.48, 0, 1.12)))
    for x, w, c in ((-3.1, 1.2, "#2E9BE6"), (3.3, 1.3, "#7BC043")):
        add(box(w + .3, .1, 1.7, .05), gold, T((x, 4.85, 2.7))); add(box(w, .1, 1.4, 0), mat(c, .5), T((x, 4.80, 2.7))); add(sphere(), mat("#FFD23F", .5), T((x + .1, 4.76, 2.8)) @ S(.33, .03, .33)); add(sphere(), mat("#1B4F8C" if x < 0 else "#2F6B34", .5), T((x - .15, 4.76, 2.25)) @ S(.55, .025, .3))
    add(box(1.7, .3, 3.0, .05), gold, T((-.1, 4.86, 1.5))); add(box(1.4, .3, 2.75, .02), mat("#FFF3D0", .4, emit=.5), T((-.1, 4.80, 1.4)))       # kitchen door, light behind
    c = mat("#F1DDBB", .8, coat=0)
    for x, y, a, b in ((-4.4, 0, 5.6, 14), (4.4, 0, 5.6, 14), (0, -4.3, 3.2, 5.4), (0, 4.3, 3.2, 5.4)): add(box(a, b, .3, 0), c, T((x, y, 4.75)))
    area((0, -5.6, 5.2), (0, .5, 1.4), 4.5, 520, "#FFE2B8"); area((-3.6, 1.0, 4.3), (0, 2, 0), 1.6, 120, "#FFC27A"); area((3.6, 1.0, 4.3), (0, 2, 0), 1.6, 120, "#FF9FB0"); area((0, 2.5, 7.5), (0, 0, 0), 1.5, 260 if hole else 0.001, "#FFD9B0")
def table(M, k=1., cloth_="#FFFFFF"):
    it = [(pleats(("cloth", k), .80, 1.0, .92, .10, 16, .0), mat(cloth_, .7, coat=0), S(1)), (cyl(64), mat(cloth_, .7, coat=0), T((0, 0, .91)) @ S(.81, .81, .03))]; group(it, M)
def dish(M, food="#7BC043"): return [(cyl(48, .7), mat("#FFFFFF", .15, coat=.8), M @ R('X', math.pi) @ S(.24, .24, .035)), (cyl(48), mat("#E2A93B", .3, metal=.6), M @ T((0, 0, .014)) @ S(.215, .215, .004)), (cyl(48), mat("#FFFFFF", .15), M @ T((0, 0, .017)) @ S(.20, .20, .004)), (sphere(20), mat(food, .4), M @ T((0, 0, .05)) @ S(.09, .09, .06))]
def candle(M): group([(cyl(20), mat("#FFF6E0", .5), M @ T((0, 0, .14)) @ S(.035, .035, .28)), (sphere(16), mat("#FFB52E", .4, emit=5), M @ T((0, 0, .33)) @ S(.028, .028, .06)), (cyl(24, .5), mat("#E2A93B", .3, metal=.7), M @ T((0, 0, .015)) @ S(.09, .09, .03))], S(1))
class Chandelier:
    def __init__(s):
        g = mat("#E2A93B", .25, metal=.7); it = [(capsule(.03, 1.1), g, T((0, 0, -1.1))), (sphere(), g, T((0, 0, -1.15)) @ S(.14, .14, .2))]
        for i in range(8): a = i * math.pi / 4; p = V((.75 * math.cos(a), .75 * math.sin(a), -1.05)); it += [(capsule(.022, .75), g, T((0, 0, -1.15)) @ R('Z', a) @ R('Y', 1.45)), (cyl(16), mat("#FFF6E0", .5), T(p + V((0, 0, .1))) @ S(.03, .03, .18)), (sphere(16), mat("#FFC24A", .4, emit=6), T(p + V((0, 0, .24))) @ S(.035, .035, .065)), (sphere(12), mat("#DFF3FF", .05, coat=1.), T(p + V((0, 0, -.1))) @ S(.04, .04, .07))]
        s.p = Prop(it)
    def put(s, p, a, b=0): s.p.put(T(p) @ R('Y', a) @ R('X', b))
def lady(): return Pin(2, None, "#19B5A5", hair=bun("#1B1210") + [(sphere(16), mat("#E3263A", .5), T((.2, -.08, .6)) @ S(.09))], nose=(.04, .10), gown=True, legs=SKIN[2], shoe="#19B5A5", brow="#1B1210", eyes=1.1)
def lover(): return Pin(1, cloth("lover", "#3A57C4", suit("#263C8C", "#FFD23F")), hair=curls("#1B1210"), nose=(.055, .17), sleeve="#3A57C4", legs="#263C8C", brow="#1B1210")
def ringprop(): 
    a = [V((.075 * math.cos(x), .0, .075 * math.sin(x))) for x in np.linspace(0, 6.283, 40)]; vs = []; n = 40; m = 12
    for i in range(n): u = i / n * 6.283; vs += [((.085 + .02 * math.cos(v)) * math.cos(u), .02 * math.sin(v), (.085 + .02 * math.cos(v)) * math.sin(u)) for v in np.linspace(0, 6.283, m, endpoint=False)]
    me = mesh(("ring",), vs, [(i * m + j, ((i + 1) % n) * m + j, ((i + 1) % n) * m + (j + 1) % m, i * m + (j + 1) % m) for i in range(n) for j in range(m)])
    return Prop([(me, mat("#FFC21A", .15, metal=.9), S(1)), (sphere(8), mat("#DDF6FF", .03, coat=1., emit=.6), T((0, 0, .15)) @ S(.06, .06, .055))])
def fall_debris(H, seed=3, n=4):
    r = random.Random(seed); out_ = []; c = mat("#F1DDBB", .8, coat=0); w = wood("#7A4A2A")
    for i in range(n):
        for j in range(n): p = V((-1.2 + i * .8, -1.2 + j * .8, 4.75)); out_.append((add(box(.79, .79, .3, .03), c), p, V((p.x * r.uniform(1.5, 2.6), p.y * r.uniform(1.2, 2.4) - .6, r.uniform(-3, 2))), V([r.uniform(-1, 1) for _ in "123"]).normalized(), r.uniform(2, 6)))
    for i in range(5): out_.append((add(box(.16, 1.9, .16, .02), w), V((-1.2 + i * .6, 0, 5.0)), V((r.uniform(-3, 3), r.uniform(-2, 2), r.uniform(-2, 1))), V([r.uniform(-1, 1) for _ in "123"]).normalized(), r.uniform(2, 5)))
    def put_(t):
        for o, p, v, ax, w_ in out_:
            u = max(0, t - H); q = fly(p, v, u, 11); f = .16
            if q.z < f: q.z = f; u = min(u, .95)
            put(o, T(q) @ Matrix.Rotation(w_ * u, 4, ax))
    return put_

# 1a ---------------------------------------------------------------------------------------
def sky():
    scene(sun=SUN, sky=DUSK); fontset(); P = ["#6C5BD6", "#E8648C", "#F2A65A", "#3FA7A0", "#C74B6B", "#5A6FD0"]
    for i in range(26): x = (i % 7 - 3) * 8.5 + (i * 37 % 5); y = 14 + (i // 7) * 11; h = 5 + (i * 53 % 7) * 1.5; building(T((x, y, -h * .1)), 7.6, h, 7, P[i % 6], floors=max(2, int(h // 2.6)), cols=3, awn=None, seed=i, door=False)
    add(box(200, 200, .2, 0), mat("#6B5A8E", .9), T((0, 60, -1)))
    M = T((0, 0, 0)); g = mat("#E2A93B", .3, metal=.5); group([(box(9, 8, 8, .05), mat("#A3263A", .7), T((0, 4, 1.4))), (box(9.6, 8.6, .4, .06), mat("#F6E7CB", .6), T((0, 4, 5.5))), (box(6.4, .3, 1.2, .1), mat("#2A1430", .4), T((0, -.35, 4.4))), (box(6.7, .2, 1.5, .1), g, T((0, -.25, 4.4)))], M); text("LE FANCY", mat("#FFE08A", .4, emit=2.2), T((0, -.55, 4.4)) @ R('X', math.pi / 2), 1.1, .05, kit.FONT)
    for x in (-2.8, 0, 2.8): it = []; window(it, T((x, -.02, 2.2)), 1.3, 1.9, "#E2A93B", True); group(it, M)
    for i, (p, s) in enumerate((((-16, 60, 22), 3.5), ((14, 70, 30), 4), ((-4, 80, 14), 3))): cloud(p, s, i)
    e = Elephant(); pf = [Puffs((0, 3.6, 5.8), 26, 3, 1.02, 9, 1.2, "#F6E0D0", 1.2, 5)]; ch = Bits(box(.5, .5, .2, .03), mat("#F6E7CB", .8), 18, 4, 1.02, (0, 3.6, 5.8), (0, -3, 8), (4, 3, 2), 14); st = Bits(sphere(10), [mat("#FFD23F", .4, emit=.5), mat("#FF5FA2", .4), mat("#FFFFFF", .4)], 0, 1, 0, (0, 0, 0), (0, 0, 0), (0, 0, 0))
    def pose(t):
        k = cl(t / 1.05); p = V((-.9, -2.2, 12.8)).lerp(V((0, 3.6, 4.2)), k ** 1.25) + V((0, 0, 1.2 * math.sin(math.pi * k))); w = t * 22
        e.pose(T(p) @ R('Z', .25 * math.sin(5 * t)) @ T((0, 0, 1.4)) @ R('X', .38) @ R('Y', .22 * math.sin(4 * t)) @ T((0, 0, -1.4)), trunk=((.15 * math.sin(w), -.9, .3), (.3 * math.sin(w + 1), -.9, 1.0), (.4 * math.sin(w + 2), -.6, 1.7)), ears=-.35 + .55 * math.sin(w * 1.3), arms=((1.55, -.5, 1.9 + .35 * math.sin(w)), (-1.55, -.5, 1.9 - .35 * math.sin(w))), legs=((.95, -.9, .35 + .25 * math.cos(w)), (-.95, -.9, .35 - .25 * math.cos(w))), mouth=1, eye=1.3, brow=(1, -.7), look=(0, -.7)) if t < 1.06 else e.pose(T((0, 3.6, -30)))
        for f in pf + [ch]: f.put(t)
        cam(V((1.6, -9.6, 7.4)) + f1.shake(t, 1.02, .4, 4), V((-.3, -1.6, 13.0)).lerp(V((0, 3, 6.9)), ss(.0, 1.0, t)), 27, .05 * math.sin(3 * t))
    return 1.35, pose
# 1b ---------------------------------------------------------------------------------------
CH = [(-2.9, 2.6, 0), (2.9, 2.4, 6)]
def dinner_set(wreck=False):
    scene(sun=(.10, .22, -1), power=5, sky=DUSK); fontset(); dining(wreck)
    for x, y, c in CH: table(T((x, y, 0))); candle(T((x + .3, y - .3, .93)))
def dinner():
    dinner_set(); H = .28; top = Prop([(cyl(64), mat("#FFFFFF", .7, coat=0), T((0, 0, .0)) @ S(.95, .95, .06)), (pleats(("cloth", 2), .94, 1.1, 0, -.75, 16, .0), mat("#FFFFFF", .7, coat=0), S(1))]); a, b = lover(), lady(); g1, g2 = guest(5), guest(1); w = waiter(); k = chef(); tray = Prop([(cyl(48), mat("#DDE3EA", .15, metal=.9), S(.34, .34, .03))] + dish(T((0, 0, .04))))
    e = Elephant(); ch = Chandelier(); rg = ringprop(); deb = fall_debris(.10); bx = Prop([(box(.16, .16, .09, .02), mat("#E3263A", .5), S(1)), (box(.16, .16, .05, .02), mat("#E3263A", .5), T((0, .09, .09)) @ R('X', 1.3))])
    r = random.Random(4); pl = [(Prop(dish(S(1), c)), V((x, y, .98)), V((x * 5, y * 4 - 1.5, r.uniform(5, 8))), V([r.uniform(-1, 1) for _ in "123"]).normalized(), r.uniform(5, 11)) for x, y, c in ((.45, -.35, "#E3263A"), (-.45, -.3, "#7BC043"), (0, .5, "#FF8A1F"), (.5, .3, "#E3263A"))]
    sp = Bits(tube(("spag",), [V((.05 * math.sin(i * 1.1), i * .055 - .25, .05 * math.cos(i * .9))) for i in range(12)], .016, 8), mat("#FFD86B", .4), 46, 3, H, (0, -.2, 1.0), (0, -1.6, 6), (2.6, 1.6, 1.6), 9.8, floor=.05, spreadp=.4, jit=.05); to = Bits(sphere(16), [mat("#E3263A", .3), mat("#7BC043", .4), mat("#8E2C1E", .4)], 30, 6, H, (0, -.2, 1.0), (0, -1.5, 5), (2.6, 1.6, 1.6), 9.8, floor=.07, spreadp=.4, jit=.05, sz=.10); pf = [Puffs((0, .2, .4), 40, 2, H, 8, .62, "#F6E7CB", .62, .9), Puffs((0, 0, 4.4), 22, 5, .10, 5, .55, "#F6E7CB", .6, .4)]
    def pose(t):
        u = t - H; hit = u >= 0; sh_ = ss(1.75, 1.95, t); tc_ = ss(2.15 , 2.3, t); al = ss(H, H + .12, t); z = 7.0 - 5.9 * (t / H) ** 1.2 if not hit else .30 + .34 * spring(u, 2.4, 4.5); sq = 1 - .30 * spring(u + .03, 2.4, 4.5) if hit else 1.12
        cq = ss(1.15, 1.5, t); tp = V((.95 + .12 * math.sin(9 * t) * ss(1.7, 1.9, t), -1.35, .75 + .10 * abs(math.sin(9 * t)) * ss(1.7, 1.9, t))); up = ss(.95, 1.35, t)
        e.pose(T((0, 0, z)), sq=sq, trunk=(V((0, -1.0, -.2)).lerp(V((.15, -1.15, -.35)), up), V((0, -1.2, -.8)).lerp(V((.75, -1.55, -.55)), up), V((.0, -1.4, -1.0)).lerp(tp, up)), ears=(-.2 if not hit else .35 + .5 * spring(u, 2.5, 3)), arms=((1.25 + .2 * sh_, -.5, .95 + .75 * sh_), (-1.25 - .2 * sh_, -.5, .95 + .75 * sh_)) if hit else ((1.4, -.4, 2.0), (-1.4, -.4, 2.0)), eye=1.25 - .2 * cq + .15 * ss(2.35, 2.5, t), brow=(.8 - .3 * cq, -.6), look=(.55 * cq * (1 if t < 2.1 else 0), .5 * cq if t < 2.1 else 0), mouth=.9 * (1 - cq) + .25 * cq, blink=1 if 2.2 < t < 2.3 else 0, head=(-.22 * cq, .05, 0))
        q = V((0, 0, .95 - .82 * out(0, .1, u) if hit else .95)); top.put(T(q) @ R('Y', .06 * al))
        for p, p0, v, ax, w_ in pl:
            if not hit: p.put(T(p0)); continue
            q = fly(p0, v, u, 10); uu = u
            if q.z < .06: q.z = .06; uu = 1.2
            p.put(T(q) @ Matrix.Rotation(w_ * min(uu, 1.2), 4, ax))
        for sx, P in ((-1, a), (1, b)):
            q0 = V((sx * 1.55, -.55, 0)); 
            if not hit: P.pose(q0 - V((0, 0, .32 if sx < 0 else 0)), -sx * -1.15 if sx < 0 else -1.05, arms=((.25, -.62, 1.0), (-.25, -.62, 1.0)) if sx < 0 else ((.22, -.33, 1.08), (-.22, -.33, 1.08)), feet=((.16, -.25, .30), (-.16, .45, .32)) if sx < 0 else None, smile=1, brow=(.6, -.2), look=(0, .3 if sx < 0 else -.3), eye=1.1)
            else:
                k_ = cl(u / .75); q = q0.lerp(V((sx * 1.02, -2.5, 0)), out(0, .75, u)); q.z = 1.7 * 4 * k_ * (1 - k_) * .55 - .42 * ss(.6, .75, u); rl = 6.283 * ss(0, .72, u)
                P.pose(root=T(q) @ R('Z', lerp(-sx * 1.0, sx * -.35, k_)) @ T((0, 0, 1)) @ R('X', rl) @ T((0, 0, -1)), arms=flail(t + sx, 1, 4) if u < .8 else ((.6, -.25, .5 + .5 * ss(1.0, 1.3, u)), (-.6, -.25, .5 + .5 * ss(1.0, 1.3, u))), feet=((.24, -.62, .42), (-.24, -.62, .42)) if u > .5 else ((.2, -.3, .1), (-.2, .2, .1)), mouth=(.8, 1 if u < 1.2 else .5), brow=(1, -.6), eye=1.25, head=(sx * (.0 if u < .9 else 1.9 * ss(.9, 1.15, u) * (1 - tc_)), -.15 * ss(.9, 1.15, u) * (1 - tc_), 0), look=(0, .3 * (1 - tc_)))
        if not hit: rgp = V((-.95, -.85, 1.1)); rg.put(T(rgp)); bx.put(T(rgp - V((.02, 0, .10))) @ R('Z', 1.2))
        else:
            v = cl(u / 1.25); q = V((-.95, -.85, 1.1)).lerp(e.tip.translation, v ** .8) + V((0, -.4 * math.sin(math.pi * v), 2.6 * 4 * v * (1 - v) * .5)); rg.put(T(q) @ R('Y', 10 * v) @ R('Z', 7 * v) if v < 1 else e.tip @ T((0, 0, -.03)) @ R('X', math.pi / 2) @ S(1.35)); bx.put(T(fly((-.95, -.85, 1), (-2.5, -1.5, 4), u, 9) if u < .8 else V((-3, -2, -1))) @ R('X', 7 * u))
        for P, (x, y, _), i in ((g1, CH[0], 0), (g2, CH[1], 1)): P.pose((x + (.0), y + .95, .25), 0, arms=((.35, -.45, .75), (-.35, -.45, .75)) if not hit else ((.6, -.2, 1.5 + .1 * math.sin(20 * t + i)), (-.6, -.2, 1.5)), mouth=(.7, al), brow=(al, -.5 * al), smile=1, eye=1 + .2 * al, look=((.4, 0) if i == 0 else (-.4, 0)))
        w.pose((1.35, 3.7, 0), -.3, arms=((.55, -.3, 1.2), (-.5, -.1, .4)) if t < .6 else ((.55, -.3, 1.2 - .6 * ss(.6, .8, t)), (-.3, -.35, 1.3)), smile=1, mouth=(.6, al), eye=1 + .2 * al, brow=(al, 0)); tray.put(w.QL @ T((0, -.05, .2)) if t < .7 else T(fly(w.QL.translation + V((0, 0, .2)), (.5, -1, 1), t - .7, 9) if t < 1.25 else (2, 3, .06)) @ R('X', 3 * min(.55, t - .7)))
        k.pose((-.35, 4.45, 0), .1, arms=((.35, -.3, 1.5), (-.35, -.3, 1.5)) if hit else ((.4, -.3, .8), (-.45, -.1, .4)), smile=1, mouth=(.7, al), eye=1 + .25 * al, brow=(al, -.5 * al)); ch.put((0, 2.2, 4.6), .5 * math.sin(6.5 * max(0, u)) * math.exp(-.7 * max(0, u)) * al, .15 * al * math.sin(5 * u))
        deb(t); sp.put(t); to.put(t); [f.put(t) for f in pf]
        cam(V((.0, lerp(-7.9, -7.3, ss(0, 2.5, t)), 1.75)) + f1.shake(t, H, .35, 4.5), V((0, 0, 1.95)) + f1.shake(t, H, .2, 4.5), 31, .02 * math.sin(2 * t))
    return 3.1, pose
# 2 + 3 circus -----------------------------------------------------------------------------
PIV = V((-.2, 0, .85)); PL = 2.35; YAW = .38
def circus(crowd=True):
    scene(sun=(-.45, .72, -.62), sky=DUSK); fontset(); add(box(120, 120, .2, 0), mat("#7DB85A", .9, coat=0), T((0, 20, -.12)))
    add(cyl(96), mat("#F0C877", .9, coat=0), T((0, 1, 0)) @ S(5.6, 5.6, .06))
    for i in range(40): a = i / 40 * 6.283; add(box(.86, .32, .42, .06), mat("#E3263A" if i % 2 else "#FFFFFF", .5), T((5.6 * math.cos(a), 1 + 5.6 * math.sin(a), .18)) @ R('Z', a + math.pi / 2))
    n = 28; R0 = 13.5; tc = V((0, 21, 0))
    for i in range(n):          # the tent: walls and roof in stripes
        a, b = i / n * 6.283, (i + 1) / n * 6.283; m = mat("#E3263A" if i % 2 else "#FFF4E0", .75, coat=0); P = lambda r, z, q: (tc.x + r * math.cos(q), tc.y + r * math.sin(q), z)
        for r0, z0, r1, z1 in ((R0, 0, R0 * .96, 6), (R0 * 1.06, 5.7, 4.2, 11.5), (4.2, 11.5, .2, 17.5)): add(mesh(("tent", i, z0), [P(r0, z0, a), P(r0, z0, b), P(r1, z1, b), P(r1, z1, a)], [(0, 1, 2, 3)], smooth=False), m)
    add(cyl(20), mat("#E2A93B", .3, metal=.6), T(tc + V((0, 0, 18.4))) @ S(.12, .12, 2.4)); add(mesh(("flag",), [(0, 0, 0), (2.2, 0, -.5), (0, 0, -1.0)], [(0, 1, 2)], smooth=False), mat("#FFD23F", .6), T(tc + V((0, 0, 19.5))))
    for j, (x0, x1) in enumerate(((-9, 0), (0, 9))):
        for i in range(12): k = (i + .5) / 12; x = lerp(x0, x1, k); add(mesh(("bunt",), [(-.28, 0, 0), (.28, 0, 0), (0, 0, -.62)], [(0, 1, 2)], smooth=False), mat(["#FFD23F", "#2EC4F0", "#FF5FA2", "#7BE04B"][i % 4], .6), T((x, 6.6, 6.2 - 1.3 * 4 * k * (1 - k))))
    [add(cyl(16), mat("#E2A93B", .4), T((x, 6.7, 3.2)) @ S(.09, .09, 6.4)) for x in (-9, 0, 9)]
    for i, (p, s) in enumerate((((-15, 60, 30), 4), ((16, 66, 26), 4), ((-3, 70, 40), 3))): cloud(p, s, i)
    G = [guest(i % 9) for i in range(10)] if crowd else []
    for i in range(3): add(box(9.6, .8, .5 + i * .45, .03), mat("#8E5BFF" if i % 2 else "#2E9BE6", .6), T((0, 5.6 + i * .8, .25 + i * .22)))
    def crowd_(t, t0, up=1.):
        for i, g in enumerate(G): row = i // 5; al = ss(t0 + .03 * i, t0 + .15 + .03 * i, t); g.pose(((i % 5 - 2) * 1.75 + (.6 if row else 0) - .3, 5.6 + row * .8, .5 + row * .45), 0, arms=((.5, -.3, .9 + .9 * al + .1 * math.sin(16 * t + i)), (-.5, -.3, .9 + .9 * al - .1 * math.sin(16 * t + i))), smile=1, mouth=(.7, al), head=(0, -.55 * al * up, 0), eye=1 + .2 * al, brow=(al, -.4 * al), sq=1 + .03 * math.sin(9 * t + i) * (1 - al))
    return crowd_
def plankset():
    s = Prop([(box(PL * 2 + .3, .75, .14, .04), mat("#2EC4F0", .4), S(1))] + [(box(.12, .78, .16, .02), mat("#FFFFFF", .4), T((x, 0, 0))) for x in (-1.8, -.9, .9, 1.8)] + [(cyl(40), mat("#FFD23F", .4), T((sx * PL * .93, 0, .10)) @ S(.42, .36, .07)) for sx in (1, -1)])
    group([(cyl(3, .25), mat("#E3263A", .4), T((0, 0, .40)) @ R('Z', math.pi / 2) @ S(.62, .62, .8))], T(PIV - V((0, 0, .85))) @ R('Z', YAW)); return s
def plank(a): return T(PIV) @ R('Z', YAW) @ R('Y', a)
def podium(p):
    group([(cyl(48, .9), mat("#8E5BFF", .4), T((0, 0, 1.0)) @ S(.95, .95, 2.0)), (cyl(48), mat("#FFD23F", .3), T((0, 0, 2.03)) @ S(.95, .95, .12))] + [(sphere(20), mat("#FFF3C4", .3, emit=1.5), T((.93 * math.cos(a), .93 * math.sin(a), 1.9)) @ S(.07)) for a in np.arange(0, 6.2, .52)] + [(sphere(8), mat("#FFD23F", .4), T((.9 * math.cos(a), .9 * math.sin(a), 1.0)) @ S(.2, .2, .28)) for a in np.arange(0, 6.2, .785)], T(p))
def barbell(): 
    k, g = mat("#22242E", .3, coat=.6), mat("#DDE3EA", .2, metal=.9); it = [(cyl(20), g, R('Y', math.pi / 2) @ S(.045, .045, 2.1))]
    for sx in (1, -1): it += [(sphere(40), k, T((sx * .98, 0, 0)) @ S(.42)), (cyl(40), mat("#FFFFFF", .5), T((sx * .98, -.34, 0)) @ R('X', math.pi / 2) @ S(.27, .27, .16))]
    p = Prop(it); p.t = [text("1T", mat("#E3263A", .5), S(1), .34, .01, kit.FONT) for _ in "12"]; return p
def putbar(b, M):
    b.put(M)
    for o, sx in zip(b.t, (1, -1)): put(o, M @ T((sx * .98, -.43, 0)) @ R('X', math.pi / 2))
SM = V((2.35, 1.25, 2.1))
def seesaw():
    cr = circus(); e = Elephant(); s = plankset(); podium(SM - V((0, 0, 2.1))); m = strongman(); b = barbell(); H = 1.05; pf = [Puffs(PIV + V((2.0, .6, -.5)), 12, 3, H, 5, .6, "#F0D9A8", .8, 1), Puffs(PIV + V((-2.0, -.8, -.2)), 10, 4, H + .08, 5, .5, "#F0D9A8", .8, 1)]; ball = Prop([(sphere(), mat("#FFD23F", .2, coat=1.), S(.34)), (cyl(48), mat("#E3263A", .3), S(.342, .342, .12)), (sphere(20), mat("#2E9BE6", .3), T((0, 0, .3)) @ S(.12, .12, .06))])
    A0 = -.34; cf = Bits(mesh(("pt",), [(-.07, -.05, 0), (.07, -.05, .02), (.07, .05, 0), (-.07, .05, .02)], [(0, 1, 2, 3)]), [mat(c, .7, coat=0) for c in ("#FF5FA2", "#FFFFFF", "#FFD23F", "#2EC4F0")], 90, 3, H + .1, (0, 1.5, .5), (0, 0, 9), (3, 2, 2), 3, 1.3)
    def pose(t):
        a = A0 + (.70) * out(H, H + .10, t) + .10 * spring(t - H - .08, 4, 6); P = plank(a); s.put(P); u = t - H - .03; seat = P @ V((-PL * .93, 0, .12)); w = t * 20
        ease = ss(H - .25, H - .1, t)
        if u < 0: bob = .03 * math.sin(6 * t); e.pose(T(seat) @ R('Z', .1), trunk=((0, -1.0, .1), (0, -1.45, .4), (0, -1.15, 1.35)), ears=.35 + .2 * math.sin(6 * t), arms=((1.35, -.4, 1.75 + bob), (-1.35, -.4, 1.75 - bob)), legs=((.62, -.9, .1), (-.62, -.9, .1)), mouth=.3, blink=.0 if ease else (.9 if .2 < t < .8 else 0), brow=(.5, 0), eye=1 + .25 * ease, look=(.9 * ease, .3 * ease), sq=1 + .02 * math.sin(12 * t)); ball.put(e.tip @ T((0, 0, .36)) @ R('Y', 3 * t))
        else:
            q = V(plank(A0) @ V((-PL * .93, 0, .12))) + V((.15 * u, .6 * u, 15.5 * u - 3.2 * u * u)); sq = 1.35 - .35 * ss(0, .35, u); e.pose(T(q) @ T((0, 0, 1)) @ R('Y', .5 * u) @ R('X', -.25 * u) @ T((0, 0, -1)), trunk=((.1 * math.sin(w), -.95, -.4), (.2 * math.sin(w), -1.0, -1.2), (.3 * math.sin(w + 1), -.8, -1.9)), ears=-.2 + .6 * math.sin(w * 1.2), arms=((1.2, -.4, .7 + .3 * math.sin(w)), (-1.2, -.4, .7 - .3 * math.sin(w))), legs=((.6, -.5, -.3 + .2 * math.sin(w)), (-.6, -.5, -.3 - .2 * math.sin(w))), mouth=1, eye=1.35, brow=(1, -.7), look=(0, -.9), sq=sq); ball.put(T(fly(V((-1.9, -1.2, 4.0)), (-1.6, -1.5, 3), u, 9)) @ R('X', 5 * u))
        end = plank(a) @ V((PL * .93, 0, .55)); k = cl((t - .55) / (H - .55)); q = V((1.95, .55, 4.1)).lerp(plank(A0) @ V((PL * .93, 0, .6)), k * k) if t < H else end; putbar(b, T(q) @ R('Z', YAW * .3) @ R('Y', .5 * k * (1 - k) + (a - A0) * .5))
        ac = ss(.35, .5, t); m.pose(SM, -.2, arms=((.55, -.45, 1.5 - .9 * ac), (-.55, -.45, 1.5 - .9 * ac)), lean=(.45 * ac * (1 - ss(1.2, 1.5, t)), 0), head=(0, .35 * ac * (1 - ss(1.2, 1.5, t)) - .5 * ss(1.4, 1.7, t), 0), mouth=(.7, ac), blink=1 if .35 < t < .8 else 0, eye=1.2, brow=(1, -.4), smile=1)
        cr(t, H + .05); [f.put(t) for f in pf + [cf]]
        cam(V((-.35, -11.0, 1.9)) + f1.shake(t, H, .25, 5), V((-.15, 0, 3.25)).lerp(V((-.8, 1.2, 9.6)), ss(H + .12, H + .95, t)) + f1.shake(t, H, .15, 5), lerp(27, 31, ss(1.2, 2, t)))
    return 2.75, pose
def sneeze():
    cr = circus(True); podium(SM - V((0, 0, 2.1))); m = strongman(); b = barbell(); H = 1.62; pc = Puffs(SM + V((-1.9, -1.0, 1.5)), 0, 1, 0); n = 9; r = random.Random(3); cl_ = [(add(sphere(28), smoke("#8E8A92", .62)), V((r.uniform(-.4, .4), r.uniform(-.2, .2), r.uniform(-.22, .22))), r.uniform(.22, .42)) for _ in range(n)]; pp = Bits(sphere(8), mat("#1B1518", .8), 60, 2, .25, SM + V((-2.3, -.9, 1.5)), (2.6, .5, .2), (.45, .15, .3), .15, .6, spin=3, spreadp=.35, jit=.5, sz=.022); spray = Bits(sphere(10), mat("#DDF6FF", .1, coat=1.), 34, 5, H + .02, SM + V((-.05, -.75, 1.3)), (-.2, -5.5, -.2), (1.3, 1.2, .9), 5, .8, spreadp=.05, jit=.12, sz=.035); pf = Puffs(SM + V((-.05, -.95, 1.2)), 18, 6, H, 4, .2, "#FFFFFF", .42, .3)
    def pose(t):
        tr = .018 * math.sin(47 * t) * (t < 1.5); inh = ss(1.0, 1.55, t); ac = out(H - .04, H + .07, t); rec = ss(H + .55, H + .8, t); tw = .10 * math.sin(38 * t) * ss(.75, .95, t) * (1 - ac); k = ac * (1 - rec); wd = lerp(1.68, 1.78, inh)
        A = ((.62, -.18, wd + tr), (-.62, -.18, wd - tr)) if t < H else ((.7, -.3 + .1 * k, 1.75 - 1.15 * k + .1), (-.7, -.3, 1.75 - 1.15 * k + .1)); 
        if t > H + .75: A = ((.32, -.30, 1.22), (-.6, -.15, .5))
        m.pose(SM, -.05, lean=(.55 * k - .16 * inh * (1 - ac), tr), arms=A, head=(tw, -.42 * inh * (1 - ac) + .55 * k, tw), mouth=(.35 + .6 * k, .75 * inh * (1 - ac) + 1.0 * k) if inh > .05 and rec < .5 else (0, 0), smile=1 if t < .7 else -.7, blink=1 if (H - .5 < t < H + .5) else 0, brow=(.3 + .9 * inh, -.5 * inh), sq=1 + .10 * inh * (1 - ac) - .10 * k, look=(-.7 * ss(.45, .6, t) * (1 - inh), -.2 if t < 1 else -.9 * rec), eye=1 + .2 * rec)
        q = (m.B @ V(A[0]) + m.B @ V(A[1])) / 2 + V((0, 0, .06)); 
        if t < H: putbar(b, T(q) @ R('Y', .05 * math.sin(3 * t) + tr))
        else: u = t - H; q0 = V((SM.x, SM.y - .25, SM.z + 2.4)); putbar(b, T(fly(q0, (-.9, -2.0, 1.4), u, 11)) @ R('X', 2.0 * u) @ R('Y', -.35 * u))
        x = -2.7 + 2.9 * ss(.05, 1.15, t); f = 1 - ss(1.0, 1.4, t)
        for i, (o, p, z) in enumerate(cl_): put(o, T(SM + V((x, -.75, 1.45)) + p * (1 + .6 * t) + V((.08 * math.sin(4 * t + i), 0, .06 * math.cos(3 * t + i)))) @ S(max(1e-4, z * f * ss(0, .2, t + .1))))
        pp.put(t) if t < 1.35 else [put(a_[0], ZERO) for a_ in pp.a]; spray.put(t); pf.put(t); cr(t, H, 0)
        cam(SM + V((-.55, -4.7 + .35 * ss(0, 1.5, t), .95)) + f1.shake(t, H, .16, 5), SM + V((0, 0, 1.45)) + f1.shake(t, H, .1, 5), 31, .03 * math.sin(2 * t))
    return 2.7, pose
# 4 ------------------------------------------------------------------------------------------
def kitchen():
    """behind the window and around the chef: tiles, copper pots, a stove"""
    for i in range(22):
        for j in range(12): add(box(.49, .06, .49, .015), mat("#EAF4F2" if (i + j) % 2 else "#BFE3DC", .15, coat=.6), T((-5.2 + i * .5, 3.2, .25 + j * .5)))
    cp = mat("#D9793B", .2, metal=.8); add(cyl(16), mat("#22242E", .3), T((0, 2.9, 3.1)) @ R('Y', math.pi / 2) @ S(.03, .03, 8))
    for i, x in enumerate((-2.3, -1.5, -.75, .75, 1.5, 2.3)): z = 2.72 - .1 * (i % 2); add(cyl(40, .9), cp, T((x, 2.85, z)) @ R('X', math.pi / 2) @ S(.27, .27, .16)); add(capsule(.025, .3), mat("#22242E", .4), T((x, 2.85, z + .2)))
    add(box(9, .8, .95, .04), mat("#DDE3EA", .25, metal=.8), T((0, 2.7, .48)))
    for x in (-1.7, 1.8): add(cyl(40), cp, T((x, 2.6, 1.15)) @ S(.36, .36, .4)); [add(sphere(12, ), mat("#FF8A1F", .5, emit=3), T((x + .3 * math.cos(a), 2.6 + .3 * math.sin(a), .98)) @ S(.05, .05, .09)) for a in np.arange(0, 6.2, .7)]
    add(box(3.6, .4, .08, .02), wood(), T((3.4, 2.95, 2.1)));  [add(cyl(24), mat(c, .3), T((2.2 + i * .42, 2.9, 2.3)) @ S(.12, .12, .34)) for i, c in enumerate(("#E3263A", "#FFD23F", "#7BC043", "#FF8A1F", "#8E5BFF", "#2EC4F0"))]
def shutter():
    scene(sun=(-.50, .72, -.55), sky=DUSK); fontset(); br = mat("#C2553F", .8, coat=0); r = random.Random(1); Wx, Z0, Z1 = 1.0, 1.05, 3.05
    for j in range(26):
        for i in range(17):
            x = -5 + i * .64 + (.32 if j % 2 else 0); z = -.4 + j * .24
            if -Wx - .28 < x < Wx + .28 and Z0 - .1 < z < Z1 + .1: continue
            add(box(.61, .3, .21, .02), mat(["#C2553F", "#B34A38", "#CF6348"][r.randrange(3)], .8, coat=0), T((x, 0, z)))
    kitchen(); area((0, 1.0, 4.2), (0, 1.4, 0), 2, 160, "#FFE2B8"); w_ = mat("#FFF4E0", .5); group([(box(.2, .5, 2.2, .03), w_, T((sx * 1.1, 0, 2.05))) for sx in (1, -1)] + [(box(2.6, .6, .2, .03), w_, T((0, -.05, z))) for z in (1.0, 3.1)], S(1))
    group([(box(2.5, .5, .4, .04), wood(), T((0, -.35, .78)))] + [(sphere(20), mat(["#E3263A", "#FFD23F", "#FF5FA2", "#FFFFFF"][i % 4], .6), T((-1.1 + i * .2, -.38 + .08 * (i % 2), 1.05 + .07 * (i % 3))) @ S(.12)) for i in range(12)] + [(sphere(16), mat("#4FB23A", .7), T((-1.15 + i * .21, -.42, .98)) @ S(.13, .13, .1)) for i in range(12)], S(1))
    sh = [Prop([(box(1.0, .08, 1.95, .02), mat("#2F9E57", .4), T((sx * -.5, 0, 0)))] + [(box(.8, .11, .10, .02), mat("#27824A", .4), T((sx * -.5, -.01, -.78 + i * .195))) for i in range(9)]) for sx in (1, -1)]; w = waiter(); k = chef(); H = .62; rr = random.Random(8); cl_ = [(add(sphere(28), smoke("#8E8A92", .75)), V((rr.uniform(-.5, .5), 0, rr.uniform(-.45, .5))), V((rr.uniform(.7, 2.8), rr.uniform(-1.6, -.8), rr.uniform(.2, 1.7))), rr.uniform(.28, .6), rr.uniform(0, .3)) for _ in range(26)]; pp = Bits(sphere(8), mat("#1B1518", .8), 110, 2, H, (0, .1, 2.0), (.7, -2.4, .3), (.8, .7, .5), .2, .5, spin=2, spreadp=.4, jit=.6, sz=.014)
    def pose(t):
        o = out(H - .12, H + .16, t); rt_ = .10 * abs(math.sin(t * 24)) * (t < H - .1); [s.put(T((sx * 1.0, -.22, 2.05)) @ R('Z', sx * (rt_ + o * 2.55 + .10 * spring(t - H - .1, 4, 5)))) for s, sx in zip(sh, (1, -1))]; c = .5 + .5 * math.sin(t * 21); cg = ss(H + .1, H + .3, t)
        w.pose((0, .62, .78), .0, lean=(.22 * o + .12 * c * cg, 0), arms=((lerp(.35, .85, o), -.5, 1.15), (lerp(-.35, -.85, o), -.5, 1.15)) if t < 1.3 else ((.85, -.5, 1.15), (-.45 + .35 * math.sin(16 * t), -.55, 1.45)), blink=1 if cg and t < 1.75 else 0, mouth=(.6, .35 + .6 * c * cg), brow=(.6, -.7), smile=-1, head=(.12 * math.sin(9 * t), .15 * c * cg, 0), eye=1.1)
        k.pose((-.75, 2.0, .7), .3, arms=((.2, -.45, 1.0 + .1 * math.sin(25 * t)), (-.5, -.1, .4)), smile=1, blink=1)
        for ob, p, v, z, d in cl_: u = t - H - d; k_ = cl(u / 1.15); put(ob, ZERO if u <= 0 or u >= 1.15 else T(V((0, .15, 2.05)) + p + v * (1 - math.exp(-1.6 * u)) * 1.35 + V((.5 * u * u, 0, .1 * u))) @ S(z * out(0, .3, k_) * (1 - k_ ** 3) + 1e-4))
        pp.put(t); cam(V((.35, -4.6 + .25 * ss(0, 2, t), 1.85)), V((0, .2, 2.1)), 32, .02 * math.sin(3 * t))
    return 2.45, pose
# 5 ------------------------------------------------------------------------------------------
def fancy_plate(M, scale=1.):
    g = [(cyl(72, .78), mat("#FFFFFF", .12, coat=.9), R('X', math.pi) @ S(.34, .34, .05)), (cyl(72), mat("#E2A93B", .25, metal=.7), T((0, 0, .021)) @ S(.325, .325, .005)), (cyl(72), mat("#FFFFFF", .12, coat=.9), T((0, 0, .024)) @ S(.305, .305, .005))]
    g += [(sphere(24), mat("#9C3B1F", .25, coat=.8), T((.15 * math.cos(a), .15 * math.sin(a), .028)) @ S(.02 + .004 * i, .02 + .004 * i, .008)) for i, a in enumerate(np.arange(-2.6, .6, .4))]
    g += [(cyl(40), mat("#B5562F", .4), T((0, 0, .055)) @ S(.085, .085, .055)), (sphere(), mat("#FFE9B0", .3), T((0, 0, .085)) @ S(.075, .075, .03)), (sphere(24), mat("#6DBB3A", .15, coat=1.), T((0, 0, .135)) @ S(.034)), (sphere(16), mat("#3F9A34", .5), T((.06, -.02, .115)) @ R('Y', .7) @ S(.055, .02, .008)), (sphere(16), mat("#3F9A34", .5), T((-.05, .03, .115)) @ R('Y', -.8) @ S(.05, .02, .008))]
    return Prop([(a, b, S(scale) @ c) for a, b, c in g])
def shaker(): return Prop([(cyl(32, .85), mat("#DDF1FF", .05, coat=1.), T((0, 0, .06)) @ S(.05, .05, .13)), (cyl(32), mat("#2A2326", .8), T((0, 0, .04)) @ S(.044, .044, .07)), (sphere(24), mat("#DDE3EA", .15, metal=.9), T((0, 0, .13)) @ S(.047, .047, .04)), (text_plate(), mat("#FFD52E", .5), T((0, -.047, .045)) @ S(.03, .008, .022))])
def text_plate(): return sphere(20)
def lastshake():
    scene(sun=(-.45, .70, -.60), power=2.9, sky=DUSK); fontset(); kitchen(); area((-1.6, -2.2, 3.4), (0, .4, 1.2), 1.6, 34, "#FFE2B8"); area((2.4, -.6, 2.6), (0, .6, 1.3), 1.0, 22, "#FF9FB0"); area((0, 1.6, 4.4), (0, 2.6, 1.5), 2.5, 60, "#FFF0D8")
    add(box(5, 1.3, .9, .04), mat("#DDE3EA", .25, metal=.8), T((0, .15, .45))); add(box(5, 1.35, .06, .02), wood("#B9773F"), T((0, .15, .93))); Z = .985; pl = fancy_plate(S(1)); k = chef(); s = shaker()
    r = random.Random(5); gr = [(add(box(.013, .011, .010, .003), mat("#1B1518", .7)), V((r.gauss(0, .045), r.gauss(0, .045), 0)), i / 34 * 1.05 + r.uniform(0, .05), r.uniform(2, 9), r.uniform(0, 6)) for i in range(34)]; cl_ = [(add(sphere(28), smoke("#8E8A92", .6)), r.uniform(0, 6.28), r.uniform(.035, .07), r.uniform(0, 1.3)) for _ in range(16)]
    def pose(t):
        pl.put(T((0, 0, Z))); up = ss(1.45, 2.15, t); sh = abs(math.sin(t * 9)); sx = V((0, .02, Z + .50 + .05 * sh)); done = ss(2.15, 2.4, t); kiss = ss(2.35, 2.6, t); fl_ = ss(2.95, 3.15, t); lk = ss(3.2, 3.4, t)
        P = V((-.10, .92, .32)); hand = lambda q: tuple(V(q) - P - V((0, 0, .5))); A0 = V(hand((.02, .10, Z + .48 + .05 * sh))); A1 = V((.50, -.42, .92)); L = A0.lerp(A1, done); Rk = V((-.46, -.1, .4)).lerp(V((-.10, -.44, 1.18)), kiss).lerp(V((-.62, -.42, 1.35)), fl_)
        k.pose(P, 0, arms=(L, Rk), head=(.05 * math.sin(3 * t), .30 * (1 - up) + .06, .10 * math.sin(2.4 * t)), blink=1 if (t < 1.4 or 2.3 < t < 3.2) else 0, smile=1.2, look=(0, -.8 if t < 2.2 else 0), brow=(.2 + .6 * lk, 0), mouth=(.08, .12 * kiss * (1 - fl_)) if kiss * (1 - fl_) > .3 else (0, 0), eye=1 + .08 * lk)
        s.put(T(k.QL.translation + V((0, -.05, -.03 + .09 * done))) @ R('X', .12 * math.sin(18 * t) * (1 - done)) @ R('Y', math.pi * (1 - done))); os.environ.get('DBG') and print('HAND', t, k.QL.translation, sx)
        for o, p, d, w_, ph in gr:
            u = t - d + .30; q = V((p.x, p.y + .02, Z + .37 - .55 * u * u)); f = Z + .03 + (.10 if p.xy.length < .06 else 0); q.z = max(f, q.z); put(o, ZERO if u < 0 else T(q + V((0, 0, .004))) @ R('X', w_ * u if q.z > f else ph) @ R('Z', ph) @ S(1.25))
        for o, a, z, d in cl_: u = (t - .55 - d) % 1.7; on = t > .55 + d; k_ = u / 1.7; put(o, T((.16 + .10 * math.cos(a) + 1.1 * k_ * k_ + .25 * k_, .28 + .08 * math.sin(a) + .25 * k_, Z + .10 + .75 * k_)) @ S(z * (1 + 1.6 * k_) * out(0, .25, k_) * (1 - k_ ** 2) + 1e-4) if on else ZERO)
        cam(V((lerp(.10, .16, up), lerp(-.92, -1.75, up), lerp(Z + .33, 2.05, up))), V((0, lerp(.02, .9, up), lerp(Z + .15, 1.93, up))), lerp(32, 36, up), 0, V((0, lerp(.0, .7, up), lerp(Z + .1, 2.1, up))), lerp(1.8, 5, up))
    return 4.2, pose
# 6 ------------------------------------------------------------------------------------------
def again():
    dinner_set(True); e = Elephant(); k = chef(); pl = fancy_plate(S(1), 1.1); rg = ringprop(); deb = fall_debris(-3); a, b = lover(), lady(); H = 2.98
    group([(pleats(("cloth", 3), .9, 1.35, .28, .04, 16, .0), mat("#FFFFFF", .7, coat=0), S(1)), (cyl(64), mat("#FFFFFF", .7, coat=0), T((0, 0, .27)) @ S(.92, .92, .05))], S(1)); r = random.Random(9)
    for i in range(16): x, y = r.uniform(-3.2, 3.2), r.uniform(-2.6, .8); add(sphere(16), mat(["#E3263A", "#7BC043", "#FFD86B"][i % 3], .4), T((x, y, .06)) @ S(.07))
    for x, y in ((-2.2, -1.9), (2.5, -1.3)): group(dish(T((x, y, .05)) @ R('X', .1)), S(1))
    pp = Bits(sphere(8), mat("#1B1518", .8), 46, 2, .55, (.55, -1.95, 1.15), (-.35, .5, 1.5), (.18, .15, .25), .5, 1.0, spin=2, spreadp=.08, jit=1.2, sz=.022); pf = [Puffs((0, -1.4, 1.6), 22, 3, H, 11, 1.1, "#FFFFFF", .8, 2)]; spray = Bits(sphere(10), mat("#DDF6FF", .1, coat=1.), 46, 5, H, (0, -1.5, 1.9), (0, -7, .5), (2.6, 1.5, 1.8), 4, .6, spreadp=.1, jit=.1, sz=.06)
    def pose(t):
        rea = ss(.15, .55, t); i1 = ss(1.05, 1.5, t); i2 = ss(2.0, 2.75, t); hold = i1 * (1 - .45 * ss(1.6, 1.8, t)) + .75 * i2; ac = out(H - .04, H + .08, t); u = max(0, t - H); tw = .05 * math.sin(40 * t) * i1 * (1 - ac); inh = hold * (1 - ac)
        sn = V((.55, -1.45, -.95)); t0 = (V((0, -1.0, -.2)), V((.3, -1.3, -1.0)), V((.35, -1.4, -.9))); t1 = (V((.3, -1.15, -.1)), V((.6, -1.7, -.2)), sn); t2 = (V((0, -1.0, .1)), V((0, -1.3, .7)), V((.1, -.85, 1.25))); t3 = (V((0, -1.1, -.15)), V((0, -1.7, -.2)), V((0, -2.4, -.25)))
        q = [t0[i].lerp(t1[i], rea).lerp(t2[i], max(i1 * .85, i2)).lerp(t3[i], ac) + V((tw, 0, tw)) for i in range(3)]
        e.pose(T((0, 1.6 * u * 3, .30 + 9 * u)) @ R('X', -.3 * ac), trunk=q, head=(-.25 * rea * (1 - i1), -.30 * inh + .35 * ac, tw), ears=.35 - .5 * inh + .9 * ac, arms=((1.2 + .2 * inh, -.5, .95 + .5 * inh), (-1.2 - .2 * inh, -.5, .95 + .5 * inh)), blink=.95 if (1.15 < t < 1.7 or t > 2.3) else 0, eye=1.1, look=(.7 * rea * (1 - i1), -.6 * rea * (1 - i1)), brow=(.4 + .8 * inh, -.7), mouth=.35 + .55 * inh + .3 * ac, sq=1 + .13 * inh - .1 * ac); rg.put(T((-1.5, -1.9, .10)) @ R('X', .3))
        tn = ss(1.55, 1.75, t); K = V((1.12, -2.0, 0)); k.pose(K, lerp(-1.25, .0, tn), arms=((.28, -.52, .86), (-.28, -.52, .86)), smile=1 if t < 1.1 else -1, mouth=(.6, .6 * ss(2.1, 2.4, t)), eye=1.05 + .3 * tn, brow=(.4 + .7 * tn, -.7 * tn), look=(0, 0) if tn > .5 else (0, .2), sq=1 - .07 * tn + .012 * math.sin(38 * t) * i2, head=(0, .0, 0)); pl.put(T(k.B @ V((0, -.60, .92))) @ R('Z', 1))
        dk = ss(1.7, 2.1, t); a.pose((-1.95, -.4, -.9 * dk + .0), -.9, arms=((.3, -.35, 1.4), (-.3, -.35, 1.4)) if dk > .1 else ((.5, -.2, .5), (-.5, -.2, .5)), mouth=(.6, .4 + .4 * dk), brow=(.9, -.6), eye=1.2) if False else a.pose((-1.75, -1.0, 0), -1.0 + .8 * tn, arms=((.32, -.32, lerp(.5, 1.45, dk)), (-.32, -.32, lerp(.5, 1.45, dk))), mouth=(.6, .4 + .5 * dk), brow=(.9, -.6), eye=1.2, sq=1 - .12 * dk, head=(0, .15 * dk, 0))
        b.pose((-2.55, .6, 0), -.9, arms=((.32, -.32, lerp(.6, 1.3, dk)), (-.32, -.32, lerp(.6, 1.3, dk))), mouth=(.5, .3 + .6 * dk), brow=(.9, -.6), eye=1.2); deb(t); pp.put(t) if t < H else [put(x[0], ZERO) for x in pp.a]; [f.put(t) for f in pf]; spray.put(t)
        cam(V((-.15, lerp(-8.3, -7.4, ss(0, 2.9, t)), 1.75)) + f1.shake(t, H, .5, 3) + f1.shake(t, 2.0, .015 * (t < H), 0), V((.0, 0, 1.85)) + f1.shake(t, H, .3, 3), 31)
    return 3.35, pose
SHOTS = dict(sky=sky, dinner=dinner, seesaw=seesaw, sneeze=sneeze, shutter=shutter, lastshake=lastshake, again=again)
if __name__ == "__main__": run(SHOTS, "/home/user/bl/fr2")
