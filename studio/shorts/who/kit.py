"""Pin people and their town: a small Blender kit. Every object is moved by a matrix, once per frame."""
import bpy, bmesh, math, random, os, sys
import numpy as np
from mathutils import Matrix, Vector, Quaternion, Euler
from PIL import Image, ImageDraw
T = Matrix.Translation
V = Vector
def R(ax, a): return Matrix.Rotation(a, 4, ax)
def S(x, y=None, z=None):
    y = x if y is None else y; z = x if z is None else z
    return Matrix.Diagonal((x, y, z, 1))
def cl(x, a=0., b=1.): return max(a, min(b, x))
def ss(a, b, t): t = cl((t - a) / (b - a)); return t * t * (3 - 2 * t)
def lerp(a, b, k): return a + (b - a) * k
def out(a, b, t): t = cl((t - a) / (b - a)); return 1 - (1 - t) ** 3
def inn(a, b, t): t = cl((t - a) / (b - a)); return t * t
def spring(t, f=3., d=6.): return 0 if t < 0 else math.exp(-d * t) * math.sin(2 * math.pi * f * t)

def lin(h):
    if not isinstance(h, str): return h
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    return tuple(x / 12.92 if x < .04045 else ((x + .055) / 1.055) ** 2.4 for x in c) + (1,)
_m = {}
def mat(col, rough=.42, metal=0., emit=0., coat=.25, alpha=1., img=None):
    k = (col, rough, metal, emit, coat, alpha, img)
    if k in _m: return _m[k]
    m = bpy.data.materials.new("m"); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]; i = b.inputs
    i["Base Color"].default_value = lin(col); i["Roughness"].default_value = rough; i["Metallic"].default_value = metal
    i["Coat Weight"].default_value = coat; i["Coat Roughness"].default_value = .15; i["Alpha"].default_value = alpha
    if emit: i["Emission Color"].default_value = lin(col); i["Emission Strength"].default_value = emit
    if img:
        n = m.node_tree.nodes.new("ShaderNodeTexImage"); n.image = bpy.data.images.load(img); n.extension = 'EXTEND'
        m.node_tree.links.new(n.outputs["Color"], i["Base Color"])
    m.cycles.emission_sampling = "NONE"; _m[k] = m; return m

def smoke(col, dens=.8):
    """soft-edged puff: solid when seen head on, gone at the rim"""
    k = ("smoke", col, dens)
    if k in _m: return _m[k]
    m = mat(col, 1., coat=0, alpha=.999); del _m[(col, 1., 0., 0., 0, .999, None)]; n = m.node_tree; w = n.nodes.new("ShaderNodeLayerWeight"); w.inputs[0].default_value = .5
    r = n.nodes.new("ShaderNodeMapRange"); r.inputs[1].default_value = .25; r.inputs[2].default_value = .95; r.inputs[3].default_value = dens; r.inputs[4].default_value = 0.; r.interpolation_type = 'SMOOTHSTEP'
    b = n.nodes["Principled BSDF"]; n.links.new(w.outputs["Facing"], r.inputs[0]); n.links.new(r.outputs[0], b.inputs["Alpha"]); b.inputs["Emission Color"].default_value = lin(col); b.inputs["Emission Strength"].default_value = .25; _m[k] = m; return m
_g = {}
def _bm(key, f):
    if key in _g: return _g[key]
    me = bpy.data.meshes.new(str(key[0])); b = bmesh.new(); f(b); b.to_mesh(me); b.free()
    me.materials.append(None)
    for p in me.polygons: p.use_smooth = True
    _g[key] = me; return me
def sphere(n=40): return _bm(("sph", n), lambda b: bmesh.ops.create_uvsphere(b, u_segments=n, v_segments=n // 2, radius=1))
def puff(k=0):
    """a lump of dust: bumpy like a cauliflower, not a marble"""
    r = random.Random(k); c = [V((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1))).normalized() for _ in range(16)]
    def f(b):
        bmesh.ops.create_icosphere(b, subdivisions=4, radius=1)
        for v in b.verts: n = v.co.normalized(); v.co = n * (.74 + .30 * max(math.exp(-(1 - n.dot(q)) * 9) for q in c))
    return _bm(("puff", k), f)
def dbone(L, r):
    """a cartoon bone from 0 to L along z"""
    L, r = round(L, 3), round(r, 3)
    def f(b):
        bmesh.ops.create_cone(b, segments=20, radius1=r, radius2=r, depth=L, matrix=T((0, 0, L / 2)))
        for z in (0, L):
            for x in (-1, 1): bmesh.ops.create_uvsphere(b, u_segments=20, v_segments=12, radius=r * 1.35, matrix=T((x * r * .95, 0, z)))
    return _bm(("dbone", L, r), f)
def cyl(n=40, r2=1.):
    me = _bm(("cyl", n, r2), lambda b: bmesh.ops.create_cone(b, cap_ends=True, segments=n, radius1=1, radius2=r2, depth=1))
    for p in me.polygons: p.use_smooth = abs(p.normal.z) < .9
    return me
def box(x, y, z, r=.03, seg=3):
    x, y, z = round(x, 3), round(y, 3), round(z, 3)
    def f(b):
        bmesh.ops.create_cube(b, size=1); bmesh.ops.scale(b, vec=(x, y, z), verts=b.verts)
        q = min(r, .49 * min(x, y, z))
        if q > 1e-4: bmesh.ops.bevel(b, geom=b.edges[:], offset=q, segments=seg, profile=.5, affect='EDGES')
    me = _bm(("box", x, y, z, r, seg), f)
    if r < .06:
        for p in me.polygons: p.use_smooth = False
    return me
def mesh(key, vs, fs, uv=None, smooth=True):
    if key in _g: return _g[key]
    me = bpy.data.meshes.new(str(key[0])); me.from_pydata([tuple(v) for v in vs], [], fs); me.materials.append(None)
    if uv is not None:
        l = me.uv_layers.new()
        for p in me.polygons:
            for li, vi in zip(p.loop_indices, p.vertices): l.data[li].uv = uv(p, vi)
    for p in me.polygons: p.use_smooth = smooth
    _g[key] = me; return me
def lathe(key, prof, n=72, m=90):
    """prof: [(r,z)..] smoothed by Catmull-Rom; uv: u=0.5 is the front (-y), v = height"""
    if key in _g: return _g[key]
    P = [np.array(p, float) for p in prof]; P = [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]; q = []
    for i in range(m + 1):
        s = i / m * (len(P) - 3); j = min(int(s), len(P) - 4); u = s - j; a, b, c, d = P[j:j + 4]
        q.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
    vs = []; z0, z1 = prof[0][1], prof[-1][1]
    for r, z in q:
        for k in range(n + 1):
            a = -math.pi / 2 + (k / n - .5) * 2 * math.pi; r_ = max(r, 0); vs.append((r_ * math.cos(a), r_ * math.sin(a), z))
    w = n + 1; fs = [(i * w + k, i * w + k + 1, (i + 1) * w + k + 1, (i + 1) * w + k) for i in range(m) for k in range(n)]
    return mesh(key, vs, fs, lambda p, vi: ((vi % w) / n, (q[vi // w][1] - z0) / (z1 - z0)))
def capsule(r, L, n=24):
    r, L = round(r, 4), round(L, 4)
    pr = [(r * math.sin(a), -r * math.cos(a)) for a in np.linspace(0, math.pi / 2, 9)] + [(r * math.cos(a), L + r * math.sin(a)) for a in np.linspace(0, math.pi / 2, 9)]
    vs = [(x * math.cos(k * 2 * math.pi / n), x * math.sin(k * 2 * math.pi / n), z) for x, z in pr for k in range(n)]
    fs = [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for i in range(len(pr) - 1) for k in range(n)]
    return mesh(("cap", r, L, n), vs, fs)

anim = {}      # object -> {frame: matrix}
FR = [0]
def add(me, m, M=None):
    o = bpy.data.objects.new("o", me); bpy.context.scene.collection.objects.link(o)
    if len(me.materials) and m is not None: o.material_slots[0].link = 'OBJECT'; o.material_slots[0].material = m
    if M is not None: o.matrix_world = M
    return o
ZERO = S(1e-4)
def put(o, M): anim.setdefault(o, {})[FR[0]] = M.copy()
def seg(o, a, b, L):
    d = b - a; l = max(d.length, 1e-5)
    put(o, T(a) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4() @ S(1, 1, l / L))
def bake():
    bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'
    for o, fr in anim.items():
        o.rotation_mode = 'QUATERNION'; last = None; ms = sorted(fr.items())
        same = all((fr[k] - ms[0][1]).to_3x3().median_scale < 1e-9 and (k_m := (fr[k].translation - ms[0][1].translation).length) < 1e-7 and max(abs(x) for r in (fr[k] - ms[0][1]) for x in r) < 1e-7 for k in fr)
        for f, M in (ms[:1] if same else ms):
            l, q, s = M.decompose()
            if last and last.dot(q) < 0: q = -q
            last = q; o.location, o.rotation_quaternion, o.scale = l, q, s
            if not same:
                for p in ("location", "rotation_quaternion", "scale"): o.keyframe_insert(p, frame=f)

def group(items, M):
    """static prop: items = [(mesh, mat, local matrix)]"""
    return [add(a, b, M @ c) for a, b, c in items]
class Prop:
    def __init__(s, items): s.p = [(add(a, b), c) for a, b, c in items]
    def put(s, M):
        for o, c in s.p: put(o, M @ c)

# ---------- people ----------
SKIN = ["#F2B38C", "#8A5236", "#D98E62", "#FFCFAE", "#5E3826"]
TEX = "/tmp/who_tex"; os.makedirs(TEX, exist_ok=True)
def cloth(name, base, draw=None):
    p = f"{TEX}/{name}.png"; im = Image.new("RGB", (2048, 1024), base); d = ImageDraw.Draw(im)
    if draw: draw(d)
    im.save(p); return p
def tux(d):   # u: 1024 is the front, v from the bottom (y flipped)
    d.rectangle((0, 760, 2048, 1024), fill="#15161C")
    d.polygon([(1024, 640), (880, 90), (930, 0), (1118, 0), (1168, 90)], fill="#FFFFFF")
    d.polygon([(1024, 660), (850, 150), (905, 60), (800, 230), (860, 300)], fill="#2C2E3A"); d.polygon([(1024, 660), (1198, 150), (1143, 60), (1248, 230), (1188, 300)], fill="#2C2E3A")
    for y in (330, 430, 530): d.ellipse((1012, y, 1036, y + 24), fill="#15161C")
    d.line((1024, 660, 1024, 1024), fill="#050608", width=6)
    for y in (700, 800): d.ellipse((1050, y, 1080, y + 30), fill="#050608")
def stripes(c):
    def f(d):
        for y in range(0, 1024, 150): d.rectangle((0, y, 2048, y + 70), fill=c)
    return f
def vest(d):
    d.rectangle((0, 0, 2048, 240), fill="#2F5FD0")
    for x in (700, 1330): d.rectangle((x - 40, 200, x + 40, 1024), fill="#E9F0F2")
    d.rectangle((0, 600, 2048, 680), fill="#E9F0F2"); d.line((1024, 200, 1024, 1024), fill="#9A3B00", width=10)
def suit(a, tie):
    def f(d):
        d.polygon([(1024, 520), (900, 0), (1148, 0)], fill="#FFFFFF"); d.polygon([(1024, 540), (990, 60), (1010, 0), (1038, 0), (1058, 60)], fill=tie)
        d.line((1024, 540, 1024, 1024), fill=a, width=8)
    return f

BODY = [(0, 0), (.20, .02), (.335, .15), (.385, .36), (.36, .58), (.27, .80), (.185, .98), (.155, 1.10), (.12, 1.2), (0, 1.24)]
GOWN = [(0, -.42), (.60, -.44), (.64, -.36), (.56, -.10), (.43, .18), (.33, .42), (.30, .55), (.29, .70), (.235, .84), (.17, .98), (.15, 1.10), (.12, 1.2), (0, 1.24)]
HEAD = [(0, -.14), (.13, -.12), (.165, -.03), (.215, .10), (.265, .24), (.265, .38), (.20, .50), (.09, .56), (0, .57)]
class Pin:
    """bowling-pin person. faces -Y. L is +x."""
    LEG = .5
    def __init__(s, skin=0, cloth_img=None, col="#E94F4F", hair=None, hat=None, nose=(.05, .17), gown=False, legs="#22242E", shoe="#15161C", brow="#3A2218", sleeve=None, eyes=1., tash=None, bow=None):
        s.skin = mat(SKIN[skin] if isinstance(skin, int) else skin, .5); s.gown = gown
        cm = mat("#FFFFFF" if cloth_img else col, .5, img=cloth_img)
        s.body = add(lathe(("gown",) if gown else ("body",), GOWN if gown else BODY), cm)
        s.head = add(lathe(("head",), HEAD), s.skin)
        w, k = mat("#FFFFFF", .15, coat=.6), mat("#0B0B10", .1, coat=1.)
        e = eyes
        s.ew = [add(sphere(), w) for _ in "12"]; s.ep = [add(sphere(24), k) for _ in "12"]; s.eg = [add(sphere(12), mat("#FFFFFF", .2, emit=1.)) for _ in "12"]; s.e = e
        s.br = [add(capsule(.022, .12), mat(brow, .6)) for _ in "12"]
        s.nose = add(capsule(nose[0], nose[1]), s.skin); s.nl = nose
        s.mo = add(sphere(), mat("#4A0D18", .4)); s.te = add(sphere(24), w); s.tg = add(sphere(24), mat("#E8657A", .4))
        a = np.linspace(math.pi * 1.12, math.pi * 1.88, 24); s.sm = add(tube(("smile",), [V((.13 * math.cos(x), 0, .13 * math.sin(x) + .1)) for x in a], .014), mat("#4A0D18", .5))
        s.L1, s.L2 = .36, .36; r = .058
        sl = sleeve or s.skin; s.arm = [[add(capsule(r, .36), mat(sl, .5) if isinstance(sl, str) else sl), add(capsule(r * .92, .36), mat(sl, .5) if isinstance(sl, str) else sl)] for _ in "12"]
        s.hand = [add(sphere(24), s.skin) for _ in "12"]; s.th = [add(capsule(.03, .05), s.skin) for _ in "12"]; s.fg = [[add(capsule(.03, .07), s.skin) for _ in range(3)] for _ in "12"]
        s.leg = [[add(capsule(.066, .28), mat(legs, .5)) for _ in "12"] for _ in "12"]; s.shoe = [add(sphere(24), mat(shoe, .2, coat=.8)) for _ in "12"]
        s.ex = []       # (object, bone, matrix)
        for me, m, M in (hair or []) + (hat or []): s.ex.append((add(me, m), "h", M))
        if tash:
            for sx in (-1, 1): s.ex.append((add(capsule(.03, .11), mat(tash, .6)), "h", T((sx * .012, -.275, .175)) @ R('Y', sx * 1.95)))
        if bow:
            for sx in (-1, 1): s.ex.append((add(sphere(20), mat(bow, .4)), "b", T((sx * .075, -.185, 1.03)) @ R('Y', sx * -.2) @ S(.07, .03, .05)))
            s.ex.append((add(sphere(16), mat(bow, .4)), "b", T((0, -.20, 1.03)) @ S(.028)))
    def attach(s, items, bone):
        for me, m, M in items: s.ex.append((add(me, m), bone, M))
    def pose(s, pos=(0, 0, 0), yaw=0, lean=(0, 0), sq=1., arms=((.5, -.1, .45), (-.5, -.1, .45)), feet=None, head=(0, 0, 0), mouth=(0, 0), smile=0, brow=(0, 0), look=(0, 0), blink=0, eye=1., root=None, hip=0., grip=0):
        root = root or T(pos) @ R('Z', yaw)
        B = root @ T((0, 0, s.LEG + hip)) @ R('X', lean[0]) @ R('Y', lean[1]); k = 1 / math.sqrt(sq)
        put(s.body, B @ S(k, k, sq)); nk = B @ T((0, 0, 1.12 * sq))
        H = nk @ R('Z', head[0]) @ R('X', head[1]) @ R('Y', head[2]); put(s.head, H); s.H, s.B, s.root = H, B, root
        for i, sx in enumerate((1, -1)):
            E = H @ T((sx * .095, -.205, .33)); z = max(.06, (1 - blink)) * eye
            put(s.ew[i], E @ S(.095 * s.e, .075, .125 * s.e * z))
            pz = .058 * s.e; lx, lz = look[0] * .045, look[1] * .06
            Pm = E @ T((lx * s.e, -.058 + .25 * (lx * lx + lz * lz) / .1, lz * s.e)); put(s.ep[i], Pm @ S(pz, .025, pz * 1.2 * min(1, z * 1.1)) if blink < .8 else ZERO)
            put(s.eg[i], Pm @ T((.02, -.02, .028)) @ S(.014) if blink < .5 else ZERO)
            put(s.br[i], H @ T((sx * .10, -.232 + .035 * max(0, brow[0]), .475 + brow[0] * .035 + .04 * (eye - 1))) @ R('Y', sx * (math.pi / 2 - .1 - brow[1] * .6)) @ T((0, 0, -.06)))
        put(s.nose, H @ T((0, -.235, .235)) @ R('X', math.pi / 2 + .12))
        mw, mh = mouth
        M = H @ T((0, -.205 + .02 * mh, .09 - .045 * mh))
        put(s.mo, M @ S(.05 + .085 * mw, .05, .015 + .11 * mh) if mh > .02 else ZERO)
        put(s.te, M @ T((0, -.022, (.015 + .11 * mh) * .72)) @ S((.05 + .085 * mw) * .62, .035, .025) if mh > .25 else ZERO)
        put(s.tg, M @ T((0, -.018, -(.015 + .11 * mh) * .55)) @ S((.05 + .085 * mw) * .6, .036, .035 * mh + .01) if mh > .25 else ZERO)
        put(s.sm, H @ T((0, -.215, .10)) @ R('X', .15) @ S(1, 1, smile if smile else 1) if mh <= .02 else ZERO)
        for i, sx in enumerate((1, -1)):
            a = B @ V((sx * .25, -.02, .82 * sq)); h = B @ V(arms[i]); e, h = ik(a, h, s.L1, s.L2, (B.to_3x3() @ V((sx * .8, .5, -.5))))
            seg(s.arm[i][0], a, e, .36); seg(s.arm[i][1], e, h, .36)
            d = (h - e).normalized(); Q = T(h + d * .05) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4()
            put(s.hand[i], Q @ S(.078, .065, .085)); put(s.th[i], Q @ T((sx * -.05, -.03, .0)) @ R('Y', sx * -.9))
            for j, fo in enumerate(s.fg[i]): put(fo, Q @ T(((j - 1) * .042, 0, .055)) @ R('Y', (j - 1) * .28 * (1 - grip)) @ R('X', grip * 1.2))
            if i == 0: s.QL = Q
            else: s.QR = Q
            f = V((sx * .16, 0, 0)) if feet is None else V(feet[i])
            a = B @ V((sx * .15, 0, .10)); g = root @ (f + V((0, 0, .10))); kn, g = ik(a, g, .28, .28, root.to_3x3() @ V((sx * .2, -1, 0)))
            seg(s.leg[i][0], a, kn, .28); seg(s.leg[i][1], kn, g, .28)
            put(s.shoe[i], T(g) @ (root.to_3x3().normalized().to_4x4()) @ T((sx * .02, -.06, -.035)) @ S(.095, .165, .072))
        for o, b, M in s.ex: put(o, {"h": H, "b": B @ S(k, k, sq), "L": s.QL, "R": s.QR}[b] @ M)
    def hide(s):
        for o in [s.body, s.head, s.nose, s.mo, s.te, s.tg, s.sm] + s.ew + s.ep + s.eg + s.br + s.hand + s.th + s.shoe + sum(s.arm, []) + sum(s.leg, []) + sum(s.fg, []) + [x[0] for x in s.ex]: put(o, ZERO)
def ik(a, h, l1, l2, hint):
    d = h - a; D = d.length; m = (l1 + l2) * 1.06
    if D > m: h = a + d * (m / D); d = h - a; D = m
    if D >= l1 + l2 - 1e-3: return a + d * .5, h
    x = (l1 * l1 - l2 * l2 + D * D) / (2 * D); y = math.sqrt(max(l1 * l1 - x * x, 0)); u = d.normalized(); p = hint - u * hint.dot(u)
    p = p.normalized() if p.length > 1e-5 else V((0, 0, 1)); return a + u * x + p * y, h
def tube(key, pts, r, n=12):
    if key in _g: return _g[key]
    vs = []; fs = []; N = len(pts)
    for i, p in enumerate(pts):
        d = (pts[min(i + 1, N - 1)] - pts[max(i - 1, 0)]).normalized(); q = d.to_track_quat('Z', 'Y')
        rr = r * (math.sin(math.pi * cl((i + .6) / (N + .2))) ** .25)
        vs += [p + q @ V((rr * math.cos(k * 2 * math.pi / n), rr * math.sin(k * 2 * math.pi / n), 0)) for k in range(n)]
    for i in range(N - 1): fs += [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for k in range(n)]
    fs += [tuple(range(n))[::-1], tuple((N - 1) * n + k for k in range(n))]
    return mesh(key, vs, fs)

def hair_cap(c, top=1.): return [(sphere(), mat(c, .6), T((0, .035, .36)) @ S(.285, .275, .255 * top))]
def bun(c): return hair_cap(c) + [(sphere(), mat(c, .6), T((0, .12, .64)) @ S(.13))]
def quiff(c): return [(sphere(), mat(c, .5), T((0, .07, .40)) @ S(.285, .25, .22)), (sphere(), mat(c, .5), T((.05, -.10, .57)) @ R('Y', .35) @ S(.19, .13, .09)), (sphere(), mat(c, .5), T((.15, -.10, .63)) @ S(.08, .08, .07))]
def curls(c):
    random.seed(4); return [(sphere(20), mat(c, .7), T((.25 * math.cos(a) * math.cos(e), .05 + .24 * math.sin(a) * math.cos(e), .42 + .2 * math.sin(e))) @ S(.105)) for e in (.05, .6, 1.2) for a in np.arange(-.35 - e * .4, 3.5 + e * .4, .5)]
def hardhat(c): return [(lathe(("hh",), [(0, .30), (.245, .27), (.29, .16), (.30, .02), (.28, 0), (0, 0)][::-1]), mat(c, .25, coat=.7), T((0, .02, .42)) @ R('X', -.12)), (cyl(), mat(c, .25, coat=.7), T((0, -.06, .435)) @ R('X', -.12) @ S(.33, .37, .025)), (capsule(.03, .4), mat(c, .25), T((0, -.2, .60)) @ R('X', -1.75))]

# ---------- donut ----------
def donut_mesh(big, small, nu=160, nv=48):
    """axis = Z, icing on +Z. returns dough, icing vertex lists"""
    def surf(r, inside, key):
        vs = []
        for i in range(nu):
            u = i / nu * 2 * math.pi; wav = .16 * math.sin(7 * u) + .10 * math.sin(11 * u + 1) + .05 * math.sin(17 * u)
            for j in range(nv):
                v = j / nv * 2 * math.pi; rr = r
                if inside is not None:       # icing: only the top part sticks out
                    a = abs(math.remainder(v - math.pi / 2, 2 * math.pi)); ed = 1.62 + wav; rr = r * (.90 + .165 * (1 - ss(ed - .16, ed + .04, a)) + .02 * math.exp(-((a - ed + .2) / .12) ** 2))
                vs.append(((big + rr * math.cos(v)) * math.cos(u), (big + rr * math.cos(v)) * math.sin(u), rr * math.sin(v)))
        fs = [(i * nv + j, ((i + 1) % nu) * nv + j, ((i + 1) % nu) * nv + (j + 1) % nv, i * nv + (j + 1) % nv) for i in range(nu) for j in range(nv)]
        return mesh(key, vs, fs)
    return surf(small, None, ("dough", big, small)), surf(small, 1, ("icing", big, small))
SPR = ["#FFFFFF", "#FFD23F", "#2EC4F0", "#7BE04B", "#FF7A1A", "#8E5BFF"]
def donut(big=1., small=.42, icing="#FF4FA0", n=130, seed=1, spr=.045):
    d, i = donut_mesh(big, small); it = [(d, mat("#D98A3D", .6), S(1)), (i, mat(icing, .18, coat=.8), S(1))]
    rnd = random.Random(seed)
    for k in range(n):
        u = rnd.uniform(0, 6.283); v = math.pi / 2 + rnd.uniform(-1.25, 1.25); r = small * 1.075
        p = V(((big + r * math.cos(v)) * math.cos(u), (big + r * math.cos(v)) * math.sin(u), r * math.sin(v))); nr = V((math.cos(v) * math.cos(u), math.cos(v) * math.sin(u), math.sin(v)))
        M = T(p) @ nr.to_track_quat('Z', 'Y').to_matrix().to_4x4() @ R('Z', rnd.uniform(0, 3.14)) @ R('X', math.pi / 2) @ T((0, 0, -spr * 1.4))
        it.append((capsule(spr, spr * 2.8, 12), mat(SPR[k % len(SPR)], .3), M))
    return it

# ---------- animals ----------
class Pigeon:
    def __init__(s):
        g, dk, nk = mat("#8FA3BD", .5), mat("#4C5B78", .5), mat("#2FA58A", .25, metal=.4); o = mat("#FF8A1F", .4)
        s.body = Prop([(sphere(), g, S(.17, .26, .17)), (sphere(), nk, T((0, -.17, .10)) @ S(.115, .12, .14)), (sphere(), dk, T((0, .27, .0)) @ R('X', .15) @ S(.09, .19, .03))])
        s.head = Prop([(sphere(), g, S(.115)), (sphere(), mat("#FFFFFF", .2), T((.075, -.055, .035)) @ S(.052)), (sphere(), mat("#FFFFFF", .2), T((-.075, -.055, .035)) @ S(.052)),
                       (sphere(20), mat("#0B0B10", .1), T((.10, -.09, .035)) @ S(.024)), (sphere(20), mat("#0B0B10", .1), T((-.10, -.09, .035)) @ S(.024)),
                       (cyl(20, .1), o, T((0, -.15, -.01)) @ R('X', math.pi / 2) @ S(.035, .035, .10)), (sphere(16), mat("#FFFFFF", .5), T((0, -.115, .022)) @ S(.03, .02, .018))])
        s.w = [Prop([(sphere(), dk, T((sx * .22, .04, 0)) @ S(.24, .15, .022)), (sphere(), g, T((sx * .16, .0, .012)) @ S(.18, .10, .022)), (sphere(), mat("#FFFFFF", .5), T((sx * .36, .07, 0)) @ S(.10, .10, .018))]) for sx in (1, -1)]
        s.l = [(add(capsule(.016, .14, 12), o), add(sphere(16), o)) for _ in "12"]
    def pose(s, M, flap=None, head=(0, 0, 0), peck=0, step=0):
        """flap None = wings folded, else angle"""
        s.body.put(M @ R('X', -peck * .5)); hp = M @ R('X', -peck * .5) @ T((0, -.24 - peck * .02, .27 - peck * .10 + head[2]))
        s.H = hp @ R('Z', head[0]) @ R('X', head[1] + peck * .9); s.head.put(s.H)
        for i, sx in enumerate((1, -1)):
            if flap is None: s.w[i].put(M @ R('X', -peck * .5) @ T((sx * .155, -.04, .05)) @ R('Z', sx * 1.35) @ R('X', sx * 0) @ R('Y', sx * 1.25))
            else: s.w[i].put(M @ T((sx * .10, 0, .08)) @ R('Y', -sx * flap))
            a = M @ V((sx * .07, .03, -.12)); f = M @ V((sx * .07, .02 + sx * step * .09, -.29 + max(0, sx * math.cos(step)) * 0)); seg(s.l[i][0], a, f, .14); put(s.l[i][1], M.to_3x3().normalized().to_4x4().__class__(T(f)) @ S(.045, .065, .012))
class Dog:
    def __init__(s, c="#B5652B"):
        a, b, k = mat(c, .55), mat("#7A3C16", .55), mat("#0B0B10", .1)
        s.b = Prop([(capsule(.17, .62), a, T((0, .32, 0)) @ R('X', math.pi / 2)), (sphere(), mat("#F2C08A", .6), T((0, -.28, -.05)) @ S(.14, .14, .15)), (cyl(), mat("#E3263A", .4), T((0, -.36, .10)) @ R('X', .6) @ S(.135, .135, .06)), (sphere(16), mat("#FFD23F", .2, metal=1.), T((0, -.49, .02)) @ S(.04))])
        s.h = Prop([(sphere(), a, S(.165, .17, .16)), (capsule(.085, .20), a, T((0, -.10, -.03)) @ R('X', math.pi / 2)), (sphere(), k, T((0, -.385, .0)) @ S(.05, .04, .04))]
                   + [(sphere(), mat("#FFFFFF", .2), T((sx * .075, -.115, .09)) @ S(.055, .045, .07)) for sx in (1, -1)] + [(sphere(20), k, T((sx * .072, -.152, .09)) @ S(.028, .018, .036)) for sx in (1, -1)])
        s.j = Prop([(capsule(.062, .17), b, T((0, -.10, 0)) @ R('X', math.pi / 2)), (sphere(20), mat("#E8657A", .4), T((0, -.24, .045)) @ S(.045, .09, .03))])
        s.e = [Prop([(sphere(), b, T((sx * .02, 0, -.13)) @ S(.035, .09, .17))]) for sx in (1, -1)]
        s.l = [add(capsule(.055, .14), a) for _ in range(4)]; s.f = [add(sphere(20), b) for _ in range(4)]; s.t = add(capsule(.03, .26), b)
    def pose(s, M, jaw=0, head=(0, 0), ear=0, tail=0, run=None):
        s.b.put(M); H = M @ T((0, -.46, .24)) @ R('Z', head[0]) @ R('X', head[1]); s.H = H; s.h.put(H); s.j.put(H @ T((0, -.06, -.10)) @ R('X', .12 + jaw * .7))
        for i, sx in enumerate((1, -1)): s.e[i].put(H @ T((sx * .155, .02, .09)) @ R('Y', -sx * (.15 + ear)))
        for i, (x, y) in enumerate(((.10, -.26), (-.10, -.26), (.10, .30), (-.10, .30))):
            ph = 0 if run is None else math.sin(run + (0, 2.4, 3.4, 5.6)[i]); a = M @ V((x, y, -.06)); f = M @ V((x, y + ph * .15, -.25 + max(0, -ph) * .07)); seg(s.l[i], a, f, .14); put(s.f[i], T(f) @ M.to_3x3().normalized().to_4x4() @ T((0, -.03, -.03)) @ S(.065, .09, .045))
        put(s.t, M @ T((0, .46, .08)) @ R('Y', tail) @ R('X', -.7))

# ---------- town ----------
def slope(y):
    """height of the street: flat by the bank, then uphill"""
    s = .27; a, b = 3., 9.
    if y <= a: return 0.
    if y >= b: return s * (b - a) / 2 + s * (y - b)
    return s * (y - a) ** 2 / (2 * (b - a))
def sl(y): return math.atan((slope(y + .05) - slope(y - .05)) / .1)
def ribbon(key, xs, zoff, ys, thick=.0):
    vs = [(x, y, slope(y) + zoff) for y in ys for x in xs]; n = len(xs); fs = [(i * n + k, i * n + k + 1, (i + 1) * n + k + 1, (i + 1) * n + k) for i in range(len(ys) - 1) for k in range(n - 1)]
    return mesh(key, vs, fs)
def text(s, m, M, size=1., ext=.06, font=None):
    c = bpy.data.curves.new("t", 'FONT'); c.body = s; c.size = size; c.extrude = ext; c.bevel_depth = .01 if size > .8 else .001; c.align_x = 'CENTER'; c.align_y = 'CENTER'; c.space_character = 1.12
    if font: c.font = bpy.data.fonts.load(font, check_existing=True)
    c.materials.append(m); o = bpy.data.objects.new("t", c); bpy.context.scene.collection.objects.link(o); o.matrix_world = M; return o
def window(it, M, w=1.0, h=1.4, fr="#FFFFFF", lit=False):
    it.append((box(w + .22, .12, h + .22, .02), mat(fr, .5), M)); it.append((box(w, .10, h, .01), mat("#FFE08A", .3, emit=.6) if lit else mat("#2E5B86", .06, coat=1.), M @ T((0, -.03, 0))))
    it.append((box(.05, .12, h, .0), mat(fr, .5), M @ T((0, -.04, 0)))); it.append((box(w, .12, .05, .0), mat(fr, .5), M @ T((0, -.04, 0)))); it.append((box(w + .4, .3, .10, .02), mat(fr, .5), M @ T((0, -.08, -h / 2 - .14))))
def building(M, w, h, d, col, trim="#FFF4E0", floors=3, cols=3, awn=None, seed=0, door=True):
    """front faces local -y, base at z=0"""
    r = random.Random(seed); it = [(box(w, d, h + 6, .05), mat(col, .75, coat=0), T((0, d / 2, h / 2 - 3))), (box(w + .5, d + .5, .35, .06), mat(trim, .6), T((0, d / 2, h - .1))), (box(w + .3, d + .3, .16, .04), mat(trim, .6), T((0, d / 2, h - .7)))]
    fh = (h - 3.4) / max(1, floors - 1)
    for f in range(1, floors):
        for c in range(cols): window(it, T(((c + .5) / cols * w - w / 2, 0, 3.4 + (f - .5) * fh)), min(1.1, w / cols * .55), min(1.6, fh * .62), trim, r.random() < .2)
    if door:
        it += [(box(w * .86, .16, 2.3, .03), mat(trim, .5), T((0, 0, 1.25))), (box(w * .80, .16, 2.1, .02), mat("#274C70", .05, coat=1.), T((0, -.03, 1.3))), (box(1.1, .2, 2.2, .03), mat(awn or "#7A3C16", .4), T((w * .22, -.05, 1.1))), (sphere(16), mat("#FFD23F", .2, metal=1.), T((w * .22 - .4, -.2, 1.05)) @ S(.06))]
    if awn:
        n = 8
        for i in range(n): it.append((box(w * .92 / n, 1.35, .08, .02), mat(awn if i % 2 else "#FFFFFF", .6), T(((i + .5) / n * w * .92 - w * .46, -.62, 2.75)) @ R('X', .42)))
    group(it, M)
def car(M, c="#2E9BE6", live=False):
    w, k = mat("#16171C", .7), mat("#1E3A56", .05, coat=1.)
    it = [(box(1.7, 3.6, .62, .22, 6), mat(c, .2, coat=1.), T((0, 0, .62))), (box(1.45, 1.9, .62, .24, 6), mat(c, .2, coat=1.), T((0, .15, 1.15))), (box(1.49, 1.55, .36, .1, 4), k, T((0, .15, 1.2))), (box(1.25, 1.96, .36, .1, 4), k, T((0, .15, 1.2))),
          (box(1.75, .2, .2, .08), mat("#E9EEF2", .2, metal=.8), T((0, -1.75, .45))), (box(1.75, .2, .2, .08), mat("#E9EEF2", .2, metal=.8), T((0, 1.75, .45)))]
    it += [(sphere(20), mat("#FFF6C8", .1, emit=.8), T((sx * .6, -1.76, .72)) @ S(.15, .08, .13)) for sx in (1, -1)] + [(box(.3, .1, .14, .03), mat("#E3263A", .2, emit=.5), T((sx * .6, 1.78, .72))) for sx in (1, -1)]
    for x in (.78, -.78):
        for y in (1.1, -1.1): it += [(cyl(32), w, T((x, y, .36)) @ R('Y', math.pi / 2) @ S(.36, .36, .24)), (cyl(24), mat("#E9EEF2", .3, metal=.6), T((x * 1.02, y, .36)) @ R('Y', math.pi / 2) @ S(.19, .19, .25))]
    return Prop(it) if live else group(it, M)
def tree(M, s=1., c="#4FB23A", seed=0):
    r = random.Random(seed); it = [(cyl(16, .7), mat("#7A4A2A", .8), T((0, 0, .9 * s)) @ S(.13 * s, .13 * s, 1.8 * s))]
    for i in range(7): it.append((sphere(24), mat(c, .8, coat=0), T((r.uniform(-.55, .55) * s, r.uniform(-.55, .55) * s, (2.1 + r.uniform(-.35, .8)) * s)) @ S(r.uniform(.5, .75) * s)))
    group(it, M)
def lamp(M): group([(cyl(16, .6), mat("#20303A", .4), T((0, 0, 1.8)) @ S(.08, .08, 3.6)), (sphere(24), mat("#FFF3C4", .2, emit=1.2), T((0, 0, 3.8)) @ S(.24)), (cyl(20, .3), mat("#20303A", .4), T((0, 0, 4.05)) @ S(.27, .27, .2)), (cyl(20, .6), mat("#20303A", .4), T((0, 0, .15)) @ S(.2, .2, .3))], M)
def cloud(p, s, seed):
    r = random.Random(seed)
    for i in range(8):
        a = i / 7 - .5; add(sphere(24), mat("#FFFFFF", .9, coat=0, emit=.35), T(p) @ T((a * 5 * s, r.uniform(-.5, .5) * s, (.25 - a * a) * 3 * s + r.uniform(0, .5) * s)) @ S(s * (1.25 - 2.2 * a * a + r.uniform(0, .3))))

def scene(sun=(-.6, .35, -.75), power=4.2, sky=("#2F9BFF", "#BDE6FF")):
    bpy.ops.wm.read_factory_settings(use_empty=True); _m.clear(); _g.clear(); anim.clear()
    s = bpy.context.scene; w = bpy.data.worlds.new("w"); s.world = w; w.use_nodes = True; n = w.node_tree; bg = n.nodes["Background"]
    tc = n.nodes.new("ShaderNodeTexCoord"); sx = n.nodes.new("ShaderNodeSeparateXYZ"); cr = n.nodes.new("ShaderNodeValToRGB"); n.links.new(tc.outputs["Generated"], sx.inputs[0]); n.links.new(sx.outputs["Z"], cr.inputs[0]); n.links.new(cr.outputs[0], bg.inputs[0])
    cr.color_ramp.elements[0].color = lin(sky[1]); cr.color_ramp.elements[0].position = 0.0; cr.color_ramp.elements[1].color = lin(sky[0]); cr.color_ramp.elements[1].position = .55; bg.inputs[1].default_value = .95
    l = bpy.data.lights.new("s", 'SUN'); l.energy = power; l.angle = .02; l.color = (1, .93, .80); o = bpy.data.objects.new("s", l); s.collection.objects.link(o); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = V(sun).to_track_quat('-Z', 'Y')
    c = bpy.data.cameras.new("c"); s.camera = bpy.data.objects.new("c", c); s.collection.objects.link(s.camera); c.clip_end = 400; c.sensor_fit = 'VERTICAL'; c.sensor_height = 32
    s.view_settings.view_transform = 'Khronos PBR Neutral'; return s
def cam(eye, at, lens=32, roll=0., f=None, dof=None):
    eye, at = V(eye), V(at); M = T(eye) @ (at - eye).to_track_quat('-Z', 'Y').to_matrix().to_4x4() @ R('Z', roll); s = bpy.context.scene; put(s.camera, M); s.camera.data.lens = lens
    if dof: s.camera.data.dof.use_dof = True; s.camera.data.dof.aperture_fstop = dof; s.camera.data.dof.focus_distance = (V(f) - eye).length
def shake(t, t0, amp=.25, d=5.):
    if t < t0: return V((0, 0, 0))
    k = amp * math.exp(-d * (t - t0)); return V((k * math.sin(71 * t), k * math.sin(53 * t + 1), k * math.sin(87 * t + 2)))

def town(bank=True, church=True, shop=True, crane=True, near=True):
    ys = [-40, 0, 3, 4, 5, 6, 7, 8, 9] + list(range(12, 120, 6))
    add(ribbon(("road",), [-4.4, 0, 4.4], 0, ys), mat("#5A6070", .85, coat=0)); 
    for sx in (1, -1):
        add(ribbon(("walk", sx), sorted([sx * 4.4, sx * 7.6]), .16, ys), mat("#D9CDBB", .85, coat=0)); add(ribbon(("lot", sx), sorted([sx * 7.6, sx * 60]), .15, ys), mat("#8CCB5E", .9, coat=0))
        for y in np.arange(-3, 90, 3.): add(box(.28, 3.02, .3, .03), mat("#F1E8D8", .8, coat=0), T((sx * 4.4, y, slope(y) + .06)) @ R('X', sl(y)))
    for y in np.arange(4, 90, 3.): add(box(.18, 1.5, .03, 0), mat("#FFE27A", .7), T((0, y, slope(y) + .012)) @ R('X', sl(y)))
    P = ["#F26D5B", "#F7B733", "#4DB6AC", "#6C8AE4", "#F48FB1", "#8BC34A", "#FF8A50", "#7E57C2", "#26A6D1", "#F2D15C"]
    k = 0
    for sx in (1, -1):
        y = 5.5
        while y < 88:
            w = [7, 6, 8, 6.5][k % 4]; yc = y + w / 2; skip = (church and sx == 1 and yc > 17 and yc < 32) or (shop and sx == -1 and 38 < yc < 50) or (crane and sx == 1 and 45 < yc < 58)
            if not skip: building(T((sx * 7.6, yc, slope(yc) - .1)) @ R('Z', -sx * math.pi / 2), w - .15, [8, 11, 9.5, 13, 10][(k * 3) % 5], 9, P[(k * 3 + (sx > 0)) % 10], floors=[3, 4, 3, 4, 3][(k * 3) % 5], cols=2 if w < 7 else 3, awn=P[(k * 7 + 4) % 10], seed=k)
            y += w; k += 1
    for i, y in enumerate((10, 19.5, 30, 41, 52, 64)):
        for sx in (1, -1):
          if near or i: (lamp if (i + (sx > 0)) % 2 else lambda M: tree(M, 1.05, ["#4FB23A", "#7CC93E", "#2F9E57"][i % 3], i))(T((sx * 5.3, y + sx, slope(y + sx) + .15)))
    for i, (x, y, c) in enumerate(((3.4, 13, "#FFD23F"), (-3.4, 25, "#E3263A"), (-3.4, 33, "#FFFFFF"), (3.4, 37, "#2EC4B6"), (3.4, 62, "#F48FB1"), (-3.4, 60, "#2E9BE6"))):
        if near or i: car(T((x, y, slope(y))) @ R('X', sl(y)) @ R('Z', 0 if x > 0 else math.pi), c)
    for i, (p, s) in enumerate((((-14, 120, 52), 3.2), ((12, 125, 60), 4), ((2, 130, 42), 2.4), ((-60, 60, 40), 4), ((-50, 0, 30), 4), ((60, 10, 34), 4), ((-30, -60, 30), 4), ((25, -70, 32), 4))): cloud(p, s, i)

def bank(broken=False):
    """facade faces +y at y=-5"""
    M = T((0, -5, 0)) @ R('Z', math.pi); W = mat("#F3EAD6", .6); it = []
    g = mat("#F3EAD6", .65); 
    if not broken: it.append((box(15, 8, 9, .05), g, T((0, 4.6, 4.5))))
    else:
        for x in (-5.4, 5.4): it.append((box(4.2, 8, 9, .05), g, T((x, 4.6, 4.5))))
        it += [(box(6.8, 8, 2.6, .05), g, T((0, 4.6, 7.9))), (box(6.6, .3, 7, 0), mat("#2A1E26", .9, coat=0), T((0, 6.5, 3.4)))]
    it += [(box(17, 4, .35, .04), W, T((0, -.2, .17))), (box(16.2, 3.2, .35, .04), W, T((0, .2, .5))), (box(16.4, 3.2, .9, .06), W, T((0, -.1, 7.9))), (box(16.9, 3.6, .3, .06), W, T((0, -.1, 8.5)))]
    for x in (-5.8, 5.8) + (() if broken else (-2.4, 2.4)): it += [(cyl(32), W, T((x, -1, 4)) @ S(.48, .48, 6.9)), (box(1.4, 1.4, .4, .06), W, T((x, -1, 7.3))), (box(1.4, 1.4, .4, .06), W, T((x, -1, .85)))]
    for x in (-5.4, 5.4): window(it, T((x, .55, 4)), 2, 3.4, "#C9A24B")
    if not broken: it += [(box(3, .2, 4.6, .05), mat("#7A3C16", .4), T((0, .6, 2.9)))]
    group(it, M)
    pv = [(-8.5, -1.9, 8.6), (8.5, -1.9, 8.6), (0, -1.9, 11.4), (-8.5, 1.5, 8.6), (8.5, 1.5, 8.6), (0, 1.5, 11.4)]; add(mesh(("ped",), pv, [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2), (0, 3, 4, 1)], smooth=False), W, M)
    text("BANK", mat("#B3202E", .4), M @ T((0, -1.72, 7.9)) @ R('X', math.pi / 2), 1.05, .06, FONT); add(cyl(32), mat("#FFC21A", .45), M @ T((0, -1.95, 9.75)) @ R('X', math.pi / 2) @ S(.72, .72, .15)); text("$", mat("#7A4A00", .4), M @ T((0, -2.04, 9.72)) @ R('X', math.pi / 2), 1.1, .03, FONT)
FONT = None
CY = 24.5; SY = 44.; KY = 52.
def church():
    M = T((7.9, CY, slope(CY) + .1)) @ R('Z', -math.pi / 2); W, rd = mat("#FFFDF6", .6), mat("#D9483B", .6)
    it = [(box(8, 11, 15, .05), W, T((0, 5.5, 0))), (box(3.2, 3, 26, .05), W, T((0, 1.2, 0))), (cyl(4, .01), rd, T((0, 1.2, 15.6)) @ R('Z', math.pi / 4) @ S(2.9, 2.9, 5.4)), (box(.2, .2, 1.5, .03), mat("#FFC93C", .2, metal=.9), T((0, 1.2, 18.9))), (box(.9, .2, .2, .03), mat("#FFC93C", .2, metal=.9), T((0, 1.2, 19.1))),
          (box(2, .3, 3, .05), mat("#8A4B22", .5), T((0, -.35, 1.7))), (cyl(40), mat("#8A4B22", .5), T((0, -.35, 3.2)) @ R('X', math.pi / 2) @ S(1, 1, .3)), (cyl(40), mat("#FF5C8A", .15, emit=.25), T((0, -.32, 7)) @ R('X', math.pi / 2) @ S(.95, .95, .12)), (cyl(40), mat("#FFD23F", .15, emit=.25), T((0, -.35, 7)) @ R('X', math.pi / 2) @ S(.5, .5, .14))]
    for sx in (1, -1):
        pv = [(-4.4 * sx, -.4, 7.4), (0, -.4, 11.2), (0, 11.4, 11.2), (-4.4 * sx, 11.4, 7.4)]; add(mesh(("croof", sx), pv, [(0, 1, 2, 3)], smooth=False), rd, M); window(it, T((sx * 2.8, -.02, 3.6)), 1., 2.6, "#FFD23F")
    add(mesh(("gab",), [(-4, 0, 7.4), (4, 0, 7.4), (0, 0, 11)], [(0, 1, 2)], smooth=False), W, M)
    for i in range(3): it.append((box(5 - i * .6, 1.6 - i * .4, .2, .03), mat("#EADFCB", .7), T((0, -.7 + i * .2, .1 + i * .2))))
    group(it, M)
def shop(sign=True):
    M = T((-7.6, SY, slope(SY) - .1)) @ R('Z', math.pi / 2); building(M, 9, 5.2, 9, "#FFC1DA", "#FFFFFF", 1, 3, "#FF4FA0"); group([(box(9.2, .3, 1.1, .08), mat("#E0218A", .4), T((0, -.12, 4.1))), (box(2.4, 1.2, .5, .08), mat("#FFFFFF", .4), T((0, 1.6, 5.4)))], M)
    text("DONUTS", mat("#FFFFFF", .5), M @ T((0, -.3, 4.1)) @ R('X', math.pi / 2), 1.0, .05, FONT)
class Crane:
    def __init__(s, live=True):
        y = mat("#FFC21A", .4); b = V((10.5, KY, slope(KY))); s.b = b; it = [(box(2.6, 2.6, .6, .05), mat("#8E949E", .8), T((0, 0, .3)))]
        for x in (-.8, .8):
            for z in (-.8, .8): it.append((box(.2, .2, 19, .02), y, T((x, z, 9.5))))
        for i in range(13):
            for a in range(4): it.append((box(1.6, .1, .1, 0), y, R('Z', a * math.pi / 2) @ T((0, -.8, i * 1.45 + .4)))); it.append((box(2.15, .09, .09, 0), y, R('Z', a * math.pi / 2) @ T((0, -.8, i * 1.45 + 1.1)) @ R('Y', .74 * (1 if i % 2 else -1))))
        group(it, T(b)); s.top = b + V((0, 0, 19)); J = [(box(2.2, 2.2, 1.9, .15), y, T((0, 0, .9))), (box(1.5, .1, 1., .05), mat("#1E3A56", .05, coat=1.), T((0, -1.12, 1.1))), (box(2., 2.4, 1.3, .1), mat("#8E949E", .8), T((0, 5, 1.6)))]
        for x in (-.5, .5): J += [(box(.16, 27, .16, 0), y, T((x, -7.5, 2)))]
        J += [(box(.16, 27, .16, 0), y, T((0, -7.5, 3)))]
        for i in range(18): J += [(box(1.0, .1, .1, 0), y, T((0, 5.6 - i * 1.5, 2))), (box(.09, 1.8, .09, 0), y, T((.25, 5 - i * 1.5, 2.5)) @ R('X', .6 if i % 2 else -.6)), (box(.09, 1.8, .09, 0), y, T((-.25, 5 - i * 1.5, 2.5)) @ R('X', .6 if i % 2 else -.6))]
        s.j = Prop(J); s.c = add(capsule(.045, 10, 10), mat("#20242C", .5)); s.ball = Prop([(sphere(48), mat("#2B2F3A", .25, metal=.6), S(1.15)), (cyl(20), mat("#2B2F3A", .3, metal=.6), T((0, 0, 1.2)) @ S(.3, .3, .5))])
    def pose(s, yaw, reach, ball):
        J = T(s.top) @ R('Z', yaw); s.j.put(J); a = J @ V((0, -reach, 2)); ball = V(ball); seg(s.c, a, ball + V((0, 0, 1.3)), 10); s.ball.put(T(ball))
def bouquet():
    r = random.Random(2); it = [(cyl(20, .35), mat("#FFFFFF", .5), T((0, 0, .02)) @ R('X', math.pi) @ S(.085, .085, .2))]
    for i in range(13): a = i * 2.4; q = .034 * math.sqrt(i); it.append((sphere(20), mat(["#FF4F79", "#FFFFFF", "#FFB03A"][i % 3], .5), T((q * math.cos(a), q * math.sin(a), .16 - q * .5)) @ S(.058)))
    return it
def veil():
    n, m = 40, 26; vs = []
    for i in range(m + 1):
        z = .58 - i / m * 1.35; r = .27 + .24 * (i / m) ** 1.3
        for k in range(n + 1): a = -.35 + k / n * (math.pi + .7); q = r + .025 * math.sin(k * 1.6) * i / m; vs.append((q * math.cos(a), .05 + q * math.sin(a), z if i else .60))
    w = n + 1; me = mesh(("veil",), vs, [(i * w + k, i * w + k + 1, (i + 1) * w + k + 1, (i + 1) * w + k) for i in range(m) for k in range(n)])
    return [(me, mat("#FFFFFF", .6, alpha=.55, coat=0), S(1)), (sphere(), mat("#FFFFFF", .5), T((0, .03, .57)) @ S(.2, .17, .05))] + [(sphere(16), mat("#FFFFFF", .5), T((x * .06, -.13 + abs(x) * .012, .585)) @ S(.04)) for x in range(-3, 4)]
def bride(): return Pin(3, None, "#FFFFFF", hair=hair_cap("#7A3414") + [(sphere(), mat("#7A3414", .6), T((sx * .22, -.02, .22)) @ S(.09, .12, .2)) for sx in (1, -1)], nose=(.04, .10), gown=True, legs="#FFCFAE", shoe="#FFFFFF", brow="#7A3414", eyes=1.12)
def groom(): return Pin(0, cloth("tux", "#15161C", tux), hair=quiff("#2A1710"), nose=(.052, .20), sleeve="#15161C", legs="#15161C", brow="#2A1710", bow="#E3263A")
def quality(pct=67, spp=16):
    s = bpy.context.scene; r = s.render; r.engine = 'CYCLES'; c = s.cycles; r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, pct; r.fps = 24
    c.device = 'CPU'; c.samples = spp; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.max_bounces = int(os.environ.get("MB",4)); c.diffuse_bounces = int(os.environ.get("DB",2)); c.glossy_bounces = 2; c.transparent_max_bounces = 10; c.use_adaptive_sampling = True; c.adaptive_threshold = .06; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 3; c.use_light_tree = False
    c.denoising_quality = 'BALANCED'; c.denoising_prefilter = 'FAST'; r.use_persistent_data = True; r.image_settings.file_format = 'JPEG'; r.image_settings.quality = 96
def shoot(path, pct=67, spp=16):
    quality(pct, spp); bpy.context.scene.render.filepath = path; bpy.context.scene.render.image_settings.file_format = 'PNG'; bpy.ops.render.render(write_still=True)
def run(SHOTS, out):
    """command line of a film: still SHOT sec,sec | render SHOT [first last]"""
    mode, name = sys.argv[1:3]; dur, pose = SHOTS[name](); s = bpy.context.scene
    if mode == "still":
        ts = [float(x) for x in sys.argv[3].split(",")]
        for i, t in enumerate(ts): FR[0] = i + 1; pose(t); 
        bake(); quality(int(os.environ.get("PCT", 30)), int(os.environ.get("SPP", 8)))
        for i, t in enumerate(ts): s.frame_set(i + 1); s.render.filepath = f"/tmp/who/{name}_{t:.2f}.jpg"; bpy.ops.render.render(write_still=True)
    else:
        n = round(dur * 24); a, b = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (0, n)
        for f in range(-1, n + 1): FR[0] = f + 1; pose(max(0, f / 24))
        bake(); quality(int(os.environ.get("PCT", 67)), int(os.environ.get("SPP", 8))); s.render.use_motion_blur = 'NOBLUR' not in os.environ; s.render.motion_blur_shutter = .4; od = os.environ.get("OUT", out); os.makedirs(f"{od}/{name}", exist_ok=True)
        for f in range(a, b, int(os.environ.get("STEP", 1))):
            fp = f"{od}/{name}/{f:04d}.jpg"
            if os.path.exists(fp) and os.path.getsize(fp) > 1000: continue
            s.frame_set(f + 1); s.render.filepath = fp + ".tmp.jpg"; bpy.ops.render.render(write_still=True); os.replace(fp + ".tmp.jpg", fp)
        print("DONE", name, n)
def area(p, at, size, power, col="#FFD9A0"):
    l = bpy.data.lights.new("a", 'AREA'); l.size = size; l.energy = power; l.color = lin(col)[:3]; o = bpy.data.objects.new("a", l); bpy.context.scene.collection.objects.link(o); o.location = p; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = (V(at) - V(p)).to_track_quat('-Z', 'Y'); return o
def pleats(key, r0, r1, z0, z1, k=22, amp=.07, n=176, m=8):
    """skirt, tutu or curtain ring"""
    vs = []
    for i in range(m + 1):
        q = i / m
        for j in range(n): a = j / n * 2 * math.pi; r = r0 + (r1 - r0) * q; z = z0 + (z1 - z0) * q + amp * q * math.sin(k * a); vs.append((r * math.cos(a), r * math.sin(a), z))
    return mesh(key, vs, [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(m) for j in range(n)])
class Elephant:
    """sits and stands upright like a plush toy. faces -Y, origin under the body"""
    NT = 11
    def __init__(s, c="#8DA8D6"):
        a, dk, pk, w, k = mat(c, .55), mat("#7690C2", .55), mat("#F59BB6", .5), mat("#FFFFFF", .15, coat=.6), mat("#0B0B10", .1, coat=1.)
        s.b = Prop([(sphere(64), a, T((0, 0, 1.02)) @ S(.95, .86, 1.05)), (sphere(), mat("#B9CBEA", .6), T((0, -.20, .95)) @ S(.68, .70, .82)), (pleats(("tutu",), .86, 1.42, .72, .62), mat("#FF5FA2", .6), S(1)), (pleats(("tutu2",), .86, 1.34, .66, .48, 19, .08), mat("#FF9CC6", .6), R('Z', .1)), (cyl(48), mat("#FFD23F", .3, metal=.5), T((0, 0, .76)) @ S(.95, .86, .10)), (capsule(.05, .5), dk, T((0, .8, .5)) @ R('X', -1.9))])
        s.h = Prop([(sphere(64), a, S(.74, .68, .68)), (sphere(), a, T((.33, -.36, -.22)) @ S(.30, .27, .26)), (sphere(), a, T((-.33, -.36, -.22)) @ S(.30, .27, .26)), (sphere(), pk, T((.42, -.52, -.12)) @ S(.13, .07, .09)), (sphere(), pk, T((-.42, -.52, -.12)) @ S(.13, .07, .09))]
                   + [(capsule(.06, .20), w, T((sx * .27, -.52, -.36)) @ R('X', 1.9)) for sx in (1, -1)] + [(cyl(40, .92), mat("#FFD23F", .2, metal=.7), T((0, -.08, .66)) @ S(.27, .27, .14)), (sphere(20), mat("#E3263A", .1, coat=1.), T((0, -.33, .67)) @ S(.07))]
                   + [(sphere(24), mat(cc, .7), T((x, -.02, z)) @ R('Y', x * 2.2) @ S(.075, .055, .27)) for x, z, cc in ((0, 1.0, "#FF5FA2"), (.12, .95, "#FFFFFF"), (-.12, .95, "#FFFFFF"))])
        s.ear = [Prop([(sphere(48), a, T((sx * .50, .02, 0)) @ S(.56, .07, .66)), (sphere(48), pk, T((sx * .52, -.035, -.02)) @ S(.42, .05, .50))]) for sx in (1, -1)]
        s.ew = [add(sphere(), w) for _ in "12"]; s.ep = [add(sphere(24), k) for _ in "12"]; s.eg = [add(sphere(12), mat("#FFFFFF", .2, emit=1.)) for _ in "12"]; s.br = [add(capsule(.035, .20), mat("#4A5F8C", .6)) for _ in "12"]
        s.mo = add(sphere(), mat("#4A0D18", .4)); s.tg = add(sphere(24), mat("#E8657A", .4))
        s.tr = [(add(sphere(24), a), add(capsule(1., 1., 28), a)) for _ in range(s.NT)]
        s.lb = [add(capsule(.23, .6), a) for _ in range(4)]; s.ft = [Prop([(cyl(40, .92), a, S(.27, .27, .20))] + [(sphere(16), mat("#F4ECD8", .4), T((x, -.23, -.06)) @ S(.075, .05, .06)) for x in (-.13, 0, .13)]) for _ in range(4)]
    def pose(s, M, trunk=((0, -.95, -.25), (0, -1.05, -.9), (0, -1.35, -1.15)), head=(0, 0, 0), ears=.35, arms=((1.15, -.45, 1.05), (-1.15, -.45, 1.05)), legs=((.62, -.95, .20), (-.62, -.95, .20)), mouth=0, look=(0, 0), eye=1., blink=0, brow=(0, 0), sq=1., rt=.24):
        """trunk: three bezier points in head space after its root"""
        q = 1 / math.sqrt(sq); s.b.put(M @ S(q, q, sq)); H = M @ T((0, -.10, 2.35 * sq)) @ R('Z', head[0]) @ R('X', head[1]) @ R('Y', head[2]); s.H = H; s.h.put(H)
        for i, sx in enumerate((1, -1)):
            s.ear[i].put(H @ T((sx * .58, .08, .12)) @ R('Z', -sx * ears) @ R('Y', sx * .12)); E = H @ T((sx * .25, -.55, .20)); z = max(.07, 1 - blink) * eye; put(s.ew[i], E @ S(.17 * eye, .12, .22 * z))
            lx, lz = look[0] * .08, look[1] * .10; P = E @ T((lx, -.095 + .9 * (lx * lx + lz * lz), lz)); put(s.ep[i], P @ S(.095, .04, .115 * min(1, z)) if blink < .8 else ZERO); put(s.eg[i], P @ T((.03, -.032, .045)) @ S(.024) if blink < .5 else ZERO)
            put(s.br[i], H @ T((sx * .27, -.62, .46 + .06 * brow[0] + .08 * (eye - 1))) @ R('Y', sx * (math.pi / 2 - .1 - brow[1] * .6)) @ T((0, 0, -.10)))
        p = [V((0, -.55, -.05))] + [V(x) for x in trunk]; P = []
        for i in range(s.NT + 1): t = i / s.NT; u = 1 - t; P.append(H @ (p[0] * u ** 3 + p[1] * 3 * u * u * t + p[2] * 3 * u * t * t + p[3] * t ** 3))
        for i, (o, c) in enumerate(s.tr):
            r = rt * (1 - .52 * (i + .5) / s.NT); a, b = P[i], P[i + 1]; d = b - a; put(c, T(a) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4() @ S(r, r, max(d.length, 1e-4) / 1.0 * 1.)); 
            put(o, T(b) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4() @ S(r * .985, r * .985, r * .985))
        s.tip = T(P[-1]) @ (P[-1] - P[-2]).to_track_quat('Z', 'Y').to_matrix().to_4x4()
        put(s.mo, H @ T((0, -.40, -.47 - .06 * mouth)) @ S(.17 + .08 * mouth, .16, .03 + .17 * mouth) if mouth > .03 else ZERO); put(s.tg, H @ T((0, -.46, -.52 - .14 * mouth)) @ S(.13, .13, .06) if mouth > .2 else ZERO)
        for i, (a, b) in enumerate((((.66, -.20, 1.45 * sq), arms[0]), ((-.66, -.20, 1.45 * sq), arms[1]), ((.45, -.30, .34), legs[0]), ((-.45, -.30, .34), legs[1]))):
            A, Bb = M @ V(a), M @ V(b); seg(s.lb[i], A, Bb, .6); d = (Bb - A).normalized(); s.ft[i].put(T(Bb + d * .12) @ (-d).to_track_quat('Z', 'Y').to_matrix().to_4x4() if i > 1 else T(Bb + d * .10) @ (-d).to_track_quat('Z', 'Y').to_matrix().to_4x4())
def strongman():
    s = Pin(0, cloth("leo", "#F2A93B", leopard), hair=[], nose=(.07, .10), sleeve=SKIN[0], legs=SKIN[0], shoe="#7A3C16", brow="#2A1710", eyes=.95); s.L1 = s.L2 = .50
    for sx in (-1, 1): s.attach([(capsule(.034, .15), mat("#2A1710", .5), T((sx * .012, -.27, .175)) @ R('Y', sx * 1.75)), (capsule(.028, .08), mat("#2A1710", .5), T((sx * .16, -.27, .145)) @ R('Y', sx * .5))], "h")
    s.attach([(sphere(), mat(SKIN[0], .5), T((sx * .27, 0, .82)) @ S(.13)) for sx in (1, -1)], "b"); return s
def leopard(d):
    r = random.Random(2)
    for _ in range(150): x, y, z = r.randrange(2048), r.randrange(1024), r.randrange(16, 34); d.ellipse((x - z, y - z * .8, x + z, y + z * .8), fill="#7A3C16"); d.ellipse((x - z * .5, y - z * .4, x + z * .5, y + z * .4), fill="#F2A93B")
    d.polygon([(0, 0), (2048, 0), (2048, 60), (1500, 60), (500, 330), (0, 330)], fill="#F2B38C")
def chef(): 
    t = mat("#FFFFFF", .6); p = Pin(3, cloth("chef", "#FFFFFF", lambda d: [d.ellipse((x, y, x + 34, y + 30), fill="#22242E") for x in (900, 1114) for y in (300, 430, 560)]), hair=hair_cap("#2A1710")[:0], nose=(.075, .16), sleeve="#FFFFFF", legs="#22242E", tash="#2A1710", brow="#2A1710")
    p.attach([(cyl(48, 1.08), t, T((0, .03, .66)) @ S(.25, .25, .36))] + [(sphere(), t, T((.19 * math.cos(a), .03 + .19 * math.sin(a), .92)) @ S(.17)) for a in np.arange(0, 6.2, .9)] + [(sphere(), t, T((0, .03, 1.0)) @ S(.22))], "h"); p.attach([(sphere(20), mat("#E3263A", .5), T((sx * .06, -.19, 1.03)) @ R('Y', sx * -.5) @ S(.08, .035, .045)) for sx in (1, -1)], "b"); return p
def waiter(): return Pin(4, cloth("wait", "#FFFFFF", lambda d: (d.rectangle((0, 180, 780, 1024), fill="#22242E"), d.rectangle((1268, 180, 2048, 1024), fill="#22242E"), d.polygon([(780, 180), (1024, 640), (1268, 180), (1268, 1024), (780, 1024)], fill="#22242E"))), hair=quiff("#1B1210"), nose=(.045, .19), sleeve="#FFFFFF", legs="#22242E", bow="#22242E", brow="#1B1210")
