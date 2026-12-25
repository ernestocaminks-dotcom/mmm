"""Clay for the horror films: shapes are written as distance fields, melted together and turned into one smooth mesh.
Every sculpt is cached in /tmp/rule_clay, so only a changed shape is made again."""
import numpy as np, hashlib, inspect, os
from skimage.measure import marching_cubes
CL = "/tmp/rule_clay"; os.makedirs(CL, exist_ok=True)
def sm(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
class P:
    """a field of points; q.at(x,y,z) moves the origin, q.rot turns it, q.mir folds x"""
    def __init__(s, x, y, z): s.x, s.y, s.z = x, y, z
    def at(s, x=0, y=0, z=0): return P(s.x - x, s.y - y, s.z - z)
    def mir(s): return P(np.abs(s.x), s.y, s.z)
    def rot(s, ax, a):
        c, n = np.cos(a), np.sin(a)                       # inverse turn: the shape turns by +a
        if ax == 'X': return P(s.x, c * s.y + n * s.z, -n * s.y + c * s.z)
        if ax == 'Y': return P(c * s.x - n * s.z, s.y, n * s.x + c * s.z)
        return P(c * s.x + n * s.y, -n * s.x + c * s.y, s.z)
def ball(p, a, b=None, c=None):
    b = a if b is None else b; c = a if c is None else c
    k0 = np.sqrt((p.x / a) ** 2 + (p.y / b) ** 2 + (p.z / c) ** 2); k1 = np.sqrt((p.x / a ** 2) ** 2 + (p.y / b ** 2) ** 2 + (p.z / c ** 2) ** 2); return k0 * (k0 - 1) / np.maximum(k1, 1e-6)
def rod(p, a, b, r0, r1=None):
    r1 = r0 if r1 is None else r1; a = np.array(a, float); d = np.array(b, float) - a; x, y, z = p.x - a[0], p.y - a[1], p.z - a[2]; h = np.clip((x * d[0] + y * d[1] + z * d[2]) / (d @ d), 0, 1); return np.sqrt((x - h * d[0]) ** 2 + (y - h * d[1]) ** 2 + (z - h * d[2]) ** 2) - (r0 + (r1 - r0) * h)
def slab(p, a, b, c, r=.02):
    x, y, z = np.abs(p.x) - a + r, np.abs(p.y) - b + r, np.abs(p.z) - c + r; return np.sqrt(np.maximum(x, 0) ** 2 + np.maximum(y, 0) ** 2 + np.maximum(z, 0) ** 2) + np.minimum(np.maximum(x, np.maximum(y, z)), 0) - r
def ring(p, R, r): return np.sqrt((np.sqrt(p.x ** 2 + p.y ** 2) - R) ** 2 + p.z ** 2) - r
def disc(p, r, h, e=.02):
    a, b = np.sqrt(p.x ** 2 + p.y ** 2) - r + e, np.abs(p.z) - h + e; return np.sqrt(np.maximum(a, 0) ** 2 + np.maximum(b, 0) ** 2) + np.minimum(np.maximum(a, b), 0) - e
def join(k, *d):
    r = d[0]
    for b in d[1:]: h = np.maximum(k - np.abs(r - b), 0) / k; r = np.minimum(r, b) - h * h * k * .25
    return r
def cut(k, a, b): h = np.maximum(k - np.abs(a + b), 0) / k; return np.maximum(a, -b) + h * h * k * .25
def clay(f, lo, hi, step):
    """f(P) -> distance. returns vertices, faces"""
    key = hashlib.md5((inspect.getsource(f) + repr((lo, hi, step, f.__defaults__))).encode()).hexdigest()[:16]; fn = f"{CL}/{f.__name__}_{key}.npz"
    if os.path.exists(fn): z = np.load(fn); return z["v"], z["f"]
    ax = [np.arange(a, b + step, step, dtype=np.float32) for a, b in zip(lo, hi)]; g = np.meshgrid(*ax, indexing="ij"); d = f(P(*g)).astype(np.float32)
    v, fc, _, _ = marching_cubes(d, 0., spacing=(step,) * 3); v += np.array(lo); fc = fc[:, ::-1]
    np.savez(fn[:-4] + ".tmp.npz", v=v, f=fc); os.replace(fn[:-4] + ".tmp.npz", fn); return v, fc
