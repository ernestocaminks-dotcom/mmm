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
        D = np.zeros_like(v); D[:, 2] = near * (side * mw * .55 - np.exp(-(x / (mw * .5)) ** 2) * mw * .12); D[:, 1] = near * side * mw * .1; key("smile", D)
        D = np.zeros_like(v); D[:, 0] = -x * near * .62; D[:, 1] = -near * np.exp(-(x / mw) ** 2) * mw * .35; key("small", D)
        s.k = s.o.data.shape_keys
    def put(s, M, open=0, wide=0, smile=0, small=0):
        put(s.o, M)
        for n, v in (("open", open), ("wide", wide), ("smile", smile), ("small", small)): val(s.k, f'key_blocks["{n}"].value', float(v))
        h = V(s.hinge); s.J = M @ T(h) @ R('X', s.a * open) @ T(-h); return s.J
