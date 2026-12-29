"""Pulpo Escriba: he takes notes of everything you do, in several copies. Nobody has ever asked him to."""
import kit; CANVAS = (292, 160, 172, 138); kit.canvas(*CANVAS)
from kit import *
SKIN = ramp('090a28', '1a2262', '2e49a4', '5580d6', '93bcf2', 'dff0ff'); INKY = ramp('08061a', '16143e', '2c2c70', '565cae'); PAPER = ramp('46322e', '927654', 'd4ba86', 'f4e4b6', 'fffbe6'); PLUME = ramp('4c526e', '9aa4b8', 'dde4e6', 'ffffff'); WINE = ramp('280a16', '641a2c', 'a63a3c', 'd8705a'); TAN = ramp('22100a', '583014', '98621e', 'd4a23e', 'fbe08a'); EYE = ramp('5a2a08', 'c8761a', 'ffc840', 'fff8c8'); GLINT = ramp('1c1658', '4038b4', '7c86f4', 'c0d6ff', 'ffffff')
PALETTE = SKIN + INKY + PAPER + PLUME + WINE + TAN
#  q: the four arms that write, each one (elbow, hand, where the feather points); hold: the hand that has the sheet; sheet: its foot, and how much of it is written; s1, s2: the two arms he sits on; head: how the sack of the head falls; glass: where his spectacles are when they fall
BASE = dict(x=0., lean=0., sq=1., wide=1., sack=(0., 0.), eyes=.85, lid=.3, look=(-.7, .3), brow=.2, jaw=0., hold=((-26., -68.), (-43., -71.)), foot=(-45., -3.), text=.6, blow=0.,
            q=(((-31., -27.), (-37., -43.), -.80), ((-27., -7.), (-38., -17.), -.62), ((45., -38.), (40., -27.), -1.15), ((-9., -80.), (-20., -79.), -1.95)), s1=((0., -17.), (0., -6.), (7., -1.), (16., -3.5)), s2=((21., -24.), (29., -12.), (24., -3.), (33., -2.)), books=0., drop=0., pool=0., glass=None, notes=(), cross=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], 0, p['lean'], p['sq'], p['wide'], 90); P = lambda *L: [at(q) for q in L]; G = lambda *L: [(CX + q[0], min(GROUND + .5, GROUND + q[1])) + tuple(q[2:]) for q in L]
    if p['pool'] > .05: z = p['pool']; f.form(G((-70 * z, .5), (-56 * z, -3.4), (-20 * z, -5.6), (14, -5), (52 * z, -4), (68 * z, .5)), INKY, 3, .0); f.stroke(G((-54 * z, -2), (-34 * z, -3), (-10, -3)), INKY[3], .7)
    # his chair: two books that he has already corrected
    def book(x0, x1, y0, y1, r, tl):
        c = lambda x, y: (x, y + tl * (x - x0)); f.slab(G(c(x0, y0), c(x1, y0), c(x1, y1), c(x0, y1)), PAPER, .52, .16, .1)
        for k in (.3, .5, .7): f.stroke(G(c(x0 + 2, y1 + (y0 - y1) * k), c(x1 - 2, y1 + (y0 - y1) * k)), PAPER[1], .45)
        f.slab(G(c(x0 - 2, y1 - 1.6), c(x1 + 1, y1 - 1.6), c(x1 + 1, y1 + 1), c(x0 - 2, y1 + 1)), r, .72, .2); f.slab(G(c(x0 - 2, y0 - 1.6), c(x1 + 1, y0 - 1.6), c(x1 + 1, y0 + .4), c(x0 - 2, y0 + .4)), r, .42); f.form(G(c(x1 - 2, y1 - 1.6), c(x1 + 3, y1), c(x1 + 4, (y0 + y1) / 2), c(x1 + 3, y0 - 1), c(x1 - 2, y0 + .4)), r, 3, .08); f.stroke(G(c(x1 + .6, y1 + 1.6), c(x1 + 1.4, (y0 + y1) / 2), c(x1 + .6, y0 - 2)), TAN[3], .6)
    book(-23, 30, 0, -9.4, WINE, 0); book(-17, 25, -11, -19.6, TAN, -.03 - .02 * p['books']); f.slab(G((-9, -14), (-5, -14), (-5, -5), (-7, -7.4), (-9, -5)), WINE, .8)
    # the ink
    kx, ky = G((39, 0))[0]
    f.form([(kx - 8, ky + .5), (kx - 9, ky - 7), (kx - 5, ky - 12), (kx - 4, ky - 15), (kx + 4, ky - 15), (kx + 5, ky - 12), (kx + 9, ky - 7), (kx + 8, ky + .5)], INKY, 5, .05); f.slab([(kx - 5.4, ky - 17.4), (kx + 5.4, ky - 17.4), (kx + 5.4, ky - 14.6), (kx - 5.4, ky - 14.6)], TAN, .72, .4); f.stroke([(kx - 6, ky - 9), (kx - 6.4, ky - 3)], PLUME[2], .8); f.slab([(kx - 3.4, ky - 8), (kx + 5, ky - 8), (kx + 5, ky - 3), (kx - 3.4, ky - 3)], PAPER, .8); f.stroke([(kx - 1.6, ky - 5.6), (kx + 3.4, ky - 5.4)], INKY[1], .5)
    def feather(h, a, near=True):                                  # a: where the feather points; the nib is at the other end
        u, v = math.cos(a), math.sin(a); Q = lambda *L: [(h[0] + d * u - e * v, h[1] + d * v + e * u) + tuple(z) for d, e, *z in L]
        m = f.form(Q((2, 0), (7, -3.6), (15, -5), (22, -3.4), (27, 1.6, 1), (22, 3.2), (15, 3.8), (8, 2.6)), PLUME, 3, .10 if near else -.06); f.stroke(Q((-6, 0), (8, 0), (17, -.6), (25, .8)), PLUME[0], .5, m)
        for d in (10, 14.4, 18.8): f.stroke(Q((d, 0), (d + 3, -4.4)), PLUME[1], .45, m); f.stroke(Q((d + 1, 0), (d + 4, 3.2)), PLUME[1], .45, m)
        f.limb(Q((3, 0), (-4, 0), (-8.6, 0)), (1.1, 1., .5), PAPER, -.1, n=12); f.flat(np.hypot(X - Q((-8, 0))[0][0], Y - Q((-8, 0))[0][1]) < 1.1, INKY[1])
    def arm(pts, w, lo=0., n=60, stain=.62, side=1, plume=None, near=True):
        m, v, q, d = tube(pts, w, n); f.part(m, SKIN, v + lo + .10 * (np.sin(q * 40) > .72)); g = m & (q > stain + .05 * np.sin(X * 1.1)); f.ink(g, INKY, v + lo + .1); C = curve(pts, np.linspace(0, 1, 40)); D = np.gradient(C, axis=0)
        for k in range(7, 38, 5):                                  # the suckers, on the side of below
            l = math.hypot(*D[k]) or 1; r = np.interp(k / 40, np.linspace(0, 1, len(w)), w); x, y = C[k][0] - D[k][1] / l * r * .52 * side, C[k][1] + D[k][0] / l * r * .52 * side; f.flat((np.hypot(X - x, Y - y) < max(.7, r * .34)) & m, SKIN[5] if k / 40 < stain else INKY[3])
        if plume is not None:                                      # the tip goes once round the feather
            h = pts[-1]; feather(h, plume, near); u, v_ = math.cos(plume + 1.57), math.sin(plume + 1.57); f.limb([(h[0] - u * 2.6, h[1] - v_ * 2.6), (h[0] + u * 2.6, h[1] + v_ * 2.6)], (1.7, 1.5), INKY, .3, n=8)
    B = p['blow']; q1, q2, q3, q4 = p['q']
    # arms of behind: the one that dips, the one that thinks
    arm([at((10, -34)), at(((q3[0][0] + 12) * .5 + 4, (q3[0][1] - 34) * .5 - 4)), at(q3[0]), at(q3[1])], (5.4, 4.2, 3., 1.8), -.12, side=-1, plume=q3[2], near=False)
    arm([at((4, -50)), at(((q4[0][0] + 18) * .5 + 6, (q4[0][1] - 50) * .5 - 6)), at(q4[0]), at(q4[1])], (5., 4., 2.8, 1.8), -.14, side=1, plume=q4[2], near=False)
    # the sheet, that falls to the floor
    he, hh = p['hold']; tx, ty = at(hh); bx, by = G(p['foot'])[0]; wv = lambda z: 2.2 * math.sin(z * 3.2 + B * 5) + 9 * B * math.sin(z * math.pi)
    if p['drop'] < .5:
        L_ = [(tx - 10 + (bx - tx) * z + wv(z), ty + 2 + (by - ty - 2) * z) for z in np.linspace(0, 1, 12)]; R_ = [(q[0] + 21, q[1] + 1.4 * math.sin(k * .5)) for k, q in enumerate(L_)]; m = poly(L_ + R_[::-1]); f.part(m, PAPER, .78 + .13 * np.sin((Y - ty) * .10 + 1 + B * 3) - .12 * (X - tx) / 12)
        n = 13
        for k in range(n):
            z = (k + 1.2) / (n + 1)
            if z > p['text'] * 1.02: break
            x0 = tx - 7 + (bx - tx) * z + wv(z); y0 = ty + 2 + (by - ty - 2) * z; w_ = 14 - (5 if k % 4 == 3 else 0) - (k * 7 % 3); g = m & (np.abs(Y - y0 - .8 * np.sin(X * 1.7 + k)) < .62) & (X > x0) & (X < x0 + w_) & (np.sin(X * .9 + k * 2.1) > -.72); f.flat(g, INKY[2] if k % 5 else WINE[2])
        c = (bx + 1 + wv(1), by - 1); f.limb([(c[0] - 11.6, c[1] + .4), (c[0] + 11.6, c[1])], (3.4, 3.4), PAPER, -.02, n=16); f.flat(np.hypot(X - c[0] - 11.6, Y - c[1]) < 1.7, PAPER[1]); f.limb([(tx - 12.6, ty + .6), (tx + 13.6, ty + .4)], (2.8, 2.8), PAPER, .04, n=16)
    arm([at((-6, -36)), at(((he[0] - 6) * .5 + 3, (he[1] - 36) * .5)), at(he), (tx + 4, ty - 3), (tx, ty + 3)], (5., 4., 3., 2.2, 1.7), -.03, side=1)
    # head: one soft sack that falls backwards by its own weight
    sx, sy = p['sack']; j = p['jaw']; T = lambda x, y, k: at((x + sx * k, y + sy * k)); W_ = [T(-16, -29, 0), T(-20.4, -40, .1), T(-18.4, -53, .2), T(-10, -62, .35), T(-1, -70, .6), T(11, -82, .85), T(26, -86, 1), T(37, -79, 1), T(37, -65, .9), T(29, -53, .6), T(21, -42, .3), T(18, -28, 0), T(2, -22, 0)]
    m = f.form(W_, SKIN, 14, -.07, .16); n = noise(X * .16 + 3, Y * .16 + 1, 12); f.ink(m & (n > .66) & (Y < at((0, -52))[1]), SKIN, relief(ring(W_), 14) - .27, .5)
    for x, y, r in ((25, -74, 2.6), (31, -68, 1.7), (17, -72, 1.6), (22, -64, 2.)): q = T(x, y, .9); f.flat((np.abs(np.hypot(X - q[0], Y - q[1]) - r) < .55) & m, SKIN[1])
    f.stroke([T(-15, -56, .2), T(-7, -61, .4), T(3, -69, .6), T(14, -79.6, .9)], SKIN[5], .9, m)
    f.stroke([T(12, -52, .4), T(16, -47, .3), T(15, -41, .2)], SKIN[0], .9, m); f.stroke([T(15, -54, .4), T(19.6, -48, .3), T(18, -42, .2)], SKIN[0], .7, m)      # how he breathes
    # face: two eyes that see everything and the spectacles for the rest
    for ex, ey_, r, k in ((-13.6, -47.4, 4.7, -1), (1., -48.4, 5.8, 1)):
        q = at((ex, ey_)); f.orb(q[0], q[1], r + 2.2, r + 1.9, SKIN, .10); E = np.hypot((X - q[0]) / r, (Y - q[1]) / r) < 1
        if p['cross']: f.flat(E, SKIN[1]); [f.stroke([(q[0] - r * .55, q[1] - g * r * .55), (q[0] + r * .55, q[1] + g * r * .55)], PLUME[2], .8) for g in (1, -1)]
        else:
            f.ink(E, PLUME, .95 - .3 * np.clip((X - q[0]) / r, 0, 1), .4); o = p['eyes']; lx, ly = q[0] + p['look'][0] * r * .4, q[1] + p['look'][1] * r * .4; I = (np.hypot(X - lx, Y - ly) < r * .60) & E; f.glow(np.where(I, 1.02 - .42 * np.hypot(X - lx + .6, Y - ly + .6) / r, 0), EYE); f.flat((np.abs(X - lx) < r * .42) & (np.abs(Y - ly) < r * .20) & E, SKIN[0])
            ld = E & (Y < q[1] - r + 2 * r * (p['lid'] + (1 - o) * .8) + k * (X - q[0]) * -.5 * p['brow']); f.ink(ld, SKIN, .62, .4); f.flat(grow(ld) & ~ld & E, SKIN[0]); f.lit &= ~ld
    if p['glass'] is None: gl = [at((-13.6, -47.4)), at((1., -48.4))]; ga = 0.
    else: gx, gy, ga = p['glass']; gl = [(CX + gx - 7.3 * math.cos(ga), GROUND + gy - 7.3 * math.sin(ga)), (CX + gx + 7.3 * math.cos(ga), GROUND + gy + 7.3 * math.sin(ga))]
    for (x, y), r in zip(gl, (5.6, 6.8)): ry_ = r if p['glass'] is None or gy < -4 else 2.; d = np.hypot(X - x, (Y - y) / ry_ * r); f.flat(np.abs(d - r) < .78, TAN[3]); f.flat((np.abs(d - r) < .78) & (Y < y - r * .2) & (X < x), TAN[4])
    f.stroke([(gl[0][0] + 5.2, gl[0][1] - .8), ((gl[0][0] + gl[1][0]) / 2 - .5, (gl[0][1] + gl[1][1]) / 2 - 2.2), (gl[1][0] - 6.4, gl[1][1] - .8)], TAN[3], .8, np.ones((H, W), bool), 14)
    if p['glass'] is None: f.stroke([at((7.8, -49.4)), at((12, -52)), at((15, -52))], TAN[2], .7)
    # the pipe he blows the ink with, and his small mouth
    q = at((-8.6, -37)); f.flat((np.hypot((X - q[0]) / (2.8 + 1.6 * j), (Y - q[1]) / (1. + 3.2 * j)) < 1) & m, SKIN[0]); f.stroke([at((-13.6, -38.4)), at((-8.6, -36.6 + 2 * j)), at((-3, -39))], SKIN[0], .7, m) if j < .2 else None
    # the arms he sits on, and the two that write
    arm([at((12, -30)), *P(*p['s2'])], (7.4, 6.6, 5., 3.2, 1.4), -.05, side=-1, stain=.72); arm([at((5, -27)), *P(*p['s1'])], (7.2, 6.6, 5.2, 3.4, 1.6), .05, side=1, stain=.72)
    arm([at((-6, -25)), at(((q2[0][0] - 8) * .5, (q2[0][1] - 26) * .5 + 3)), at(q2[0]), at(q2[1])], (5.8, 4.6, 3.2, 1.9), .05, side=-1, plume=q2[2]); arm([at((-10, -28)), at(((q1[0][0] - 10) * .5, (q1[0][1] - 28) * .5 + 4)), at(q1[0]), at(q1[1])], (5.6, 4.6, 3.2, 1.9), .08, side=-1, plume=q1[2])
    for x, y, a, z in p['notes']:                                  # loose notes
        c, s = math.cos(a), math.sin(a); Q = lambda *L: [(CX + x + u * c - w * s * z, min(GROUND, GROUND + y + u * s + w * c * z)) for u, w in L]; m = f.slab(Q((-6, -7.4), (6, -7.4), (6, 7.4), (-6, 7.4)), PAPER, .92, .2, .1); [f.stroke(Q((-4, w), (3 - k, w)), INKY[2], .5, m) for k, w in enumerate((-4, -1.2, 1.6, 4.4))]
    low = Y > GROUND + 1; f.solid &= ~low; f.lit &= ~low; f.at = at; f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); w1, w2 = math.sin(tau * 4 * t), math.sin(tau * 3 * t + 1); dip = .5 - .5 * math.cos(tau * 2 * t); th = {13: .3, 14: .7, 15: 1., 16: 1., 17: 1., 18: 1., 19: .7, 20: .3}.get(i, 0)      # he writes, he dips, he thinks it over
    return figure(sq=1 + .012 * b, lean=.8 * l2, sack=(1.4 * l2, -1.2 * b + .8 * l3), q=(((-31, -27 + .5 * w1), (-37 + 2.2 * w1 - .5, -43 + 1.2 * w2), -.80 + .13 * w1), ((-27, -7), (-38 + 2.4 * w2, -17 + .8 * w1), -.62 + .12 * w2), ((45 + l2, -38 - 2 * dip), (40 + .6 * l2, -27 - 4.4 * dip), -1.15 + .08 * dip), ((-9 + l3, -80 - 1.2 * b), (-20 + 1.6 * l3 + 5 * th, -79 - 1.6 * l2 + 2 * th), -1.95 + .16 * l3 + .35 * th * math.sin(tau * 6 * t))),
        hold=((-26 + .4 * l, -68 - .8 * b), (-43 + .4 * l2, -71 - .7 * b)), text=.62 + .02 * w1, lid={7: .6, 8: 1.05, 9: .6}.get(i, .3), look=(-.7, .3) if th < .5 else (-.2, -.7), brow=.2 - .3 * th, blow=.05 * l3, s1=((0, -17 - .4 * b), (0, -6), (7, -1), (16 + l3, -3.5 - .8 * l3)), s2=((21, -24 - .5 * b), (29, -12), (24, -3), (33 + l2, -2)))
FAN = lambda a, r: ((a[0], a[1]), (a[0] + r * math.cos(a[2]), a[1] + r * math.sin(a[2])), a[2])
AT = steps(BASE, None, dict(lean=4, sq=.97, sack=(3, 2), brow=.7, look=(-.8, 0), lid=.35, q=(((-28, -34), (-30, -48), -1.2), ((-28, -14), (-34, -28), -1.0), ((44, -48), (40, -44), -1.1), ((-2, -82), (-9, -84), -1.6)), hold=((-24, -68), (-41, -74)), blow=.1), dict(lean=9, sq=1.0, sack=(6, 3), brow=1., q=(((-34, -46), (-33, -66), -1.4), ((-36, -26), (-46, -46), -1.7), ((46, -58), (48, -72), -1.0), ((14, -92), (12, -103), -1.3)), hold=((-20, -66), (-35, -76)), blow=.2, foot=(-42, -3)), dict(lean=13, sq=1.05, sack=(8, 4), brow=1.2, jaw=.5, lid=.2, q=(((-38, -58), (-34, -80), -1.1), ((-44, -36), (-52, -58), -1.5), ((48, -58), (60, -72), -.5), ((28, -92), (38, -100), -.7)), hold=((-14, -60), (-27, -72)), foot=(-38, -3), blow=.3),
    dict(x=-6, lean=-12, sq=1.06, sack=(16, -2), jaw=.8, q=(((-40, -62), (-60, -72), -2.6), ((-38, -44), (-62, -52), -3.0), ((-10, -78), (-36, -92), -2.3), ((-22, -88), (-50, -98), -2.4)), hold=((6, -76), (18, -88)), foot=(16, -30), blow=1.), dict(x=-12, lean=-22, sq=.94, wide=1.04, sack=(16, -6), jaw=1., brow=1.3, q=(((-46, -44), (-72, -34), .0), ((-40, -24), (-68, -14), -.2), ((-34, -64), (-64, -58), .35), ((-42, -70), (-70, -74), .5)), hold=((14, -72), (26, -84)), foot=(28, -22), blow=.8, s1=((-2, -17), (-4, -6), (4, -1), (13, -3))), dict(q=(((-46, -42), (-70, -30), .1), ((-40, -22), (-66, -9), -.1), ((-34, -62), (-62, -54), .45), ((-42, -68), (-68, -69), .6)), jaw=.5, blow=.4, sack=(8, 0)),
    dict(x=-7, lean=-10, sq=.97, wide=1.02, sack=(-3, 2), jaw=.1, brow=.8, q=(((-38, -36), (-54, -36), -.4), ((-32, -14), (-52, -16), -.4), ((26, -58), (22, -66), -1.0), ((-22, -76), (-40, -80), -.9)), hold=((-10, -72), (-14, -82)), foot=(-8, -8), blow=.5), dict(x=-3, lean=-3, sq=1., wide=1., sack=(-2, 1), brow=.4, q=(((-33, -29), (-44, -42), -.7), ((-28, -9), (-43, -17), -.6), ((42, -42), (38, -36), -1.1), ((-12, -79), (-26, -80), -1.6)), hold=((-24, -69), (-39, -74)), foot=(-38, -4), blow=.2, s1=BASE['s1']), dict(x=-1, lean=-1, sack=(0, 0), q=(((-31, -27), (-39, -42), -.78), ((-27, -7), (-39, -17), -.62), ((45, -39), (40, -29), -1.15), ((-10, -80), (-22, -79), -1.9)), hold=BASE['hold'], foot=(-44, -3), blow=.05, brow=.25, lid=.3))
def slash(a, b, w, bow=0.):                                        # a stroke of the pen, thick in the middle
    L = math.hypot(b[0] - a[0], b[1] - a[1]); u, v = (b[0] - a[0]) / L, (b[1] - a[1]) / L; q = ((X - CX - a[0]) * u + (Y - GROUND - a[1]) * v) / L; d = -(X - CX - a[0]) * v + (Y - GROUND - a[1]) * u - bow * 4 * q * (1 - q); return np.where((q > 0) & (q < 1), np.clip(1.25 - np.abs(d) / (w * np.sin(np.clip(q, 0, 1) * math.pi) ** .6 + .3), 0, 1.1), 0)
CUTS = (((-64, -98), (-110, -76), 3.4, 5), ((-60, -76), (-116, -54), 3.8, 5), ((-62, -50), (-114, -33), 3.6, 5), ((-58, -27), (-108, -14), 3., 4))      # eight, he says; four, in truth
def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i])
    if i == 4: f.glow(np.maximum(slash((-34, -118), (-78, -74), 3, 6), slash((-46, -92), (-84, -52), 2.6, 6)) * .8, GLINT)
    if i in (5, 6):
        k = 1. if i == 5 else .62; hot = np.zeros((H, W))
        for a, b, w, o in CUTS: hot = np.maximum(hot, slash(a, b, w * (1.15 if i == 5 else .7), o) * k)
        f.glow(hot * ((~f.solid) | (X < CX - 84)), GLINT)
        for x, y, r in (((-112, -44, 2.2), (-98, -92, 1.6), (-88, -10, 2.), (-116, -62, 1.4), (-108, -14, 1.6)) if i == 5 else ((-116, -34, 2.), (-104, -88, 1.4), (-90, -3, 2.), (-120, -50, 1.4), (-112, -4, 1.6))): f.orb(CX + x, GROUND + y, r, r * 1.2, INKY, .25)
    return f
CT = steps(BASE, None, dict(sq=.97, sack=(-1, 3), q=(((-28, -30), (-30, -44), -1.0), ((-22, -9), (-30, -20), -.8), ((46, -40), (40, -24), -1.3), ((0, -84), (-7, -86), -1.6)), brow=.6, look=(.6, .4)), dict(sq=.92, wide=1.04, sack=(-2, 6), q=(((-24, -34), (-22, -52), -1.4), ((-20, -12), (-26, -26), -1.2), ((46, -34), (40, -20), -1.35), ((8, -84), (4, -92), -1.3)), lid=.6, jaw=.2, hold=((-24, -64), (-38, -70))), dict(sq=1.08, wide=.97, sack=(4, -4), lid=.1, jaw=1., brow=.9, look=(-.6, 0), q=(((-34, -42), (-36, -62), -1.7), ((-30, -20), (-44, -34), -2.), ((44, -52), (50, -66), -.9), ((14, -92), (18, -102), -1.0)), hold=((-22, -70), (-36, -78)), blow=.4, foot=(-44, -10)),
    dict(sq=1.05, jaw=1.1, notes=((-42, -40, .4, .9), (36, -78, -.5, .8), (-20, -100, .2, .7)), blow=.7, foot=(-50, -20), sack=(2, -2)), dict(sq=1.02, jaw=.8, notes=((-54, -56, .9, .8), (46, -56, .1, .9), (6, -112, -.6, .7), (52, -22, .8, .7))), dict(sq=1.01, jaw=.4, notes=((-60, -76, 1.4, .7), (52, -34, .7, .8), (32, -108, -1., .7), (44, -84, 1.3, .7)), lid=.25), dict(jaw=.2, notes=((-52, -96, 1.8, .7), (56, -14, 1.2, .7), (52, -92, -1.5, .6), (-62, -30, .3, .8))), dict(jaw=0., notes=((-34, -108, 2.2, .6), (58, -4, 1.5, .4), (60, -66, -2., .6), (-60, -10, .1, .5)), blow=.4, foot=(-48, -10)),
    dict(sq=.98, sack=(0, 2), notes=((60, -40, -2.4, .5), (-62, -2, 0, .3)), q=(((-29, -30), (-32, -46), -.9), ((-25, -9), (-35, -20), -.8), ((45, -40), (42, -34), -1.1), ((-4, -84), (-12, -86), -1.7)), hold=((-25, -68), (-41, -73)), blow=.2, foot=(-45, -4), brow=.4), dict(sq=1., sack=(0, 0), notes=(), q=(((-31, -28), (-36, -44), -.8), ((-27, -7), (-37, -18), -.65), ((45, -38), (40, -29), -1.15), ((-8, -81), (-18, -81), -1.9)), hold=BASE['hold'], foot=BASE['foot'], blow=.05, brow=.25, lid=.3, look=(-.7, .3)), None)
FOG = ramp('0e0c2c', '1e1c56', '343284', '5a58b0')
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 3 <= i <= 9:                                                # the cloud: everything goes dark but his spectacles
        k = {3: .35, 4: .75, 5: 1., 6: 1.05, 7: 1., 8: .72, 9: .36}[i]; x, y = f.at((-8.6, -36)); rng = [(math.cos(n * 2.4 + i * .22), math.sin(n * 2.4 + i * .22), .45 + .55 * ((n * 7) % 5) / 4) for n in range(13)]
        lit, light = f.lit.copy(), f.light.copy(); rgb = f.rgb.copy(); face = np.zeros((H, W), bool)
        for e, r in ((at_ := f.at((-13.6, -47.4)), 6.6), (f.at((1., -48.4)), 7.8)): face |= np.hypot(X - e[0], Y - e[1]) < r
        f.smoke([(x + 6 + 46 * k * a * b, min(GROUND - 6, y + 8 + 34 * k * c * b), (8 + 6.5 * b) * min(1, k + .15) * (1.05 if i < 8 else .8), 1.) for a, c, b in rng] + [(x + 6, min(GROUND - 9, y + 17), 15 * min(1, k + .1), .9)] if i > 3 else [(x - 6 - 7 * n, y + 4 + 3 * math.sin(n), 5 + 2.4 * n, 1.) for n in range(4)], FOG, over=True, seed=4)
        if i > 3: g = f.air & face; f.air &= ~face; f.over &= ~face; f.lit |= lit & face; f.light[face] = light[face]
        for n in range(5): a = i * .5 + n * tau / 5; q = (x + 8 + 54 * k * math.cos(a), y + 6 + 34 * k * math.sin(a)); f.glow(np.where((np.abs(X - q[0]) < 2.6 - n % 2) & (np.abs(Y - q[1] - .9 * np.sin(X * 1.6)) < .8), .55 + .4 * k * (n % 2), 0) * (~face), GLINT) if i > 3 else None      # letters that go by
    return f
HT = steps(BASE, dict(x=6, lean=11, sq=.98, sack=(12, 4), eyes=1., lid=.85, brow=-.6, jaw=1., q=(((-20, -48), (-30, -62), -2.2), ((-22, -26), (-38, -36), -2.6), ((48, -52), (56, -62), -.6), ((10, -92), (0, -104), -2.4)), hold=((-18, -74), (-34, -82)), foot=(-36, -14), blow=.6, notes=((-50, -50, .5, .8),)), dict(x=10, lean=16, sack=(17, 7), lid=1.05, jaw=1.1, q=(((-14, -56), (-22, -74), -2.0), ((-18, -34), (-34, -48), -2.4), ((52, -54), (64, -66), -.4), ((18, -94), (8, -108), -2.2)), hold=((-12, -78), (-26, -90)), foot=(-32, -22), blow=.9, notes=((-60, -60, 1., .8), (30, -104, .3, .7))), dict(x=6, lean=7, sack=(4, 5), lid=.2, jaw=.5, brow=-.4, q=(((-24, -40), (-32, -54), -1.4), ((-24, -16), (-38, -26), -1.2), ((48, -46), (50, -48), -.9), ((2, -86), (-8, -94), -2.0)), hold=((-20, -70), (-36, -76)), foot=(-40, -8), blow=.4, notes=((-64, -36, 1.5, .8), (40, -78, .8, .7))), dict(x=2, lean=0, sack=(-3, 2), lid=.35, jaw=.1, brow=1., q=(((-29, -30), (-35, -44), -.9), ((-26, -8), (-38, -18), -.7), ((46, -40), (42, -32), -1.1), ((-6, -80), (-16, -82), -1.8)), hold=BASE['hold'], foot=(-44, -3), blow=-.1, notes=((-66, -12, 1.9, .5), (48, -44, 1.3, .7))), dict(x=1, sack=(-1, 0), jaw=0., brow=.8, notes=((-66, -1, 0, .2), (54, -14, 1.6, .5))), dict(x=0, sack=(0, 0), brow=.4, blow=0., q=BASE['q'], foot=BASE['foot'], notes=()), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=6, lean=8, sq=1.02, sack=(6, 0), eyes=1., lid=0., brow=-.8, jaw=1., look=(0, -.4), q=(((-24, -48), (-40, -58), -2.4), ((-24, -26), (-44, -32), -2.8), ((50, -52), (60, -58), -.4), ((14, -94), (22, -106), -1.2)), hold=((-18, -72), (-34, -80)), foot=(-38, -12), blow=.5, notes=((-62, -40, 1.4, .8), (46, -90, .9, .7))), dict(x=4, lean=2, sq=.95, wide=1.03, sack=(2, 8), lid=.1, jaw=.6, q=(((-30, -34), (-48, -34), -2.6), ((-26, -14), (-46, -12), -3.0), ((50, -38), (62, -32), -.1), ((20, -84), (34, -88), -.6)), hold=((-24, -60), (-40, -62)), blow=.3, foot=(-46, -4), pool=.15, notes=((-68, -20, 1.9, .7), (54, -66, 1.5, .7))), dict(x=3, lean=-3, sq=.84, wide=1.08, sack=(-2, 16), lid=.4, jaw=.4, q=(((-34, -24), (-54, -18), -2.9), ((-26, -8), (-48, -4), -3.1), ((50, -26), (64, -14), .1), ((30, -70), (46, -66), -.2)), hold=((-28, -46), (-44, -42)), pool=.35, glass=(-6, -50, .3), notes=((-72, -4, 2.2, .5), (60, -40, 1.9, .7))),
    dict(x=2, lean=-6, sq=.70, wide=1.14, sack=(-4, 26), lid=.7, jaw=.2, q=(((-36, -16), (-58, -6), -3.1), ((-26, -6), (-50, -3), -3.14), ((48, -16), (64, -4), .1), ((38, -48), (56, -38), .1)), hold=((-30, -30), (-46, -24)), pool=.6, glass=(-14, -36, .8), drop=1., notes=((-76, -1, 0, .2), (64, -16, 2.2, .6), (-50, -30, .6, .8))), dict(x=1, lean=-7, sq=.56, wide=1.2, sack=(-4, 34), cross=1, q=(((-34, -12), (-58, -3), -3.14), ((-26, -5), (-52, -2), -3.14), ((46, -12), (62, -3), .05), ((42, -32), (60, -20), .3)), hold=((-30, -18), (-46, -9)), pool=.85, glass=(-26, -20, 1.6), notes=((-76, -1, 0, .2), (68, -2, 0, .2), (-58, -14, 1.2, .7))), dict(x=0, sq=.48, wide=1.24, sack=(-3, 38), q=(((-34, -11), (-58, -3), -3.14), ((-26, -5), (-52, -2), -3.14), ((46, -11), (62, -3), .05), ((44, -24), (60, -8), .4)), hold=((-30, -14), (-46, -4)), pool=1., glass=(-38, -6, 2.7), notes=((-76, -1, 0, .2), (68, -2, 0, .2), (-62, -2, .2, .3))),
    dict(sq=.45, glass=(-42, -2, 3.14), q=(((-34, -10), (-58, -3), -3.14), ((-26, -5), (-52, -2), -3.14), ((46, -10), (62, -3), .05), ((44, -20), (60, -4), .2)), pool=1.08), dict(pool=1.12), dict(pool=1.15))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'inkdouble', GLINT, INKY
