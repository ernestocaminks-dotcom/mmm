"""Who started this? 03: the dinosaur and the bone. The dog takes it again, and the first picture follows.
python film03.py still SHOT sec[,sec..]   |   python film03.py render SHOT"""
import os, sys, random, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import kit; from kit import *
import film01 as f1; from film01 import Puffs, Bits, flail, fly, guest, fontset
NIGHT = ("#1B1550", "#7A4BC8"); SUN = (.42, .80, -.72)
def bo(): return mat("#F6E6C2", .55)
def track(a, b): return T(a) @ (V(b) - V(a)).to_track_quat('Z', 'Y').to_matrix().to_4x4()
# ---- the museum ----
def museum(sign="GRAND OPENING", back=9, w=6.2, sz=7.75):
    g, cr = mat("#E2A93B", .3, metal=.6), mat("#F4EAD6", .5)
    for i in range(14):
        for j in range(22): add(box(.99, .99, .1, 0), mat("#F2EBDD" if (i + j) % 2 else "#2A8C93", .22, coat=.6), T((-6.5 + i, back - .5 - j, -.05)))
    wl = mat("#1F5F73", .7); add(box(16, .3, 11, 0), wl, T((0, back, 5.5))); [add(box(.3, 24, 11, 0), wl, T((sx * (w + .9), back - 12, 5.5))) for sx in (1, -1)]
    add(box(16, .5, .9, .02), mat("#7A4A2A", .4), T((0, back - .2, .45))); add(box(16, .55, .1, .02), g, T((0, back - .2, .92)))
    for x in (-3.4, 0, 3.4):                                # night windows with a moon
        for M, m, k in ((0, g, 1.0), (-.06, mat("#2B3FA8", .4, emit=.55), .86)): add(box(1.9 * k, .2, 4.4, 0), m, T((x, back - .2 + M, 4.2))); add(cyl(48), m, T((x, back - .2 + M, 6.4)) @ R('X', math.pi / 2) @ S(.95 * k, .95 * k, .2))
        [add(box(.07, .1, 5.2, 0), g, T((x + d, back - .40, 4.6))) for d in (-.3, .3)]; [add(box(1.7, .1, .07, 0), g, T((x, back - .40, z))) for z in (3.2, 4.6, 6.0)]
    add(sphere(), mat("#FFF3C4", .5, emit=2.2), T((3.0, back - .33, 6.1)) @ S(.42, .03, .42))
    for sx in (1, -1):
        for y in (back - 1.2, back - 6, back - 10.8): add(cyl(40, .9), cr, T((sx * w, y, 4.5)) @ S(.46, .46, 9)); [add(cyl(40), g, T((sx * w, y, z)) @ S(.6, .6, .3)) for z in (.15, 8.4)]
        for y in (back - 3.6, back - 8.4): add(box(.12, 2.2, 2.8, .04), g, T((sx * (w + .7), y, 3.4))); add(box(.14, 1.9, 2.5, 0), mat("#E8643C" if y > 3 else "#F2C230", .5), T((sx * (w + .67), y, 3.4))); add(sphere(24), mat("#22242E", .5), T((sx * (w + .6), y, 3.5)) @ S(.06, .5, .7))
    if sign: add(box(5.0, .1, .8, .05), mat("#E3263A", .6), T((0, -.9, sz))); text(sign, mat("#FFFFFF", .5, emit=.25), T((0, -.96, sz)) @ R('X', math.pi / 2), .62 if len(sign) < 14 else .53, .005, kit.FONT); [add(capsule(.03, 2.2), g, T((x, -.9, sz + .45))) for x in (-2.0, 2.0)]
def plinth(): add(box(5.0, 5.4, .22, .05), mat("#5A3A8C", .4), T((0, .8, .11))); add(box(5.2, 5.6, .08, .03), mat("#E2A93B", .3, metal=.6), T((0, .8, .04)))
def ropes(y=-2.2):
    for x in (-3.2, -1.9, 1.9, 3.2): group([(cyl(24), mat("#E2A93B", .2, metal=.8), T((0, 0, .5)) @ S(.045, .045, 1.0)), (sphere(20), mat("#E2A93B", .2, metal=.8), T((0, 0, 1.04)) @ S(.09)), (cyl(24), mat("#E2A93B", .2, metal=.8), T((0, 0, .03)) @ S(.2, .2, .06))], T((x, y, 0)))
    for a, b in ((-3.2, -1.9), (1.9, 3.2)): add(tube(("rope", a), [V((lerp(a, b, k), y, .92 - .28 * 4 * k * (1 - k))) for k in np.linspace(0, 1, 16)], .04), mat("#C2203A", .7))
# ---- the skeleton ----
def skull_items():
    b, k, w = bo(), mat("#2A1C26", .7), mat("#FFFDF2", .25, coat=.6); it = [(sphere(48), b, T((0, .15, .16)) @ S(.70, .72, .52)), (box(1.16, 1.5, .52, .22, 6), b, T((0, -.72, .02))), (sphere(), b, T((0, -1.42, .06)) @ S(.55, .28, .30))]
    for sx in (1, -1): it += [(sphere(32), k, T((sx * .38, -.40, .34)) @ S(.27, .24, .25)), (sphere(32), b, T((sx * .40, -.44, .60)) @ R('Y', sx * .35) @ S(.34, .24, .10)), (sphere(20), k, T((sx * .20, -1.62, .16)) @ S(.09, .09, .075)), (sphere(24), k, T((sx * .60, .1, .12)) @ S(.12, .24, .18)), (sphere(16), mat("#FFFFFF", .3, emit=.8), T((sx * .36, -.63, .37)) @ S(.045))]
    for x, y in [(-.47, y) for y in (-.35, -.62, -.89, -1.16)] + [(-.36, -1.45), (-.13, -1.60), (.13, -1.60), (.36, -1.45)] + [(.47, y) for y in (-1.16, -.89, -.62, -.35)]: it.append((cyl(16, .08), w, T((x, y, -.36)) @ R('X', math.pi) @ S(.085, .085, .30)))
    return it
def jaw_items():
    b, w = bo(), mat("#FFFDF2", .25, coat=.6); P = [V((.56 * math.cos(a) * (1 if abs(math.cos(a)) < .99 else 1), -.75 - .72 * math.sin(a), 0)) for a in np.linspace(0, math.pi, 22)]; P = [V((.56, .15, .05)), V((.57, -.3, 0))] + P + [V((-.57, -.3, 0)), V((-.56, .15, .05))]
    it = [(tube(("jaw",), P, .13, 16), b, S(1, 1, 1.15))]
    for a in np.linspace(.15, math.pi - .15, 9): it.append((cyl(16, .08), w, T((.55 * math.cos(a), -.75 - .71 * math.sin(a), .22)) @ S(.07, .07, .24)))
    return it
def cage_items():
    b = bo(); it = []
    for i in range(7):
        y = 1.0 - i * .33; r = .62 + .24 * math.sin(math.pi * (i + 1) / 8); pt = [V((r * math.sin(a), 0, -.55 + .78 * math.cos(a) * (1.05 if a < 1.5 else 1.15))) for a in np.linspace(.12, 2.98, 24)]
        for sx in (1, -1): it.append((tube(("rib", i, sx), [V((sx * p.x, p.y - .12 * p.z, p.z)) for p in pt], .062, 12), b, T((0, y, .30))))
        it.append((sphere(24), b, T((0, y, .55)) @ S(.20, .15, .19))); it.append((box(.07, .16, .34, .03), b, T((0, y + .03, .80)) @ R('X', -.3)))
    return it
class Rex:
    """T-Rex skeleton at the origin, looking at -y. whole(M) keeps it standing, drop(t) lets it fall"""
    CH = V((0, .15, 3.35)); SK = V((0, -1.95, 5.75))
    def __init__(s, tip=True, seed=5):
        b = bo(); s.sk, s.jw, s.cg = Prop(skull_items()), Prop(jaw_items()), Prop(cage_items()); r = random.Random(seed); s.b = []
        def one(items, M, size, v=None): c = M.translation; s.b.append((Prop(items), M, r.uniform(0, .10) + .03 * max(0, 4 - c.z), V(v) if v else V((r.uniform(-1, 1) * 1.2 + c.x * 1.1, r.uniform(-2.6, .4) - c.y * .1, r.uniform(0, 3.2))), V([r.uniform(-1, 1) for _ in "123"]).normalized(), r.uniform(3, 8), size))
        TL = [V((.0, 7.4, .52)), V((0, 5.6, .95)), V((0, 3.6, 2.2)), V((0, 1.5, 3.55))]; n = 15; s.tail = []
        for i in range(n + 1):
            k = i / n; u = 1 - k; p = TL[0] * u ** 3 + TL[1] * 3 * u * u * k + TL[2] * 3 * u * k * k + TL[3] * k ** 3; z = .085 + .14 * k; s.tail.append(p)
            if i == 0: s.tip = p; continue
            one([(sphere(24), b, S(z, z * .95, z)), (box(.05 + .03 * k, .5 * z, z * 1.5, .02), b, T((0, .02, z * 1.1)) @ R('X', -.4))], T(p), z)
        for p, z in ((V((0, -1.10, 4.0)), .23), (V((0, -1.38, 4.32)), .22), (V((0, -1.52, 4.70)), .21), (V((0, -1.55, 5.08)), .21), (V((0, -1.58, 5.42)), .2)): one([(sphere(24), b, S(z, z, z * .8)), (box(.08, z * 1.6, z, .03), b, T((0, z, 0)))], T(p), z)
        one([(sphere(), b, S(.62, .42, .34)), (sphere(), b, T((.45, .1, -.2)) @ S(.22, .3, .4)), (sphere(), b, T((-.45, .1, -.2)) @ S(.22, .3, .4))], T((0, 1.35, 3.25)), .35)
        for sx in (1, -1):
            J = [V((sx * .58, 1.25, 3.0)), V((sx * .98, .15, 2.15)), V((sx * .92, 1.05, 1.15)), V((sx * .92, .40, .42))]
            for (a, c), z in zip(zip(J, J[1:]), (.19, .15, .12)): one([(dbone((c - a).length, z), b, S(1))], track(a, c), z * 1.3)
            for q in (-.45, 0, .45): one([(dbone(.55, .075), b, S(1))], track(J[3] + V((0, 0, -.05)), J[3] + V((math.sin(q) * .5, -math.cos(q) * .55, -.08))), .1)
            A = [V((sx * .62, -.85, 3.5)), V((sx * .85, -1.35, 3.1)), V((sx * .62, -1.75, 3.3))]
            for a, c in zip(A, A[1:]): one([(dbone((c - a).length, .06), b, S(1))], track(a, c), .09)
        s.poles = [add(cyl(16), mat("#22242E", .3, metal=.6), T((0, y, h / 2)) @ S(.05, .05, h)) for y, h in ((1.35, 3.0), (-.4, 3.3))]
    def whole(s, M=None, jaw=.25, nod=0, rattle=0, t=0):
        M = M or S(1); j = lambda i: R('Y', rattle * math.sin(31 * t + i * 1.7)) @ R('X', rattle * math.cos(27 * t + i))
        s.cg.put(M @ T(s.CH) @ j(0)); K = M @ T(s.SK) @ R('X', nod) @ j(3); s.head(K, jaw)
        for i, (p, R_, *_) in enumerate(s.b): p.put(M @ R_ @ j(i))
    def head(s, K, jaw): s.K = K; s.sk.put(K); s.jw.put(K @ T((0, .05, -.36)) @ R('X', jaw) @ T((0, 0, -.12)))
    def drop(s, u, fl=.0, skip=()):
        for i, (p, M, d, v, ax, w, z) in enumerate(s.b):
            if i in skip: continue
            q, a = bounce(M.translation, v, u - d, z + fl, 11); p.put(T(q) @ Matrix.Rotation(w * a, 4, ax) @ M.to_3x3().to_4x4())
def bounce(p, v, u, f, g=10):
    """falls, hops once, lies still. returns place and time spent turning"""
    p, v = V(p), V(v)
    if u <= 0: return p, 0
    tl = (v.z + math.sqrt(max(0, v.z ** 2 + 2 * g * (p.z - f)))) / g
    if u < tl: return fly(p, v, u, g), u
    q = fly(p, v, tl, g); vz = .30 * (g * tl - v.z); t2 = 2 * vz / g; k = min(u - tl, t2); q = V((q.x + v.x * .5 * k, q.y + v.y * .5 * k, f + vz * k - g / 2 * k * k)); return q, tl + k * .7
# ---- cast ----
def mayor():
    p = Pin(3, cloth("mayor", "#2B3A8C", lambda d: (suit("#1B2560", "#E3263A")(d), d.polygon([(560, 1024), (760, 1024), (1480, 160), (1360, 100)], fill="#FFD23F"))), hair=[(sphere(20), mat("#EDEDED", .7), T((sx * .24, .05, .33)) @ S(.09, .16, .12)) for sx in (1, -1)], nose=(.07, .12), sleeve="#2B3A8C", legs="#1B2560", tash="#EDEDED", brow="#CFCFCF"); return p
def cap(c): return [(cyl(40, .9), mat(c, .5), T((0, .02, .50)) @ S(.27, .27, .16)), (sphere(), mat(c, .5), T((0, .03, .57)) @ S(.29, .29, .10)), (sphere(), mat("#15161C", .2, coat=.8), T((0, -.22, .44)) @ S(.20, .14, .025)), (sphere(16), mat("#FFD23F", .2, metal=.8), T((0, -.25, .53)) @ S(.05, .02, .05))]
def guard(): return Pin(1, cloth("guard", "#2F56C9", lambda d: (d.rectangle((0, 640, 2048, 700), fill="#15161C"), d.polygon([(1024, 420), (960, 0), (1088, 0)], fill="#15161C"), d.ellipse((1150, 230, 1250, 330), fill="#FFD23F"))), hair=cap("#1C3A94"), nose=(.06, .16), sleeve="#2F56C9", legs="#1B2560", brow="#1B1210", tash="#1B1210")
def janitor(): return Pin(0, cloth("jan", "#F2C230", lambda d: (d.rectangle((0, 470, 2048, 1024), fill="#2E9B6B"), [d.rectangle((x - 45, 60, x + 45, 520), fill="#2E9B6B") for x in (800, 1248)], d.rounded_rectangle((890, 540, 1160, 700), 30, fill="#23805A"))), hair=curls("#B5482A")[8:], nose=(.05, .24), sleeve="#F2C230", legs="#2E9B6B", brow="#7A3414", eyes=1.1)
def lady3(): return Pin(4, None, "#E3357F", hair=bun("#1B1210") + [(sphere(16), mat("#FFD23F", .2, metal=.7), T((sx * .27, 0, .16)) @ S(.05)) for sx in (1, -1)], nose=(.045, .12), gown=True, legs=SKIN[4], shoe="#E3357F", brow="#1B1210", eyes=1.1)
def scissors(): m, r = mat("#DDE3EA", .15, metal=.9), mat("#E3263A", .4); return Prop([(box(.06, .025, .6, .01), m, T((sx * .05, 0, .35)) @ R('Y', sx * .22)) for sx in (1, -1)] + [(cyl(24), r, T((sx * .08, 0, -.02)) @ R('X', math.pi / 2) @ S(.09, .09, .04)) for sx in (1, -1)])
class Knight:
    def __init__(s, plume="#E3263A"):
        a, k, g = mat("#C9D2DF", .22, metal=.75), mat("#15161C", .5), mat("#E2A93B", .25, metal=.7); it = [(lathe(("arm",), [(0, 0), (.24, .02), (.33, .2), (.40, .55), (.38, .78), (.22, .95), (0, 1.0)]), a, T((0, 0, .85))), (cyl(40), g, T((0, 0, 1.02)) @ S(.33, .33, .08)), (lathe(("helm",), [(0, -.02), (.20, 0), (.25, .15), (.25, .34), (.17, .50), (0, .56)]), a, T((0, 0, 1.85)))]
        it += [(box(.40, .12, .05, .015), k, T((0, -.21, 2.10))), (box(.05, .12, .34, .015), k, T((0, -.215, 2.0))), (sphere(24), mat(plume, .8), T((0, .08, 2.52)) @ S(.09, .26, .17)), (sphere(24), mat(plume, .8), T((0, .26, 2.36)) @ S(.08, .14, .2))]
        for sx in (1, -1): it += [(cyl(24, .8), a, T((sx * .16, 0, .47)) @ S(.13, .13, .85)), (sphere(24), a, T((sx * .17, -.08, .07)) @ S(.12, .22, .09)), (sphere(24), a, T((sx * .43, 0, 1.62)) @ S(.17)), (capsule(.09, .5), a, T((sx * .47, -.04, 1.08))), (sphere(20), a, T((sx * .47, -.06, 1.02)) @ S(.11))]
        it += [(cyl(16), mat("#7A4A2A", .5), T((-.52, -.16, 1.35)) @ S(.03, .03, 2.7)), (cyl(4, .02), a, T((-.52, -.16, 2.85)) @ S(.12, .05, .4)), (sphere(), mat(plume, .4), T((.50, -.14, 1.15)) @ S(.27, .07, .36)), (sphere(20), g, T((.50, -.21, 1.15)) @ S(.08))]
        s.p = Prop(it)
    def put(s, p, fall=0, yaw=0): s.p.put(T(p) @ R('Z', yaw) @ T((0, -.28, 0)) @ R('X', fall) @ T((0, .28, 0)))
def STAR():
    q = [V((math.sin(i * math.pi / 5) * (1 if i % 2 == 0 else .45), 0, math.cos(i * math.pi / 5) * (1 if i % 2 == 0 else .45))) for i in range(10)]; return mesh(('star',), [p + V((0, d, 0)) for d in (-.18, .18) for p in q], [tuple(range(10)), tuple(range(19, 9, -1))] + [(i, i + 10, (i + 1) % 10 + 10, (i + 1) % 10) for i in range(10)], smooth=False)
def bonep(): return Prop([(dbone(.62, .062), mat("#FFF3D6", .4), T((-.31, 0, 0)) @ R('Y', math.pi / 2))])
def dogbone(d, b): b.put(d.H @ T((0, -.31, -.105)))
def trot(d, p, yaw, t, sc=1.25, **k): d.pose(T(V(p) + V((0, 0, .335 * sc + .03 * abs(math.sin(t * 11))))) @ R('Z', yaw) @ S(sc), run=t * 22, tail=.5 * math.sin(t * 24), ear=.2 * math.sin(t * 22), **k)

# 1 ------------------------------------------------------------------------------------------
G = [(-1.55, -3.15, 4), (1.62, -3.2, None), (-2.75, -2.6, 7), (2.75, -2.7, 0)]
def gala():
    scene(sun=SUN, power=4.6, sky=NIGHT); fontset(); museum(); plinth(); ropes(); area((0, -8, 7), (0, 0, 3), 4, 420, "#FFE2B8"); x = Rex(); m = mayor(); L = lady3(); g = guest(4); g2, g3 = guest(7), guest(0); d = Dog(); db = bonep(); sc = scissors(); H = .56; hb = Prop([(dbone(1.1, .11), bo(), T((0, 0, -.55)))]); lb = Prop([(dbone(.5, .07), bo(), T((-.25, 0, 0)) @ R('Y', math.pi / 2))])
    rb = [add(tube(("rib_", i), [V((q * .12, 0, .10 * math.sin(q * .9 + i))) for q in range(12)], .035), mat("#E3263A", .5)) for i in (0, 1)]; pf = [Puffs((0, -1.6, .3), 44, 2, .50, 11, .62, "#E9DCC4", 1.0, 1.2), Puffs((0, -3.0, .2), 16, 3, H, 6, .42, "#E9DCC4", .8, .6)]; ch = Bits(box(.9, .5, .4, .1), bo(), 46, 4, .12, (0, -1, 4), (0, -1.5, 2), (2.4, 1.5, 2), 10, floor=.05, spreadp=1.3, jit=.4, sz=.07)
    def pose(t):
        u = t + .16; x.drop(u); hit = t >= H; h = t - H; al = 1.
        # skull onto the mayor
        A, B = x.SK + V((0, 0, -.1)), V((0, -2.72, 2.72)); k = cl(u / (H + .16)); q = A.lerp(B, k); q.z = lerp(A.z, B.z, k * k)
        talk = max(0, math.sin(t * 17)) * ss(1.75, 1.85, t) * (1 - ss(2.75, 2.85, t)); sq = 1 - .30 * spring(h + .02, 2.6, 5) if hit else 1 + .0
        K = T(q) @ R('X', .55 * math.sin(math.pi * k)) @ R('Y', .10 * math.sin(math.pi * k)) if not hit else T(B + V((0, 0, -.22 * spring(h + .02, 2.6, 5)))) @ R('Y', .10 * spring(h, 2.2, 3)) @ R('X', -.05); x.head(K, .80 - .1 * ss(1, 1.3, t) - .40 * talk if hit else .75)
        c0 = V(x.CH); c1 = V((-1.55, -3.15, 1.28)); kc = cl((u - .05) / .72); hc = t - .61; q = c0.lerp(c1, kc); q.z = lerp(c0.z, c1.z, kc * kc) + (.0 if kc < 1 else .12 * abs(spring(hc, 2.4, 5))); x.cg.put(T(q) @ R('Z', .15 * kc) @ R('X', -math.pi / 2 * ss(0, 1, kc)) @ R('Y', .08 * spring(hc, 2.5, 4) if kc >= 1 else 0))
        m.pose((0, -3.2, 0), 0, sq=sq, arms=((.5, -.42, 1.15), (-.5, -.42, 1.15)) if not hit else ((.62, -.2, .75 + .35 * talk), (-.62, -.2, .75 + .35 * talk)), head=(0, .25 * (1 - ss(0, .3, t)) * -1, 0), eye=1.25, mouth=(.7, .9 if t < 1.0 else .15 + .7 * talk), brow=(1, -.7), look=(0, .9) if not hit else (.7 * math.sin(3.2 * t) * (t < 1.7), 0), blink=1 if hit and h < .35 or 1.5 < t < 1.6 else 0)
        sc.put(m.QR @ T((0, -.03, .1)) if not hit else T(bounce((-.5, -3.8, 1.2), (-.6, -1.4, 2.5), h, .06)[0]) @ R('Y', 1.4) @ R('X', 4 * min(h, .7)))
        for i, (o, sx) in enumerate(zip(rb, (1, -1))): put(o, T(V((sx * .1, -4.0, .95 - .85 * ss(0, .45, t)))) @ S(sx, 1, 1))
        g.pose((-1.55, -3.15, 0), .15, arms=((.36, -.42, .95), (-.36, -.42, .95)) if t > .65 else ((.5, -.3, 1.7), (-.5, -.3, 1.7)), mouth=(.6, .9 if t < 1.3 else .35), eye=1.25, brow=(1, -.7), look=(.5 * ss(1.2, 1.4, t), .8 * (1 - ss(.6, .8, t))), head=(.35 * math.sin(5 * t) * (t > 1.2), 0, 0), sq=1 - .1 * ss(.5, .62, t))
        kb = cl((t - .35) / .75); bq = V((.9, .1, 3.2)).lerp(V((1.62, -3.66, 1.42)), kb) + V((0, 0, 1.6 * 4 * kb * (1 - kb) * .6)); cat = t > 1.1; hb.put(T(bq + V((0, 0, -.06 * spring(t - 1.1, 3, 5)))) @ R('Z', .1) @ R('Y', math.pi / 2 + 9 * (1 - kb)) @ R('X', 5 * (1 - kb)))
        L.pose((1.62, -3.2, 0), -.1, arms=((.32, -.46, .90), (-.32, -.46, .90)) if t > .8 else ((.45, -.2, 1.75), (-.45, -.2, 1.75)), mouth=(.7, 1 if t < 1.5 else .5), eye=1.25, brow=(1, -.7), look=(0, -.8 if 1.2 < t < 1.9 else .4 if t < 1.2 else 0), sq=1 - .10 * spring(t - 1.1, 3, 5) - .22 * spring(t - 2.18, 3, 5), blink=1 if 2.18 < t < 2.5 else 0)
        for P, (X, Y, _), s_ in ((g2, G[2], -1), (g3, G[3], 1)): r_ = ss(.15, .55, t); w = 18 * t; P.pose((X + s_ * .35 * r_, Y - .3 * r_, 0), s_ * .2, lean=(.25 * r_ * (1 - ss(1.2, 1.5, t)), 0), arms=((.30, -.22, 1.62), (-.30, -.22, 1.62)), sq=1 - .16 * r_ * (1 - ss(1.3, 1.6, t)), mouth=(.6, .8), eye=1.2, brow=(1, -.6), blink=1 if .3 < t < 1.2 else 0, look=(-s_ * .8, 0))
        d.pose(T((9, 9, -5))); dogbone(d, db)
        ch.put(t); [f.put(t) for f in pf]; b_ = max(0, t - 2.2); lb.put(T(fly((1.62, -3.2, 7.2), (0, 0, 0), t - 1.2, 9.2)) if 1.2 < t < 2.2 else T(fly((1.62, -3.3, 2.75), (.5, -1.6, 2.6), b_, 10)) @ R('X', 9 * b_) @ R('Y', 5 * b_) if t >= 2.2 else ZERO)
        cam(V((.0, lerp(-10.8, -10.0, ss(.3, 3.0, t)), 2.1)) + f1.shake(t, .3, .10, 3) + f1.shake(t, H, .30, 4.5), V((0, 0, lerp(4.0, 2.7, ss(.0, .75, t)))) + f1.shake(t, H, .15, 4.5), lerp(27, 30, ss(.2, 1.2, t)), .02 * math.sin(2 * t))
    return 3.2, pose
# 2 ------------------------------------------------------------------------------------------
KN = 9; KY = [2.9 + i * 1.55 for i in range(KN)]; KX = 1.55
def knights():
    scene(sun=(-.16, .84, -.62), power=4.6, sky=NIGHT); fontset(); museum(None, back=18); plinth(); area((3, -6, 6), (0, 3, 2), 4, 380, "#FFE2B8"); x = Rex(); ks = [Knight(["#E3263A", "#2E9BE6", "#FFD23F", "#7BC043"][i % 4]) for i in range(KN)];
    add(box(1.5, KN * 1.55 + .6, .05, .02), mat("#C2203A", .8, coat=0), T((KX, KY[KN // 2], .03))); t0 = .02; st = .10; H = t0 + (KN - 1) * st + .28; pf = Puffs((.95, .9, .4), 14, 3, H, 5, .34, "#E9DCC4", .7, .8); sp = Bits(sphere(8), mat("#FFE08A", .3, emit=3), 26, 2, H, (.95, 1.1, 1.3), (0, -2, 3), (2, 1.6, 1.6), 9, .5, .5, spreadp=.05, jit=.03, sz=.03)
    def pose(t):
        for i, k in enumerate(ks):
            u = t - t0 - (KN - 1 - i) * st; a = 0 if u <= 0 else min(1.10 if i else 1.02, 8.5 * u * u + .8 * u); a -= 0 if u < .3 else .10 * spring(u - .33, 3, 7); k.put((KX - .30 * (i == 0), KY[i], 0), a)
        h = t - H; w = 0 if h < 0 else .11 * math.sin(7.5 * h) * min(1, .5 + h) + .10 * max(0, h - .9) ** 2; x.whole(R('Y', w) @ R('X', .05 * math.sin(5 * h) if h > 0 else 0), jaw=.2 + (.5 * ss(.2, .5, h)), nod=.12 * math.sin(6 * h) if h > 0 else 0, rattle=.06 * ss(0, .2, h), t=t); pf.put(t); sp.put(t)
        k = ss(H + .08, H + .75, t); cam(V((3.5, -3.9, 3.1)).lerp(V((2.1, -7.6, 1.5)), k) + f1.shake(t, H, .2, 4), V((1.05, 4.0, 1.25)).lerp(V((0, -.8, 4.35)), k) + f1.shake(t, H, .1, 4), lerp(29, 30, k), .05 * math.sin(3 * t))
    return 2.85, pose
# 3 ------------------------------------------------------------------------------------------
def guardshot():
    scene(sun=(.12, .84, -.66), power=4.6, sky=NIGHT); fontset(); museum(None, back=16, w=3.3); area((0, -5, 5), (0, 3, 1), 3, 260, "#FFE2B8"); g = guard(); k = Knight("#E3263A"); d = Dog("#C7772F"); db = bonep(); k2 = [Knight(c) for c in ("#2E9BE6", "#FFD23F")]; H = 1.42; tl = Prop([(cyl(24, 1.5), mat("#22242E", .3), S(.05, .05, .25)), (cyl(24), mat("#FFF3C4", .3, emit=5), T((0, 0, .13)) @ S(.07, .07, .02))])
    wa = mat("#58C7F0", .04, coat=1.); [add(cyl(48), wa, T((x, y, .006 + .004 * i)) @ S(a, b, .012)) for i, (x, y, a, b) in enumerate(((.9, 4.6, 1.3, 1.7), (.1, 5.8, .8, .7), (1.5, 3.2, .7, .9), (.6, 2.4, .5, .7)))]; sp = [Bits(sphere(12), mat("#7AD6F7", .05, coat=1.), 34, 3 + i, .46 + .22 * i, (1.05 - .35 * i, 5.2 - 1.6 * i, .1), (0, -3.5, 3.2), (1.7, 1.2, 1.0), 10, floor=.02, spreadp=.2, jit=.18, sz=.05) for i in range(3)]; st = [add(STAR(), mat('#FFD23F', .4, emit=1.2)) for _ in range(5)]
    def pose(t):
        w = t * 21; sl = ss(.40, .55, t); y = 7.2 - 6.4 * t if t < .42 else 4.51 - (4.51 - .55) * cl((t - .42) / (H - .42)) ** .95; h = t - H; gx = lerp(1.55, -.12, ss(0, H, t))
        if t < H: g.pose((gx, y, abs(math.sin(w)) * .12 * (1 - sl)), .15 * math.sin(6 * t) * sl, lean=(lerp(.30, -.42, sl) + .1 * math.sin(11 * t) * sl, .22 * math.sin(9 * t) * sl), arms=flail(t, 1, 5) if sl > .5 else ((.42, -.35 * math.sin(w) - .1, .95), (-.42, .35 * math.sin(w) - .1, .95)), feet=((.16, -.32 * math.sin(w), max(0, math.cos(w)) * .28), (-.16, .32 * math.sin(w), max(0, -math.cos(w)) * .28)) if sl < .5 else ((.24, -.62 + .12 * math.sin(14 * t), .06), (-.24, -.40 - .12 * math.sin(14 * t), .10)), mouth=(.8, .35 + .65 * sl), eye=1 + .3 * sl, brow=(1, -.7 * sl), look=(0, 0 if t < .9 else -.2))
        else: g.pose((-.12 + .75 * out(0, .4, h), .55 + .1 * out(0, .3, h), 0), 0, lean=(-.30 * out(0, .2, h) + .12 * math.sin(4 * h), .12 * math.sin(5 * h)), sq=1 - .22 * spring(h + .03, 3, 5), arms=((.55, -.15, .55), (-.55, -.15, .55)), feet=((.3, -.62, .1), (-.3, -.62, .1)), hip=-.32 * ss(.1, .3, h), mouth=(.7, .5), eye=1.2, brow=(1, -.7), look=(math.cos(13 * h) * .8, math.sin(13 * h) * .8), head=(0, 0, .15 * math.sin(6 * h)))
        tl.put(g.QL @ T((0, -.02, .1)) @ R('X', .4) if t < .9 else T(bounce((.6, 3.2, 1.5), (1.6, -.8, 3), t - .9, .06)[0]) @ R('Y', 1.5) @ R('X', 6 * min(.7, t - .9)))
        a = 0 if h < 0 else min(1.45, 1.1 * h + 2.6 * h * h) if h > .45 else .32 * out(0, .1, h) + .10 * math.sin(9 * h); a = a if h < .45 else .35 + 3.0 * (h - .45) ** 2 + .9 * (h - .45); k.put((-.55, -.25, 0), min(a, 1.5), -.25); [q.put((sx * 2.1 - .15, 2.2, 0), 0, -sx * .4) for q, sx in zip(k2, (1, -1))]
        trot(d, (lerp(3.6, -2.6, cl((t - 1.45) / 1.1)), 7.2, 0), -math.pi / 2, t); dogbone(d, db)
        [s.put(t) for s in sp]; C = g.H.translation + V((0, 0, .72))
        for i, o in enumerate(st): a = 5.5 * h + i * 1.257; put(o, T(C + V((.42 * math.cos(a), .42 * math.sin(a), .05 * math.sin(3 * a)))) @ R('Y', 3 * h + i) @ S(max(1e-4, .13 * ss(.12, .3, h))))
        cam(V((.95, -4.4, 1.5)) + f1.shake(t, H, .2, 5), V((lerp(.30, -.05, ss(.7, H, t)), lerp(4, 0, ss(.7, H, t)), 1.4)) + f1.shake(t, H, .12, 5), 30, .04 * math.sin(4 * t))
    return 2.6, pose
# 4 ------------------------------------------------------------------------------------------
def scare():
    scene(sun=(-.20, .84, -.66), power=4.6, sky=NIGHT); fontset(); museum(None, back=8, w=4.2); area((0, -5, 5), (0, 1, 1), 3, 260, "#FFE2B8"); j = janitor(); H = 1.18
    add(box(8, .5, 1.02, .04), mat("#7A4A2A", .4), T((0, 1.5, .51))); add(box(8.1, .6, .08, .02), mat("#E2A93B", .3, metal=.6), T((0, 1.5, 1.05)))
    for x, c, sh in ((-2.6, "#E8643C", 0), (2.7, "#8E5BFF", 1)): group([(box(.7, .7, 1.2, .04), mat("#F4EAD6", .5), T((0, 0, .6))), (lathe(("vase", sh), [(0, 0), (.20, .02), (.34, .35), (.28, .62), (.12, .82), (.18, .98), (.14, .96), (0, .5)]), mat(c, .15, coat=1.), T((0, 0, 1.2)))], T((x, 3.6, 0)))
    b = bonep(); d = Dog(); y_ = mat("#FFD23F", .3, coat=.6); bk = Prop([(cyl(40, 1.25), y_, T((0, 0, .2)) @ S(.21, .21, .40)), (cyl(40), mat("#58C7F0", .04, coat=1.), T((0, 0, .37)) @ S(.245, .245, .02)), (cyl(40, 1.0), mat("#E8A812", .3), T((0, 0, .40)) @ S(.275, .275, .035))]); mp = Prop([(cyl(16), mat("#B9773F", .5), T((0, 0, .85)) @ S(.028, .028, 1.7))] + [(capsule(.05, .22), mat("#F4F1E8", .9), T((.07 * math.cos(a), .10 * math.sin(a), .06)) @ R('Z', a) @ R('Y', 1.9)) for a in np.arange(0, 6.2, .52)])
    wv = [Bits(sphere(14), mat("#58C7F0", .04, coat=1.), 150, 3, H + .10, (.95, -.9, .35), (-.8, -2.6, 2.6), (1.0, .9, .8), 10, floor=.0, spreadp=.12, jit=.2, sz=.045)]; pd = [(add(cyl(48), mat("#58C7F0", .04, coat=1.)), x, y, a, e) for x, y, a, e in ((.7, -1.6, 1.0, .7), (0, -2.3, 1.2, .7), (1.2, -2.6, .8, .6), (-.7, -1.6, .7, .5))]; Z_ = [.006, .010, .014, .018]; sw = Bits(sphere(8), mat("#DDF6FF", .1, coat=1.), 14, 8, H - .1, (0, -.6, 2.4), (0, 0, 2), (1.6, .8, .7), 8, life=.6, spreadp=.1, jit=.05, sz=.035)
    def pose(t):
        bx = -2.7 + 2.55 * t if t < 1.0 else -.15 + .5 * (t - 1.0) + 2.6 * max(0, t - 1.75); d.pose(T((bx + .35, 2.1, .42)) @ R('Z', math.pi / 2) @ S(1.25), run=t * 22); b.put(T((bx, 1.62, 1.36 + .05 * abs(math.sin(11 * t)))) @ R('Y', .10 * math.sin(11 * t)) @ S(1.35))
        sw_ = math.sin(6.5 * t); tn = ss(.62, .80, t); sc = out(H - .05, H + .08, t); h = max(0, t - H); up = .75 * 4 * cl(h / .5) * (1 - cl(h / .5)); fr = ss(H - .35, H - .2, t)
        if t < H - .05: j.pose((-.35, -.5, 0), .10 * sw_ * (1 - tn) + tn * 1.0, arms=((.30 + .08 * sw_ * (1 - tn), -.48, .95), (.05 + .08 * sw_ * (1 - tn), -.46, .62)), head=(.9 * tn, .0, 0), smile=1 if t < .8 else -.6, mouth=(0, .06) if .1 < t < .6 else (0, 0), blink=.0, eye=1 + .3 * fr, look=(.8 * tn, .1), brow=(.2 + .8 * fr, 0), sq=1 - .10 * fr)
        else: r_ = ss(H + .7, H + .95, t); j.pose((-.35 - .3 * out(0, .5, h), -.75, up), lerp(1.0, .1, out(0, .15, h)), lean=(-.12 * sc, .06 * math.sin(40 * t) * (h < .9)), arms=((.42, -.10, 1.75 + .05 * math.sin(45 * t)), (-.42, -.10, 1.75 + .05 * math.cos(45 * t))), feet=((.62 if h < .3 else .2, -.2, .2 if h < .3 else 0), (-.3, 0, .15 if h < .3 else 0)), mouth=(1, 1), eye=1.38, brow=(1, -.8), look=(0, 0), sq=1.14 - .12 * spring(h - .45, 3, 5), head=(.12 * math.sin(38 * t), -.1, 0))
        if t < H: ql = j.QL.translation; mp.put(track(V((ql.x + .22 + .25 * sw_ * (1 - tn), ql.y - .32, 0)), ql))
        else: mp.put(T((.45 + .3 * h, -.85 - .3 * h, .03)) @ R('Y', min(1.5, -.15 + 4.2 * h * h)))
        k = out(0, .22, h); bk.put(T((.95, -.75, .0)) @ T((0, -.22, 0)) @ R('X', 1.62 * k) @ T((0, .22, 0)) if h > 0 else T((.95, -.75, 0)))
        for (o, x, y, a, e), z_ in zip(pd, Z_): g = out(.12, .75, h); put(o, T((x, y, z_)) @ S(max(1e-4, a * g), max(1e-4, e * g), .012))
        wv[0].put(t); sw.put(t); cam(V((.22, -5.9 + .3 * ss(0, 1, t), 1.5)) + f1.shake(t, H, .12, 4), V((.12, 0, 1.42)), 31, .03 * math.sin(3 * t) * sc)
    return 2.35, pose
# 5 ------------------------------------------------------------------------------------------
def tailbone():
    scene(sun=(.10, .78, -.62), power=4.4, sky=NIGHT); fontset(); museum(None, back=15, w=4.2); area((2.0, 5.0, 3.2), (0, 8.2, .6), 1.6, 160, "#FFE2B8"); x = Rex(); x.whole(); d = Dog("#C7772F"); b = bonep(); H = 1.66; TP = x.tip + V((0, .24, .02)); pop = Bits(box(.9, .5, .4, .1), [bo(), mat("#FFD23F", .4, emit=1.)], 20, 4, H, TP, (0, -.3, 2.4), (1, .6, .8), 8, life=.7, spreadp=.03, jit=.03, sz=.035)
    def pose(t):
        ap = ss(0, .55, t); gr = ss(.95, 1.10, t); pull = ss(1.12, H, t); h = max(0, t - H); hop = .22 * 4 * cl(h / .3) * (1 - cl(h / .3)); wag = math.sin(t * (13 + 15 * (h > 0))); sit = ss(.35, .6, h); lk = ss(.55, .75, h)
        by = lerp(9.9, 8.86, ap) + .04 * math.sin(26 * t) * pull * (h == 0) + .07 * pull + .45 * out(0, .3, h); bob = .03 * abs(math.sin(13 * t)) * (ap < 1)
        d.pose(T((0, by, .42 + hop + bob)) @ R('X', -.10 * pull * (h == 0) + .22 * sit) @ S(1.25), jaw=.55 * ss(.6, .9, t) * (1 - gr) + .28 * gr, head=(.14 * math.sin(15 * t) * ss(.5, .6, t) * (1 - gr) + .16 * math.sin(30 * t) * pull * (h == 0) + .10 * math.sin(5 * h) * lk, .16 * ss(.4, .6, t) * (1 - ss(0, .2, h)) - .28 * sit), ear=.35 * wag * (h > 0) + .5 * pull * (h == 0), tail=.7 * wag, run=t * 20 if ap < 1 else None)
        if h == 0: b.put(T(TP + V((0, .07 * pull + .02 * math.sin(26 * t) * pull, 0))))
        else: dogbone(d, b)
        pop.put(t); k = ss(H + .1, H + 1.0, t); a = V((0, 8.0, .50)).lerp(V((0, 8.55, .62)), k); cam(V((.85, 5.35, .80)).lerp(V((.42, 6.35, .72)), k) + f1.shake(t, H, .05, 6), a, lerp(30, 32, k), .03 * math.sin(2 * t), a, 4)
    return 3.7, pose
# 6 ------------------------------------------------------------------------------------------
def again():
    scene(sun=SUN, power=4.6, sky=NIGHT); fontset(); museum("GRAND RE-OPENING", sz=8.38); plinth(); ropes(); area((0, -8, 7), (0, 0, 3), 4, 420, "#FFE2B8"); x = Rex(); m = mayor(); L = lady3(); g = guest(4); d = Dog("#C7772F"); gd = guard(); ja = janitor(); sc = scissors(); H = 2.42; b = bonep(); wh = mat("#FFFFFF", .8, coat=0); red = mat("#E3263A", .6); band = lambda: [(cyl(32), wh, T((0, .01, .47)) @ R('Y', .12) @ S(.275, .275, .10)), (box(.10, .02, .03, .005), red, T((.05, -.265, .47))), (box(.03, .02, .10, .005), red, T((.05, -.265, .47)))]
    for P in (m, g, L, ja): P.attach(band(), "h")
    [add(tube(("rb2", sx), [V((sx * (.0 + q * .16), 0, .06 * math.cos(q * .5))) for q in range(13)], .04), red, T((0, -3.95, .95))) for sx in (1, -1)]
    tp = mat("#7FB7E8", .5); [x.sk.p.append((add(box(w, .05, .16, .02), wh), M)) for w, M in ((.7, T((.2, -1.70, .02)) @ R('Y', .7)), (.7, T((.2, -1.71, .02)) @ R('Y', -.7)))]
    def pose(t):
        see = ss(1.0, 1.15, t); pn = ss(1.55, 1.7, t); h = max(0, t - H); w = 0 if h == 0 else .05 * math.sin(9 * h) + .10 * h * h; x.whole(R('Y', w) @ R('X', .03 * math.sin(7 * h)), jaw=.2 + .5 * ss(.1, .4, h), nod=.25 * ss(.2, .55, h), rattle=.09 * ss(0, .25, h), t=t)
        snip = abs(math.sin(8 * t)) * (t < 1.0); dx, dy = lerp(3.4, .15, ss(.45, 1.45, t)), lerp(-5.0, -5.0, 0)
        up = 0; trot(d, (dx, dy, 0), -math.pi / 2 if t < 1.45 else -math.pi / 2 + 1.35 * ss(1.45, 1.6, t), t if t < 1.45 else 1.45, jaw=.35 * (t > 1.5)) if t < 1.45 else d.pose(T((dx, dy, .42 + .05 * abs(math.sin(12 * t)) * (t < H - .1))) @ R('Z', -math.pi / 2 + 1.35 * ss(1.45, 1.6, t) + math.pi * 0) @ S(1.25), tail=.6 * math.sin(26 * t), jaw=.4, head=(.12 * math.sin(4 * t), -.1), ear=.2 * math.sin(20 * t)); dogbone(d, b)
        lk = cl(-dx * 0 + (dx) / 3.2, -1, 1); hu = ss(H + .02, H + .2, t)
        ey = 1 + .32 * see; lk2 = (lk * 1.0 * see, -.9 * see * (1 - hu) + .95 * hu)
        m.pose((0, -3.2, 0), 0, arms=((.22, -.52, .95), (-.18, -.52, 1.0)) if not hu > .5 else ((.4, -.2, 1.7), (-.4, -.2, 1.7)), smile=1 if see < .5 else -1, eye=ey, look=lk2, brow=(.3 + .7 * see, -.7 * see), mouth=(.6, .6 * pn + .4 * hu), sq=1 - .08 * pn + .012 * math.sin(40 * t) * pn, head=(0, -.3 * hu + .14 * see * (1 - hu), 0)); sc.put(T((-.02, -3.92, .98)) @ R('Y', math.pi / 2 - .2) @ R('X', 0) @ S(1, 1, 1 - .2 * snip))
        for i, (P, X, Y) in enumerate(((g, -1.55, -3.15), (L, 1.62, -3.2), (gd, -2.75, -2.5), (ja, 2.75, -2.6))): l_ = cl((dx - X) / 2.5, -1, 1); P.pose((X, Y, 0), 0, arms=((.3, -.35, .95 + .10 * abs(math.sin(14 * t + i))), (-.12, -.42, .95)) if see < .3 else (((.34, -.30, 1.35), (-.34, -.30, 1.35)) if hu < .5 else ((.36, -.1, 1.7), (-.36, -.1, 1.7))), smile=1 if see < .5 else -1, eye=ey, look=(l_ * see, lk2[1] * .8), brow=(.3 + .7 * see, -.7 * see), mouth=(.6, .55 * pn + .4 * hu), sq=1 - .08 * pn, head=(l_ * .3 * see, -.3 * hu, 0))
        z_ = ss(.75, 1.6, t) * (1 - ss(H + .05, H + .5, t)); cam(V((0, lerp(-9.9, -8.7, z_), 1.75)) + f1.shake(t, H, .04, 0), V((0, 0, lerp(3.95, 2.3, z_))), lerp(27, 31, z_))
    return 3.0, pose
SHOTS = dict(gala=gala, knights=knights, guardshot=guardshot, scare=scare, tailbone=tailbone, again=again)
if __name__ == "__main__": run(SHOTS, "/home/user/bl/fr3")
