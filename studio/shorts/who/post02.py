"""Cuts, rewinds, titles and sound of film 02 (elephant and pepper).  python post02.py [frames folder] [out.mp4]"""
from edit import *
import edit
av = sys.argv; OUT = av[2] if len(av) > 2 else str(VO / "who_started_this_02.mp4")
start(av[1] if len(av) > 1 else "/home/user/bl/fr2", dict(sky=1.35, dinner=3.1, seesaw=2.75, sneeze=2.7, shutter=2.45, lastshake=4.2, again=3.35))
play("sky", 2); play("dinner", hold=4); CAP.append((SEG["dinner"] + 1.2, now(), "WHO STARTED|*THIS?*", 1500, 128)); rew([("sky", 2, N["sky"]), ("dinner", 0, N["dinner"])], 20, 0, 8)
prev = 8
for s, nxt, cap, at, y, z in (("seesaw", 11, "*THE*|*ELEPHANT?*", 1.45, 1450, 140), ("sneeze", 16, "*THE*|*STRONGMAN?*", 1.95, 1450, 128), ("shutter", 21, "*THE WAITER?*", 1.4, 1480, 148)):
    play(s, hold=4); CAP.append((SEG[s] + at, now(), cap, y, z)); rew([(s, 0, N[s])], 15, prev, nxt); prev = nxt
play("lastshake"); CAP.append((SEG["lastshake"] + 3.28, now(), "*THE CHEF.*", 1440, 165))
FF = now()
for s, a, b, sp in (("shutter", 13, 31, 2.4), ("sneeze", 36, 58, 3), ("seesaw", 20, 46, 3.2), ("sky", 8, 28, 3), ("dinner", 4, 34, 3.6)): play(s, a, b, 0, sp)
FFE = now(); play("again"); CAP.append((SEG["again"] + 1.72, now(), "SO... WHOSE|*FAULT* IS IT?", 250, 120))
def sound(x):
    put, p, m = x.put, x.p, True; at = lambda k, u: SEG[k] + u
    lady, man, crowd = scream(1.3, 800, 960, FA, .05, 21), scream(1.1, 330, 450, OO, .03, 22), [scream(1.2, f, g, F_, .05, i) for i, (f, g, F_) in enumerate(((620, 760, FA), (340, 430, MA), (860, 720, FA), (260, 360, MA), (520, 640, MA)))]
    ooh = sum(scream(1.3, f, f * 1.35, OO, .02, 30 + i)[:int(1.3 * SR)] for i, f in enumerate((210, 260, 330, 410, 190))) / 5; ooh = nm(ooh)
    # sky + dinner
    put(.02, trumpet(1.0, 420, 880, 1), .62); put(.05, slide(.95, 1500, 380), .16); p("sky", 0.08, "wind", 1.2, .35); p("sky", 1.0, "crash", .9, .7); p("sky", 1.0, "boom", .5, .8)
    d = SEG["dinner"]; put(d, waltz(.3), .22, m); p("dinner", .06, "crash", 1.6, .7); p("dinner", .28, "boom", 1.2, 1.2); p("dinner", .28, "crash", 1.8, 1.1); put(d + .3, brk(), .75); put(d + .42, lady, .5); put(d + .5, man, .32); [put(d + .5 + .05 * i, c, .13) for i, c in enumerate(crowd)]
    put(d + .32, slide(.6, 700, 1900), .10); p("dinner", 1.53, "tink", .6, .75); p("dinner", 1.2, "timp", .9, .75); put(d + 1.85, trumpet(.42, 520, 640, 3, .2), .30); p("dinner", 2.25, "pop", .08, .5); put(d + .3, band(1.0, 160), .3, m); put(d + 1.2, band(1.9, 160, 0, 6), .2, m)
    # seesaw
    g = SEG["seesaw"]; put(g, circus(1.02), .40, m); put(g + .38, man, .28); put(g + .5, slide(.52, 1700, 500), .3); p("seesaw", 1.05, "clang", 1.2, .9); p("seesaw", 1.05, "boom", .9, 1.2); p("seesaw", 1.07, "stamp", .3, .8); put(g + 1.1, slide(1.3, 420, 2300), .28); put(g + 1.12, trumpet(1.2, 480, 930, 4), .6); p("seesaw", 1.1, "whoosh", .8, .6); put(g + 1.25, ooh, .34); p("seesaw", 1.45, "timp", .9, .8); put(g + 1.12, band(1.6, 170, 3, 0), .26, m)
    # sneeze
    z = SEG["sneeze"]; put(z, snare(1.55), .16, m); p("sneeze", .3, "whoosh", .8, .35); put(z + .92, inhale(.26, 190, 250), .4); put(z + 1.24, inhale(.33, 230, 330), .55); put(z + 1.60, choo(.8, 210), 1.15); p("sneeze", 1.62, "pop", .1, .3); put(z + 1.68, slide(.75, 1500, 520), .22); put(z + 1.72, ooh, .3); p("sneeze", 1.95, "timp", .9, .8); put(z + 1.85, band(.95, 160, 0, 4), .28, m)
    # shutter
    w = SEG["shutter"]
    for u in (.02, .15, .28, .41): p("shutter", u, "stamp", .12, .35)
    for i, u in enumerate((.06, .3)): put(w + u, cough(170, 40 + i), .22)
    p("shutter", .52, "stamp", .3, 1.); p("shutter", .53, "click", .15, .7); p("shutter", .56, "whoosh", 1.1, .75); p("shutter", .6, "wind", 1.2, .25)
    for i, u in enumerate((.8, 1.02, 1.3, 1.62, 1.84, 2.12)): put(w + u, cough(165 + 12 * (i % 2), 50 + i), .75)
    p("shutter", 1.4, "timp", .9, .75); put(w + .55, band(1.95, 160, 0, 1), .24, m)
    # the chef: soft waltz, shaker, silence before the kiss
    c = SEG["lastshake"]; put(c, waltz(2.2), .16, m)
    for i in range(5): put(c + .10 + i * math.pi / 9, shake_(), .42 if i < 4 else .2)
    for i in range(9): p("lastshake", .5 + .1 * i, "tink", .25, .05)
    p("lastshake", 1.45, "whoosh", .8, .22); put(c + 2.42, scream(.42, 170, 230, [(280, 70, 1.), (900, 90, .15)], .02, 60, 0, .1), .4); p("lastshake", 2.93, "pop", .1, .9); p("lastshake", 2.96, "chime", .6, .3); p("lastshake", 2.3, "riser", .95, .16); p("lastshake", 3.25, "timp", 1.2, 1.2); p("lastshake", 3.25, "boom", .8, .6); put(c + 3.4, waltz(.78, 1), .2, m)
    # recap
    L = FFE - FF; put(FF, band(L, 200, 2, 2), .42, m); [put(FF + L * k, y, v) for k, y, v in ((0, fx("whoosh", .4), .5), (.02, cough(170, 70), .6), (.2, choo(.4, 210), .8), (.42, fx("clang", .5), .7), (.62, trumpet(.4, 480, 900, 6), .5), (.78, fx("crash", 1.), 1.), (.8, brk(.7), .5))]
    # again: everybody holds their breath
    a = SEG["again"]
    for u in (.32, .52, .7, .86): put(a + u, nm(bp(nz(.12), 900, 5000) * np.sin(np.pi * tt(.12) / .12) ** 2), .30)
    put(a + 1.02, inhale(.55, 150, 230, 1.5), .75); p("again", 1.72, "pop", .08, .35); put(a + 1.95, inhale(.98, 150, 330, 1.5), 1.); put(a + 1.95, snare(1.0), .16); p("again", 2.0, "riser", .98, .3); put(a + 2.94, choo(.45, 130, 1.6), 1.5); put(a + 2.97, trumpet(.4, 520, 980, 8), .6); p("again", 2.96, "boom", .45, 1.2)
if __name__ == "__main__": finish(sound, OUT)
