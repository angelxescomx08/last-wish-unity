"""Pingüino Sargento: half a metre of discipline. The recruit behind him is the whole battalion, and is doing it wrong."""
import kit; CANVAS = (290, 160, 176, 138); kit.canvas(*CANVAS)
from kit import *
COAT = ramp('10132a', '232c50', '3a4878', '5e74a8', '96aed0'); WHITE = ramp('4c5478', '95a0be', 'd2dae6', 'f6f8f8', 'ffffff'); SUN = ramp('6a2a10', 'cc6a18', 'f8a830', 'ffe07a', 'fffbd8'); HAT = ramp('1e2014', '40472a', '6e7a40', 'a0a85c', 'd2d494'); RED = ramp('4a0c1c', 'a82436', 'ea5e50', 'ffb09a'); ICE = ramp('28589a', '64b4e2', 'baeeff', 'ffffff'); DOWN = ramp('2a2838', '565468', '8c8a9c', 'c2c0ca', 'ecebea'); EYE = ramp('5a2408', 'e8a030', 'fff0b8', 'ffffff')
PALETTE = COAT + WHITE + SUN + HAT + RED + ICE + DOWN
#  rot: the whole bird turned about his belly (he slides on it); hd: head place and turn; hat: how far it has left his head, and its turn; s, w: the flipper of the sabre (wrist) and where the blade points; n: the near flipper (elbow, tip); u1, u2: how high each foot is; whis: the whistle swings; kid: the recruit (place, turn, how low his pot, how high his salute)
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., rot=0., hd=(0., 0., 0.), jaw=.25, eyes=.95, brow=.8, hat=(0., 0., 0.), s=(-30., -33.), w=1.18, n=((22., -34.), (12., -21.)), u1=0., u2=0., chest=0., whis=0., kid=(41., 0., 0.), pot=.0, sal=.55, kideye=1., stuck=None, heir=None)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); fl = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=80, dip=.04); tr = about((0, -22), p['rot']); at = lambda q: fl(tr(q)); P = lambda *L: [at(q) for q in L]; gl = lambda a: a + p['rot']; ch = p['chest']
    fluff = .34 * (noise(X * .7, Y * .7, 5) - .5)
    def cap(Q):
        f.form(Q((-15, -66), (-14.6, -76), (-12, -83), (-6, -85), (-3, -82), (1, -86), (7, -83), (9, -75), (10, -66)), HAT, 6, .02, .10); f.stroke(Q((-7, -83), (-5.6, -77), (-6, -73)), HAT[1], .9); f.stroke(Q((-2.6, -82), (-2, -75)), HAT[0], .8); f.stroke(Q((3.4, -83.6), (3.6, -77)), HAT[1], .8)
        f.form(Q((-15.4, -71), (-3, -68.6), (10, -70.6), (10.4, -66), (-3, -64.4), (-15.4, -66.6)), RED, 2, .0, line=HAT[0])
        f.form(Q((-31, -64.6), (-24, -68), (-12, -69), (2, -68.6), (16, -68.6), (25, -65), (21, -63.4), (9, -63), (-6, -62.4), (-20, -62)), HAT, 2.6, .10, line=HAT[0]); f.stroke(Q((-27, -65), (-12, -67), (2, -66.8), (18, -66.6)), HAT[4], .6)
        z = Q((-10, -73))[0]; f.orb(z[0], z[1], 3., 3.3, SUN, .06, line=HAT[0]); f.flat(((np.abs(X - z[0]) < .7) & (np.abs(Y - z[1]) < 2.4)) | ((np.abs(Y - z[1]) < .7) & (np.abs(X - z[0]) < 2.4)), SUN[4])
    # the recruit: all down, a saucepan and good will
    kx, ky, kr = p['kid']; ko = (CX + kx, GROUND + ky); c_, s_ = math.cos(kr), math.sin(kr); K = lambda *L: [(ko[0] + u * c_ - v * s_, min(GROUND + .4, ko[1] + u * s_ + v * c_)) + tuple(z) for u, v, *z in L]
    for u in (-5, 3): f.form(K((u - 5, .4), (u - 4, -2.6), (u + 1, -3.4), (u + 3, .4)), SUN, 2, -.1)
    f.limb(K((8, -17), (13, -12), (14, -6)), (3, 2.8, 1.6), DOWN, -.12, lambda q, d: fluff, n=20)
    f.form(K((-9, -22), (-12, -12), (-10, -3), (-3, -.8), (6, -.8), (12, -3), (16, -1, 1), (13, -10), (9, -22), (0, -27)), DOWN, 7, .06, add=fluff); f.form(K((-9, -19), (-10, -10), (-6, -4), (0, -5), (2, -12), (-1, -19)), WHITE, 5, -.10, line=DOWN[2], add=fluff * .5)
    h = f.form(K((-11, -26), (-10, -33), (-2, -37), (7, -34), (9, -27), (5, -21), (-3, -19), (-9, -21)), COAT, 6, .02); f.form(K((-11, -27), (-9, -32), (-4, -31), (0, -31), (4, -30), (5, -25), (1, -21), (-6, -20.6)), WHITE, 4, .04, cut=h, line=COAT[2])
    for u, w in ((-7, 1.5), (.6, 1.9)):
        z = K((u, -26.6))[0]
        if p['kideye'] > .3: f.flat(np.hypot((X - z[0]) / w, (Y - z[1]) / (2.2 * p['kideye'])) < 1, COAT[0]); f.flat((np.abs(X - z[0] + .5) < .6) & (np.abs(Y - z[1] + 1) < .6), WHITE[4])
        else: f.stroke(K((u - 2, -26.6), (u + 2, -26.6)), COAT[0], .8)
    f.slab(K((-8, -25.6), (-3, -25), (-7.6, -21.8)), SUN, .55)
    if p['heir'] is not None:                                      # the hat outranks everybody: whoever has it, commands
        a, b, c = p['heir']; T = about((-3, -66), c, (a + 3, b + 31.5)); cap(lambda *L: K(*[T(q) for q in L]))
    o = p['pot'] * 6; pr = -.12 + .3 * p['pot'];
    if p['heir'] is None or p['heir'][1] < -8: q0 = (0, -33 + o); T = about(q0, pr); PT = lambda *L: K(*[T(q) for q in L]); f.limb(PT((9, -34 + o), (17, -35 + o), (24, -34 + o)), (1.6, 1.3, 1.6), COAT, .1, n=20); f.form(PT((-11, -32 + o, 1), (-10.6, -40 + o), (-7, -42.6 + o), (6, -42.6 + o), (9.6, -40 + o), (10, -32 + o, 1), (0, -30.4 + o)), COAT, 5, .22); f.stroke(PT((-11, -33 + o), (0, -31.4 + o), (10, -33 + o)), COAT[4], .8); f.stroke(PT((-7.6, -39 + o), (-7.4, -35 + o)), WHITE[3], .7)
    k = p['sal']; f.limb(K((-6, -16), (-13 - 4 * k, -14 - 7 * k), (-9 - 4 * k, -9 - 22 * k)), (3.2, 2.9, 1.5), DOWN, .05, lambda q, d: fluff, n=22)
    # sabre: regulation ice. The far flipper holds it
    s, a = p['s'], p['w']; w_ = at(s); a = gl(a)
    if p['stuck']: w_, a = (CX + p['stuck'][0], GROUND + p['stuck'][1]), p['stuck'][2]
    B = lambda *L: [(w_[0] - u * math.cos(a) - v * math.sin(a), w_[1] - u * math.sin(a) + v * math.cos(a)) + tuple(z) for u, v, *z in L]
    f.form(B((3, -2.6), (16, -3.6), (30, -2.4), (41, 3, 1), (30, 2.8), (16, 1.6), (3, 2.6)), ICE, 2, .16); f.stroke(B((6, .4), (18, -.8), (32, .6)), ICE[3], .6); f.stroke(B((12, 1.6), (13.6, -1.6)), ICE[0], .5); f.stroke(B((23, 1.4), (25, -2)), ICE[0], .5)
    m = tube(B((-4, -.5), (-2, -6), (4, -5)), (1.3, 1.3, 1.3), 24)[0]; f.part(m, SUN, np.full((H, W), .62)); f.limb(B((3.4, -4.6), (3.4, 4.6)), (1.5, 1.5), SUN, .1, n=12)
    A = P((-13, -41), ((-15 + s[0]) / 2 - 3, (-38 + s[1]) / 2 + 4), s); f.limb(A, (6, 5.4, 3.2), COAT, -.10, n=30)
    # feet
    for u, up, lo in ((7, p['u2'], -.12), (-8, p['u1'], .06)):
        z = at((u, 0)); z = (z[0], z[1] - up) if abs(p['rot']) < .5 else at((u + 2, -1)); g = gl(0) * 1.; q = lambda *L: [(z[0] + a * math.cos(g) - b * math.sin(g), min(GROUND + .4, z[1] + a * math.sin(g) + b * math.cos(g))) + tuple(e) for a, b, *e in L]
        f.limb(q((3, -8), (2, -3)), (3.4, 2.8), SUN, lo - .1, n=10); f.form(q((-10, .4, 1), (-7, -2.6), (-1, -4.6), (5, -3), (6.4, .4, 1), (2, -.6), (-1, .4, 1), (-4, -.7)), SUN, 2.4, lo)
        for a in (-5, -1.4): f.stroke(q((a, -2.6), (a - 1.8, -.4)), SUN[1], .5)
    # one barrel, all chest
    body = ring(P((-9, -51), (-18 - 2 * ch, -42 - ch), (-23 - 2.4 * ch, -29), (-22 - ch, -15), (-14, -5), (0, -2.6), (11, -4), (24, -1, 1), (20, -13), (21, -27), (17, -41), (10, -51), (0, -55))); v = relief(body, 13); f.part(body, COAT, v + .03 + .08 * (noise(X * .5, Y * .3, 7) - .5), line=COAT[0])
    b_ = f.form(P((-9, -49), (-16 - 2 * ch, -41 - ch), (-21 - 2.4 * ch, -29), (-20 - ch, -15.6), (-13, -6.6), (-4, -5), (3, -10), (7, -21), (6, -34), (1, -44), (-3, -50)), WHITE, 13, .10, cut=body, line=COAT[1]); dy = np.array(at((-10, -47))); z = np.hypot((X - dy[0]) / 13, (Y - dy[1]) / 10); f.ink(b_ & (z < 1), SUN, .98 - .55 * z); f.ink(b_ & (z >= 1) & (z < 1.25) & CHECK, SUN, .8)
    for a, b, c in (((-15, -13), (-9, -9.6), (-2, -10)), ((-12, -33), (-9, -31.4), (-6, -33))): f.stroke(P(a, b, c), WHITE[1], .6)
    # what he has been given, and the whistle
    for u, r in ((-7.4, RED), (-1.6, COAT), (4., SUN)):
        q = P((u - 2, -37), (u + 2.4, -37.4), (u + 2.2, -32), (u + .2, -30.6), (u - 1.8, -31.6)); f.slab(q, r, .6, .2, line=COAT[0]); f.stroke([((q[0][0] + q[1][0]) / 2, q[0][1]), q[3]], WHITE[3], .45); z = P((u + .2, -28.4))[0]; f.orb(z[0], z[1], 2.5, 2.5, SUN, .14, line=SUN[0]); f.flat((np.abs(X - z[0] + .4) < .7) & (np.abs(Y - z[1] + .4) < .7), SUN[4])
    ws = 4 * p['whis']; f.stroke(P((-13, -47), (-18, -36), (-16.6 + ws * .5, -24)), RED[1], .8); f.stroke(P((-4, -48), (-9, -37), (-15.6 + ws * .5, -24)), RED[2], .7); z = P((-16 + ws, -21))[0]; f.orb(z[0], z[1], 3., 2.7, SUN, .1, line=SUN[0]); f.slab([(z[0] - 5.6, z[1] - 2.6), (z[0] - .6, z[1] - 2.8), (z[0] - .6, z[1] - .4), (z[0] - 5.6, z[1] - .6)], SUN, .8, line=SUN[0]); f.flat((np.abs(X - z[0] - .2) < .8) & (np.abs(Y - z[1]) < .8), SUN[0])
    # head
    hx_, hy_, r = p['hd']; T = about((-3, -52), r, (hx_, hy_)); K = lambda *L: P(*[T(q) for q in L]); j = p['jaw']; J = about((-13, -56), -j * .75); M = lambda *L: K(*[J(q) for q in L])
    f.form(M((-10, -57), (-18, -55.6), (-26, -52.6), (-27, -51.4), (-20, -51), (-11, -51.6)), SUN, 2.4, -.12)
    if j > .15: f.flat(ring(K((-10, -57.6), (-22, -56)) + M((-22, -54.4), (-11, -53.6))), RED[0]); f.form(M((-11, -55), (-16, -56.6), (-21, -55), (-17, -53.8)), RED, 2, .2, line=RED[1])
    h = f.form(K((-15, -55), (-16, -61), (-11, -67), (-2, -69), (6, -66), (10, -59), (9, -51), (3, -47), (-6, -47), (-12, -50)), COAT, 8, .05)
    f.form(K((3, -58), (7, -60), (8, -54), (4, -47), (-1, -46), (0, -51)), SUN, 3, .06, cut=h, line=SUN[1])
    f.form(K((-11, -61), (-17, -61.6), (-25, -59), (-30, -55), (-30.4, -52, 1), (-25, -54.6), (-18, -56), (-11, -56)), SUN, 3, .04); f.stroke(K((-13, -60), (-19, -60.4), (-25, -58)), SUN[4], .7); z = K((-19, -58.6))[0]; f.flat((np.abs(X - z[0]) < 1.1) & (np.abs(Y - z[1]) < .6), SUN[0])
    for e, w, sl in ((-11.8, 2.6, .5), (-3.2, 3.9, -.42)):
        z = K((e, -60.6))[0]; f.flat((np.hypot((X - z[0]) / (w + 1), (Y - z[1]) / (1.6 + 2.6 * min(1, p['eyes']))) < 1) & (h | body), COAT[0] if p['eyes'] > .1 else COAT[2])
        if p['eyes'] > .1: f.eye(z[0], z[1], w, 3.9, EYE, p['eyes'], sl * (.4 + .6 * p['brow']), COAT[0], look=(-.7, .2), cut=h); f.flat((np.hypot(X - z[0] + .9, Y - z[1] - .2) < 1.1) & h, COAT[0])
        else: f.stroke(K((e - w, -60.8), (e, -59.2), (e + w, -60.4)), COAT[0], .9)
    # hat of whoever gives the orders: the brim is wider than he is
    if p['hat'] is not None:
        a, b, c = p['hat']; T2 = about((-3, -66), c - .10, (a + 1, b - 3.6)); Q = lambda *L: K(*[T2(q) for q in L])
        cap(Q)
    for e, k in ((-12, .7), (-4, 1.)):                             # eyebrows with a rank of their own
        b = p['brow'] * 1.6; q = K((e - 4.4 * k, -62.6 + b), (e, -65.6 + b * .2), (e + 6 * k, -65.4 - b * .4), (e + (13 if k == 1 else 7) * k, -64 - b * .4, 1), (e + 6 * k, -63 - b * .4), (e + 0, -63 + b * .4)); f.form(q, SUN, 2, .16, line=COAT[0])
    # near flipper with its stripes
    e, t = p['n']; A = P((9, -45), e, t); f.limb(A, (6.6, 6.4, 3), COAT, .10, n=34)
    for v in (.26, .37, .48): z, z2 = curve(A, v), curve(A, v + .06); d = math.atan2(z2[1] - z[1], z2[0] - z[0]); n = (-math.sin(d), math.cos(d)); u = (math.cos(d), math.sin(d)); f.stroke([(z[0] + n[0] * 4.6, z[1] + n[1] * 4.6), (z[0] + u[0] * 3, z[1] + u[1] * 3), (z[0] - n[0] * 4.6, z[1] - n[1] * 4.6)], SUN[2], .75)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); a = max(0., math.sin(tau * 2 * t)) ** 1.5; c = max(0., -math.sin(tau * 2 * t)) ** 1.5; bark = {4: .5, 5: .95, 6: .7, 7: .3, 16: .5, 17: .95, 18: .7, 19: .3}.get(i, 0.)          # one, two; one, two: he marks time and shouts it
    f = figure(sq=1 + .012 * (a + c) - .012 * (i in (6, 12, 18)), lean=1.2 * (a - c), u1=5 * a, u2=5 * c, chest=.35 * bark + .12 * b, hd=(0 - .8 * bark, -.8 * (a + c), .10 * bark), jaw=.25 + .8 * bark, eyes={9: .5, 10: .08, 11: .6}.get(i, .95), brow=.8 + .4 * bark, hat=(0, -1.2 * bark, .03 * l2), s=(-30 + .4 * l, -33 - 1.2 * (a + c)), w=1.18 + .05 * l2 - .10 * bark, n=((22 + .5 * a, -34 - .8 * a), (12, -21 - .6 * a)), whis=.8 * l3 + .5 * (a - c),
        kid=(41, -3.4 * max(0., math.sin(tau * (2 * t - .30))) ** 2, .06 * l3), pot={5: .3, 6: .9, 7: 1.15, 8: 1.2, 9: 1.2, 10: 1.15, 11: .8, 12: .35}.get(i, 0.), sal={6: .2, 7: 0., 8: .1, 9: .4, 10: .9, 11: 1.1, 12: .9, 13: .7}.get(i, .55), kideye={18: .2, 19: .2}.get(i, 1.))
    return f
AT = steps(BASE, None, dict(lean=3, sq=1.02, chest=1., jaw=.05, s=(-27, -40), w=1.55, hd=(0, -1, .08), kid=(41, 0, 0.), sal=1., whis=.4), dict(lean=8, sq=.97, chest=1.3, s=(-17, -60), w=2.1, hd=(1, 0, .12), n=((23, -38), (18, -24)), u1=5, brow=1.1, sal=.9, pot=.2, whis=-1.), dict(lean=13, sq=.93, wide=1.03, s=(-9, -68), w=2.65, hd=(1, 1, .16), n=((25, -42), (26, -29)), u1=10, jaw=.2, brow=1.3, whis=-1.6, pot=.4, sal=.7),
    dict(x=-28, y=12, lean=-9, sq=1.07, wide=.98, chest=.6, s=(-30, -66), w=1.05, hd=(-2, -2, .05), jaw=1.05, n=((22, -50), (34, -52)), u1=4, u2=-3, hat=(3, -6, .14), whis=2.2, kid=(41, -7, .05), pot=.1, sal=1.2), dict(x=-50, y=0, lean=-20, sq=.90, wide=1.05, s=(-43, -29), w=-.10, hd=(-3, 2, -.04), jaw=1.15, brow=1.4, n=((24, -46), (36, -40)), u1=0, u2=6, hat=(2, 1, .03), whis=-1.6, kid=(41, 0, .12), kideye=0., pot=.9, sal=0.), dict(lean=-17, sq=.93, jaw=.5, s=(-41, -27), w=-.2, u2=2, whis=.8, pot=1.1, kideye=1.),
    dict(x=-32, y=7, lean=-6, sq=1., wide=1., s=(-34, -36), w=.5, hd=(-1, 0, 0.), jaw=.2, n=((23, -40), (26, -28)), u1=3, u2=2, hat=(0, -2, .05), whis=-1., pot=.8, sal=.3, brow=.9), dict(x=-14, y=3, lean=0, s=(-31, -35), w=.95, hd=(0, 0, 0.), u1=5, u2=0, n=((22, -35), (15, -22)), hat=(0, 0, 0.), whis=.8, pot=.3, sal=.6, chest=.2), dict(new=1, x=-3, sq=.985, w=1.12, whis=-.4, jaw=.1))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: dust(f, CX + 2, GROUND - 1, 7, 22, .8, 2, WHITE[1:])
    if i in (4, 5):
        lit, light = f.lit.copy(), f.light.copy()
        if i == 4: sweep(f, CX - 44, GROUND - 58, 50, 5.6, 3.9, 9, .9, FROST)
        else: sweep(f, CX - 60, GROUND - 46, 62, 4.7, 2.85, 15, 1., FROST)
        f.lit = np.where(f.solid, lit, f.lit); f.light = np.where(f.solid[..., None], light, f.light)
    if i == 5: f.glow(blast(CX - 134, GROUND - 26, 18, 1., 3) * (~f.solid), FROST); dust(f, CX - 66, GROUND - 1, 8, 30, .9, 3, WHITE[1:]); sparks(f, [(CX - 134 + 25 * math.cos(k * 1.1 + 2), GROUND - 26 + 22 * math.sin(k * 1.1 + 2), 1.2) for k in range(6)], FROST)
    if i == 6: f.glow(blast(CX - 134, GROUND - 26, 16, .36, 4) * (~f.solid), FROST); dust(f, CX - 66, GROUND - 2, 7, 34, .6, 3, WHITE[1:])
    return f
BELLY = dict(rot=-1.42, hd=(1., 1., 1.32), s=(-12., -66.), w=1.42, n=((19., -30.), (16., -12.)), jaw=0., brow=.3, eyes=.6, chest=-.3, sq=1., lean=0.)
CT = steps(BASE, None, dict(sq=.92, wide=1.03, lean=-3, jaw=.05, s=(-29, -31), w=1., hat=(0, 1, 0.), sal=.9), dict(x=-6, y=11, rot=-.55, hd=(0, 0, .5), sq=1.04, wide=1., s=(-22, -52), w=1.35, n=((21, -38), (22, -22)), hat=(0, -4, .05), jaw=0., eyes=.8, whis=1.5), dict(BELLY, x=-10, y=7, rot=-1.15, hd=(1, 1, 1.1), hat=(1, -3, .08), whis=1.), dict(BELLY, x=-20, y=1, hat=(0, 0, 0.), kid=(43, -6, -.7), pot=.5, sal=1.2), dict(x=-34, y=1, eyes=.35, whis=0., kid=(50, -11, -1.42), pot=.9, kideye=0., sal=0.), dict(x=-44, y=1, eyes=.25, hd=(1, 0, 1.36)), dict(x=-37, eyes=.3, kideye=1., pot=.5), dict(x=-21, y=1, eyes=.6, kid=(48, -6, -.8)), dict(x=-9, y=9, rot=-.7, hd=(0, 0, .62), s=(-22, -52), w=1.3, n=((21, -38), (22, -22)), hat=(0, -4, .05), eyes=.9, kid=(43, 0, -.1), pot=.2, sal=.3), dict(new=1, x=-2, sq=.94, wide=1.03, jaw=0., chest=.8, hd=(0, 0, .06), whis=-1., sal=.8, pot=.1), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); o = ~f.solid
    if 4 <= i <= 8:                                                # the ice opens in front of him like a wave, and salutes
        x = CX + (0, 0, 0, 0, -20, -34, -44, -37, -21)[i]; k = (0, 0, 0, 0, .7, 1., 1., .8, .4)[i]; g = GROUND + 1
        f.glow(np.where(o & (Y < g) & (Y > g - 2.4) & (X > x - 30) & (X < CX + 46), .55 * k * (.6 + .6 * noise(X * .2 + i, X * 0, 5)), 0), FROST)
        for h, w, d in ((30, 15, 0), (22, 12, 9), (15, 10, 17)): u = (X - (x - 44 - d)) / w; v = (g - Y) / (h * k); f.glow(np.where(o & (v > 0) & (v < 1) & (u > -1 + v * .4) & (u < 1 - 1.5 * np.clip(v, 0, 1) ** .7), k * (.95 - .6 * v + .25 * (noise(X * .5, Y * .3 + i, 6) - .5)) * (.65 + .35 * (d == 0)), 0), FROST)
        sparks(f, [(x - 40 - 7 * (j % 5) + 3 * i % 5, GROUND - 14 - (j * 13 + i * 7) % 40, 1.2 if (j + i) % 2 else .8) for j in range(9)], FROST); f.smoke([(x + 22 + 9 * j, GROUND - 3 - 2 * (j % 2), (6 - .9 * j) * k, 1.) for j in range(4)], WHITE[1:], seed=4)
    if i in (3, 10): dust(f, CX - 8, GROUND - 1, 7, 26, .7, 4, WHITE[1:])
    return f
HT = steps(BASE, dict(x=8, lean=15, sq=.97, hd=(3, -1, .35), jaw=1.1, eyes=.1, brow=-.6, hat=(5, -14, .4), s=(-27, -48), w=1.9, n=((22, -52), (32, -60)), u1=7, u2=0, whis=-2.5, kid=(42, -5, .1), sal=0., pot=0.), dict(x=13, lean=20, sq=.94, hd=(4, 0, .5), hat=(9, -21, .8), s=(-24, -54), w=2.3, u1=10, n=((23, -56), (34, -66)), whis=-3, kid=(45, -8, .2)), dict(x=10, lean=8, sq=.96, hd=(1, 1, .1), jaw=.6, eyes=.6, brow=-.2, hat=(3, -12, .3), s=(-29, -38), w=1.5, u1=0, n=((23, -40), (24, -28)), whis=1.5, kid=(44, 0, .05), pot=.6), dict(x=6, lean=0, sq=.96, hd=(0, 1, -.06), jaw=.1, eyes=.9, brow=1.2, hat=(1, 5, -.12), s=(-30, -34), w=1.25, n=((22, -35), (13, -22)), whis=-1., pot=.3, sal=.5, kid=(42, 0, 0.)), dict(new=1, x=3, chest=.5, jaw=.8, brow=1.3, hat=(0, 2, -.04), sal=1.1), dict(new=1, x=1, chest=.3, jaw=.5, brow=1.1, sal=.9), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
STUCK = (-88., -34., -1.70)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], hat=(0, 0, .05), stuck=(-62, -66, -1.0)), dict(new=1, x=5, sq=1.03, chest=1., lean=1, hd=(0, -1, .06), jaw=0., eyes=.8, brow=.2, stuck=STUCK, s=(-22, -26), n=((25, -56), (9, -62)), sal=.55), dict(eyes=.35, sq=1.04, sal=1.), dict(eyes=.05, rot=-.12, sal=1.1), dict(x=0, rot=-.55, y=2, hat=(3, -8, .2), n=((22, -40), (14, -24)), kid=(41, -3, 0.)), dict(x=-6, rot=-1.15, y=6, hat=None, heir=(-6, -24, -.5), pot=0.), dict(x=-10, rot=-1.50, y=4, sq=1., hd=(0, 0, .2), heir=(-1, -10, -.2), kid=(38, 0, 0.), sal=.8), dict(y=3, heir=(0, 1, 0.), kid=(35, 0, -.05), sal=.6), dict(heir=(0, 3, .06), kid=(33, 0, 0.), sal=.9), dict(sal=1.1, heir=(0, 2, .03)), dict(sal=1.1))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (3, 4): dust(f, CX - 84, GROUND - 1, 5, 9, .5, 4, WHITE[1:])
    if i in (8, 9): dust(f, CX - 30, GROUND - 2, 10, 40, 1. if i == 8 else .6, 4, WHITE[1:])
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'walrus', FROST, COAT
