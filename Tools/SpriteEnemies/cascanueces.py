"""Cascanueces: a jaw with a king around it. He was carved to open nuts and has never seen why he should stop there."""
import kit; CANVAS = (330, 174, 190, 152); kit.canvas(*CANVAS)
from kit import *
RED = ramp('2c0814', '7a1422', 'c42a2c', 'f05c3c', 'ffb084'); WOOD = ramp('361620', '874632', 'cb8650', 'f2be7c', 'ffe8b8'); BEARD = ramp('45466a', '8c92b0', 'c9cedc', 'f0f0ee', 'ffffff'); BLACK = ramp('0b0916', '221e34', '454260', '7e7c9e'); GOLD = ramp('4a2410', 'a0621c', 'e0a030', 'ffdc6a', 'fffbd0'); BLUE = ramp('121c46', '2a4a94', '5684d4', 'a6ccf6'); SOFT = ramp('4a0a2a', 'a82852', 'ee6880', 'ffb0ae', 'ffeee2'); EYES = ramp('8a8078', 'd8d0b8', 'f8f4e0', 'ffffff')
PALETTE = RED + WOOD + BEARD + BLACK + GOLD + BLUE + SOFT
#  open: how far the jaw is let down (1: to his belt); jaw: slide, lift and turn when it comes off for good; lev: the lever comes out; head, crown: slide, lift, turn; a1, a2: elbow and hand of the far and near arm; f1, f2: feet; beard: how late it is; soft: what he has inside, how much it shines; shells: bits of nut in the air
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., open=.0, jaw=(0., 0., 0.), lev=(0., 0., 0.), head=(0., 0., 0.), crown=(0., 0., 0.), a1=((-15., -30.), (-17., -20.)), a2=((22., -31.), (20., -18.)), f1=(-9., 0.), f2=(9., 0.), beard=0., soft=0., eyes=1., brow=0., look_=0., shells=(), body=(0., 0., 0.), off=0)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], 84.); G = lambda x, y: (CX + x, min(GROUND + .5, GROUND + y)); bd = about((4, -10), p['body'][2], p['body'][:2]); P = lambda *L: [at(bd(q)) for q in L]
    o = p['open']; hd = about((2, -46), p['head'][2], p['head'][:2]); H_ = lambda q: at(hd(q)) if p['off'] else at(hd(q)); K = lambda *L: [H_(q) for q in L]
    lt = about((14, -52), -.62 * o); jr = about((10, -46), -.10 * o, (-1.5 * o, 22 * o)); jt = lambda q: jr((q[0], q[1] - max(0, q[1] + 38) * .30 * min(1, o)) + tuple(q[2:])); jo = about((-8, -44), p['jaw'][2], p['jaw'][:2]); J_ = (lambda q: at(jo(q))) if p['off'] else (lambda q: at(hd(jt(q)))); J = lambda *L: [J_(q) for q in L]; bl = p['beard']
    def shell(x, y, r_, a): c, s = math.cos(a), math.sin(a); x, y = CX + x, min(GROUND - r_ * .35, GROUND + y); V = lambda *L: [(x + u * c - v * s, min(GROUND + .5, y + u * s + v * c)) for u, v in L]; f.form(V((-r_, -r_ * .3), (0, -r_), (r_, -r_ * .3), (r_ * .5, r_ * .4), (-r_ * .5, r_ * .4)), WOOD, 2, -.04); f.stroke(V((-r_ * .6, -r_ * .2), (r_ * .6, -r_ * .2)), WOOD[0], .5)
    for q in ((-24, -1, 3.2, .1), (-31, -1, 2.4, -.5), (25, -1, 2.8, .3)): shell(*q)
    # the lever that works him, down his back
    lv = p['lev']; L_ = (lambda q: at(about((26, -50), lv[2], lv[:2])(q))) if (lv[0] or lv[1] or lv[2]) else (lambda q: at(lt(q))); V = lambda *L: [L_(q) for q in L]
    f.form(V((8, -56), (22, -53), (33, -46), (39, -36), (42, -24), (37, -22), (33, -32), (27, -40), (18, -46), (8, -47)), WOOD, 4, -.10, .16, 2); f.stroke(V((12, -52), (24, -48), (33, -40), (38, -29)), WOOD[1], .6); f.orb(*V((39.6, -22))[0], 3.6, 3.6, GOLD, .02)
    # far arm, stiff as the day it was turned
    def arm(s, A, lo):
        e, w = A; s0, e_, w_ = P(s)[0], P(e)[0], P(w)[0]; n = (w_[0] - e_[0], w_[1] - e_[1]); L = math.hypot(*n) or 1; n = (n[0] / L, n[1] / L); t = (-n[1], n[0]); u = (e_[0] - s0[0], e_[1] - s0[1]); L = math.hypot(*u) or 1; u = (u[0] / L, u[1] / L); v = (-u[1], u[0])
        f.form([(s0[0] + v[0] * 5 - u[0] * 2, s0[1] + v[1] * 5 - u[1] * 2), (e_[0] + v[0] * 4.6, e_[1] + v[1] * 4.6), (w_[0] + t[0] * 4 - n[0] * 4, w_[1] + t[1] * 4 - n[1] * 4), (w_[0] - t[0] * 4 - n[0] * 4, w_[1] - t[1] * 4 - n[1] * 4), (e_[0] - v[0] * 4.6, e_[1] - v[1] * 4.6), (s0[0] - v[0] * 5 - u[0] * 2, s0[1] - v[1] * 5 - u[1] * 2)], RED, 5, lo, .05)
        c = (w_[0] - n[0] * 4, w_[1] - n[1] * 4); f.form([(w_[0] + t[0] * 3.8 + n[0] * a, w_[1] + t[1] * 3.8 + n[1] * a) if b > 0 else (w_[0] - t[0] * 3.8 + n[0] * a, w_[1] - t[1] * 3.8 + n[1] * a) for a, b in ((-2, 1), (3, 1), (5.6, 1), (5.6, -1), (3, -1), (-2, -1))], WOOD, 3, lo + .06); f.stroke([(w_[0] + n[0] * 2, w_[1] + n[1] * 2), (w_[0] + n[0] * 5, w_[1] + n[1] * 5)], WOOD[1], .5)
        f.slab([(c[0] + t[0] * 5.4 - n[0] * 1.6, c[1] + t[1] * 5.4 - n[1] * 1.6), (c[0] + t[0] * 5.4 + n[0] * 2.4, c[1] + t[1] * 5.4 + n[1] * 2.4), (c[0] - t[0] * 5.4 + n[0] * 2.4, c[1] - t[1] * 5.4 + n[1] * 2.4), (c[0] - t[0] * 5.4 - n[0] * 1.6, c[1] - t[1] * 5.4 - n[1] * 1.6)], GOLD, .70 + lo, .4)
        q = P((s[0], s[1] - 3))[0]; f.orb(q[0], q[1], 6.4, 4., GOLD, .02 + lo); f.stroke([(q[0] - 5, q[1] + 2), (q[0] + 5, q[1] + 2)], GOLD[1], .7); [f.stroke([(q[0] + k, q[1] + 2.6), (q[0] + k * 1.1, q[1] + 6)], GOLD[3 if k % 4 else 2], .8) for k in (-4, -2, 0, 2, 4)]
    arm((-12, -41), p['a1'], -.14)
    # legs: two pegs in boots that shine
    for (x, up), hx, lo in ((p['f1'], -7, -.08), (p['f2'], 8, .04)):
        a = P((hx, -19))[0]; b = lambda *L: [G(x + u, v - up) + tuple(z) for u, v, *z in L]; f.form([(a[0] - 6.4, a[1] - 3), (a[0] + 6.4, a[1] - 3), b((5, -11))[0], b((-5, -11))[0]], BLUE, 5, lo); f.stroke([(a[0] + 3.4, a[1] - 2), b((3.2, -10))[0]], GOLD[2], .7)
        f.form(b((-5.8, -12.6), (6, -12.6), (5.6, -6), (6.6, -1.6), (6.4, .5, 1), (-12, .5, 1), (-12.4, -3), (-6, -5.6)), BLACK, 4, lo + .08); f.stroke(b((-4.4, -11), (-3.6, -5.6), (-9, -3.4)), BLACK[3], .7); f.slab(b((-6.4, -13), (6.6, -13), (6.4, -10.6), (-6.2, -10.6)), GOLD, .62 + lo, .4)
    # the trunk: a skittle painted red
    m = f.form(P((-14, -45), (-16, -34), (-13, -20), (-10, -15.6), (4, -14), (15, -15.6), (18, -21), (20, -35), (17, -46), (2, -50)), RED, 9, .02, .05)
    for a, b in ((-41, -37), (-34, -31), (-27, -25)): f.stroke(P((-10, a), (0, b), (12, a)), GOLD[2], 1., m); f.stroke([(x, y + 1.3) for x, y in P((-10, a), (0, b), (12, a))], RED[1], .6, m)
    for y in (-39.6, -32.8, -26): q = P((0, y))[0]; f.orb(q[0], q[1], 1.9, 1.9, GOLD, .18)
    f.form(P((-14, -21), (0, -18), (17, -21), (17.4, -16.6), (2, -13.4), (-13, -16.6)), BLACK, 2, .04); q = P((0, -17))[0]; f.slab([(q[0] - 3.6, q[1] - 2.8), (q[0] + 3.6, q[1] - 2.8), (q[0] + 3.6, q[1] + 2.8), (q[0] - 3.6, q[1] + 2.8)], GOLD, .8, .4); f.flat((np.abs(X - q[0]) < 1.6) & (np.abs(Y - q[1]) < 1.1), BLACK[0])
    # hair behind, then the skull: one block of lime wood
    f.form(K((12, -82), (24, -78), (29, -66), (28, -52), (31, -42, 1), (24, -43), (22, -38, 1), (15, -44), (10, -56)), BEARD, 5, -.08); [f.stroke(K((u, -74), (u + 3, -60), (u + 2.4, -46)), BEARD[1], .7) for u in (17, 22)]
    gap = o > .04 or p['off']
    if gap:                                                             # what he does not want seen: he is upholstered
        A = K((-26, -58), (12, -58), (14, -50)); B = J((12, -45), (-26, -48)) if not p['off'] else K((12, -44), (-22, -46)); m = mo = poly(A + B); q0 = K((-7, -58))[0]; q1 = ((B[0][0] + B[1][0]) / 2, (B[0][1] + B[1][1]) / 2); T = max(6., q1[1] - q0[1]); w = np.clip((Y - q0[1]) / T, 0, 1); u = X - q0[0] - (q1[0] - q0[0]) * w
        g1, g2 = (u + (Y - q0[1])) / 9., (u - (Y - q0[1])) / 9.; puff = np.abs(np.sin(math.pi * g1) * np.sin(math.pi * g2)) ** .6; f.part(m, SOFT, .10 + .46 * puff * np.clip(1.15 - np.abs(u + 2) / 22, .2, 1) * np.clip(.35 + w * 1.6, 0, 1) - .10 * (u > 10), line=BLACK[0])
        f.flat(m & (np.abs(g1 - np.round(g1)) < .11) & (np.abs(g2 - np.round(g2)) < .11), GOLD[2])
        if o > .3 and not p['off']:
            f.form(J((-20, -48), (-21, -54 - 2 * o), (-13, -57 - 3 * o), (-4, -55 - 2 * o), (3, -57 - 2 * o), (9, -52), (9, -46)), SOFT, 5, -.08, cut=grow(m)); f.stroke(J((-6, -54 - 2 * o), (-7, -48)), SOFT[1], .7, m); z = K((-4, -58))[0]; f.form([(z[0] - 2.4, z[1]), (z[0] - 3.4, z[1] + 4 + 2 * o), (z[0], z[1] + 7 + 2 * o), (z[0] + 3.2, z[1] + 4 + 2 * o), (z[0] + 2, z[1])], SOFT, 2, .06, cut=grow(m))
    def lower():
        f.form(J((-20, -44), (-26, -36), (-25 + bl, -26), (-20 + 1.6 * bl, -17, 1), (-16 + 1.4 * bl, -21), (-11 + 1.7 * bl, -12, 1), (-7 + 1.3 * bl, -19), (-1 + 1.4 * bl, -15, 1), (1 + bl, -24), (7 + .6 * bl, -30), (6, -42)), BEARD, 6, .0)
        for u, v, w in ((-19, -40, -19), (-13, -40, -13), (-7, -40, -7), (0, -40, -1)): f.stroke(J((u, v), (u - 1 + bl * .8, -31), (w + 1.2 * bl, -23)), BEARD[1], .75); f.stroke([(x + 1.4, y) for x, y in J((u, v), (u - 1 + bl * .8, -31), (w + 1.2 * bl, -23))], BEARD[4], .5)
        for k in range(5): x = -26 + k * 5.6; f.slab(J((x, -49), (x + .3, -54.4 + .3 * k), (x + 5.1, -54 + .3 * k), (x + 5.2, -48.6)), BEARD, .84 - .04 * k, .1, .35, line=BLACK[0])
        f.form(J((-29, -49.4), (-29.6, -43), (-26, -38.6), (-14, -37.4), (2, -38.6), (11, -43), (13, -50), (4, -49)), WOOD, 5, .06, .12, 3); f.stroke(J((-27, -48), (-14, -46.8), (4, -47)), WOOD[4], .6); f.stroke(J((-21, -42), (-14, -40.8), (-8, -42)), WOOD[1], .6)
    def upper():
        for k in range(5): x = -27 + k * 5.8; f.slab(K((x, -60), (x + .2, -53.6 + .3 * k), (x + 5.2, -53.3 + .3 * k), (x + 5.4, -60)), BEARD, .96 - .05 * k, .1, .3, line=BLACK[0])
    if not p['off']: lower()
    m = f.form(K((-26, -80), (-29, -70), (-29.4, -61), (-24, -58.4), (-8, -57.4), (6, -56), (9, -48), (16, -45), (23, -50), (25, -66), (21, -82), (0, -86)), WOOD, 10, .05, .10, 1); upper()
    f.form(K((-30, -62), (-28, -65.6), (-14, -64), (4, -63), (7, -60), (4, -58), (-14, -58.6), (-28, -59.4)), WOOD, 2, .08)
    for L in (((12, -78), (15, -68), (14, -56)), ((17, -76), (20, -66), (19, -54))): f.stroke(K(*L), WOOD[1], .5, m)
    q = K((12, -52))[0]; f.orb(q[0], q[1], 4., 4., GOLD, .0); f.stroke([(q[0] - 2, q[1] - 1.4), (q[0] + 2, q[1] + 1.4)], GOLD[0], .8)
    q = K((6, -66))[0]; f.flat((np.hypot((X - q[0]) / 4.2, (Y - q[1]) / 3.6) < 1) & m, RED[3]); f.flat((np.hypot((X - q[0] + 1) / 2, (Y - q[1] + 1) / 1.6) < 1) & m, RED[4])
    for u, w, z in ((-20.6, 4., .3), (-4.6, 5.4, -.3)):
        q = K((u, -74))[0]; f.flat((np.hypot((X - q[0]) / (w + 1.1), (Y - q[1]) / (w + .7)) < 1) & m, BLACK[0]); f.eye(q[0], q[1], w, w * .94, EYES, p['eyes'], z * p['brow'], BLACK[0], cut=m, k=1.5)
        if p['eyes'] > .3: z_ = (q[0] - 1.5 + 2.4 * p['look_'], q[1] + .4); f.flat((np.hypot(X - z_[0], Y - z_[1]) < 2.2) & (np.abs(Y - q[1]) < w * p['eyes']), BLUE[1]); f.flat(np.hypot(X - z_[0], Y - z_[1]) < 1.1, BLACK[0])
    b = 2.4 * p['brow']; f.stroke(K((-26, -81.4 - b * .3), (-16.6, -80 + b)), BLACK[1], 1.6); f.stroke(K((-12, -80.4 + b), (-4, -83.4), (4, -80.4 - b * .3)), BLACK[1], 1.8)
    f.form(K((-15, -72), (-22, -69), (-30, -67.6), (-33.4, -64), (-28, -62), (-17, -62.6), (-12, -65)), WOOD, 4, .16); q = K((-29.6, -66))[0]; f.flat(np.hypot((X - q[0]) / 2, (Y - q[1]) / 1.3) < 1, RED[3])
    f.form(K((-18, -65.4), (-27, -61), (-34, -61.6), (-37.4, -67, 1), (-34.6, -58), (-26, -56), (-17, -60), (-8, -56.6), (3, -56.4), (10, -62), (9.6, -68, 1), (4, -63), (-6, -62)), BLACK, 3, .12); f.stroke(K((-13, -62.4), (-5, -60.4), (3, -60.4)), BLACK[3], .6)
    # crown: it fits him because it is nailed
    t = about((-1, -84), p['crown'][2], p['crown'][:2]); N = lambda *L: K(*[t(q) for q in L])
    f.form(N((-20, -87), (-21, -96), (-12, -102), (0, -100), (12, -102), (19, -95), (18, -86)), RED, 5, -.02); f.stroke(N((-1, -100), (-1.6, -92), (-1, -87)), RED[1], .9)
    f.form(N((-26, -82, 1), (-29, -97, 1), (-19, -90, 1), (-15, -103, 1), (-7, -91, 1), (-1, -106, 1), (6, -91, 1), (14, -102, 1), (18, -90, 1), (28, -95, 1), (24, -81, 1), (10, -78.6), (-12, -79)), GOLD, 4, .02); f.stroke(N((-25, -84.6), (-12, -81.8), (10, -81.6), (23, -83.6)), GOLD[1], .8)
    for u, v in ((-29, -97), (-15, -103), (-1, -106), (14, -102), (28, -95)): q = N((u, v))[0]; f.orb(q[0], q[1], 2.1, 2.1, GOLD, .2)
    for u, c_ in ((-17, BLUE), (-1, SOFT), (15, BLUE)): q = N((u, -86.4))[0]; f.orb(q[0], q[1], 2.4, 2.2, c_, .12, line=GOLD[0])
    if p['off']: lower()
    arm((14, -41), p['a2'], .06)
    for q in p['shells']: shell(*q)
    if p['soft'] > 0 and gap:                                           # the soft part of him, for once, in the light
        d = np.hypot(X - q1[0], (Y - (q0[1] + q1[1]) / 2)) ; f.glow(np.where(mo & (f.rgb == np.array(SOFT[2], np.uint8)).all(-1) | mo & (f.rgb == np.array(SOFT[3], np.uint8)).all(-1), np.clip(p['soft'] * (1.1 - d / 34), 0, 1), 0), SOFT)
    f.K, f.J, f.at = K, J, at; f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); clack = {14: .16, 15: .02, 16: .20, 17: .0, 18: .13, 19: .0}.get(i, 0.)      # he rocks from boot to boot like the toy he is, and his teeth try the air
    return figure(lean=2.2 * l, sq=1 + .008 * b, open=.03 + .03 * b + clack, head=(-.4 * l, -.5 * b - 1.5 * (clack > .1), .018 * l2), crown=(0, -.6 * b - 1.6 * (i in (15, 17, 19)), .02 * l3), a1=((-15 + .4 * l, -30), (-17 + 1.6 * l2, -20)), a2=((22 + .3 * l, -31), (20 - 1.8 * l2, -18)), f1=(-9, 2.4 * max(0, l - .3)), f2=(9, 2.4 * max(0, -l - .3)), beard=1.3 * l3, eyes={6: .45, 7: .1, 8: .55}.get(i, 1.), look_=.7 if 9 <= i <= 12 else 0., brow=.25 + .3 * (clack > 0))
AT = steps(BASE, None, dict(lean=4, open=.35, head=(1, -1, .05), a1=((-18, -32), (-24, -24)), a2=((25, -33), (28, -21)), beard=-1, brow=.7, crown=(0, -1, .02)), dict(x=2, lean=9, sq=.97, open=.85, head=(2, -3, .11), a1=((-20, -36), (-29, -32)), a2=((28, -38), (36, -29)), f1=(-8, 3), beard=-2.4, brow=1., eyes=1.1, crown=(1, -2, .05)), dict(x=5, lean=15, sq=.95, open=1.35, head=(3, -5, .17), a1=((-19, -41), (-29, -44)), a2=((29, -44), (40, -42)), f1=(-6, 7), beard=-3, eyes=1.2, brow=1.2, crown=(1, -3, .08)),
    dict(x=-26, y=11, lean=-8, sq=1.05, wide=.98, open=1.42, head=(-3, -5, .12), a1=((-8, -48), (2, -56)), a2=((27, -48), (38, -54)), f1=(-40, 8), f2=(-8, 13), beard=4, crown=(3, -8, .16)), dict(x=-52, y=0, lean=-20, sq=.92, wide=1.05, open=0., head=(-6, 3, -.14), a1=((-20, -36), (-31, -30)), a2=((26, -44), (36, -46)), f1=(-66, 0), f2=(-32, 0), beard=-4, eyes=.35, brow=1.6, crown=(-3, 0, -.08), shells=((-40, -74, 3.6, .4), (-58, -20, 3.2, 1.4), (-22, -80, 2.8, 2.2))), dict(lean=-18, sq=.95, open=.10, head=(-5, 2, -.11), beard=2, eyes=.6, crown=(-2, -2, -.04), shells=((-28, -62, 3.6, 1.4), (-66, -4, 3.2, 2.4), (-8, -58, 2.8, 3.4), (-100, -10, 2.6, .6))),
    dict(x=-36, y=5, lean=-6, sq=1.02, wide=1., open=0., head=(-2, 0, -.02), a1=((-16, -32), (-20, -22)), a2=((24, -36), (28, -25)), f1=(-48, 5), f2=(-22, 6), beard=2.4, eyes=.9, brow=.9, crown=(0, -4, .05), shells=((-18, -30, 3.6, 2.4), (-68, -1, 3.2, 3.), (6, -24, 2.8, 4.4), (-104, -1, 2.6, .8))), dict(x=-15, y=2, lean=3, sq=.98, open=.16, head=(0, 0, .03), a1=((-15, -30), (-17, -20)), a2=((23, -32), (22, -19)), f1=(-26, 0), f2=(-1, 3), beard=-1.4, brow=.5, crown=(0, 0, 0.), shells=((-14, -1, 3.6, 3.), (14, -1, 2.8, 5.))), dict(x=-3, y=0, lean=-1, sq=1., open=0., head=(0, 0, 0.), f1=(-13, 2), f2=(7, 0), beard=.6, brow=.3, eyes=1., a2=((22, -31), (20, -18)), shells=()))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i])
    if i == 4:
        z = f.K((-26, -57))[0]; keep = f.lit.copy()
        for sg in (-1, 1): f.glow(np.where(tube([(z[0] + 58, z[1] + 34 * sg), (z[0] + 24, z[1] + 30 * sg), (z[0] - 4, z[1] + (14 if i == 4 else 5) * sg)], (.3, 2.2, 3.), 50)[0], .8 if i == 4 else .55, 0), GOLD)
        f.lit &= keep | ~f.solid
    if i in (5, 6):
        z = f.K((-34, -55))[0]; f.glow(blast(z[0] - 13, z[1], 18 if i == 5 else 11, 1.05 if i == 5 else .45, 5), GOLD); k = i - 5
        for j in range(8): a = j * math.pi / 4 + .3; f.glow(np.where(tube([(z[0] - 13 + (13 + 9 * k) * math.cos(a), z[1] + (13 + 9 * k) * math.sin(a)), (z[0] - 13 + (25 + 6 * k) * math.cos(a), z[1] + (25 + 6 * k) * math.sin(a))], (1.7 - .5 * k, .3), 20)[0] & ~f.solid, .95 - .4 * k, 0), GOLD)
        dust(f, CX - 56, GROUND - 1, 8, 28, .9 - .3 * k, 2)
    return f
CT = steps(BASE, None, dict(sq=.97, wide=1.02, open=.0, head=(0, 1, -.03), eyes=.5, brow=.8, a2=((23, -32), (23, -19)), beard=1), dict(sq=1., open=.4, head=(0, -2, .03), eyes=1., brow=-.2, lean=1, beard=-1, crown=(0, -2, 0.)), dict(open=.32, head=(0, -1, .0), crown=(0, 1, 0.)), dict(sq=1.02, open=.95, head=(1, -5, .05), eyes=1.1, brow=-.6, a1=((-20, -34), (-28, -28)), a2=((27, -34), (32, -23)), soft=.45, crown=(0, -5, .02), beard=-2), dict(sq=1.03, open=1.42, head=(2, -9, .09), eyes=1.25, brow=-1., a1=((-22, -38), (-31, -36)), a2=((29, -39), (38, -34)), soft=.8, crown=(0, -7, .04), beard=0), dict(open=1.36, soft=1.05, head=(2, -8, .08), crown=(0, -1, .02)), dict(open=1.42, soft=1.15, head=(2, -9, .09), crown=(0, 0, 0.), look_=.5), dict(open=1.38, soft=.9, head=(2, -8, .08), look_=0.),
    dict(sq=1., open=.8, soft=.4, head=(1, -4, .04), brow=0., a1=((-17, -32), (-21, -23)), a2=((24, -33), (25, -20)), crown=(0, -2, 0.), beard=2), dict(sq=.98, open=0., soft=0., head=(0, 1, -.02), eyes=.6, brow=.8, crown=(0, -3, 0.), beard=-1), None)
def cast(i):                                                        # he opens, and one sees how soft he is inside
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8: z = f.K((-10, -56))[0]; y = GROUND - 34; k = {4: .5, 5: .9, 6: 1., 7: 1., 8: .7}[i]; sparks(f, [(z[0] - 18 - (j * 9 + i * 7) % 44, y - 20 + (j * 13 + i * 3) % 40, k * (.9 + .4 * (j % 2))) for j in range(9)], SOFT)
    for j in range(5 if 4 <= i <= 8 else 0): a = math.pi + (j - 2) * .34; r0 = 27 + 3 * (j % 2) + 2 * (i % 2); r1 = r0 + (13 if (i + j) % 2 else 8) * k; f.glow(np.where(tube([(z[0] + 8 + r0 * math.cos(a) * 1.25, y + r0 * math.sin(a)), (z[0] + 8 + r1 * math.cos(a) * 1.25, y + r1 * math.sin(a))], (1.7, .4), 20)[0] & ~grow(f.solid), .9 * k, 0), SOFT)
    return f
HT = steps(BASE, dict(x=5, lean=13, sq=.97, open=.75, head=(4, -3, .20), crown=(3, -9, .26), a1=((-21, -40), (-31, -44)), a2=((27, -42), (37, -46)), f1=(-9, 7), beard=-4, eyes=.2, brow=-1.2, shells=((-40, -60, 3., 1.),)), dict(x=10, lean=18, sq=.94, open=1.1, head=(6, -3, .28), crown=(6, -16, .5), f1=(-6, 11), f2=(12, 0), beard=-5, shells=((-54, -52, 3., 2.),)), dict(x=9, lean=6, sq=.96, open=.1, head=(1, 1, .06), crown=(3, -7, .2), a1=((-18, -34), (-24, -28)), a2=((25, -35), (29, -25)), f1=(-2, 2), f2=(18, 0), beard=3, eyes=.7, shells=((-66, -24, 3., 3.),)), dict(x=6, lean=-4, sq=.98, open=.42, head=(-1, 0, -.05), crown=(0, 1, -.05), f1=(-5, 0), f2=(16, 0), beard=2, eyes=1., brow=.6, shells=((-74, -1, 3., 3.1),)), dict(x=3, lean=2, sq=1., open=0., head=(0, 0, .02), crown=(0, -2, .03), a1=((-15, -30), (-17, -20)), a2=((22, -31), (20, -18)), f1=(-8, 2), f2=(13, 0), beard=-1.4, brow=1., shells=((-76, -1, 3., 3.1),)), dict(x=1, lean=-1, open=.14, head=(0, 0, 0.), crown=(0, 0, 0.), f1=(-9, 0), f2=(10, 1), beard=.6, brow=.6, shells=()), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
OFF = dict(x=8, lean=0, sq=1., off=1, f1=(0, 0), f2=(17, 0), open=.6, a1=((-15, -30), (-17, -20)), a2=((22, -31), (20, -18)))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=9, lean=5, sq=.98, open=1.38, head=(1, -5, .08), crown=(2, -9, .14), a1=((-22, -36), (-31, -34)), a2=((29, -38), (38, -34)), f1=(0, 0), f2=(18, 0), beard=1, eyes=1.25, brow=-1.2, shells=((-60, -10, 3., 2.),)), dict(x=8, lean=0, open=1.5, head=(0, -3, .02), lev=(14, -20, .8), crown=(0, -4, .05), shells=()), dict(OFF, jaw=(-6, 32, -.10), head=(0, -2, 0.), lev=(34, -30, 2.2), crown=(0, 0, 0.), beard=1), dict(OFF, jaw=(-20, 37, -.30), head=(0, 9, .05), lev=(50, -10, 3.8), crown=(0, -9, .06), eyes=1.2, beard=0), dict(OFF, jaw=(-27, 38, -.10), head=(3, 11, .30), lev=(58, 24, 5.2), crown=(3, -10, .3), body=(0, 0, -.03), eyes=1.1), dict(OFF, jaw=(-28, 38, -.16), head=(13, 13, .85), lev=(62, 24, 5.0), crown=(10, -16, .7), body=(0, 0, -.06), eyes=.9),
    dict(OFF, jaw=(-28, 38, -.14), head=(24, 24, 1.45), lev=(64, 25, 4.8), crown=(12, -22, .9), body=(0, 0, .03), eyes=.4), dict(OFF, jaw=(-28, 38, -.14), head=(27, 21, 1.36), lev=(64, 25, 4.8), crown=(10, -14, .8), body=(0, 0, -.02), eyes=.7, look_=.6), dict(OFF, jaw=(-28, 38, -.14), head=(27, 24, 1.48), lev=(64, 25, 4.8), crown=(12, -16, .8), body=(0, 0, 0.), eyes=.1))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i == 5: dust(f, CX - 18, GROUND - 1, 7, 22, .9, 2)
    if i in (8, 9): dust(f, CX + 46, GROUND - 1, 8, 24, 1. if i == 8 else .6, 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'mimic', SOFT, WOOD
