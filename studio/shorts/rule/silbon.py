"""Horror 01: the Whistler (El Silbon). Loud is far, quiet is behind you.
python silbon.py still SHOT sec[,sec..]   |   python silbon.py render SHOT"""
from cast import *
K = 1.15; pi = math.pi; sin, cos = math.sin, math.cos
HOT, ICE = "#FFCB96", "#7FC8FF"
def bubble():
    m = mat("#CFF4FF", .05, coat=1., alpha=.35); return add(sphere(32), m)
def snore(b, d, t, pop=None):
    k = .5 + .5 * sin(2.4 * t); r = .022 + .045 * k
    put(b, d.H @ T((.02, -.20 - r * .7, -.01)) @ S(r) if pop is None or t < pop else ZERO)
# 1 ---- the night, the truck, and somebody a head taller than the palms --------------------
def hook():
    night(moon=(13.5, 62, 15.5), moon_r=9.5); llano(palms=((-4.6, 9, 6.5), (7.6, 12, 7.2), (-7.5, 20, 6.), (10, 7, 6.4), (-11, 32, 7.), (14, 30, 6.4))); ff = Fireflies(); tr = Truck(cone=False); n = Nico(); d = Pulga(); bb = bubble(); s = Silbon(); fill(HOT, 420, (-3, -9, 3.5), (0, 0, 1), 3); du = Dust(26, "#7A6A58", .30, 1.8, .55, 1.6, .15, seed=3)
    def pose(t):
        y = 5.6 - 1.55 * t; bo = .018 * sin(23 * t) + .012 * sin(37 * t); B = T((.05 * sin(1.1 * t), y, bo)) @ R('X', .006 * sin(19 * t)) @ R('Y', .010 * sin(13 * t)); tr.put(B @ S(K), spin=t * 5, steer=.04 * sin(3 * t))
        drive(n, B, head=(.12 * sin(2 * t), 0, .05 * sin(6 * t))); n.face(smile=.5, look=(.2 * sin(2 * t), 0), lid=.2); d.pose(DASH(B), curl=1, blink=1); snore(bb, d, t); ff.put(t)
        stalk(s, T((4.75 - .12 * t, 23.5 - .75 * t, .3)) @ R('Z', -.12), 1.2 + t * 1.55, whistle=True, eye=1.15, lid=.3)
        du.put(t + 2, lambda i, j: (i * .235, (j.x * .5 + (.8 if i % 2 else -.8), 5.6 - 1.55 * (i * .235 - 2) + 2.6, .15), (j.x * .3, .8, .3)))
        c = ss(0, 4.2, t); cam((lerp(-1.5, -.9, c), lerp(-6.9, -8.6, c), lerp(1.05, 1.35, c)), (.15, 3, lerp(3.2, 2.95, c)), lerp(31, 34, c), .02 * sin(1.3 * t))
    return 4.2, pose
# 2 ---- in the truck: a loud whistle ------------------------------------------------------
def cabset(moon=(6, 62, 18), **k):
    night(moon=moon, **k); llano(palms=((-5.5, 14, 6.5), (6.5, 19, 7.), (-9, 26, 6.)), y0=2, y1=52); tr = Truck(cone=False); n = Nico(); d = Pulga(); fill(HOT, 42, (-1.7, -2.6, 2.6), (0, .4, 1.7), 1.2); fill(ICE, 60, (3.2, .3, 2.6), (.3, .5, 1.7), 1.); return tr, n, d, bubble()
def road(t, v=6.): return V((0, 0, 0)) if v == 0 else V((0, -(v * t) % 2.6, 0))
def cab():
    tr, n, d, bb = cabset(); s = Silbon(); W1 = 1.25
    def pose(t):
        bo = .012 * sin(23 * t) + .008 * sin(37 * t); B = T((0, 0, bo)) @ R('Y', .008 * sin(11 * t)); tr.put(B @ S(K), steer=.05 * sin(3 * t), cab=1.2); a = ss(W1, W1 + .12, t); hp = spring(t - W1, 2.5, 5); lk = ss(1.9, 2.1, t) * (1 - ss(2.65, 2.85, t)); l2 = ss(2.95, 3.15, t); hum = (1 - a) * sin(9 * t)
        drive(n, B, head=(lk * .5 - l2 * .75, -.05 * a, .10 * hum), lift=.07 * hp + .02 * abs(hum), sq=1 + .12 * hp)
        n.face(smile=.8 * (1 - a), small=.45 * a + .3 * (1 - a) * (hum > 0), open=.18 * a * (1 - ss(2, 2.4, t)), brow=(1.0 * a + .3 * hum, -1. * a), look=(lk * .9 - l2 * .9, .1 * a), eye=1 + .35 * a, lid=.28 * (1 - a), blink=max(ss(1.75, 1.82, t) * (1 - ss(1.84, 1.92, t)), ss(2.80, 2.86, t) * (1 - ss(2.88, 2.95, t)))); d.pose(DASH(B), curl=1, blink=1, ear=.25 * hp); snore(bb, d, t)
        stalk(s, T((-1.6, 36, 0)), 1 + t * 1.3, whistle=True, eye=1.3); c = ss(0, 4.4, t); cam((lerp(-.28, -.12, c), lerp(-2.75, -2.25, c), 1.98), (lerp(.02, .06, c), .4, lerp(1.86, 1.88, c)), 32, .012 * sin(2 * t))
    return 4.4, pose
# 3 ---- out of the window: far, so far --------------------------------------------------
def far():
    night(moon=(-2.5, 60, 14.5), moon_r=11, sun=(.1, -.85, -.35)); llano(road=-2, x0=-16, x1=16, y0=-2, y1=44, palms=((-7.5, 24, 6.5), (8, 30, 7.), (-13, 34, 6.)), fence=False); s = Silbon(); ff = Fireflies(30, (-5, 5, 3, 14, .5, 2.6)); add(box(7.6, .6, 1.3, .3, 6), skin("#1E3A34", None, .9, 2., .3, 0), T((-1, 42, -.2)))
    def pose(t):
        ff.put(t); w = ss(1.0, 1.35, t); wv = sin(7 * t) * .22 * w; tl = .35 * ss(.3, .7, t) * (1 - ss(1.9, 2.2, t)); W = T((-.9, 41, 0)) @ R('Z', .0)
        loc(s, W, (.0, 0, 3.8), (.05, -.15, 5.75), (.1, -.7, 6.6), R('Y', tl) @ R('X', .05), ((1.35 + .3 * w + wv, -.5, lerp(3., 7.1, w)), (-1.2, -.3, 2.9)), ((.5, 0, .3), (-.5, 0, .3)), whistle=True, eye=1.6, curl=(lerp(.45, .1, w), .5), spread=(1.5, 1), elbow=((1, .1, -.6), (-1, .4, -.3)))
        cam((.5, -2.2 + .5 * t, 1.75), (-1.0, 40, 5.2 + .1 * t), 62 + 8 * ss(0, 2.6, t), .01 * sin(2 * t))
    return 2.6, pose
# 4 ---- the truck gives up ----------------------------------------------------------------
def stall():
    night(moon=(-9, 60, 20)); llano(palms=((-5.5, 13, 6.5), (6.8, 18, 7.), (-9, 26, 6.), (10, 9, 6.2))); tr = Truck(); n = Nico(); d = Pulga(); bb = bubble(); st = Dust(34, "#A8C4C8", .42, 1.7, .42, 1.9, .9, 1.6, seed=1); fill(HOT, 120, (-5, -6, 4), (0, 0, 1), 3); ff = Fireflies(); H = 2.15
    def pose(t):
        k = min(t / H, 1); y = 3.6 * (1 - k) ** 1.9; j = (t < H) * (abs(sin(8.5 * t)) ** 6) * .09; sq = spring(t - H, 2.4, 5) * .05; B = T((0, y, j + .0)) @ R('X', -j * .5 + sq); fl = 1. if t < .7 else (.15 if sin(41 * t) + sin(67 * t) > .2 else 1.) if t < H + .1 else .35 * (1 - ss(H + .5, H + .6, t)) + .0
        tr.put(B @ S(K), spin=(3.6 - y) * -2.4, on=fl, cab=.6 + .4 * fl); drive(n, B, head=(0, -.1, .1 * sin(17 * t) * (t < H)), lift=j, arms=((.17, -.60, .71), (-.17, -.60, .71)) if t < 2.5 else ((.2, -.60, .71 + .25 * abs(sin(13 * t))), (-.17, -.60, .8 + .25 * abs(sin(13 * t)))) if t < 3.1 else None)
        n.face(open=.25, wide=.3, brow=(.4, .4 if t > 2.4 else -.8), look=(-.2, -.3), eye=1.2, lid=.05); d.pose(DASH(B), curl=1, blink=1); snore(bb, d, t); ff.put(t)
        st.put(t, lambda i, q: (.7 + i * .085, (q.x * .18, 3.6 * (1 - min((.7 + i * .085) / H, 1)) ** 1.9 - 1.6, 1.45), (q.x * .35, -.2 + q.y * .3, 1.0))); cam((-4.1 + .25 * t, -6.2 + .2 * t, 1.55), (.1, .3, 1.75), 32, -.015)
    return 3.6, pose
# 5 ---- he thinks quieter is better. count the palm trunks --------------------------------
def lantern(): 
    m = mat("#FFC878", .2, emit=9.); m["nofog"] = 1; dk = mat("#3A3A40", .4, metal=.7); return Prop([(cyl(24), m, T((0, 0, -.20)) @ S(.055, .055, .13)), (cyl(24, .7), dk, T((0, 0, -.115)) @ S(.08, .08, .05)), (cyl(24), dk, T((0, 0, -.285)) @ S(.08, .08, .04)), (ringme(), dk, T((0, 0, -.05)) @ R('X', pi / 2) @ S(.05))] + [(capsule(.006, .17, 8), dk, T((.066 * cos(a), .066 * sin(a), -.28))) for a in (0, 1.57, 3.14, 4.71)]), light('POINT', "#FFB060", 34., .06)
def trunks():
    night(moon=(-13, 60, 22), fogd=.026); llano(palms=((-3.6, 12, 7.5), (4.6, 11, 7.), (-6.5, 17, 7.), (7.5, 19, 7.), (2.7, 23, 7.), (-1.8, 28, 7.)), y0=-6, fence=False, road=1.4); n = Nico(); la, ll = lantern(); s = Silbon(); ff = Fireflies(); fill(HOT, 34, (-2.2, -3.6, 2.2), (0, 0, 1.2), 1.); tr = Truck(cone=False); tr.put(T((-1.75, 1.4, 0)) @ R('Z', .25) @ S(K), on=0, cab=.5); st = Dust(18, "#A8C4C8", .35, 1.8, .40, 1.8, .9, 1.6, seed=1)
    A1, A2 = 2.45, 4.25
    def pose(t):
        ff.put(t); tr.put(T((-1.75, 1.4, 0)) @ R('Z', .25) @ S(K), on=0, cab=.5); st.put(t + 1.5, lambda i, q: (i * .42, (-1.75 + .25 * -1.6 + q.x * .1 + .0, -.4, 1.5), (q.x * .2, 0, .9)))
        ph = ss(.95, 1.25, t); li = ss(1.5, 1.8, t); wipe = ss(1.9, 2.2, t) * (1 - ss(3.0, 3.3, t)); lk = sin(1.6 * t) * (1 - ph); th = ss(3.5, 3.75, t); bz = .02 * sin(3 * t); frz = ss(A2 + .42, A2 + .55, t)
        RH = V((-.42, -.35, .72)).lerp(V((-.12 + .14 * sin(8 * t), -.42, 1.13)), wipe).lerp(V((-.44, -.52, .95)), th); n.pose((.42, .0, 0), -.08, lean=(0, .03 * sin(2 * t)), arms=((.62, -.40, .78 + bz), RH), head=(.7 * lk - .15 * ph, .12 * ph * (1 - li) * 1.6 - .06, .08 * sin(2.2 * t)), sq=1 - .10 * ph * (1 - li) + .02 * sin(3 * t), grip=.6)
        n.face(open=.16 * ph * (1 - li) + .15 * frz, small=.8 * ph * (1 - li), smile=1.0 * li * (1 - frz), wide=.3 * li * (1 - frz), brow=(.5 + .5 * frz, -1 + .8 * li - .8 * frz), look=(.7 * lk + .9 * frz * sin(5 * t) * .0, -.0), eye=1.2 - .15 * li + .35 * frz, lid=.05 + .3 * li * (1 - frz), blink=ph * (1 - li) * .9)
        la.put(T(n.QL.translation + V((0, -.03, -.02))) @ R('Y', .12 * sin(3.1 * t))); put(ll, T(n.QL.translation + V((0, -.12, -.22)))); 
        a, b = ss(A1, A1 + .75, t), ss(A2, A2 + .7, t); f0 = V((2.1, 13.5, 0)); f1 = V((1.75, 8.2, 0)); f2 = V((2.05, 3.3, 0)); g0 = V((1.0, 14.2, 0)); g1 = V((-1.0, 5.6, 0))
        L = f0.lerp(f1, a) + V((0, 0, 1.1 * sin(pi * a))); Rr = g0.lerp(V((.75, 5.1, 0)), b) + V((0, 0, 1.1 * sin(pi * b))); m = (L + Rr) / 2; z = 4.0; s.pose((m.x, m.y, z), (m.x, m.y - .3, z + 1.95), (m.x, m.y - 1.1, z + 2.6), R('X', .5), ((m.x + 1.6, m.y - .4, 5.2), (m.x - 1.6, m.y - .4, 5.2)), (L, Rr), whistle=True)
        c = ss(0, 5.8, t); q = shake(t, A1 + .72, .035, 6) + shake(t, A2 + .68, .06, 6); cam(V((.25, lerp(-3.5, -3.15, c), 1.45)) + q, V((.42, 1, lerp(1.50, 1.55, c))) + q, 30, 0)
    return 5.4, pose
# 6 ---- a bone falls ----------------------------------------------------------------------
def bone():
    night(moon=(-13, 60, 22), fogd=.026); llano(palms=((-3.6, 12, 7.5), (-6.5, 17, 7.)), y0=-2, fence=False, road=1.4); n = Nico(); la, ll = lantern(); fill(HOT, 26, (-1.6, -2.4, 2.4), (0, 0, 1.3), .8); fill(ICE, 50, (2.2, 1.0, 3.), (0, 0, 1.4), .8); bo = add(bmesh_bone(), mat("#EDE3C8", .5)); s = Silbon(); H = .42; C = .86; ff = Fireflies(16, (-3, 3, 3, 9, .5, 2.6))
    def pose(t):
        ff.put(t); hit = spring(t - H, 3, 7); rd = ss(1.0, 1.3, t); up = ss(1.95, 2.75, t); sh = ss(1.7, 1.9, t); tr_ = .012 * sin(50 * t) * sh
        n.pose((0, 0, 0), 0, sq=1 - .18 * abs(hit) * (t > H), arms=((.60, -.38, .75), V((-.40, -.40, .70)).lerp(V((-.16, -.55, .82)), ss(.6, .82, t))), head=(-.05 + tr_, .28 * rd * (1 - up) - .52 * up, .06 * rd * (1 - up)), grip=.7)
        n.face(open=.15 * (1 - rd) * ss(H, H + .1, t) + .30 * sh, small=.55 * rd * (1 - sh) + .35 * sh, brow=(.6 + .4 * sh, -.4 - .6 * sh), look=(-.25 * rd * (1 - up), -1.0 * rd * (1 - up) + .95 * up), eye=1.1 + .35 * sh, lid=.02, blink=ss(H - .02, H + .04, t) * (1 - ss(.62, .72, t)))
        top = n.H @ V((0, .0, .68)); hd = n.QR @ T((0, -.02, .07)); Rb = R('Y', 1.2) @ T((0, 0, -.2)) @ S(.42)
        if t < H: M = T(top + V((-.02, 0, 9.8 * .5 * ((H - t) ** 2) + 1.7 * (H - t)))) @ R('Y', 7 * t) @ T((0, 0, -.2)) @ S(.42)
        elif t < C: u = (t - H) / (C - H); M = T(top.lerp(hd.translation, u) + V((-.10 * sin(pi * u), -.12 * sin(pi * u), .30 * sin(pi * u)))) @ R('Y', 7 * t) @ T((0, 0, -.2)) @ S(.42)
        else: M = T(hd.translation) @ R('Y', 1.35 + .1 * sin(9 * t) * (1 - ss(1, 1.4, t))) @ T((0, 0, -.2)) @ S(.42)
        put(bo, M); la.put(T(n.QL.translation + V((0, -.03, -.02))) @ R('Y', .3 * hit)); put(ll, T(n.QL.translation + V((0, -.12, -.22)))); L, Rr = (2.05, 3.3, 0), (-1.5, 3.6, 0); s.pose((.2, 3.3, 4.), (.2, 2.6, 5.9), (.1, 1.2, 6.3), R('X', .9), ((1.9, 1.8, 5.2), (-1.9, 1.8, 5.2)), (L, Rr), whistle=True)
        c = ss(0, 3.2, t); cam((lerp(-.25, -.05, c), lerp(-2.35, -1.65, c), 1.42), (0, 0, lerp(1.42, 1.50, c)), 36, .0)
    return 3.2, pose
# 7 ---- up ------------------------------------------------------------------------------
def reveal():
    night(moon=(2.0, 40, 33), moon_r=8.5, sun=(-.1, -.55, -.8), fogd=.012); llano(palms=((-6, 9, 8.5), (6.5, 11, 9.), (-9, 15, 8.)), fence=False, y0=0); n = Nico(); s = Silbon(); fill(HOT, 160, (-1.5, -4.0, .8), (0, 1.2, 5), 1.2); fill(ICE, 260, (4, 5, 7), (0, 1, 5), 2.); G = 2.55
    def pose(t):
        dn = ss(.2, 2.2, t); g = out(G, G + .16, t); lu = inn(3.35, 3.75, t); wo = sin(2 * t) * .05; tl = .32 * ss(1.1, 1.9, t) * (1 - g) ; hz = lerp(6.4, 3.35, dn) - .25 * lu; hy = lerp(1.6, .55, dn) - 1.5 * lu; op = .9 * g + .5 * lu + .10 * sin(24 * t) * g * (1 - lu)
        s.pose((.1, 4.6, 4.0), (.1, lerp(3.4, 2.7, dn), lerp(5.9, 5.2, dn)), (wo, hy, hz), R('Y', tl) @ R('X', lerp(.9, .42, dn) - .25 * g), ((lerp(1.7, 1.55, dn), lerp(2.2, .6, dn), lerp(4.8, 2.3, dn) + .5 * g), (lerp(-1.7, -1.55, dn), lerp(2.2, .5, dn), lerp(4.8, 2.4, dn) + .5 * g)), ((1.7, 4.8, 0), (-1.6, 5.0, 0)), whistle=t < G, open=op, smile=1.1 * g, wide=.8 * g, eye=1 + .35 * g, lid=.32 - .2 * g, look=(0, -.3), curl=(.55 - .3 * g, .55 - .3 * g), spread=(1.3, 1.3), elbow=((1, .9, .4), (-1, .9, .4)))
        n.pose((.52, -1.35, 0), pi - .25, head=(-.1 + .02 * sin(45 * t) * (t > .8), -.42, 0), arms=((.45, -.25, .5 + .3 * g), (-.45, -.25, .5 + .3 * g))); n.face(open=.5, brow=(1, -1), eye=1.4)
        q = shake(t, G, .10, 3.5); cam(V((-.35, lerp(-3.9, -3.35, ss(0, G, t)), 1.15)) + q, V((.02, .8, lerp(4.2, 3.25, dn))) + q * .5, lerp(27, 31, ss(.5, 2.4, t)), .05 * sin(1.2 * t) + .04 * g)
    return 3.8, pose
# 8 ---- scream --------------------------------------------------------------------------
def scream():
    night(moon=None, sun=(.2, .75, -.6), power=2.0, fogd=.03); llano(y0=-4, y1=16, fence=False, road=1.4, palms=()); n = Nico(); la, ll = lantern(); fill("#FF9A50", 40, (.6, -2.4, 3.3), (0, 0, 1.3), 1.)
    def pose(t):
        a = out(.02, .16, t); tr_ = sin(58 * t); run = ss(.92, 1.2, t); n.pose((-1.6 * run, .9 * run, .25 * sin(pi * cl(t / .3)) * (t < .3)), -1.2 * run, sq=1 + .16 * spring(t, 2.5, 5) + .012 * tr_, arms=((.42 + .02 * tr_, -.42, 1.28), (-.42, -.42, 1.28 + .02 * tr_)), head=(.02 * tr_, -.38, .03 * tr_), feet=((.16, 0, .3 * abs(sin(20 * t)) * run), (-.16, 0, .3 * abs(cos(20 * t)) * run)))
        n.face(open=1.15 * a + .05 * tr_, wide=.45 * a, brow=(1.3, -1.2), look=(0, .5), eye=1.55, lid=0); la.put(T((.55, -.45 - .3 * t, max(.28, 1.0 - 4.9 * t * t))) @ R('X', 2 * t)); put(ll, T((.55, -.55, .4))); cam((.25, lerp(-1.75, -1.5, t), 2.35), (-.7 * run, 0, 1.36), 33, .10 + .02 * tr_)
    return 1.15, pose
# 9 ---- the key --------------------------------------------------------------------------
def key():
    tr, n, d, bb = cabset(moon=(-12, 62, 22)); s = Silbon(); IG = 1.95; du = Dust(14, "#7A6A58", .35, 1., .5, 1.6, .3, seed=4)
    def pose(t):
        cr = sum((ss(a, a + .05, t) * (1 - ss(a + .32, a + .40, t))) for a in (.30, .95, 1.60)); sh = .016 * sin(70 * t) * cr; go = inn(IG + .15, 2.8, t); y = -3.4 * go; B = T((sh, y, .5 * abs(sh))) @ R('X', .07 * ss(IG, IG + .2, t) * (1 - ss(2.3, 2.7, t))); tr.put(B @ S(K), cab=1.1, spin=9 * go)
        lb = ss(.62, .78, t) * (1 - ss(.92, 1.0, t)) + ss(1.36, 1.46, t) * (1 - ss(1.56, 1.64, t)); drive(n, B, head=(-2.0 * lb * .8, -.05, .05 * sin(40 * t)), arms=((.17, -.60, .71), (-.05 + .02 * sin(50 * t) * cr, -.62, .62)) if t < IG else None, lift=.03 * cr)
        n.face(open=.55 + .25 * sin(17 * t), wide=.5, brow=(1.1, -1.1), look=(-.9 * lb, -.35 * (1 - lb)), eye=1.45, lid=0); d.pose(DASH(B), curl=1, blink=1); snore(bb, d, t)
        ap = ss(.2, 1.8, t); W = T((lerp(-.3, .12, ap), lerp(9.0, 5.3, ap), 0)); hz = lerp(4.4, 1.62, ap); loc(s, W, (0, 2.6, 3.4), (0, 1.2, lerp(4.6, 3.0, ap)), (0, -.35, hz), R('Y', .18 * sin(2.2 * t)) @ R('X', .1), ((1.5, -.9, lerp(3., 1.9, ap)), (-1.45, -.7, lerp(3., 1.9, ap) + .1)), ((.9, 2.8, 0), (-.9, 2.8, 0)), open=.35 + .4 * ap, smile=1, wide=.6, eye=1.3, lid=.2, curl=(.35, .35), elbow=((1, .8, .6), (-1, .8, .6)))
        du.put(t, lambda i, q: (IG + .1 + i * .03, (q.x * .5, 1.8, .2), (q.x, 2.4, .6))); cam((-.42, -2.55, 1.98), (-.02, .4, 1.85), 32, .03 * sin(9 * t) * .5)
    return 2.8, pose
# 10 --- chase ------------------------------------------------------------------------------
def chase():
    pl = [(sx * r_, y, h) for i, y in enumerate(range(-44, 40, 7)) for sx, r_, h in (((1, 5.0 + i % 3, 6.5 + i % 2), (-1, 4.8 + (i + 1) % 3, 6.2 + (i + 1) % 2)))]
    night(moon=(3, 80, 20), moon_r=12); llano(x0=-10, x1=10, y0=-56, y1=36, palms=pl); tr = Truck(cone=False, lamp=500.); n = Nico(); d = Pulga(); bb = bubble(); s = Silbon(); du = Dust(60, "#8A7660", .34, 1.1, .8, 1.7, .4, seed=6); lt = fill(HOT, 170, (-3, -8, 4), (0, 0, 1.5), 3); l2 = fill(HOT, 190, (2.2, .5, 1.2), (0, 6, 4.2), 1.); v = 9.5; f0 = [(o, o.matrix_world.copy()) for o in (lt, l2)]
    def pose(t):
        y = 8 - v * t; w = .55 * sin(1.9 * t + .4); B = T((w, y, .035 * abs(sin(17 * t)) + .05 * abs(sin(6.1 * t)) ** 4)) @ R('Z', -.10 * cos(1.9 * t + .4)) @ R('Y', .05 * cos(1.9 * t + .4)) @ R('X', .02 * sin(13 * t)); tr.put(B @ S(K), spin=v * t * 2.4, steer=.25 * cos(1.9 * t + .4))
        for o, M in f0: put(o, T((0, y, 0)) @ M)
        lb = ss(1.5, 1.65, t) * (1 - ss(2.2, 2.35, t)); drive(n, B, head=(-1.4 * lb, -.05, .1 * sin(11 * t)), lift=.04 * abs(sin(17 * t))); n.face(open=.7 + .3 * sin(9 * t), wide=.5, brow=(1.1, -1.1), look=(-.8 * lb, 0), eye=1.5, lid=0); d.pose(DASH(B), curl=1, blink=1); snore(bb, d, t)
        gp = lerp(9.5, 5.4, ss(.0, 4.2, t)) - .5 * sin(6.6 * t); ph = 6.6 * t; W = T((w * .6 + .3 * sin(3.3 * t), y + gp, 0)); b = .45 * sin(ph); hf = lambda q: (1.5 * cos(q), 1.1 * max(0, sin(q))); a1, a2 = hf(ph), hf(ph + .7); c1, c2 = hf(ph + 2.6), hf(ph + 3.3); rc = ss(3.0, 3.7, t)
        h1 = V((1.35, -2.1 + a1[0] * 1.1, a1[1] + .15)); h2 = V((-1.35, -2.1 + a2[0] * 1.1, a2[1] + .15)).lerp(V((-.5, -4.5, 2.3 + .3 * sin(9 * t))), rc)
        loc(s, W, (0, 2.1, 3.0 - .5 * b), (0, .15, 3.45 + .6 * b), (.1 * sin(ph), -1.25, 3.95 + .5 * b), R('Y', .12 * sin(ph)) @ R('X', .10 + .1 * b), (h1, h2), ((.75, 1.9 + c1[0], c1[1]), (-.75, 1.9 + c2[0], c2[1])), open=.75 + .3 * sin(ph * 1.0), smile=1, wide=.7, eye=1.35, lid=.15, curl=(.15 + .5 * (a1[1] > .2), .2), spread=(1.3, 1.4), elbow=((1, .7, .5), (-1, .7, .5)))
        du.put(t + 1, lambda i, q: (i * .092, ((.85 if i % 2 else -.85) + q.x * .2, 8 - v * (i * .092 - 1) + 2.2, .25), (q.x * .8, -2., .8))); c = ss(0, 4.6, t); sk = .035; cam((lerp(-1.9, 1.7, c) + sk * sin(31 * t), y - lerp(7.6, 6.2, c), lerp(.75, 1.25, c) + sk * sin(43 * t)), (w * .3, y + 2.5, lerp(2.5, 2.35, c)), lerp(27, 30, c), .07 * sin(1.7 * t) + .012 * sin(29 * t))
    return 4.6, pose
# 11 --- caught --------------------------------------------------------------------------
def grab():
    night(moon=(-14, 60, 24)); llano(palms=((-6, 14, 6.5), (6.8, 18, 7.), (-9, 26, 6.)), y0=-10); tr = Truck(cone=True); n = Nico(); d = Pulga(); bb = bubble(); s = Silbon(); du = Dust(46, "#8A7660", .38, 1., .6, 1.8, .5, seed=8); fill(HOT, 260, (6, -5, 3.5), (0, 2, 1.8), 2.); fill(ICE, 200, (-4, 5, 5), (0, 2, 2), 2.); G = .62
    def pose(t):
        mv = min(t, G); y = -3.2 * mv - .55 * (1 - math.exp(-7 * max(0, t - G))) + .75 * ss(G + .25, 1.2, t); up = ss(1.35, 2.5, t); jl = .02 * sin(47 * t) * (t > G) * (1 - up); B = T((0, y + 2.0 + 1.0 * up, jl + 2.3 * up)) @ T((0, 1.5, 0)) @ R('X', -.0 + .10 * spring(t - G, 2, 4) - .42 * up) @ T((0, -1.5, 0)) @ R('Y', .03 * sin(20 * t) * (t > G) + .10 * sin(5 * t) * up); tr.put(B @ S(K), spin=26 * t, on=1)
        drive(n, B, head=(-.9 * ss(G, G + .2, t) + .05 * sin(30 * t), .25 * spring(t - G, 2, 5), 0)); n.face(open=.9, wide=.5, brow=(1.2, -1.2), look=(-.6, .2), eye=1.5, lid=0); d.pose(DASH(B), curl=1, blink=1); snore(bb, d, t)
        g = ss(G - .3, G, t); hL = B @ V((.98 * K, 1.85 * K, 1.08 * K)); hR = B @ V((-.98 * K, 1.95 * K, 1.08 * K)); W = T((0, 7.4 - 1.5 * mv, 0)); hh = [V((1.4, 5.6 - 2 * mv, 3.4)).lerp(hL, g), V((-1.4, 5.4 - 2 * mv, 3.3)).lerp(hR, g)]; cz = lerp(3.8, 5.0, up)
        s.pose((0, W.translation.y + .4, 3.2 + .6 * up), (0, W.translation.y - 1.0, cz), (.1 * sin(3 * t), W.translation.y - 2.2 + .5 * up, cz + .55 + .2 * up), R('X', .30), hh, ((.8, W.translation.y + .3, 0), (-.8, W.translation.y + .9, 0)), open=.45 + .3 * up, smile=1.1, wide=.7, eye=1.3, lid=.2, look=(0, -.4), curl=(.55, .55), hq=(None, None), elbow=((1, .5, .8), (-1, .5, .8)))
        du.put(t, lambda i, q: (G * .3 + i * .035, ((.95 if i % 2 else -.95) + q.x * .1, y + 4.2, .2), (q.x * .7, 3. + q.y, 1.1)) if .2 + i * .035 < 1.6 else None); q = shake(t, G, .14, 4); cam(V((5.6, -4.6 + .6 * t, 1.3)) + q, V((0, 2.6, lerp(1.9, 3.4, up))) + q, 27, -.05)
    return 2.6, pose
# 12 --- transformation ---------------------------------------------------------------------
class Bones:
    """bones that fly out of the sack and build two more arms, a crown and a cage of ribs"""
    def __init__(s, n=66):
        m = skin("#EDE3C8", "#C9B88E", .5, 6., .2, .2); s.o = [add(bmesh_bone(), m) for _ in range(n)]; r = random.Random(11); s.r = [(r.uniform(0, 6.28), r.uniform(.8, 2.4), r.uniform(1.5, 8.2), r.uniform(5, 9), r.uniform(0, 1)) for _ in range(n)]
    def targets(s, si, hands):
        B, H = si.B, si.H; out_ = []
        for i, sx in enumerate((1, -1)):
            a = B @ V((sx * .55, .25, 1.35)); h = V(hands[i]); e, h = ik(a, h, 2.1, 2.0, B.to_3x3() @ V((sx * 1., .4, 1.2)))
            for p, q, w in ((a, e, .11), (e, h, .09)):
                d = q - p; Q = d.to_track_quat('Z', 'Y').to_matrix().to_4x4()
                for j in range(3): out_.append(T(p) @ Q @ T((w * cos(j * 2.1), w * sin(j * 2.1), 0)) @ S(1.5, 1.5, d.length))
            d = (h - e).normalized(); Q = T(h) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4()
            for j in range(5): M = Q @ T(((j - 2) * .07, 0, 0)) @ R('Y', (j - 2) * .30); out_ += [M @ R('X', .15) @ S(1., 1., .48), M @ R('X', .15) @ T((0, 0, .48)) @ R('X', .75) @ S(.8, .8, .42)]
        for j in range(13): a = -.25 + (pi + .5) * j / 12; out_.append(H @ T((0, .10, .42)) @ T((.40 * cos(a), .40 * sin(a) - .05, .0)) @ R('Z', a) @ R('Y', .55) @ S(1.1, 1.1, .75 + .35 * (j % 2)))
        for j in range(5):
            for sx in (1, -1): out_.append(B @ T((sx * .16, -.42, .75 + j * .22)) @ R('Z', sx * -.4) @ R('Y', sx * (1.45 - .06 * j)) @ S(1.2, 1.2, .62 - .03 * abs(j - 2)))
        return out_
    def put(s, t, si, hands, t0, d=1.5):
        tg = s.targets(si, hands); c = si.B.translation; mo = si.B @ V((0, .9, 2.1))
        for i, o in enumerate(s.o):
            a, r, h, w, q = s.r[i]; u = t - t0 - q * .55
            if i >= len(tg) or u < 0: put(o, ZERO); continue
            f = V((c.x, c.y, 0)) + V((r * cos(a + 5.2 * t) * 1.25, r * sin(a + 5.2 * t), h)); k = ss(0, .55, u); p = mo.lerp(f, k); M = T(p) @ R('Z', w * t) @ R('X', w * .7 * t + a) @ S(1.1, 1.1, .6); put(o, mixM(M, tg[i], ss(d * .55 + q * .5, d * .95 + q * .5, u)))
def hold(tr, n, B):
    return [B @ V((sx * .98 * K, 1.55 * K, .72 * K)) for sx in (1, -1)]
def monster(close=False):
    night(moon=(0, 46, 25), moon_r=11, sun=(0, -.7, -.65), fogd=.012); llano(palms=((-7, 8, 6.5), (7.5, 10, 7.), (-11, 18, 6.), (11, 20, 7.)), fence=False, y0=-4); tr = Truck(chili=True, cone=False); n = Nico(); d = Pulga(); bb = bubble(); s = Silbon(); bn = Bones(); fill(HOT, 620, (-4.5, -7, 5.0), (0, -1, 6.4), 2.); fill("#FF5A2A", 300, (4, -6, .6), (0, 0, 6), 1.5); fill(ICE, 500, (5, 6, 9), (0, 0, 6), 2.); du = Dust(26, "#5C7C7E", .30, 2.2, 1., 2., .3, seed=5); T0 = .85
    def pose(t):
        t0_ = t; t = t + 3.5 * close; rs = ss(T0 + .3, 3.4, t); br = .05 * sin(5 * t); rg = ss(3.55, 3.75, t); B = T((.05 * sin(3 * t), -2.9, 2.0 - .9 * close + .45 * rs + .06 * sin(2.3 * t))) @ R('Y', .12 * sin(2.1 * t)) @ R('X', .34 + .05 * sin(3.3 * t)); tr.put(B @ S(K), spin=20 * t * (t < 1.4) + 28); hs = hold(tr, n, B)
        z = 3.75 + .15 * rs; hd = V((.25 * sin(1.4 * t) * (1 - rs), -.95, z + 3.0 + .25 * rs)); hr = R('Z', .15 * sin(1.4 * t)) @ R('Y', .25 * sin(1.8 * t) * (1 - rg)) @ R('X', lerp(.40, .14, ss(1.2, 2.2, t)) - .10 * rg)
        loc(s, S(1), (0, .2, z), (0, 0, z + 2. + br * .5), hd, hr, hs, ((.75, 0, 0), (-.75, 0, 0)), open=.35 * rg * close + .30 + .5 * ss(1.2, 1.6, t) * (1 - ss(2.9, 3.2, t)) + 1.15 * rg + .08 * sin(31 * t) * rg, smile=1., wide=.6 + .4 * rg, eye=1.15 + .5 * rg + .3 * ss(1.4, 1.8, t), lid=.28 - .2 * rs, look=(0, -.5), curl=(.6, .6), elbow=((1, .5, .3), (-1, .5, .3)))
        e2 = [(2.9 + .15 * sin(2 * t), -1.4, lerp(4, 7.6, rs) + .2 * sin(3 * t)), (-2.9 - .15 * sin(2 * t), -1.4, lerp(4, 7.7, rs) + .2 * sin(3 * t + 1))]; bn.put(t, s, e2, T0)
        drive(n, B, head=(-1.3 * ss(.3, .5, t), -.2, .06 * sin(26 * t))); n.face(open=.6 + .4 * rg, wide=.4, brow=(1.2, -1.2), look=(-.7, .5), eye=1.5, lid=0); d.pose(DASH(B), curl=1, blink=1); snore(bb, d, t)
        du.put(t, lambda i, q: None if close else (T0 + i * .08, (q.x * .8, 1. + q.y * .3, .5 + i * .2), (2.5 * cos(i * 1.7), 2.5 * sin(i * 1.7), 1.2))); c = ss(0, 5., t); pu = ss(3.45, 4.0, t); q = shake(t, 3.55, .16, 2.2); cam(V((lerp(-2.6, 1.3, c), lerp(-9.8, -8.6, c) + .6 * pu, lerp(1.2, 2.4, c) + .8 * pu)) + q, V((0, 0, lerp(4.3, 5.3, ss(.5, 3, t)) + .55 * pu)) + q, 26 + 4 * pu, .05 * sin(t))
        if close: z_ = ss(0, 1.4, t0_); cam(V((-.55, lerp(-4.7, -3.7, z_), 5.75)) + q * .5, V((0, -.6, lerp(6.72, 6.80, z_))) + q * .5, 30, -.05 + .015 * sin(47 * t))
    if close: fill(HOT, 260, (-2.6, -5, 5.2), (0, -1, 6.8), 1.); return 1.4, pose
    return 3.5, pose
# 13 --- the only one who slept through it --------------------------------------------------
def wake():
    night(moon=(-10, 60, 24)); hills(); tr = Truck(cone=False, lamp=0.); n = Nico(); d = Pulga(); bb = bubble(); s = Silbon(); fill(HOT, 40, (-1.9, -2.6, 2.4), (0, .4, 1.7), 1.); fill(ICE, 50, (3, .2, 2.6), (.3, .5, 1.7), 1.); PO = 1.12
    def pose(t):
        B = T((0, 0, 0)) @ R('Y', .10 * sin(2.4 * t)); tr.put(B @ S(K), cab=1.2, on=0); sl_ = inn(.35, .85, t); hit = spring(t - .86, 3, 6); aw = ss(PO, PO + .08, t); dx = .0 + .56 * sl_ ; tu = ss(1.65, 1.9, t); D = B @ T((-.42 + dx * .55, -.20 - .02 * sl_ - .12 * aw - .20 * tu, 1.64 + .07 * aw)) @ R('Z', lerp(-.45, .30, aw) + 2.75 * tu)
        d.pose(D, curl=1 - aw, blink=1 - aw + ss(1.36, 1.41, t) * (1 - ss(1.43, 1.5, t)), ear=.4 * hit - .35 * spring(t - PO, 3, 5) + .2 * (1 - tu), head=(0, -.10 * tu, .35 * ss(1.95, 2.1, t)), look=(0, .3), eye=1.12, tail=.0); snore(bb, d, t, PO)
        drive(n, B, head=(-1.1 + .9 * ss(1.2, 1.4, t), 0, .04 * sin(33 * t)), side=.05); n.face(open=.75 - .45 * ss(1.2, 1.5, t), wide=.4, brow=(1.1, -1.1), look=(-.6, -.2 * ss(1.2, 1.4, t)), eye=1.45, lid=0)
        loc(s, T((0, 4.4, 0)), (0, 2, -.6), (0, 1.2, 1.0), (0, .0, 2.05 + .06 * sin(3 * t)), R('Y', .1 * sin(2 * t)), ((1.6, -.6, .8), (-1.6, -.6, .8)), ((.5, 2, -4), (-.5, 2, -4)), open=.75 + .1 * sin(20 * t), smile=1.1, wide=.8, eye=1.5, lid=.15); cam((-.42, lerp(-2.05, -1.75, ss(0, 2.6, t)), 1.92), (-.10, .4, 1.80), 31, .10 * sin(2.4 * t))
    return 2.6, pose
# 14 --- one very small bark -----------------------------------------------------------------
def bark():
    night(moon=(12, 50, 26), sun=(.3, .6, -.6), fogd=.014); hills(); tr = Truck(cone=False, lamp=0., chili=True); d = Pulga(); s = Silbon(); fill(HOT, 210, (-2.6, .9, 4.0), (0, 4.2, 2.7), .9); fill(HOT, 14, (-2.0, -1.6, 3.8), (0, .5, 2.4), .8); fill(ICE, 120, (4, 5, 4.5), (0, 3, 2.6), 1.5); Bk = (.42, .72, 1.75, 1.95, 2.15)
    def pose(t):
        B = R('Y', .04 * sin(2 * t)); tr.put(B @ S(K), on=0); k = max([math.exp(-14 * (t - b)) for b in Bk if t >= b] or [0]); D = B @ T((.05, .55, 1.86 * K + .235 + .05 * k)) @ R('Z', pi - .30 - .1 * k); d.pose(D, jaw=k, head=(.05, -.10 - .25 * k, 0), ear=-.15 - .2 * k, brave=1, tail=.3 * sin(14 * t))
        f1, f2 = ss(.44, .60, t), ss(1.76, 1.86, t); con = f1 * (1 - f2); hit = spring(t - .44, 2.4, 4) + spring(t - 1.76, 2.4, 4); y = 4.25 + .35 * f1 + .9 * f2; sk = .03 * sin(60 * t) * f2
        loc(s, T((sk, y, 0)), (0, 2, .4), (0, 1.3, 1.9), (.05, .25, 2.95 + .15 * f2 + .06 * hit), R('Y', .28 * con) @ R('X', .02 - .22 * f2), ((1.55, -.5 + .3 * f2, 2.2 + 1.2 * f2), (-1.55, -.5 + .3 * f2, 2.2 + 1.2 * f2)), ((.5, 2, -4), (-.5, 2, -4)), open=lerp(.85, .10, f1) + .55 * f2, smile=lerp(1.1, -.6, f1), wide=lerp(.8, -.1, f1), eye=lerp(1.2, 1.1, f1) + .75 * f2, lid=lerp(.12, .22, f1) - .22 * f2, look=(0, -.5), curl=(.3, .3), spread=(1.4, 1.4))
        c = ss(0, 2.7, t); cam((-.75, lerp(-1.75, -1.5, c), 2.62), (.02, 2.2, 2.66), 34, .02 * sin(2 * t))
    return 2.7, pose
# 15 --- forty kilos of chili ------------------------------------------------------------------
def pour():
    night(moon=(-7, 50, 24), moon_r=9, sun=(-.2, -.75, -.5), fogd=.012); llano(palms=(), fence=False, y0=-2); tr = Truck(cone=False, chili=False); s = Silbon(); fill(HOT, 300, (5, -6, 5), (0, 0, 6.5), 1.5); fill(ICE, 400, (-3, 7, 9), (0, 0, 6.5), 2.); r = random.Random(5); me = chili_me(); rd, gr = mat("#E0180C", .16, coat=1.), mat("#3E8A2A", .5)
    ch = [(Prop([(me, rd, S(1)), (capsule(.012, .05, 8), gr, T((0, 0, -.01)) @ R('X', pi))]), r.uniform(-.55, .55), r.uniform(1.1, 2.2), r.uniform(.15, .45), r.uniform(.05, 1.35), r.uniform(0, 6), r.uniform(-6, 6)) for _ in range(190)]
    mouth = V((0, -.62, 6.02))
    def pose(t):
        a = ss(0, .35, t); q = sin(40 * t) * .03 * (t < .5); B = T((q, -.72, 6.55 + .10 * (1 - a))) @ R('X', -.95 - .10 * a) @ T((0, -2.35 * K, -.75 * K)); g = ss(1.55, 1.75, t); sl_ = lambda b: inn(b, b + .55, t); fr = []
        for i, (_, m) in enumerate(tr.crate): u = sl_(.12 + .10 * (i % 2) + .05 * i); fr.append(B @ S(K) @ T((0, .62 * u * (i > 1) * .3, .02 * u)) @ m)
        tr.put(B @ S(K), on=0, crates=2, free=fr); hs = [B @ V((sx * 1.0 * K, 1.0 * K, .75 * K)) for sx in (1, -1)]
        loc(s, S(1), (0, .9, 3.7), (0, .75, 5.3), (0, .30, 5.75), R('X', -1.02 + .12 * g + .03 * sin(20 * t)), hs, ((.75, .4, 0), (-.75, 1.1, 0)), open=1.35 * (1 - .75 * g), wide=.7, smile=.1, eye=1.7, lid=0., look=(0, .6), curl=(.7, .7), elbow=((1, .8, 0), (-1, .8, 0)), hat=T((0, .30, 5.75)) @ R('X', -1.75) @ T((0, .10, .28)))
        mo = s.H @ V((0, -.22, -.42))
        for o, x, y, z, t0, an, w in ch:
            st = B @ S(K) @ V((x, y, .95 + z * .6)); ed = B @ S(K) @ V((x * .55, 2.42, 1.20 + z * .5)); u = (t - t0 * .85) / .42
            if u < 0: M = T(st)
            elif u < 1: M = T(st.lerp(ed, u * u))
            else: v = (u - 1) * .42; k = cl(v / .22); M = T(ed.lerp(mo, k) + V((x * .45 * (1 - k), 0, .10 * sin(pi * k)))) if v < .24 else None
            o.put(M @ R('Z', an) @ R('X', 1.4 + w * max(0, t - t0)) @ S(1.35) if M else ZERO)
        cam((5.2, -3.3, 5.7), (0, -.50, 6.2), 45, .06)
    return 1.9, pose
# 16 --- hot ------------------------------------------------------------------------------------
def burn():
    night(moon=(4, 46, 24), moon_r=10, sun=(-.1, -.7, -.65), fogd=.012); llano(palms=((-7, 8, 6.5), (7.5, 10, 7.)), fence=False, y0=-3); s = Silbon(); bn = Bones(); fill(HOT, 240, (-3, -7, 4.5), (0, 0, 6), 1.5); fill(ICE, 420, (4, 6, 9), (0, 0, 6), 2.); fl = light('POINT', "#FF6A1A", 0., .4); fire = Dust(110, "#FF5A00", .8, .5, .34, 2.0, 2., 1., seed=2, emit=1.5); core = Dust(60, "#FFC21A", .9, .30, .26, 1.6, 2., 1., seed=3, emit=2.2); st = Dust(30, "#D8E4E4", .6, .8, .22, 2., .8, 2., seed=7); F, X = 2.05, 3.55
    r = random.Random(3); fly_ = [(V((r.gauss(0, 1), r.gauss(-.6, 1), r.uniform(.2, 1.3))).normalized() * r.uniform(5, 12), r.uniform(-9, 9), r.uniform(-9, 9)) for _ in range(len(bn.o))]; fz = {}; flame(fire, '#FF4A00', '#FFB31A', 1.25); flame(core, '#FF9A10', '#FFF0A0', 1.6)
    ex = Dust(80, "#FF6A08", .85, .6, .75, 2.0, .5, 3., seed=9, emit=1.6); eb = Dust(40, "#4A4A50", .55, 1.5, 1.3, 2.2, .8, 2.5, seed=10); flame(ex, '#FF3A00', '#FFB020', 1.25); hatv = V((.5, -.8, 7.5))
    def pose(t):
        gu = ss(.45, .6, t) * (1 - ss(.75, .9, t)); red = ss(.75, 1.9, t); tr_ = sin(64 * t) * .035 * red; f = ss(F, F + .10, t) * (1 - ss(X - .1, X, t)); ld = ss(1.75, 2.0, t) * (1 - f); chew = sin(15 * t) * (t < .5); al = t < X
        hd = V((tr_, -.95 + .15 * ld, 6.75 + .12 * gu + .12 * ld)); hr = R('Y', .05 * tr_ * 20) @ R('X', .05 + .25 * ld - .42 * f)
        if al:
            loc(s, S(1), (tr_, .2, 3.75), (tr_, 0, 5.75 + .1 * ld), hd, hr, ((lerp(1.6, .55, red * (1 - f)) + .9 * f, -1.2, lerp(4.2, 5.7, red) + .5 * f), (-lerp(1.6, .55, red * (1 - f)) - .9 * f, -1.2, lerp(4.2, 5.7, red) + .5 * f)), ((.75, 0, 0), (-.75, 0, 0)), open=(.10 + .10 * chew) * (t < .5) + 1.4 * f, smile=.2 - .9 * red * (1 - f), wide=.5 * f, eye=1.1 + .9 * red + .15 * sin(40 * t) * red, lid=.22 * (1 - red), look=(.0, -.4 + .4 * red), glow=.42 * red + .35 * f + .12 * sin(30 * t) * red, curl=(.5, .5), hat=T(hd + V((0, .07, .55 + 1.1 * ss(1.6, 2.05, t) * 0 + .16 * abs(sin(22 * t)) * red * (1 - f)))) @ R('X', -.13 - .3 * f))
            e2 = [(2.7 + tr_ * 3, -1.4, 7.4), (-2.7 + tr_ * 3, -1.4, 7.4)]; bn.put(t + 6, s, e2, 0.); fz["m"] = [anim[o][FR[0]] for o in bn.o]
        else:
            s.hide(); put(s.hat.p[0][0], ZERO); u = t - X
            for o, M, (v, a, b) in zip(bn.o, fz.get("m") or [T((0, 0, 5))] * 99, fly_): put(o, T(M.translation + v * u + V((0, 0, -4.9 * u * u))) @ R('X', a * u) @ R('Z', b * u) @ M.to_3x3().to_4x4())
            s.hat.put(T(hatv + V((0, 0, 3.5 * u - 2.4 * u * u))) @ R('Z', 7 * u) @ R('X', .5 * sin(6 * u)))
        mo = V((tr_, -1.35, 6.45)); up = V((0, -.75, .62))
        fire.put(t, lambda i, q: (F + .04 + i * .0137, mo, up * 11 + q * .9) if F + i * .0137 < X else None); core.put(t, lambda i, q: (F + .02 + i * .03, mo, up * 9 + q * .4) if F + i * .03 < X else None)
        st.put(t, lambda i, q: (1.0 + i * .034, hd + V(((.36 if i % 2 else -.36), .05, .1)), ((3.2 if i % 2 else -3.2), 0, .9 + q.z * .3)) if i * .034 < 1.05 else None)
        ex.put(t, lambda i, q: (X - .02 + (i % 5) * .02, (q.x * .3, 0, 5. + q.z * .7), q.normalized() * (9 + 8 * abs(q.x)))); eb.put(t, lambda i, q: (X + .06 + (i % 7) * .03, (q.x * .3, 0, 5. + q.z * .8), q.normalized() * 8)); put(fl, T(mo + up * 1.6)); val(fl.data, "energy", 1500. * f * (1 + .3 * sin(50 * t)) + 5200 * math.exp(-7 * max(0, t - X)) * (t >= X))
        c = ss(0, 2., t); q = shake(t, F, .10, 1.2) + shake(t, X, .30, 3.5); pb = ss(F - .05, F + .25, t); cam(V((lerp(-.7, -2.8, pb), lerp(lerp(-5.4, -4.5, c), -9.6, pb), lerp(6.1, 3.4, pb))) + q, V((0, lerp(-.8, -1.2, pb), lerp(6.62, 6.2, pb))) + q, lerp(36, 27, pb), .06 * pb)
    return 4.4, pose
# 17 --- down again --------------------------------------------------------------------------------
def land():
    night(moon=(9, 62, 19)); llano(y0=-8); tr = Truck(chili=False, cone=False); n = Nico(); d = Pulga(); hat = Silbon(whistle=False); du = Dust(40, "#8A7660", .42, 1.3, .8, 1.9, .2, seed=12); fill(HOT, 200, (-3, -7, 3.5), (0, 0, 1.6), 2.); m = skin("#EDE3C8", "#C9B88E", .5, 6., .2, .2); r = random.Random(8); bs = [(add(bmesh_bone(), m), r.uniform(-3.4, 3.4), r.uniform(-3.8, 3), r.uniform(.35, 1.5), r.uniform(-9, 9), r.uniform(0, 3)) for _ in range(38)]; L = .42; Hh = 1.75
    def pose(t):
        z = max(0, 4.9 * (L * L - t * t) * 1.6) if t < L else .30 * abs(sin(pi * cl((t - L) / .36))) * (t < L + .36); sq = 1 - .20 * math.exp(-9 * max(0, t - L)) * (t >= L) * cos(16 * (t - L)); B = T((0, .6, z)) @ R('X', -.18 * (1 - ss(L - .1, L, t)) + .10 * spring(t - L, 2, 5)) @ R('Y', .05 * spring(t - L, 2.7, 4)); tr.put(B @ S(K), squash=sq, on=.35 + .65 * (sin(40 * t) > 0) if t < 1.1 else 1.)
        cu = ss(1.0, 1.2, t); lf = ss(1.35, 1.6, t); hg = ss(2.4, 2.7, t); drive(n, B, lift=.10 * spring(t - L, 2.5, 5), head=(.55 * lf * (1 - hg) + .35 * hg, -.05, .15 * hg), arms=((.17, -.60, .71), (-.17, -.60, .71)) if t < 1.3 else ((.17, -.60, .71), (-.45 - .1 * hg, -.60, .85)))
        n.face(open=.6 * (1 - lf) + .35 * lf * (1 - .5 * hg), wide=.4, smile=1. * lf, brow=(.9 - .5 * lf, -.9 + .8 * lf), look=(-.6 * lf, -.1), eye=1.45 - .3 * lf, lid=.1 * lf, blink=(1 - ss(L + .3, L + .5, t)) * (t > L - .1) + ss(1.05, 1.1, t) * (1 - ss(1.12, 1.18, t)))
        bk = max([math.exp(-14 * (t - b)) for b in (.95, 1.25) if t >= b] or [0]); d.pose(B @ T((-.36, -.32, 1.52 + .235 + .05 * bk)) @ R('Z', .05), jaw=bk + .35 * lf, brave=1 - lf, head=(-.3 * hg, -.2 * bk, .25 * hg), tail=.6 * sin(22 * t) * lf, ear=-.1 + .15 * lf)
        hat.hide(); u = t - Hh; hz = 1.86 * K + .32; fall = max(0, -u) * 2.0; hat.hat.put(B @ T((.25 * sin(3 * u) * (u < 0), .30, hz + fall + .05 * abs(spring(u, 3, 6)))) @ R('Y', .25 * cos(3 * u) * (u < 0) + .06 * spring(u, 3, 5)) @ R('Z', 1.5 * u * (u < 0)) @ S(1.08))
        for o, x, y, t0, w, a in bs:
            zz = 4.9 * (t0 * t0 - t * t) + 5 * (t0 - t) if t < t0 else .25 * abs(sin(pi * cl((t - t0) / .3))) * (t < t0 + .3); on = abs(x) < 1.1 and -1.6 < y < 3; x_ = x + (1.6 * (1 if x > 0 else -1) if on else 0); k = ss(t0, t0 + .3, t); put(o, T((x_, y, .06 + zz)) @ R('Z', a) @ R('X', pi / 2 + w * (t0 + .3 - t) * (1 - k)) @ S(.9, .9, .55))
        du.put(t, lambda i, q: (L + (i % 4) * .02, (q.x * .6, .6 + q.y * .9, .15), (q.x * 3.4 + (2 if q.x > 0 else -2), q.y * 2.4, .5))); q = shake(t, L, .13, 4); c = ss(.6, 3.2, t); cam(V((lerp(-1.6, -.9, c), lerp(-6.6, -3.9, c), lerp(1.4, 1.95, c))) + q, V((0, .5, lerp(1.9, 2.05, c))) + q, 32, -.02)
    return 3.3, pose
# 18 --- are you still hearing it? ---------------------------------------------------------------------
def quiet():
    tr, n, d, bb = cabset(moon=(-11, 62, 20)); s = Silbon(); s2 = Silbon(whistle=False); E = 6.05; fill(HOT, 16, (-.8, -2.3, 1.3), (0, -.7, 2.0), .3)
    def pose(t):
        bo = .012 * sin(23 * t) + .008 * sin(37 * t); B = T((0, 0, bo)) @ R('Y', .008 * sin(11 * t)); tr.put(B @ S(K), steer=.05 * sin(2 * t), cab=1.2 - .55 * ss(4.0, 5.2, t)); a = ss(.75, .85, t); re = ss(1.45, 1.75, t); th = ss(3.3, 3.8, t); fr = ss(4.6, 4.9, t); hum = sin(8 * t) * (1 - a)
        drive(n, B, head=(-.35 * re * (1 - th) + .02 * sin(50 * t) * fr, -.05 * a + .10 * re * (1 - th), .10 * hum + .08 * re * (1 - th)), lift=.05 * spring(t - .75, 2.5, 5)); n.face(open=.12 * a * (1 - re) + .16 * fr, small=.5 * a * (1 - re) + .55 * th * (1 - fr) + .2 * fr, smile=(.8 * (1 - a) + 1.0 * re * (1 - th)), wide=.25 * re * (1 - th), brow=(.9 * a * (1 - re) + .2 * re + .9 * fr, -.8 * a * (1 - re) - .9 * th), look=(-.5 * re * (1 - th) + .75 * ss(3.9, 4.1, t) * (1 - ss(4.6, 4.7, t)) - .0, .30 * fr), eye=1.05 + .3 * a * (1 - re) + .42 * fr, lid=.25 * (1 - fr) * (1 - a * (1 - re)), blink=ss(2.4, 2.46, t) * (1 - ss(2.48, 2.55, t)) + ss(4.2, 4.25, t) * (1 - ss(4.27, 4.35, t)))
        aw = ss(4.35, 4.45, t); d.pose(B @ T((-.42, -.20, 1.64 + .10 * aw)) @ R('Z', -.45), curl=1 - aw, blink=1 - aw, eye=1.1, ear=.3 * aw, look=(0, .2 + .7 * ss(E - .1, E, t)), head=(1.5 * ss(4.7, 4.95, t) * (1 - ss(5.5, 5.65, t)), -.25 * ss(E, E + .1, t), 0)); snore(bb, d, t, 4.35)
        r_ = ss(3.5, 4.5, t) * (1 - ss(5.15, 5.35, t)); loc(s, T((.02, 3.75, 0)), (0, 2, -.8), (0, 1.0, .5), (0, 0, lerp(.1, 1.60, r_)), R('Y', .22 * ss(4.4, 4.9, t)), ((1.5, -.6, -.2), (-1.5, -.6, -.2)), ((.5, 2, -5), (-.5, 2, -5)), open=.05, smile=1.1, wide=.7, eye=1.15, lid=.25)
        u = t - E; dp = out(0, .16, u); lu = inn(.22, .62, u); hz = lerp(4.6, 1.93, dp) + .10 * spring(u - .1, 3, 7); s2.pose((-.17, 1.6, 7.5), (-.17, .4, 5.4), (-.17, lerp(-.78, -1.62, lu), hz), R('Y', pi - .10 * (1 - lu)), ((1.6, -.5, 4.2 - 1.2 * dp), (-1.6, -.5, 4.2 - 1.2 * dp)), ((.8, 2.2, 9), (-.8, 2.2, 9)), open=.35 + .9 * lu + .05 * sin(60 * t), smile=1.1, wide=.8, eye=1.3 + .3 * lu, lid=.15, hat_on=False)
        for o, _ in s2.hair.p: put(o, ZERO)
        c = ss(0, 6., t); q = shake(t, E + .1, .05, 5); cam((lerp(-.30, -.17, c) + q.x, lerp(-2.75, -2.1, c) - .85 * out(E, E + .14, t), 1.98 + q.z), (lerp(.02, -.02, c), .4, lerp(1.86, 1.90, c)), 32, .012 * sin(2 * t))
    return 6.7, pose
# 20 ---- two seconds of the next rule: the woman with the mask (Kuchisake-onna, Japan) ----------
def ona_face(p):
    q = p.mir(); d = join(.14, ball(p.at(0, .05, .14), .27, .29, .31), rod(p, (0, -.06, -.02), (0, -.12, -.22), .185, .085)); d = join(.05, d, ball(q.at(.13, -.19, -.03), .07, .06, .05)); d = join(.05, d, rod(p, (0, -.24, .08), (0, -.285, -.02), .022, .034))
    d = cut(.07, d, ball(q.at(.115, -.29, .10), .075, .07, .05)); return join(.08, d, rod(p, (0, .05, -.2), (0, .08, -.62), .085, .10))
def ona_mask(p):
    f = join(.14, ball(p.at(0, .05, .14), .27, .29, .31), rod(p, (0, -.06, -.02), (0, -.12, -.22), .185, .085), rod(p, (0, -.24, .06), (0, -.285, -.02), .03, .05)); pl = .007 * np.sin(p.z * 95); sh = np.abs(f - .028 - pl) - .009
    return cut(.01, np.maximum(np.maximum(sh, p.y + .02), np.maximum(p.z - .035 + .25 * p.x ** 2, -.335 - p.z)), ball(p.at(0, 2, 0), .01))
def ona_hair(p):
    a = np.arctan2(p.x, -p.y + .06); cap = ball(p.at(0, .08, .17), .335, .345, .335); fall = np.maximum(np.sqrt((p.x / 1.05) ** 2 + (p.y - .13) ** 2) - .30 - .05 * sm(.1, -1.1, p.z), np.maximum(p.z - .2, -1.15 - p.z)); d = join(.08, cap, fall); d = d + .009 * np.sin(a * 46 + 2 * np.sin(p.z * 5)) + .006 * np.sin(a * 23 + 1)
    w = .150 + .035 * np.sin(p.z * 6) + .10 * sm(.25, .42, -p.z + .0) ; part = np.maximum(np.abs(p.x + .012) - w * sm(.44, .24, p.z), p.y - .02); return cut(.035, d, np.maximum(part, -(p.y + 1.)))
def ona_coat(p):
    q = p.mir(); d = join(.22, rod(q, (0, .10, -.72), (.42, .12, -.86), .17, .16), ball(p.at(0, .10, -1.35), .50, .32, .75)); c = np.maximum(np.abs(np.sqrt((p.x / 1.1) ** 2 + (p.y - .06) ** 2) - .20 - .22 * (p.z + .62)) - .018, np.abs(p.z + .52) - .15); c = cut(.02, c, np.maximum(np.abs(p.x) - .06 - .5 * np.maximum(0, p.z + .62), p.y)); return join(.03, d, c)
def blade_(p): return np.maximum(np.maximum(np.abs(p.y) - .008, np.abs(p.x - .012) - .030 * (1 - sm(.15, .62, p.z)) - .003), np.maximum(-p.z - .02, p.z - .62)) * .7
def handle_(p): return join(.03, rod(p, (0, 0, 0), (-.02, 0, -.13), .017), ring(P(p.x + .055, p.z + .22, p.y), .062, .017))
def nextone():
    night(moon=None, fogd=.05, fogc="#3A1420", top="#0A0610", amb=.5, stars=False, power=.25); fill("#FF3A2A", 170, (2.6, 2.4, 2.8), (0, 0, 1.4), 1.2); fill("#CFE4FF", 62, (-1.5, -2.6, 2.9), (0, 0, 1.5), .8); fill("#FF5A3A", 60, (-2.8, 1.6, 1.4), (0, 0, 1.2), 1.)
    sk = skin("#E9DDD2", "#D3BDB4", .45, 5., .06, .25, .1); hr = mat("#07070B", .28, coat=.7); H = [add(cm(ona_face, (-.4, -.45, -.75), (.4, .45, .55), .0125), sk), add(cm(ona_mask, (-.4, -.45, -.45), (.4, .1, .15), .007), mat("#F4F6F8", .75)), add(cm(ona_hair, (-.5, -.45, -1.2), (.5, .6, .6), .0125), hr)]; co = add(cm(ona_coat, (-.8, -.5, -2.0), (.8, .6, -.3), .02), skin("#A8121C", "#6E0A16", .6, 4., .2, .1))
    ey = [add(sphere(32), mat("#F7F4EE", .12, coat=1.)) for _ in "12"]; pu = [add(sphere(24), mat("#0A0508", .1, coat=1.)) for _ in "12"]; ld = [add(sphere(32), sk) for _ in "12"]; st = mat("#DDE4EA", .16, metal=1.); bl = [Prop([(cm(blade_, (-.08, -.03, -.05), (.1, .03, .66), .005), st, S(1)), (cm(handle_, (-.16, -.05, -.32), (.06, .05, .05), .006), mat("#1A1A20", .3, coat=.6), S(1))]) for _ in "12"]; hd = add(cm(sil_palm, (-.25, -.15, -.15), (.25, .15, .45), .0125), sk); W = V((0, 0, 1.55)); slv = add(capsule(.115, .62, 24), skin("#A8121C", "#6E0A16", .6, 4., .2, .1)); rd = mat("#B00012", .35, coat=.4); st_ = []
    for i in range(41):      # her smile soaks through the mask, from the middle to the ears
        x = -.205 + i * .41 / 40; z = -.165 + 2.3 * x * x; ys = np.linspace(-.45, .0, 900); f = ona_mask(P(np.full(900, x), ys, np.full(900, z))); k = int(np.argmax(f < 0)); st_.append((add(sphere(12), rd), V((x, ys[k], z)), abs(x) / .205))
    def pose(t):
        tl = .24 * ss(.25, 1.35, t); br = .008 * sin(3 * t); M = T(W + V((0, 0, br))) @ T((0, .1, -.5)) @ R('Y', tl) @ T((0, -.1, .5)) @ R('X', .06); [put(o, M) for o in H]; put(co, T(W + V((0, 0, br * .5)))); wd = ss(1.35, 1.5, t); lo = .62 - .62 * ss(.35, .8, t)
        for i, sx in enumerate((-1, 1)):
            e = M @ T((sx * .112, -.200, .098)); put(ey[i], e @ S(.058 + .008 * wd)); put(pu[i], e @ T((-.012 * sin(tl), -.047 - .007 * wd, 0)) @ S(.027 - .009 * wd, .014, .027 - .009 * wd)); put(ld[i], e @ T((0, .004, .012 + .020 * wd)) @ R('X', -.95 + .5 * lo - .25 * wd) @ S(.064 + .006 * wd, .064 + .006 * wd, .030))
        for o, p, k in st_: g_ = ss(1.15 + .45 * k, 1.35 + .45 * k, t); put(o, M @ T(p) @ S(.012, .006, (.017 - .007 * k) * (1 + .3 * sin(k * 40))) @ S(g_) if g_ > .01 else ZERO)
        up = out(.85, 1.25, t); op = .30 * ss(1.0, 1.2, t) * (1 - ss(1.62, 1.68, t)); C = T((.43, -.40, lerp(.35, 1.10, up))) @ R('Y', -.16) @ R('Z', .15); bl[0].put(C @ R('Y', op)); bl[1].put(C @ T((0, .012, 0)) @ S(-1, 1, 1) @ R('Y', op)); put(hd, C @ T((.02, .05, -.36)) @ S(.62)); h_ = (C @ V((.03, .06, -.42))); e_ = V((.58, .12, .62 + .1 * up)); put(slv, T(h_) @ (e_ - h_).to_track_quat('Z', 'Y').to_matrix().to_4x4())
        c = ss(0, 2.4, t); cam((lerp(-.12, .0, c), lerp(-2.45, -1.80, c), 1.56), (lerp(.04, .06, c), 0, lerp(1.50, 1.54, c)), 32, -.03 + .03 * c)
    return 2.4, pose
SHOTS = dict(hook=hook, cab=cab, far=far, stall=stall, trunks=trunks, bone=bone, reveal=reveal, scream=scream, key=key, chase=chase, grab=grab, monster=monster, roar=lambda: monster(True), wake=wake, bark=bark, pour=pour, burn=burn, land=land, quiet=quiet, nextone=nextone)
def run(out="/home/user/bl/silbon"):
    mode, name = sys.argv[1:3]; dur, pose = SHOTS[name](); s = bpy.context.scene; E = os.environ.get
    ts = [float(x) for x in sys.argv[3].split(",")] if mode == "still" else None; n = round(dur * 24)
    fr = list(enumerate(ts)) if ts else [(f, max(0, f / 24)) for f in range(-1, n + 1)]
    for f, t in fr: FR[0] = f + 1; pose(t)
    bake_all(); fogify(); s.view_settings.view_transform = E('VT', 'Standard'); kit.quality(int(E("PCT", 30 if ts else 67)), int(E("SPP", 8))); s.cycles.adaptive_threshold = .04
    if "TH" in os.environ: s.render.threads_mode = 'FIXED'; s.render.threads = int(E("TH"))
    if ts:
        os.makedirs("/tmp/rule", exist_ok=True)
        for f, t in fr: s.frame_set(f + 1); s.render.filepath = f"/tmp/rule/{name}_{t:05.2f}.jpg"; bpy.ops.render.render(write_still=True)
        return
    od = E("OUT", out); os.makedirs(f"{od}/{name}", exist_ok=True); s.render.use_motion_blur = 'NOBLUR' not in os.environ; s.render.motion_blur_shutter = .4
    for f in range(0, n, int(E("STEP", 1))):
        p = f"{od}/{name}/{f:04d}.jpg"
        if os.path.exists(p): continue
        t_ = __import__('time').time(); s.frame_set(f + 1); s.render.filepath = p[:-4] + ".tmp.jpg"; bpy.ops.render.render(write_still=True); os.replace(p[:-4] + ".tmp.jpg", p); 'TIME' in os.environ and print('T', f, round(__import__('time').time() - t_, 1), flush=True)
    print("DONE", name)
if __name__ == "__main__": run()
