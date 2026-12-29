"""Sor Carcoma: round as a tumbler toy and carved from one piece of old pine. She has not spoken in ninety years; what you hear is the woodworm."""
import kit; CANVAS = (344, 178, 194, 156); kit.canvas(*CANVAS)
from kit import *
HABIT = ramp('080912', '191c30', '2c3252', '444d78', '6a78a8'); STARCH = ramp('3a3a58', '7a7e9e', 'b6bace', 'e2e4ea', 'ffffff'); WALNUT = ramp('2a1a1e', '655044', '9c8260', 'ccb27e', 'f0e0ae'); BEAD = ramp('200f12', '542a20', '8e4a2a', 'cc8444'); RULE = ramp('4e2e12', 'aa7424', 'e8bc4c', 'ffeea4'); WIRE = ramp('1a1c28', '5e6478', 'b4bcc8'); WORM = ramp('5c3a44', 'd09a84', 'ffe0c4'); GLARE = ramp('5e2408', 'd46a18', 'ffbe3c', 'fff4b8')
PALETTE = HABIT + STARCH + WALNUT + BEAD + RULE + WIRE + WORM
R0 = 30.
#  x, r: where she stands and how far she rocks (the floor is round for her); sq, wide; hd: head (offset, turn); cf: the cornette, if it comes loose; fl: its wings (minus: up); e2, h2, ra: elbow and hand of the ruler, and where it points; e1, h1, pa: the other elbow, its palm and where the fingers point; ros: how the rosary swings; orb: the beads turning round her; worm: how much of the tenant is out
BASE = dict(x=0., y=0., r=0., sq=1., wide=1., hd=(0., 0., 0.), cf=(0., 0., 0.), fl=2., e2=(23., -34.), h2=(3., -33.), ra=3.20, e1=(-31., -44.), h1=(-37., -33.), pa=3.3, ros=0., orb=-1., turn=0., worm=0., eyes=.9, brow=.5, t=0., back=0, arms=1, saw=0., bits=(), holes=0., glare=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); r, sq, wd = p['r'], p['sq'], p['wide']; c, s = math.cos(r), math.sin(r); ox, oy = CX + p['x'] + R0 * r, GROUND - R0 * sq - p['y']; t = p['t']; w = lambda k, a=1.: a * math.sin(tau * (t + k)); anywhere = np.ones((H, W), bool)
    def V(q): x, y = q[0] * wd, (q[1] + R0) * sq; return (ox + x * c - y * s, min(GROUND + .4, oy + x * s + y * c)) + tuple(q[2:])
    P = lambda *L: [V(q) for q in L]
    def orbit(front):                                             # a hundred and one, and she knows which one she is on
        if p['orb'] < 0: return
        k = p['orb']; n = 15
        for i in range(n):
            a = p['turn'] + i * tau / n
            if (math.sin(a) > 0) != front: continue
            x, y = ox + (34 + 16 * k) * math.cos(a), GROUND - 34 + 11 * k * math.sin(a) - 6 * k + 1.5 * math.sin(a * 3); g = 3.2 + .7 * math.sin(a); f.orb(x, y, g, g, BEAD, .10 + .10 * math.sin(a))
            if i % 5 == 0: f.glow(np.clip(1.15 - np.hypot(X - x, Y - y) / (g * .9), 0, 1), GLARE)
    orbit(False)
    def arm(S, E, Hh, lo, L):                                     # a sleeve like a funnel, and in it a hand with pegs for joints
        a, e, h = V(S), V(E), V(Hh); d = math.hypot(h[0] - e[0], h[1] - e[1]) or 1; u = ((h[0] - e[0]) / d, (h[1] - e[1]) / d); f.limb([e, h], (2.6, 2.2), WALNUT, lo, n=12); g = (e[0] + u[0] * d * .62, e[1] + u[1] * d * .62); d2 = math.hypot(e[0] - a[0], e[1] - a[1]) or 1; v = ((e[0] - a[0]) / d2, (e[1] - a[1]) / d2); n = (-u[1], u[0]); n = n if n[1] > 0 else (-n[0], -n[1]); m = (-v[1], v[0]); m = m if (m[0] * (h[0] - a[0]) + m[1] * (h[1] - a[1])) < 0 else (-m[0], -m[1])
        dr = min(GROUND, g[1] + n[1] * L); z = [(a[0] - 3, a[1] - 5), (a[0] + m[0] * 6, a[1] + m[1] * 6), (e[0] + m[0] * 5.4, e[1] + m[1] * 5.4 + 1), (g[0] + n[0] * L, dr, 1), (g[0] - n[0] * 4.6, g[1] - n[1] * 4.6, 1), (e[0] - m[0] * 5, e[1] - m[1] * 5), (a[0] - m[0] * 6, a[1] - m[1] * 6)]; f.form([(g[0] - n[0] * 4 + u[0] * 2.6, g[1] - n[1] * 4 + u[1] * 2.6, 1), (g[0] + n[0] * (L - 2) + u[0] * 2.4, min(GROUND, g[1] + n[1] * (L - 2) + u[1] * 2.4), 1), (g[0] + n[0] * (L - 2) - u[0] * 3, min(GROUND, g[1] + n[1] * (L - 2) - u[1] * 3)), (g[0] - n[0] * 4 - u[0] * 3, g[1] - n[1] * 4 - u[1] * 3)], STARCH, 2, lo + .1); f.form(z, HABIT, 6, lo + .10); f.stroke([(a[0], a[1] + 2), ((a[0] + e[0]) / 2 + m[0], (a[1] + e[1]) / 2 + m[1]), (g[0] + n[0] * 2, g[1] + n[1] * 2)], HABIT[1], .8); f.stroke([(g[0] - n[0] * 4, g[1] - n[1] * 4), (g[0] + n[0] * (L - 1.4), min(GROUND, g[1] + n[1] * (L - 1.4)))], HABIT[4], .55)
        return h
    def palm(h, d, lo, open_=True):
        d += r; F = lambda q, l: (h[0] + math.cos(d + q) * l, h[1] + math.sin(d + q) * l); f.orb(h[0], h[1], 3.6, 3.2, WALNUT, lo + .08)
        if open_:
            for q, l in ((-.34, 9), (-.08, 10.4), (.18, 10), (.42, 8.6)): f.limb([F(q, 3), F(q, l * .6), F(q * .8 - .16, l)], (1.7, 1.4, 1.2), WALNUT, lo + .12, n=14, line=WALNUT[0])
            f.limb([F(-1.2, 2.4), F(-1.0, 6)], (1.6, 1.2), WALNUT, lo + .12, n=8)
        else: [f.stroke([F(q, 3.4), F(q + .9, 2.4)], WALNUT[1], .5) for q in (-.5, .3, 1.1)]
    def ruler():
        h = V(p['h2']); a = p['ra'] + r; u = (math.cos(a), math.sin(a)); n = (-u[1], u[0]); F = lambda k, z: (h[0] + u[0] * k + n[0] * z, min(GROUND - .2, h[1] + u[1] * k + n[1] * z)); f.slab([F(-9, -3.4), F(-9, 3.4), F(56, 3.4), F(56, -3.4)], RULE, .62); f.stroke([F(-8, 2.7), F(55, 2.7)], RULE[1], .5); f.stroke([F(-8, -2.7), F(55, -2.7)], RULE[3], .55)
        for k in range(8): z = 8 + k * 5.4; f.stroke([F(z, 3.), F(z, 1.2 if k % 2 else -.6)], WALNUT[1], .5)
        q = F(52, -.2); f.flat(np.hypot(X - q[0], Y - q[1]) < 1.1, WALNUT[0]); return h
    def armed(): ruler(); h = arm((13, -47), p['e2'], p['h2'], .04, 11.); palm(h, p['ra'] + .5, .1, False)
    if p['arms'] and not p['back']: palm(arm((-15, -47), p['e1'], p['h1'], -.10, 10.), p['pa'], -.02)
    # the habit: one ball of cloth, that always comes back upright
    m = f.form(P((-8, -59), (-19, -52), (-27.6, -41), (-31, -28), (-28, -14), (-18, -4), (-8, -.4), (8, -.4), (18, -4), (28, -14), (31, -28), (27.6, -41), (19, -52), (8, -59), (0, -61)), HABIT, 16, .04, .05); U = lambda k, a: [(k * math.sin(a_) * 30.4, -30 - 29 * math.cos(a_)) for a_ in a]
    for k, col in ((-.82, 1), (-.5, 1), (-.12, 1), (.30, 0), (.66, 0)): L = P(*U(k, (.5, 1., 1.6, 2.2, 2.85))); f.stroke(L, HABIT[col], 1.1, inside=m); f.stroke([(x + 1.7, y + .2) for x, y in L], HABIT[4 if k < 0 else 3], .55, inside=m)
    L = P(*[(30.5 * math.cos(a), -9 + 5.4 * math.sin(a)) for a in np.linspace(.30, 2.84, 9)]); f.stroke(L, STARCH[2], 1., inside=m); f.stroke([(x, y + 1.6) for x, y in L], STARCH[1], .6, inside=m)
    if p['arms'] and p['back']: palm(arm((-15, -47), p['e1'], p['h1'], -.04, 10.), p['pa'], .04)
    # rosary at the waist
    if p['orb'] < 0 and p['arms']:
        for k in range(11): a = .22 + k * .27; q = V((31 * math.cos(a), -29 + 8 * math.sin(a))); f.orb(q[0], q[1], 2.5, 2.4, BEAD, .16 - .10 * (math.cos(a) > .5), line=BEAD[0])
        a0 = V((-15, -22)); z = p['ros'] - r * .6; T = lambda k: (a0[0] + math.sin(z) * k, min(GROUND - 1.4, a0[1] + math.cos(z) * k)); f.stroke([a0, T(12)], RULE[1], .55); [f.orb(*T(k), 2., 2., BEAD, .2, line=BEAD[0]) for k in (2.6, 6.8)]; q = T(11.6); g = (math.sin(z), math.cos(z)); f.limb([(q[0] - g[0] * 2.6, q[1] - g[1] * 2.6), (q[0] + g[0] * 4.6, min(GROUND - 1, q[1] + g[1] * 4.6))], (1.2, 1.2), RULE, .1, n=10); f.limb([(q[0] - g[1] * 3.4, q[1] + g[0] * 3.4), (q[0] + g[1] * 3.4, q[1] - g[0] * 3.4)], (1.2, 1.2), RULE, .16, n=10)
    # bib, starched to the point of cutting
    b = f.form(P((-15, -56), (-18, -48, 1), (-11, -42), (-2, -40), (8, -42), (15, -48, 1), (13, -57), (0, -61)), STARCH, 5, .06); f.stroke(P((-15, -47.6), (-9, -43.6), (-2, -42), (7, -43.8), (13, -48)), STARCH[1], .55, inside=b); f.stroke(P((-2, -56), (-2, -43)), STARCH[1], .5, inside=b)
    if p['saw'] > .02:                                            # what she was made of
        z = p['saw']; f.form([(CX + p['x'] + x, min(GROUND + .4, GROUND + y)) for x, y in ((-34 - 10 * z, .4), (-24 - 4 * z, -5 * z), (-12, -11 * z), (-2, -14 * z), (10, -11 * z), (24 + 4 * z, -5 * z), (34 + 10 * z, .4))], RULE, 5, -.06, .5)
    # head
    hx_, hy_, hr = -3 + p['hd'][0], -69 + p['hd'][1], p['hd'][2]; z0 = V((hx_, hy_)); hr += r; hc, hs = math.cos(hr), math.sin(hr); K = lambda *L: [(z0[0] + 1.14 * (q[0] * hc - q[1] * hs), min(GROUND + .3, z0[1] + 1.14 * (q[0] * hs + q[1] * hc))) + tuple(q[2:]) for q in L]
    cx, cy, cr = p['cf']; cr += hr; cc, cs = math.cos(cr), math.sin(cr); z1 = K((0, 0))[0]; Q = lambda *L: [(z1[0] + cx + 1.08 * (q[0] * cc - q[1] * cs), min(GROUND + .3, z1[1] + cy + 1.08 * (q[0] * cs + q[1] * cc))) + tuple(q[2:]) for q in L]; fl = p['fl']
    if p['back'] and p['arms']: armed()
    # cornette: a swan of starch with a nun inside
    def wings():
        l = f.form(Q((-6, -13), (-18, -14 + .3 * fl), (-32, -22 + fl), (-45, -33 + 1.7 * fl, 1), (-46, -21 + 1.5 * fl), (-37, -8 + 1.1 * fl), (-23, 0 + .5 * fl), (-9, 3), (-4, -4)), STARCH, 6, -.02); f.stroke(Q((-8, -4), (-24, -7 + .5 * fl), (-43, -26 + 1.5 * fl)), STARCH[1], .7, inside=l); f.stroke(Q((-10, -9), (-24, -13 + .5 * fl), (-40, -27 + 1.4 * fl)), STARCH[4], .6, inside=l)
        g = f.form(Q((6, -13), (20, -15 + .3 * fl), (35, -22 + fl), (49, -32 + 1.7 * fl, 1), (51, -20 + 1.5 * fl), (42, -7 + 1.1 * fl), (26, 1 + .5 * fl), (11, 4), (6, -4)), STARCH, 6, -.10); f.stroke(Q((10, -4), (27, -7 + .5 * fl), (47, -25 + 1.5 * fl)), STARCH[1], .7, inside=g); f.stroke(Q((12, -9), (28, -13 + .5 * fl), (44, -26 + 1.4 * fl)), STARCH[4], .6, inside=g)
        for x, y, q_ in ((-31, -15 + .9 * fl, 1.5), (-35, -18 + 1.1 * fl, .9), (37, -14 + 1. * fl, 1.7), (31, -11 + .8 * fl, 1.)): q = Q((x, y))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < q_, STARCH[0])
    wings()
    f.form(K((-12, -8), (-13, 3), (-9, 11), (0, 14), (9, 11), (13.6, 2), (12, -9), (0, -13)), STARCH, 4, .02)
    h = f.form(K((-9.6, -8), (-10.6, 1), (-7.4, 8), (-2, 11.4), (4, 8.6), (8, 1), (7.4, -8), (-1, -10.6)), WALNUT, 6, .10)
    for L in (((-8.4, -8), (-8.8, 0), (-6.4, 8)), ((-3, 9), (-3.6, 11)), ((5.4, -9), (6.6, -2), (5, 6)), ((-1, 9.4), (1.6, 5.6), (3.4, 1.8)), ((1.4, 10), (4, 6), (5, 2))): f.stroke(K(*L), WALNUT[1], .5, inside=h)
    n_h = [(-7.6, 5.4, 1.), (5.4, 3, 1.4), (-3, -8, 1.1), (1.6, 8.2, .9)] + [(-1.4, 5.2, 1.7), (3.6, -7.2, 1.7), (-8, -6, 1.4), (6, -3.4, 1.3), (-4.6, 8.4, 1.4)][:int(p['holes'] * 5 + .5)]
    for k, (x, y, q_) in enumerate(n_h): q = K((x, y))[0]; f.flat((np.hypot(X - q[0], Y - q[1]) < q_ + .3) & h, WALNUT[0]); (f.glow(np.where((np.hypot(X - q[0], Y - q[1]) < q_ - .3) & h, .5 + .3 * p['holes'], 0), GLARE) if p['holes'] > .05 and k != 1 else None)
    # nose like a wedge, and spectacles of wire on it
    for e, q_ in ((-6.6, 3.6), (2.2, 4.1)):
        q = K((e, -2.6))[0]; d = np.hypot(X - q[0], Y - q[1]); f.flat((d < q_ + .4) & f.solid, WALNUT[0]); f.eye(q[0], q[1] + .3, q_ - .6, 2.8, GLARE, p['eyes'], (.4 if e < 0 else -.4) * p['brow'], WALNUT[0], look=(-1, .4)); f.flat((np.abs(X - q[0] + 1.1) < .8) & (np.abs(Y - q[1] - .7) < 1.1), WALNUT[0]) if p['eyes'] > .3 and p['glare'] < .3 else None; f.flat(np.abs(d - q_ - .3) < .62, WIRE[2] if e < 0 else WIRE[1])
    f.stroke(K((-3.2, -3.6), (-2, -3.6)), WIRE[2], .6); f.stroke(K((6.4, -3), (9.4, -4)), WIRE[1], .6)
    f.form(K((-3.4, -2.4), (-7, 1), (-9.6, 4.2, 1), (-4, 4.4), (-1.6, 2)), WALNUT, 2, .20); f.stroke(K((-9, 4.2), (-4, 4.6)), WALNUT[0], .5)
    b = p['brow']; f.form(K((-11, -8 - .8 * b), (-5, -7.4 + 1.2 * b), (-2.4, -6 + 1.4 * b), (1, -7.4 + 1.2 * b), (8, -9 - .6 * b), (7.6, -6.6 - .6 * b), (1.4, -5 + 1.2 * b), (-2.4, -3.8 + 1.2 * b), (-5.4, -5 + 1.2 * b), (-10.6, -5.8 - .6 * b)), WALNUT, 1.6, .02)
    f.stroke(K((-6.6, 7.6), (-2.6, 7), (2, 7.6)), WALNUT[0], .7); [f.flat((np.abs(X - q[0]) < .6) & (np.abs(Y - q[1]) < 1.6), WIRE[2]) for q in K((-5, 7.4), (-2.4, 7), (.4, 7.3))]          # the vow, nailed down
    if abs(cx) + abs(cy) > 2: f.form(Q((-12, -7), (-8, -15), (3, -18), (13, -11), (14.6, -3), (8, -1), (-4, -1)), STARCH, 6, -.40)          # empty now
    f.form(Q((-13.6, -5), (-13, -14), (-6, -21), (3, -23), (12, -19), (16, -10), (15, -3), (10, -9), (2, -11.6), (-6, -10.6), (-11, -8)), STARCH, 5, .10)
    for L in (((-9, -9.6), (-8, -16), (-3, -21)), ((3, -12), (4, -17), (4, -22)), ((11, -9), (11, -14), (8, -20))): f.stroke(Q(*L), STARCH[1], .6)
    f.stroke(Q((-12, -8), (-5, -12), (3, -13), (11, -10.6)), STARCH[2], .5)
    if p['worm'] > .05:                                           # the tenant
        z = p['worm']; q = K((5.4, 3))[0]; L = [q, (q[0] + 3 + w(.1, .6), q[1] - 2.5 * z), (q[0] + 4.4 + w(.2, 1.2), q[1] - 8 * z), (q[0] + 2.4 + w(.3, 1.6), q[1] - 11.4 * z)]; f.limb(L, (2., 2.3, 2.4, 2.8), WORM, .10, lambda q_, d: -.25 * (np.sin(q_ * 26) > .7), n=24, line=WORM[0]); e = L[-1]; f.flat((np.abs(X - e[0] + 1.) < .55) & (np.abs(Y - e[1] + .2) < .8), WALNUT[0]); f.flat((np.abs(X - e[0] - .9) < .55) & (np.abs(Y - e[1] + .2) < .8), WALNUT[0])
    if p['arms'] and not p['back']: armed()
    orbit(True)
    for x, y, k in p['bits']: x, y = CX + x, min(GROUND - .8, GROUND + y); f.orb(x, y, 1.1 + .4 * (k % 2), 1.1, RULE if k % 3 else BEAD, .2)
    f.p = p; f.K = K; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); tap = {4: .5, 5: 1., 6: 0., 9: .5, 10: 1., 11: 0., 14: .5, 15: 1., 16: 0.}.get(i, .0); hit = i in (6, 11, 16); w = ease((i - 15) / 3.) * (1 - ease((i - 22) / 1.5))          # one, two, three on the palm; and then the tenant looks out
    return figure(t=t, r=.045 * l, hd=(.4 * l2, .3 * l3, .02 * l3 - .03 * tap), fl=2 + 1.6 * l3 + (2.4 if hit else 0) - 2. * tap, h2=(3 + .3 * l2, -33 - .4 * l2 - 3 * tap), ra=3.20 + .24 * tap + .01 * l3, e2=(23, -34 - 1. * tap), h1=(-37, -33 + (1.4 if hit else 0) + .4 * l2), e1=(-31, -44 + .3 * l2), ros=.14 * l3, worm=w if i > 14 else 0., eyes={2: .5, 3: .08, 4: .5}.get(i, .9), brow=.5 + .3 * tap)
AT = steps(BASE, None, dict(x=2, r=.14, fl=3, hd=(0, 1, .02), e2=(27, -42), h2=(19, -48), ra=4.95, e1=(-29, -46), h1=(-36, -42), pa=3.8, ros=-.2, brow=.9, t=.1), dict(x=4, r=.34, fl=6, hd=(0, 1, -.08), e2=(29, -50), h2=(26, -62), ra=4.75, h1=(-38, -46), pa=4.1, ros=-.4, brow=1.2, t=.2), dict(back=1, x=6, r=.54, fl=8, hd=(-1, 1, -.20), e2=(31, -52), h2=(33, -65), ra=5.55, e1=(-32, -44), h1=(-42, -48), pa=4.2, ros=-.6, brow=1.5, eyes=1.05, t=.3),
    dict(x=-16, y=3, r=-.10, fl=-6, hd=(-1, 0, 0.), e2=(16, -74), h2=(-9, -92), ra=4.0, e1=(-26, -40), h1=(-34, -32), pa=3., ros=.8, t=.4), dict(back=0, x=-26, y=0, r=-.60, fl=-13, hd=(-3, 1, .10), e2=(2, -44), h2=(-25, -41), ra=3.62, e1=(-30, -50), h1=(-43, -48), pa=3.2, ros=1.1, eyes=1.1, t=.5), dict(r=-.55, fl=5, h2=(-24, -40), ra=3.58, ros=.6, t=.6), dict(x=-19, r=-.16, fl=4, hd=(-1, 1, .04), e2=(14, -40), h2=(-9, -40), ra=3.50, e1=(-28, -40), h1=(-34, -30), pa=3.1, ros=-.5, brow=.9, eyes=.9, t=.7), dict(x=-9, r=.13, fl=-3, hd=(0, 0, -.02), e2=(21, -36), h2=(0, -36), ra=3.30, e1=(-31, -44), h1=(-37, -34), pa=3.3, ros=-.3, brow=.6, t=.8), dict(x=-2, r=-.05, fl=1, hd=(0, 0, 0), e2=(23, -34), h2=(3, -33), ra=3.22, h1=(-37, -33), ros=.2, brow=.5, t=.9))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: sweep(f, CX - 26, GROUND - 58, 66, 5.9, 4.15, 14, .95)
    if i == 5:
        sweep(f, CX - 50, GROUND - 48, 66, 4.6, 3.15, 12, .6)
        for k in range(3): f.glow(blast(CX - 118 - 9 * k, GROUND - 12 - 13 * k, 13 - 2.4 * k, 1.05, 3 + k), GLARE)          # otra vez, otra vez, otra vez
        dust(f, CX - 116, GROUND - 1, 6, 14, .8, 2)
    if i == 6: [f.glow(blast(CX - 120 - 9 * k, GROUND - 13 - 13 * k, 12 - 2.4 * k, .42, 7 + k), GLARE) for k in range(3)]; dust(f, CX - 116, GROUND - 2, 6, 17, .6, 2)
    return f
CT = steps(BASE, None, dict(r=-.05, h2=(-8, -36), e2=(20, -34), ra=3.62, h1=(-34, -36), eyes=.6, brow=.2, fl=3, t=.08), dict(r=.0, h2=(-25, -34), e2=(9, -38), ra=4.68, e1=(-26, -44), h1=(-13, -42), pa=5.2, eyes=.3, hd=(0, 2, -.08), fl=9, t=.16), dict(fl=17, hd=(0, 3, -.12), eyes=.08, orb=.05, turn=.0, t=.24), dict(fl=24, orb=.7, turn=.35, r=.05, t=.32), dict(fl=26, orb=1., turn=.75, r=-.05, t=.40), dict(orb=1., turn=1.15, r=.05, t=.48, fl=25), dict(orb=1., turn=1.55, r=-.05, t=.56, fl=26), dict(orb=.8, turn=1.95, r=.03, t=.64, fl=20), dict(orb=.1, turn=2.3, r=0., fl=8, eyes=.5, hd=(0, 1, -.04), t=.72), dict(orb=-1., h2=(-6, -35), e2=(20, -34), ra=3.7, e1=(-31, -44), h1=(-36, -34), pa=3.3, fl=-2, eyes=.9, brow=.5, hd=(0, 0, 0), ros=.4, t=.85), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); k = CT[i]['orb']
    if 4 <= i <= 8:
        a = np.arctan2((Y - GROUND + 40) * 3, X - CX); d = np.hypot((X - CX) / (36 + 16 * k), (Y - GROUND + 34 + 6 * k) / (1 + 11 * k)); f.glow(np.where((np.abs(d - 1) < .035) & (np.sin(a * 9 + i * 2) > -.2), .55, 0) * (~f.solid), GLARE); sparks(f, [(CX + 52 * math.cos(j * 1.9 + i * .3), GROUND - 46 - 40 * math.sin(j * 2.7 + i * .35), 1.2 if (i + j) % 3 == 0 else .7) for j in range(10)], GLARE)
    return f
HT = steps(BASE, dict(x=4, r=.36, fl=-12, hd=(2, -1, .14), eyes=.2, brow=-1., e2=(27, -46), h2=(20, -56), ra=4.4, e1=(-32, -52), h1=(-42, -60), pa=4.3, ros=-.8, holes=.5, t=.1, bits=((-28, -66, 1), (-38, -78, 2), (-22, -88, 3), (-46, -56, 4))), dict(x=8, r=.60, fl=-17, hd=(3, -1, .22), eyes=.12, e2=(30, -50), h2=(29, -62), ra=4.9, h1=(-43, -66), ros=-1.2, holes=.6, t=.2, bits=((-40, -58, 1), (-54, -70, 2), (-26, -96, 3), (-62, -38, 4), (-34, -30, 5))), dict(x=8, r=.10, fl=8, hd=(0, 1, -.05), eyes=.7, brow=.2, e2=(24, -38), h2=(8, -40), ra=3.6, e1=(-31, -45), h1=(-38, -40), pa=3.6, ros=.6, holes=.3, worm=.5, t=.35, bits=((-50, -30, 1), (-66, -40, 2), (-32, -66, 3), (-70, -8, 4))), dict(x=6, r=-.20, fl=-4, hd=(0, 0, 0), eyes=1., brow=1.1, h2=(4, -34), ra=3.3, h1=(-37, -33), pa=3.3, ros=.5, holes=0., worm=1., t=.5, bits=((-56, -4, 1), (-72, -8, 2), (-40, -28, 3))), dict(x=3, r=.12, fl=3, brow=.8, eyes=.9, ros=-.3, worm=.6, t=.65, bits=((-58, -1, 1), (-42, -1, 3))), dict(x=1, r=-.05, fl=-1, brow=.5, ros=.1, e2=BASE['e2'], h2=BASE['h2'], ra=3.20, worm=0., t=.85, bits=()), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
def rain(k, n=12): return tuple((-20 + a * 4 + 5 * math.sin(a * 2.3), min(-1., -52 + (a * 13) % 26 + 60 * max(0., k - .08 * (a % 4)) ** 1.4), a) for a in range(n))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=9, r=-.22, fl=6, eyes=1.05, brow=-1., h2=(5, -36), ra=3.5, e1=(-32, -46), h1=(-38, -42), pa=3.8, ros=.8, holes=.7, t=.3, bits=rain(.2)), dict(x=9, r=.17, fl=-5, eyes=.9, holes=.85, ros=-.6, t=.38, bits=rain(.4)), dict(x=8, r=-.09, fl=3, eyes=.7, holes=1., ros=.4, h2=(2, -28), ra=2.9, h1=(-34, -28), pa=2.8, saw=.12, t=.46, bits=rain(.6)), dict(x=7, r=.03, sq=.86, wide=1.05, hd=(0, 1, -.06), fl=0, eyes=.5, brow=-.6, ros=0., h2=(-2, -20), e2=(22, -26), ra=2.6, saw=.32, t=.54, bits=rain(.75)), dict(x=6, r=0., sq=.66, wide=1.12, hd=(0, 2, -.14), cf=(1, -7, .06), eyes=.32, arms=0, saw=.55, t=.62, bits=rain(.9)), dict(sq=.46, wide=1.2, hd=(-1, 3, -.22), cf=(5, -20, .14), fl=-5, eyes=.18, saw=.8, t=.70, bits=rain(1.05)), dict(sq=.30, wide=1.28, hd=(-3, 4, -.30), cf=(-4, -25, -.16), fl=2, eyes=.06, saw=1., t=.78, bits=rain(1.2)), dict(sq=.22, wide=1.33, hd=(-5, 2, -.34), cf=(6, -12, .12), fl=7, eyes=0., saw=1.05, t=.86, worm=.5, bits=rain(1.4)), dict(sq=.20, wide=1.34, cf=(1, -3, .0), fl=12, worm=1., t=.94, bits=rain(1.6)), dict(worm=1., t=1.02), dict(worm=1., t=1.1))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (6, 7, 8): dust(f, CX + 4, GROUND - 1, 9, 34, .9 - .15 * (i - 6), 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'inquisitor', GLARE, HABIT
