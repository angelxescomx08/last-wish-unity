"""Nenúfar Carnívoro: lovely from above. Whoever wrote that never looked under the leaf."""
import kit; CANVAS = (288, 164, 172, 144); kit.canvas(*CANVAS)
from kit import *
PETAL = ramp('4a1040', 'a02c6c', 'e4609c', 'f8a0c4', 'ffd8e8', 'ffffff'); LEAF = ramp('08201e', '14463a', '227048', '46a04e', '8ccc58', 'd4f090'); UNDER = ramp('2a0c20', '5c1c38', '8c3448'); ROOT = ramp('140a20', '321c42', '573466', '86588c', 'bc90b0', 'e8c8d4'); GOLD = ramp('6a2c08', 'd07c14', 'fcc834', 'fff4a4'); FANG = ramp('a08a84', 'eee0c4', 'fffef4'); MAW = ramp('16040f', '480a28', 'a02440', 'ec6c68'); POND = ramp('0c1c44', '16407c', '2478ac', '52b4d0', 'b0ecf0'); GAZE = ramp('4a1c04', 'c8700c', 'ffd02c', 'fffcc8'); SUN = ramp('8a2a5a', 'e86a5c', 'ffb64c', 'fff09c', 'ffffff'); DRY = ramp('2c1a1c', '5a3a34', '8a6450', 'b48e70')
PALETTE = PETAL + LEAF + UNDER + ROOT + GOLD + FANG + MAW + POND + DRY
#  pad: how high the leaf is held, its slope and how far it is moved; stem: the way from the leaf to the flower (its last point is the heart); a: where the flower looks (0 to the sky, 1.57 to her); open: 0 a bud, 1 at rest, 1.5 to the sun; h1, h2: the two roots with which she holds the leaf up; bite: teeth out; loose: petals that fall; ank: the root that looks for an ankle
BASE = dict(x=0., y=0., body=(0., 0.), pad=(0., -41., .0), stem=((2., -42.), (2., -45.), (2., -48.)), a=.06, open=1., bite=.4, h1=((-27., -9.), (-43., -6.), (-53., -22.), (-44., -41.)), h2=((24., -11.), (43., -7.), (54., -22.), (46., -40.)), eyes=.9, brow=.3, look=(-1.3, 0.), jaw=.2, t=0., loose=(), ank=None, wilt=0., sink=0., ripple=0., missing=(), splash=())
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); ox, oy = CX + p['x'], GROUND - p['y']; G = lambda q: (ox + q[0], min(GROUND + .6, oy + q[1])) + tuple(q[2:]); P = lambda *L: [G(q) for q in L]; wv = lambda k: math.sin(tau * (p['t'] + k)); sk = p['sink']; D = lambda q: (q[0] + p['body'][0], q[1] + p['body'][1] + sk) + tuple(q[2:]); B = lambda *L: [G(D(q)) for q in L]
    # roots that trail behind
    for x, sg, h, k in ((30, 1, 15, .1), (-30, -1, 12, .5), (17, 1, 9, .8)): f.limb(B((x * .6, -8), (x + sg * 10, -h - 2 * wv(k)), (x + sg * 21, -h * .7 - 2 * wv(k + .1)), (x + sg * 25, 3)), (4.4, 3.6, 2.6, 1.2), ROOT, -.16, n=40)
    def grip(L, lo):                                               # an arm that is a root: gnarled, and it splits in three where it holds
        S = P(*[(q[0], q[1] + sk * (1 if k < 2 else .8)) for k, q in enumerate(L)]); f.limb(S, (6., 5.2, 4.2, 3.2), ROOT, lo, lambda q, d: .2 * (noise(q * 22, d * 2 + 4, 3) - .5) - .16 * (np.abs(((q * 6) % 1) - .5) > .42), n=60); return S[-1]
    e2 = grip(p['h2'], -.06)
    # what lives under the leaf
    f.form(B((-33, -24), (-24, -34), (0, -38), (24, -34), (33, -22), (32, -8), (24, 4), (-26, 4), (-33, -8)), ROOT, 13, -.05, .16)
    for L in (((-26, -29), (-20, -32), (-12, -31)), ((10, -31), (19, -32), (26, -27)), ((25, -20), (27, -12), (24, -4))): f.stroke(B(*L), ROOT[1], .8)
    for x, y, r in ((22, -16, 2.2), (26, -23, 1.7), (-28, -15, 2.), (18, -9, 1.6), (-27, -21, 1.4)): q = B((x, y))[0]; f.orb(q[0], q[1], r, r * .85, ROOT, .22, line=ROOT[1])
    j = p['jaw']; b = p['brow']
    f.flat(ring(B((-25, -10), (-14, -13.4), (0, -14), (14, -13), (21, -9), (14, -4 + 5 * j), (-4, -1.4 + 6 * j), (-20, -4 + 5 * j))), MAW[0])
    if j > .4: f.form(B((-14, -4 + 4 * j), (-4, -8 + 2 * j), (8, -5 + 4 * j), (2, 0 + 5 * j), (-10, 0 + 5 * j)), MAW, 3, .2)
    u = B((-23.6, -10), (-12, -13), (0, -13.4), (12, -12.4), (19.6, -9.4))
    for k in range(9): z = curve(u, (k + .5) / 9); L = (5.4 if k in (1, 6) else 3 + (k % 2)) + 1.6 * j; f.slab([(z[0] - 1.6, z[1] - .8), (z[0] + 1.6, z[1] - .8), (z[0] - .3, z[1] + L)], FANG, .92 - .1 * (k % 2), line=MAW[1])
    f.limb(B((-26, -9.4), (-13, -13.6), (0, -14.4), (13, -13.2), (22, -8.6)), (1.2, 1.9, 1.8, 1.8, 1.2), ROOT, .16, n=50)
    for x, r, sg in ((-14, 6.2, 1), (6, 7., -1)):
        q = B((x, -22.6))[0]; f.orb(q[0], q[1], r + 1.8, r + 1.2, ROOT, .0); f.eye(q[0], q[1], r, r * .94, GAZE, p['eyes'], (.34 * (1 + b)) * sg, ROOT[0], look=p['look']); f.flat((np.abs(X - q[0] - p['look'][0] * 1.4) < 1.3) & (np.abs(Y - q[1] - p['look'][1]) < 3.6 * p['eyes']), ROOT[0])
    if p['ank']: S = [(CX + x, GROUND + y) for x, y in p['ank']]; f.limb(S, (6., 5., 3.8, 2.8, 1.2), ROOT, .06, lambda q, d: .2 * (noise(q * 26, d * 2, 3) - .5) - .16 * (np.abs(((q * 7) % 1) - .5) > .42), n=70)
    # the leaf: a green plate with its cut, red below, that she carries as a parasol
    px, py, pr = p['pad']; py += sk * .8; c, s = math.cos(pr), math.sin(pr); E = lambda q, dy=0.: G((px + q[0] * c - q[1] * s, py + dy + q[0] * s + q[1] * c)); wl = p['wilt']
    edge = [(47 * math.cos(a) * (1 + .02 * math.sin(a * 5)), 10.4 * math.sin(a) + 1.1 * math.sin(a * 6 + tau * p['t']) + wl * 7 * abs(math.cos(a)) ** 3) for a in np.linspace(0, tau, 26, endpoint=False)]
    f.part(poly([E(q, 3.4) for q in edge]), UNDER, .62 + .2 * (Y - G((0, py))[1]) / 10); m = poly([E(q) for q in edge]); v0 = E((0, 0)); f.part(m, LEAF, .62 - .13 * (X - v0[0]) / 47 - .022 * (Y - v0[1]) + .14 * (noise(X * .2, Y * .45, 4) - .5), line=LEAF[0])
    for a in np.linspace(0, tau, 14, endpoint=False) + .2: f.stroke([E((5 * math.cos(a), 1.2 * math.sin(a))), E((25 * math.cos(a + .06), 5.6 * math.sin(a + .06))), E((43 * math.cos(a), 9.4 * math.sin(a)))], LEAF[1] if math.sin(a) > -.2 else LEAF[2], .5, m)
    f.flat(m & grow(~m & ~np.roll(~m, 0, 0)) & (Y < v0[1] + 40) & np.roll(m, -1, 0), LEAF[5]); f.flat(m & poly([E((4, 1)), E((23, 12)), E((31, 11))]), UNDER[1])
    for x, y in ((-29, -1), (-17, 5), (33, -3), (12, -6)): q = E((x, y)); f.orb(q[0], q[1], 1.7, 1.2, POND, .35, line=LEAF[1])
    for sd, L in ((-1, p['h1']), (1, p['h2'])):                      # the tips of her roots, over the edge
        q = G((L[-1][0], L[-1][1] + sk * .8))
        for k in range(3): f.limb([(q[0] + sd * (2 - k * 3.4), q[1] + 4), (q[0] + sd * (3 - k * 3.6), q[1] - 1.4), (q[0] - sd * (1 + k * 3.2), q[1] + .8 - .5 * k)], (2., 1.7, .9), ROOT, .14, n=16)
    if p['open'] is not None: flower(f, p, G, sk)
    e1 = grip(p['h1'], .07); q = e1
    for k in range(3): f.limb([(q[0] - (2 - k * 3.4), q[1] + 4), (q[0] - (3 - k * 3.6), q[1] - 1.4), (q[0] + (1 + k * 3.2), q[1] + .8 - .5 * k)], (2., 1.7, .9), ROOT, .16, n=16)
    # the water, that hides the rest
    wt = f.form([(CX - 52, GROUND + .6), (CX - 47, GROUND - 3 + .6 * wv(.2)), (CX - 34, GROUND - 5.4 + .8 * wv(0)), (CX - 10, GROUND - 4.4 - .8 * wv(.3)), (CX + 14, GROUND - 5.6 + .8 * wv(.5)), (CX + 38, GROUND - 4.6 - .7 * wv(.1)), (CX + 47, GROUND - 3), (CX + 52, GROUND + .6)], POND, 4, .02)
    for x, y, w in ((-38, -2.2, 9), (-14, -1.4, 13), (20, -2.6, 10), (40, -1.6, 7), (2, -3.6, 6)): x += 3 * wv(x * .13); f.stroke([(CX + x - w, GROUND + y), (CX + x + w, GROUND + y)], POND[4 if w > 8 else 3], .55, wt)
    for x, y, a, z in p['loose']: petal(f, (CX + x, min(GROUND - 2, GROUND + y)), a, 15 * z, 5 * z, .1, 0)
    for x, y, r in p['splash']: f.orb(CX + x, min(GROUND - 1, GROUND + y), r, r * 1.2, POND, .35)
    if p['ank']: x = CX + p['ank'][0][0]; f.form([(x - 15, GROUND + .6), (x - 9, GROUND - 2.8), (x + 2, GROUND - 3.8), (x + 10, GROUND - 2.4), (x + 15, GROUND + .6)], POND, 3, .1)
    low = Y > GROUND + .7; f.solid &= ~low; f.lit &= ~low; f.p = p; return f
def petal(f, o, a, L, w, lo, teeth, curl=0.):                       # a leaf of flower: broad, pointed, and along its edge what nobody painted
    c, s = math.sin(a), -math.cos(a); K = lambda u, v: (o[0] + u * c - v * s + curl * (u / L) ** 2 * -s, o[1] + u * s + v * c + curl * (u / L) ** 2 * c)
    if teeth > .05:
        for k in range(5):
            for sg in (-1, 1): u = L * (.34 + .125 * k); h = w * (.98, 1., .92, .74, .5)[k]; f.slab([K(u - 2., sg * h * .8), K(u + 2., sg * h * .74), K(u + 2.4, sg * (h + 4.4 * teeth))], FANG, .9, line=PETAL[0])
    m = f.form([K(0, -w * .4), K(L * .30, -w * .92), K(L * .58, -w * .9), K(L * .84, -w * .44), K(L, 0) + (1,), K(L * .84, w * .44), K(L * .58, w * .9), K(L * .30, w * .92), K(0, w * .4)], PETAL, max(4, w * .8), lo); d = ((X - o[0]) * c + (Y - o[1]) * s) / L
    for v in (-.42, 0, .42): f.stroke([K(L * .12, v * w * .7), K(L * .5, v * w), K(L * .84, v * w * .5)], PETAL[2 if v else 1], .5, m)
    f.flat(m & (d > .86), PETAL[2]); return m
def flower(f, p, G, sk):
    S = [G((q[0], q[1] + sk * .8)) for q in p['stem']]; h = S[-1]; o = p['open']; a0 = -p['a']; bt = p['bite']; w = p['wilt']; gone = p['missing']; far = math.hypot(h[0] - S[0][0], h[1] - S[0][1])
    if far > 13: f.limb(S, (4.4, 4., 3.8, 4.4)[:max(2, len(S))], LEAF, .02, lambda q, d: -.12 * (np.abs(((q * 9) % 1) - .5) > .4), n=60)
    br = 1 + .02 * math.sin(tau * p['t'])
    for k, (g, L, wd) in enumerate(((-1.30, 27, 7), (1.30, 27, 7), (-.92, 33, 8), (.92, 33, 8), (-.50, 38, 8.6), (.50, 38, 8.6), (.0, 40, 9))):          # the row behind
        if k not in gone: petal(f, h, a0 + g * min(1.15, o) + w * .5 * (1 if g > 0 else -1), L * br * (1 - .10 * max(0, 1 - o)), wd, -.02 - .04 * (k < 2), bt * (k > 1), 3 * w * (1 if g > 0 else -1))
    c, s = math.sin(a0), -math.cos(a0); K = lambda u, v: (h[0] + u * c - v * s, h[1] + u * s + v * c)
    if o > .35:                                                    # the heart: gold all round, and in the middle a throat
        q = ball(*K(9, 0), 6.4 + 2 * o, 12 * min(1.2, o), math.atan2(s, c)); f.part(q[0], MAW, .5 - .4 * q[1]); q = ball(*K(8, 0), 4 + 1.4 * o, 7.4 * min(1.2, o), math.atan2(s, c)); f.flat(q[0], MAW[0])
        for k in range(9): z = (k - 4) / 4; t0, t1 = K(5, z * 9 * o), K(17 + 3 * (k % 2) - 4 * abs(z), z * 12.5 * o + .8 * math.sin(tau * (p['t'] * 2 + k * .2))); f.limb([t0, t1], (1., 1.1), GOLD, .1, n=10); f.orb(t1[0], t1[1], 1.8, 1.7, GOLD, .25)
    for k, (g, L, wd) in enumerate(((-1.52, 28, 7), (1.52, 28, 7), (-1.02, 23, 7.6), (1.02, 23, 7.6), (-.40, 18, 7.4), (.40, 18, 7.4)), 7):       # and the row in front, that lies open towards us
        if k not in gone: petal(f, K(-2, (g > 0 or -1) * 2.), a0 + g * min(1.15, o) + w * .7 * (1 if g > 0 else -1), (L + 12 * max(0, 1 - o)) * br, wd, .08, bt * (o < .7), 2 * w)
def idle(i):
    t, b, l, l2, l3 = sway(i); pk = max(0, math.sin(tau * (t - .5))) ** 1.4                          # now and then she lifts the edge, to see who is looking
    return figure(t=t, y=1.2 + 1.2 * b, pad=(.6 * l, -41 - 3.4 * pk - .5 * l2, .012 * l2 + .05 * pk), a=.06 + .05 * l3, open=1. + .05 * l2, stem=((2, -42), (2 + .4 * l2, -45 - 3 * pk), (2 + .8 * l2, -48 - 3.4 * pk - .4 * l2)), h1=((-27, -9), (-43 - .4 * l, -6 + .8 * l2), (-53, -22 - 2.4 * pk), (-44 + .4 * l, -41 - 5.4 * pk - .5 * l2)), h2=((24, -11), (43 + .4 * l, -7 + .8 * l3), (54, -22 - pk), (46, -40 - 1.4 * pk - .5 * l2)), eyes={5: .5, 6: .1, 7: .5}.get(i, .85 + .15 * pk), look=(-1.3 + .5 * pk, .3 * l3), jaw=.2 + .12 * l3)
H1, H2 = BASE['h1'], BASE['h2']
AT = steps(BASE, None, dict(y=0., pad=(1, -38, .03), stem=((3, -39), (4, -45), (5, -50)), a=-.12, open=.72, bite=.6, brow=.8, eyes=.75, h1=((-27, -9), (-43, -5), (-53, -20), (-44, -37)), h2=((24, -11), (43, -6), (54, -20), (47, -38)), t=.1), dict(x=3, y=-1., pad=(4, -39, .07), stem=((6, -41), (12, -54), (15, -64)), a=-.40, open=.30, bite=.9, brow=1., h1=((-27, -9), (-42, -6), (-50, -21), (-41, -36)), t=.2), dict(x=6, y=-1., pad=(6, -41, .12), stem=((8, -43), (22, -60), (29, -74)), a=-.72, open=.05, bite=1., eyes=1.05, brow=1.2, jaw=0., h1=((-27, -9), (-42, -8), (-48, -23), (-38, -36)), h2=((24, -11), (43, -5), (55, -18), (51, -35)), t=.3),
    dict(x=-10, y=5., body=(-3, 0), pad=(-4, -43, -.10), stem=((-2, -45), (-18, -72), (-46, -72)), a=1.32, open=.80, jaw=.8, eyes=1.1, h1=((-29, -10), (-46, -10), (-57, -26), (-50, -47)), h2=((22, -12), (42, -14), (52, -28), (41, -42)), splash=((-70, -14, 2.4), (-58, -22, 1.8), (62, -16, 2.2), (52, -26, 1.6)), ank=((-66, 3), (-76, -10), (-84, -24), (-82, -34)), t=.4), dict(x=-19, y=0., pad=(-7, -39, -.16), stem=((-8, -41), (-34, -62), (-62, -44)), a=1.86, open=.04, bite=1.1, jaw=1., brow=.9, h1=((-29, -9), (-45, -6), (-57, -20), (-52, -39)), h2=((22, -11), (42, -10), (52, -25), (39, -42)), ank=((-88, 3), (-100, -13), (-116, -15), (-121, -5), (-113, 2)), splash=((-96, -34, 2.2), (-128, -40, 2.), (-140, -24, 1.8), (-76, -30, 1.6)), t=.5),
    dict(x=-18, stem=((-8, -41), (-33, -60), (-59, -42)), a=1.92, open=.20, jaw=.6, ank=((-88, 3), (-99, -10), (-113, -11), (-117, -2), (-108, 1)), splash=((-92, -14, 2.2), (-136, -14, 2.), (-146, -1, 1.8), (-72, -8, 1.6)), t=.6), dict(x=-10, y=2., body=(0, 0), pad=(-2, -41, -.05), stem=((-1, -43), (-14, -64), (-32, -66)), a=1.0, open=.34, bite=.9, jaw=.3, h1=H1, h2=H2, ank=((-84, 3), (-90, -4), (-98, -4), (-100, 2)), splash=(), t=.7), dict(x=-4, y=1., pad=(1, -41, .03), stem=((3, -43), (6, -56), (3, -66)), a=.28, open=.55, bite=.7, ank=None, eyes=.9, brow=.6, t=.82), dict(x=0, y=1., pad=(0, -41, 0.), stem=((2, -42), (2, -47), (2, -52)), a=.05, open=.86, bite=.5, jaw=.2, brow=.3, t=.92))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i])
    if i == 4: sweep(f, CX - 20, GROUND - 46, 66, 5.2, 3.9, 9, .8, SUN)
    if i == 5: f.glow(blast(CX - 114, GROUND - 32, 25, 1., 4) * (~f.solid), SUN)
    if i == 6: f.glow(blast(CX - 114, GROUND - 32, 26, .42, 6) * (~f.solid), SUN)
    return f
CT = steps(BASE, None, dict(y=0., pad=(0, -39, 0.), open=.78, stem=((2, -40), (2, -43), (2, -46)), a=0., eyes=.55, brow=0., h1=((-27, -9), (-43, -5), (-53, -20), (-44, -39)), h2=((24, -11), (43, -6), (54, -20), (46, -38)), t=.1), dict(y=-1., pad=(0, -36, 0.), open=.42, stem=((2, -37), (2, -40), (2, -43)), eyes=.12, jaw=.05, h1=((-27, -8), (-44, -4), (-54, -17), (-45, -36)), h2=((24, -10), (44, -5), (55, -17), (46, -35)), t=.2), dict(y=2., pad=(0, -43, 0.), open=.85, stem=((2, -44), (2, -49), (2, -54)), h1=((-27, -10), (-43, -9), (-53, -26), (-44, -43)), h2=((24, -12), (43, -10), (54, -26), (46, -42)), t=.3), dict(y=4., pad=(0, -46, 0.), open=1.4, bite=.8, stem=((2, -47), (2, -53), (2, -59)), jaw=.6, brow=-.4, eyes=.14, h1=((-27, -11), (-42, -13), (-52, -30), (-44, -47)), h2=((24, -13), (42, -14), (53, -30), (46, -46)), t=.4),
    dict(open=1.5, t=.5, y=4.6), dict(open=1.46, t=.6, a=-.05), dict(open=1.5, t=.7, a=.05, y=4.), dict(open=1.36, t=.78, a=0., y=3., jaw=.4), dict(open=1.16, pad=(0, -43, 0.), stem=((2, -44), (2, -48), (2, -53)), eyes=.6, h1=((-27, -10), (-43, -8), (-53, -24), (-44, -43)), h2=((24, -12), (43, -9), (54, -24), (46, -42)), bite=.5, jaw=.2, brow=0., t=.88, y=2.), dict(open=1.04, pad=(0, -41.6, 0.), stem=((2, -42), (2, -46), (2, -49)), eyes=.9, h1=H1, h2=H2, bite=.4, brow=.3, t=.95, y=1.2), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); k = {3: .4, 4: .85, 5: 1., 6: 1., 7: .9, 8: .55}.get(i, 0)
    if k:                                                          # there is no sun down here: she makes do with herself
        x, y = CX + 2, GROUND - 78; d = np.hypot(X - x, (Y - y) * 1.05); an = np.arctan2(Y - y, X - x); ray = np.abs(((an / tau * 14 + i * .12) % 1) - .5) * 2; back = (~f.solid) & (Y < GROUND - 42)
        f.glow(np.where(back & (ray > .60 + d * .0022) & (d > 40) & (d < 46 + 16 * k + 5 * ((np.floor(an / tau * 14 + i * .12)) % 2)), (.86 - (d - 40) / 44) * k, 0), SUN)
        sparks(f, [(x + (18 + (n * 13) % 42) * (1 if n % 2 else -1), y + 24 - (n * 17 + i * 9) % 78, .95 + .4 * (n % 3 == 0)) for n in range(12)], SUN)
    return f
HT = steps(BASE, dict(x=6, y=3., body=(2, 0), pad=(7, -48, .30), stem=((9, -50), (17, -56), (24, -61)), a=-.62, open=1.15, eyes=.2, brow=-.8, jaw=1., h1=((-27, -11), (-44, -16), (-55, -32), (-50, -51)), h2=((24, -12), (44, -9), (57, -18), (53, -33)), loose=((-24, -92, 1.2, .9), (-40, -74, -.6, .8)), splash=((-54, -18, 2.2), (-64, -30, 1.6), (58, -20, 2.)), t=.1), dict(x=12, y=4., pad=(11, -50, .42), stem=((14, -52), (25, -56), (34, -60)), a=-.85, eyes=.15, h1=((-27, -11), (-44, -20), (-56, -38), (-54, -58)), h2=((24, -12), (45, -7), (60, -13), (60, -26)), loose=((-36, -100, 2., .9), (-56, -66, -1.4, .8)), splash=((-64, -10, 2.2), (-76, -20, 1.6), (72, -8, 2.)), t=.2),
    dict(x=9, y=1., body=(0, 0), pad=(3, -42, -.10), stem=((5, -44), (6, -48), (3, -53)), a=.30, open=.9, eyes=.6, brow=.2, jaw=.4, h1=((-27, -9), (-43, -5), (-54, -17), (-46, -36)), h2=((24, -11), (43, -10), (53, -27), (44, -46)), loose=((-48, -72, 2.8, .9), (-70, -40, -2., .8)), splash=(), t=.35), dict(x=5, y=0., pad=(0, -39, .05), stem=((2, -40), (1, -44), (0, -47)), a=-.05, open=.8, eyes=.75, brow=1.3, jaw=.1, h1=((-27, -9), (-43, -5), (-53, -20), (-44, -40)), h2=((24, -11), (43, -6), (54, -20), (46, -37)), loose=((-56, -36, 3.8, .9), (-78, -12, -1.7, .8)), t=.5), dict(x=2, y=1., pad=(0, -41, 0.), stem=((2, -42), (2, -45), (2, -48)), a=.08, open=.95, h1=H1, h2=H2, eyes=.85, loose=((-62, -6, 4.6, .9), (-82, -3, -1.6, .8)), t=.7), dict(x=0, a=.06, open=1., brow=.8, loose=(), t=.88), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=8, y=2., body=(0, 0), pad=(2, -45, -.08), stem=((4, -47), (5, -51), (4, -56)), a=.2, open=1.1, eyes=1.2, brow=-.8, look=(0, 0), jaw=1.1, h1=((-27, -10), (-43, -10), (-54, -26), (-46, -44)), h2=((24, -12), (43, -10), (54, -28), (46, -48)), missing=(0, 8), loose=((-48, -70, 1.8, .9), (50, -76, -1.2, .8)), splash=(), t=.3), dict(x=6, y=0., pad=(-1, -42, .07), a=-.15, stem=((1, -44), (0, -48), (-1, -52)), eyes=1., jaw=.8, look=(0, -1.), missing=(0, 8, 1, 7, 2), loose=((-58, -44, 2.6, .9), (56, -52, -2., .8), (-34, -72, .6, .9), (36, -88, 1., .8)), t=.42),
    dict(x=5, y=0., pad=(1, -41, -.05), wilt=.3, a=.2, stem=((3, -42), (4, -46), (3, -49)), sink=5, eyes=.85, jaw=.6, missing=(0, 8, 1, 7, 2, 10, 3), loose=((-64, -14, 3.6, .9), (60, -24, -2.8, .8), (-46, -42, 1.4, .9), (48, -60, 1.9, .8), (-14, -84, .4, .9)), t=.54), dict(sink=13, wilt=.5, eyes=.65, jaw=.4, a=.35, look=(0, -1.4), pad=(0, -41, .04), h1=((-27, -9), (-44, -10), (-54, -20), (-45, -41)), missing=(0, 8, 1, 7, 2, 10, 3, 9, 5), loose=((-66, -3, 4.6, .9), (62, -4, -1.6, .8), (-56, -14, 2.2, .9), (56, -30, 2.8, .8), (-28, -54, 1.2, .9), (22, -78, -.8, .8)), t=.64),
    dict(sink=23, wilt=.7, eyes=.4, a=.55, pad=(0, -42, -.03), missing=(0, 8, 1, 7, 2, 10, 3, 9, 5, 12), loose=((-68, -3, 4.7, .9), (64, -3, -1.6, .8), (-60, -3, 1.6, .9), (60, -8, 4., .8), (-38, -24, 2.2, .9), (32, -46, -1.8, .8)), t=.74), dict(sink=33, wilt=.9, eyes=.2, a=.8, pad=(0, -40, .02), h1=((-27, -9), (-44, -18), (-52, -24), (-46, -36)), h2=((24, -11), (43, -18), (53, -24), (47, -35)), missing=(0, 8, 1, 7, 2, 10, 3, 9, 5, 12, 11), loose=((-70, -3, 4.7, .9), (66, -3, -1.6, .8), (-62, -3, 1.6, .9), (60, -3, 4.6, .8), (-50, -5, 1.6, .9), (42, -18, -2.6, .8)), t=.82),
    dict(sink=42, eyes=0., wilt=1.1, a=1.1, pad=(0, -41, 0.), missing=(0, 8, 1, 7, 2, 10, 3, 9, 5, 12, 11, 4), h1=((-27, -9), (-44, -6), (-52, 0), (-46, 10)), h2=((24, -11), (43, -6), (53, 0), (47, 10)), t=.9), dict(open=None, loose=((-70, -3, 4.7, .9), (66, -3, -1.6, .8), (-62, -3, 1.6, .9), (60, -3, 4.6, .8), (-50, -4, 1.6, .9), (-6, -14, 1.7, 1.1)), t=.95), dict(t=1.))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if 7 <= i <= 11:                                               # the last thing to come up is air
        for n in range(5): x, y, z = CX - 26 + 13 * n + 2 * math.sin(i + n), GROUND - 14 - ((n * 7 + i * 6) % 24), 1.3 + (n * 5 % 3) * .7; d = np.hypot(X - x, Y - y); f.glow(np.where(np.abs(d - z) < .7, .62, 0) * (~f.solid), BUB)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
BUB = ramp('163c7a', '2a7cc4', '58c4ec', 'b0f0ff', 'ffffff')
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'flytrap', SUN, PETAL
