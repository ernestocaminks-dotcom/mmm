"""look test: people, animals, donut"""
import sys, os; sys.path.insert(0, os.path.dirname(__file__)); import kit; from kit import *
s = scene(sun=(-.6, .8, -.75)); kit.FONT = kit.FONT
add(box(40, 40, .1, 0), mat("#F2B84B", .8), T((0, 0, -.05)))
b = bride(); b.attach([(m, k, T((0, -.02, .02)) @ M) for m, k, M in bouquet()], "L"); b.attach(veil(), "h"); g = groom()
o = Pin(1, cloth("vest", "#FF7A1A", vest), hat=hardhat("#FFD23F"), nose=(.075, .12), tash="#1B1210", legs="#2F5FD0", sleeve="#2F5FD0")
b.pose((-1, 0, 0), .25, arms=((.45, -.35, .75), (-.7, -.1, 1.5)), mouth=(.8, 1), brow=(.6, -.4), eye=1.15)
g.pose((.35, 0, 0), -.1, arms=((.35, -.45, .85), (-.5, -.1, .3)), smile=1, look=(.6, .3)); o.pose((1.55, .3, 0), -.3, smile=-1, brow=(0, .5), look=(-.5, 0))
P = Prop(donut(.15, .068, n=34, spr=.008)); P.put(g.QL @ T((0, -.10, .06)) @ R('X', .4))
D = Prop(donut(1.0, .45, n=170, seed=2, spr=.04)); D.put(T((-.2, 2.2, 3.1)) @ R('X', 1.35) @ R('Y', .15))
p = Pigeon(); p.pose(T((-.35, -1.2, .30)) @ R('Z', .7)); d = Dog(); d.pose(T((.95, -1.1, .30)) @ R('Z', -.8), jaw=1, head=(.2, -.1), tail=.4)
cam((0, -7.6, 2.0), (.15, 0, 1.75), 33)
FR[0] = 1; bake(); render_still = kit.shoot("/tmp/lab.png", 60, 24)
