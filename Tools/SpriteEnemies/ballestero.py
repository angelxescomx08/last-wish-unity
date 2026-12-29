"""Ballestero de Hielo: he brought his stool, his cushion, his cocoa and his own piece of wall. There is no hurry: there is one bolt for you."""
import kit; CANVAS = (280, 168, 186, 146); kit.canvas(*CANVAS)
from kit import *
COAT = ramp('2c1420', '6a3a20', 'ae6e2a', 'e0a43c', 'f8d47a'); FUR = ramp('4a4258', '8e8494', 'cabfb4', 'f0e6d0', 'fffcf0'); ICE = ramp('16305e', '2c6aa6', '56b0dc', 'a6e4f6', 'f4ffff'); STEEL = ramp('181a2a', '3c4258', '707a90', 'b0bac6', 'eef2ee'); WOOD = ramp('1c0f16', '4a2a20', '84522c', 'bc843e'); SKIN = ramp('3a1a2c', '9a4c50', 'dc8a6c', 'f6bc92', 'ffe6c0'); WOOL = ramp('380a20', '8a1c36', 'cc3c3e', 'f27c58'); EYES = ramp('5a2208', 'c86a18', 'ffc03c', 'fff6cc'); COLD = ramp('1c4a86', '3a92cc', '7cd8f4', 'd4fbff', 'ffffff'); STEAM = ramp('5a5878', '8c8aa8', 'c4c4d8', 'f0f0f8')
PALETTE = COAT + FUR + ICE + STEEL + WOOD + SKIN + WOOL + STEAM
#  bow: how far the crossbow is from its rest, its turn, how much the string is drawn; bolt: there is one in it; el: near elbow; k1, k2: near and far boot; stool: slide and tilt; wall: how much it has grown; mug: where the cup is (0 0: on the wall) and its tilt; shut: the eye he does not aim with; fly: (x, y, angle) of a bolt in the air
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., head=(0., 0., 0.), hat=(0., 0., 0.), bow=(0., 0., 0.), draw=1., bolt=1, el=(9., -29.), k1=(-9., 0.), k2=(3., 0.), stool=(0., 0.), wall=0., mug=(0., 0., 0.), eye=.95, shut=1., brow=.3, mouth=0., scarf=0., steam=0., fly=None, hands=1., snow=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], 80.); P = lambda *L: [at(q) for q in L]; F = lambda *L: [(CX + q[0], min(GROUND + .5, GROUND + q[1])) + tuple(q[2:]) for q in L]; g = p['wall']
    def ice(L, lo, seed, R=6):                                         # clear at the edge, deep inside, with its cracks
        m = f.form(L, ICE, R, lo, .10, seed, soft=False); return m
    # the tooth of the battlement behind the bow
    T = lambda y: y - g * 22
    ice(F((-47, -30), (-47, T(-52)), (-43, T(-56)), (-24, T(-56)), (-21, T(-53)), (-21, -30)), -.22, 3); f.form(F((-49, T(-52)), (-47, T(-57)), (-39, T(-60)), (-30, T(-58.4)), (-21, T(-59)), (-18, T(-54)), (-24, T(-53)), (-31, T(-51.6)), (-40, T(-53.4))), FUR, 3, .04)
    # the stool, with a cushion that has tassels
    sx, sr = p['stool']; S = about((16, 0), sr, (sx, 0)); Q = lambda *L: F(*[S(q) for q in L])
    for a, b in (((10, -11), (4, 0)), ((25, -11), (31, 0)), ((17, -11), (17, -1))): f.limb(Q(a, b), (2.4, 1.9), WOOD, -.05 - .14 * (a[0] == 17), n=20)
    f.stroke(Q((7, -5.4), (28, -5.4)), WOOD[2], 1.); f.slab(Q((5, -13.6), (5, -9.6), (31, -9.6), (31, -13.6)), WOOD, .74, .1, .4)
    # his quiver leans on the stool, bolts of ice in it
    for u, v, w in ((34, -32, .3), (44, -34, -.2), (39, -37, 0)): f.stroke(Q((38 + (u - 39) * .5, -20), (u, v)), WOOD[3], .9); f.form(Q((u - 2.6, v + 5), (u - 3, v - 2, 1), (u, v), (u + 3, v - 2, 1), (u + 2.6, v + 5), (u, v + 7)), WOOL if w == 0 else FUR, 2, .14)
    f.form(Q((32, -22), (39, -24.6), (45.6, -22.6), (43, -2), (40, .5), (34, .5), (32, -2)), WOOD, 5, -.02, .1); f.form(Q((31, -23), (39, -25.6), (46.6, -23.4), (46, -18.6), (39, -20), (31.6, -18)), FUR, 3, .02, .2); f.stroke(Q((33, -8), (43, -9)), COAT[3], .9)
    # far leg, coat: a sack of quilted wool that sits
    def boot(q, hip, knee, lo):
        kx, ky = q; b = lambda *L: F(*[(kx + u, ky + v) + tuple(z) for u, v, *z in L]); K = at(knee); H_ = at(hip); a = b((1, -9))[0]
        f.form([(H_[0], H_[1] - 7), (K[0] - 1, K[1] - 6.4), (K[0] - 6.6, K[1] - 1), (a[0] - 5.4, a[1]), (a[0] + 5.6, a[1]), (K[0] + 6, K[1] + 5), (H_[0] + 1, H_[1] + 6)], COAT, 6, lo - .12, .12); f.form(b((-5.6, -10), (6.6, -10), (6.4, -5), (6.6, .5, 1), (-11, .5, 1), (-12, -3), (-5.4, -5.4)), WOOD, 4, lo + .04); f.form(b((-7, -12.4), (0, -14), (7.6, -12.4), (8.2, -9), (0, -8), (-7.4, -8.8)), FUR, 3, lo); f.stroke(b((-11, -.7), (6, -.7)), WOOD[0], .6)
    boot(p['k2'], (18, -21), (0 + p['k2'][0] * .4, -23), -.14)
    f.form(Q((3, -19), (6, -13), (18, -12.4), (31, -13), (34, -18), (30, -22), (6, -22)), WOOL, 4, .08); [(f.stroke(Q((x, -16), (x + s, -10)), COAT[3], .9), f.stroke(Q((x + s, -11), (x + s * 1.2, -7.6)), COAT[4], 1.2)) for x, s in ((4, -1.4), (33, 1.6))]
    o = at((14, -34)); u_, v_ = X - o[0], Y - o[1]; quilt = -.34 * (((u_ * .8 + v_) % 9 < 1.1) | ((u_ * .8 - v_) % 9 < 1.1)) + .10 * (((u_ * .8 + v_) % 9 > 7.8) | ((u_ * .8 - v_) % 9 < 2.2))
    f.form(P((-4, -52), (-8, -42), (-6, -30), (1, -24), (10, -20), (26, -19), (34, -23), (35, -34), (31, -46), (22, -56), (8, -60)), COAT, 14, .06, .06, 2, add=quilt)
    f.form(P((4, -20), (12, -17.4), (24, -16.6), (37, -20), (36, -26), (24, -22), (12, -23), (4, -25)), FUR, 3, -.02, .2, 1)
    boot(p['k1'], (17, -20), (-6 + (p['k1'][0] + 9) * .5, -21 + p['k1'][1] * .6), .06)
    # the wall he carries with him
    A = ice(F((-52, .5), (-53, -30), (-50, -34), (-16, -34), (-13, -31), (-13, .5)), .02, 5, 8)
    for L in (((-52, -17), (-13, -17)), ((-34, -33), (-33, -17)), ((-42, -17), (-41, 0)), ((-24, -17), (-25, 0))): f.stroke(F(*L), ICE[1], .7); f.stroke([(a + .9, b + 1.3) for a, b in F(*L)], ICE[3], .45)
    for L in (((-49, -28), (-46, -24), (-47, -20)), ((-20, -13), (-18, -8), (-21, -4)), ((-38, -12), (-36, -7), (-31, -5))): f.stroke(F(*L), ICE[4], .5)
    f.form(F((-55, -29), (-53, -35), (-44, -38), (-34, -36), (-24, -38.4), (-15, -36), (-10.4, -30), (-14, -28.6), (-18, -31), (-24, -29), (-29, -31.4), (-36, -27.6), (-42, -31), (-49, -26.4)), FUR, 4, .08)
    # cocoa
    mx, my, mr = p['mug']; M = about((-46, -39), mr, (14 + mx, -20.4 - (g * 22) + my)); q = lambda *L: F(*[M(z) for z in L]); mg = lambda: (f.stroke(q((-42, -42.6), (-38.4, -42), (-38.8, -38.4), (-42, -38)), WOOL[1], .9), f.slab(q((-50.4, -44), (-49.6, -36.4), (-42.4, -36.4), (-41.6, -44)), WOOL, .74, .5), f.stroke(q((-50, -41), (-42, -41)), FUR[3], .8), f.flat(ring(q((-50.6, -44), (-46, -45.4), (-41.4, -44), (-46, -42.8))), WOOD[1]))
    mg()
    if p['steam'] is not None: z = M((-46, -46)); s_ = p['steam']; f.smoke([(CX + z[0] + 2.4 * math.sin(tau * (s_ + k * .22)) * (.4 + k * .3), GROUND + z[1] - 3.6 * k - 3.6 * ((s_ * 3) % 1), 2.3 - .34 * abs(k - 1.2 + ((s_ * 3) % 1)), 1.) for k in range(5)], STEAM, seed=2)
    # the crossbow: bigger than what is left of him
    bx, by, ba = p['bow']; ro = at((6, -47)); C = about((6, -47), ba, (ro[0] - CX - 6 + bx, ro[1] - GROUND + 47 + by)); B = lambda *L: [(CX + z[0], GROUND + z[1]) + tuple(z[2:]) for z in (C(q) for q in L)]; dr = p['draw']
    fh = (-22, -43.6)
    if p['hands'] > .5: a = at((-1, -45)); h = B(fh)[0]; f.form([(a[0] + 3, a[1] - 4), ((a[0] + h[0]) / 2, (a[1] + h[1]) / 2 - 1), (h[0] + 2, h[1] - 3), (h[0] + 2, h[1] + 5), ((a[0] + h[0]) / 2, (a[1] + h[1]) / 2 + 8), (a[0] + 6, a[1] + 10)], COAT, 5, -.14, add=0)
    fl = 5 * (1 - dr); tip1, tip2 = (-40 + 5 * dr - fl * .4, -71 + 2 * dr), (-37 + 5 * dr - fl * .4, -27 - 2 * dr); nut = (-11 - 25 * (1 - dr), -50)
    f.stroke(B(tip1, nut), FUR[3], .6); 
    f.form(B((-46, -48.6), (-20, -48.8), (4, -50), (13, -53), (15, -44), (5, -42), (-3, -43.4), (-20, -44.4), (-46, -45.4)), WOOD, 3, .10); f.stroke(B((-44, -47.8), (-10, -48), (4, -49)), WOOD[3], .6); f.slab(B((-14, -52), (-14, -44), (-8, -43.6), (-8, -52)), STEEL, .66, .3, .3)
    f.stroke(B((-6, -43), (-3, -38.6), (3, -39)), STEEL[2], .8)
    if p['bolt']: f.slab(B((-54, -51.6), (-54, -49.8), (-12, -49.4), (-12, -51.2)), ICE, .8, -.2); f.form(B((-66, -50.6, 1), (-57, -53.8, 1), (-54.4, -50.6), (-57, -47.4, 1)), ICE, 2, .34); f.slab(B((-20, -51), (-15, -54.6), (-10, -54.2), (-12, -51)), WOOL, .74)
    f.limb(B(tip1, (-47 + 1.5 * dr, -62), (-50, -48.6), (-46 + 1.5 * dr, -36), tip2), (1.2, 2.5, 3.7, 2.5, 1.2), ICE, .10, lambda q, d: .12 * np.sin(q * 34), n=60); f.stroke(B(tip2, nut), FUR[4], .7); f.slab(B((-53.4, -53), (-53.4, -44), (-48, -44), (-48, -53)), STEEL, .6, .3, .3); [f.flat(np.hypot(X - z[0], Y - z[1]) < .8, STEEL[4]) for z in B((-50.8, -51), (-50.8, -46))]
    if p['hands'] > .5: h = B(fh)[0]; f.form([(h[0] - 5, h[1] - 3), (h[0] - 1, h[1] - 5.4), (h[0] + 4.6, h[1] - 3), (h[0] + 5, h[1] + 3.4), (h[0], h[1] + 5.4), (h[0] - 5, h[1] + 3)], WOOL, 3, .06); f.stroke([(h[0] + 3.6, h[1] - 3), (h[0] + 3.6, h[1] + 3.6)], FUR[3], .9)
    # head, sunk in the scarf to the nose
    o = at((4 + p['head'][0], -52 + p['head'][1])); hd = about((4, -52), p['head'][2] + .008 * p['lean'], (o[0] - CX - 4, o[1] - GROUND + 52)); K = lambda *L: [(CX + z[0], GROUND + z[1]) + tuple(z[2:]) for z in (hd(q) for q in L)]; sc = p['scarf']
    f.form(K((14, -55), (22, -54), (29 + sc, -47 - .6 * sc), (36 + 2 * sc, -44 - 1.6 * sc), (42 + 3 * sc, -46 - 2.4 * sc, 1), (41 + 3 * sc, -38 - 2 * sc, 1), (34 + 2 * sc, -37 - 1.2 * sc), (26 + sc, -41 - .4 * sc), (16, -47)), WOOL, 3, -.02); z = K((36.4 + 2 * sc, -45 - 1.6 * sc), (35.4 + 2 * sc, -36.6 - 1.4 * sc), (31 + 1.4 * sc, -45.6 - .8 * sc), (30 + 1.4 * sc, -37.8 - .8 * sc)); f.stroke(z[:2], FUR[3], 1.); f.stroke(z[2:], FUR[3], 1.)
    m = f.form(K((-12, -74), (0, -78), (12, -74), (17, -64), (14, -54), (4, -49), (-9, -49), (-15, -56), (-16, -66)), FUR, 8, -.02); z = K((0, -62))[0]; f.ink(m & (np.floor((Y - z[1] + 40 + ((X - z[0]) / 10) ** 2) / 1.0) % 3 == 0), FUR, .30)
    h = f.form(K((-15, -69), (-6, -71), (3, -68), (4, -60), (-1, -54), (-10, -53), (-16, -58)), SKIN, 5, .02)
    # eyes: one shut so that the other sees better
    q1, q2 = K((-12.6, -63))[0], K((-3.4, -63.4))[0]; b = p['brow']
    if p['shut'] > .5: f.stroke(K((-16, -62), (-13, -64.4), (-9.6, -62.4)), SKIN[0], .9); f.stroke(K((-15.4, -65), (-12, -66.4)), SKIN[1], .6)
    else: f.flat((np.hypot((X - q1[0]) / 3.6, (Y - q1[1]) / 3.8) < 1) & h, SKIN[0]); f.eye(*q1, 2.8, 3., EYES, p['eye'], .3 * b, SKIN[0], look=(-.8, .2), cut=h)
    f.flat((np.hypot((X - q2[0]) / 5., (Y - q2[1]) / 4.4) < 1) & h, SKIN[0]); f.eye(*q2, 4.1, 3.7, EYES, p['eye'], -.35 * b, SKIN[0], look=(-1., .2), cut=h)
    if p['eye'] > .35: f.flat((np.abs(X - q2[0] + 1.5) < .9) & (np.abs(Y - q2[1]) < 1.3), SKIN[0])
    f.stroke(K((-8.6, -67 + b * .6), (-3, -69.4), (2.4, -67)), WOOD[1], 1.3)
    if p['mouth'] > .1: z = K((-9, -53.4))[0]; f.flat(np.hypot((X - z[0]) / 3.6, (Y - z[1]) / (1 + 2.8 * p['mouth'])) < 1, SKIN[0])
    f.form(K((-14, -55), (-4, -53), (10, -55), (16, -53), (15, -46), (5, -42.4), (-8, -43), (-14, -47.6)), WOOL, 5, .06); [f.stroke(K((u, -53.6), (u + 1.6, -48), (u + 1, -43.6)), FUR[3], 1.) for u in (-9, 0, 9)]
    f.form(K((-13, -63), (-19, -61.6), (-22, -57.6), (-19.4, -54), (-13.4, -54.6), (-10.6, -58.4)), WOOL, 4, .20); z = K((-18.6, -59.6))[0]; f.flat(np.hypot(X - z[0], Y - z[1]) < .9, SKIN[4]); f.form(K((-20.4, -54.6), (-17.4, -54.6), (-19.2, -48.4 - 2 * p['snow'], 1)), ICE, 1, .3)
    # a pot of a helmet, snow on it
    t = about((0, -72), p['hat'][2], p['hat'][:2]); N = lambda *L: K(*[t(q) for q in L])
    f.form(N((-15, -71), (-14, -81), (-6, -87), (3, -87.6), (12, -83), (17, -71)), STEEL, 8, .0); f.stroke(N((0, -87), (-2, -79), (-2, -72)), STEEL[1], .6); f.stroke(N((1.4, -87), (-.4, -79), (-.4, -72)), STEEL[4], .5)
    f.form(N((-25, -65), (-18, -72), (-4, -74.6), (12, -74), (24, -69), (27, -64), (17, -66.6), (2, -68.6), (-12, -68)), STEEL, 4, .10); [f.flat(np.hypot(X - z[0], Y - z[1]) < .9, STEEL[4]) for z in N((-14, -70.4), (-5, -72), (5, -72), (14, -70.4))]
    f.form(N((-10, -84), (-4, -89), (4, -90), (12, -86.6), (15, -80), (9, -81.6), (4, -84), (-3, -83)), FUR, 3, .10)
    # near arm, elbow out, and the finger that has all the time in the world
    if p['hands'] > .5:
        s0, e, h = at((21, -48)), at(p['el']), B((-1.6, -43))[0]; nx = (e[0] - h[0]) * .16, (e[1] - h[1]) * .16
        f.form([(s0[0] - 6, s0[1] - 7), (s0[0] + 5, s0[1] - 4), (s0[0] + 6.4, s0[1] + 6), (e[0] + 7.6, e[1] + 2), (e[0] + 1, e[1] + 6.6), (e[0] - 6, e[1] + 3), (h[0] - 2.6 + nx[0], h[1] + 5 + nx[1]), (h[0] + 3.4 + nx[0], h[1] - 4.4 + nx[1]), ((s0[0] + e[0]) / 2 - 7, (s0[1] + e[1]) / 2 - 2)], COAT, 7, .10, .06, 3, add=quilt * .7)
        f.form([(h[0] - 1, h[1] - 5), (h[0] + 4.4, h[1] - 5), (h[0] + 7, h[1]), (h[0] + 4.6, h[1] + 5.4), (h[0] - .6, h[1] + 6)], FUR, 3, .08, .2); f.form([(h[0] - 6.4, h[1] - 2.6), (h[0] - 2, h[1] - 5), (h[0] + 2.4, h[1] - 3), (h[0] + 2.4, h[1] + 4), (h[0] - 3, h[1] + 5)], WOOL, 3, .12); f.stroke([(h[0] - 5.4, h[1] + .6), (h[0] - 1, h[1] + .8)], WOOL[0], .5)
    if g > .05:                                                         # when it grows, a second course comes up in front
        h = 24 * g; ice(F((-54, -31), (-54, -32 - h), (-50, -36 - h), (-17, -36 - h), (-12, -32 - h), (-12, -31)), .06, 7, 7); f.stroke(F((-53, -31.6), (-13, -31.6)), ICE[1], .8); f.stroke(F((-32, -32), (-32, -34 - h)), ICE[1], .7); f.stroke(F((-49, -34 - h * .8), (-46, -33 - h * .4), (-48, -33)), ICE[4], .6)
    if mx or my:                                                        # the mitten that comes for the cup
        z = M((-40, -40)); z = (CX + z[0], GROUND + z[1]); f.form([(z[0] - 1, z[1] - 4), (z[0] + 4, z[1] - 4.6), (z[0] + 10, z[1] - 1), (z[0] + 14, z[1] + 8), (z[0] + 5, z[1] + 10), (z[0] - 1, z[1] + 5)], COAT, 4, .04); mg(); f.form([(z[0] - 3.6, z[1] - 4), (z[0] + 1, z[1] - 5), (z[0] + 5, z[1] - 1), (z[0] + 3.4, z[1] + 5), (z[0] - 3, z[1] + 4.4)], WOOL, 3, .12)
    if p['fly']:
        x, y, a = p['fly']; c, s = math.cos(a), math.sin(a); V = lambda *L: [(CX + x - u * c + v * s, min(GROUND + .5, GROUND + y - u * s - v * c)) for u, v in L]; f.slab(V((-14, -1), (-14, 1), (18, 1), (18, -1)), ICE, .75); f.form(V((-24, 0), (-15, -3.4), (-13, 0), (-15, 3.4)), ICE, 2, .3); f.slab(V((9, -.6), (14, -4.4), (20, -4.4), (17, 0), (20, 4.4), (14, 4.4)), WOOL, .72)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); n = 1.6 if i in (15, 16, 17) else 0
    return figure(steam=t, sq=1 + .014 * b, lean=-.8 * l, head=(-.5 * l2, .5 * l2 + .3 * n, .03 * l2), hat=(0, -.4 * b - .5 * n, .025 * l3), bow=(-.3 * l, .5 * l2, .018 * l2), el=(9 + .4 * l, -29 - .8 * l), scarf=.8 * l3, eye={8: .5, 9: .1, 10: .6}.get(i, .95 + .08 * b), shut=0. if i in (16, 17, 18) else 1., snow=.5 + .5 * b, k1=(-9, -1.4 * max(0, math.sin(tau * 3 * t)) * (t > .6)))
AT = steps(BASE, None, dict(lean=-4, sq=.97, head=(-1, 1, -.05), bow=(-1, 1, -.02), eye=.7, brow=.7, steam=.05, scarf=-.4), dict(lean=2, sq=1.02, head=(1, -1, .05), bow=(3, -1, .05), el=(13, -33), eye=.85, brow=.9, scarf=.6, steam=.1), dict(lean=5, sq=.94, wide=1.03, head=(1, 2, -.02), bow=(4, 2, .02), el=(16, -30), hat=(0, 1, -.05), eye=.5, brow=1.4, scarf=1., steam=.15),
    dict(lean=12, sq=1., wide=1., head=(2, -1, .12), hat=(1, -3, .06), bow=(5, -2, .24), draw=0., bolt=0, el=(17, -36), eye=1.05, brow=-.4, shut=0., k1=(-13, -7), scarf=-1.6, stool=(2, .06), steam=.2, fly=(-104, -53, math.pi)), dict(lean=20, sq=.97, head=(3, 0, .22), hat=(3, -9, .20), bow=(8, -4, .46), el=(19, -38), eye=.3, k1=(-19, -16), k2=(-2, -8), scarf=-2.2, stool=(5, .17), steam=.25, fly=None), dict(lean=17, sq=.96, head=(2, 0, .16), hat=(2, -5, .10), bow=(7, -2, .36), eye=.7, k1=(-17, -12), k2=(0, -5), stool=(5, .13), scarf=-1.2, steam=.3),
    dict(lean=5, sq=.95, wide=1.02, head=(0, 1, .02), hat=(0, 0, -.04), bow=(2, 1, .10), draw=.1, el=(12, -30), eye=.95, brow=.4, shut=0., k1=(-10, 0), k2=(3, 0), stool=(2, 0.), scarf=1.4, steam=.35), dict(lean=2, sq=.98, wide=1., head=(-1, 2, -.06), bow=(1, 1, .03), draw=.7, el=(16, -32), stool=(1, 0.), scarf=.8, steam=.4), dict(lean=0, sq=1., head=(0, .5, 0.), bow=(0, 0, 0.), draw=1., bolt=1, el=(9, -29), stool=(0, 0.), eye=.9, brow=.3, shut=1., scarf=.3, steam=.45))
def trail(f, x0, x1, y, k): g = np.clip((X - CX - x0) / (x1 - x0), 0, 1); f.glow(np.where((X > CX + x0) & (X < CX + x1) & (np.abs(Y - GROUND - y) < 2.6 * (1 - g) + .6) & ~f.solid, k * (1 - g) ** .7 * (.7 + .4 * noise(X * .2, Y * .9, 3)), 0), COLD)
def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i])
    if i == 3: q = (CX - 64, GROUND - 48); f.glow(np.clip(1.1 - np.hypot(X - q[0], (Y - q[1]) * 1.) / 9, 0, 1) * .55 * (~f.solid), COLD); sparks(f, [(q[0] - 6 + 7 * math.cos(j * 2.1), q[1] + 7 * math.sin(j * 2.1), 1.) for j in range(4)], COLD)
    if i == 4: trail(f, -122, -56, -53, 1.); f.glow(blast(CX - 56, GROUND - 56, 9, .8, 2) * (~f.solid), COLD)
    if i == 5: trail(f, -132, -62, -52, .6); f.glow(blast(CX - 136, GROUND - 50, 19, 1.05, 3), COLD); sparks(f, [(CX - 136 + (14 + 5 * (j % 3)) * math.cos(j * 1.1), GROUND - 50 + (14 + 5 * (j % 3)) * math.sin(j * 1.1), 1.2) for j in range(9)], COLD)
    if i == 6: f.glow(blast(CX - 137, GROUND - 48, 13, .5, 5), COLD); sparks(f, [(CX - 137 + (20 + 6 * (j % 3)) * math.cos(j * 1.1 + .3), GROUND - 46 + (18 + 5 * (j % 3)) * math.sin(j * 1.1 + .3), 1.) for j in range(9)], COLD)
    return f
HIDE = dict(x=-17, lean=0, sq=.80, wide=1.03, head=(0, 6, 0.), hat=(0, 1, 0.), bow=(20, 32, 1.5), el=(14, -30), k1=(-2, 0), k2=(8, 0), stool=(-12, 0.), eye=1., brow=0., shut=0.)
OVER = dict(HIDE, x=-18, sq=1.03, wide=1., head=(-1, -11, 0.), bow=(18, 14, 1.5), wall=1.)
CT = steps(BASE, None, dict(lean=3, sq=1.03, head=(1, -2, .08), hat=(0, -3, .05), eye=1.15, shut=0., brow=-.8, scarf=.8), dict(x=-4, lean=2, sq=.93, head=(1, 2, .04), bow=(8, 6, .55), el=(14, -31), eye=1.1, stool=(-3, 0.), k1=(-6, 0), scarf=-1), dict(HIDE, x=-12, sq=.84, bow=(16, 22, 1.3), wall=.4, stool=(-9, 0.), scarf=-1.4), dict(HIDE, sq=.66, wall=1., head=(-2, 9, 0.), hat=(0, 0, .04), eye=.1), dict(OVER, sq=.95, head=(-1, -6, 0.), eye=1.2, scarf=.6), dict(OVER, mug=(-6, 6, .15), eye=.9, scarf=.4), dict(OVER, sq=1.01, head=(1, -13, .12), hat=(1, 0, .05), mug=(-4, 11, .75), eye=.1, scarf=0.), dict(OVER, mug=(-6, 5, .1), eye=.6, scarf=-.3),
    dict(HIDE, x=-10, sq=.96, wall=.5, mug=(0, 0, 0.), head=(0, 1, .02), bow=(8, 10, .8), stool=(-7, 0.), eye=.9), dict(x=-3, sq=.98, wide=1., wall=.08, head=(0, 1, 0.), hat=(0, 0, 0.), bow=(3, 2, .15), el=(10, -29), k1=(-9, 0), k2=(3, 0), stool=(-2, 0.), eye=.95, brow=.2, scarf=.3), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 'steam': i / 12})
    if 3 <= i <= 8: k = i - 3; o = grow(grow(f.solid)) & ~grow(f.solid) & (X < CX - 8) & (Y < GROUND - 26); f.glow(np.where(o & (noise(X * .3, Y * .3 + i, 4) > .32), .95 - .1 * k, 0), COLD); sparks(f, [(CX - 33 + (26 + 1.2 * k) * math.cos(j * 2.4 + i * .3), GROUND - 34 - (12 + j * 7 + i * 4) % 50, 1. + .3 * (j % 2)) for j in range(9)], COLD)
    return f
HT = steps(BASE, dict(x=4, lean=15, sq=.96, head=(4, -2, .30), hat=(3, -8, .30), bow=(5, -5, .34), el=(16, -36), k1=(-14, -9), k2=(0, -3), eye=.25, shut=1., brow=-1., scarf=-2.4, stool=(4, .12), mug=(0, 0, .2)), dict(x=7, lean=21, sq=.94, head=(5, 0, .40), hat=(6, -14, .55), bow=(7, -6, .5), k1=(-15, -15), k2=(-2, -8), scarf=-3., stool=(8, .2)), dict(x=5, lean=11, sq=.95, head=(3, 1, .18), hat=(2, -4, .2), bow=(4, -2, .24), k1=(-11, -5), k2=(2, 0), eye=.6, shut=0., scarf=-.4, stool=(6, .08), mug=(0, 0, 0.)), dict(x=2, lean=2, sq=.95, wide=1.03, head=(0, 2, 0.), hat=(0, 1, -.08), bow=(1, 1, .02), el=(10, -29), k1=(-8, 0), k2=(3, 0), eye=.8, brow=1., scarf=1.8, stool=(3, 0.)), dict(x=1, lean=-1, sq=.98, wide=1.01, head=(0, 1, 0.), hat=(0, 0, 0.), bow=(0, 0, 0.), brow=1.2, scarf=1., stool=(1, 0.), eye=.9), dict(x=0, lean=0, sq=1., wide=1., head=(0, 0, 0.), k1=(-9, 0), brow=.6, shut=1., scarf=.4, stool=(0, 0.), eye=.95), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 'steam': i / 7})
DOWN = dict(x=6, lean=46, sq=.50, wide=1.04, head=(6, 2, .95), hat=(1, 0, .1), bow=(-5, -3, -.10), draw=0., bolt=0, el=(14, -34), k1=(-3, -34), k2=(6, -29), stool=(-6, 0.), scarf=.4, shut=0., brow=-.6)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=8, lean=24, sq=.94, head=(4, -1, .42), hat=(4, -8, .4), bow=(6, -2, 1.05), draw=0., bolt=0, k1=(-13, -18), k2=(-2, -10), eye=1.1, shut=0., stool=(6, .2), fly=(-34, -104, -1.75), scarf=-2, mug=(0, 0, 0.)), dict(x=9, lean=33, sq=.84, head=(5, 0, .62), hat=(3, -5, .3), bow=(6, 2, 1.1), k1=(-11, -26), k2=(-2, -18), stool=(3, .1), fly=(-28, -118, -1.3), scarf=-2.6), dict(DOWN, lean=40, sq=.66, head=(6, 1, .8), k1=(-9, -34), k2=(1, -27), bow=(0, 1, .5), eye=1.1, fly=(-14, -124, -.5), scarf=-1.4), dict(DOWN, sq=.46, eye=1.1, fly=(4, -124, .6), k1=(-4, -37)), dict(DOWN, eye=1.2, fly=(20, -112, 1.3)), dict(DOWN, eye=1.25, fly=(29, -76, 1.55)), dict(DOWN, sq=.44, eye=.1, head=(6, 4, 1.0), hat=(1, 3, 0.), fly=(37, -38, 1.62), k1=(-7, -31), k2=(2, -26)), dict(DOWN, sq=.47, eye=.1, head=(6, 3, .98), hat=(1, 2, 0.), fly=(37, -38, 1.5), k1=(-10, -20), k2=(-1, -18)), dict(DOWN, sq=.46, eye=.1, head=(6, 3, .98), hat=(1, 2, 0.), fly=(37, -37, 1.58), k1=(-14, -3), k2=(-4, -2)))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 'steam': i / 17 if i < 12 else None})
    if i == 5: dust(f, CX + 26, GROUND - 1, 9, 30, 1., 3)
    if i == 6: dust(f, CX + 26, GROUND - 2, 9, 36, .7, 3)
    if i == 8: sparks(f, [(CX + 36 + 12 * math.cos(j * 1.05), GROUND - 26 + 9 * math.sin(j * 1.05), 1.3) for j in range(6)], EYES)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'frosthunter', COLD, COAT
