"""The horror films' people, creature, truck and night. Built on the kit of ../who, with sculpted (clay) shapes and coloured fog."""
import os, sys, math, random; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H_, "..", "who")); sys.path.insert(0, H_)
import kit, numpy as np, bpy; from kit import *; import sculpt as sc
from sculpt import ball, rod, slab, ring, disc, join, cut, clay, sm, P
vals = {}                                                       # (datablock, path) -> {frame: value}: lights, glow, faces
def val(o, path, v): vals.setdefault((o, path), {})[FR[0]] = v
def bake_all():
    bake()
    for (o, p), fr in vals.items():
        ks = sorted(fr); flat = max(fr.values()) - min(fr.values()) < 1e-6 if not isinstance(fr[ks[0]], tuple) else False
        for k in ks[:1] if flat else ks:
            if p.startswith("["): exec(f"o{p} = fr[k]"); o.keyframe_insert(p, frame=k)
            else:
                b, _, a = p.rpartition("."); t = o.path_resolve(b) if b else o; setattr(t, a, fr[k]); (not flat) and o.keyframe_insert(p, frame=k)
# ---- materials: everything fades into the fog ----
FOG = {}
def fog(col="#1C4A5E", dens=.022, start=5., top="#0B1C36", h=14.): FOG.update(col=lin(col), dens=dens, start=start, top=lin(top), h=h)
def fogify():
    """call once when the set is built"""
    for m in bpy.data.materials:
        if m.get("nofog") or not m.node_tree: continue
        n = m.node_tree; o = next((x for x in n.nodes if x.type == 'OUTPUT_MATERIAL'), None)
        if not o or not o.inputs[0].links: continue
        src = o.inputs[0].links[0].from_socket; N = n.nodes.new
        c = N("ShaderNodeCameraData"); g = N("ShaderNodeNewGeometry"); sp = N("ShaderNodeSeparateXYZ"); n.links.new(g.outputs["Position"], sp.inputs[0])
        def M(op, a, b=None):
            q = N("ShaderNodeMath"); q.operation = op
            for i, x in enumerate((a, b)):
                if x is None: continue
                if isinstance(x, (int, float)): q.inputs[i].default_value = x
                else: n.links.new(x, q.inputs[i])
            return q.outputs[0]
        d = M('MAXIMUM', M('SUBTRACT', c.outputs["View Distance"], FOG["start"]), 0.); f = M('SUBTRACT', 1., M('EXPONENT', M('MULTIPLY', d, -FOG["dens"])))
        mr = N("ShaderNodeMapRange"); mr.inputs[1].default_value = 0; mr.inputs[2].default_value = FOG["h"]; n.links.new(sp.outputs["Z"], mr.inputs[0])
        mx = N("ShaderNodeMix"); mx.data_type = 'RGBA'; mx.inputs[6].default_value = FOG["col"]; mx.inputs[7].default_value = FOG["top"]; n.links.new(mr.outputs[0], mx.inputs[0])
        e = N("ShaderNodeEmission"); n.links.new(mx.outputs[2], e.inputs[0]); s = N("ShaderNodeMixShader"); n.links.new(f, s.inputs[0]); n.links.new(src, s.inputs[1]); n.links.new(e.outputs[0], s.inputs[2]); n.links.new(s.outputs[0], o.inputs[0]); m.cycles.emission_sampling = "NONE"
def skin(col, col2=None, rough=.55, scale=6., bump=.25, coat=.1, sss=0., emit=None, detail=4.):
    """clay with life: two tones broken by noise, and pores"""
    k = ("skin", col, col2, rough, scale, bump, coat, sss, emit)
    if k in kit._m: return kit._m[k]
    m = bpy.data.materials.new("skin"); m.use_nodes = True; n = m.node_tree; b = n.nodes["Principled BSDF"]; i = b.inputs; i["Roughness"].default_value = rough; i["Coat Weight"].default_value = coat; i["Coat Roughness"].default_value = .3
    tc = n.nodes.new("ShaderNodeTexCoord"); no = n.nodes.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value = scale; no.inputs["Detail"].default_value = detail; n.links.new(tc.outputs["Object"], no.inputs["Vector"])
    r = n.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position = .38; r.color_ramp.elements[1].position = .64; r.color_ramp.elements[0].color = lin(col2 or col); r.color_ramp.elements[1].color = lin(col); n.links.new(no.outputs[0], r.inputs[0]); n.links.new(r.outputs[0], i["Base Color"])
    if bump: bu = n.nodes.new("ShaderNodeBump"); bu.inputs["Strength"].default_value = bump; bu.inputs["Distance"].default_value = .02; n.links.new(no.outputs[0], bu.inputs["Height"]); n.links.new(bu.outputs[0], i["Normal"])
    if sss: i["Subsurface Weight"].default_value = sss; i["Subsurface Radius"].default_value = (.08, .03, .015)
    if emit: i["Emission Color"].default_value = lin(emit); i["Emission Strength"].default_value = 0.
    m.cycles.emission_sampling = "NONE"; kit._m[k] = m; return m
def beam(col, power, name="beam"):
    """light you can see in the fog: bright at the lamp, gone at the rim and far end. object z runs 0..1 along it"""
    m = bpy.data.materials.new(name); m.use_nodes = True; m["nofog"] = 1; n = m.node_tree; N = n.nodes.new; o = next(x for x in n.nodes if x.type == 'OUTPUT_MATERIAL'); n.nodes.remove(n.nodes["Principled BSDF"])
    tc = N("ShaderNodeTexCoord"); sp = N("ShaderNodeSeparateXYZ"); n.links.new(tc.outputs["Object"], sp.inputs[0]); w = N("ShaderNodeLayerWeight"); w.inputs[0].default_value = .5
    a = N("ShaderNodeMapRange"); a.interpolation_type = 'SMOOTHERSTEP'; a.inputs[1].default_value = .1; a.inputs[2].default_value = .95; a.inputs[3].default_value = 1; a.inputs[4].default_value = 0; n.links.new(w.outputs["Facing"], a.inputs[0])
    f = N("ShaderNodeMapRange"); f.interpolation_type = 'SMOOTHSTEP'; f.inputs[1].default_value = 0; f.inputs[2].default_value = 1; f.inputs[3].default_value = 1; f.inputs[4].default_value = 0; n.links.new(sp.outputs["Z"], f.inputs[0])
    x = N("ShaderNodeMath"); x.operation = 'MULTIPLY'; n.links.new(a.outputs[0], x.inputs[0]); n.links.new(f.outputs[0], x.inputs[1]); y = N("ShaderNodeMath"); y.operation = 'MULTIPLY'; y.inputs[1].default_value = power; n.links.new(x.outputs[0], y.inputs[0])
    e = N("ShaderNodeEmission"); e.inputs[0].default_value = lin(col); n.links.new(y.outputs[0], e.inputs[1]); t = N("ShaderNodeBsdfTransparent"); s = N("ShaderNodeAddShader"); n.links.new(e.outputs[0], s.inputs[0]); n.links.new(t.outputs[0], s.inputs[1]); n.links.new(s.outputs[0], o.inputs[0]); m.cycles.emission_sampling = "NONE"; m["gain"] = 1; return m, y
def clear(m, name="clear"): return m
def cm(f, lo, hi, step, key=None, smooth=True):
    """clay function -> blender mesh"""
    k = ("clay", key or f.__name__, lo, hi, step)
    if k in kit._g: return kit._g[k]
    v, fc = clay(f, lo, hi, step); me = bpy.data.meshes.new(f.__name__); me.from_pydata(v.tolist(), [], fc.tolist()); me.materials.append(None); me.polygons.foreach_set("use_smooth", [smooth] * len(me.polygons)); kit._g[k] = me; return me
def light(kind, col, e, size=.1, **k):
    l = bpy.data.lights.new("l", kind); l.energy = e; l.color = lin(col)[:3]
    if kind == 'SUN': l.angle = size
    elif kind == 'AREA': l.size = size
    else: l.shadow_soft_size = size
    for a, b in k.items(): setattr(l, a, b)
    o = bpy.data.objects.new("l", l); bpy.context.scene.collection.objects.link(o); return o

# ---------- faces that open their mouth ----------
class Face:
    """a clay head with a slit mouth. shapes: open, wide, smile, small. dark: field of the mouth hole"""
    def __init__(s, f, hole, lo, hi, step, m, slit, hinge, mw, inside="#2A060C"):
        me = cm(f, lo, hi, step).copy(); s.o = add(me, m); me.materials.append(mat(inside, .6, coat=.2)); me.materials[1]["x"] = 1
        n = len(me.vertices); v = np.empty(n * 3); me.vertices.foreach_get("co", v); v = v.reshape(-1, 3); x, y, z = v.T; s.hinge = hinge
        h = hole(P(x, y, z)); ins = h < .004; idx = np.array([p.vertices[:] for p in me.polygons]); me.polygons.foreach_set("material_index", ins[idx].all(1).astype(int))
        s.o.shape_key_add(name="Basis"); zs = slit(x)                 # height of the lip line
        band = .012 + .20 * sm(mw * .75, mw * 1.7, np.abs(x)); front = sm(hinge[1] + .02, hinge[1] - .12, y); wj = (1 - sm(-band, band, z - zs)) * front; s.wj = wj
        def key(name, d): k = s.o.shape_key_add(name=name); k.data.foreach_set("co", (v + d).ravel()); k.value = 0; k.slider_max = 2; k.slider_min = -1
        a = .55; dy, dz = y - hinge[1], z - hinge[2]; ry = dy * math.cos(a) - dz * math.sin(a); rz = dy * math.sin(a) + dz * math.cos(a); D = np.zeros_like(v); D[:, 1] = (ry - dy) * wj; D[:, 2] = (rz - dz) * wj; key("open", D); s.a = a
        near = np.exp(-((z - zs) / (mw * .9)) ** 2) * sm(hinge[1], hinge[1] - .1, y); side = np.exp(-((np.abs(x) - mw) / (mw * .7)) ** 2)
        D = np.zeros_like(v); D[:, 0] = np.sign(x) * near * sm(0, mw, np.abs(x)) * mw * .45; key("wide", D)
        D = np.zeros_like(v); D[:, 2] = near * (side * mw * .75 - np.exp(-(x / (mw * .5)) ** 2) * mw * .12); D[:, 1] = near * side * mw * .1; key("smile", D)
        D = np.zeros_like(v); D[:, 0] = -x * near * .62; D[:, 1] = -near * np.exp(-(x / mw) ** 2) * mw * .35; key("small", D)
        s.k = s.o.data.shape_keys
    def put(s, M, open=0, wide=0, smile=0, small=0):
        put(s.o, M)
        for n, v in (("open", open), ("wide", wide), ("smile", smile), ("small", small)): val(s.k, f'key_blocks["{n}"].value', float(v))
        h = V(s.hinge); s.J = M @ T(h) @ R('X', s.a * open) @ T(-h); return s.J

# ================= EL SILBON =================
# head: 1 unit tall or so, faces -Y
def sl_slit(x): return -.33 + .30 * x * x + .55 * np.abs(x) ** 3
def sil_head(p):
    q = p.mir()
    d = join(.16, ball(p.at(0, .06, .22), .33, .37, .36), rod(p, (0, -.10, -.02), (0, -.17, -.60), .25, .115))
    d = join(.10, d, rod(q, (.20, -.27, -.06), (.31, -.02, .0), .085, .06)); d = join(.10, d, rod(q, (.03, -.31, .20), (.27, -.22, .27), .065, .05))   # cheekbones, brow
    d = join(.07, d, rod(p, (0, -.30, .16), (0, -.56, -.10), .048, .06)); d = join(.05, d, rod(p, (0, -.56, -.10), (0, -.55, -.17), .055, .035)); d = join(.04, d, ball(q.at(.055, -.48, -.12), .042))                       # hooked nose
    d = join(.05, d, rod(p, (0, -.20, -.62), (0, -.30, -.74), .07, .03))                                                       # chin
    d = cut(.09, d, ball(q.at(.155, -.36, .06), .115, .12, .10)); d = cut(.14, d, ball(q.at(.33, -.24, -.27), .12, .16, .17)); d = cut(.05, d, ball(q.at(.03, -.56, -.19), .018, .03, .02))
    e = q.at(.31, .06, .02).rot('Y', .55); d = join(.05, d, cut(.03, ball(e.at(0, .03, .12), .035, .09, .20), ball(e.at(.03, .0, .12), .02, .055, .14)))   # ears
    for i, z in enumerate((.36, .44)): d = cut(.03, d, np.sqrt((p.z - z - .05 * np.cos(p.x * 9)) ** 2 + (p.y + .30) ** 2) - .012)                      # forehead lines
    d = join(.03, d, np.maximum(np.abs(p.z - sl_slit(p.x)) - .034, np.abs(np.sqrt((p.x / 1.0) ** 2 + (p.y + .02) ** 2) - .232 + .10 * (p.z + .33)) - .03) + 9 * (np.abs(p.x) > .20) + 9 * (p.y > -.05))
    return cut(.012, d, sil_hole(p))
def sil_hole(p):
    a = np.abs(p.z - sl_slit(p.x)) - .010 - .006 * np.cos(p.x * 8); b = np.sqrt((p.x / .215) ** 2 + ((p.y + .16) / .24) ** 2) - 1; inner = ball(p.at(0, -.13, -.35), .165, .11, .10)
    return np.minimum(np.maximum(np.maximum(a, b * .2), p.y + .02), inner)
def sil_whistle(p):
    q = p.mir()
    d = join(.16, ball(p.at(0, .06, .22), .33, .37, .36), rod(p, (0, -.10, -.02), (0, -.17, -.60), .25, .115))
    d = join(.10, d, rod(q, (.20, -.27, -.06), (.31, -.02, .0), .085, .06)); d = join(.10, d, rod(q, (.03, -.31, .20), (.27, -.22, .27), .065, .05))
    d = join(.07, d, rod(p, (0, -.30, .16), (0, -.56, -.10), .048, .06)); d = join(.05, d, rod(p, (0, -.56, -.10), (0, -.55, -.17), .055, .035)); d = join(.04, d, ball(q.at(.055, -.48, -.12), .042))
    d = join(.05, d, rod(p, (0, -.20, -.62), (0, -.30, -.74), .07, .03))
    d = cut(.09, d, ball(q.at(.155, -.36, .06), .115, .12, .10)); d = cut(.14, d, ball(q.at(.30, -.28, -.30), .12, .16, .19)); d = cut(.05, d, ball(q.at(.03, -.56, -.19), .018, .03, .02))
    e = q.at(.31, .06, .02).rot('Y', .55); d = join(.05, d, cut(.03, ball(e.at(0, .03, .12), .035, .09, .20), ball(e.at(.03, .0, .12), .02, .055, .14)))
    m = p.at(0, -.36, -.36).rot('X', math.pi / 2); d = join(.10, d, rod(p, (0, -.2, -.36), (0, -.34, -.36), .11, .08)); d = join(.03, d, ring(m, .058, .034)); a = np.arctan2(m.y, m.x); d = d + .006 * np.cos(a * 14) * np.exp(-((np.sqrt(m.x ** 2 + m.y ** 2) - .08) / .05) ** 2) * (np.abs(m.z) < .12)
    return cut(.03, d, rod(p, (0, -.5, -.36), (0, -.2, -.36), .034))
def sil_palm(p):       # z = towards the fingers
    d = join(.08, ball(p.at(0, 0, .16), .15, .07, .19), rod(p, (0, 0, -.05), (0, 0, .1), .06, .08)); return join(.05, d, *[rod(p, (x, .02, .10), (x * 1.35, 0, .33), .035, .042) for x in (-.11, -.037, .037, .11)])
def bone_(p): return join(.05, rod(p, (0, 0, 0), (0, 0, 1), .034), *[ball(p.at(sx * .042, 0, z), .052) for sx in (1, -1) for z in (-.01, 1.01)])
def limb(p):           # a dry stick of an arm, z 0..1: knots, sinew
    a = np.arctan2(p.y, p.x); r = .058 + .020 * np.exp(-((p.z - .28) / .16) ** 2) + .004 * np.sin(p.z * 34) + .006 * np.sin(3 * a + 5 * p.z); d = np.sqrt(p.x ** 2 + p.y ** 2) - r; d = np.maximum(d, np.abs(p.z - .5) - .5); return join(.08, d, ball(p, .085, .08, .075), ball(p.at(0, 0, 1), .08, .08, .07))
def sil_chest(p):      # z 0 hip .. 2 shoulders
    q = p.mir(); d = join(.35, ball(p.at(0, .08, 1.35), .48, .34, .62), ball(p.at(0, .02, .15), .30, .22, .28), rod(p, (0, .05, .1), (0, .1, 1.2), .17, .2)); d = join(.15, d, rod(q, (.1, .1, 1.78), (.62, .08, 1.72), .12, .10))
    for i in range(6): z = .82 + i * .155; d = d + .030 * np.exp(-((p.z - z - .22 * np.abs(p.x) + .10) / .030) ** 2) * (p.y < .15) * sm(.02, .08, np.abs(p.x))
    return d
class Silbon:
    """about 7.5 m of him. put(...) takes world points for hands and feet"""
    def __init__(s, whistle=True, bones=0):
        sk = s.sk = skin("#9FB3A0", "#5B7468", .5, 7., .35, .25, .12, emit="#FF3A08"); dk = skin("#7C9186", "#40564F", .6, 5., .5, emit="#FF3A08"); s.dk = dk
        s.f = Face(sil_head, sil_hole, (-.55, -.75, -.85), (.55, .5, .7), .0125, sk, sl_slit, (0, .06, -.16), .20); s.w = add(cm(sil_whistle, (-.55, -.75, -.85), (.55, .5, .7), .0125), sk) if whistle else None
        tm = mat("#D9C48E", .35, coat=.5); up, lo = [], []
        r = random.Random(3)
        for i in range(-5, 6):
            x = i * .036; y = -.02 - .235 * math.sqrt(max(.02, 1 - (x / .235) ** 2)) + .02; z = float(sl_slit(np.array(x)))
            up.append((capsule(.0175, .055, 12), tm, T((x, y + .01, z + .035)) @ R('X', math.pi) @ R('Y', r.uniform(-.15, .15)) @ S(1, .7, r.uniform(.85, 1.35)))); lo.append((capsule(.0165, .05, 12), tm, T((x * .94, y + .025, z - .04)) @ R('Y', r.uniform(-.15, .15)) @ S(1, .7, r.uniform(.8, 1.3))))
        s.up, s.lo = Prop(up), Prop(lo + [(sphere(20), mat("#7A2030", .3, coat=.6), T((0, -.10, -.42)) @ S(.10, .13, .03))])
        s.em = mat("#FF7A0C", .3, emit=5.); s.em["nofog"] = 1; s.eye = [add(sphere(24), s.em) for _ in "12"]; s.pu = [add(sphere(16), mat("#140300", .2)) for _ in "12"]; s.lid = [add(sphere(32), skin("#8FA391", "#7F9484", .5, .8, .05, .2)) for _ in "12"]
        # hat: a wide llanero straw hat, chewed by years
        def hat(key, n=96):
            vs, fs = [], []; pr = [(0, .33), (.12, .35), (.22, .34), (.285, .27), (.325, .15), (.345, .05), (.42, .0), (.70, -.04), (1.02, -.02), (1.32, .05)]; rr = random.Random(8); nk = [rr.uniform(.93, 1.0) - (.16 if rr.random() < .07 else 0) for _ in range(n)]
            for j, (q, z) in enumerate(pr):
                for i in range(n):
                    a = i / n * 2 * math.pi; e = nk[i] if j == len(pr) - 1 else 1; sg = 0 if j < 6 else (.10 * math.cos(2 * a) + .03 * math.sin(5 * a)) * (q - .33) / .7; dn = -.10 * (1 - math.cos(a * 2)) * .3 if j < 3 else 0; vs.append((q * e * math.cos(a), q * e * math.sin(a) * 1.05, z + sg + dn))
            fs = [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(len(pr) - 1) for i in range(n)]; return mesh((key,), vs, fs)
        st = bpy.data.materials.new("straw"); st.use_nodes = True; nt = st.node_tree; b = nt.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = .7; tc = nt.nodes.new("ShaderNodeTexCoord"); wv = nt.nodes.new("ShaderNodeTexWave"); wv.wave_type = 'RINGS'; wv.rings_direction = 'Z'; wv.inputs["Scale"].default_value = 9; wv.inputs["Distortion"].default_value = 1.2; cr = nt.nodes.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color = lin("#5A4322"); cr.color_ramp.elements[1].color = lin("#B8924E"); nt.links.new(tc.outputs["Object"], wv.inputs["Vector"]); nt.links.new(wv.outputs[0], cr.inputs[0]); nt.links.new(cr.outputs[0], b.inputs["Base Color"])
        s.hat = Prop([(hat("silhat"), st, S(1)), (lathe(("band",), [(.348, .05), (.350, .08), (.342, .12), (.330, .14)], 48, 12), mat("#5A1414", .7), S(1, 1.05, 1))])
        hr = mat("#141A1C", .7); rr = random.Random(2); s.hair = Prop([(tube(("hair", i), [V((0, 0, -k * (.09 + .02 * (i % 3)))) + V((.03 * math.sin(k * 1.3 + i), .03 * math.cos(k + i * 2), 0)) for k in range(9)], .019, 6), hr, T((.31 * math.cos(a), .07 + .33 * math.sin(a), .30))) for i, a in enumerate(np.linspace(-.45, math.pi + .45, 40))])
        s.neck = [add(sphere(20), dk) for _ in range(9)]; s.nk = [add(limb_me(), sk) for _ in range(2)]
        s.ch = add(cm(sil_chest, (-.95, -.6, -.35), (.95, .7, 2.2), .03), sk)
        # torn poncho
        def poncho():
            n, m = 96, 14; vs = []; rr = random.Random(5); tr = [rr.uniform(.75, 1.05) if i % 2 else rr.uniform(.45, .95) for i in range(n)]
            for j in range(m):
                k = j / (m - 1)
                for i in range(n):
                    a = i / n * 2 * math.pi; q = k * (1 if j < m - 1 else 1); L = k * tr[i] if j > m - 4 else k * (1 - .0); w = .20 + .62 * math.sin(min(1, q * 1.7) * math.pi / 2) + .22 * q + .05 * math.sin(9 * a) * q + .03 * math.sin(17 * a + 2) * q; sq = 1 - .32 * abs(math.sin(a)) ** 1.5
                    z = 1.95 - .16 * min(1, q * 2.5) - max(0, q - .22) * 2.0 * (tr[i] if j > m - 5 else 1) + .10 * abs(math.cos(a)) * (q < .5); vs.append((w * math.cos(a), .08 + w * sq * math.sin(a), z))
            return mesh(("poncho",), vs, [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(m - 1) for i in range(n)])
        s.po = add(poncho(), skin("#6B1F1C", "#2C0F14", .85, 3.5, .5, 0)); s.po2 = add(mesh(("trim",), *poncho_trim()), mat("#C9A24A", .8))
        s.arm = [[add(limb_me(), sk) for _ in "12"] for _ in "12"]; s.leg = [[add(limb_me(), dk) for _ in "12"] for _ in "12"]; s.foot = [Prop([(cm(sil_foot, (-.25, -.75, -.12), (.25, .35, .3), .02), dk, S(1))]) for _ in "12"]
        s.palm = [add(cm(sil_palm, (-.25, -.15, -.15), (.25, .15, .45), .0125), sk) for _ in "12"]; s.fin = [[[add(limb_me(), sk) for _ in range(3)] for _ in range(5)] for _ in "12"]; s.nail = [[add(cyl(12, .05), mat("#2A2620", .4)) for _ in range(5)] for _ in "12"]
        # the sack of bones
        s.sack = Prop([(cm(sackf, (-.9, -.9, -1.05), (.9, .9, 1.0), .03), skin("#A98E63", "#6B5638", .95, 9., .6, 0), S(1)), (ringme(), mat("#5A4322", .9), T((0, 0, .60)) @ S(.27))] + [(bmesh_bone(), mat("#EDE3C8", .5), T((x, y, .55)) @ R('X', a) @ R('Y', b_) @ S(.75)) for x, y, a, b_ in ((.05, 0, .2, .3), (-.08, .05, -.3, -.25), (.0, -.08, .5, -.1))])
    def pose(s, hip, chest, head, HR=None, hands=((0, 0, 0), (0, 0, 0)), feet=((.4, 0, 0), (-.4, 0, 0)), hq=(None, None), curl=(.4, .4), spread=(1, 1), open=0, wide=0, smile=0, whistle=False, eye=1., look=(0, 0), blink=0, lid=.25, sack=None, hat=None, hat_on=True, knee=(0, -1, 0), elbow=None, glow=0, body_scale=1.):
        """hip, chest (shoulders), head: world points. HR: 4x4 rotation of the head"""
        hip, chest, head = V(hip), V(chest), V(head); up = (chest - hip).normalized(); fw = (HR or S(1)).to_3x3() @ V((0, -1, 0)); s.up_ = up
        sd = up.cross(V(knee) * 1.0).normalized() if abs(up.dot(V(knee))) < .97 else V((1, 0, 0)); 
        if sd.dot((HR or S(1)).to_3x3() @ V((1, 0, 0))) < 0: sd = -sd
        bk = -(up.cross(sd)) ; bk = sd.cross(up) * -1 ; Q = Matrix((sd, sd.cross(up) * -1, up)).transposed()
        if Q.determinant() < 0: Q = Matrix((sd, sd.cross(up), up)).transposed()
        L = (chest - hip).length; B = T(hip) @ Q.to_4x4(); s.B = B; put(s.ch, B @ S(1, 1, L / 1.8)); C = B @ S(1, 1, L / 1.8); put(s.po, C @ S(body_scale)); put(s.po2, C @ S(body_scale))
        HR = HR or S(1); H = T(head) @ HR; s.H = H; a0 = C @ V((0, .05, 1.85)); b0 = H @ V((0, .16, -.10)); mid = (a0 + b0) / 2 + up * (.25 * (b0 - a0).length) - (H.to_3x3() @ V((0, -1, 0))) * .15
        be = lambda k: a0 * (1 - k) ** 2 + mid * 2 * k * (1 - k) + b0 * k * k
        for i, o in enumerate(s.neck): put(o, T(be((i + .5) / 9)) @ S(.115 + .02 * math.cos(i * 2.2)))
        seg(s.nk[0], be(0), be(.52), 1); seg(s.nk[1], be(.48), be(1), 1)
        J = s.f.put(H if not whistle else ZERO, open, wide, smile); s.up.put(H if not whistle else ZERO); s.lo.put(J if not whistle else ZERO)
        if s.w: put(s.w, H if whistle else ZERO)
        for i, sx in enumerate((1, -1)):
            E = H @ T((sx * .155, -.305, .06)); put(s.eye[i], E @ S(.056 * eye)); put(s.pu[i], E @ T((look[0] * .03, -.052 * eye, look[1] * .03)) @ S(.017 * eye, .014, .024 * eye)); put(s.lid[i], E @ T((sx * .005, .012, .075 - .055 * lid - .06 * blink)) @ R('Y', sx * -.42 * (1 - blink)) @ S(.105, .074, .042))
        s.hat.put((hat if hat is not None else H @ T((0, .07, .34)) @ R('X', -.13)) if hat_on or hat is not None else ZERO); s.hair.put(H)
        for i, sx in enumerate((1, -1)):
            sh = C @ V((sx * .62, .06, 1.72)); h = V(hands[i]); el = V(elbow[i]) if elbow else Q @ V((sx * .9, .7, -.5)); e, h = ik(sh, h, 1.95, 1.95, el); seg2(s.arm[i][0], sh, e, 1.25); seg2(s.arm[i][1], e, h, 1.05)
            d = (h - e).normalized(); q = (hq[i].to_4x4() if hq[i] is not None else d.to_track_quat('Z', 'Y').to_matrix().to_4x4()); G = T(h) @ q @ S(1.35); s.__dict__["QL" if i == 0 else "QR"] = G; put(s.palm[i], G)
            for j in range(5):
                th = j == 4; x = (-.135 + j * .09) if not th else -sx * .13; an = (x * 1.9 * spread[i] if not th else -sx * .95); M = G @ T((x, 0, .31 - 1.2 * x * x) if not th else (x, -.02, .10)) @ R('Y', an); l = ((.24, .20, .17) if not th else (.18, .15, .12)); c = curl[i] * (1.0 if not th else .7)
                for k in range(3):
                    M = M @ R('X', c * (.55, 1., .8)[k]); put(s.fin[i][j][k], M @ S(.45, .45, l[k])); M = M @ T((0, 0, l[k]))
                put(s.nail[i][j], M @ T((0, 0, .05)) @ S(.026, .02, .12))
            hp = B @ V((sx * .20, .02, .05)); ft = V(feet[i]) + V((0, 0, .22)); k, ft = ik(hp, ft, 2.05, 2.05, V(knee) + sd * sx * .25); seg2(s.leg[i][0], hp, k, 1.6); seg2(s.leg[i][1], k, ft, 1.25); s.foot[i].put(T(ft - V((0, 0, .18))) @ fyaw(knee))
        s.sack.put(sack if sack is not None else B @ T((-.25, .85, L * .62)) @ R('X', -.25))
        if (s.sk, "g") : val(s.sk.node_tree, 'nodes["Principled BSDF"].inputs["Emission Strength"].default_value', float(glow))
    def hide(s):
        s.pose((0, 60, -40), (0, 60, -37), (0, 60, -36))
def fyaw(d): return R('Z', math.atan2(d[0], -d[1]) if abs(d[0]) + abs(d[1]) > 1e-3 else 0)
def seg2(o, a, b, w):
    d = b - a; put(o, T(a) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4() @ S(w, w, max(1e-3, d.length)))
def limb_me(): return cm(limb, (-.12, -.12, -.1), (.12, .12, 1.1), .0125)
def bmesh_bone(): return cm(bone_, (-.12, -.08, -.08), (.12, .08, 1.08), .0125)
def ringme(): return cm(ropef, (-1.3, -1.3, -.3), (1.3, 1.3, .3), .05)
def ropef(p): return ring(p, 1., .14) + .03 * np.sin(np.arctan2(p.y, p.x) * 24 + p.z * 8)
def sil_foot(p):
    d = join(.12, rod(p, (0, .12, .02), (0, -.25, .0), .085, .10), rod(p, (0, 0, .2), (0, .03, .02), .08, .08)); return join(.04, d, *[rod(p, (x, -.26, 0), (x * 1.6, -.58 + abs(x + .02) * .9, -.03), .045, .032) for x in (-.09, -.03, .03, .09)])
def sackf(p):
    a = np.arctan2(p.y, p.x); d = join(.25, ball(p.at(0, 0, -.25), .72, .66, .66), rod(p, (0, 0, .2), (0, 0, .62), .30, .20)); d = join(.18, d, rod(p, (0, 0, .62), (0, 0, .82), .20, .34)); d = d + .03 * np.sin(9 * a + 4 * p.z) * sm(-.6, .3, p.z) + .035 * np.sin(5 * p.x + 3) * np.sin(6 * p.y) * np.sin(6 * p.z)
    return cut(.05, d, rod(p, (0, 0, .5), (0, 0, 1.1), .14, .30))
def poncho_trim():
    n = 96; vs = []
    for z0, dz in ((0, 0), (1, .10)):
        q = .62 + z0 * .05
        for i in range(n):
            a = i / n * 2 * math.pi; w = .20 + .62 * math.sin(min(1, q * 1.7) * math.pi / 2) + .22 * q + .05 * math.sin(9 * a) * q + .03 * math.sin(17 * a + 2) * q + .012; sq = 1 - .32 * abs(math.sin(a)) ** 1.5; vs.append((w * math.cos(a), .08 + w * sq * math.sin(a), 1.95 - .16 - (q - .22) * 2.0))
    return vs, [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)]

# ================= NICO, his dog and the truck =================
def nico_head(p):      # neck joint at 0, faces -Y; the skull is .56 tall
    q = p.mir(); d = join(.12, ball(p.at(0, .02, .33), .235, .235, .235), ball(p.at(0, -.03, .16), .20, .19, .15)); d = join(.05, d, ball(q.at(.115, -.14, .15), .085, .075, .07))    # cheeks
    d = join(.05, d, ball(p.at(0, -.13, .035), .085, .075, .055)); d = join(.035, d, rod(p, (0, -.20, .27), (0, -.285, .205), .030, .052)); d = join(.03, d, ball(q.at(.045, -.235, .195), .028))    # chin, nose
    d = cut(.05, d, ball(q.at(.092, -.255, .315), .072, .06, .078)); d = join(.03, d, rod(q, (.03, -.205, .425), (.16, -.165, .395), .020, .018))
    e = q.at(.235, .03, .25).rot('Z', -.5); d = join(.03, d, cut(.02, ball(e.at(.02, .0, 0), .055, .030, .085), ball(e.at(.03, -.028, .0), .032, .018, .055))); d = join(.06, d, rod(p, (0, .02, -.14), (0, .02, .06), .095, .10))
    d = join(.015, d, np.maximum(np.abs(p.z - n_slit(p.x)) - .022, np.abs(np.sqrt((p.x / 1.05) ** 2 + (p.y + .035) ** 2) - .178) - .012) + 9 * (np.abs(p.x) > .085) + 9 * (p.y > -.05)); return cut(.006, d, nico_hole(p))
def n_slit(x): return .112 + .9 * x * x
def nico_hole(p):
    a = np.abs(p.z - n_slit(p.x)) - .0045; b = np.sqrt((p.x / .088) ** 2 + ((p.y + .13) / .13) ** 2) - 1; return np.minimum(np.maximum(np.maximum(a, b * .1), p.y + .05), ball(p.at(0, -.10, .105), .072, .065, .045))
def bill(p): return np.maximum(np.maximum(np.abs(p.z + 1.1 * p.x ** 2) - .011, np.sqrt((p.x / .21) ** 2 + ((p.y - .06) / .20) ** 2) * .2 - .2), p.y - .10)
class Nico(Pin):
    """keeps the kit's body, arms and legs; new clay head, cap, shirt and dungarees"""
    LEG = .46
    def __init__(s):
        def cl_(d):
            for x in range(0, 2048, 128): d.rectangle((x, 0, x + 46, 560), fill="#8E2F1C")
            for y in range(0, 560, 96): d.rectangle((0, y, 2048, y + 30), fill="#E08A3A")
            d.rectangle((0, 560, 2048, 1024), fill="#2C4A7A"); d.rectangle((820, 330, 1228, 600), fill="#2C4A7A"); d.rectangle((900, 420, 1148, 560), outline="#D9A441", width=6)
            for x in (850, 1160): d.polygon([(x, 340), (x + 40, 340), (x + (30 if x < 1000 else 10), 0), (x + (-10 if x < 1000 else -30), 0)], fill="#2C4A7A"); d.ellipse((x + 2, 345, x + 36, 379), fill="#F0C050")
        super().__init__("#E0A070", cloth("nico", "#C9502A", cl_), legs="#2C4A7A", shoe="#5A3A22", brow="#2A1810", sleeve="#C9502A")
        s.sk = sk = skin("#E6A878", "#D8946A", .5, 9., .06, .15, .12); s.f = Face(nico_head, nico_hole, (-.34, -.38, -.18), (.34, .32, .62), .0068, sk, n_slit, (0, .0, .13), .085, "#3A0A12"); s.off = [s.head, s.nose, s.mo, s.te, s.tg, s.sm] + s.br
        w = mat("#FFFFFF", .12, coat=1.); s.ir = [add(sphere(24), mat("#4A2A12", .1, coat=1.)) for _ in "12"]; ld = mat("#DFA070", .5, coat=.1); s.lid = [add(dome(), ld) for _ in "12"]; s.lo_ = [add(dome(), ld) for _ in "12"]; s.brw = [add(capsule(.0175, .095, 16), mat("#2A1810", .7)) for _ in "12"]
        s.tup = Prop([(tube(("nteeth",), [V((x, -.035 - .168 * math.sqrt(1 - (x / .1) ** 2), float(n_slit(np.array(x))) - .010)) for x in np.linspace(-.07, .07, 13)], .013, 10), w, S(1))]); s.ton = Prop([(sphere(24), mat("#D0566A", .35, coat=.5), T((0, -.095, .070)) @ S(.045, .055, .014))])
        h = mat("#2A1810", .6); r = random.Random(4); hr = [(sphere(32), h, T((0, .045, .36)) @ S(.243, .235, .225))]
        for i in range(26): a = r.uniform(-.35, math.pi + .35); e = r.uniform(-.25, .35); hr.append((sphere(14), h, T((.228 * math.cos(a) * math.cos(e), .045 + .222 * math.sin(a) * math.cos(e), .33 + .2 * math.sin(e))) @ S(.05, .05, .062)))
        c = mat("#1FA39A", .7); cap = [(lathe(("ncap",), [(0, .225), (.12, .205), (.215, .12), (.262, .0), (.262, -.02)][::-1], 48, 30), c, T((0, .05, .452)) @ R('X', -.24)), (sphere(16), mat("#F2E6C8", .6), T((0, .0, .675)) @ S(.022)), (cm(bill, (-.25, -.3, -.08), (.25, .2, .12), .008), c, T((0, -.225, .512)) @ R('X', -.22)), (box(.17, .012, .10, .005), mat("#F2E6C8", .7), T((0, -.195, .52)) @ R('X', -.42))]
        s.body.data = s.body.data.copy(); s.body.data.transform(Matrix.Diagonal((.80, .80, 1, 1))); s.hs = Prop(hr); s.cap = Prop(cap[:3])
    def pose(s, *a, sq=1., **k): super().pose(*a, sq=.74 * sq, **k)
    def face(s, open=0, wide=0, smile=0, small=0, brow=(0, 0), look=(0, 0), blink=0, eye=1., lid=.12, cap=None):
        """brow: (height, angry + / worried -)"""
        H = s.H; [put(o, ZERO) for o in s.off + s.ew + s.ep + s.eg]; J = s.f.put(H, open, wide, smile, small); th = ss(.12, .30, open); s.tup.put(H @ T((0, .03 * (1 - th), .012 * (1 - th))) @ S(1 + .2 * wide - .35 * small, 1, 1) if th > .01 else ZERO); s.ton.put(J); s.hs.put(H); s.cap.put(cap or H)
        for i, sx in enumerate((1, -1)):
            E = H @ T((sx * .092, -.183, .315)); e = .077 * (1 + .16 * (eye - 1)); put(s.ew[i], E @ S(e * 1.02, e, e * (1 + .22 * (eye - 1)) * 1.08)); lx, lz = look[0] * .55, look[1] * .45; D = E @ R('Z', lx) @ R('X', -lz)
            put(s.ir[i], D @ T((0, -e * .80, 0)) @ S(.036 / (eye ** .5), .021, .038 / (eye ** .5))); put(s.ep[i], D @ T((0, -e * .955, 0)) @ S(.020 / eye, .010, .022 / eye)); put(s.eg[i], D @ T((.014, -e * 1.05, .017)) @ S(.0085))
            up = lerp(-.62 - .3 * (eye - 1), .42, max(blink, lid)); put(s.lid[i], E @ R('Y', sx * brow[1] * .18) @ R('X', up) @ S(e * 1.10, e * 1.09, e * 1.13)); put(s.lo_[i], E @ R('X', math.pi + .78 + .2 * (eye - 1) - .36 * blink) @ S(e * 1.09, e * 1.07, e * 1.10))
            put(s.brw[i], H @ T((sx * .098, -.243 + .004 * brow[0], .410 + brow[0] * .020)) @ R('Z', -sx * .30) @ R('Y', sx * (math.pi / 2 - .05 - brow[1] * .45)) @ T((0, 0, -.05)))
def dome():
    """an eyelid: the upper-back half of a ball, edge facing forward"""
    n, m = 32, 12; vs = [(math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)) for e in np.linspace(0, math.pi / 2, m) for a in np.arange(n) / n * 2 * math.pi]; return mesh(("dome",), vs, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)])
# ---- Pulga: a very small dog ----
def dog_head(p):
    q = p.mir(); d = join(.06, ball(p.at(0, 0, .02), .125, .12, .115), ball(p.at(0, -.115, -.035), .055, .07, .042)); d = join(.03, d, ball(q.at(.06, -.06, -.04), .05)); d = join(.03, d, rod(p, (0, .05, -.05), (0, .12, -.14), .06, .062)); return cut(.03, d, ball(q.at(.062, -.105, .03), .038, .03, .04))
def dog_ear(p): return cut(.02, ball(p.at(0, 0, .11), .062, .022, .135), ball(p.at(0, -.020, .10), .040, .016, .10))
def dog_body(p): d = join(.10, ball(p.at(0, -.09, .02), .10, .11, .115), ball(p.at(0, .12, 0), .082, .11, .085)); return join(.05, d, *[rod(p, (sx * .055, y, -.03), (sx * .058, y - .01, -.10), .040, .026) for sx in (1, -1) for y in (-.12, .15)])
class Pulga:
    def __init__(s):
        c = skin("#F4E6CC", "#E9D2AC", .6, 5., .08, .05); br = skin("#8A5230", "#6E3E22", .6, 12., .08, .05); k = mat("#0B0B10", .1, coat=1.); w = mat("#FFFFFF", .15, coat=1.); s.b = Prop([(cm(dog_body, (-.2, -.3, -.2), (.2, .32, .2), .008), c, S(1)), (ringme(), mat("#D8322A", .5), T((0, -.145, .09)) @ R('X', .7) @ S(.078, .078, .12)), (sphere(16), mat("#FFD23F", .2, metal=1.), T((0, -.225, .045)) @ S(.02))])
        s.h = Prop([(cm(dog_head, (-.2, -.25, -.25), (.2, .25, .2), .006), c, S(1)), (sphere(20), k, T((0, -.183, -.018)) @ S(.022, .016, .016)), (sphere(32), br, T((.062, -.048, .045)) @ S(.066, .062, .066))]); s.e = [add(sphere(24), w) for _ in "12"]; s.p = [add(sphere(20), k) for _ in "12"]; s.g = [add(sphere(10), mat("#FFFFFF", .2, emit=1.)) for _ in "12"]; s.l = [add(dome(), x) for x in (mat("#7C482A", .6), mat("#EFDEC0", .6))]
        s.j = Prop([(sphere(24), c, T((0, -.055, 0)) @ S(.040, .062, .018)), (sphere(20), mat("#E8657A", .4), T((0, -.06, .012)) @ S(.026, .05, .010))]); s.ear = [add(cm(dog_ear, (-.09, -.05, -.05), (.09, .05, .27), .006), br) for _ in "12"]
        s.lg = [add(capsule(.021, .13, 16), c) for _ in range(4)]; s.ft = [add(sphere(16), c) for _ in range(4)]; s.t = add(capsule(.011, .13, 14), c)
    def pose(s, M, head=(0, 0, 0), jaw=0, ear=0, blink=0, look=(0, 0), tail=0, run=None, curl=0, eye=1., brave=0):
        """M: middle of the body, .27 above the floor. curl: 1 = asleep in a ball"""
        s.b.put(M @ S(1, 1, 1)); H = M @ T((0, -.20 + .03 * curl, .21 - .20 * curl)) @ R('Z', head[0] + curl * 1.1) @ R('X', head[1] + .15 * curl) @ R('Y', head[2]); s.H = H; s.h.put(H); s.j.put(H @ T((0, -.05, -.062)) @ R('X', .1 + jaw * .75))
        for i, sx in enumerate((1, -1)):
            E = H @ T((sx * .062, -.088, .035)); put(s.e[i], E @ S(.042 * eye)); D = E @ R('Z', look[0] * .5) @ R('X', -look[1] * .4); z = 1 - ss(.6, 1, blink); put(s.p[i], D @ T((0, -.026 * eye, 0)) @ S(.026) if z else ZERO); put(s.g[i], D @ T((.010, -.052, .012)) @ S(.0065) if z else ZERO); put(s.l[i], E @ R('Y', -sx * .25 * brave) @ R('X', lerp(-.45, .75, max(blink, .35 * brave))) @ S(.046 * eye, .0465 * eye, .047 * eye))
            put(s.ear[i], H @ T((sx * .075, .02, .09)) @ R('Y', sx * (.45 + ear)) @ R('Z', sx * -.3) @ R('X', .1))
        for i, (x, y) in enumerate(((.06, -.13), (-.06, -.13), (.06, .15), (-.06, .15))):
            ph = 0 if run is None else math.sin(run + (0, 2.4, 3.4, 5.6)[i]); a = M @ V((x, y, -.09)); f = M @ V((x * 1.1, y + ph * .1 - curl * (.08 if i < 2 else -.05), -.235 + max(0, -ph) * .05 + curl * .12)); seg(s.lg[i], a, f, .13); put(s.ft[i], T(f) @ M.to_3x3().normalized().to_4x4() @ T((0, -.015, -.008)) @ S(.026, .036, .019))
        put(s.t, M @ T((0, .21, .04)) @ R('Y', tail) @ R('X', -.5))
# ---- the truck: 4.3 m, front is -Y, wheels on z 0 ----
def rbox(p, a, b, c, r): return slab(p, a, b, c, r)
def tr_body(p):
    q = p.mir(); cab = join(.12, rbox(p.at(0, .30, 1.00), .80, .66, .36, .14), rbox(p.at(0, .34, 1.50), .68, .54, .36, .20)); hood = join(.10, rbox(p.at(0, -1.02, .90), .50, .80, .24, .16), ball(p.at(0, -1.05, 1.00), .46, .85, .27))
    d = join(.10, cab, hood); bed = cut(.02, rbox(p.at(0, 1.60, .92), .76, .72, .32, .05), rbox(p.at(0, 1.60, 1.10), .69, .65, .34, .03)); d = np.minimum(d, bed)
    d = cut(.03, d, rbox(p.at(0, .34, 1.27), .66, .49, .50, .14))                                        # room inside
    d = cut(.03, d, rbox(p.at(0, -.30, 1.56).rot('X', 0), .56, .40, .20, .10)); d = cut(.03, d, rbox(p.at(0, .36, 1.56), 1.2, .36, .19, .10)); d = cut(.03, d, rbox(p.at(0, .95, 1.58), .50, .30, .16, .08))   # windows
    for y, L in ((-1.10, .52), (1.62, .50)):
        f = ball(q.at(.74, y, .62), .22, L, .36); d = join(.06, d, f); d = cut(.03, d, disc(P(q.z - .40, q.y - y, q.x - .86), .40, .30))
    d = join(.05, d, rbox(q.at(.80, .28, .50), .10, .72, .035, .03)); return d
def tr_grille(p):
    d = rbox(p.at(0, 0, 0), .34, .05, .24, .10)
    for i in range(-3, 4): d = cut(.012, d, rbox(p.at(i * .088, -.05, 0), .022, .05, .19, .015))
    return d
def tyre(p): a = np.arctan2(p.y, p.x); return ring(P(p.x, p.y, p.z), .27, .10) + .012 * (np.sin(a * 26 + 6 * np.sign(p.z)) > .2) * (np.sqrt(p.x ** 2 + p.y ** 2) > .33)
def wheel(p): return ring(p, .175, .022)
class Truck:
    def __init__(s, chili=True, lamp=900., cone=True):
        pa = skin("#F0A81E", "#E59A18", .32, 2.2, .04, .9); ch = mat("#D9E2E6", .18, metal=.9); dk = mat("#15171C", .7)
        it = [(cm(tr_body, (-1.05, -2.0, .2), (1.05, 2.45, 2.0), .021), pa, S(1)), (cm(tr_grille, (-.42, -.15, -.32), (.42, .15, .32), .0125), ch, T((0, -1.86, .86))), (capsule(.065, 1.5, 20), ch, T((-.75, -1.98, .50)) @ R('Y', math.pi / 2)), (capsule(.055, 1.45, 20), ch, T((-.72, 2.36, .55)) @ R('Y', math.pi / 2)),
              (box(1.24, .95, .22, .06), mat("#7A3A22", .8), T((0, .38, .92))), (box(1.24, .16, .55, .07), mat("#7A3A22", .8), T((0, .76, 1.20)) @ R('X', -.12)), (box(1.26, .22, .16, .06), mat("#3A2A22", .6), T((0, -.22, 1.24))), (box(1.0, 3.6, .12, .03), dk, T((0, .2, .42)))]
        for sx in (1, -1): it += [(sphere(32), ch, T((sx * .70, -1.52, .80)) @ S(.175, .19, .175)), (sphere(20), ch, T((sx * .93, -.25, 1.36)) @ S(.10, .035, .08)), (capsule(.012, .16, 10), ch, T((sx * .80, -.22, 1.32)) @ R('Y', sx * 1.3)), (sphere(16), mat("#FF2A14", .2, emit=1.6), T((sx * .72, 2.10, .74)) @ S(.05, .03, .06))]
        s.b = Prop(it); s.glass = mat("#FFE2A0", .1, emit=14.); s.hl = [add(sphere(24), s.glass) for _ in "12"]
        s.wh = [Prop([(cm(tyre, (-.42, -.42, -.13), (.42, .42, .13), .016), dk, S(1)), (cyl(28), ch, S(.19, .19, .14)), (sphere(20), ch, T((0, 0, .07)) @ S(.09, .09, .04))]) for _ in range(4)]; s.st = Prop([(cm(wheel, (-.24, -.24, -.06), (.24, .24, .06), .01), dk, S(1)), (capsule(.012, .30, 10), dk, T((-.15, 0, 0)) @ R('Y', math.pi / 2)), (sphere(16), ch, S(.04, .04, .025))])
        s.sp = [light('SPOT', "#FFD28A", lamp, .08, spot_size=.95, spot_blend=.6) for _ in "12"]; s.lamp = lamp; s.cab = light('POINT', "#FFB060", 9., .12); s.cone = []
        if cone:
            m, y = beam("#FFD28A", .34); s.cg = y; me = mesh(("cone",), [(((.12 + .88 * j / 12) * math.cos(a)), ((.12 + .88 * j / 12) * math.sin(a)), j / 12) for j in range(13) for a in np.arange(48) / 48 * 2 * math.pi], [(j * 48 + i, j * 48 + (i + 1) % 48, (j + 1) * 48 + (i + 1) % 48, (j + 1) * 48 + i) for j in range(12) for i in range(48)]); s.cone = [add(me, m) for _ in "12"]
            for o in s.cone: o.visible_shadow = False; o.visible_diffuse = o.visible_glossy = False
        s.crate = []; s.pep = []; r = random.Random(7)
        wd = skin("#A8743A", "#8A5A2A", .85, 5., .3, 0)
        for x, y in ((-.36, 1.32), (.36, 1.32), (-.36, 1.92), (.36, 1.92)):
            it = [(box(.62, .54, .03, .005), wd, T((0, 0, .02)))]
            for z in (.08, .22, .36): it += [(box(.64, .025, .10, .008), wd, T((0, sy * .27, z))) for sy in (1, -1)] + [(box(.025, .54, .10, .008), wd, T((sx * .31, 0, z))) for sx in (1, -1)]
            s.crate.append((Prop(it), T((x, y, .80)) @ R('Z', r.uniform(-.05, .05)))); 
        me = chili_me(); rd = mat("#E0180C", .16, coat=1.); gr = mat("#3E8A2A", .5)
        if chili:
            for c in range(4):
                for i in range(20): s.pep.append((Prop([(me, rd, S(1)), (capsule(.012, .05, 8), gr, T((0, 0, -.01)) @ R('X', math.pi))]), s.crate[c][1] @ T((r.uniform(-.23, .23), r.uniform(-.19, .19), r.uniform(.33, .46))) @ R('Z', r.uniform(0, 6.3)) @ R('X', r.uniform(1.1, 1.9)) @ S(1.15)))
    def put(s, M, spin=0, steer=0, on=1., cab=1., crates=True, squash=1., free=None):
        s.M = M; s.b.put(M @ S(1, 1, squash))
        for i, sx in enumerate((1, -1)):
            h = M @ T((sx * .70, -1.60, .80)); put(s.hl[i], h @ S(.135, .135, .135)); q = h @ R('X', math.pi / 2 - .07); s.sp[i].rotation_mode = 'QUATERNION'; put(s.sp[i], h @ T((0, -.22, 0)) @ R('X', math.pi / 2 - .09)); val(s.sp[i].data, "energy", max(0., s.lamp * on))
            if s.cone: put(s.cone[i], h @ T((0, -.10, 0)) @ R('X', math.pi / 2 + .07) @ S(1.9, 1.9, 8.5) if on > .02 else ZERO)
        val(s.glass.node_tree, 'nodes["Principled BSDF"].inputs["Emission Strength"].default_value', .05 + 14. * max(0, on)); put(s.cab, M @ T((0, -.08, 1.78))); val(s.cab.data, "energy", 9. * cab)
        for i, (x, y) in enumerate(((.80, -1.10), (-.80, -1.10), (.80, 1.62), (-.80, 1.62))): s.wh[i].put(M @ T((x, y, .37)) @ R('Z', steer if i < 2 else 0) @ R('Y', math.pi / 2 * (1 if x > 0 else -1)) @ R('Z', spin * (1 if x > 0 else -1)))
        s.st.put(M @ T((.30, -.10, 1.18)) @ R('X', .95) @ R('Z', steer * 2.5))
        for i, (c, m) in enumerate(s.crate): c.put((free[i] if free else M @ m) if crates else ZERO)
        if crates is True: [p.put(M @ m) for p, m in s.pep]
def chili_me():
    vs = []; n = 14; m = 18
    for j in range(m):
        k = j / (m - 1); r = .036 * (math.sin(math.pi * min(1, k * 1.6 + .10) / 2) if k < .3 else (1 - ((k - .3) / .7) ** 1.8)) + .002; c = V((.05 * k * k, 0, .20 * k)); vs += [c + V((r * math.cos(a), r * math.sin(a), 0)) for a in np.arange(n) / n * 2 * math.pi]
    return mesh(("chili",), vs, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)])

# ================= THE NIGHT =================
def night(moon=(9, 62, 17), moon_r=9., sun=(-.25, -.80, -.42), power=1.5, fogd=.020, fogc="#1F5566", top="#0A1B3A", amb=.55, stars=True):
    """moonlight comes from behind (sun points towards the lens). everything is seen from the south, looking +Y"""
    scene(sun=sun, power=power, sky=(top, fogc)); fog(fogc, fogd, 6., top, 26.)
    w = bpy.context.scene.world.node_tree; bg = w.nodes["Background"]; bg.inputs[1].default_value = amb; cr = next(n for n in w.nodes if n.type == 'VALTORGB'); cr.color_ramp.elements[1].position = .42
    lp = w.nodes.new("ShaderNodeLightPath"); mx = w.nodes.new("ShaderNodeMix"); mx.inputs[2].default_value = amb; mx.inputs[3].default_value = 1.; w.links.new(lp.outputs["Is Camera Ray"], mx.inputs[0]); w.links.new(mx.outputs[0], bg.inputs[1])
    for l in bpy.data.lights:
        if l.type == 'SUN': l.color = (.62, .82, 1.); l.angle = .03
    if moon:
        m = bpy.data.materials.new("moon"); m.use_nodes = True; m["nofog"] = 1; n = m.node_tree; b = n.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (0, 0, 0, 1); b.inputs["Specular IOR Level"].default_value = 0; tc = n.nodes.new("ShaderNodeTexCoord"); no = n.nodes.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value = 2.2; no.inputs["Detail"].default_value = 5; c = n.nodes.new("ShaderNodeValToRGB"); c.color_ramp.elements[0].color = lin("#C9C08E"); c.color_ramp.elements[0].position = .36; c.color_ramp.elements[1].color = lin("#FFF7D2"); c.color_ramp.elements[1].position = .56
        n.links.new(tc.outputs["Object"], no.inputs["Vector"]); n.links.new(no.outputs[0], c.inputs[0]); n.links.new(c.outputs[0], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = .86; m.cycles.emission_sampling = "NONE"; add(sphere(64), m, T(moon) @ S(moon_r))
        # halo: a soft disc that adds light
        h = bpy.data.materials.new("halo"); h.use_nodes = True; h["nofog"] = 1; n = h.node_tree; N = n.nodes.new; n.nodes.remove(n.nodes["Principled BSDF"]); o = next(x for x in n.nodes if x.type == 'OUTPUT_MATERIAL'); tc = N("ShaderNodeTexCoord"); vl = N("ShaderNodeVectorMath"); vl.operation = 'LENGTH'; n.links.new(tc.outputs["Object"], vl.inputs[0]); mr = N("ShaderNodeMapRange"); mr.interpolation_type = 'SMOOTHERSTEP'; mr.inputs[1].default_value = .15; mr.inputs[2].default_value = 1; mr.inputs[3].default_value = .42; mr.inputs[4].default_value = 0; n.links.new(vl.outputs["Value"], mr.inputs[0]); e = N("ShaderNodeEmission"); e.inputs[0].default_value = lin("#7FC4C8"); n.links.new(mr.outputs[0], e.inputs[1]); t = N("ShaderNodeBsdfTransparent"); a = N("ShaderNodeAddShader"); n.links.new(e.outputs[0], a.inputs[0]); n.links.new(t.outputs[0], a.inputs[1]); n.links.new(a.outputs[0], o.inputs[0]); h.cycles.emission_sampling = "NONE"
        d = add(mesh(("disc",), [(0, 0, 0)] + [(math.cos(a), math.sin(a), 0) for a in np.arange(64) / 64 * 2 * math.pi], [(0, 1 + i, 1 + (i + 1) % 64) for i in range(64)]), h, T(V(moon) - V(moon).normalized() * (moon_r + 1)) @ V(moon).to_track_quat('Z', 'Y').to_matrix().to_4x4() @ S(moon_r * 3.2)); d.visible_shadow = d.visible_diffuse = d.visible_glossy = False
    if stars:
        r = random.Random(1); m = mat("#DDF2FF", 1., emit=1.6); m["nofog"] = 1
        for i in range(150): a = r.uniform(-1.3, 1.3); e = r.uniform(.12, 1.2) ** 1.; q = 180; add(sphere(8), m, T((q * math.sin(a) * math.cos(e), q * math.cos(a) * math.cos(e), q * math.sin(e))) @ S(r.uniform(.12, .42)))
def blades(key, n, w, d, h0, h1, seed, bend=.35):
    r = random.Random(seed); vs, fs = [], []
    for i in range(n):
        x, y = r.uniform(-w / 2, w / 2), r.uniform(-d / 2, d / 2); a = r.uniform(0, 6.283); h = r.uniform(h0, h1); b = r.uniform(.3, 1) * bend * h; q = r.uniform(.018, .034); ux, uy = math.cos(a), math.sin(a); k0 = len(vs)
        for j, (k, ww) in enumerate(((0, 1), (.4, .85), (.75, .5), (1, 0.05))): c = (x + uy * b * k * k, y - ux * b * k * k, h * (k - .18 * k * k)); vs += [(c[0] - ux * q * ww, c[1] - uy * q * ww, c[2]), (c[0] + ux * q * ww, c[1] + uy * q * ww, c[2])]
        fs += [(k0 + 2 * j, k0 + 2 * j + 1, k0 + 2 * j + 3, k0 + 2 * j + 2) for j in range(3)]
    return mesh((key, seed), vs, fs)
def grassmat(lo="#12352B", hi="#5C8A4A"):
    m = bpy.data.materials.new("grass"); m.use_nodes = True; n = m.node_tree; b = n.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = .7; tc = n.nodes.new("ShaderNodeTexCoord"); sp = n.nodes.new("ShaderNodeSeparateXYZ"); r = n.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].color = lin(lo); r.color_ramp.elements[1].color = lin(hi); r.color_ramp.elements[1].position = .95; n.links.new(tc.outputs["Object"], sp.inputs[0]); n.links.new(sp.outputs[2], r.inputs[0]); n.links.new(r.outputs[0], b.inputs["Base Color"]); return m
def palm_trunk(h, seed):
    r = random.Random(seed); bx = r.uniform(-.5, .5); f = lambda k: V((bx * k * k, 0, h * k)); vs = []; n = 14; m = 40
    for j in range(m):
        k = j / (m - 1); w = (.17 - .05 * k + .10 * math.exp(-k * 14)) * (1 + .07 * (j % 2)); vs += [f(k) + V((w * math.cos(a), w * math.sin(a), 0)) for a in np.arange(n) / n * 2 * math.pi]
    return mesh(("ptrunk", h, seed), vs, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)]), f(1)
def frond(L=2.6):
    vs, fs = [], []; n = 22
    for i in range(n):
        k = i / (n - 1); c = V((0, -L * k, .55 * math.sin(k * 2.0) - 1.35 * k * k)); ln = .75 * math.sin(math.pi * (k * .85 + .12))
        for sx in (1, -1): q = len(vs); vs += [c + V((0, .05, 0)), c + V((0, -.05, 0)), c + V((sx * ln, -.32 * ln - .02, -.38 * ln))]; fs.append((q, q + 1, q + 2))
    return mesh(("frond",), vs, fs, smooth=False)
def palm(M, h=6.5, seed=0):
    r = random.Random(seed); tr, top = palm_trunk(round(h, 2), seed); add(tr, skin("#6E6A52", "#3E4438", .9, 4., .4, 0), M); g = mat("#2F6B45", .6)
    for i in range(13): add(frond(), g, M @ T(top) @ R('Z', i * 2.4 + r.uniform(-.2, .2)) @ R('X', r.uniform(-.25, .75)) @ S(r.uniform(.8, 1.15)))
def hills(seed=0):
    m = mat("#16323A", .95, coat=0)
    for q, (y, h, b) in enumerate(((58, 3.2, 1.), (90, 7.5, .6))):
        n = 80; vs = []; rr = random.Random(seed + q); ph = [rr.uniform(0, 6.28) for _ in range(4)]
        for i in range(n + 1): x = -110 + 220 * i / n; z = h * (.5 + .28 * math.sin(x * .05 * b + ph[0]) + .16 * math.sin(x * .13 * b + ph[1]) + .05 * math.sin(x * .4 + ph[2])); vs += [(x, y, -1), (x, y + 2, z)]
        add(mesh(("hill", q, seed), vs, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(n)]), m)
def llano(road=1.9, x0=-16, x1=16, y0=-14, y1=46, dens=1., palms=((-4.6, 9, 6.5), (5.2, 15, 7.2), (-7.5, 20, 6.), (8.5, 6, 6.4), (-11, 32, 7.), (12, 30, 6.4)), fence=True, seed=0, tall=1.):
    """grassland with a dirt road along Y"""
    add(box(260, 260, .1, 0), skin("#2C4A3A", "#1A3230", .95, .6, 0, 0), T((0, 60, -.06)))
    n = 60; vs = []; rr = random.Random(9)
    ys = np.linspace(-40, 110, 151); xs = [-1.25, -1.0, -.72, -.45, 0, .45, .72, 1.0, 1.25]; hz = [.0, .035, -.0, .04, .07, .04, -.0, .035, .0]
    vs = [(x * road * (1 + .05 * math.sin(y * .7 + (x > 0) * 2)), y, hz[i] + .012 * math.sin(y * 3.1 + i * 2)) for y in ys for i, x in enumerate(xs)]; w = len(xs); road > 0 and add(mesh(("dirt", road), vs, [(j * w + i, j * w + i + 1, (j + 1) * w + i + 1, (j + 1) * w + i) for j in range(len(ys) - 1) for i in range(w - 1)]), skin("#A5744A", "#7A5236", .95, 1.7, .5, 0))
    g = grassmat(); r = random.Random(seed); P_ = [blades("gr", 520, 2.2, 2.2, .30 * tall, .85 * tall, k) for k in range(5)]
    for y in np.arange(y0, y1, 2.):
        for x in np.arange(x0, x1, 2.):
            if abs(x) < road * 1.0 + .95: continue
            if y > 24 and r.random() < .3: continue
            add(P_[r.randrange(5)], g, T((x + r.uniform(-.2, .2), y + r.uniform(-.3, .3), 0)) @ R('Z', r.randrange(4) * math.pi / 2) @ S(1, 1, r.uniform(.8, 1.25)))
    for i, (x, y, h) in enumerate(palms): palm(T((x, y, 0)) @ R('Z', i * 1.3), h, i)
    if fence:
        wd = skin("#7A6248", "#4A3E32", .95, 4., .4, 0)
        for sx in (1, -1):
            for y in np.arange(y0, y1, 2.6): add(box(.11, .11, 1.25, .02), wd, T((sx * (road + 1.35), y, .55)) @ R('Y', r.uniform(-.09, .09)) @ R('X', r.uniform(-.06, .06)))
            for z in (.55, .95): add(box(.018, y1 - y0, .018, 0), wd, T((sx * (road + 1.35), (y0 + y1) / 2, z)))
    hills(seed)
class Fireflies:
    def __init__(s, n=26, box_=(-6, 6, 2, 16, .5, 2.6), seed=0):
        m = mat("#D8FF6A", .5, emit=6.); m["nofog"] = 1; r = random.Random(seed); b = box_; s.p = [(add(sphere(10), m), V((r.uniform(b[0], b[1]), r.uniform(b[2], b[3]), r.uniform(b[4], b[5]))), r.uniform(0, 6), r.uniform(.6, 1.6)) for _ in range(n)]
    def put(s, t):
        for o, p, a, w in s.p: put(o, T(p + V((.5 * math.sin(w * t + a), .4 * math.cos(w * .8 * t + a), .25 * math.sin(1.3 * w * t + a)))) @ S(.022 * max(.05, math.sin(2.1 * w * t + a * 3)) + .004))

def mixM(A, B, k):
    a, b, c = A.decompose(); d, e, f = B.decompose(); return T(a.lerp(d, k)) @ b.slerp(e, k).to_matrix().to_4x4() @ S(*c.lerp(f, k))
def fill(col, e, pos, at, size=2.):
    o = light('AREA', col, e, size); o.matrix_world = T(pos) @ (V(at) - V(pos)).to_track_quat('-Z', 'Y').to_matrix().to_4x4(); return o
class Dust:
    """puffs born at born(i) -> (time, place, speed). smoke, steam, dust or fire"""
    def __init__(s, n, col="#8FB4B8", dens=.55, life=1.4, size=.5, grow=1.8, rise=.0, drag=1.2, seed=0, emit=None, grav=0.):
        m = kit.smoke(col, dens)
        if emit: m = m.copy(); m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = emit
        r = random.Random(seed); s.o = [(add(puff(i % 5), m), r.uniform(.6, 1.3), r.uniform(0, 6), V((r.gauss(0, 1), r.gauss(0, 1), r.gauss(0, 1)))) for i in range(n)]; s.a = (life, size, grow, rise, drag, grav)
        for o, *_ in s.o: o.visible_shadow = False
    def put(s, t, born):
        L, z, g, ri, dr, gr = s.a
        for i, (o, q, a, j) in enumerate(s.o):
            b = born(i, j)
            if b is None or not 0 <= t - b[0] < L * q: put(o, ZERO); continue
            u = t - b[0]; k = u / (L * q); e = (1 - math.exp(-dr * u)) / dr; p = V(b[1]) + V(b[2]) * e + V((0, 0, ri * u - gr * u * u / 2)); put(o, T(p) @ R('Z', a + u) @ R('X', a) @ S(z * q * (.25 + g * math.sqrt(k)) * (1 - k ** 3) + 1e-4))
def drive(n, B, arms=None, lift=0., side=0., **k):
    """Nico at the wheel of a truck standing at B"""
    n.pose(root=B @ T((.33 + side, .50, .19 + lift)), arms=arms or ((.17, -.60, .71), (-.17, -.60, .71)), feet=((.1, -.4, .1), (-.1, -.4, .1)), **k)
DASH = lambda B, dx=0., dz=0.: B @ T((-.40 + dx, -.20, 1.64 + dz)) @ R('Z', -.45)
def loc(s, W, hip, chest, head, hr=None, hands=None, feet=((.45, 0, 0), (-.45, 0, 0)), knee=(0, -1, 0), elbow=None, hq=None, **k):
    """pose the Silbon in his own frame W (faces -Y)"""
    Q = W.to_3x3().normalized().to_4x4(); s.pose(W @ V(hip), W @ V(chest), W @ V(head), Q @ (hr or S(1)), [W @ V(h) for h in hands or ((1.3, -.4, 3.), (-1.3, -.4, 3.))], [W @ V(f) for f in feet], knee=Q @ V(knee), elbow=[Q @ V(e) for e in elbow] if elbow else None, hq=tuple(Q @ q if q is not None else None for q in (hq or (None, None))), **k)
def stalk(s, W, ph, stride=1.15, lean=.35, hr=None, hands=None, hip=3.75, hd=(0, 0, 0), **k):
    f = [(sx * .38, stride * math.cos(ph + i * math.pi), .55 * max(0, math.sin(ph + i * math.pi))) for i, sx in enumerate((1, -1))]; z = hip - .10 * math.cos(2 * ph); w = .16 * math.sin(ph)
    h = hands or ((1.25 + w, -.3 - .8 * math.cos(ph + math.pi), 3.0 + .1 * math.sin(ph)), (-1.25 + w, -.3 - .8 * math.cos(ph), 3.0)); loc(s, W, (w, 0, z), (w * 1.6, -lean, z + 1.95), (w * 1.2 + hd[0], -lean - .75 + hd[1], z + 2.75 + hd[2]), hr or R('X', .12) @ R('Y', .1 * math.sin(ph)), h, f, **k)

def flame(d, rim, heart, e):
    """fire: yellow heart, red rim, broken by noise"""
    m = d.o[0][0].material_slots[0].material; n = m.node_tree; b = n.nodes["Principled BSDF"]; N = n.nodes.new; w = N("ShaderNodeLayerWeight"); w.inputs[0].default_value = .5; tc = N("ShaderNodeTexCoord"); no = N("ShaderNodeTexNoise"); no.inputs["Scale"].default_value = 2.6; no.inputs["Detail"].default_value = 3; n.links.new(tc.outputs["Object"], no.inputs["Vector"])
    a = N("ShaderNodeMath"); a.operation = 'ADD'; n.links.new(w.outputs["Facing"], a.inputs[0]); n.links.new(no.outputs[0], a.inputs[1]); r = N("ShaderNodeValToRGB"); r.color_ramp.elements[0].position = .55; r.color_ramp.elements[0].color = lin(heart); r.color_ramp.elements[1].position = .98; r.color_ramp.elements[1].color = lin(rim); n.links.new(a.outputs[0], r.inputs[0]); n.links.new(r.outputs[0], b.inputs["Emission Color"]); b.inputs["Base Color"].default_value = (0, 0, 0, 1); b.inputs["Emission Strength"].default_value = e
