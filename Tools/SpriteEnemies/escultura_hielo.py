"""Escultura Inacabada: the sculptor went out for a chisel and never came back. She found the chisel, and is seeing to the hand herself."""
import kit; CANVAS = (276, 158, 170, 138); kit.canvas(*CANVAS)
from kit import *
ICE = ramp('0c2946', '1b5a84', '3a98c0', '7fcfe2', 'c6f1f4', 'ffffff'); STEEL = ramp('20283c', '5e7088', 'aebccb', 'f0f8fa'); WOOD = ramp('24141a', '633824', 'a86a34', 'e2a65c'); CLOTH = ramp('3c2010', '8a5418', 'cf9430', 'f4d070'); CHALK = ramp('8a2438', 'e2505a'); EYE = ramp('74143a', 'e64a62', 'ffa294', 'fff2e6'); PIT = ramp('071428', '0f2c4a')
PALETTE = ICE + STEEL + WOOD + CLOTH + CHALK + PIT
#  tilt: how the block rocks on its edge; tw: how the trunk turns over the hips; head: place and turn; e1, l1, r1: elbow, lump and turn of the arm without a hand; e2, h2, ch: elbow, hand and angle of the chisel (0 right, pi left); tool: 0 she holds the chisel, 1 the rag; crack; melt: how far she has run
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., tilt=0., tw=0., head=(0., 0., 0.), e1=(-23., -53.), l1=(-35., -66.), r1=-.15, e2=(15., -47.), h2=(-6., -50.), ch=3.62, tool=0, rag=0., eyes=.7, jaw=0., glint=-1., crack=0, melt=0., bits=(), lump=1., hold=1)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); ml = p['melt']; b0 = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=90, dip=.05); tz = about((26 if p['tilt'] > 0 else -26, 0), p['tilt']); at = lambda q: b0(tz(q)); P = lambda *L: [at(q) for q in L]; T = lambda q: (q[0] + p['tw'] * max(0, (-q[1] - 36) / 34) ** 1.3, q[1]) + tuple(q[2:]); D = lambda *L: P(*[T(q) for q in L])
    ox, oy = at((0, -40)); clear = .10 * np.sin((X - ox) * .30 + (Y - oy) * .52 + 2.2 * noise(X * .09, Y * .09, 3)) + .09 * (noise((X - ox) * .5, (Y - oy) * .18, 8) - .5)          # what is seen inside
    if p['glint'] >= 0: clear = clear + np.exp(-(((X + Y * .7) - (CX - 90 + 130 * p['glint'])) / 5) ** 2) * .55
    def smooth(L, lo=0., R=6., cut=None): m = ring(L) & (Y < GROUND + .4); m = m if cut is None else m & cut; f.part(m, ICE, relief(m, R) + clear + lo, line=ICE[0]); return m
    def rough(L, v): m = poly(L) & (Y < GROUND + .4); e = m & ~(np.roll(m, 1, 0) & np.roll(m, 1, 1)); f.part(m, ICE, v + clear * .9 + .10 * (noise(X * .23, Y * .23, 12) - .5), line=ICE[1]); f.flat(e, ICE[4 if v > .3 else 3]); return m          # a face of the block as the saw left it
    def lineof(L, c, w=.6, inside=None): f.stroke(L, c, w, inside=inside)
    def arm(L, wd, lo):
        wd = [w * (1 - .5 * min(1, ml)) for w in wd]; m, v, q, d = tube(L, wd, 40); m &= Y < GROUND + .4; f.part(m, ICE, v + clear * .8 + lo, line=ICE[0]); f.stroke([(x - 1, y - w * .45) for (x, y), w in zip(L[:-1], wd)], ICE[5], .55, inside=m); return m
    # the arm that ends in a lump: he had only got as far as drawing the fingers on it
    def lump():
        a = D((-7, -65))[0]; e = at(p['e1']); o = at(p['l1']); arm([a, ((a[0] + e[0]) / 2, (a[1] + e[1]) / 2 + 1.6), e, ((e[0] + o[0]) / 2, (e[1] + o[1]) / 2 + .6), o], (4.8, 4.2, 3.8, 3.4, 3.4), -.08)
        g = about((0, 0), p['r1'], o, p['lump']); Q = lambda *L: [g(q) for q in L]; rough(Q((-9, -6), (-3, -10.6), (8, -8.6), (3, -4)), .84); rough(Q((3, -4), (8, -8.6), (9.4, 4), (4, 8.6)), .24); m = rough(Q((-9, -6), (3, -4), (4, 8.6), (-7.6, 7)), .55)
        for x in (-6.4, -3.6, -.8): lineof(Q((x, -4.4), (x + .5, 1.6)), CHALK[1], .5, m)
        lineof(Q((-7, 2.6), (2.6, 3.6)), CHALK[1], .5, m)
    if ml > .5: f.ink((np.hypot((X - CX - p['x']) / (26 + 34 * ml), (Y - GROUND + 1.8) / 3.) < 1) & (Y < GROUND + .4), ICE, .50 + .18 * np.sin(X * .27) + .2 * (Y < GROUND - 2.4))
    if p['lump'] > .1: lump()
    # the block, as it came from the lake: five faces and the marks of the claw chisel
    B = dict(a=(-25, 0), b=(-29, -13), c=(-26, -28), d=(-16, -35), e=(5, -37), g=(23, -33), h=(31, -19), i=(28, 0), j=(-11, 0), k=(-13, -23), l=(11, -26), m=(15, 0)); W_ = lambda s: P(*[B[k] for k in s])
    rough(W_('mlghi'), .20); rough(W_('jklm'), .38); rough(W_('abckj'), .58); rough(W_('cdelk'), .84); rough(W_('egl'), .64)
    blk = poly(W_('abcdeghi')) & (Y < GROUND + .4)
    for x, y, n, a in ((-22, -18, 7, .9), (-19, -16, 7, .9), (-16, -13, 6, .9), (-6, -17, 8, 1.3), (-2, -16, 8, 1.3), (2, -15, 7, 1.3), (6, -14, 6, 1.3), (-8, -6, 5, 1.2), (20, -22, 6, 1.9), (23, -20, 6, 1.9), (26, -15, 5, 1.9)): q = P((x, y), (x + n * math.cos(a), y + n * math.sin(a))); lineof(q, ICE[1], .5, blk); lineof([(u + 1, v) for u, v in q], ICE[4 if x < 12 else 3], .45, blk)
    lineof(P((-24, -8), (-12, -5), (2, -6), (13, -4)), CHALK[1], .5, blk & (X.astype(int) % 5 < 3)); lineof(P((3, -12), (3, -20)), CHALK[1], .5, blk); lineof(P((0, -20), (6, -20.4)), CHALK[1], .5, blk)          # his measures, in red chalk
    # the skirt comes out of the block fold by fold
    m = smooth(D((-7, -52), (-11, -43), (-18, -33), (-21, -26), (-13, -23.6), (-3, -25), (6, -23), (14, -27), (19, -34), (13, -44), (8, -52)), .02, 8)
    for a, b, c in (((-4, -50), (-9, -40), (-16, -27)), ((-1, -50), (-3, -39), (-7, -25)), ((3, -50), (4, -39), (3, -25)), ((6, -50), (10, -41), (12, -28))): L = D(a, b, c); lineof(L, ICE[1], .9, m); lineof([(x + 1.6, y) for x, y in L], ICE[5], .6, m)
    # trunk: a tunic caught at one shoulder, a sash
    m = smooth(D((-9, -67), (-12.4, -60), (-7, -51), (-7, -48), (8, -48), (8.6, -52), (12, -60), (10, -67.4), (3, -70), (-3, -70)), .05, 7)
    for L in (((9, -68), (3, -60), (-7, -53)), ((10, -64), (5, -57), (-2, -51)), ((3, -69), (-3, -62), (-10, -58))): lineof(D(*L), ICE[1], .8, m); lineof([(x + .4, y + 1.6) for x, y in D(*L)], ICE[5], .5, m)
    m = smooth(D((-8.4, -52), (0, -50.6), (9, -52), (9, -47.6), (0, -46), (-8.6, -47.4)), .12, 2)
    # his apron, left hanging on the corner
    if p['rag'] < .5:
        m = f.form(P((13, -34), (22, -36), (30, -29), (32, -15), (28, -8, 1), (25, -13), (20, -9, 1), (15, -17), (14, -26)), CLOTH, 4, .02, .2); lineof(P((18, -33), (20, -22), (20, -12)), CLOTH[1], .8, m); lineof(P((25, -32), (27, -22), (27, -12)), CLOTH[1], .8, m); f.slab(P((17, -26), (24, -26), (24, -18), (17, -18)), CLOTH, .72); lineof(P((17, -26), (24, -26)), CLOTH[0], .6); lineof(P((19.6, -30), (19.6, -26)), WOOD[3], 1.); lineof(P((22, -29), (22, -26)), STEEL[2], 1.)
    if p['tool'] == 1: a = P((-2, -37), (2, -28)); f.limb(P((0, -47), (0, -40)), (1.9, 1.7), WOOD, .1, n=12); f.limb(P((0, -40), (0, -34)), (1.3, 1.2), STEEL, .1, n=10)          # driven into the block, where it always was
    # head: the face finished, the bun still a cube
    hx_, hy_, r = p['head']; nk = D((-4 + hx_, -73 + hy_))[0]; r += p['lean'] * .013 + p['tw'] * .012; kx, ky = p['wide'] ** .5, 1 - .42 * min(1, ml); cr, sr = math.cos(r), math.sin(r); K = lambda *L: [(nk[0] + (q[0] + 4) * kx * cr - (q[1] + 73) * ky * sr, min(GROUND + .4, nk[1] + (q[0] + 4) * kx * sr + (q[1] + 73) * ky * cr)) for q in L]; arm([D((-1, -66))[0], K((-3.4, -72))[0], K((-5, -78))[0]], (4.4, 3.6, 3.8), -.12)
    rough(K((-1, -94), (6, -97.6), (14.6, -94), (7, -90)), .86); rough(K((7, -90), (14.6, -94), (15, -82), (8.4, -77)), .22); rough(K((-1, -94), (7, -90), (8.4, -77), (0, -79)), .5); lineof(K((2, -89), (5.4, -81)), CHALK[1], .5); lineof(K((5.4, -88), (1.6, -82)), CHALK[1], .5)
    j = p['jaw'] * 5; h = smooth(K((-15.4, -89), (-16.4, -84.6), (-19, -81.4), (-16, -79.6), (-15.4, -76 + j * .6), (-11, -72.6 + j), (-5, -74 + j * .5), (-1, -80), (-1, -89), (-8, -94)), .12, 6)
    if j > .7: f.flat(ring(K((-14.6, -77.4), (-10.6, -78), (-8.6, -76.6), (-10.4, -74.4 + j * .8), (-13.6, -75 + j * .7))) & h, PIT[0])
    else: lineof(K((-14.4, -76.4), (-11.6, -76.8), (-9, -75.8)), PIT[1], .8, h)
    for x, w in ((-13.2, 2.), (-6.6, 2.9)):
        q = K((x, -84))[0]
        if p['eyes'] <= .12: lineof(K((x - w - .4, -84.4), (x, -83), (x + w + .4, -84.4)), PIT[0], .8, h); lineof(K((x - w - .6, -87), (x, -88.4), (x + w + 1, -87)), ICE[1], .8, h); continue
        f.flat((np.hypot((X - q[0]) / (w + .7), (Y - q[1]) / 2.4) < 1) & h, PIT[0])
        f.eye(q[0], q[1], w, 2.4, EYE, p['eyes'], -.05 + r, PIT[0], look=(-.7, .3), cut=h)
        lineof(K((x - w - .6, -87), (x, -88.4), (x + w + 1, -87)), ICE[1], .8, h)
    m = smooth(K((-15.6, -86), (-14, -92), (-8, -96.6), (0, -96), (3, -90), (1.4, -80), (-1.4, -78), (-1.6, -86), (-6, -90.6), (-11, -90)), .08, 4)
    for L in (((-13.6, -90), (-8, -94), (0, -93)), ((-11, -90.6), (-5, -92), (.6, -88)), ((-3, -89), (0, -86), (0, -80))): lineof(K(*L), ICE[1], .7, m); lineof([(x, y - 1.3) for x, y in K(*L)], ICE[5], .5, m)
    # the arm she does have
    a, e, o = D((9, -65))[0], at(p['e2']), at(p['h2']); u = p['ch']; c, s = math.cos(u), math.sin(u); Q = lambda *L: [(o[0] + q * c - v * s, o[1] + q * s + v * c) for q, v in L]
    if p['tool'] == 0 and p['hold']: f.part(poly(Q((6, -1.7), (15, -1.7), (21, -3.4), (22.4, 3.4), (15, 1.7), (6, 1.7))) & (Y < GROUND + .4), STEEL, .50 + .30 * ((-(X - o[0]) * s + (Y - o[1]) * c) * (1 if c < 0 else -1) > 0), line=STEEL[0]); f.limb(Q((-13, 0), (-3, 0), (7, 0)), (3.4, 2.6, 2.2), WOOD, .08, n=18, line=WOOD[0]); f.limb(Q((-14.6, 0), (-12.6, 0)), (3.6, 3.6), WOOD, -.14, n=6, line=WOOD[0])
    if p['tool'] == 1 and p['rag'] > .5: f.form(Q((-8, -5), (0, -8), (9, -6), (11, 2), (7, 9), (1, 6), (-4, 10), (-8, 4)), CLOTH, 4, .06, .3); lineof(Q((-5, -3), (1, 0), (8, -3)), CLOTH[0], .7); lineof(Q((-5, 5), (0, 2), (6, 5)), CLOTH[1], .8)
    arm([a, ((a[0] + e[0]) / 2 + 1, (a[1] + e[1]) / 2), e, ((e[0] + o[0]) / 2, (e[1] + o[1]) / 2 + .8), o], (5., 4.4, 3.8, 3.2, 2.6), .05); q = a; m = smooth([(q[0] - 5, q[1] - 4), (q[0] + 3, q[1] - 6), (q[0] + 6.4, q[1]), (q[0] + 5, q[1] + 7), (q[0] - 3, q[1] + 6)], .10, 3); lineof([(q[0] - 1, q[1] - 4), (q[0] + 2, q[1] + 5)], ICE[1], .7, m)
    v = math.atan2(o[1] - e[1], o[0] - e[0]); c, s = math.cos(v), math.sin(v); g = lambda *L: [(o[0] + q * c - w * s, o[1] + q * s + w * c) for q, w in L]; smooth(g((-2, -3), (4, -3.6), (7, -1), (6, 3.4), (0, 3.6)), .12, 2)
    for k in range(3): lineof(g((3.4, -2.4 + 2 * k), (6.6, -2 + 2 * k)), ICE[1], .5)
    CR = (((-8, -66), (-4, -60), (-8, -55), (-1, -50)), ((6, -62), (2, -56), (6, -50)), ((-14, -30), (-8, -20), (-12, -10)), ((8, -32), (12, -20), (6, -10)), ((-12, -88), (-8, -82), (-10, -77)))
    for L in CR[:p['crack']]: L = D(*L); [f.stroke([a, b], ICE[5], .7, n=14) for a, b in zip(L, L[1:])]; [f.stroke([(a[0] + 1, a[1]), (b[0] + 1, b[1])], ICE[0], .5, n=14) for a, b in zip(L, L[1:])]
    if ml > .05:                                                   # she runs: every edge lets go of a drop
        s0 = f.solid.copy(); xi = X.astype(int); d = np.clip(9 * ml * (noise(X * .42, X * 0, 5) - .35), 0, 9); yi = np.clip((Y - d).astype(int), 0, H - 1); g = s0[yi, xi] & ~s0 & (Y < GROUND + .4); f.ink(g, ICE, .66 - .05 * d)
    for x, y, z in p['bits']: q = (CX + x, min(GROUND - z * .6, GROUND + y)); f.part(poly([(q[0] - z, q[1] + z * .5), (q[0] - z * .3, q[1] - z), (q[0] + z, q[1] - z * .2), (q[0] + z * .4, q[1] + z * .7)]) & (Y < GROUND + .4), ICE, .75 - .1 * (Y - q[1]), line=ICE[0])
    f.p = p; return f
def idle(i):                                                       # she looks at it from one side, from the other; two taps with the chisel, and a chip less of ice
    t, b, l, l2, l3 = sway(i); tp = {12: .4, 13: 1., 14: .35, 15: 1., 16: .5, 17: .2}.get(i, 0); B = {13: ((-36, -78, 1.8),), 14: ((-41, -83, 1.8),), 15: ((-46, -72, 1.8), (-33, -79, 1.5)), 16: ((-50, -48, 1.8), (-36, -84, 1.5)), 17: ((-52, -14, 1.8), (-39, -66, 1.5)), 18: ((-53, -1, 1.6), (-41, -36, 1.5)), 19: ((-53, -1, 1.2), (-42, -4, 1.4)), 20: ((-42, -1, 1.2),)}.get(i, ())
    return figure(tw=.9 * l2, sq=1 + .006 * b, head=(.5 * l2 - 1.2 * tp, -.5 * b + .6 * tp, .05 * l3 - .10 * tp + (.10 if 19 <= i <= 22 else 0)), e1=(-23 + .4 * l, -53 - .6 * b), l1=(-35 + .5 * l2, -66 - .9 * b), r1=-.15 + .14 * l3 + (.12 if 18 <= i <= 21 else 0), e2=(15 - 2 * tp, -47 - .4 * b), h2=(-6 - 5 * tp + .5 * l2, -50 - 3 * tp - .5 * b), ch=3.62 + .10 * tp, eyes={4: .4, 5: .1, 6: .5}.get(i, .7), bits=B, glint=(i - 19) / 5 if 20 <= i else -1.)
AT = steps(BASE, None, dict(lean=4, tw=3, head=(1, 0, .06), e1=(-24, -50), l1=(-37, -60), r1=-.3, e2=(21, -54), h2=(12, -62), ch=3.50, eyes=.85), dict(lean=8, tw=7, tilt=.05, head=(2, 0, .10), e1=(-22, -52), l1=(-36, -55), r1=-.5, e2=(29, -60), h2=(33, -76), ch=4.25, eyes=1.), dict(lean=12, tw=11, tilt=.12, x=2, head=(2, 1, .14), e1=(-20, -54), l1=(-34, -52), r1=-.7, e2=(33, -66), h2=(33, -86), ch=4.45, jaw=.4, eyes=1.1),
    dict(lean=-9, tw=-6, tilt=-.10, x=-22, y=5, head=(-2, 0, -.08), e1=(-18, -42), l1=(-26, -34), r1=.5, e2=(-6, -60), h2=(-36, -66), ch=3.10, jaw=1., bits=((22, -8, 2.), (32, -14, 1.6))), dict(lean=-15, tw=-11, tilt=-.04, x=-34, y=0, head=(-3, 2, -.16), e1=(-10, -46), l1=(0, -34), r1=1., e2=(-22, -56), h2=(-50, -47), ch=2.80, jaw=1.15, eyes=1.2, bits=((14, -1, 2.), (34, -2, 1.6), (-8, -24, 1.6))), dict(lean=-14, tw=-11, h2=(-48, -45), ch=2.74, jaw=.6, bits=((-12, -1, 1.6), (36, -1, 1.6))),
    dict(lean=-4, tw=-4, x=-20, tilt=0., head=(-1, 1, -.06), e1=(-20, -46), l1=(-28, -48), r1=.3, e2=(-2, -52), h2=(-26, -54), ch=3.0, jaw=0., eyes=.9, bits=()), dict(lean=2, tw=1, x=-8, tilt=.03, head=(0, 0, .02), e1=(-23, -51), l1=(-34, -61), r1=0., e2=(12, -48), h2=(-10, -51), ch=3.4, eyes=.75), dict(lean=.4, x=-1, tilt=0., tw=.4, e1=(-23, -53), l1=(-35, -65), r1=-.12, e2=(15, -47), h2=(-6.4, -50), ch=3.58, eyes=.7))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i in (4, 5): [sweep(f, CX - (54 if i == 4 else 70), GROUND - 44, 50 - 6 * k, *((4.1, 3.35) if i == 4 else (3.9, 2.9)), 3.2, (.8, .7)[i - 4], STEELARC) for k in range(3)]
    if i == 5: x, y = CX - 118, GROUND - 36; f.glow(blast(x, y, 14, 1., 3) * (~f.solid), EYE); [f.part(poly([(x + 9 * math.cos(a) - 2.4 * math.sin(a), y + 9 * math.sin(a) + 2.4 * math.cos(a)), (x + n * math.cos(a), y + n * math.sin(a)), (x + 9 * math.cos(a) + 2.4 * math.sin(a), y + 9 * math.sin(a) - 2.4 * math.cos(a))]), ICE, .8, line=ICE[0]) for a, n in ((2.2, 24), (2.9, 28), (3.7, 25), (4.5, 22), (1.3, 20))]
    if i == 6: x, y = CX - 118, GROUND - 33; [f.part(poly([(x + a - 2, y + b), (x + a + 2, y + b - 2), (x + a + 1, y + b + 3)]) & (Y < GROUND), ICE, .7, line=ICE[0]) for a, b in ((-20, -6), (-14, 16), (-4, -20), (8, 20), (-26, 8))]
    if i in (4, 5): dust(f, CX + (6 if i == 4 else -6), GROUND - 1, 8, 32, .9, 2, FROSTY)
    return f
FROSTY = ramp('2f5674', '5a8cae', '96c4da', 'd8f0f6')
CT = steps(BASE, None, dict(head=(1, 1, .08), e2=(17, -44), h2=(4, -40), ch=1.9, l1=(-34, -62), eyes=.5), dict(tool=1, hold=0, lean=2, tw=2, head=(3, 1, .20), e2=(22, -42), h2=(20, -31), l1=(-33, -60), r1=-.3), dict(rag=1, tw=0, lean=0, head=(0, 0, 0), e2=(18, -50), h2=(-1, -56), eyes=.3, l1=(-37, -68), r1=-.1), dict(sq=1.03, tw=-2, h2=(-13, -62), e2=(12, -48), eyes=.1, head=(-1, -1, .10), glint=.10), dict(sq=1.045, tw=1, h2=(-20, -55), e1=(-24, -56), l1=(-38, -72), glint=.30), dict(h2=(-28, -64), e2=(6, -48), tw=-2, glint=.50, eyes=.6), dict(h2=(-4, -57), e2=(15, -46), tw=2, glint=.72, eyes=.9, head=(1, -1, -.10)), dict(h2=(1, -48), e2=(17, -44), glint=.95, eyes=1., tw=0), dict(sq=1.015, h2=(18, -34), e2=(22, -44), glint=-1., head=(2, 0, .10), l1=(-36, -68), eyes=.8), dict(rag=0., tool=0, hold=1, sq=1., h2=(1, -43), e2=(17, -45), ch=2.6, head=(0, 0, .03), l1=(-35, -66), e1=BASE['e1'], eyes=.7), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:                                                # as good as new, and she knows it
        for n, (x, y) in enumerate(((-24, -88), (12, -64), (-42, -74), (-4, -99), (26, -34), (-20, -40), (20, -86))):
            z = (0, 1.8, 4.2, 5.6, 3.4, 1.2, 0)[(n * 2 + i) % 7]; dx, dy = np.abs(X - .5 - round(CX + x)), np.abs(Y - .5 - round(GROUND + y)); f.glow(np.where((dx * dy < .6) & (dx + dy < z), .95 - .09 * (dx + dy), 0), COLDLIGHT)
    return f
COLDLIGHT = ramp('2a7ab0', '6cd0ee', 'c8f8ff', 'ffffff')
HT = steps(BASE, dict(x=6, lean=11, tw=8, tilt=.08, head=(3, -1, .30), jaw=1., eyes=.2, e1=(-21, -62), l1=(-30, -79), r1=.4, e2=(24, -54), h2=(16, -68), ch=4.4, crack=2, bits=((-26, -70, 2.4), (-34, -58, 1.8), (-18, -92, 2.))), dict(x=12, lean=15, tw=12, tilt=.15, head=(5, 0, .42), l1=(-26, -86), r1=.7, h2=(20, -74), ch=4.7, crack=3, bits=((-38, -76, 2.4), (-50, -54, 1.8), (-24, -104, 2.))), dict(x=12, lean=5, tw=2, tilt=.03, head=(1, 0, .10), jaw=.4, eyes=.5, e1=(-23, -56), l1=(-34, -70), r1=.1, e2=(18, -50), h2=(4, -56), ch=4.0, bits=((-50, -48, 2.4), (-64, -20, 1.8), (-32, -72, 2.))), dict(x=8, lean=-3, tw=-3, tilt=-.02, head=(-1, 1, -.10), jaw=0., eyes=.9, l1=(-36, -62), r1=-.3, e2=(14, -46), h2=(-6, -47), ch=3.6, crack=2, bits=((-56, -2, 2.4), (-70, -1, 1.8), (-38, -18, 2.))), dict(x=3, lean=1, tw=1, tilt=0., head=(0, 0, .04), crack=1, l1=(-35, -66), e1=BASE['e1'], h2=(-6, -50), e2=BASE['e2'], eyes=.8, bits=((-57, -1, 2.), (-39, -1, 1.6))), dict(x=1, lean=0, tw=0, crack=0, eyes=.7, bits=()), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], crack=5, eyes=.9), dict(x=11, lean=1, tw=0, head=(0, 1, -.05), jaw=.2, eyes=.8, crack=4, melt=.10, l1=(-34, -62), r1=-.2, e2=(15, -47), h2=(-6, -49), ch=3.6, bits=(), sq=.98), dict(melt=.25, sq=.94, wide=1.02, crack=2, head=(-1, 2, -.12), h2=(-14, -72), e2=(12, -52), ch=3.9, l1=(-33, -54), r1=-.5, jaw=0., eyes=.7), dict(melt=.42, sq=.86, wide=1.05, crack=0, head=(-1, 3, -.16), h2=(-15, -73), ch=4.0, l1=(-31, -44), r1=-.9, lump=.9), dict(melt=.58, sq=.74, wide=1.10, head=(-2, 5, -.22), h2=(-14, -68), e1=(-20, -44), l1=(-27, -34), r1=-1.2, lump=.75, eyes=.55), dict(melt=.74, sq=.60, wide=1.17, head=(-3, 8, -.30), h2=(-16, -50), e2=(8, -46), ch=3.4, l1=(-24, -26), lump=.55, eyes=.4), dict(melt=.9, sq=.45, wide=1.25, head=(-4, 11, -.38), h2=(-20, -34), e2=(4, -38), ch=3.2, l1=(-22, -20), lump=.35, eyes=.28), dict(melt=1., sq=.32, wide=1.32, head=(-5, 14, -.44), h2=(-28, -14), e2=(-6, -26), ch=3.14, lump=0., eyes=.16), dict(melt=1.1, sq=.24, wide=1.38, eyes=.05, h2=(-32, -12)), dict(sq=.18), dict(sq=.14))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if 5 <= i <= 10: f.smoke([(CX + 10 + (k - 2) * 15 + 3 * math.sin(i + k), GROUND - 60 * DT[i]['sq'] - 14 - 5 * ((i + k * 3) % 4), 3.4 + (k * 5 % 3), .95) for k in range(5)], FROSTY, seed=7)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'shard', EYE, ICE
