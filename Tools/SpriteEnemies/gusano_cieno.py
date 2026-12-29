"""Gusano de Tubería: he knows the plumbing of the whole crypt. His teeth are the screws that were left over."""
import kit; CANVAS = (296, 160, 180, 140); kit.canvas(*CANVAS)
from kit import *
MUD = ramp('160c12', '38201e', '64402a', '92643a', 'c09256', 'f0d8a0'); BELLY = ramp('38401e', '74842e', 'aebc4c', 'e6f09c'); SPOT = ramp('1e1014', '46281e'); IRONP = ramp('10141e', '2a3442', '4c5e6c', '7c929a', 'b8cac8', 'eef4ec'); RUST = ramp('24100e', '5a2616', '94441c', 'c87034'); BRASS = ramp('3a2010', '8a5a18', 'd0a034', 'fae890'); WHEEL = ramp('3a0a14', '941c24', 'd84a38', 'fc9c78'); GOO = ramp('0e1c16', '23482a', '4a7e34', '92bc48', 'd8ee90'); SCREW = ramp('3a4050', '98a4ac', 'f0f6f2'); MAW = ramp('1a0610', '561228', 'a83440', 'e87a68'); GAZE = ramp('3a1408', 'c8481c', 'ffa83c', 'fff4c0'); PRESS = ramp('1c3a1c', '3e7a2c', '88c83c', 'd4f880', 'fbffe0')
PALETTE = MUD + BELLY + SPOT + IRONP + RUST + BRASS + WHEEL + GOO + SCREW + MAW
RISER, DRAIN, TAP = (10., -44.), (-37., -11.), (53., -19.)          # the three ways out
#  worm: what is seen of him, from the pipe to the nape; w: his widths; out: which pipe it comes out of; a: where he looks (0 to her, up is positive); tail: the other end and its pipe; bulge: (pipe, where, how much) a lump that travels; peek: eyes in the dark of a pipe
BASE = dict(o=(0., 0.), worm=((10., -38.), (14., -62.), (2., -80.), (-14., -76.), (-21., -63.)), w=(8.4, 8.6, 8.8, 8.6, 9.), out='riser', a=-.06, jaw=.25, eyes=.9, brow=.4, look=(-1.2, .3), tail=((-33., -11.), (-43., -10.), (-52., -16.), (-51., -26.)), tout='drain', turn=0., bulge=(), peek=None, drip=.3, t=0., goo=(), pool=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); ox, oy = CX + p['o'][0], GROUND + p['o'][1]; G = lambda q: (ox + q[0], min(GROUND + .6, oy + q[1])) + tuple(q[2:]); lump = lambda n: [(v, k) for m_, v, k in p['bulge'] if m_ == n]
    def pipe(a, b, r, lo=0., name='', R_=IRONP, rust=.62, line=None):    # a straight length of pipe; the lump inside makes it swell
        a, b = G(a), G(b); L = math.hypot(b[0] - a[0], b[1] - a[1]); ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L; v = (X - a[0]) * ux + (Y - a[1]) * uy; d = -(X - a[0]) * uy + (Y - a[1]) * ux; W_ = r + sum(k * np.exp(-((v / L - q) * L / 8.) ** 2) for q, k in lump(name)); m = (v >= 0) & (v <= L) & (np.abs(d) < W_) & (Y < GROUND + .6); q = np.clip(d / W_, -1, 1)
        l = .30 + .62 * (-uy * q * LX + ux * q * LY + np.sqrt(1 - q * q) * LZ) + lo + .16 * np.exp(-((np.abs(q) - .82) / .12) ** 2) * (q * (ux * LY - uy * LX) < 0); n = noise((X - ox) * .17 + r, (Y - oy) * .17 + a[0] * 0, 5); l += .12 * (noise((X - ox) * .5, (Y - oy) * .5, 6) - .5); f.part(m, R_, l, line=line)
        if rust < 1: f.ink(m & (n > rust), RUST, l + .05)
        return m
    def collar(c, up, r, h=5., R_=IRONP):                          # a flange with its bolts
        x, y = c; pipe((x, y), (x, y - h) if up else (x + h, y), r, .06, '', R_, .74)
        for k in (-.62, 0, .62): q = G((x + k * r, y - h / 2) if up else (x + h / 2, y + k * r)); f.orb(q[0], q[1], 1.3, 1.3, BRASS, .1)
    # the plumbing behind him
    pipe((-30, -11), (50, -11), 8, 0., 'main'); pipe((40, -18), (40, -34), 6, -.02, 'side'); collar((14 - 24, -11), False, 10.4); collar((25, -11), False, 10.4); collar((40, -19), True, 8.4, 4)
    e = G((50, -11)); f.orb(e[0], e[1], 4.4, 8, IRONP, -.12)
    pipe((40, -27), (52, -27), 3.6, .04, '', BRASS, 1); q = G((52.4, -26.6)); f.orb(q[0], q[1], 4, 4, BRASS, .04); pipe((52.6, -26), (52.6, -19), 3.6, 0., '', BRASS, 1); pipe((40, -33), (40, -41), 2., .1, '', BRASS, 1); collar((40, -33), True, 7.4, 3.4)
    c = G((40, -42)); r = np.hypot((X - c[0]) / 11.4, (Y - c[1]) / 4.2); f.part(r < 1, WHEEL, .62 - .3 * (Y - c[1]) / 4); hole = (np.hypot((X - c[0]) / 8., (Y - c[1] + .2) / 2.2) < 1); f.flat(hole, IRONP[0])
    for k in range(3): an = p['turn'] + k * tau / 3; f.stroke([(c[0], c[1]), (c[0] + 9 * math.cos(an), c[1] + 3 * math.sin(an))], WHEEL[2], 1., r < 1)
    f.orb(c[0], c[1] - .8, 2.6, 2., BRASS, .15)
    # mouths of the pipes: the dark first
    c = G(RISER); f.part(np.hypot((X - c[0]) / 11.4, (Y - c[1]) / 4.4) < 1, IRONP, .78 - .05 * (X - c[0]) / 4); dark = np.hypot((X - c[0]) / 8.8, (Y - c[1]) / 3) < 1; f.flat(dark, IRONP[0])
    collar((-36.5, -11), False, 10.2, 4.6); d = G(DRAIN); f.part(np.hypot((X - d[0]) / 4.4, (Y - d[1]) / 10.4) < 1, IRONP, .80 - .02 * (Y - d[1])); hole = np.hypot((X - d[0]) / 3., (Y - d[1]) / 8.) < 1; f.flat(hole, IRONP[0])
    def through(which): return dict(riser=(Y < c[1] + 1.6) | dark | (np.abs(X - c[0]) > 12), drain=(X < d[0] + 1) | hole)[which]
    def flesh(L, w, cut, lo=0., spots=True, n=80):                 # his body: slime with a pale belly, always on the inside of the curve
        S = [G(q) for q in L]; m, v, q, D_ = tube(S, w, n); m = m & cut; t = np.linspace(0, 1, n); cc = curve(S, t); dd = np.gradient(cc, axis=0); I = np.clip((q * (n - 1)).round().astype(int), 0, n - 1); s = ((X - cc[I, 0]) * -dd[I, 1] + (Y - cc[I, 1]) * dd[I, 0]) / (np.hypot(dd[I, 0], dd[I, 1]) + 1e-9) / np.interp(q, np.linspace(0, 1, len(w)), w); f.part(m, MUD, v + lo + .10 * np.sin(q * 46 + s * 1.4) * (s < .4) + .12 * (noise(X * .4, Y * .4, 7) - .5)); return S, m, q, s, v
    if p['tail']:
        S, m, q, s, v = flesh(p['tail'], (5.6, 5., 3.4, 1.), through(p['tout']), -.04, n=50); f.flat(m & (np.abs(((q * 5) % 1) - .5) < .16) & (np.abs(s) < .5), SPOT[1])
    if p['worm']:
        S, m, q, s, v = flesh(p['worm'], p['w'], through(p['out']), .04); g = m & (s < -.36)
        f.ink(g, BELLY, v + .10 - .20 * (((q * 22) % 1) < .22))
        for k, (a_, b_, z) in enumerate(((.16, .45, 2.4), (.27, .05, 1.8), (.36, .5, 2.6), (.47, .15, 2.), (.56, .52, 2.4), (.68, .2, 2.2), (.78, .55, 1.8))): f.flat(m & (((q - a_) * 95 / z) ** 2 + ((s - b_) * 9 / z) ** 2 < .6), SPOT[1])
        cr = q * 5.2 + .06 * math.sin(tau * p['t']); lob = np.abs(((cr) % 1) - .5) * 2; dep = .30 + .62 * noise(np.floor(cr) * 3.7, np.floor(cr) * 0 + 2, 5) + .10 * math.sin(tau * p['t'])
        coat = m & (q > .16) & (s > .62 - dep * np.clip(1.25 - 1.9 * lob ** 1.5, -.1, 1)); f.flat(m & grow(coat) & ~coat, GOO[0]); f.ink(coat, GOO, v + .16); f.flat(coat & (np.abs(s - .72) < .07) & (lob < .6), GOO[4])            # and over him, what he drags out of the pipes
        if p['a'] is not None: head(f, p, S, G)
    # the front of the pipe he comes out of
    m = pipe((10, -43.4), (10, -17), 8.8, .0, 'riser'); pipe((10, -43.6), (10, -39.4), 11.4, .10, '', rust=.70); f.stroke([(c[0] - 10.6, c[1] + .8), (c[0] - 6, c[1] + 3), (c[0], c[1] + 3.8), (c[0] + 6, c[1] + 3), (c[0] + 10.6, c[1] + .8)], IRONP[4], .8)
    for k in (-.6, 0, .6): z = G((10 + k * 11, -41.4)); f.orb(z[0], z[1], 1.3, 1.3, BRASS, .1)
    collar((10, -18), True, 11, 4)
    for x, y, h, k in ((3, -40, 9, 0), (14, -40, 6, .4), (17, -40, 12, .7)): h += 2.4 * math.sin(tau * (p['t'] + k)); z = G((x, y)); f.limb([z, (z[0] + .4, z[1] + h * .6), (z[0], z[1] + h)], (1.8, 1.3, 1.9), GOO, .16, n=20)      # what he leaves on everything
    z = G((-38, -3)); f.limb([z, (z[0] - 1, GROUND - 1)], (2.6, 3), GOO, .1, n=14); f.form([(ox - 56 - 44 * p['pool'], GROUND + .5), (ox - 48 - 34 * p['pool'], GROUND - 2.4 - .8 * p['pool']), (ox - 38, GROUND - 3.4), (ox - 28, GROUND - 2.2), (ox - 20, GROUND + .5)], GOO, 3, .12)
    if p['drip'] >= 0: z = G(TAP); u = p['drip']; f.orb(z[0], z[1] + 1 + (min(u, .5) * 3), 1.6 + u * .8, 1.6 + 2.2 * min(u, .5), GOO, .25); u > .5 and f.orb(z[0], min(GROUND - 1, z[1] + 4 + 60 * (u - .5) ** 2), 1.7, 2.3, GOO, .28); f.form([(z[0] - 6, GROUND + .5), (z[0] - 1, GROUND - 2.2), (z[0] + 5, GROUND + .5)], GOO, 2, .1)
    if p['peek']:
        n, e = p['peek']; z = dict(riser=G((10, -46)), drain=G((-37.4, -13)))[n]
        for x, y in (((-4.4, 0), (4.4, .2)) if n == 'riser' else ((-.6, -3.4), (-.4, 4.2))): f.orb(z[0] + x, z[1] + y, 4.2, 4.2, MUD, .05); f.eye(z[0] + x - .4, z[1] + y, 3.2, 3.2, GAZE, e, .2 if x < 0 else -.2, MUD[0], look=(-1, 0)); f.flat((np.abs(X - z[0] - x + 1.4) < .9) & (np.abs(Y - z[1] - y) < 1.9 * e), MUD[0])
        if n == 'riser': m = (np.hypot((X - c[0]) / 11.4, (Y - c[1]) / 4.4) < 1) & (Y > c[1] + 1.6); f.ink(m, IRONP, np.full((H, W), .74)); f.stroke([(c[0] - 10.6, c[1] + .8), (c[0], c[1] + 3.8), (c[0] + 10.6, c[1] + .8)], IRONP[4], .8)
    for x, y, r in p['goo']: f.orb(CX + x, min(GROUND - r * .5, GROUND + y), r, r * (1.2 if y < -2 else .5), GOO, .26)
    f.p = p; return f
def head(f, p, S, G):                                              # an eel's: an underbite, two bulging eyes and four whiskers
    h = S[-1]; a = math.pi + p['a']; c, s = math.cos(a), math.sin(a); K = lambda *L: [(h[0] + u * c + v * s, min(GROUND + .6, h[1] + u * s - v * c)) + tuple(z) for u, v, *z in L]; j = p['jaw']; J = lambda *L: K(*[about((-1, 3), .46 * j)(q) for q in L]); T = lambda *L: K(*[about((-1, 0), -.24 * j)(q) for q in L])
    if j > .12: f.form(T((2, 0), (14, 0), (24, 0)) + J((25, 4), (14, 5), (2, 5)) + K((-3, 2)), MAW, 4, -.10)
    if j > .5: f.form(J((3, 3), (10, -1 - 3 * j), (20, 1 - 2 * j), (22, 4), (12, 6)), MAW, 3, .34)
    f.form(J((-7, 2), (4, 3.4), (15, 3.6), (24, 1.2), (29.4, 1), (30.6, 6.4), (24, 11.6), (11, 13.4), (-1, 11.6), (-8, 7)), BELLY, 6, -.02, .08); f.stroke(J((29, 6), (23, 9.4), (12, 10.8), (2, 9.4)), BELLY[0], .6); f.limb(J((4, 3.8), (14, 4.2), (24, 2.2), (29.6, 2.2)), (1.3, 1.6, 1.8, 1.7), MUD, .12, n=30)
    for k, (u, L) in enumerate(((9, 5.4), (15, 7), (21, 6), (26.4, 8))): q = J((u, 3.4), (u + .8, 3.4 - L)); d = f.slab([(q[0][0] - 1.6, q[0][1]), (q[0][0] + 1.6, q[0][1]), (q[1][0] + 1.4, q[1][1]), (q[1][0], q[1][1] - 1.4), (q[1][0] - 1.4, q[1][1])], SCREW, .8, .4, line=MAW[0]); f.flat(d & (((Y - q[0][1]) % 2.6) < 1), SCREW[0])              # screws: each of its own length
    m = f.form(T((-9, -2), (-7, -9), (2, -12.6), (12, -10.6), (21, -7.6), (27, -4.6), (28, -.6), (21, 1.6), (10, 1.4), (-2, 3.4), (-8, 4)), MUD, 8, .06, .14); f.stroke(T((27, -.4), (20, 1), (10, .8), (2, 2.2)), MUD[1], .8, m); f.stroke(T((-5, -8), (2, -11), (11, -9.6)), MUD[5], .8, m)
    for u, L in ((12, 4.6), (18, 6), (24, 4.4)): q = T((u, .8), (u + .4, .8 + L)); d = f.slab([(q[0][0] - 1.5, q[0][1]), (q[0][0] + 1.5, q[0][1]), (q[1][0] + 1.2, q[1][1]), (q[1][0], q[1][1] + 1.4), (q[1][0] - 1.2, q[1][1])], SCREW, .85, .3, line=MAW[0]); f.flat(d & (((Y - q[0][1]) % 2.6) < 1), SCREW[0])
    for u, v in ((-3, -5), (2, -7.6), (-1, 0), (17, -5.6)): q = T((u, v))[0]; f.orb(q[0], q[1], 1.6, 1.3, SPOT, .3, line=MUD[2])
    q = T((25, -4))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1, MUD[0]); wv = 2.2 * math.sin(tau * (p['t'] * 2))
    for u, L, z in ((22, 12, 0), (26, 9, 1)): a0 = T((u, -.6))[0]; f.limb([a0, (a0[0] - 6 - z * 2, a0[1] + 2), (a0[0] - 8 - z * 3 + wv * .4, a0[1] + L * .7), (a0[0] - 6 - z * 2 + wv, a0[1] + L + 3)], (1.4, 1.2, 1., .6), MUD, .05, n=28)
    b = p['brow']
    for u, v, r, sg in ((4, -13.4, 5., -1), (14.4, -12.4, 5.4, 1)): q = T((u, v))[0]; f.orb(q[0], q[1], r + 1.6, r + 1.4, MUD, .08); f.eye(q[0], q[1], r, r * .96, GAZE, p['eyes'], (.36 * b + .1) * sg + p['a'] * .3, MUD[0], look=p['look']); f.flat((np.abs(X - q[0] - p['look'][0]) < 1.1) & (np.abs(Y - q[1] - p['look'][1]) < 3.1 * p['eyes']), MUD[0])
def idle(i):
    t, b, l, l2, l3 = sway(i); B = BASE; tn = tau * .5 * max(0, math.sin(tau * (t - .3))) ** 2
    return figure(t=t, worm=((10, -38), (14 + 1.2 * l, -62 - .4 * b), (2 + 1.8 * l2, -80 - 1.3 * b), (-14 + 1.9 * l3, -76 - 1.1 * b + .6 * l2), (-21 + 1.7 * l3, -63 - .4 * b + 1.2 * l3)), a=-.06 + .06 * l3, jaw=.25 + .13 * l2, eyes={7: .4, 8: .1, 9: .5}.get(i, .9), look=(-1.2 + 1.4 * max(0, math.sin(tau * (t - .5))), .3), tail=((-33, -11), (-43, -10 + .6 * l), (-52 - .6 * l2, -16 + 1.2 * l2), (-51 + 4 * l3, -26 + 1.4 * l2)), turn=tn, drip=(t * 2) % 1, bulge=())
STUB = ((-33., -11.), (-38., -10.), (-43., -12.), (-45., -17.))
AT = steps(BASE, None, dict(worm=((10, -38), (13, -58), (6, -73), (-7, -72), (-15, -62)), a=.02, eyes=.8, brow=.9, jaw=.1, turn=.6, t=.1, drip=.2), dict(worm=((10, -36), (11, -47), (10, -57), (4, -61), (-3, -59)), w=(9, 9.4, 9.4, 9, 9), a=.14, jaw=0., tail=STUB, turn=1.6, t=.2, drip=.4, bulge=(('riser', .75, 2.),)), dict(o=(3, 0), worm=None, tail=None, turn=2.9, bulge=(('main', .38, 6.4), ('riser', .9, 3.), ('side', .5, 2.)), t=.3, drip=.6, goo=((-2, -56, 1.8), (22, -60, 2.), (10, -70, 1.5))),
    dict(o=(-3, -2), out='drain', tout='riser', worm=((-30, -11), (-46, -11), (-60, -17), (-70, -25), (-79, -29)), w=(8, 7.8, 8, 8.4, 9), a=.05, jaw=1.3, eyes=1.1, brow=.9, tail=((10, -38), (11, -52), (17, -63), (28, -62)), turn=4., bulge=(('main', .12, 4.),), t=.4, goo=((-62, -44, 2.4), (-100, -64, 1.8), (-50, -34, 1.8), (-118, -52, 1.6))), dict(o=(-9, 0), worm=((-30, -11), (-50, -9), (-70, -15), (-87, -25), (-99, -26)), w=(7.4, 6.6, 6.8, 7.8, 9), a=.02, jaw=-.02, eyes=.8, brow=1.3, tail=((10, -38), (9, -54), (3, -64), (-8, -66)), turn=4.8, bulge=(), t=.5, goo=((-122, -52, 2.2), (-138, -46, 1.8), (-108, -60, 1.6), (-70, -40, 2.), (-132, -8, 2.))),
    dict(o=(-8, 0), worm=((-30, -11), (-49, -7), (-68, -11), (-85, -21), (-97, -23)), a=.10, jaw=.3, tail=((10, -38), (10, -52), (6, -63), (-3, -68)), t=.6, goo=((-130, -30, 2.2), (-146, -20, 1.8), (-112, -34, 1.6), (-80, -12, 2.), (-138, -1, 2.4))), dict(o=(-4, 0), worm=((-30, -11), (-40, -11), (-49, -14), (-56, -17), (-62, -17)), w=(8, 8, 8, 8.4, 9), a=.0, jaw=.15, eyes=.9, brow=.4, tail=((10, -38), (11, -46), (13, -52), (17, -55)), turn=3.6, t=.7, goo=((-134, -1, 2.2), (-116, -1, 2.4))), dict(o=(0, 0), worm=None, tail=None, bulge=(('main', .5, 5.),), peek=('riser', .7), turn=2.2, t=.8, goo=()), dict(out='riser', tout='drain', peek=None, bulge=(), worm=((10, -38), (13, -57), (5, -72), (-8, -70), (-15, -59)), w=BASE['w'], a=.02, jaw=.1, tail=STUB, turn=.7, t=.9, drip=.8))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i]); air = ~f.solid
    if i == 3: f.smoke([(CX + 6 + 9 * k, GROUND - 56 - 9 * k, 4.6 - k, .95) for k in range(3)] + [(CX - 46 - 7 * k, GROUND - 14 - 5 * k, 4 - k, .95) for k in range(3)], GOO, seed=4); dust(f, CX, GROUND - 1, 7, 40, .6, 3)
    if i == 4: f.glow(jet(CX - 44, GROUND - 14, math.pi + .16, 62, 24, .4) * air, PRESS); dust(f, CX + 20, GROUND - 1, 6, 26, .8, 3)
    if i == 5: f.glow(blast(CX - 137, GROUND - 25, 18, 1., 4) * air, PRESS); f.glow(jet(CX - 52, GROUND - 14, math.pi + .1, 48, 15, .6, .25, .8) * air, PRESS)
    if i == 6: f.glow(blast(CX - 138, GROUND - 25, 19, .42, 6) * air, PRESS)
    return f
CT = steps(BASE, None, dict(worm=((10, -38), (14, -62), (7, -82), (-8, -82), (-17, -71)), a=.05, jaw=.0, eyes=1.1, brow=-.3, look=(1.6, 0.), tail=((-33, -11), (-42, -10), (-49, -14), (-48, -22)), turn=.8, t=.1), dict(worm=((10, -36), (12, -51), (9, -65), (-1, -67), (-8, -59)), w=(9.2, 9.6, 9.6, 9, 9), a=.12, tail=STUB, turn=2., look=(-1.2, .3), brow=.2, t=.2, bulge=(('riser', .7, 2.),)), dict(worm=((10, -34), (10, -40), (9, -45), (6, -48), (1, -49)), a=.42, eyes=.5, tail=None, turn=3.4, t=.3, bulge=(('riser', .4, 3.6),), goo=((-34, -74, 1.8), (26, -56, 2.))), dict(worm=None, turn=5., t=.4, bulge=(('riser', .75, 5.), ('main', .55, 3.)), goo=((-10, -72, 2.2), (30, -74, 2.), (8, -86, 1.8), (18, -62, 1.6))),
    dict(bulge=(('main', .12, 5.),), peek=('drain', .9), turn=6., t=.5, goo=((-20, -50, 2.2), (42, -56, 2.), (-2, -70, 1.6))), dict(peek=('drain', 1.1), bulge=(), turn=6.3, t=.6, goo=((-28, -1, 2.2),)), dict(peek=None, bulge=(('main', .45, 6.),), turn=5., t=.7, goo=()), dict(peek=('riser', 1.), bulge=(), turn=3.4, t=.8), dict(peek=None, worm=((10, -34), (10, -41), (9, -47), (6, -51), (1, -52)), a=.36, eyes=.9, jaw=.2, turn=1.8, t=.88, goo=((-6, -60, 1.6), (25, -58, 1.8))), dict(worm=((10, -38), (13, -57), (5, -73), (-9, -71), (-16, -60)), w=BASE['w'], a=.02, tail=STUB, turn=.6, brow=.4, t=.95, goo=()), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:                                                 # the pressure he leaves behind him: it blows out of the mouth he is not in
        q = i - 4; h = (46, 58, 50, 40, 22)[q]; f.glow(np.maximum(tongue(CX + 10, GROUND - 46, h, 9, 4 * math.sin(i), i * .3, 3), .8 * tongue(CX + 5, GROUND - 46, h * .66, 7, -7, i * .4 + .3)) * (~f.solid) * (1. if i < 8 else .7), PRESS)
        if q < 4: f.glow(jet(CX - 44, GROUND - 12, math.pi + .05, 26 - 3 * q, 11, .3 * i, 0., .85) * (~f.solid), PRESS) if not f.p['peek'] else None
    return f
HT = steps(BASE, dict(o=(5, -2), worm=((10, -38), (18, -60), (19, -80), (9, -92), (-4, -89)), a=.62, jaw=1.1, eyes=.2, brow=-.8, turn=1., t=.1, tail=((-33, -11), (-44, -12), (-55, -12), (-64, -18)), goo=((-34, -92, 2.2), (-46, -76, 1.8), (-22, -104, 1.6)), bulge=(('riser', .6, 2.),)), dict(o=(9, 0), worm=((10, -38), (22, -57), (31, -76), (26, -93), (13, -97)), a=.86, jaw=1.2, eyes=.14, turn=2., t=.2, goo=((-44, -84, 2.2), (-60, -58, 1.8), (-34, -106, 1.6))), dict(o=(6, 0), worm=((10, -38), (19, -60), (15, -80), (1, -83), (-9, -72)), a=.12, jaw=.5, eyes=.6, brow=.2, turn=2.6, t=.35, tail=((-33, -11), (-42, -8), (-51, -10), (-56, -18)), goo=((-56, -44, 2.2), (-72, -14, 1.8), (-44, -76, 1.6)), bulge=()), dict(o=(3, 0), worm=((10, -38), (11, -60), (-3, -76), (-19, -70), (-26, -56)), a=-.12, jaw=.1, eyes=.8, brow=1.2, turn=2.2, t=.5, tail=BASE['tail'], goo=((-62, -1, 2.2), (-76, -1, 1.8))),
    dict(o=(1, 0), worm=((10, -38), (15, -62), (4, -80), (-12, -77), (-19, -65)), a=0., jaw=.2, turn=1.2, t=.7, goo=()), dict(o=(0, 0), worm=((10, -38), (14, -62), (2, -79.4), (-14, -75.6), (-21, -62.6)), a=-.05, brow=.8, turn=.4, t=.88), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
thin = lambda k: tuple(z * k for z in (8.4, 8.6, 8.8, 8.6, 9.))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(o=(5, 0), worm=((10, -38), (15, -63), (8, -86), (-7, -90), (-17, -79)), a=.1, jaw=1.2, eyes=1.2, brow=-.8, look=(0, 0), turn=3., t=.3, tail=((-33, -11), (-44, -11), (-54, -15), (-58, -25)), goo=(), bulge=(('riser', .5, 2.), ('main', .3, 3.))), dict(o=(4, 0), worm=((10, -38), (19, -61), (17, -83), (3, -88), (-7, -78)), a=.0, jaw=.8, eyes=1., look=(1.6, .6), turn=4., t=.4, bulge=(('main', .6, 4.),), pool=.2), dict(worm=((10, -38), (12, -61), (-1, -76), (-15, -70), (-23, -56)), w=thin(.94), a=-.3, jaw=.6, eyes=.8, look=(-1.4, 1.), tail=STUB, turn=5., t=.5, bulge=(('side', .5, 2.),), pool=.4), dict(worm=((10, -38), (12, -56), (0, -66), (-14, -58), (-22, -42)), w=thin(.86), a=-.62, eyes=.6, tail=None, bulge=(), t=.6, pool=.6),
    dict(worm=((10, -38), (10, -51), (-3, -57), (-18, -46), (-30, -28)), w=thin(.76), a=-.74, jaw=.7, eyes=.42, t=.7, pool=.8), dict(worm=((10, -38), (8, -48), (-5, -50), (-24, -36), (-40, -15)), w=thin(.64), a=-.12, jaw=.5, eyes=.3, t=.8, pool=1., goo=((-86, -16, 2.2), (-60, -30, 1.8))), dict(worm=((10, -38), (7, -46.6), (-6, -47), (-25, -32), (-42, -13.6)), w=thin(.54), a=-.03, jaw=.3, eyes=.18, t=.9, goo=((-94, -1, 2.2),)), dict(w=thin(.46), jaw=.2, eyes=.08, t=.95), dict(w=thin(.42), eyes=.03, t=.98))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i == 7: dust(f, CX - 56, GROUND - 1, 8, 26, .9, 4)
    if 2 <= i <= 6: f.glow(jet(CX + 25 + f.p['o'][0], GROUND - 20, -1.1, 30 - 3 * i, 7, .3 * i, 0., .9) * (~f.solid), PRESS); f.glow(jet(CX - 7 + f.p['o'][0], GROUND - 20, -2.2, 24 - 3 * i, 6, .4 * i, 0., .8) * (~f.solid), PRESS)          # every joint gives way
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'leech', PRESS, MUD
