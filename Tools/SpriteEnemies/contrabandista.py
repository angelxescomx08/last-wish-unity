"""Contrabandista de Niebla: a coat, a hat, a scarf and nothing to declare. What sticks out behind him is an umbrella, officer."""
import kit; CANVAS = (330, 170, 194, 146); kit.canvas(*CANVAS)
from kit import *
FOG = ramp('343150', '57557e', '8482aa', 'b2b4d0', 'dadeec', 'fbfaff'); COAT = ramp('0c1618', '1c3030', '34524a', '587e6a', '94b490'); LINING = ramp('200c1c', '4a1a34', '80304c', 'b8586a'); SCARF = ramp('480e18', 'a02a20', 'e05c2c', 'ffa055'); WOOD = ramp('1f1118', '4c2e26', '7e5434', 'b28448', 'dcb874'); BRASS = ramp('3e200e', '8e5418', 'd09a34', 'f8d878', 'fff8cc'); HAT = ramp('090a14', '181a2a', '2e3146', '505670'); EYE = ramp('6a2408', 'e07818', 'ffc850', 'fffbd8')
PALETTE = FOG + COAT + LINING + SCARF + WOOD + BRASS + HAT
#  head, hat: how each moves and turns; e, h: elbow and hand of the arm behind his back; e2, h2, pt: those of the arm on the crate and whether one finger points; gun: grip, turn (0 to the left, 1.57 up), 0 behind him, 1 in front, -1 not here; op: how open the coat is; box: the crate, its turn, its lid; full: how much fog there is in the clothes
BASE = dict(x=0., y=0., lean=0., sq=1., head=(0., 0., 0.), hat=(0., 0., 0.), eyes=1., slant=0., look=0., e=(33., -45.), h=(27., -33.), e2=(-22., -37.), h2=(-26., -59.), pt=1., gun=(23., -41., 1.92, 0), op=0., box=(0., 0., 0.), lid=.16, full=1., t=0., scarf=0., tail=0., bits=())
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], tall=84); P = lambda *L: [at(q) for q in L]; t = p['t']; w = lambda k, a=1.5: a * math.sin(tau * (t + k)); fl = p['full']
    def fog(balls, lo=0., seed=1, line=FOG[0], sw=()):             # it has weight and an edge, but no bones
        best = np.full((H, W), 9e9); v = np.zeros((H, W)); s_ = np.zeros((H, W)) + 1e-6; rough = 1 + .20 * (noise(X * .25 + seed * 9, Y * .25 - t * 6, 31) - .5)
        for x, y, q in balls:
            if q < .8: continue
            e = q * rough; d = np.hypot(X - x, Y - y) / e; best = np.minimum(best, d); nx, ny = (X - x) / e, (Y - y) / e; k = np.clip(1.3 - d, 0, 1) ** 1.8; s_ += k; v += k * np.clip(.40 + .56 * (nx * LX + ny * LY + np.sqrt(np.clip(1 - d * d, 0, 1)) * LZ), 0, 1)
        m = (best < 1) & (Y < GROUND + .6); f.part(m, FOG, v / s_ + lo + .12 * (noise(X * .2 + seed, Y * .3 - t * 4, 33) - .5), line=line)
        for L in sw: f.stroke(L, FOG[1], .7, m); f.stroke([(x + .3, y + 1.4) for x, y in L], FOG[5], .55, m)
        return m
    def blunder():
        gx, gy, a, mode = p['gun']; g = at((gx, gy)); c, s = math.cos(a), math.sin(a); V = lambda *L: [(g[0] - u * c + v * s, g[1] - u * s - v * c) + tuple(z) for u, v, *z in L]
        f.form(V((-23, -7), (-24, 1), (-14, 2.4), (-4, 2.6), (12, 2.4), (24, 1), (24, -3), (8, -3.4), (-3, -3.4), (-13, -7.6)), WOOD, 3, .06); f.stroke(V((-20, -4), (-8, -1), (6, -.6)), WOOD[1], .6); f.limb(V((-23, -6), (-24, 1)), (1.6, 1.6), BRASS, 0, n=8)
        f.limb(V((2, 2.6), (18, 2.8), (30, 2.8), (38, 2.8), (43, 2.8)), (2.8, 2.8, 3.1, 5., 8.6), BRASS, .02, n=60); f.form(V((42, -7), (45, -2), (45.6, 3), (45, 8), (42, 12.6), (40.6, 3)), BRASS, 2, .2); q = V((43.6, 2.8))[0]; m = ball(q[0], q[1], 2.1, 7.2, a)[0]; f.flat(m, HAT[0])
        for u in (8, 22): f.limb(V((u, -.8), (u, 6)), (1.2, 1.2), BRASS, .2, n=8)
        f.form(V((1, 5), (4, 10), (7, 9), (6, 5)), HAT, 2, .3); f.stroke(V((-3, -4), (0, -8), (4, -4)), BRASS[2], .7)
    def glove(q, a, pt, lo):                                       # a hand of thicker fog
        K = lambda *L: [(q[0] + u * math.cos(a) - v * math.sin(a), q[1] + u * math.sin(a) + v * math.cos(a)) for u, v in L]
        f.form(K((-3, -4), (3, -5), (8, -4), (9, 1), (6, 5), (-2, 4.4)), FOG, 3, lo + .08)
        if pt > .5: f.limb(K((6, -3), (11, -3.4), (15.4, -3)), (2., 1.7, 1.3), FOG, lo + .16, n=14)
        for k in range(3): f.stroke(K((8.4, -1 + 2.2 * k), (4.4, -.8 + 2 * k)), FOG[1], .5)
    # what carries him: no legs, a slow boil of fog
    if fl > .05: fog([(at((x, 0))[0] + w(k * .23, 1.6), GROUND - y * fl + w(k * .31, .7), r_ * fl) for k, (x, y, r_) in enumerate(((-15, 5, 7), (-5, 7, 8.4), (6, 5, 8), (17, 7, 8.4), (27, 5, 7), (35, 3.4, 5.4), (42, 2, 3.6)))] + [(at((8, -15))[0], at((8, -15))[1], 14 * fl)], -.10, 2, sw=[[(at((u, 0))[0] + w(.1), GROUND - 4 * fl), (at((u + 4, 0))[0] + w(.1), GROUND - 8 * fl - w(.3)), (at((u + 9, 0))[0] + w(.1), GROUND - 6 * fl), (at((u + 6, 0))[0] + w(.1), GROUND - 3 * fl)] for u in (-10, 4, 19)])
    if p['gun'][3] == 0: blunder()
    # coat: three capes over the shoulders and a skirt to the floor. Open, there is only lining and weather
    op = p['op']; tl = p['tail']; near = [at((24 + 26 * op, -24 - 12 * op)), at((29 + 20 * op + tl + w(.2, .8), -10 - 4 * op)) + (1,)]; far = [at((-14 - 22 * op, -24 - 12 * op)), at((-17 - 19 * op + tl * .6, -9 - 5 * op)) + (1,)]
    if op > .08:
        f.form([at((-10, -62)), far[0], far[1], at((4, -8)), near[1], near[0], at((18, -62))], LINING, 8, -.05, .15)
        for u in (-1, 1): f.stroke([at((4 + 8 * u, -56)), at((4 + 18 * u + 8 * op * u, -34)), at((4 + 22 * u + 10 * op * u, -10))], LINING[3], .7)
        fog([(at((4, y))[0] + w(k * .3, 2), at((4, y * (.3 + .7 * op)))[1], r * (.35 + .65 * op) * fl) for k, (y, r) in enumerate(((-34, 9), (-24, 13), (-12, 17)))] + [(at((4 + u * op, y))[0] + w(u * .1, 1.4), at((4, y * (.3 + .7 * op)))[1], r * op * fl) for u, y, r in ((-20, -13, 9), (20, -14, 10), (31, -10, 7), (-14, -25, 7), (15, -28, 7), (9, -41, 5))], -.16, 4, sw=[P((-12 * op + w(.1), -14), (-3, -23), (8, -19), (5, -12), (-1, -15)), P((10, -22 + w(.4)), (18, -27), (25 * op, -20), (19, -14), (15, -18))])
        for u, b in ((-1, far), (1, near)): f.form([at((4 + 5 * u, -64)), at((4 + 9 * u, -48)), ((b[0][0] * .7 + at((4 + 12 * u, -30))[0] * .3), b[0][1] + 4), (b[1][0] - 4 * u, b[1][1]) + (1,), b[1], b[0], at((4 + 21 * u, -50)), at((4 + 15 * u, -64))], COAT, 5, .06 if u > 0 else -.02)
    else:
        m = f.form([at((-8, -64)), at((-13, -50)), far[0], far[1], at((-8 + tl * .7, -7)), at((3 + tl * .8 + w(.1, .7), -11)), at((14 + tl * .9, -7)), near[1], near[0], at((22, -48)), at((17, -64))], COAT, 12, -.02, .14)
        for a, b, c, k in ((-2, -5, -8, 0), (7, 8, 9, 1), (16, 19, 21, 1)): L = P((a, -46), (b, -26), (c + tl * .7, -10)); f.stroke(L, COAT[k], 1.); f.stroke([(x + 1.7, y) for x, y in L], COAT[4], .5)
        for y in (-44, -34, -24): q = at((-9.4 - (y + 44) * .08, y)); f.orb(q[0], q[1], 1.9, 1.9, BRASS, .1); q = at((-1.4 - (y + 44) * .08, y)); f.orb(q[0], q[1], 1.9, 1.9, BRASS, .0)
        for u in (18,): f.form(P((13, -30), (25, -30), (26, -25), (13, -25)), COAT, 2, .06)
    # the arm on the crate goes behind the crate; the capes go over both arms
    def far_arm():
        a, e, h_ = at((-10, -58)), at(p['e2']), at(p['h2']); an = math.atan2(h_[1] - e[1], h_[0] - e[0]); f.limb([a, ((a[0] + e[0]) / 2 - 1, (a[1] + e[1]) / 2), e, ((e[0] + h_[0]) / 2, (e[1] + h_[1]) / 2), h_], (7.4 * fl ** .3, 6.8, 5.6, 5., 4.6), COAT, -.08, n=40); f.limb([(h_[0] - math.cos(an) * 4 - math.sin(an) * 4, h_[1] - math.sin(an) * 4 + math.cos(an) * 4), (h_[0] - math.cos(an) * 4 + math.sin(an) * 4, h_[1] - math.sin(an) * 4 - math.cos(an) * 4)], (2.6, 2.6), LINING, .12, n=8); glove(h_, an, p['pt'], .0)
    def near_arm():
        a, e, h_ = at((15, -58)), at(p['e']), at(p['h']); an = math.atan2(h_[1] - e[1], h_[0] - e[0]); f.limb([a, ((a[0] + e[0]) / 2 + 1, (a[1] + e[1]) / 2 - 1), e, ((e[0] + h_[0]) / 2, (e[1] + h_[1]) / 2), h_], (8., 7.4, 6., 5.4, 5.), COAT, .06, n=40); f.limb([(h_[0] - math.cos(an) * 3 - math.sin(an) * 4.4, h_[1] - math.sin(an) * 3 + math.cos(an) * 4.4), (h_[0] - math.cos(an) * 3 + math.sin(an) * 4.4, h_[1] - math.sin(an) * 3 - math.cos(an) * 4.4)], (2.6, 2.6), LINING, .16, n=8); return h_, an
    behind = p['gun'][3] == 0
    if behind: near_arm()
    else: far_arm()
    if p['gun'][3] == 1: blunder()
    if not behind: h_n, an_n = near_arm(); glove(h_n, an_n, 0, .06)
    for (x0, x1, y0), lo in (((-19, 27, -46), -.06), ((-16, 24, -52), .02), ((-13, 20, -58), .10)): f.form(P((-6, -68), (x0, y0 - 4), (x0 - 1, y0 + 2), ((x0 * 2 + x1) / 3, y0 + 4), ((x0 + 2 * x1) / 3, y0 + 4), (x1 + 1, y0 + 1), (x1, y0 - 5), (13, -68)), COAT, 5, lo); f.stroke(P((x0, y0 + .6), ((x0 * 2 + x1) / 3, y0 + 2.6), ((x0 + 2 * x1) / 3, y0 + 2.6), (x1, y0 - .4)), COAT[4], .5)
    # head: a cloud that has learned to look sideways
    hd = about((1, -66), p['head'][2], p['head'][:2]); K = lambda *L: P(*[hd(q) for q in L]); f.form(K((9, -66), (15, -72), (15, -82), (10, -84), (4, -72)), COAT, 3, -.1)
    if fl > .3: c_ = K((-3, -79), (4, -77), (-9, -75), (0, -87), (12 + w(.1, .8), -79), (17 + w(.3, 1.2), -83 + w(.2, 1.))); h = fog([(c_[4][0], c_[4][1], 6.4 * fl), (c_[5][0], c_[5][1], 3.8 * fl), (c_[0][0], c_[0][1], 10.6 * fl), (c_[1][0], c_[1][1], 9 * fl), (c_[2][0], c_[2][1], 7.4 * fl), (c_[3][0], c_[3][1], 8.4 * fl)], .04, 6)
    else: h = np.zeros((H, W), bool)
    for e, wd, sl in ((-9.4, 2.7, .35), (-.4, 3.6, -.30)):
        q = K((e + p['look'], -79.4))[0]
        if fl > .3: f.flat((np.hypot((X - q[0]) / (wd + 1.4), (Y - q[1]) / 4.2) < 1) & h, FOG[0])
        if p['eyes'] > .05: f.eye(q[0], q[1], wd, 3.3, EYE, p['eyes'], sl + p['slant'] * (1 if e < -5 else -1), HAT[0], look=(-.6, .2), cut=h if fl > .3 else None)
    # scarf over where the mouth would be, and its two tails
    sc = p['scarf']; f.form(K((11, -71), (17, -68 - sc * 3), (25 + 3 * sc + w(.15, 1.), -69 - 9 * sc + w(.2, 1.4)), (31 + 5 * sc + w(.2, 1.6), -64 - 13 * sc + w(.3, 2), 1), (22 + 3 * sc, -63 - 7 * sc + w(.25, 1.)), (13, -65)), SCARF, 3, -.02); f.form(K((10, -68), (18 + w(.3, .6), -62 - 3 * sc), (22 + 6 * sc + w(.35, 1.4), -54 - 14 * sc, 1), (14 + 2 * sc, -58 - 6 * sc), (9, -64)), SCARF, 2, .08)
    f.form(K((-15, -72.6), (-10, -71.4), (-2, -72), (6, -74), (13, -75), (15, -69), (8, -63), (-3, -61.4), (-12, -64), (-16, -69)), SCARF, 5, .04); f.stroke(K((-14, -70), (-4, -68.6), (10, -71.4)), SCARF[1], .8); f.stroke(K((-11, -65.6), (-2, -64.8), (9, -67)), SCARF[1], .7); f.stroke(K((-13, -71), (-4, -70.4), (8, -72.6)), SCARF[3], .5); q = K((12, -69))[0]; f.orb(q[0], q[1], 3., 2.8, SCARF, .12)
    # three-cornered hat, pulled down
    ha = p['hat']; ho = about((0, -84), ha[2], (ha[0], ha[1] - 3)); J = lambda *L: K(*[ho(q) for q in L])
    f.form(J((-12, -84), (-10, -93), (-4, -98), (5, -98), (11, -93), (13, -84), (0, -82)), HAT, 5, .02, .1)
    f.form(J((-25, -84, 1), (-17, -87), (-9, -93), (-2, -88), (6, -93), (15, -91), (24, -93, 1), (20, -84), (12, -80), (-2, -80), (-14, -81)), HAT, 4, .14, .1); f.stroke(J((-23, -84.6), (-16, -87.6), (-9, -92), (-2, -87.4), (6, -92), (15, -90), (22.6, -92)), BRASS[2], .8); q = J((-5, -86))[0]; f.orb(q[0], q[1], 3., 2.8, SCARF, .1); f.flat(np.hypot(X - q[0], Y - q[1]) < 1., BRASS[3])
    # the crate, which is empty: it says so itself
    bx, by, br = p['box']; B = lambda *L: [about((CX - 32 + bx, GROUND + by), br)((CX + u + bx, GROUND + v + by) + tuple(z)) for u, v, *z in L]; f.slab(B((-50, -28), (-50, .4), (-18, .4), (-18, -28)), WOOD, .60, .1, .1); f.slab(B((-18, -28), (-18, .4), (-10, -3), (-10, -31)), WOOD, .30)
    for v in (-19, -9.6): f.stroke(B((-49, v), (-18, v)), WOOD[0], .7); f.stroke(B((-49, v + 1.2), (-18, v + 1.2)), WOOD[4], .4); f.stroke(B((-18, v), (-10, v - 3)), WOOD[0], .6)
    for u, v, L_ in ((-44, -24, 9), (-30, -14, 7), (-40, -5, 8), (-27, -24, 5)): f.stroke(B((u, v), (u + L_ / 2, v - .8), (u + L_, v)), WOOD[1], .5)
    f.slab(B((-46, -1), (-21, -27), (-17.6, -27), (-17.6, -24), (-43, -.6), (-46, -.6)), WOOD, .74, 0, .1)
    for u in (-50, -21): f.slab(B((u, -28), (u, .4), (u + 4, .4), (u + 4, -28)), WOOD, .84, .2); [f.flat((np.abs(X - B((u + 2, v))[0][0]) < .7) & (np.abs(Y - B((u + 2, v))[0][1]) < .7), HAT[2]) for v in (-24, -4)]
    q = B((-36, -17))[0]; r = np.hypot((X - q[0]), (Y - q[1]) * 1.1); f.flat((np.abs(r - 5.4) < .7) & f.solid, SCARF[1]); f.stroke([(q[0] - 3.4, q[1] + 2.4), (q[0] + 3.4, q[1] - 2.4)], SCARF[1], .8)          # the customs stamp, drawn by himself
    ld = p['lid']; o = about((-10, -31), ld); O = lambda *L: B(*[o(q) + () for q in L])
    if ld > .03:
        f.slab(B((-50, -28), (-18, -28), (-10, -31), (-42, -31)), HAT, .1)
    f.slab(O((-52, -31), (-52, -28), (-17, -28), (-17, -31)), WOOD, .80, .1); f.slab(O((-17, -31), (-17, -28), (-8, -31), (-8, -34)), WOOD, .4); f.slab(O((-52, -31), (-17, -31), (-8, -34), (-43, -34)), WOOD, .95, .1)
    if ld > .03:                                                   # what it had inside gets out by itself
        q = B((-47, -29))[0]; k = min(1.7, .8 + ld * 1.3); f.smoke([(q[0] + 7 + w(.2, 1.), q[1] - .4, 3.6 * k, 1.05), (q[0] + 1 + w(.1, 1.), q[1] + .4, 5. * k, 1.05), (q[0] - 4 + w(.3, 1.), q[1] + 6, 6. * k, 1.), (q[0] - 6 + w(.4, 1.), q[1] + 12, 6. * k, .95), (q[0] - 7 + w(.5, 1.4), q[1] + 18, 6.4 * k, .9), (q[0] - 11 + w(.7, 1.6), q[1] + 24, 6. * k, .82), (q[0] - 2 + w(.8, 1.4), q[1] + 25, 5.4 * k, .82), (q[0] - 18 + w(.9, 2), q[1] + 27, 3.6 * k, .78)], FOG[1:], over=True, seed=3)
    if behind: far_arm()
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); sh = {8: .3, 9: .7, 10: 1., 11: 1., 12: 1., 13: 1., 14: .7, 15: .3}.get(i, 0)          # he looks to both sides, and the umbrella goes down a little
    return figure(t=t, sq=1 + .012 * b, lean=.6 * l, head=(.5 * l2 + 1.4 * sh, .4 * l, .02 * l2 + .05 * sh), look=2.4 * sh, hat=(0, -.5 * b, .015 * l3), h2=(-26 + .4 * l2 + 1.5 * sh, -59 - .5 * l), e2=(-22, -37), gun=(23 + .4 * l2, -41 - .5 * l2 + 6 * sh, 1.92 + .02 * l3 + .06 * sh, 0), h=(27, -33 + 2 * sh), scarf=.12 + .10 * l3, tail=.7 * l3, eyes={4: .4, 5: .06, 6: .5}.get(i, 1. - .25 * sh), lid=.16 + .035 * l3 + (.05 if i in (19, 20) else 0))
AT = steps(BASE, None, dict(lean=3, sq=.98, head=(2, 0, .08), look=1.5, eyes=.6, h2=(-22, -57), gun=(24, -45, 1.8, 0), e=(34, -48), h=(27, -38), scarf=.3, tail=1, t=.05), dict(x=3, lean=7, sq=.95, head=(2, 1, .06), look=0., slant=.3, gun=(17, -52, 1.25, 1), e=(33, -46), h=(21, -50), e2=(-14, -40), h2=(-2, -56), pt=0., scarf=.5, tail=2, lid=.1, t=.1), dict(x=6, lean=10, sq=.92, head=(1, 2, .02), slant=.5, eyes=1.1, gun=(4, -52, .34, 1), e=(28, -40), h=(8, -47), e2=(-22, -42), h2=(-14, -53), scarf=.6, tail=3, t=.15),
    dict(x=-18, y=4, lean=-12, sq=1.02, head=(-1, 1, -.08), gun=(-16, -52, .02, 1), e=(16, -40), h=(-12, -47), e2=(-32, -42), h2=(-32, -48), scarf=1.2, tail=11, t=.2, box=(-1, 0, -.02)), dict(x=-20, y=4, lean=-15, sq=.98, head=(-1, 2, -.12), gun=(-19, -48, -.02, 1), h=(-15, -43), h2=(-35, -44), slant=.7, scarf=1.4, tail=13, t=.25, eyes=1.2, lid=.5), dict(x=-3, y=2, lean=13, sq=.97, head=(2, 0, .22), hat=(5, -9, .4), gun=(-3, -62, .50, 1), e=(24, -48), h=(1, -57), e2=(-22, -50), h2=(-17, -63), slant=-.3, scarf=-.2, tail=-8, eyes=1.2, t=.3, lid=.3),
    dict(x=5, y=0, lean=9, sq=.93, head=(2, 1, .1), hat=(2, -3, .12), gun=(8, -56, .95, 1), e=(30, -46), h=(12, -53), e2=(-14, -42), h2=(-6, -58), slant=0., eyes=.8, scarf=.2, tail=-2, t=.35, lid=.16), dict(x=3, lean=4, sq=.96, head=(2, 0, .06), hat=(0, 0, 0.), look=2., eyes=.6, gun=(23, -46, 1.80, 0), e=(34, -47), h=(27, -37), e2=(-18, -38), h2=(-18, -56), pt=0., tail=1, scarf=.1, t=.4), dict(x=1, lean=1, sq=.99, head=(1, 0, .03), look=.8, eyes=.9, gun=(23, -42, 1.9, 0), e=BASE['e'], h=BASE['h'], e2=BASE['e2'], h2=(-25, -58), pt=1., tail=.4, t=.45, box=(0, 0, 0.)))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 5:
        x, y = CX - 91, GROUND - 57; f.glow(np.maximum(blast(x - 4, y, 15, 1., 3), jet(x, y, math.pi + .02, 58, 21, .4, heat=1.15)) * (~f.solid), FIRE); sparks(f, [(x - 22 - 9 * k % 38, y - 18 + (k * 11) % 36, 1.3) for k in range(8)], FIRE); f.smoke([(x - 6 + 5 * k, y - 14 - 3 * k, 4 + k, .9) for k in range(4)], FOG[:4], seed=5)
    if i == 6:
        x, y = CX - 88, GROUND - 60; f.glow(jet(x - 14, y + 2, math.pi, 52, 22, .7, start=.35, heat=.6) * (~f.solid), FIRE); f.smoke([(x - 32 + 12 * k, y - 4 + 5 * math.sin(k * 2.2), 9 + 2 * (k % 2), .95) for k in range(4)], FOG[:5], seed=5)
    if i == 7: f.smoke([(CX - 118 + 15 * k, GROUND - 66 - 3 * k + 5 * math.sin(k * 2.2), 9 + 2 * (k % 2), .85) for k in range(4)], FOG[:4], seed=6)
    if i == 8: f.smoke([(CX - 122 + 18 * k, GROUND - 74 - 3 * k + 5 * math.sin(k * 2.2), 5 + 1.5 * (k % 2), .8) for k in range(4)], FOG[:3], seed=6)
    return f
WIDE = dict(op=1., e=(40, -54), h=(55, -44), e2=(-30, -54), h2=(-46, -46), pt=0.)
CT = steps(BASE, None, dict(sq=.98, head=(1, 0, .04), look=1.6, eyes=.7, h2=(-20, -54), gun=(23, -36, 1.98, 0), t=.05), dict(x=5, sq=.95, lean=4, head=(0, 1, .0), look=0., eyes=.5, gun=(0, 0, 0., -1), e=(30, -42), h=(12, -42), e2=(-18, -40), h2=(-4, -40), pt=0., tail=1, t=.12), dict(op=.35, e=(34, -46), h=(26, -42), e2=(-22, -46), h2=(-20, -42), t=.2, eyes=.9), dict(WIDE, x=8, sq=1.03, lean=0, head=(-1, -1, -.05), hat=(0, -4, .06), eyes=1.2, slant=-.25, tail=0, scarf=.6, t=.28, lid=.5), dict(hat=(0, -1, 0.), sq=1.02, t=.36, scarf=.4, lid=.62), dict(sq=1.01, head=(-1, -1, .06), look=1.6, t=.44, lid=.6), dict(head=(-1, -1, -.05), look=-1., t=.52, lid=.5), dict(sq=1., head=(0, 0, 0.), look=0., eyes=1., t=.60, scarf=.2, lid=.36), dict(x=5, op=.4, e=(34, -46), h=(28, -40), e2=(-22, -44), h2=(-20, -44), t=.7, lid=.24), dict(x=1, op=0., slant=0., e=BASE['e'], h=BASE['h'], e2=(-21, -38), h2=(-22, -57), pt=1., gun=(23, -38, 1.95, 0), t=.85, lid=.18), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 3 <= i <= 9:                                                # nothing comes out of the coat, in great quantity
        k = (0, 0, 0, .35, .8, 1.05, 1.15, 1.1, .9, .5)[i]; f.smoke([(CX + 10 + x * (.55 + .5 * k) + 3 * math.sin(i * .9 + j), GROUND - 6 - y * k - 3 * (j % 2), (9 + 2.4 * (j % 3)) * k, .95) for j, (x, y) in enumerate(((-86, 3), (-66, 9), (-46, 20), (-30, 36), (52, 34), (62, 18), (74, 8), (88, 2), (-60, 0), (66, 0)))], FOG[:5], seed=4)
        q = (0, 0, 0, .1, .34, .42, .38, .30, .20, 0)[i] * .62; e = np.hypot((X - CX - 12) / 62, (Y - GROUND + 52) / 60) + .10 * (noise(X * .1, Y * .1 - i * .4, 5) - .5); f.glow(np.where(~f.solid & ~f.air & (Y < GROUND), np.clip(1.05 - e, 0, .5) * 2 * q, 0), EYE)
    return f
HT = steps(BASE, dict(x=8, lean=15, sq=.98, head=(4, -2, .22), hat=(4, -11, .3), eyes=1.2, slant=-.5, e=(40, -50), h=(46, -62), e2=(-26, -52), h2=(-34, -66), pt=0., gun=(34, -52, 2.4, 0), scarf=-.3, tail=-7, box=(-2, 0, -.05), lid=.6, t=.1), dict(x=14, lean=20, sq=.95, head=(7, -2, .34), hat=(8, -18, .6), eyes=.3, h=(50, -68), h2=(-30, -74), e2=(-22, -58), gun=(38, -56, 2.7, 0), tail=-11, lid=.8, full=.92, t=.2), dict(x=12, lean=8, sq=.95, head=(3, 1, .1), hat=(5, -14, .3), eyes=.9, h=(40, -44), e=(40, -46), h2=(-24, -60), e2=(-22, -44), gun=(30, -44, 2.2, 0), tail=5, scarf=.7, lid=.3, box=(-1, 0, 0.), t=.3), dict(x=8, lean=1, sq=.95, head=(0, 1, 0.), hat=(1, -4, .08), slant=.4, eyes=1., h=(30, -36), e=(35, -44), h2=(-22, -56), e2=(-21, -38), gun=(24, -40, 2., 0), tail=2, scarf=.3, lid=.2, box=(0, 0, 0.), full=1., t=.4), dict(x=4, lean=0, sq=.985, hat=(0, 1, 0.), slant=.2, pt=1., h=BASE['h'], e=BASE['e'], gun=(23, -41, 1.94, 0), tail=.5, lid=.16, t=.6), dict(x=1, hat=(0, 0, 0.), slant=0., h2=(-25, -58), e2=BASE['e2'], t=.8), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=10, lean=5, sq=.98, head=(1, 0, .05), hat=(3, -8, .2), eyes=1.1, slant=-.5, pt=0., e=(34, -44), h=(16, -46), e2=(-20, -44), h2=(-2, -50), gun=(36, -40, 2.7, 0), full=.95, lid=.3, t=.3, tail=0, scarf=.3), dict(x=8, lean=1, sq=.94, head=(0, 2, 0.), hat=(0, -2, .05), full=.84, eyes=1., gun=(44, -22, 2.95, 0), h=(14, -40), h2=(0, -44), t=.4), dict(x=6, lean=-4, sq=.84, head=(-1, 4, -.06), full=.70, eyes=.9, gun=(48, -10, 3.1, 0), e=(28, -38), h=(12, -30), e2=(-18, -38), h2=(-6, -32), t=.5, hat=(0, 1, 0.)), dict(x=2, lean=-10, sq=.70, head=(-2, 8, -.12), full=.54, eyes=.8, hat=(0, 5, -.04), gun=(48, -8, 3.14, 0), t=.6), dict(x=-2, lean=-14, sq=.56, head=(-3, 13, -.2), full=.38, eyes=.7, hat=(0, 9, -.1), gun=(48, -9, 3.14, 0), t=.7), dict(x=-5, lean=-15, sq=.44, head=(-3, 18, -.24), full=.2, eyes=0., hat=(2, 8, -.1), gun=(48, -11, 3.14, 0), lid=.1, t=.8), dict(x=-6, lean=-15, sq=.38, head=(-3, 21, -.26), full=.08, hat=(4, 5, -.06), gun=(48, -13, 3.14, 0), lid=.05, t=.9), dict(sq=.35, full=.04, hat=(4, 4, -.04), lid=.03, gun=(48, -14, 3.14, 0)), dict(sq=.34, t=1.))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i >= 4:                                                     # the weather leaves the clothes, and takes the eyes along
        k = i - 4; f.smoke([(CX + 6 + 15 * (j - 3) + 4 * math.sin(k * .7 + j * 2), GROUND - 34 - 6.4 * k - 7 * ((j * 2) % 3), (9.5 + 2.5 * (j % 3)) * max(0, min(1, .45 + .2 * k) - max(0, k - 5) * .16), .95) for j in range(7)], FOG[:5], over=i > 5, seed=7)
        if 7 <= i <= 12:
            o = {7: .8, 8: 1., 9: 1., 10: .15, 11: .9, 12: .5}[i]; x, y = CX + 2 + 2 * math.sin(k), GROUND - 46 - 6.4 * k
            for u, r in ((-6, 3.), (4, 3.8)): f.glow(np.where(((X - x - u) / r) ** 2 + ((Y - y) / (3.4 * o)) ** 2 < 1, .95 if o > .3 else .5, 0), EYE)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'bombard', EYE, FOG
