"""look test: python lab.py who out.png"""
from cast import *; import time
w = sys.argv[1]; scene(sun=(.5, .55, -.55), power=2.6, sky=("#0B1C36", "#2C6474")); fog(dens=.0)
add(box(60, 60, .1, 0), mat("#3A4A3A", .9), T((0, 0, -.05))); light('AREA', "#FFC890", 60 if w != "sil" else 1500, 1.5 if w != "sil" else 4).matrix_world = T((-2, -4, 4) if w != "sil" else (-5, -9, 8)) @ (V((0, 0, 1)) - V((-2, -4, 4))).to_track_quat('-Z', 'Y').to_matrix().to_4x4()
FR[0] = 1
if w == "sil":
    s = Silbon(); s.pose((0, .3, 3.9), (0, -.1, 5.9), (0, -.75, 6.75), R('X', .25), ((1.6, -1.2, 3.2), (-1.7, -1.4, 5.2)), ((.45, 0, 0), (-.5, -.6, 0)), open=.7, smile=.8, wide=.4, curl=(.35, .5)); s2 = None
    cam(*{"a": ((1.5, -13, 4.5), (0, 0, 3.9), 34), "b": ((.6, -4.2, 6.5), (0, -.7, 6.7), 48)}[sys.argv[3]])
if w == "cast":
    n = Nico(); n.pose((.0, 0, 0), .15, arms=((.35, -.40, .85), (-.5, -.1, .3)), head=(-.1, 0, 0)); n.face(**{"a": dict(smile=.7, look=(.3, 0)), "b": dict(open=1, wide=.3, brow=(1, -1), eye=1.5, lid=0), "c": dict(small=.4, brow=(.4, -.8), look=(-.8, .1), eye=1.2)}.get(sys.argv[3], {}))
    d = Pulga(); d.pose(T((.75, -.3, .27)) @ R('Z', -.3), jaw=sys.argv[3] == "b", brave=sys.argv[3] == "b", blink=sys.argv[3] == "c"); cam((.2, -4.2, 1.3), (.2, 0, 1.0), 50)
if w == "truck":
    t_ = Truck(); t_.put(S(1), steer=.3); n = Nico(); n.pose(root=T((.30, .42, .58)), arms=((.2, -.5, .5), (-.15, -.5, .5)), feet=((.1, -.5, .1), (-.1, -.5, .1))); n.face(smile=.5); cam((-3.6, -5.2, 2.3) if sys.argv[3] == "a" else (3.5, 5.5, 3.2), (0, 0, .9), 40)
if w == "set":
    night(); llano(); F_ = Fireflies(); F_.put(1); t_ = Truck(); t_.put(T((0, 3, 0)) @ S(1.15)); n = Nico(); n.pose(root=T((.33, 3.5, .08)), arms=((.2, -.5, .5), (-.15, -.5, .5)), feet=((.1, -.5, .1), (-.1, -.5, .1))); n.face(small=.3, brow=(.5, -1), look=(1, 0), eye=1.2, lid=0)
    s = Silbon(); z = 26; s.pose((.6, z, 3.9), (.4, z - .3, 5.9), (.3, z - .9, 6.75), R('X', .15), ((2.2, z - 1.2, 3.2), (-1.9, z - 1.4, 2.9)), ((1.2, z - 1.2, 0), (0, z + 1.2, 0)), whistle=True, curl=(.35, .5))
    cam(*{"a": ((-1.2, -8.5, 1.2), (0.2, 3, 2.9), 34), "b": ((-.1, -.6, 1.95), (0.15, 3.4, 1.72), 34)}[sys.argv[3]])
bake_all(); fogify(); t = time.time(); shoot(sys.argv[2], 45, 12); print(time.time() - t)
