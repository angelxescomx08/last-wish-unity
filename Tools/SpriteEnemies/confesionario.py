"""Confesionario Hambriento: it listens with its whole mouth. The last priest who sat in it was very thin."""
import kit; CANVAS = (330, 178, 194, 156); kit.canvas(*CANVAS)
from kit import *
OAK = ramp('140e1a', '32252f', '58443f', '867050', 'b6a070', 'e6d8a4'); DRAPE = ramp('1a0c38', '3c1c74', '6a38b4', '9c6ae6', 'd6b4ff'); GILT = ramp('38200e', '8e621c', 'd8a638', 'ffe894'); IVORY = ramp('6a5258', 'c0ac94', 'f2e6c6', 'fffdf0'); MAW = ramp('07040e', '180a22', '321238'); STOLE = ramp('480a24', '9a1e40', 'dc4858', 'ff9a86'); LAMP = ramp('5a2408', 'c86a14', 'ffb638', 'ffe88c', 'fffbe0'); CARD = ramp('8a7a80', 'e8dcc8', 'fffaf0'); SUIT = ramp('b02a3a', '2a4a9a')
PALETTE = OAK + DRAPE + GILT + IVORY + MAW + STOLE + CARD + SUIT
#  wl, wr: how far each wing swings on its foot (radians); jaw: the half door that is its jaw; cur: the curtain, drawn aside (0) or shut (1); tg: the stole it has for a tongue (five points); veil: the big curtain that hides it all; lf, rf: the kneelers it walks on; cr: the cross on the roof; chew: a card at the corner of its mouth; cards: cards in the air (x, y, turn, suit)
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., wl=0., wr=0., jaw=.5, cur=.12, tg=((-3., -27.), (-7., -29.), (-11., -24.), (-13., -17.), (-12.5, -10.)), eyes=1., look=-1., brow=0., veil=0., peek=0., lf=(0., 0.), rf=(0., 0.), cr=0., chew=1., cards=(), gab=(0., 0., 0.), th=.4)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=100); P = lambda *L: [at(q) for q in L]; fl = bend(p['x'])
    def card(x, y, a, s, z=1.):
        c, n = math.cos(a), math.sin(a); K = lambda u, v: (x + (u * c - v * n) * z, y + (u * n + v * c) * z); m = f.slab([K(-4, -5.6), (K(4, -5.6)), K(4, 5.6), K(-4, 5.6)], CARD, .8, .2); q = K(0, 0); f.flat((np.abs(X - q[0]) / 2.2 + np.abs(Y - q[1]) / 3. < 1) & m, SUIT[s % 2]); [f.flat((np.hypot(X - k[0], Y - k[1]) < .7) & m, SUIT[s % 2]) for k in (K(-2.6, -4), K(2.6, 4))]
    # the two wings, where one kneels: each has its grille, and somebody looks through it
    def wing(s, a, foot, lo):
        w = 28. if s > 0 else 24.; hx_ = (20. if s > 0 else 22.) * s; ca, sa = math.cos(a * s), math.sin(a * s); piv = (hx_ + s * (w - 2) * min(1, abs(a) * 1.5), -3.)
        def K(q): u, v = hx_ + s * q[0] - piv[0], q[1] - piv[1]; return at((piv[0] + u * ca - v * sa, piv[1] + u * sa + v * ca) + tuple(q[2:]))
        L = lambda *Z: [K(q) for q in Z]; k = w / 28
        if s > 0: f.slab(L((w - 1, -60), (w + 5, -62), (w + 5, -6), (w - 1, -3)), OAK, .16, 0, .1); f.stroke(L((w + 2, -58), (w + 2, -8)), OAK[0], .6)
        f.form(L((2, -62), (4, -73), (12 * k, -70), (17 * k, -66), (25 * k, -68, 1), (27 * k, -61)), OAK, 4, lo + .06, .1); q = K((25 * k, -70)); f.orb(q[0], q[1], 2.6, 2.6, GILT, .1 + lo); q = K((25 * k, -73.6)); f.orb(q[0], q[1], 1.2, 1.6, GILT, .1 + lo); q = K((9 * k, -67)); f.orb(q[0], q[1], 2.2, 2.2, GILT, .05 + lo)
        m = f.slab(L((0, -62), (w - .5, -62), (w - .5, -3), (0, -3)), OAK, .42 + lo, .2 * s, .12); f.ink(m, OAK, .42 + lo + .24 * (noise((X - CX) * .75, (Y - GROUND) * .11, 4) - .5) - .12 * np.clip((Y - GROUND + 34) / 34, 0, 1), .4)
        f.slab(L((-1, -64.4), (w + 1, -64.4), (w + .4, -60.4), (0, -60.4)), OAK, .80 + lo, .15); f.stroke(L((0, -60), (w, -60)), OAK[0], .6)
        # its lower panel
        x0, x1 = 4 * k, 24 * k; f.slab(L((x0, -25), (x1, -25), (x1, -12), (x0, -12)), OAK, .30 + lo); f.form(L((x0 + 2, -18.5), ((x0 + x1) / 2, -23.4), (x1 - 2, -18.5), ((x0 + x1) / 2, -13.6)), OAK, 3, .12 + lo, line=OAK[1])
        # the grille
        cxw = 14 * k; r = 9.2 * k; arch = lambda e: ring(L(*[(cxw - r - e, -31 + e, 1), (cxw - r - e, -46), (cxw - r * .7 - e * .7, -53 - e * .6), (cxw, -57 - e), (cxw + r * .7 + e * .7, -53 - e * .6), (cxw + r + e, -46), (cxw + r + e, -31 + e, 1)])); f.part(arch(2.2), GILT, .50 + .28 * (X < K((cxw, -45))[0]) + lo * .6 - .2 * (Y > K((cxw, -38))[1])); win = arch(0); f.flat(win, MAW[0]); e = p['eyes']; g0 = K((cxw, -45)); du, dv = X - g0[0], Y - g0[1]; A1, A2 = du * ca + dv * sa, -du * sa + dv * ca; lat = np.minimum(np.abs((A1 + A2) % 7 - 3.5), np.abs((A1 - A2) % 7 - 3.5)) < .62
        u = K((cxw + p['look'] * 3. * s, -43.6)); gl = np.clip(1.22 - np.hypot((X - u[0]) / 15, (Y - u[1]) / 17), 0, 1); f.glow(np.where(win, np.where(lat, .26, gl) * (1 if e > .3 else .6), 0), LAMP); pu = np.hypot((X - u[0]) / 4., (Y - u[1]) / 5.4) < 1; f.flat(pu & win, MAW[0]); f.flat(pu & win & lat & (np.hypot((X - u[0]) / 4., (Y - u[1]) / 5.4) > .55), MAW[2]); h = u[0] - 1.4, u[1] - 2.; f.glow(np.where((np.hypot(X - h[0], Y - h[1]) < 1.3) & win, 1., 0), LAMP)
        if e < .97:                                                # the little shutter
            y = -57.4 + 27 * (1 - e); sh = poly(L((cxw - r - 2, -60), (cxw + r + 2, -60), (cxw + r + 2, y), (cxw - r - 2, y))) & win; f.ink(sh, OAK, .62 + lo + .16 * (((Y - g0[1]) % 4) < 2), .2); f.flat(poly(L((cxw - r - 2, y - 1.4), (cxw + r + 2, y - 1.4), (cxw + r + 2, y), (cxw - r - 2, y))) & win, OAK[0])
        b = 3.4 * p['brow'] + 1.; f.form(L((cxw - r - 4, -52 + 1.2 * b), (cxw - r * .5, -58 + b * .7), (cxw + 1, -61.4), (cxw + r + 3, -57 - .6 * b), (cxw + r + 3.4, -54 - .6 * b), (cxw, -57.6), (cxw - r * .6, -54 + b * .7), (cxw - r - 2.6, -48.6 + 1.2 * b)), OAK, 2, .26 + lo)
        f.slab(L((cxw - r - 4, -30), (cxw + r + 4, -30), (cxw + r + 3, -26.6), (cxw - r - 3, -26.6)), OAK, .86 + lo, .2)
        # the kneeler: a cushion worn by the knees of others. It walks on it
        o = lambda *Z: [(x + foot[0], min(GROUND + .6, y - foot[1])) for x, y in L(*Z)]
        f.form(o((1, .4, ), (0, -5), (6, -6.4), (w - 2, -6.4), (w + 4, -5), (w + 4, .4)), OAK, 3, .06 + lo); f.form(o((0, -5), (-1, -9.6), (5, -12), (14 * k, -12.6), (w - 3, -12), (w + 4, -9.6), (w + 3.4, -5), (14 * k, -4)), DRAPE, 4, .12 + lo); f.stroke(o((1, -5.2), (14 * k, -4.4), (w + 2.6, -5.2)), GILT[2], .8)
        for z in (6, 14, 22): q = o((z * k, -9.4))[0]; f.flat(np.hypot((X - q[0]) / 1.5, Y - q[1]) < .8, DRAPE[1])
    wing(1, p['wr'], p['rf'], -.10); wing(-1, p['wl'], p['lf'], .04)
    # the middle, where the listener sits
    gx, gy, gr = p['gab']; g = about((-2, -64), gr, (gx, gy), max(.6, 1 - .018 * gy)); G = lambda *L: [at(g(q)) for q in L]
    cg = about((-2, -88), p['cr']); J = lambda *L: [at(g(cg(q))) for q in L]
    f.slab(J((-3.8, -88), (-3.4, -103), (-.2, -103), (.2, -88)), GILT, .75, .3); f.slab(J((-8, -99.6), (-8, -96.4), (4.6, -96.4), (4.6, -99.6)), GILT, .8, .3); q = J((-1.9, -88.4))[0]; f.orb(q[0], q[1], 3., 2.4, GILT, .1)
    f.form(G((-29, -63), (-27, -68), (-19, -69), (-15, -78), (-10, -80), (-6, -87), (-2, -89), (2, -87), (6, -80), (11, -78), (15, -69), (23, -68), (25, -63)), OAK, 6, .06, .12); f.form(G((-20, -67), (-13, -76), (-8, -78), (-2, -85), (4, -78), (9, -76), (16, -67), (9, -70), (-2, -81), (-13, -70)), GILT, 2, .12) if 0 else None
    for a, b in (((-18, -69), (-14, -76)), ((-9, -79), (-3.4, -86)), ((-.6, -86), (5, -79)), ((10, -76), (14, -69))): f.stroke(G(a, b), GILT[2], .9)
    q = G((-2, -73.6))[0]; f.orb(q[0], q[1], 5.4, 5.2, GILT, .05); f.flat(np.hypot(X - q[0], Y - q[1]) < 3.4, MAW[1])
    for k in range(6): a = k * tau / 6 + .5; f.flat(np.hypot(X - q[0] - 2. * math.cos(a), Y - q[1] - 2. * math.sin(a)) < .85, GILT[3 if k in (3, 4, 5) else 2])
    m = f.slab(P((-25, -64), (21, -64), (21, -2), (-25, -2)), OAK, .55); f.ink(m, OAK, .47 + .24 * (noise((X - CX) * .75, (Y - GROUND) * .11, 9) - .5) - .1 * np.clip((Y - GROUND + 30) / 30, 0, 1), .4)
    MO = [(-18.4, -5, 1), (-18.4, -44), (-13.4, -54), (-2, -58), (9.4, -54), (14.4, -44), (14.4, -5, 1)]; hole = ring(P(*MO)); f.flat(grow(grow(hole)) & m, OAK[0]); f.flat(hole, MAW[0]); th = np.hypot((X - P((-3, -30))[0][0]) / 13, (Y - P((-3, -30))[0][1]) / 17); f.flat(hole & (th < 1), MAW[1]); f.flat(hole & (th < .62), MAW[2])
    # curtains tied to both sides, a scalloped pelmet and the teeth under it
    c = p['cur']; w = 6.4 + 11 * c; pn = .55 + .45 * c
    for s, x0 in ((1, -18.4), (-1, 14.4)): f.robe(P(*sorted([(x0, -50), (x0 + s * w, -52)])), P(*sorted([(x0, -8), (x0 + s * w * (pn + .25 * (1 - c)), -8)])), DRAPE, 5, .10 if s > 0 else -.02, seed=s); c > .6 or f.stroke(P((x0, -24), (x0 + s * w * .5, -22), (x0 + s * w * .95, -25)), GILT[2], 1.1)
    f.teeth(P((-14.6, -46))[0], P((11, -46))[0], 5, 10 + 2 * p['jaw'], IVORY, .95, 1.) if c < .7 else None
    f.form(P((-18.6, -43), (-18.4, -47), (-13.4, -55), (-2, -59), (9.4, -55), (14.4, -47), (14.6, -43), (10, -46.6), (6, -43.6), (2, -47), (-2, -44), (-6, -47), (-10, -43.6), (-14, -46.6)), DRAPE, 3, .16)
    for x in (-16.4, -10, -2, 6, 12.4): q = P((x, -43.4 + (1 if abs(x + 2) > 13 else 0)))[0]; f.orb(q[0], q[1] + .6, 1., 1.5, GILT, .2)
    # half door: the jaw
    j = p['jaw']; vt = -25 + 13 * j; e = 4.4 * j; T = p['tg']
    if p['chew'] > .05: q = P((10 + e * .3, vt - 6.6 - 2.4 * p['chew']))[0]; card(q[0], q[1], .35 + .3 * p['chew'], 0, .85)
    door = f.form(P((-18.6, -2, 1), (-19.6 - e, vt, 1), (15 + e * .4, vt, 1), (14.6, -2, 1)), OAK, 5, .10 + .12 * j, .1); f.slab(P((-21 - e, vt - 1.2), (16 + e * .5, vt - 1.2), (15.6 + e * .5, vt + 2.4), (-20.4 - e, vt + 2.4)), GILT, .72, .35)
    if j < .85: f.form(P((-14 - e * .5, (vt - 2) / 2 + .6), (-2 - e * .3, vt + 5.4), (10, (vt - 2) / 2 + .6), (-2, -4.4)), OAK, 3, .2, line=OAK[1]); q = P((-2 - e * .3, (vt - 2) / 2 + .8))[0]; f.orb(q[0], q[1], 2.4, 2.2, GILT, .1)
    f.teeth(P((-19 - e, vt - .8))[0], P((14.4 + e * .4, vt - .8))[0], 7, -6.6 - 1.2 * j, IVORY, .84)
    # twisted columns
    for x, lo in ((-22.4, .10), (18.4, -.04)):
        m, a, d = f.limb(P((x, -60), (x, -32), (x, -5)), (2.9, 2.9, 2.9), GILT, lo); L = P((x, 0))[0]; f.flat(m & (((Y - GROUND) * .9 + (X - L[0]) * .8) % 5.4 < 1.3), GILT[0]); [f.slab(P((x - 4, v), (x - 4, v + 4), (x + 4, v + 4), (x + 4, v)), OAK, .75 + lo, .2) for v in (-63.4, -5)]
    f.slab(P((-28, -66), (24, -66), (23, -61.6), (-27, -61.6)), GILT, .70, .35)
    # the stole
    if T is not None:
        q = [at(z) for z in T]; m, a, d = f.limb(q, (3.2, 3.9, 4.2, 4.5, 5.), STOLE, .08, n=70); f.stroke([curve(q, t) for t in np.linspace(.04, .8, 16)], STOLE[1], .6, m, 70); z, z0 = q[-1], curve(q, .94); an = math.atan2(z[1] - z0[1], z[0] - z0[0]); ca, sa = math.cos(an), math.sin(an); K = lambda u, v: (z[0] + u * ca - v * sa, z[1] + u * sa + v * ca)
        f.slab([K(0, -6), K(0, 6), K(4, 6.6), K(4, -6.6)], GILT, .75, .2); [f.stroke([K(4, -5.4 + 2.7 * n), K(7.6, -5.8 + 2.9 * n)], GILT[2 + n % 2], .75, np.ones((H, W), bool)) for n in range(5)]; k = curve(q, .84); f.stroke([(k[0] - 2.6 * ca, k[1] - 2.6 * sa), (k[0] + 2.8 * ca, k[1] + 2.8 * sa)], GILT[3], .7); f.stroke([(k[0] + 2.4 * sa, k[1] - 2.4 * ca), (k[0] - 2.4 * sa, k[1] + 2.4 * ca)], GILT[3], .7)
    # the big curtain
    v = p['veil']
    if v > .02:
        for s, x0 in ((-1, -45.), (1, 47.)): w = 46.5 * v; f.robe(P(*sorted([(x0, -61), (x0 - s * w, -61)])), P(*sorted([(x0 + s * 2, -4), (x0 - s * (w - .5 - p['peek'] * 7), -3)])), DRAPE, 5 + 5 * v, .10 if s < 0 else .02, seed=s, R=5); hm = P(*sorted([(x0 + s * 2, -6.4), (x0 - s * (w - 1.5 - p['peek'] * 7), -5.4)])); f.stroke(hm, GILT[2], 1.3)
        f.limb(P((-48, -62.6), (0, -62.6), (50, -62.6)), (1.8, 1.8, 1.8), GILT, .1); [f.orb(*P((x, -62.6))[0], 2.6, 2.6, GILT, .1) for x in (-49, 51)]
        if p['peek'] > .1: q = P((1, -34))[0]; f.flat(np.hypot((X - q[0]) / (3.6 * p['peek']), (Y - q[1]) / 5.6) < 1, MAW[0]); f.eye(q[0], q[1], 2.9 * p['peek'], 3.6, LAMP, 1., 0, MAW[0], look=(-1, 0))
    for x, y, a, s in p['cards']: card(CX + x, min(GROUND - 3, GROUND + y), a, s)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); ch = math.sin(tau * 3 * t); up = max(0, math.sin(tau * t)); dn = max(0, -math.sin(tau * t))      # it rocks from one knee to the other, chewing
    return figure(sq=1 + .012 * math.sin(tau * 2 * t), wide=1 - .006 * math.sin(tau * 2 * t), lean=2.4 * l, x=.8 * l, wl=.022 * l2 + .02, wr=-.022 * l2 + .02, rf=(0, 1.6 * dn), lf=(0, 1.6 * up), jaw=.5 + .22 * ch, chew=.5 + .5 * math.sin(tau * (3 * t - .12)), tg=((-3, -27), (-7 - .4 * l2, -29 - ch), (-11 - l2, -24 - ch), (-13 - 2 * l2, -17), (-12.5 - 3.4 * l3, -10 - .8 * l3)), look=-1. if not 8 <= i < 15 else .8, eyes={17: .55, 18: .12, 19: .12, 20: .6}.get(i, 1.), cr=.05 * l3, brow=.12 * l2)
ZERO = idle(0).p
AT = steps(ZERO, None, dict(sq=.96, wide=1.02, lean=5, x=2, jaw=.12, cur=.3, tg=None, brow=.6, chew=.4, look=-1, cr=-.08), dict(sq=.90, wide=1.06, lean=10, x=5, jaw=0., cur=.55, wl=.05, wr=.05, brow=1.1, chew=0, cr=-.16), dict(sq=.98, wide=1.02, lean=17, x=8, y=1, jaw=.7, cur=.0, wl=-.05, wr=.10, lf=(0, 6), brow=1.3, cr=-.25),
    dict(sq=1.03, wide=.98, lean=-13, x=-12, y=4, jaw=1.15, wl=.12, wr=.10, lf=(-2, 5), rf=(0, 1), tg=((-2, -30), (-12, -39), (-26, -44), (-39, -42), (-49, -34)), cr=.25), dict(sq=.95, wide=1.03, lean=-20, x=-20, y=0, jaw=1.3, wl=.08, wr=.02, lf=(0, 0), rf=(-2, 5), tg=((-2, -30), (-20, -44), (-42, -50), (-61, -43), (-73, -28)), cr=.2), dict(lean=-16, tg=((-2, -30), (-16, -46), (-34, -55), (-50, -51), (-57, -40)), jaw=1.1, rf=(-1, 2), cards=((-88, -36, .6, 0),), cr=-.1), dict(sq=1., wide=1., lean=-6, x=-14, tg=((-2, -30), (-8, -39), (-16, -42), (-22, -37), (-23, -29)), jaw=1., wl=.03, wr=.03, rf=(0, 0), cards=((-40, -26, 1.2, 0),), brow=.6, cr=-.05), dict(sq=.94, wide=1.04, lean=3, x=-5, jaw=.05, cur=.3, tg=None, cards=(), eyes=.45, chew=.9, brow=.4), dict(sq=1.02, wide=.99, lean=1, x=-1, jaw=.35, cur=.12, tg=((-3, -27), (-7, -28), (-10, -24), (-12, -18), (-12, -12)), eyes=1., chew=.6, brow=.1, cr=0.))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: dust(f, CX + 14, GROUND - 1, 7, 34, .8, 3)
    if i == 5: f.glow(blast(CX - 104, GROUND - 25, 16, 1., 4) * ~f.solid, FIRE); [f.glow(tube([(CX - 104 + 17 * math.cos(a), GROUND - 25 + 16 * math.sin(a)), (CX - 104 + 26 * math.cos(a), GROUND - 25 + 24 * math.sin(a))], (1.2, .3), 14)[0] * .9 * ~f.solid, LAMP) for a in (1.9, 2.6, 3.3, 4.0, 4.7)]; dust(f, CX - 20, GROUND - 1, 8, 42, .9, 4)
    if i == 6: f.glow(blast(CX - 106, GROUND - 25, 17, .42, 5) * ~f.solid, FIRE)
    return f
def nimbus(f, k, z=1.):                                            # the holiness of whoever has nothing to hide: rays behind its roof
    d = np.hypot(X - CX, (Y - GROUND + 58) * 1.04); a = (np.arctan2(Y - GROUND + 58, X - CX) + .035 * k) / (tau / 26); an, n = a % 1, np.floor(a) % 2; long = np.where(n > 0, 28, 15) * min(1, z + .1)
    f.glow(np.where((np.abs(an - .5) < .20 * (1 - (d - 58) / long)) & (d > 58) & (d < 58 + long) & (Y < GROUND - 22) & ~grow(grow(grow(f.solid))), z * (1.08 - .7 * (d - 58) / long), 0), LAMP)
CT = steps(ZERO, None, dict(look=1.2, jaw=.2, tg=None, lean=2, sq=.98, chew=.3), dict(look=-1.2, jaw=0., lean=-3, sq=.95, wide=1.03, chew=0, cur=.6, eyes=.7, wl=.0, wr=.0), dict(look=-1, sq=1.03, lean=0, veil=.30, eyes=.8, wide=.99, cr=.1), dict(sq=.97, wide=1.02, veil=.72, cr=-.1), dict(sq=1.02, wide=1., veil=1., cr=.05), dict(sq=1.0, cr=0.), dict(peek=.9, lean=-2), dict(peek=.9, lean=1), dict(peek=0., veil=.78, sq=.98, lean=0), dict(veil=.26, sq=1.02, cur=.2, jaw=.3, eyes=1., look=.8, chew=.3), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 5 <= i <= 9: nimbus(f, i, (.7, 1., 1., 1., .55)[i - 5])
    return f
HT = steps(ZERO, dict(lean=17, x=5, sq=.97, wl=.10, wr=.14, jaw=1.2, eyes=.3, brow=-.8, tg=((-2, -30), (-10, -39), (-20, -40), (-27, -33), (-32, -40)), lf=(0, 7), cr=.45, chew=0, cards=((-26, -52, .8, 0), (-14, -66, 2.2, 1))), dict(lean=24, x=9, wl=.14, wr=.18, lf=(0, 10), tg=((-2, -30), (-8, -41), (-18, -45), (-27, -41), (-31, -49)), cr=.6, eyes=.2, cards=((-36, -62, 1.4, 0), (-18, -84, 3., 1))), dict(lean=8, x=8, sq=.95, wide=1.03, wl=.02, wr=.10, lf=(0, 0), jaw=.6, eyes=.6, tg=((-3, -27), (-9, -29), (-15, -24), (-18, -16), (-22, -10)), cr=-.3, cards=((-48, -46, 2.2, 0), (-24, -80, 3.8, 1))), dict(lean=-5, x=5, sq=.98, wide=1.01, wl=.04, wr=.0, jaw=.1, tg=None, eyes=.8, brow=1., cr=.2, cards=((-58, -16, 3., 0), (-31, -52, 4.6, 1))), dict(lean=2, x=2, sq=1., wide=1., jaw=.3, eyes=1., brow=.8, cr=-.1, cards=((-62, -2, 3.14, 0), (-38, -18, 5.4, 1))), dict(lean=0, x=1, jaw=.5, tg=((-3, -27), (-7, -28), (-10, -24), (-12, -18), (-12, -12)), chew=.4, brow=.3, cr=0., cards=((-62, -1, 3.14, 0), (-42, -1, 6.2, 1))), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
FLOP = ((-2, -26), (-7, -27), (-12, -22), (-15, -13), (-18, -5))
DT = steps(ZERO, dict(HT[0], cards=()), dict(HT[1], cards=()), dict(lean=3, x=6, sq=1.03, wide=1., wl=.05, wr=.05, lf=(0, 0), jaw=1.3, eyes=1., look=0., brow=-1., tg=FLOP, cr=-.2), dict(lean=-4, sq=1.05, jaw=1.4, wl=.16, wr=.10, cr=.3), dict(lean=3, sq=1.0, wl=.36, wr=.22, gab=(0, 1, .05), cr=.5), dict(lean=-2, sq=.96, wide=1.02, wl=.86, wr=.52, eyes=.6, gab=(0, 5, -.05), cr=.6), dict(lean=2, sq=.90, wide=1.04, wl=1.50, wr=1.06, eyes=.4, gab=(1, 11, .06), cr=.8, jaw=1.2), dict(sq=.80, wide=1.06, wl=1.57, wr=1.55, eyes=.25, gab=(1, 18, .10), jaw=1.), dict(sq=.72, wide=1.08, eyes=.12, gab=(2, 23, .14), cr=1., jaw=.8, cur=.4), dict(sq=.68, gab=(2, 25, .15), jaw=.6, cur=.7, eyes=.06), dict(sq=.67, cur=.8))
def back(k):                                                       # all that it had swallowed, given back
    out = []
    for n in range(9):
        u = k - n * .42
        if u > 0: g = ((n * 5) % 9 - 4.6) / 4.6; out.append((-4 + g * 74 * (1 - math.exp(-u * .42)) - 5, min(-1.6 - (n % 3) * .8, -34 - 33 * u + 6.6 * u * u), n * 1.3 + .7 * min(u, 5.2), n))
    return tuple(out)
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 'cards': back(i - 1.6)})
    if 6 <= i <= 9: dust(f, CX - 6, GROUND - 1, 12, 74, 1.2 - .25 * (i - 6), 6)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'chestcrab', LAMP, OAK
