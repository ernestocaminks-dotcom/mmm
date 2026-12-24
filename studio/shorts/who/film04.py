"""Who started this? 04: the royal bubble. The one who ends up covered in it is the one who threw it.
python film04.py still SHOT sec[,sec..]   |   python film04.py render SHOT"""
import os, sys, random, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import kit; from kit import *
import film01 as f1; from film01 import Puffs, Bits, flail, fly, guest, fontset
from film03 import track, bounce
DAY = ("#1E8BFF", "#C4ECFF"); SUN = (.40, .78, -.72); PINK = "#FF5DB1"
def gum(): return mat(PINK, .18, coat=1.)
def bubble():
    """thin at the middle, thick at the rim, wet"""
    k = ("bubble",)
    if k in kit._m: return kit._m[k]
    m = mat("#FF6CBB", .06, coat=1., alpha=.998); n = m.node_tree; w = n.nodes.new("ShaderNodeLayerWeight"); w.inputs[0].default_value = .45; r = n.nodes.new("ShaderNodeMapRange"); r.inputs[1].default_value = .05; r.inputs[2].default_value = .85; r.inputs[3].default_value = .50; r.inputs[4].default_value = .97
    b = n.nodes["Principled BSDF"]; n.links.new(w.outputs["Facing"], r.inputs[0]); n.links.new(r.outputs[0], b.inputs["Alpha"]); b.inputs["Emission Color"].default_value = lin(PINK); b.inputs["Emission Strength"].default_value = .18; kit._m[k] = m; return m
# ---- palace square ----
def palace(crowd=True, y=10, cr_y=4.6, n=9):
    st, g, wh = mat("#F7E9CC", .7), mat("#E2A93B", .25, metal=.6), mat("#FFFDF5", .6); add(box(120, 120, .2, 0), mat("#EADBBE", .8, coat=0), T((0, 20, -.11)))
    for i in range(12):
        for j in range(16): (i + j) % 2 and add(box(1.18, 1.18, .02, 0), mat("#DCC6A0", .7), T((-6.6 + i * 1.2, y - 1 - j * 1.2, 0)))
    add(box(2.3, 30, .04, .01), mat("#D0203C", .85, coat=0), T((0, y - 14, .02))); [add(box(.12, 30, .05, .01), g, T((sx * 1.12, y - 14, .025))) for sx in (1, -1)]
    add(box(24, 2, 8.4, 0), st, T((0, y + 1, 4.2))); [add(box(24.4, 2.4, h, .05), wh, T((0, y + 1, z))) for z, h in ((.35, .7), (4.1, .3), (8.4, .5))]
    for i in range(9):
        x = -9.2 + i * 2.3
        for z, h in ((2.3, 2.0), (6.1, 2.2)): it = []; window(it, T((x, y - .03, z)), 1.05, h, "#E2A93B", (i + int(z)) % 3 == 0); group(it, S(1))
        add(cyl(24, .9), wh, T((x + 1.15, y - .25, 4.4)) @ S(.22, .22, 7.6))
    add(mesh(("roof",), [(-12.4, 0, 0), (12.4, 0, 0), (9.5, 0, 2.6), (-9.5, 0, 2.6), (-12.4, 2.6, 0), (12.4, 2.6, 0), (9.5, 2.2, 2.6), (-9.5, 2.2, 2.6)], [(0, 1, 2, 3), (4, 5, 1, 0), (1, 5, 6, 2), (3, 2, 6, 7), (0, 3, 7, 4)], smooth=False), mat("#3E6FB0", .5), T((0, y - .3, 8.6)))
    add(box(5.2, 1.4, .3, .05), wh, T((0, y - .7, 4.35))); [add(cyl(16), g, T((-2.4 + i * .4, y - 1.3, 4.8)) @ S(.05, .05, .6)) for i in range(13)]; add(box(5.2, .14, .12, .03), g, T((0, y - 1.3, 5.12)))
    for x in (-6.9, 6.9): add(cyl(16), g, T((x, y + .6, 11.8)) @ S(.05, .05, 4)); add(mesh(("fl",), [(0, 0, 0), (1.7, 0, -.15), (1.7, 0, -1.0), (0, 0, -1.1)], [(0, 1, 2, 3)], smooth=False), mat("#D0203C", .6), T((x, y + .6, 13.7)))
    for i in range(11): add(mesh(("bnt",), [(-.3, 0, 0), (.3, 0, 0), (0, 0, -.7)], [(0, 1, 2)], smooth=False), mat(["#D0203C", "#FFFFFF", "#2E6BE6", "#FFD23F"][i % 4], .6), T((-6.5 + i * 1.3, y - 1.8, 7.6 - 1.2 * (1 - ((i - 5) / 5) ** 2))))
    for i, (p, s) in enumerate((((-13, 50, 26), 4), ((12, 56, 31), 4.5), ((1, 60, 40), 3.6), ((22, 60, 20), 3))): cloud(p, s, i)
    for sx in (1, -1):
        for i in range(4): add(cyl(20), g, T((sx * 1.75, cr_y - 1.1 - i * 1.8, .5)) @ S(.05, .05, 1.0)); add(sphere(16), g, T((sx * 1.75, cr_y - 1.1 - i * 1.8, 1.03)) @ S(.09)); i < 3 and add(tube(("rp", cr_y), [V((0, -k * 1.8, .9 - .25 * 4 * k * (1 - k))) for k in np.linspace(0, 1, 12)], .035), mat("#2E6BE6", .6), T((sx * 1.75, cr_y - 1.1 - i * 1.8, 0)))
    G = [guest(i % 9) for i in range(n)] if crowd else []
    def pose(t, t0=9, mode=0):
        for i, q in enumerate(G):
            sx = 1 if i % 2 else -1; k = i // 2; al = ss(t0 + .03 * i, t0 + .15 + .03 * i, t); X, Y = sx * (2.45 + .55 * (k % 2)), cr_y - .5 - k * 1.0; w = 9 * t + i * 1.3
            q.pose((X, Y, .04 * abs(math.sin(w))), -sx * .55, arms=((.5, -.3, 1.45 + .12 * math.sin(w)), (-.45, -.25, .6)) if al < .5 else ((.46, -.25, 1.7), (-.46, -.25, 1.7)), smile=1, mouth=(.7, max(al, .4 * (i % 3 == 0))), head=(0, -.35 * al * (mode == 0), 0), eye=1 + .25 * al, brow=(al, -.5 * al), look=(-sx * .5, .7 * al * (mode == 0)))
    return pose
# ---- cast ----
def tunic(c, belt="#FFFFFF"):
    def f(d):
        d.rectangle((0, 560, 2048, 640), fill=belt); [d.ellipse((x - 26, y - 26, x + 26, y + 26), fill="#FFD23F") for x in (930, 1118) for y in range(180, 540, 90)]; d.line((1024, 0, 1024, 560), fill="#8E1226" if c != "#2450C8" else "#16338C", width=8); d.rectangle((985, 555, 1063, 645), fill="#FFD23F")
    return cloth("tunic" + c[1:], c, f)
def bearskin(): k = mat("#17151C", .95, coat=0); return [(puff(2), k, T((0, .03, .72)) @ S(.36, .34, .44)), (sphere(), k, T((0, .03, .52)) @ S(.30, .29, .24)), (tube(("strap",), [V((.25 * math.cos(a), -.21 * math.sin(a), .42 - .40 * math.sin(a))) for a in np.linspace(0, math.pi, 24)], .013), mat("#FFD23F", .25, metal=.7), S(1)), (sphere(16), mat("#FFFFFF", .8), T((.30, .02, .72)) @ S(.05, .08, .2))]
def shako(c="#2450C8"): g = mat("#FFD23F", .25, metal=.6); return [(cyl(40, 1.12), mat(c, .5), T((0, .02, .60)) @ S(.255, .255, .30)), (cyl(40), g, T((0, .02, .475)) @ S(.265, .265, .05)), (cyl(40), g, T((0, .02, .745)) @ S(.29, .29, .035)), (sphere(), mat("#15161C", .2, coat=.8), T((0, -.22, .46)) @ S(.21, .13, .022)), (sphere(20), mat("#FFFFFF", .8), T((0, -.16, .90)) @ S(.06, .06, .17)), (sphere(20), g, T((0, -.27, .60)) @ S(.06, .02, .07))]
def bandman(i): return Pin([0, 4, 2, 1][i % 4], tunic("#2450C8"), hair=shako(), nose=[(.075, .12), (.05, .18), (.06, .22), (.08, .10)][i % 4], sleeve="#2450C8", legs="#FFFFFF", brow=["#7A3414", "#1B1210", "#2A1710", "#1B1210"][i % 4], tash=[None, "#1B1210", "#7A3414", None][i % 4], eyes=[1.1, .95, 1, 1.05][i % 4])
def rguard(): return Pin(0, tunic("#D0203C"), hair=bearskin(), nose=(.07, .20), sleeve="#D0203C", legs="#17151C", brow="#3A2218", eyes=1.0)
CR = lambda: [(cyl(40, 1.12), mat("#FFC21A", .18, metal=.8), T((0, .02, .58)) @ S(.235, .235, .13))] + [(cyl(16, .05), mat("#FFC21A", .18, metal=.8), T((.25 * math.cos(a), .02 + .25 * math.sin(a), .73)) @ S(.065, .065, .19)) for a in np.arange(0, 6.2, .7854)] + [(sphere(16), mat(["#E3263A", "#2EC4F0", "#7BE04B"][i % 3], .1, coat=1.), T((.262 * math.cos(a), .02 + .262 * math.sin(a), .58)) @ S(.038)) for i, a in enumerate(np.arange(.39, 6.2, .7854))] + [(sphere(), mat("#A3162E", .7), T((0, .02, .62)) @ S(.21, .21, .12))]
def king():
    w, k = mat("#FFFFFF", .9, coat=0), mat("#17151C", .8); p = Pin(3, cloth("king", "#C2183A", lambda d: ([d.rectangle((940, 0, 1108, 1024), fill="#FFFFFF")] + [d.ellipse((x - 10, y - 20, x + 10, y + 20), fill="#17151C") for y in range(60, 1000, 110) for x in (985, 1063)])), hair=CR() + [(puff(1), w, T((0, -.12, -.02)) @ S(.21, .14, .22)), (puff(3), w, T((.23, .03, .25)) @ S(.08, .14, .17)), (puff(4), w, T((-.23, .03, .25)) @ S(.08, .14, .17))], nose=(.075, .10), gown=True, sleeve="#C2183A", legs="#FFFFFF", shoe="#FFC21A", tash="#FFFFFF", brow="#EDEDED", eyes=1.1)
    p.attach([(puff(i % 5), w, T((.27 * math.cos(a), .27 * math.sin(a), .94 - .05 * math.sin(a))) @ S(.12, .12, .10)) for i, a in enumerate(np.arange(0, 6.2, .48))] + [(sphere(10), k, T((.37 * math.cos(a), .37 * math.sin(a), .93)) @ S(.02, .02, .035)) for a in np.arange(.2, 6.2, .6)], "b"); return p
class Tuba:
    """sousaphone worn over the shoulder; the bell looks up. bell(P) gives the place where things come out"""
    TILT = .42
    def __init__(s):
        g, d = mat("#FFC533", .14, metal=.85, coat=1.), mat("#7A4A10", .5); c = T((0, .02, .62)) @ R('Y', .55); it = [(tube(("souR",), [V((.62 * math.cos(a), .55 * math.sin(a), 0)) for a in np.linspace(0, 6.4, 50)], .085, 16), g, c), (tube(("souR2",), [V((.60 * math.cos(a), .53 * math.sin(a), .15)) for a in np.linspace(1.2, 5.6, 40)], .05, 14), g, c)]
        it += [(tube(("souN",), [V((-.52, .1, .95)), V((-.56, .25, 1.3)), V((-.42, .34, 1.7)), V((-.18, .30, 1.98)), V((0, .16, 2.16))], .12, 18), g, S(1)), (tube(("souM",), [V((.5, -.25, .35)), V((.36, -.52, .75)), V((.14, -.50, 1.1)), V((0, -.36, 1.20))], .035, 12), g, S(1))]
        s.BM = T((0, .10, 2.12)) @ R('X', s.TILT); it += [(lathe(("bell",), [(.12, 0), (.14, .15), (.22, .34), (.42, .48), (.60, .53), (.62, .55), (.40, .50), (.20, .36), (.11, .16), (0, .14)]), g, s.BM), (cyl(40), d, s.BM @ T((0, 0, .20)) @ S(.115, .115, .02))]; s.p = Prop(it)
    def put(s, P): s.p.put(P.B); s.M = P.B @ s.BM
def hold(a=0): return ((.42, -.36, .60 + a), (-.40, -.40, .68 - a))
class Goo:
    """what a burst bubble leaves on a head and shoulders"""
    def __init__(s, seed=0, big=1.):
        r = random.Random(seed); m = gum(); s.h = Prop([(puff(seed % 5), m, T((0, .03, .50)) @ S(.31 * big, .30 * big, .20))] + [(sphere(16), m, T((.26 * math.cos(a), .02 + .25 * math.sin(a), .42 - q * .5)) @ S(.045, .045, .07 + q * .5)) for a, q in [(i * .62 + r.uniform(-.1, .1), r.uniform(.05, .30) * (0.25 if 4.2 < i * .62 < 5.3 else 1)) for i in range(10)]])
        s.b = Prop([(puff((seed + 2) % 5), m, T((0, 0, .93)) @ S(.36, .33, .15))] + [(sphere(16), m, T((.31 * math.cos(a), .30 * math.sin(a), .86 - q)) @ S(.06, .06, .12 + q)) for a, q in [(i * .7, r.uniform(.03, .28)) for i in range(9)]])
    def put(s, P, k): k = max(1e-4, k); s.h.put(P.H @ T((0, 0, .5)) @ S(min(1, k * 1.2), min(1, k * 1.2), k) @ T((0, 0, -.5))); s.b.put(P.B @ T((0, 0, .95)) @ S(k) @ T((0, 0, -.95)))
def splats(seed, n, t0, area_, sz=.35):
    r = random.Random(seed); a = [(add(puff(i % 5), gum()), V((r.uniform(*area_[0]), r.uniform(*area_[1]), .02)), r.uniform(.5, 1) * sz, r.uniform(0, .35)) for i in range(n)]
    def f(t): [put(o, T(p) @ R('Z', z * 30) @ S(max(1e-4, z * out(t0 + d, t0 + d + .12, t) * 1.3), max(1e-4, z * out(t0 + d, t0 + d + .12, t)), .05)) for o, p, z, d in a]
    return f
def lens(seed, n, t0):
    """gum on the glass, sliding down"""
    r = random.Random(seed); a = [(add(puff(i % 5), gum()), (1 if i % 2 else -1) * r.uniform(.21, .30), r.uniform(-.30, .50), r.uniform(.018, .036), r.uniform(0, .10)) for i in range(n)]
    def f(t, eye, at, ln):
        M = T(eye) @ (V(at) - V(eye)).to_track_quat('-Z', 'Y').to_matrix().to_4x4()
        for o, x, y, z, d in a: u = t - t0 - d; put(o, ZERO if u < 0 else M @ T((x * 30 / ln, (y - .10 * u * u * (z * 18)) * 30 / ln, -1.0)) @ S(z * out(0, .08, u), z * (1 + .8 * u) * out(0, .08, u), .012))
    return f
# 1 ------------------------------------------------------------------------------------------
def float_():
    scene(sun=SUN, sky=DAY); fontset(); cr = palace(); tp, k, gd = bandman(0), king(), rguard(); tb = Tuba(); o_ = add(sphere(64), bubble()); H = .92; r = random.Random(6); g = mat("#E2A93B", .2, metal=.7)
    group([(cyl(24, .7), g, T((0, 0, 4.4)) @ S(.09, .09, 8.8)), (cyl(20, .02), g, T((0, 0, 9.2)) @ S(.17, .17, .8)), (sphere(), g, T((0, 0, 8.8)) @ S(.2)), (box(.9, .9, .6, .05), mat("#FFFDF5", .6), T((0, 0, .3)))], T((3.05, 1.6, 0)))
    goo = [Goo(i, 1.1) for i in range(3)]; bt = [Bits(puff(i), gum(), 34, 9 + i, H, (0, .8, 9.6), (0, -1.0, 2.0), (4.2, 3.0, 3.4), 9, .25, floor=.04, spreadp=1.6, jit=.05, sz=.17) for i in range(2)]; sh = [(add(puff(i % 5), bubble()), V((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1))).normalized()) for i in range(18)]; sp = splats(3, 26, H + .75, ((-2.6, 2.6), (-5.0, .5))); ln = lens(4, 7, H + .28); pf = Puffs((0, -1.4, .2), 22, 2, H + .82, 6, .4, "#F3E6CF", .8, .8)
    pile = [(V((0, -1.2, 0)), 0), (V((-1.15, -1.5, 0)), .25), (V((1.15, -1.5, 0)), -.25)]
    def pose(t):
        w = t * 13; hit = t >= H; u = t - H; Rb = 2.45 + .05 * math.sin(9 * t); C = V((lerp(-.35, .55, cl(t / H)), .9, lerp(9.3, 9.95, cl(t / H)))); bp_ = C + V((.05 * math.sin(3 * t), -.35, -Rb * .97)); L = 1.0
        land = .80; f = cl(u / land)
        for i, (P, off) in enumerate(((tp, V((0, .45, -3.10))), (k, V((.05, .15, -4.72))), (gd, V((-.05, .05, -6.35))))):
            p0 = bp_ + off + V((.10 * i * math.sin(3 * t), 0, 0)); tgt, yw = [(pile[0]), (pile[2]), (pile[1])][i]
            if not hit: arms = [hold(.03 * math.sin(20 * t)), ((.20, -.10, 1.92), (-.20, -.10, 1.92)), ((.22, -.15, 1.92), (-.22, -.15, 1.92))][i]; P.pose(p0, 0, lean=(0, .10 * math.sin(3.2 * t + i)), arms=arms, feet=((.18, -.25 * math.sin(w + i) - .05, .02 + .10 * math.cos(w)), (-.18, .25 * math.sin(w + i) - .05, .02 - .10 * math.cos(w))), mouth=(.1, .3) if i == 0 else (.8, 1), eye=1.3, brow=(1, -.7), look=(0, .7) if i else (.3 * math.sin(9 * t), .6), head=(.2 * math.sin(5 * t + i), -.12, 0))
            else:
                q0 = p0; q = q0.lerp(tgt, f); q.z = lerp(q0.z, 0, f * f) if u < land else 0; h = u - land; sit = -.36 * ss(0, .15, h); sq = 1 - .28 * spring(h + .02, 2.8, 5) if h > -.02 else 1.08
                P.pose(root=T(q) @ R('Z', yw * f) @ T((0, 0, 1)) @ R('X', 6.283 * ss(.05, .98, f) * (1 if i != 1 else -1)) @ T((0, 0, -1)), hip=sit, sq=sq, arms=flail(t + i, 1, 4) if h < 0 else (hold(-.1) if i == 0 else ((.6, -.25, .35), (-.6, -.25, .35))), feet=((.28, -.60, .08), (-.28, -.60, .08)) if h > 0 else ((.2, -.3, .1), (-.2, .2, .1)), mouth=(.8, 1) if h < .5 else (.5, .12), eye=1.3 if h < .5 else 1.05, brow=(1, -.7) if h < .6 or i != 1 else (0, .6), blink=1 if 0 < h < .32 or 1.0 + i * .13 < h < 1.12 + i * .13 else 0, look=(0, 0) if h < .7 else ((0, 0), (-.9, .1), (.9, .1))[i], head=(0 if h < .7 or i == 0 else (-.5 if i == 1 else .5) * ss(.7, .9, h), .06 * ss(.2, .5, h), 0))
            goo[i].put(P, out(H, H + .15, t) if hit else 0)
        tb.put(tp); cr(t, 0, 0 if t < 1.6 else 1);
        put(o_, T(C) @ S(Rb, Rb, Rb * (1 + .03 * math.sin(11 * t))) if not hit else ZERO)
        for i, (o, d) in enumerate(sh): put(o, ZERO if not hit or u > .42 else T(C + d * (Rb + 9 * u) - V((0, 0, 5 * u * u))) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4() @ S(.95 * (1 - u / .42) + .02, .95 * (1 - u / .42) + .02, .10))
        [b.put(t) for b in bt]; sp(t); pf.put(t); k2 = ss(H + .02, H + .85, t); e = V((-.9, -13.4, 1.9)).lerp(V((0, -8.0, 1.75)), k2); a = V((.12, .4, 6.1)).lerp(V((0, -1, 1.55)), k2) + f1.shake(t, H, .25, 6) + f1.shake(t, H + land, .2, 5); l_ = lerp(26, 33, k2); cam(e, a, l_, .03 * math.sin(2 * t) * (1 - k2)); ln(t, e, a, l_)
    return 3.5, pose
# 2 ------------------------------------------------------------------------------------------
def tuba():
    scene(sun=SUN, sky=DAY); fontset(); cr = palace(); tp = bandman(0); tb = Tuba(); k = king(); B2 = [bandman(1), bandman(2)]; tr = [Prop([(tube(("tr",), [V((0, 0, 0)), V((0, -.7, .1))], .03), mat("#FFC533", .15, metal=.85), S(1)), (cyl(28, .25), mat("#FFC533", .15, metal=.85), T((0, -.78, .11)) @ R('X', -math.pi / 2) @ S(.15, .15, .22))]) for _ in B2]; b = add(sphere(64), bubble()); LF = 1.62
    def pose(t):
        w = t * 9.5; go = t < LF; pf_ = cl(t / 1.0); bl = lambda a, c: ss(a, c, t); Rb = .10 + .32 * bl(.05, .35) + .55 * bl(.50, .85) + 1.15 * bl(1.0, 1.55) + .35 * bl(1.7, 2.6); puffing = max(math.sin(math.pi * cl((t - .05) / .3)), math.sin(math.pi * cl((t - .5) / .35)), ss(1.0, 1.1, t)); y0 = lerp(1.2, -.6, min(1, t / LF)); L_ = max(0, t - LF); z = 1.5 * L_ * L_ + .25 * L_ + (0 if L_ == 0 else .0)
        tp.pose((0, y0, z + (abs(math.sin(w)) * .06 if go else 0)), .05 * math.sin(w) if go else .10 * math.sin(5 * t), lean=(-.10 * puffing, .05 * math.sin(w) if go else .08 * math.sin(6 * t)), arms=hold(.02 * math.sin(w)), feet=((.16, -.26 * max(0, math.sin(w)), .30 * max(0, math.sin(w))), (-.16, -.26 * max(0, -math.sin(w)), .30 * max(0, -math.sin(w)))) if go else ((.18, -.3 * math.sin(14 * t), .05), (-.18, .3 * math.sin(14 * t), .05)), mouth=(0, .06), smile=1, blink=1 if .12 < t < .30 or .58 < t < .8 else 0, eye=1 + .38 * ss(.95, 1.2, t), brow=(.3 + .7 * ss(.9, 1.1, t), -.8 * ss(.9, 1.1, t)), look=(0, .9 * ss(.9, 1.1, t) * (go) - .9 * (not go)), sq=1 + .07 * puffing, head=(0, -.12 * ss(.95, 1.2, t) + .3 * (not go) * ss(LF, LF + .2, t), 0)); tb.put(tp)
        A = tb.M; C = A @ V((0, 0, .48 + Rb * .90)); j = 1 + .05 * math.sin(22 * t) * (1 - ss(1.5, 1.7, t)); put(b, T(C) @ A.to_3x3().normalized().to_4x4() @ S(Rb / j, Rb / j, Rb * j))
        for i, (P, q) in enumerate(zip(B2, tr)): sx = 1 if i else -1; al = ss(1.15, 1.35, t); P.pose((sx * 1.05, y0 + 1.5 if go else .9, abs(math.sin(w + 1)) * .06 * go), 0, arms=((.16, -.46, 1.10), (-.12, -.44, 1.12)) if al < .5 else ((.5, -.3, .8), (-.5, -.2, .5)), feet=((.16, -.26 * max(0, math.sin(w)), .30 * max(0, math.sin(w))), (-.16, -.26 * max(0, -math.sin(w)), .30 * max(0, -math.sin(w)))) if go else None, mouth=(.6, al * .9), eye=1 + .3 * al, look=(0, al), brow=(al, -.6 * al), head=(0, -.35 * al, 0)); q.put(P.H @ T((sx * .02, -.27, .08)) @ R('Z', sx * .75) @ R('X', .25) if al < .5 else P.QL @ R('X', 1.2))
        g_ = ss(1.55, 2.05, t); gr = t > 2.05; kp = V((2.9, -1.5, 0)).lerp(V((.05, -.75, 0)), g_); up = z - 1.62 if gr else 0; w2 = t * 19
        k.pose((kp.x, kp.y + .15 * gr, max(0, up)), lerp(-1.2, .0, ss(1.9, 2.1, t)), lean=(.2 * (1 - gr), .06 * math.sin(7 * t)), arms=((.30, -.05, 1.80), (-.30, -.05, 1.80)) if t > 1.95 else flail(t, 1, 4), feet=((.15, -.3 * math.sin(w2), .1), (-.15, .3 * math.sin(w2), .1)), mouth=(.8, 1), eye=1.3, brow=(1, -.7), look=(0, .9), head=(0, -.2, 0)); cr(t, 1.2)
        q = ss(1.15, 2.4, t); cam(V((-.35, -6.6, 1.35)).lerp(V((-.5, -9.6, 1.2)), q), V((0, 0, 2.15)).lerp(V((0, 0, 4.7)), q), lerp(31, 27, q), .03 * math.sin(3 * t))
    return 2.85, pose
# 3 ------------------------------------------------------------------------------------------
def drum():
    scene(sun=SUN, sky=DAY); fontset(); cr = palace(); d = bandman(1); tp = bandman(0); tb = Tuba(); H = 1.12; w_ = mat("#FFFDF5", .5); red, g = mat("#D0203C", .4), mat("#FFC533", .2, metal=.7)
    dr = Prop([(cyl(56), red, S(.56, .56, .46)), (cyl(56), g, T((0, 0, .22)) @ S(.585, .585, .06)), (cyl(56), g, T((0, 0, -.22)) @ S(.585, .585, .06))] + [(capsule(.014, .44), w_, T((.565 * math.cos(a), .565 * math.sin(a), -.21)) @ R('Z', a) @ R('X', .35 * (-1) ** i)) for i, a in enumerate(np.arange(0, 6.2, .3927))]); hd = add(cyl(56), w_); st = [Prop([(cyl(16), mat("#B9773F", .4), T((0, 0, .26)) @ S(.022, .022, .56)), (sphere(24), mat("#FFF3D6", .8), T((0, 0, .56)) @ S(.10))]) for _ in "12"]; gm = add(puff(1), gum()); ri = [add(tube(("ring", ), [V((math.cos(a), math.sin(a), 0)) for a in np.linspace(0, 6.35, 60)], .03), mat("#FFFFFF", .5, emit=.6)) for _ in "12"]; bs = Bits(sphere(10), gum(), 12, 3, .34, (0, -1.1, 1.35), (0, 0, 1.6), (1, 1, .4), 8, life=.5, spreadp=.02, jit=.02, sz=.03)
    def pose(t):
        w = t * 9.5; m1 = max(0, math.sin(w)); al = ss(1.75, 1.95, t); bt = lambda u: max(0, 1 - abs(t - u) / .12)
        d.pose((0, -.3, .04 * abs(math.sin(w))), .06 * math.sin(w), feet=((.16, -.22 * m1, .26 * m1), (-.16, -.22 * max(0, -math.sin(w)), .26 * max(0, -math.sin(w)))), arms=((lerp(.42, .22, 0), -.42, 1.55 - .75 * max(bt(H), bt(.0)) if t > .2 else .9), (-.42, -.42, 1.0 + .5 * ss(.6, 1.0, t) - .72 * bt(H + .02))) if 0 else ((.40, -.40, lerp(.98, 1.62, ss(.62, 1.0, t)) - .66 * out(H - .08, H, t) + .3 * ss(H + .05, H + .3, t)), (-.40, -.40, lerp(.98, 1.62, ss(.62, 1.0, t)) - .66 * out(H - .08, H, t) + .3 * ss(H + .05, H + .3, t))), blink=1 if .15 < t < H + .15 else 0, smile=1, mouth=(.6, .5 * ss(.7, 1.0, t) * (t < 1.5)), head=(.12 * math.sin(w / 2), -.18 * ss(.6, 1.0, t) + .22 * out(H - .08, H, t) * (1 - ss(1.3, 1.5, t)) - .25 * al, .10 * math.sin(w / 2)), look=(0, .8 * ss(1.3, 1.5, t)), eye=1 + .25 * al, brow=(.2 + .8 * al, 0))
        D = d.B @ T((0, -.80, .62)) @ R('X', .12); vb = spring(t - H, 6, 5); dr.put(D); put(hd, D @ T((0, 0, .262 - .04 * vb)) @ S(.55, .55, .02))
        for i, (q, Q) in enumerate(zip(st, (d.QL, d.QR))): sx = 1 if i == 0 else -1; tip = D @ V((sx * .22, .02, .30)); hnd = Q.translation; up = 1 - out(H - .08, H, t); tg = tip.lerp(hnd + V((-sx * .25, -.15, .55)), max(up * ss(.5, .9, t), ss(H + .05, H + .3, t))); q.put(track(hnd, tg))
        tp.pose((.95, 1.5, .05 * abs(math.sin(w))), -.1, arms=hold(.02 * math.sin(w)), feet=((.16, -.22 * m1, .26 * m1), (-.16, -.22 * max(0, -math.sin(w)), .26 * max(0, -math.sin(w)))), smile=1, blink=1 if t > 1.2 and t < 1.95 else 0, eye=1 + .2 * al, mouth=(0, .06), look=(0, al)); tb.put(tp); top = D @ V((0, -.12, .30)); bell = tb.M @ V((0, 0, .45)); T2 = 2.02
        if t < .34: k = t / .34; p = V((-1.9, -1.9, 3.5)).lerp(top, k) + V((0, 0, .5 * 4 * k * (1 - k))); q = S(.11, .11, .12)
        elif t < H: h = t - .34; k_ = spring(h, 4, 6); p = top; q = S(.21 + .05 * k_, .21 + .05 * k_, .08 - .02 * k_)
        else: k = cl((t - H) / (T2 - H)); p = top.lerp(bell, k) + V((0, 0, 2.35 * 4 * k * (1 - k))); q = S(.11, .11, .14) if k < 1 else ZERO
        put(gm, T(p) @ R('X', 9 * max(0, t - H)) @ q if q is not ZERO else ZERO); bs.put(t)
        for i, o in enumerate(ri): u = t - H - .07 * i; put(o, D @ T((0, 0, .27 + .5 * u)) @ S(.3 + 1.6 * u, .3 + 1.6 * u, 1 - u) if 0 < u < .22 else ZERO)
        cr(t, 9); q = ss(H + .03, H + .4, t); cam(V((-.45, -4.9, 2.55)) + f1.shake(t, H, .10, 8), V((.05, -.6, 1.50)).lerp(V((.55, .6, 2.75)), q), lerp(33, 27, q), .03 * math.sin(3 * t))
    return 2.6, pose
# 4 ------------------------------------------------------------------------------------------
def guard():
    scene(sun=(.36, .80, -.70), sky=DAY); fontset(); cr = palace(True, cr_y=5.5, n=6); g = rguard(); H1, H2 = .34, 1.92; wd = mat("#2E5FC9", .4); group([(box(1.7, .14, 3.0, .02), wd, T((0, .62, 1.5))), (box(.14, 1.2, 3.0, .02), wd, T((.8, .1, 1.5))), (box(.14, 1.2, 3.0, .02), wd, T((-.8, .1, 1.5))), (cyl(4, .05), mat("#D0203C", .5), T((0, .1, 3.45)) @ R('Z', math.pi / 4) @ S(1.35, 1.2, .95)), (box(1.9, .1, .3, .03), mat("#FFFDF5", .5), T((0, -.55, 2.95)))], T((-.15, .55, 0)))
    gs, tg = guest(1), guest(4); ph = Prop([(box(.22, .04, .38, .03), mat("#22242E", .2, coat=.8), S(1)), (sphere(16), mat("#DDF1FF", .1, coat=1.), T((.05, .025, .12)) @ S(.03))]); fl = add(sphere(16), mat("#FFFFFF", .5, emit=14)); gm = add(puff(1), gum()); dr = [add(tube(("st", i), [V((0, 0, 0)), V((0, 0, -.5)), V((0, 0, -1))], .12, 10), gum()) for i in range(2)]; rf = Prop([(cyl(16), mat("#7A4A2A", .4), T((0, 0, .75)) @ S(.04, .04, 1.5)), (cyl(12, .1), mat("#DDE3EA", .2, metal=.9), T((0, 0, 1.68)) @ S(.025, .025, .4))]); bs = Bits(sphere(10), gum(), 12, 3, H1, (.05, -.45, 1.85), (0, -1, 1.2), (.9, .5, .6), 8, life=.5, spreadp=.02, jit=.02, sz=.025); pf = Puffs((.05, -.62, 1.76), 9, 4, H2, 2.2, .13, "#FFFFFF", .45, .5)
    def pose(t):
        a = t - H1; sp_ = spring(a, 3.5, 5); q = ss(H1 + .15, 1.8, t); tr = .010 * math.sin(55 * t) * ss(.6, 1.6, t) * (t < H2); bw = out(H2 - .05, H2 + .04, t) * (1 - ss(H2 + .25, H2 + .4, t)); ih = ss(1.45, 1.85, t) * (1 - ss(H2 - .04, H2 + .04, t)); cx = ss(H1 + .08, H1 + .25, t) * (1 - ss(H2 + .1, H2 + .25, t))
        g.pose((tr, -.35, 0), 0, arms=((.40, -.12, .42), (-.36, -.30, .62)), lean=(-.07 * ih + .05 * bw, 0), sq=1 + .06 * ih - .05 * bw - .03 * abs(sp_), head=(tr * 3, -.10 * ih - .08 * bw - .10 * sp_, 0), smile=-1, mouth=(0, .10 * bw + .001) if bw < .3 else (0, .22), look=(0, 0), eye=1 + .2 * cx, brow=(.1 + .25 * cx, -.3 * cx), blink=1 if t < .0 or 2.62 < t < 2.74 else 0)
        for i, sx in enumerate((1, -1)): E = g.H @ T((sx * .095, -.205, .33)); lx, lz = -sx * .040 * cx, -.045 * cx; Pm = E @ T((lx, -.058 - .014 * cx, lz)); put(g.ep[i], Pm @ S(.058, .025, .070) if not (2.62 < t < 2.74) else ZERO); put(g.eg[i], Pm @ T((.02, -.02, .028)) @ S(.014) if not (2.62 < t < 2.74) else ZERO)
        rf.put(g.QR @ T((0, 0, 0)) if 0 else T((g.QR.translation.x - .02, g.QR.translation.y - .04, 0))); N = g.H @ T((0, -.45, .225))
        if t < H1: k = t / H1; p = V((2.0, -2.2, 3.3)).lerp(N.translation, k) + V((0, 0, .35 * 4 * k * (1 - k))); M = T(p) @ S(.10, .10, .11)
        elif t < H2: M = N @ T((0, 0, -.02)) @ S(.088 + .05 * sp_ + .006 * math.sin(9 * t), .080 - .03 * sp_, .080 + .05 * sp_)
        else: M = T(fly(N.translation, (-3.0, -2.1, 4.4), t - H2, 7)) @ S(.10, .10, .11)
        put(gm, M)
        for i, o in enumerate(dr): L = (.08 + .30 * q) * (1 - .4 * i); put(o, N @ T(((i - .5) * .10, 0, -.04)) @ S(.16, .16, L) if H1 < t < H2 else ZERO)
        hp = abs(math.sin(8 * t)); gs.pose((1.12, -.75, .05 * hp * (t < 1.3)), -.75, arms=((.35, -.45, 1.10), (-.30, -.52, 1.42)), smile=1, mouth=(.7, .5), eye=1.05, look=(-.6, .2)); ph.put(gs.QR @ T((0, -.06, .12))); fk = max(0, 1 - abs(t - .95) / .06) + max(0, 1 - abs(t - 1.30) / .06); put(fl, gs.QR @ T((-.05, -.1, .24)) @ S(max(1e-4, .10 * fk)))
        tg.pose((-1.30, -.5, 0), .75, arms=((.30, -.40, 1.35), (-.35, -.30, .6)), smile=1, mouth=(.7, .7 * ss(.5, .7, t)), eye=1.1, look=(.7, 0), sq=1 + .03 * math.sin(16 * t) * (.6 < t < 1.8), head=(0, -.1, 0)); cr(t, 9); bs.put(t); pf.put(t)
        z = ss(.5, 1.8, t) * (1 - ss(H2, H2 + .12, t)); cam(V((.12, lerp(-4.7, -3.0, z), 1.85)), V((.0, 0, lerp(1.75, 1.95, z))), 32, .03 * math.sin(2 * t))
    return 2.95, pose
# 5 ------------------------------------------------------------------------------------------
def royal():
    scene(sun=SUN, sky=DAY); fontset(); cr = palace(); k = king(); gm = add(puff(1), gum()); sg = [add(sphere(12), gum()) for _ in range(9)]; gu = [rguard(), rguard()]; F = 2.02; spk = Bits(sphere(8), mat("#FFFFFF", .4, emit=2.), 8, 3, F, (.3, -1.0, 1.6), (0, 0, 1), (1, .5, 1), 4, life=.35, spreadp=.02, jit=.01, sz=.02)
    def pose(t):
        ch = math.sin(16 * t); chew = (1 - ss(1.0, 1.1, t)); sl = ss(.55, .7, t) * (1 - ss(1.05, 1.15, t)); tk = ss(1.0, 1.2, t); pl = ss(1.25, 1.6, t); aim = ss(1.62, 1.85, t); fk = out(F - .03, F + .05, t); inn_ = ss(F + .30, F + .55, t); wv = math.sin(9 * t); lk = ss(3.0, 3.15, t)
        L0 = V((.52, -.30, 1.48 + .03 * wv)); mth = V((.05, -.46, 1.18)); pul = V((.34, -.66, 1.10)); ai = V((.42, -.50, 1.18)); fl = V((.58, -.52, 1.45)); L = L0.lerp(mth, tk).lerp(pul, pl).lerp(ai, aim).lerp(fl, fk).lerp(V((.30, -.44, .62)), inn_); Rr = V((-.52, -.30, 1.45 - .05 * wv)).lerp(V((-.40, -.30, .55)), ss(.4, .6, t)).lerp(V((-.24, -.46, .62)), inn_)
        k.pose((0, -.4, 0), .06 * math.sin(3 * t) * (1 - tk), lean=(.03 * fk, 0), arms=(L, Rr), head=(.45 * math.sin(7.5 * (t - .55)) * sl + .28 * inn_ * (1 - lk) * math.cos(2 * t), -.04 - .10 * inn_ * (1 - lk), .04 * ch * chew), look=(.9 * math.sin(7.5 * (t - .55)) * sl + (.9 if F + .5 < t < 3.0 else 0) - .6 * aim * (1 - inn_), .7 * inn_ * (1 - lk) + .5 * aim * (1 - inn_)), brow=(.3 + .4 * sl + .3 * inn_, .5 * sl + .5 * aim * (1 - inn_)), mouth=(.05, .10 + .06 * ch) if chew > .5 else (.25, .30 * (1 - pl)) if t < 1.6 else (.0, .10) if F + .5 < t < 3.0 else (0, 0), smile=1, blink=1 if .3 < t < .4 else 0, eye=1 + .1 * lk)
        hd = k.QL @ V((0, -.04, .16)); mo = k.H @ V((0, -.24, .06)); st = tk > .6 and t < F
        put(gm, T(hd) @ S(.085, .085, .095) if st else T(fly(hd, (-2.4, -3.4, 5.4), t - F, 8)) @ R('X', 9 * t) @ S(.10) if t >= F else ZERO)
        for i, o in enumerate(sg): q = (i + 1) / 10; ok = st and t < 1.66; p = mo.lerp(hd, q); p.z -= .16 * 4 * q * (1 - q) * pl; put(o, T(p) @ S(.030 * (1 - .75 * pl) + .03 * abs(q - .5) * 1.2) if ok else ZERO)
        for P, x in zip(gu, (-1.35, 1.35)): P.pose((x, .9, 0), 0, arms=((.40, -.12, .42), (-.40, -.12, .42)), smile=-1, look=(-.8 * (x > 0) + .8 * (x < 0), 0) if t > F + .3 else (0, 0), blink=1 if 1.5 < t < 1.6 else 0)
        cr(t, 9); spk.put(t); z = ss(.8, 1.5, t); z2 = ss(F + .2, F + .8, t); e = V((-.1, lerp(-5.6, -3.55, z) - .25 * z2, 1.75)); cam(e, V((.10 * z * (1 - z2), 0, lerp(1.45, 1.82, z))), 33, .02 * math.sin(3 * t), V((0, -.7, 1.8)), 5)
    return 3.9, pose
# 6 ------------------------------------------------------------------------------------------
def again():
    scene(sun=SUN, sky=DAY); fontset(); cr = palace(); tp, k, gd = bandman(0), king(), rguard(); d = bandman(1); tb = Tuba(); goo = [Goo(i, 1.1) for i in range(4)]; sp = splats(3, 26, -2, ((-2.6, 2.6), (-5.0, .5))); gm = add(puff(1), gum()); F = 2.62; sg = [add(sphere(12), gum()) for _ in range(9)]
    def pose(t):
        pl = ss(.25, .60, t); ins = ss(.95, 1.15, t); ch = 1.18 < t < 1.85; jw = math.sin(18 * t); tk = ss(1.80, 1.95, t); aim = ss(2.0, 2.25, t); fk = out(F - .03, F + .05, t); see = ss(1.0, 1.15, t); no = ss(2.05, 2.2, t)
        be = V((.12, -.42, 1.05)); hl = V((.36, -.56, 1.20)); mt = V((.05, -.46, 1.18)); ai = V((.40, -.50, 1.18)); fl = V((.55, -.50, 1.5)); L = be.lerp(hl, pl).lerp(mt, ins).lerp(V((.40, -.35, .7)), ss(1.2, 1.35, t) * (1 - tk)).lerp(mt, tk * (1 - aim)).lerp(ai, aim).lerp(fl, fk)
        k.pose((0, -1.9, 0), 0, arms=(L, (-.42, -.25, .5)), look=(.6, -.1) if .4 < t < .95 else (0, 0) if t < 2.0 else (-.5, .7), head=(.12 * pl * (1 - ins), 0, .05 * jw * ch), mouth=(.05, .10 + .06 * jw) if ch else (.3, .5 * ins * (1 - ss(1.1, 1.2, t))) if t < 1.2 else (0, 0), smile=1, eye=1.05, brow=(.5, .4 * aim), blink=1 if 1.3 < t < 1.75 else 0); goo[1].put(k, 1); hd = k.QL @ V((0, -.04, .16)); sh = t < 1.05 or 1.9 < t < F
        put(gm, T(hd) @ S(.10, .10, .11) if sh else T(fly(hd, (-.35, -4.6, 5.2), t - F, 7)) @ R('X', 8 * t) @ S(.11) if t >= F else ZERO); mo = k.H @ V((.02, -.27, -.05))
        for i, o in enumerate(sg): q = (i + 1) / 10; p = mo.lerp(hd, q); p.z -= .12 * 4 * q * (1 - q) * pl; put(o, T(p) @ S(.032 * (1 - .6 * pl)) if t < .72 else ZERO)
        for i, (P, x, y) in enumerate(((tp, 1.15, -1.0), (gd, -1.15, -1.05), (d, -.05, .35))): rx = [.0, 0, 0][i]; P.pose((x - .28 * (1 if x > 0 else -1) * no * (i < 2), y - .35 * no, 0), (-.35 if x > .1 else .35 if x < -.1 else 0), lean=(.18 * no, 0), arms=(((.30, -.55, 1.15), (-.30, -.62, 1.30)) if no > .5 else (hold(0) if i == 0 else ((.42, -.12, .45), (-.42, -.12, .45)))), look=((-.8 if x > .1 else .8 if x < -.1 else 0) * (1 - 0 * no), -.2), smile=-1, mouth=(.8, max(.18 * see, no)), eye=1.05 + .28 * no, brow=(.3 * see + .7 * no, -.7 * no), blink=1 if .2 + i * .1 < t < .32 + i * .1 else 0); goo[[0, 2, 3][i]].put(P, 1)
        tb.put(tp); cr(t, 2.1, 1); sp(9); z = ss(.0, 2.0, t); z2 = ss(F, F + .35, t); cam(V((0, lerp(-7.3, -6.4, z) - .6 * z2, 1.75)), V((0, 0, lerp(1.65, 1.9, z) + 1.5 * z2)), lerp(32, 29, z2), .02 * math.sin(3 * t))
    return 3.0, pose
SHOTS = dict(float=float_, tuba=tuba, drum=drum, guard=guard, royal=royal, again=again)
if __name__ == "__main__": run(SHOTS, "/home/user/bl/fr4")
