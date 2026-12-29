"""La Que Corta los Hilos: she sits on the ball where everybody's thread is wound. She has pulled yours out, there is a small heart at the end of it, and she closes one eye to take aim."""
import kit; CANVAS = (360, 210, 214, 188); kit.canvas(*CANVAS)
from kit import *
YARN = ramp('2a0616', '640f28', 'a61f36', 'dc443e', 'ff8c6c', 'ffc8a0'); WOOL = ramp('4c3a48', '96806e', 'd2bc98', 'f2e4c4', 'fffcec'); FACE = ramp('1f1a3c', '4c4676', '7f78a8', 'b3aed0', 'e6e4f4'); GOWN = ramp('07131c', '0f2c38', '1c4e58', '36787a', '70b0a0'); STEEL = ramp('1a2036', '465070', '8894ac', 'ccd8e0', 'ffffff'); GOLD = ramp('4a2210', 'a0601c', 'e0a030', 'ffdc6a', 'fffbd0'); ASH = ramp('241f30', '4a4458', '7c748a', 'b0a8b8')
FATE = ramp('8a2a1a', 'e8701e', 'ffc23c', 'fff0a4', 'ffffff')
PALETTE = YARN + WOOL + FACE + GOWN + STEEL + GOLD + ASH
AXES = ((.15, .55, .82, .62), (.75, -.50, .43, .40), (-.62, .68, .40, .34), (.35, .90, .26, .30), (.93, .22, .30, .24), (-.28, .42, .86, .22))
#  ball: where it is, how far it has rolled, its size; hip, ch: hips and breast; hd: head (x, y, tilt); hr: how the distaff of hair hangs (0 up, 1 fallen); fh, fe: the hand that has you and its elbow; sp, sa, so: the scissors (screw, where they point, how open); ne: elbow of the hand that cuts; hs: how the heart swings; th: how much thread; wink, eye: the closed one and the other
BASE = dict(x=0., y=0., lean=0., sq=1., ball=(4., 0., 31.), hip=(6., -59.), ch=(3., -84.), hd=(-5., -103., -.04), hr=0., hw=0., fh=(-61., -112., 0.), fe=(-36., -86.), sp=(-39., -74.), sa=3.14, so=.36, ne=(24., -62.), hs=0., th=42., wink=0., eye=1., brow=0., tongue=1., jaw=0., hem=0., t=0., pinch=1., heart=1., heap=0., tail=0., grey=1., line=1.)


def yarn(f, o, r, roll, lo=0.):
    """A ball of thread: band wound over band, each one with its strands."""
    m, v, nx, ny = ball(o[0], o[1], r, r); nz = np.sqrt(np.clip(1 - nx * nx - ny * ny, 0, 1)); c, s = math.cos(roll), math.sin(roll); qx, qy = nx * c + ny * s, -nx * s + ny * c; val = v * .92 + .05
    e = nx * .2 + ny * .3; out = val + .12 * np.sin((qx * .3 + qy * .8 + nz * .4) * r * tau / 3.4)
    for ax, ay, az, w in AXES:
        L = math.sqrt(ax * ax + ay * ay + az * az); d = (qx * ax + qy * ay + nz * az) / L; g = np.abs(d) < w * .62; out = np.where(g, val + .02 + .13 * np.sin(d * r * tau / 3.4), out); out = np.where(np.abs(np.abs(d) - w * .62) < .75 / r, val - .34, out)
    f.part(m, YARN, np.clip(out + lo, .02, .98), .35); return m


def scissors(f, o, a, op, s=1.):
    """Embroidery scissors, but hers: two long beaks and two rings of gold."""
    for sd in (1, -1):
        u = a + sd * op; U = lambda l, v: (o[0] + (math.cos(u) * l - math.sin(u) * v * sd) * s, o[1] + (math.sin(u) * l + math.cos(u) * v * sd) * s)
        b = a + math.pi + sd * op * .8; V = lambda l, v: (o[0] + (math.cos(b) * l - math.sin(b) * v * sd) * s, o[1] + (math.sin(b) * l + math.cos(b) * v * sd) * s)
        rg = [V(20 + 6.4 * math.cos(q), 3.4 + 5.2 * math.sin(q)) for q in np.linspace(math.pi, math.pi + tau, 13)]; f.limb([V(-2, 0), V(5, 1.6), V(10, .4), V(14, 3)], (2.4 * s, 2. * s, 1.8 * s, 2.2 * s), GOLD, .04 + .06 * sd, n=24); f.limb(rg, (2. * s, 2.1 * s, 2. * s), GOLD, .06 + .06 * sd, n=40)
        f.slab([U(-3, -.4), U(3, 3.4), U(12, 4.4), U(24, 3.2), U(37, -.2), U(20, -.9)], STEEL, .72 if sd > 0 else .5); f.slab([U(1, -.6), U(20, -1.), U(37, -.3), U(20, 1.), U(4, .8)], STEEL, .97 if sd > 0 else .80, line=STEEL[2])
    d = np.hypot(X - o[0], Y - o[1]); f.flat(d < 3.7 * s, GOLD[1]); f.flat(d < 2.9 * s, GOLD[3]); f.flat(np.hypot(X - o[0] + .3, Y - o[1]) < 1.5 * s, GOLD[0]); f.flat(np.hypot(X - o[0] + .9, Y - o[1] + .9) < .8 * s, GOLD[4])


def heart_at(x, y, s, r=0.):
    u, v = (X - x) * math.cos(r) + (Y - y) * math.sin(r), -(X - x) * math.sin(r) + (Y - y) * math.cos(r); u, v = np.abs(u) / s, v / s; return (np.hypot(u - .54, v + .30) < .58) | (u * .98 + v * .86 < .98) & (v > -.24) & (u < 1.02)


def life(f, x, y, s, r=0., t=0., hot=0., ink=True):
    """Yours: the only thing here that is lit."""
    e = np.hypot(X - x, Y - y); m = heart_at(x, y, s, r); f.glow(np.maximum(hot, np.where((e < s * 1.66) & (e > s * 1.34) & ((np.arctan2(Y - y, X - x) * 10 / tau + t * 2) % 1 < .34), .5, 0) * ~f.solid), FATE); f.flat(grow(m) & ink, INK); f.glow(np.where(m, 1.02 - np.hypot(X - x + s * .3, Y - y + s * .4) * .6 / s, 0), FATE)


def fingers(f, F, L, lo=0.):
    for a, w in L: f.limb([F(q) for q in a], w, FACE, lo, n=20, line=FACE[0])


def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], tall=150); P = lambda *L: [at(q) for q in L]; hm, t = p['hem'], p['t']; w = lambda k, a=1.5: a * math.sin(tau * (t - k))
    bx, roll, rb = p['ball']; roll += p['x'] / rb; O = at((bx, -rb)); hx_, hy_ = p['hip']; cx, cy = p['ch']; hd = p['hd']; hr = p['hr']; T = about((hd[0], hd[1]), hd[2]); Z = 1.32; K = lambda *L: P(*[T((hd[0] + q[0] * Z, hd[1] + q[1] * Z) + tuple(q[2:])) for q in L])
    fh = p['fh']; F0 = about((0, 0), fh[2], (fh[0], fh[1])); sp = at(p['sp']); a = p['sa']
    # --- the end of the thread that nobody has picked up, along the floor
    q = 1 + p['tail']; f.limb([(O[0] + rb * .6, GROUND - 1.4), (O[0] + rb + 10 * q, GROUND - .6), (O[0] + rb + 18 * q, GROUND - 5), (O[0] + rb + 24 * q, GROUND - 2), (O[0] + rb + 34 * q, GROUND - .8), (O[0] + rb + 42 * q, GROUND - 3 + w(.2))], (1.7, 1.6, 1.5, 1.5, 1.4, .7), YARN, .10, lambda q, d: .16 * np.sin(q * 90), n=70)
    # --- the needle through her hair and what hangs from it: the ones already cut
    hw = p['hw']; axis = [(0, -7), (6 + 4 * hr, -18 + 9 * hr), (15 + 9 * hr + hw * .4, -23.6 + 23 * hr), (27 + 1 * hr + hw * .8, -25.4 + 40 * hr), (38 - 10 * hr + hw * 1.2, -22 + 55 * hr)]
    def hair_pt(u, v):                                            # along the distaff (0 the crown, 1 its tip) and across it
        c, d, g = curve(axis, u), curve(axis, min(1, u + .04)), curve(axis, max(0, u - .04)); n = (-(d[1] - g[1]), d[0] - g[0]); L = math.hypot(*n) or 1; return (c[0] + n[0] / L * v, c[1] + n[1] / L * v)
    n0, n1 = K((-13 + 12 * hr, -25 + 10 * hr))[0], K((41 - 14 * hr, -9 + 16 * hr))[0]
    if p['grey'] > 0:
        for j, (u, L) in enumerate(((.985, 20), (.87, 37), (.76, 58))):
            z = (n0[0] + (n1[0] - n0[0]) * u, n0[1] + (n1[1] - n0[1]) * u); e = (z[0] + w(.1 * j, 1.4) + 5 * hm * (.6 + .1 * j), z[1] + L); f.stroke([z, ((z[0] + e[0]) / 2 + w(.1 * j + .15, .8), (z[1] + e[1]) / 2), e], WOOL[1], .55, np.ones((H, W), bool)); m = heart_at(e[0], e[1] + 3, (5.4, 6., 5.)[j], w(.1 * j + .2, .12)); f.part(m, ASH, .62 - .10 * (X - e[0]) / 4 - .08 * (Y - e[1]) / 4); f.stroke([(e[0] - .6, e[1] + .4), (e[0] + .8, e[1] + 2.6), (e[0] - .6, e[1] + 4), (e[0] + .4, e[1] + 6)], ASH[0], .5, m)
    f.limb([n0, n1], (1.5, 1.7), GOLD, .02, n=24); 
    f.orb(n0[0], n0[1], 3.2, 3.2, YARN, .14); f.orb(n1[0], n1[1], 3.2, 3.2, YARN, .06)
    # --- the fan of her collar, stiff, lined with red
    C_ = lambda x_, y_: (cx + x_, cy + y_); fan = [(-8, 0), (-20, -8), (-27, -20), (-24, -30), (-18, -28), (-10, -36), (-2, -34), (8, -38), (16, -33), (24, -32), (29, -22), (25, -9), (14, 0)]; cm = f.form(P(*[C_(*q) for q in fan]), YARN, 5, -.30)
    for q in fan[2:-2]: f.stroke(P(C_(2, -4), C_(q[0] * .95, q[1] * .95)), YARN[0], .8, cm); f.stroke(P(C_(3.4, -4), C_(q[0] * .95 + 1.4, q[1] * .95)), YARN[3], .45, cm)
    f.limb(P(*[C_(*q) for q in fan]), (1.8,) * 13, GOLD, .02, lambda q, d: .16 * np.sin(q * 80), n=90)
    # --- the hair: combed up as a distaff, because she spins it
    us = np.linspace(0, 1, 11); wd = [11, 13.6, 14.6, 14.4, 13.4, 11.8, 9.8, 7.6, 5.4, 5.6, 1.2]; bu = lambda j, sd: 1.3 * math.sin(j * 2.2 + sd * 1.3)
    hm_ = f.form(K(*[hair_pt(u, -b - bu(j, 1)) for j, (u, b) in enumerate(zip(us, wd))], hair_pt(1., 0) + (1,), *[hair_pt(u, b + bu(j, 0)) for j, (u, b) in reversed(list(enumerate(zip(us, wd))))]), WOOL, 12, .02, .12, 6)
    for j, v in enumerate((-.80, -.56, -.30, -.04, .22, .48, .74)): L = [hair_pt(u, v * b + 1.1 * math.sin(u * 8 + v * 9)) for u, b in zip(us[:-1], wd)]; f.stroke(K(*L), WOOL[(1, 2, 1, 2, 1, 1, 0)[j]], (.7, .6, .8, .6, .8, .7, .8)[j], hm_, 60); f.stroke([(x_ - .5, y_ - 1.3) for x_, y_ in K(*L[1:-1])], WOOL[4 if v < .1 else 3], .5, hm_, 60)
    for u, w_ in ((.30, 1.5), (.56, 1.4), (.80, 2.)):              # the ribbons that tie it
        b = float(np.interp(u, us, wd)); f.limb(K(hair_pt(u - .03, -b - .6), hair_pt(u + .035, 0), hair_pt(u - .01, b + .4)), (w_ * .8, w_ * 1.1, w_ * .8), YARN, .02, n=22)
    z = K(hair_pt(.80, -2))[0]
    for sd in (-1, 1): f.form([(z[0], z[1]), (z[0] + sd * 6, z[1] - 5.4), (z[0] + sd * 10, z[1] - 2 + w(.2, .7)), (z[0] + sd * 6, z[1] + 3)], YARN, 2, .10 + .05 * sd)
    f.form([(z[0] - 1, z[1]), (z[0] + 3, z[1] + 1), (z[0] + 6 + w(.2), z[1] + 11), (z[0] + 2 + w(.2), z[1] + 9)], YARN, 2, -.02); f.orb(z[0], z[1], 2.2, 2.2, YARN, .24)
    # --- the arm that has you: a tight sleeve that opens at the wrist
    s0, e, h = at((cx - 9, cy - 1)), at(p['fe']), at(F0((6, 9))); f.limb([s0, ((s0[0] + e[0]) / 2, (s0[1] + e[1]) / 2 + 1.6), e, ((e[0] + h[0]) / 2 + 1, (e[1] + h[1]) / 2 + 1.4), h], (6., 5., 4.4, 3.6, 2.8), GOWN, -.02, lambda q, d: .08 * np.sin(q * 30), n=44)
    u = math.atan2(h[1] - e[1], h[0] - e[0]); g = lambda l, v: (h[0] + math.cos(u) * l - math.sin(u) * v, h[1] + math.sin(u) * l + math.cos(u) * v); dn = (h[0] + 5 + 3 * hm + w(.3, 1.2), h[1] + 20 + w(.3, .8)); f.form([g(-9, 4.4), g(.5, 4.2), g(1, -4.4), g(-3, -6), dn + (1,), g(-14, -7)] if math.cos(u) < 0 else [g(-9, -4.4), g(.5, -4.2), g(1, 4.4), g(-3, 6), dn + (1,), g(-14, 7)], GOWN, 4, .08); f.stroke([g(.6, 4), g(.9, -4.4), dn], GOLD[2], .8)
    PF = p['pinch']; Fh = lambda q: at(F0(q))
    fingers(f, Fh, (([(4, 8), (8 - 1 * PF, 0), (9 - 2 * PF, -9), (7 - 3 * PF, -15)], (1.6, 1.4, .8)), ([(2, 7), (3.4, -2), (3 - PF, -11), (1 - 2 * PF, -18)], (1.7, 1.5, .8))), -.02)
    f.form([Fh(q) for q in ((9, 10), (3, 11), (-1, 6), (.4, 0), (5, -.6), (8.6, 4))], FACE, 3, .06)
    fingers(f, Fh, (([(0, 5), (-6, 1), (-8 + 2 * PF, -4 + 2 * PF), (-4 - 1.4 * (1 - PF), -1 - 8 * (1 - PF))], (1.8, 1.5, .8)), ([(2, 10), (-4, 9.4), (-7, 5), (-4.6 - 3 * (1 - PF), 1.4)], (1.8, 1.5, .9))), .08)
    # --- the ball of all the threads
    bm = yarn(f, O, rb, roll)
    if p['heap'] > 0:                                             # what is wound can be unwound
        z = p['heap']
        for j, (a0, wd_, hg, dr) in enumerate(((-34, 25, 5, 1), (30, 28, 6, -1), (-8, 34, 8, 1), (52, 20, 4, 1), (-56, 18, 4, -1), (12, 24, 10, -1))):
            if j > z * 6: continue
            q = min(1., z * 6 - j); o_ = O[0] + a0 * (.4 + .6 * z); f.limb([(o_ - wd_ * q, GROUND - 1), (o_ - wd_ * .4 * q, GROUND - hg * q - 1), (o_ + wd_ * .3 * q, GROUND - hg * .8 * q - 1), (o_ + wd_ * .8 * q, GROUND - 1.4), (o_ + wd_ * .1 * q, GROUND - .6), (o_ - wd_ * .5 * q, GROUND - 2.4)][::dr], (1.7, 1.8, 1.8, 1.7), YARN, .06 + .05 * (j % 3), lambda q, d: .16 * np.sin(q * 70), n=60)
    # --- the gown: a train that falls behind the ball down to the floor, and the lap
    D = lambda x, y: (x + hm * max(0, (y + 60) / 60) ** 1.3 * 8, y)
    k = rb / 32.; wx = lambda x: bx + (x - 4) * (.5 + .5 * k); ty = lambda y: hy_ + (y + 61) * (-hy_ / 61.)
    tr = f.form(P((hx_ + 2, hy_ - 8), (hx_ + 14, hy_ - 3), D(wx(32), ty(-50)), D(wx(41) + w(.1), ty(-34)), D(wx(47) + w(.2), ty(-18)), D(wx(58) + w(.3), ty(-6)), D(wx(66) + w(.35), -.5) + (1,), D(wx(56), -3), D(wx(50), .5) + (1,), D(wx(43), -3.6), D(wx(36), .5) + (1,), D(wx(32), -12), D(wx(28), ty(-30)), D(wx(18), ty(-46)), (hx_ - 4, hy_ + 6)), GOWN, 9, -.04)
    for A, c in ((((16, -56), (32, -38), (40, -18), (50, -2)), 0), (((20, -58), (37, -38), (46, -18), (60, -3)), 1), (((12, -52), (26, -36), (34, -16), (37, -3)), 1)): L = P(*[D(wx(x_), ty(y_)) for x_, y_ in A]); f.stroke(L, GOWN[c], 1.1, tr); f.stroke([(x_ + 2, y_) for x_, y_ in L], GOWN[3], .6, tr)
    # her foot, that does not reach the floor and does not need to
    ft = P((bx - 24 * k, ty(-47)), (bx - 29 * k + w(.2, .8), ty(-38)), (bx - 31 * k + w(.2, 1.4), ty(-31))); f.limb(ft, (3.4, 2.6, 2.), FACE, .02, n=18); z = ft[-1]; f.form([(z[0] - 3, z[1] - 2.6), (z[0] + 2.6, z[1] - 3), (z[0] + 3.4, z[1] + 2), (z[0] - 1, z[1] + 5), (z[0] - 8, z[1] + 9 + w(.2)), (z[0] - 10, z[1] + 7.4), (z[0] - 5.6, z[1] + 3)], GOLD, 3, .06)
    lap = f.form(P((hx_ - 7, hy_ - 12), (hx_ + 6, hy_ - 12), (hx_ + 13, hy_ - 4), (hx_ + 17, hy_ + 7), (hx_ + 10, hy_ + 20 + w(.1, .8), 1), (hx_ + 5, hy_ + 13), (hx_ - 1, hy_ + 21 + w(.2, .8), 1), (hx_ - 8, hy_ + 13), (hx_ - 14, hy_ + 20 + w(.3, .8), 1), (hx_ - 19, hy_ + 13), (hx_ - 26, hy_ + 18 + w(.4, .8), 1), (hx_ - 29, hy_ + 8), (hx_ - 22, hy_ - 1), (hx_ - 13, hy_ - 5)), GOWN, 8, .05)
    for A in (((-4, -8), (-14, 2), (-20, 12)), ((0, -8), (-6, 4), (-8, 12)), ((3, -8), (3, 4), (5, 13)), ((6, -7), (11, 3), (13, 11))): L = P(*[(hx_ + x_, hy_ + y_) for x_, y_ in A]); f.stroke(L, GOWN[1], 1., lap); f.stroke([(x_ + 1.8, y_ + .4) for x_, y_ in L], GOWN[4], .55, lap)
    hemL = [(17, 7), (10, 20), (5, 13), (-1, 21), (-8, 13), (-14, 20), (-19, 13), (-26, 18), (-29, 8)]; f.stroke(P(*[(hx_ + x_ * .97, hy_ + y_ - 1.8) for x_, y_ in hemL]), GOLD[2], .8, lap, 80)
    # --- bodice, laced with the thread of somebody
    f.form(P((cx - 11, cy - 4), (cx - 4, cy - 7), (cx + 6, cy - 7), (cx + 13, cy - 3), (cx + 11, cy + 6), (hx_ + 6, hy_ - 13), (hx_ + 7, hy_ - 8), (hx_ - 6, hy_ - 8), (hx_ - 5, hy_ - 13), (cx - 9, cy + 6)), GOWN, 7, .10)
    f.form(P((cx - 7, cy - 6), (cx + 4, cy - 6), (cx + 3, cy + 3), (hx_ + .6, hy_ - 10, 1), (cx - 5, cy + 4)), WOOL, 4, -.02)
    for j in range(4): y0 = cy - 3 + j * 4.6; g_ = 4.6 - j * .9; xx = cx - 1.6 + j * .9; f.stroke(P((xx - g_, y0), (xx + g_, y0 + 3)), YARN[2], .55); f.stroke(P((xx + g_, y0), (xx - g_, y0 + 3)), YARN[3], .55)
    f.limb(P((hx_ - 6, hy_ - 10), (hx_, hy_ - 9), (hx_ + 6.6, hy_ - 10.6)), (1.8, 2.1, 1.7), GOLD, .08, n=18)
    # --- collar like a fan, neck, and the face of a doll that has seen everybody born
    nb = K((1, 9))[0]; f.limb([at((cx + 1, cy - 4)), at((cx * .5 + hd[0] * .5 + 1.6, cy * .5 + hd[1] * .5 + 3)), nb], (3.6, 3.1, 3.6), FACE, -.10, n=22); f.limb([(at((cx + 1, cy - 8))[0] - 3.4, at((cx + 1, cy - 8))[1]), (at((cx + 1, cy - 8))[0] + 3.4, at((cx + 1, cy - 8))[1] + .4)], (1.4, 1.4), YARN, .1, n=10)
    j = p['jaw']; f.form(K((8, -8), (12, -2), (10, 6), (6, 9), (3, 2)), WOOL, 4, -.10)
    hh = f.form(K((-9.4, -7), (-4, -12.4), (4, -12.4), (9.6, -7), (9.8, 1), (6, 8), (0, 12.6 + 3 * j), (-4, 12.4 + 3 * j), (-8.4, 7 + j), (-10.4, 1)), FACE, 9, .14)
    f.form(K((-10.6, -5), (-8, -13), (0, -16), (8, -13.6), (12.4, -5), (11.4, 1), (8.6, -4), (4, -8.6), (-1, -10), (-6, -8.4)), WOOL, 4, .08); [f.stroke(K((-8 + j_ * 4.4, -8.4 - (j_ in (1, 2)) * 1.4), (-5.6 + j_ * 4.2, -12), (-1 + j_ * 3.4, -15)), WOOL[1], .55) for j_ in range(5)]
    for x_, y_, r_ in ((-7.2, 3.6, 2.2), (5.2, 4.2, 2.6)): z = K((x_, y_))[0]; f.flat((np.hypot((X - z[0]) / r_, (Y - z[1]) / (r_ * .72)) < 1) & hh & CHECK, YARN[4])
    wk, ey, br = p['wink'], p['eye'], p['brow']
    for ex, rx, ry, o_ in ((-6.2, 3.1, 3.4, wk), (3., 4.1, 4.4, ey)):
        z = K((ex, -1.4))[0]
        if o_ > .16: f.flat((np.hypot((X - z[0]) / (rx + 1), (Y - z[1]) / ((ry + 1) * min(1.1, .3 + o_))) < 1) & hh, FACE[0]); f.eye(z[0], z[1], rx, ry, FATE, o_, 0, FACE[0], look=(-1, .6), cut=hh); m = np.hypot(X - z[0] + 1, Y - z[1] - .4) < 1.25 * min(1, o_); f.light[m & f.lit] = FACE[0]; f.stroke(K((ex - rx - 1.4, -2.6), (ex, -1.8 - ry * o_ - 1), (ex + rx + 1.8, -3.4)), FACE[0], .8)
        else: f.stroke(K((ex - rx - .6, -1.8), (ex, .4), (ex + rx + .6, -2)), FACE[0], .95); [f.stroke(K((ex + q_ * rx, .2 - abs(q_)), (ex + q_ * rx * 1.5, 2.6 - abs(q_))), FACE[0], .45) for q_ in (-.8, 0, .8)]
        for q_ in (.6, 1.) if o_ > .16 else (): f.stroke(K((ex + rx * q_, -3.4 - ry * (1 - q_) * .8), (ex + rx * q_ + 2.4, -6 - ry * (1 - q_) * .8)), FACE[0], .45)
    f.stroke(K((-9.4, -5.4 + 2.4 * br), (-6, -7.2 + 1.4 * br), (-3.6, -6.2 + 3 * br)), WOOL[0], .75); f.stroke(K((-.4, -7 + 3 * br), (3.4, -8.8 - br), (8, -7 - 1.4 * br)), WOOL[0], .75)
    f.form(K((-3.4, -3), (-1.4, -3), (-1.4, 3), (-4.4, 4.4), (-5.4, 3.2)), FACE, 2, .26); f.stroke(K((-4.8, 4.6), (-2.2, 4)), FACE[1], .6)
    if j > .15: f.flat(ring(K((-6, 7), (-2, 6.4), (2.4, 7), (1.4, 9 + 3 * j), (-2, 10 + 4 * j), (-5, 9 + 3 * j))) & hh, FACE[0]); f.stroke(K((-6, 7), (-2, 6), (2.6, 7)), YARN[2], .8)
    else:
        f.form(K((-5.2, 7.4), (-3.4, 6.5), (-2.2, 7), (-1, 6.5), (1, 7.2), (-1, 9), (-3.4, 9.1)), YARN, 2, -.06); f.stroke(K((-5.4, 7.6), (-2, 7.8), (1.6, 7), (4, 5.4)), YARN[0], .5)
        if p['tongue'] > .3: z = K((1.6, 8.8))[0]; f.orb(z[0], z[1], 1.9, 2.3, YARN, .36)
    f.stroke(K((7.8, 2), (5.6, 5), (6.2, 8)), GOLD[2], .6, hh); f.stroke(K((-1, -10), (.6, -7.6), (-.6, -5.6)), GOLD[2], .55, hh); z = K((9.6, 4.6))[0]; f.stroke([z, (z[0] + .3, z[1] + 5 + w(.2, .5))], GOLD[1], .6, np.ones((H, W), bool)); f.orb(z[0] + .4, z[1] + 6.6, 1.9, 2.2, GOLD, .14)
    # --- the thread: spun out of her hair, through her fingers, and down to the heart
    pin = Fh((-4, -.6)); src = K(hair_pt(.30, -14))[0]; hot = np.zeros((H, W)); any_ = np.ones((H, W), bool)
    if p['line'] > 0: mid = ((src[0] + pin[0]) / 2, max(src[1], pin[1]) + 3 + w(.1, .8)); f.stroke([src, mid, pin], WOOL[3], .6, any_, 50)
    end = (pin[0] + math.sin(p['hs']) * p['th'], pin[1] + math.cos(p['hs']) * p['th'])
    # --- the arm that cuts, with its great sleeve
    hnd = (sp[0] + math.cos(a + math.pi) * 21, sp[1] + math.sin(a + math.pi) * 21); s1, e1 = at((cx + 11, cy)), at(p['ne']); u = math.atan2(hnd[1] - e1[1], hnd[0] - e1[0]); wr = (hnd[0] - math.cos(u) * 5, hnd[1] - math.sin(u) * 5)
    hang = (e1[0] * .55 + wr[0] * .45 + 3 + 6 * hm + w(.3, 1.4), max(e1[1], wr[1]) + 25 + w(.3)); n = (math.sin(u), -math.cos(u)); n = n if n[1] < 0 else (-n[0], -n[1])
    f.form([(wr[0] - n[0] * 3, wr[1] - n[1] * 3), (wr[0] + 1, wr[1] + 7), (hang[0] - 6, hang[1] - 4), hang + (1,), (hang[0] + 7, hang[1] - 9), (e1[0] + 4, e1[1] + 5), e1], YARN, 5, -.16)                        # the lining
    f.form([(s1[0] - 5, s1[1] - 5), (s1[0] + 3, s1[1] - 5), ((s1[0] + e1[0]) / 2 + 6.4, (s1[1] + e1[1]) / 2 - 1), (e1[0] + 6.6, e1[1] + 1), (hang[0] + 9, hang[1] - 8), (hang[0] + 1, hang[1] + .5, 1), (hang[0] + 1.6, hang[1] - 12), (e1[0] * .4 + wr[0] * .6, e1[1] * .4 + wr[1] * .6 + 5), (wr[0] - n[0] * 3.6, wr[1] - n[1] * 3.6), (wr[0] + n[0] * 3.6, wr[1] + n[1] * 3.6), (e1[0] * .5 + wr[0] * .5 + n[0] * 4.6, e1[1] * .5 + wr[1] * .5 + n[1] * 4.6), (e1[0] - 5 + 2 * n[0], e1[1] - 4), ((s1[0] + e1[0]) / 2 - 5, (s1[1] + e1[1]) / 2)], GOWN, 6, .10)
    f.stroke([(wr[0] + n[0] * 3.4, wr[1] + n[1] * 3.4), (wr[0] - n[0] * 3.4, wr[1] - n[1] * 3.4), (e1[0] * .4 + wr[0] * .6, e1[1] * .4 + wr[1] * .6 + 5.4), (hang[0] + 1.4, hang[1] - 11), (hang[0] + 1, hang[1] - 1)], GOLD[2], .8); f.stroke([(s1[0] + 1, s1[1] + 1), ((s1[0] + e1[0]) / 2 + 3, (s1[1] + e1[1]) / 2), (e1[0] + 2, e1[1] + 2)], GOWN[4], .7); f.stroke([(s1[0] - 2, s1[1] + 3), ((s1[0] + e1[0]) / 2 - 1, (s1[1] + e1[1]) / 2 + 2), (e1[0] - 2, e1[1])], GOWN[1], .8)
    G = lambda l, v: (hnd[0] + math.cos(a) * l - math.sin(a) * v, hnd[1] + math.sin(a) * l + math.cos(a) * v); f.form([G(-6, 4), G(-7, -3), G(-2, -5.6), G(3, -4), G(3.4, 3), G(-1, 5.6)], FACE, 3, .02)
    scissors(f, sp, a, p['so'])
    op = p['so']
    for sd, vs in ((1, (6.4, 9.6)), (-1, (-6.8,))):               # the fingers go in through the rings
        for v in vs: v = v * (.55 + op * 1.25); f.limb([G(-4, v * .7), G(2, v), G(5.4, v * .82)], (1.7, 1.7, 1.1), FACE, .14, n=16, line=FACE[0])
    if p['heart'] > 0:
        d = tube([pin, ((pin[0] + end[0]) / 2 - 2 * p['hs'], (pin[1] + end[1]) / 2), end], (1., 1.), 40)[3]; hot = np.where(d < 1., 1.05 - d * .3, 0); hp = p['heart']; b = 1 + .07 * math.sin(tau * 2 * t)
        life(f, end[0], end[1] + 5.4, 7. * hp * b, -p['hs'] * .6, t, hot)
    f.p = p; f.pin, f.end, f.sp_, f.O = pin, end, sp, O; return f


def idle(i):
    t, b, l, l2, l3 = sway(i); sn = {13: .52, 14: .08, 15: .50, 16: .06, 17: .30}.get(i, .36 + .03 * l); j = {14: .16, 15: -.12, 16: .20, 17: -.14, 18: .08}.get(i, 0.)          # twice she cuts the air, to hear it; the heart jumps
    return figure(t=t, x=2.6 * l, lean=-2.2 * l2, hip=(6, -59 - .8 * b), ch=(3 - .5 * l2, -84 - 1.7 * b), hd=(-5 - .8 * l2, -103 - 2. * b, -.04 - .04 * l3 - (.05 if 13 <= i <= 17 else 0)), hw=1.2 * l3, fh=(-61 - .6 * l2, -112 - 1.6 * l, .05 * l3), fe=(-36, -86 - 1.4 * l), sp=(-39 + .5 * l2, -74 - 1.2 * l2), sa=3.14 + .03 * l3, so=sn, ne=(24, -62 - 1. * l2), hs=.10 * l3 + j, hem=.4 * l3, eye={5: .5, 6: .10, 7: .55}.get(i, 1.), brow=.25 if 13 <= i <= 17 else 0.)


AT = steps(BASE, None,
    dict(x=4, lean=3, hd=(-4, -103, .04), sp=(-30, -76), so=.18, ne=(28, -62), hs=.12, wink=.3, hem=-.3, fh=(-60, -115, .05), t=.08),
    dict(x=10, lean=8, ch=(5, -83), hd=(-1, -102, .10), sp=(-18, -68), sa=3.05, so=.46, ne=(34, -57), hs=.34, wink=.8, eye=1.1, brow=.6, hem=-.8, hw=-1.5, fh=(-52, -124, .15), fe=(-32, -92), t=.16),
    dict(x=15, lean=11, sq=.96, ch=(6, -81), hd=(1, -100, .15), sp=(-10, -58), sa=3.0, so=.74, ne=(38, -50), hs=.48, wink=1., jaw=.3, tongue=0., brow=1., hem=-1.2, hw=-2.4, fh=(-47, -128, .2), t=.22),
    dict(x=-18, lean=-15, sq=1., ball=(2, 0, 31), ch=(-3, -84), hd=(-16, -102, -.16), sp=(-74, -72), sa=3.10, so=.66, ne=(-16, -78), hs=-.9, hem=1.4, hw=5., jaw=.8, eye=1.15, fh=(-40, -138, .5), fe=(-32, -104), t=.30),
    dict(x=-34, lean=-20, ball=(0, 0, 31), ch=(-7, -80), hd=(-21, -97, -.22), sp=(-80, -62), sa=3.02, so=.015, ne=(-20, -70), hs=-1.1, hem=2., hw=6., jaw=1., fh=(-30, -138, .7), fe=(-30, -106), t=.36),
    dict(x=-33, lean=-18, so=.04, hs=-.5, hem=1.3, hw=3., jaw=.7, t=.44),
    dict(x=-20, lean=-8, ball=(3, 0, 31), ch=(-1, -83), hd=(-11, -102, -.1), sp=(-60, -72), sa=3.12, so=.16, ne=(4, -68), hs=.5, hem=-.4, hw=0., jaw=.2, wink=.6, eye=1., brow=.3, fh=(-52, -122, .2), fe=(-34, -94), t=.58),
    dict(x=-8, lean=0, ball=(4, 0, 31), ch=(3, -85), hd=(-5, -104, -.02), sp=(-42, -75), sa=3.14, so=.30, ne=(20, -63), hs=-.3, hem=-.5, hw=-1., jaw=0., tongue=1., wink=.2, brow=0., fh=(-61, -114, 0.), fe=(-36, -87), t=.76),
    dict(x=-2, sp=(-39, -74), so=.36, ne=(24, -62), hs=.12, hem=-.1, hw=0., wink=0., fh=(-61, -112, 0.), fe=(-36, -86), t=.9))


def snap(f, o, a, L, k, s=1.):
    """A cut: one white line, and a star where the blades met."""
    c, q = math.cos(a), math.sin(a); u, v = (X - o[0]) * c + (Y - o[1]) * q, -(X - o[0]) * q + (Y - o[1]) * c; h = np.clip(1.15 - np.abs(v) / (np.clip(1 - np.abs(u) / L, 0, 1) ** .7 * 3.4 * s * k + .01), 0, 1.1) * (np.abs(u) < L); st = np.clip(1 - np.abs(u) / (13 * s) - np.abs(v) / (34 * s * k), 0, 1) * 1.5; st = np.maximum(st, np.clip(1 - np.abs(u + v) / (26 * s * k) - np.abs(u - v) / (7 * s), 0, 1) * 1.2); st = np.maximum(st, np.clip(1 - np.abs(u - v) / (26 * s * k) - np.abs(u + v) / (7 * s), 0, 1) * 1.2); f.glow(np.clip(np.maximum(h, st), 0, 1.1) * min(1, .55 + k * .5), FATE)


def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i]); o = f.sp_; a = f.p['sa']
    if i in (5, 6):
        q = i - 5; e = (o[0] + math.cos(a) * 41, o[1] + math.sin(a) * 41); snap(f, e, a + math.pi / 2 - .25, (58, 74)[q], (1., .35)[q], 1.)
        sparks(f, [(e[0] - 3 + math.cos(j * 2.4) * (17 + 13 * q + 3 * (j % 3)), e[1] + math.sin(j * 2.4) * (15 + 12 * q) + 5 * q, 1.2 - .3 * q) for j in range(12)], FATE)
    return f


def shears(f, o, a, op, L, k):
    """The other scissors, the real ones: they are made of light and as wide as a life."""
    hot = np.zeros((H, W))
    for sd in (1, -1):
        u = a + sd * op; c, s = math.cos(u), math.sin(u); p, q = (X - o[0]) * c + (Y - o[1]) * s, (-(X - o[0]) * s + (Y - o[1]) * c) * sd; z = np.clip(p / L, 0, 1); w = 15 * np.sin(np.clip(z * 1.02 + .10, 0, 1) * math.pi) ** .7 * (1 - z) ** .35 + .2; m = (p > -6) & (p < L) & (q > -1.2) & (q < w); hot = np.maximum(hot, np.where(m, np.maximum(np.clip(1.15 - np.abs(q) * .30, 0, 1), np.maximum(np.clip(.95 - (w - q) * .45, 0, 1), .26 + .16 * (np.sin(p * .22 + q * .5) > .3))) * k, 0))
        b = a + math.pi + sd * op * .8; r0 = (o[0] + math.cos(b) * 58 - math.sin(b) * sd * 9, o[1] + math.sin(b) * 58 + math.cos(b) * sd * 9); g = np.abs(np.hypot((X - r0[0]) / 1.25, Y - r0[1]) - 17); hot = np.maximum(hot, np.where(g < 2.4, (1 - g * .22) * k * .8, 0)); p, q = (X - o[0]) * math.cos(b) + (Y - o[1]) * math.sin(b), -(X - o[0]) * math.sin(b) + (Y - o[1]) * math.cos(b); hot = np.maximum(hot, np.where((p > 0) & (p < 42) & (np.abs(q) < 2.6), (.95 - np.abs(q) * .2) * k * .8, 0))
    d = np.hypot(X - o[0], Y - o[1]); hot = np.maximum(hot, np.where(d < 6, 1.1 * k, 0)); f.glow(hot * ~f.solid, FATE)


HV = steps(BASE, None,
    dict(hd=(-6, -104, -.10), fh=(-50, -112, .1), fe=(-30, -88), th=30., wink=.7, brow=.4, so=.2, hs=.1, x=1, t=.06),
    dict(x=6, lean=5, hd=(-3, -104, .02), fh=(-46, -118, .15), th=26., sp=(-30, -84), so=.12, ne=(32, -66), wink=1., brow=.8, tongue=0., hem=-.5, t=.12),
    dict(x=10, lean=7, hip=(6, -63), ch=(4, -90), hd=(-2, -110, .10), sp=(18, -136), sa=4.0, so=.16, ne=(40, -104), fh=(-46, -112, .1), fe=(-28, -92), hem=-.8, hw=-1.5, jaw=.3, t=.18),
    dict(x=11, hip=(6, -66), ch=(4, -94), hd=(-2, -115, .14), sp=(12, -143), sa=3.9, so=.55, ne=(42, -114), fh=(-50, -112, .0), jaw=.6, eye=1.15, brow=1., hem=.4, t=.24),
    dict(so=.86, sp=(11, -143), hem=.9, hw=1., jaw=.8, t=.30), dict(so=.95, sp=(12, -144), hem=.5, hw=2., jaw=.9, t=.36),
    dict(x=-4, lean=-8, ch=(0, -88), hd=(-9, -108, -.06), sp=(-46, -132), sa=3.5, so=.70, ne=(10, -112), fh=(-34, -120, .4), fe=(-28, -96), hs=-.6, hem=1.4, hw=5., jaw=1., t=.42),
    dict(x=-26, lean=-20, sq=.96, hip=(4, -58), ch=(-7, -80), hd=(-21, -97, -.24), sp=(-76, -56), sa=2.94, so=.01, ne=(-20, -66), fh=(-42, -140, .6), fe=(-30, -108), hs=-1.25, hem=2.4, hw=7., jaw=1.1, t=.48),
    dict(x=-27, lean=-19, hem=1.6, hw=4., hs=-.9, t=.54), dict(lean=-17, hem=.9, hw=2., hs=-.4, jaw=.8, t=.60),
    dict(x=-25, lean=-14, sq=.98, hip=(5, -58), hd=(-18, -99, -.18), sp=(-70, -62), sa=3.02, so=.08, ne=(-12, -66), hs=.1, hem=.2, hw=0., jaw=.4, fh=(-48, -132, .4), t=.66),
    dict(x=-19, lean=-7, sq=1., hip=(6, -59), ch=(-1, -83), hd=(-11, -102, -.1), sp=(-58, -70), sa=3.12, so=.18, ne=(6, -66), hs=-.4, hem=-.5, hw=-1.5, jaw=.1, wink=.6, eye=1., brow=.3, fh=(-50, -122, .2), fe=(-34, -94), th=32., t=.74),
    dict(x=-11, lean=-1, ch=(2, -85), hd=(-6, -104, -.03), sp=(-44, -74), sa=3.14, so=.28, ne=(18, -63), hs=.3, hem=-.6, jaw=0., wink=.3, brow=0., tongue=1., fh=(-59, -115, .05), fe=(-36, -88), th=39., t=.82),
    dict(x=-5, lean=1, ch=(3, -84), hd=(-5, -103, -.04), sp=(-40, -74), so=.34, ne=(23, -62), hs=-.15, hem=-.2, hw=0., wink=0., fh=(-61, -112, 0.), fe=(-36, -86), th=42., t=.9), dict(x=-1, lean=0, hs=.05, hem=0., t=.96))


def heavy(i):
    if i == 0: return idle(0)
    f = figure(**HV[i]); o = (CX - 62, GROUND - 58)
    if 4 <= i <= 7: k = i - 4; shears(f, o, math.pi, (.30, .52, .60, .34)[k], 142, (.42, .72, .95, 1.05)[k])
    if 8 <= i <= 10:
        k = i - 8; e = (CX - 119, GROUND - 58)
        if k == 0: shears(f, o, math.pi, .03, 142, .9)
        snap(f, e, .02, (89, 89, 82)[k], (1.6, .8, .34)[k], (2., 1.7, 1.3)[k])
        for j in range(16): z = (CX - 206 + j * 9.4, GROUND - 58 + (1 if j % 2 else -1) * (5 + (13 + 3 * (j % 4)) * k ** 1.2) + 5 * k * k); f.glow(np.where(tube([z, (z[0] + 3, z[1] + 4), (z[0] + 1, z[1] + 9)], (.9, .8), 10)[0] & ~f.solid, .95 - .25 * k, 0), FATE)          # everything that was one thread is now two
        if k: dust(f, CX - 118, GROUND + 1, 12, 46 + 11 * k, .9 - .3 * k, 4, None, .16)
    return f


CT = steps(BASE, None,
    dict(x=2, hd=(-5, -103, .03), sp=(-34, -76), so=.12, wink=.5, hs=.1, t=.08),
    dict(x=4, lean=3, hd=(-4, -102, .06), sp=(-28, -76), so=.05, ne=(27, -62), fh=(-46, -112, .2), fe=(-32, -84), th=34., wink=1., hs=.25, t=.16),
    dict(x=5, lean=4, ch=(3, -82), hd=(-3, -100, .08), sp=(-27, -58), sa=2.6, so=.03, ne=(30, -52), fh=(-34, -104, .5), fe=(-31, -78), th=24., tongue=0., hs=.2, hem=.4, t=.24),
    dict(x=4, lean=2, hd=(-4, -101, .02), fh=(-33, -112, .4), fe=(-32, -84), th=22., sa=2.5, hs=.05, hem=.8, eye=1.1, t=.32), dict(fh=(-33, -116, .3), hem=1., t=.40), dict(fh=(-32, -114, .35), hem=.6, hs=-.05, t=.48), dict(fh=(-33, -116, .3), hem=.9, hs=.05, t=.56),
    dict(fh=(-36, -113, .2), th=28., hem=.4, t=.64), dict(x=3, lean=1, fh=(-46, -112, .1), fe=(-34, -85), th=34., sp=(-30, -73), sa=2.9, so=.1, ne=(27, -61), eye=1., wink=.6, hem=-.3, t=.74),
    dict(x=1, lean=0, ch=(3, -84), hd=(-5, -103, -.02), fh=(-57, -112, 0.), fe=(-36, -86), th=40., sp=(-37, -74), sa=3.1, so=.26, ne=(24, -62), wink=.2, tongue=1., hs=-.1, hem=-.2, t=.88), None)


def cocoon(f, o, rx, ry, n, k, t, power):
    """The thread goes round and round her: what passes behind and what passes in front."""
    v = (Y - o[1]) / ry; q = np.sqrt(np.clip(1 - v * v, 1e-4, 1)); u = (X - o[0]) / rx / q; m = (np.abs(v) < 1) & (np.abs(u) < 1) & (v > 1 - 2.04 * k); a = np.arcsin(np.clip(u, -1, 1)) / math.pi; h = at_head(f); face = np.hypot((X - h[0]) / 17, (Y - h[1]) / 19) > 1
    for sl, nn, back, hh_ in ((.9, n, True, .40), (-1.6, n * .8, True, .30), (1.7, n * .7, False, .62), (-.9, n, False, 1.)):
        g = v * nn / 2 + a * sl + t * (2 if sl > 0 else -2); d = np.abs((g % 1) - .5) * 2 * ry / nn; f.glow(np.where(m & (d < (1.5 if hh_ == 1. else 1.)) & (~f.solid if back else face), (hh_ + .1 - .4 * hh_ * np.abs(u) ** 3) * power, 0), FATE)
    e = (np.abs(np.abs(u) - 1) * rx * q < 1.6) & (np.abs(v) < 1) & (v > 1 - 2.04 * k); f.glow(np.where(e & ~f.solid, .7 * power, 0), FATE)


def at_head(f): p = f.p; return bend(p['x'], p['y'], p['lean'], p['sq'], tall=150)((p['hd'][0] - 1, p['hd'][1] + 1))


def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 3 <= i <= 9:
        k = (.35, .75, 1., 1., 1., 1., 1.)[i - 3]; pw = (1., 1., 1.1, 1.1, 1.05, .7, .35)[i - 3]; o = (CX + 2 + CT[i]['x'], GROUND - 78); cocoon(f, o, 62, 80, 11, k, i * .09, pw)
        if i < 9: sparks(f, [(o[0] + 62 * math.cos(j * 2.4 + i * .5), o[1] + 74 * math.sin(j * 1.9 + i * .3), .9 + .3 * (j % 2)) for j in range(9)], FATE)
    return f


HT = steps(BASE, dict(x=10, lean=11, ch=(5, -84), hd=(3, -103, .30), sp=(-50, -74), sa=3.7, so=.7, ne=(8, -66), fh=(-50, -130, .4), fe=(-34, -98), hs=-.9, wink=.12, eye=.12, brow=-1., jaw=.9, tongue=0., hem=-1.2, hw=-4., t=.1), dict(x=18, lean=16, hd=(6, -101, .42), sp=(-46, -78), sa=3.95, so=.85, ne=(10, -66), fh=(-46, -134, .5), hs=-1.2, hem=-1.8, hw=-6., t=.18),
    dict(x=18, lean=8, hd=(0, -102, .16), sp=(-42, -76), sa=3.4, so=.5, ne=(18, -64), fh=(-54, -122, .2), fe=(-36, -92), hs=.5, wink=1., eye=1.2, jaw=.6, hem=.4, hw=2., t=.3), dict(x=12, lean=0, hd=(-7, -103, -.08), sp=(-39, -76), sa=3.2, so=.3, ne=(24, -63), fh=(-60, -114, .05), fe=(-36, -87), hs=-.4, brow=1., eye=1.1, jaw=.3, hem=.9, hw=2.5, t=.45),
    dict(x=7, lean=-2, jaw=0., wink=.6, hs=.25, brow=.8, hem=.3, hw=0., t=.65), dict(x=3, lean=0, hd=(-5, -103, -.04), sp=(-39, -74), sa=3.14, so=.36, tongue=1., wink=.2, brow=.3, eye=1., fh=(-61, -112, 0.), fe=(-36, -86), ne=(24, -62), hs=-.1, hem=0., t=.85), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])


DT = steps(BASE, dict(HT[0]), dict(HT[1]),
    dict(x=14, lean=4, hd=(-4, -103, .02), sp=(-43, -80), sa=3.14, so=.5, ne=(22, -66), fh=(-60, -114, .1), fe=(-36, -88), hs=.1, wink=1., eye=1.15, brow=-1., jaw=.5, hem=.3, hw=1., t=.28),
    dict(x=12, lean=0, so=.02, sp=(-45, -80), heart=0., line=0., jaw=1., eye=1.25, brow=-1.2, hd=(-5, -104, -.04), pinch=0., t=.34),
    dict(x=10, lean=-1, ball=(4, .5, 28), hip=(6, -53), ch=(3, -78), hd=(-6, -98, -.10), sp=(-44, -72), sa=2.9, so=.06, fh=(-60, -106, .0), fe=(-36, -80), heap=.15, tail=.3, jaw=.7, eye=1.1, hem=.6, t=.42),
    dict(ball=(4, 1.4, 23), hip=(6, -43), ch=(3, -67), hd=(-7, -87, -.14), hr=.15, sp=(-43, -60), sa=2.7, ne=(22, -52), fh=(-57, -88, -.2), fe=(-34, -66), heap=.4, tail=.5, jaw=.4, eye=.9, hem=-.4, t=.50),
    dict(ball=(4, 2.6, 17.5), hip=(6, -32), ch=(2, -55), hd=(-9, -75, -.20), hr=.35, sp=(-43, -47), sa=2.3, ne=(20, -40), fh=(-52, -66, -.5), fe=(-31, -50), heap=.65, tail=.7, jaw=.15, eye=.7, wink=.6, hem=.4, t=.58),
    dict(ball=(4, 4., 12), hip=(6, -22), ch=(1, -44), hd=(-11, -63, -.28), hr=.55, sp=(-44, -40), sa=1.9, ne=(17, -30), fh=(-47, -42, -.9), fe=(-29, -36), heap=.85, tail=.9, jaw=0., eye=.5, wink=.3, t=.66),
    dict(ball=(4, 5., 8), hip=(5, -15), ch=(0, -36), hd=(-12, -54, -.36), hr=.75, sp=(-46, -37), sa=1.66, ne=(12, -24), fh=(-42, -22, -1.3), fe=(-26, -26), heap=1., tail=1.1, eye=.3, wink=.1, hem=-.3, brow=-.6, t=.74),
    dict(ball=(4, 5.4, 6.5), hip=(5, -12), ch=(-1, -32), hd=(-14, -49, -.44), hr=.9, sp=(-46, -36.4), sa=1.62, fh=(-40, -15, -1.5), fe=(-25, -21), eye=.1, wink=0., hem=0., t=.82),
    dict(hd=(-15, -47, -.50), hr=1., t=.9), dict(t=.98), dict(t=1.06))


def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i == 3: snap(f, (f.sp_[0] - 20, f.sp_[1]), 0., 46, 1., .9)
    if 3 <= i <= 14:                                               # she cut without looking. It goes home
        k = i - 3; life(f, CX - 48 - 11 * k - .2 * k * k, GROUND - 76 - 9 * k * (1.3 - .05 * k) + 4 * math.sin(k * 1.1), 7. * max(.35, 1 - .05 * k), .2 * math.sin(k * 1.1), k * .1, 0., i < 9)
        sparks(f, [(CX - 48 - 11 * k - .2 * k * k + 9 + j * 6, GROUND - 76 - 9 * k * (1.3 - .05 * k) + 5 + j * 5 + 3 * math.sin(j + k), 1.1 - .2 * j) for j in range(4)], FATE)
    if 5 <= i <= 9: dust(f, CX + 14, GROUND + 1, 9, 30 + 6 * (i - 5), (.6, .8, .8, .6, .3)[i - 5], 4, None, .2)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f


CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 16), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, HEAVY_VOICE, LIGHT, BITS = 'weaver', 'weaver_web', FATE, YARN
