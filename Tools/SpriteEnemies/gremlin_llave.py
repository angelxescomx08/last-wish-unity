"""Gremlin Mecánico: he takes apart whatever he finds, and there is always a piece left over. The spanner carries him, not the other way round."""
import kit; CANVAS = (320, 184, 192, 160); kit.canvas(*CANVAS)
from kit import *
SKIN = ramp('240e30', '562662', '92488a', 'cc7ea8', 'f6bcc4'); SUIT = ramp('3a1210', '8a3214', 'd8661c', 'f8a03e', 'ffd88a'); STEEL = ramp('12172a', '3a4664', '7487a2', 'b2c4d0', 'f2faf6'); RED = ramp('4c0e20', 'a42030', 'e8503e'); TAPE = ramp('5c4218', 'c89c2c', 'f6d85a', 'fffbd0'); BRASS = ramp('38200e', '8a5620', 'd49c3c', 'fae08a'); HAIR = ramp('101a24', '1c4048', '2f7c74', '66c49c'); TOOTH = ramp('6a5a4a', 'd8c490', 'fff6d0'); EAR = ramp('6a2450', 'c04c74')
EYE = ramp('3a5208', '96c814', 'ecf84a', 'ffffe4')
PALETTE = SKIN + SUIT + STEEL + RED + TAPE + BRASS + HAIR + TOOTH + EAR
#  body: hip and turn of the whole gremlin; b, b2: what his spine does between hip and neck; head: place (from the neck) and turn; sp: the spanner (middle of the handle, where its jaws look); n, n2: how far along the handle each hand holds it (None: the hand is free, at h / h2)
#  hw: where the head is, and how flat, when something heavy has sent it away from the body
#  f1, f2: feet; toe: how much they point down; ears: near and far (up +, down -); tail: its curve; grin, eye, look, tongue; tapes: strips of tape; patch: the shield he makes up; flat: how squashed he is
BASE = dict(hip=(2., -17.), rot=0., bow=0., head=(-8., -17., 0.), sp=(-1., -36., -.52), n=6., n2=-22., h=(0., 0.), h2=(0., 0.), f1=(-12., 0.), f2=(15., 0.), toe=(0., 0.), ears=(.75, .6), tail=((14., -14.), (27., -8.), (38., -13.), (40., -24.), (33., -28.)), grin=.35, eye=1., look=(-1.2, .3), brow=0., tongue=0., patch=0., strip=0., flat=1., screw=1., bits=(), t=0., front=1, pp=(-33., -24.), hw=None)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); fl = p['flat']; G = lambda *L: [(CX + q[0], min(GROUND + .5, GROUND + q[1] * fl)) + tuple(q[2:]) for q in L]; hp = p['hip']; cr, sr = math.cos(p['rot']), math.sin(p['rot'])
    B = lambda *L: G(*[(hp[0] + q[0] * cr - (q[1]) * sr + p['bow'] * (q[1] / 22.) ** 2 * cr, hp[1] + q[0] * sr + q[1] * cr) + tuple(q[2:]) for q in L])      # his own space: 0,0 is the hip and up is minus
    sx, sy, sa = p['sp']; cs, ss = math.cos(sa), math.sin(sa); S = lambda *L: [(CX + sx + u * .93 * cs - v * ss, min(GROUND + .5, GROUND + sy + u * .93 * ss + v * cs)) + tuple(z) for u, v, *z in L]
    # tail, and on the tail, the roll of tape
    T = [B((8, 0))[0]] + G(*p['tail']); f.limb(T, (3.4, 2.8, 2.2, 1.9, 1.6, 1.), SKIN, -.06, n=60); q = curve(T, .80); q2 = curve(T, .86); a = math.atan2(q2[1] - q[1], q2[0] - q[0]); f.orb(q[0] + 2.4 * math.cos(a), q[1] + 2.4 * math.sin(a), 5., 8.2, TAPE, -.25, rot=a); f.orb(q[0], q[1], 5., 8.2, TAPE, .02, rot=a); f.orb(q[0] - .4 * math.cos(a), q[1] - .4 * math.sin(a), 2.8, 4.8, BRASS, -.3, rot=a); f.limb([curve(T, k) for k in (.83, .9, 1.)], (1.8, 1.5, 1.), SKIN, .06, n=16)
    def foot(g, toe, lo):
        x, y = G(g)[0]; K = about((x, y - 4), -toe * .9); f.form([K(z) for z in ((x + 5, y - 6), (x + 6, y - 1), (x + 2, y + .5), (x - 10, y + .5), (x - 14, y - 2), (x - 9, y - 6.4), (x - 2, y - 9))], SKIN, 4, lo)
        for k in range(3): z = K((x - 14 + 3.6 * k, y - 2.6 - .5 * k)); f.orb(z[0], z[1], 2.7, 2.5, SKIN, lo + .1); w = K((x - 16 + 3.6 * k, y - 2 - .5 * k)); f.flat((np.abs(X - w[0]) < 1.1) & (np.abs(Y - w[1]) < 1.1), TOOTH[2])
    def leg(h, g, out, lo):                                       # bandy: the trouser is a balloon and the shin a stick
        a, (x, y) = B(h)[0], G(g)[0]; k = ((a[0] + x) / 2 + out, (a[1] + y - 6) / 2 - 1); f.limb([k, (x + 1, y - 6)], (3., 2.6), SKIN, lo, n=20); f.limb([a, ((a[0] + k[0]) / 2 + out * .5, (a[1] + k[1]) / 2), (k[0], k[1] + 2)], (7., 6.6, 5.2), SUIT, lo, n=30); f.stroke([(k[0] - 4.4, k[1] + 5), (k[0] + 4.8, k[1] + 5)], SUIT[4], .8); lo > 0 and (f.slab([(k[0] - 4.6, k[1] - 5), (k[0] + 2, k[1] - 5.6), (k[0] + 2.6, k[1] + .6), (k[0] - 4, k[1] + 1.2)], EAR, .7, line=SUIT[1]), [f.stroke([(k[0] + u, k[1] + v - 1), (k[0] + u + .2, k[1] + v + 1)], SUIT[4], .5) for u, v in ((-3, -5.4), (.4, -5.6), (-2.4, 1), (1, .8))])
    def arm(s, e, h, lo):                                         # long, thin, and with too much hand
        L = [s, e, h]; f.limb([s, ((s[0] + e[0]) / 2, (s[1] + e[1]) / 2 + .6), e, ((e[0] + h[0]) / 2, (e[1] + h[1]) / 2), h], (4.2, 3.2, 3.1, 3.5, 2.6), SKIN, lo, n=44)
    def hand(h, a, lo, on=True):                                   # a: where the knuckles look
        c, s = math.cos(a), math.sin(a); K = lambda *L: [(h[0] + u * c - v * s, h[1] + u * s + v * c) for u, v in L]
        f.form(K((-4, -4.4), (2, -5.4), (5, -4), (5, 4), (2, 5.4), (-4, 4.4)), SKIN, 4, lo + .06)
        for k in range(3): v = -3.6 + 3.6 * k; f.limb(K((1, v), (5.4, v * 1.1), (5, v * 1.05) if on else (10, v * 1.5)), (1.9, 2., 1.7 if on else 1.), SKIN, lo + .16, n=14)
    def spanner():
        f.form(S((-34, -5.4), (-39, -8.4), (-46, -7.6), (-50, -3), (-50, 3), (-46, 7.6), (-39, 8.4), (-34, 5.4)), STEEL, 4, .06); q = S((-42.4, 0))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 4., STEEL[0]); f.norim |= np.hypot(X - q[0], Y - q[1]) < 5
        f.form(S((-36, -5, 1), (0, -4.6), (46, -5, 1), (46, 5, 1), (0, 4.6), (-36, 5, 1)), STEEL, 4, .08); f.slab(S((-30, -2), (40, -2), (40, 2), (-30, 2)), RED, .52, .1, line=STEEL[1]); f.stroke(S((-32, -3.6), (44, -3.6)), STEEL[4], .5)
        f.form(S((42, -5), (49, -8), (53, -15), (62, -20), (74, -18.6), (82, -11.4, 1), (80, -6.4, 1), (69, -7.6), (64.6, -4.4), (63.6, 0), (65, 4.8), (69, 7.4), (78, 8.2, 1), (79.6, 13.6, 1), (72, 19), (61, 20), (53, 15), (49, 8), (42, 5)), STEEL, 7, .06, .08); f.stroke(S((55, -13.6), (62, -17.4), (72, -16)), STEEL[4], .7); f.stroke(S((56, 9), (57, 0), (56, -8)), STEEL[1], .7); f.stroke(S((74, -14), (78, -11)), STEEL[1], .5)
    foot(p['f2'], p['toe'][1], -.16); leg((7, 0), p['f2'], 4, -.16)
    N = B((-2, -21))[0]; s2, s1 = B((-9, -17))[0], B((7, -17))[0]; g1 = S((p['n'], 0))[0] if p['n'] is not None else G(p['h'])[0][:2]; g2 = S((p['n2'], 0))[0] if p['n2'] is not None else G(p['h2'])[0][:2]
    far = lambda: (arm(s2, ((s2[0] + g2[0]) / 2 - 3, (s2[1] + g2[1]) / 2 + 6), g2, -.12))
    if not p['front']: spanner()
    far()
    # overalls, a size too big, with one brace gone
    f.form(B((-9, -20), (-13, -10), (-14, 0), (-8, 7), (4, 8), (13, 2), (14, -8), (10, -19), (1, -23)), SKIN, 8, .0)
    f.form(B((-12, -13), (-15, -2), (-10, 7), (3, 9), (14, 4), (15, -6), (12, -13), (2, -11)), SUIT, 8, .05, .16, 4); f.form(B((-9, -18), (-11, -11), (4, -9.6), (5, -17.6)), SUIT, 3, .10); f.limb(B((4, -17), (8, -21), (12, -14)), (1.6, 1.6, 1.6), SUIT, .16, n=20); f.stroke(B((-9, -8), (-8.6, -4), (1, -3.6), (3, -8)), SUIT[1], .6)
    q = B((-7, -14.6))[0]; f.orb(q[0], q[1], 1.6, 1.6, BRASS, .2); q = B((3.4, -15))[0]; f.orb(q[0], q[1], 1.6, 1.6, BRASS, .2); 
    f.form(B((-14.6, -3.4), (-4, -.6), (6, -1), (14.6, -4.6), (14.8, -.6), (6, 3), (-4, 3.4), (-14.6, .4)), HAIR, 2, -.02); q = B((-6.4, 1.2))[0]; f.slab([(q[0] - 3, q[1] - 2.8), (q[0] + 3, q[1] - 2.2), (q[0] + 3, q[1] + 2.8), (q[0] - 3, q[1] + 2.2)], BRASS, .8, .3); f.flat((np.abs(X - q[0]) < 1.4) & (np.abs(Y - q[1]) < 1.1), HAIR[0])
    q = B((11, 1))[0]; f.stroke([(q[0] - 2, q[1]), (q[0] - 3, q[1] + 10)], STEEL[3], 1.1); f.stroke([(q[0] + 2, q[1]), (q[0] + 2.4, q[1] + 7)], RED[2], 1.4); f.form([(q[0] - 5, q[1] - 2), (q[0] + 5, q[1] - 3), (q[0] + 5, q[1] + 3), (q[0], q[1] + 4.6), (q[0] - 5, q[1] + 4)], HAIR, 2, .1); f.stroke([(q[0] - 4.4, q[1] + .6), (q[0] + 4.4, q[1] - .2)], HAIR[0], .6)
    for x, y in ((9, -8), (-11, -9)): q = B((x, y))[0]; f.flat((np.hypot((X - q[0]) / 2.6, (Y - q[1]) / 1.8) < 1) & (BAYER < .7), SUIT[1])
    foot(p['f1'], p['toe'][0], .04); leg((-6, 0), p['f1'], -4, .04)
    if p['front']: spanner()
    pa = sa
    hand(g2, pa + 1.57 if p['n2'] is not None else p['h2'][2], -.04, p['n2'] is not None)
    if p['patch'] > 0: patch(f, G, p)
    if p['strip'] > 0: q = curve(T, .80); f.limb([(q[0], q[1] - 6), ((q[0] + g1[0]) / 2, min(q[1], g1[1]) - 2 - 6 * math.sin(p['t'] * 20)), g1], (2., 2.4, 2.), TAPE, .16, n=40)
    e1 = ((s1[0] + g1[0]) / 2 + 8, (s1[1] + g1[1]) / 2 + 7); arm(s1, e1, g1, .06); hand(g1, pa + 1.57 if p['n'] is not None else p['h'][2], .08, p['n'] is not None)
    # head: a bat that studied mechanics
    hd = p['head']; o = B((hd[0], hd[1] - 21))[0] if not p['hw'] else (CX + p['hw'][0], GROUND + p['hw'][1]); fl = p['hw'][2] if p['hw'] else fl; r = hd[2] + p['rot']; c, s = math.cos(r), math.sin(r); K = lambda *L: [(o[0] + q[0] * c - q[1] * s, min(GROUND + .5, o[1] + (q[0] * s + q[1] * c) * fl)) + tuple(q[2:]) for q in L]
    e1_, e2_ = p['ears']
    def ear(sg, up, lo):
        E = lambda *L: K(*[(sg * (12.4 + u), -3 + v - up * 11 * (max(0, u) / 26.) ** 1.4) + tuple(z) for u, v, *z in L]); f.form(E((-2, -4), (6, -8), (14, -5.6), (19, -6.6, 1), (22, -1), (30, 7, 1), (20, 12), (8, 11), (-2, 6)), SKIN, 4, lo); f.form(E((1, -2), (8, -4.6), (17, -1), (25, 5.6), (14, 7.6), (4, 5)), EAR, 3, lo + .1); f.stroke(E((2, 1), (10, 1.4), (19, 4)), SKIN[1], .6)
    ear(-1, e2_, -.12)
    h = f.form(K((-15, -4), (-13, -12), (-5, -17), (5, -17), (14, -11), (16.6, -2), (13, 7), (5, 12.4), (-6, 13), (-14, 8)), SKIN, 9, .06, .08, 2)
    # brush of hair, stiff with grease
    for x, a_, L in ((-3, -1.9, 9), (0, -1.62, 13), (3, -1.3, 11), (6, -1., 8)): f.slab(K((x - 2, -14.6), (x + 2.4, -14.6), (x + math.cos(a_) * L, -15 + math.sin(a_) * L)), HAIR, .74 - .1 * (x > 2))
    g = p['grin']; up = [(-13.6, 3.4), (-8, 6), (-1, 6.8), (6, 5), (11.4, .4)]; dn = [(9, 5 + 3 * g), (3, 9 + 4.6 * g), (-4, 9.6 + 4.6 * g), (-10.6, 7 + 3.4 * g)]; z = ring(K(*up, *dn)); f.flat(grow(z) & h, SKIN[0]); f.flat(z, SKIN[0])
    if p['tongue'] > 0: f.form(K((-9, 8 + 3 * g), (-12, 12 + 3 * g), (-10, 16 + 3 * g), (-6, 15 + 3 * g), (-3, 9 + 3 * g)), RED, 2, .2)
    for (x, y), L in zip(((-11.4, 4.2), (-7.4, 6), (-3.2, 6.7), (1, 6.5), (5, 5.2), (8.4, 2.8)), (3.4, 4., 3., 4.2, 3.4, 2.6)): f.slab(K((x - 1.8, y - .6), (x + 1.8, y - .6), (x + 1.3, y + L * (.72 + .3 * g)), (x - 1.3, y + L * (.72 + .3 * g))), TOOTH, .92, .3)
    for (x, y), L in zip(((-8.6, 8.4 + 3.6 * g), (-1.6, 9.8 + 4.4 * g), (5.4, 7.6 + 3.6 * g)), (2.4, 3., 2.6)): f.slab(K((x - 1.5, y), (x + 1.5, y), (x, y - L * (.5 + .6 * g))), TOOTH, .8)
    if p['screw'] > 0: q, q2 = K((-10, 7.4 + 2 * g), (-20, 9 + 2 * g)); f.limb([q, q2], (1.2, 1.2), STEEL, .2, n=12); f.stroke([(q2[0] - 1, q2[1] - 2.8), (q2[0] - .6, q2[1] + 2.8)], STEEL[4], 1.1)
    # two lanterns for eyes; over the near one, the loupe he found inside a clock
    for x, y, w, near in ((-8.6, -6., 5., 0), (4.4, -5.6, 6.4, 1)):
        q = K((x, y))[0]; w2 = w * max(.3, fl); f.flat((np.hypot((X - q[0]) / (w + 1.2), (Y - q[1]) / (w2 + 1.2)) < 1) & h, SKIN[0]); e = p['eye']
        if near: f.orb(q[0], q[1], w + 1.8, w2 + 1.8, BRASS, .04); f.flat(np.hypot((X - q[0]) / (w + .1), (Y - q[1]) / (w2 + .1)) < 1, SKIN[0])
        if e > .12:
            z = (np.hypot((X - q[0]) / (w - .3), (Y - q[1]) / (w2 - .3)) < 1) & (np.abs(Y - q[1] - .4) < w2 * e); f.glow(np.where(z, .92 - .5 * np.hypot((X - q[0] + 1) / w, (Y - q[1] + 1) / w2) ** 2, 0), EYE); d = 2.1 if near else 1.75; f.flat(np.hypot(X - q[0] - p['look'][0] * w * .3, Y - q[1] - p['look'][1] * w * .4) < d, SKIN[0])
        else: f.stroke([(q[0] - w + .6, q[1]), (q[0], q[1] + 1.4), (q[0] + w - .6, q[1])], SKIN[3], .8)
    b = p['brow']; f.form(K((-15.8, -10 - b), (-12, -13.6), (-3, -10.8 + 2 * b), (-3, -8.8 + 2 * b), (-9, -10.8 + b)), HAIR, 2, .1); f.form(K((-1.8, -11.4 + 2 * b), (6, -16.4), (13.6, -13 - b), (12, -11.4 - b), (5, -13.8), (-1, -9.4 + 2 * b)), HAIR, 2, .14); f.stroke(K((11.6, -6), (16, -5)), BRASS[1], .9)
    # a nose like a spout
    f.form(K((-6, -3), (-4, 2), (-5.4, 4.6), (-10, 4.8), (-16, 7.2), (-21.6, 6.4), (-21.6, 3), (-15.6, 1), (-9.6, -2.4)), SKIN, 4, .16); q = K((-18.6, 6.4))[0]; f.flat(np.hypot((X - q[0]) / 1.3, Y - q[1]) < .8, SKIN[0]); q = K((-10, 1.8))[0]; f.orb(q[0], q[1], 1.3, 1.2, SKIN, .3)
    ear(1, e1_, .06); q = K((31, -9.4 - e1_ * 6.4))[0]; f.flat(np.abs(np.hypot(X - q[0], Y - q[1] - 1) - 2.1) < .8, BRASS[3])
    for k, (x, y) in enumerate(p['bits']): x, y = G((x, min(y, -1.6)))[0]; a = k * 1.3 + p['t'] * 20; c, s = math.cos(a), math.sin(a); f.limb([(x - 3.4 * c, y - 3.4 * s), (x + 3 * c, y + 3 * s)], (.9, 1.2), STEEL, .3, n=14); f.limb([(x + 3 * c - 2 * s, y + 3 * s + 2 * c), (x + 3 * c + 2 * s, y + 3 * s - 2 * c)], (1.2, 1.2), BRASS, .25, n=12)
    f.p = p; f.jaws = S((74, 0))[0]; return f
def patch(f, G, p):                                                # a pot lid, a plank, a cog and faith: the tape does the rest
    k = p['patch']; x, y = p['pp']; Q = lambda *L: G(*[(x + a, y + b) for a, b in L]); f.slab(Q((-6, -27), (5, -29), (7, 24), (-4, 25)), BRASS, .42, .3); [f.stroke(Q((-3 + 3.4 * j, -26), (-1.6 + 3.4 * j, 22)), BRASS[0], .5) for j in range(3)]
    c = Q((15, -13))[0]; m = np.zeros((H, W), bool)
    for j in range(8): a = j * tau / 8 + .2 + k; m |= poly([(c[0] + math.cos(a + u) * v, c[1] + math.sin(a + u) * v) for u, v in ((-.24, 6), (-.16, 11), (.16, 11), (.24, 6))])
    m |= np.hypot(X - c[0], Y - c[1]) < 8.4; f.part(m, BRASS, relief(m, 3) + .08); f.flat(np.hypot(X - c[0], Y - c[1]) < 2.6, BRASS[0])
    c = Q((0, 0))[0]; f.orb(c[0], c[1], 19.6, 19.6, STEEL, .0); f.orb(c[0], c[1], 16., 16., STEEL, .08, line=STEEL[1]); f.orb(c[0] + 1, c[1] + 1, 4., 4., RED, .1); d = Q((-9, -10))[0]; f.stroke([(d[0] - 2, d[1] + 5), d, (d[0] + 6, d[1] - 3)], STEEL[4], .8)
    for j, (a, b, w) in enumerate((((-23, 10), (22, -9), 2.4), ((-17, -16), (17, 17), 2.4), ((-4, -23), (5, 22), 2.2))):
        q = min(1, max(0, k * 3 - j)); 
        if q <= 0: continue
        e = (a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q); n = math.hypot(b[0] - a[0], b[1] - a[1]); nx, ny = -(b[1] - a[1]) / n * w, (b[0] - a[0]) / n * w; ux, uy = (b[0] - a[0]) / n, (b[1] - a[1]) / n
        f.slab(Q((a[0] + nx, a[1] + ny), (a[0] - ux * 2, a[1] - uy * 2), (a[0] - nx, a[1] - ny), (e[0] - nx, e[1] - ny), (e[0] + ux * 2, e[1] + uy * 2), (e[0] + nx, e[1] + ny)), TAPE, .8 - .16 * (j % 2), .2); f.stroke(Q((a[0] + nx * .5, a[1] + ny * .5), (e[0] + nx * .5, e[1] + ny * .5)), TAPE[1], .4)
def idle(i):
    t, b, l, l2, l3 = sway(i); h = abs(math.sin(tau * t)); up = {7: .5, 8: 1, 9: 1, 10: 1, 11: 1, 12: .6}.get(i, 0)      # it weighs a great deal, and he will not say so
    return figure(hip=(2 + 1.5 * l, -17 - 1.2 * h), rot=.05 * l, head=(-8 - .6 * l2, -17 + .5 * h, .05 * l2 + .05 * up), sp=(-1 + 1.2 * l, -36 - 1.4 * h + .4 * l2, -.52 + .035 * l3), f1=(-12, -2.4 * max(0, l) ** 1.5), f2=(15, -2.4 * max(0, -l) ** 1.5), toe=(.3 * max(0, l), .3 * max(0, -l)), ears=(.75 + .16 * l3 - (.7 if i in (4, 15) else .3 if i in (5, 16) else 0), .6 + .16 * l2 - (.7 if i in (5, 6) else 0)),
        tail=((14, -14), (27, -8 + l), (38 + l2, -13 + 1.4 * l2), (40 + 2.4 * l3, -24 + l3), (33 + 3 * l3, -28 - l2)), look=(-1.2 + 2.6 * up, .3 - 1.3 * up), eye={18: .5, 19: .08, 20: .55}.get(i, 1.), grin=.35 + .1 * l2 + .25 * up, brow=-.5 * up)
AT = steps(BASE, None, dict(hip=(7, -17), rot=.22, head=(-6, -17, .10), sp=(8, -34, -.18), f1=(-11, -3), toe=(.5, 0), ears=(1.1, .9), tail=((18, -12), (30, -5), (41, -9), (46, -19), (40, -26)), look=(2, -.4), eye=1.1, grin=.2), dict(hip=(13, -17), rot=.52, head=(-3, -17, .06), sp=(20, -28, .16), f1=(-6, -10), f2=(17, 0), toe=(.9, .3), ears=(-.3, 0.), look=(2, 0), eye=1.2, brow=-1., grin=.7, tail=((24, -10), (36, -3), (48, -4), (55, -13), (50, -21))), dict(hip=(1, -14), rot=-.34, head=(-9, -16, -.14), sp=(14, -26, .20), f1=(-18, 0), f2=(12, 0), toe=(0, .5), ears=(1.3, 1.2), look=(-1.6, .3), eye=.8, brow=1., grin=.5, tail=((14, -12), (28, -14), (36, -24), (34, -34), (26, -36))),
    dict(hip=(6, -62), rot=.72, head=(-6, -16, -.5), sp=(-14, -66, -1.98), n=2., n2=-24., f1=(28, -44), f2=(36, -56), toe=(-.9, -.9), ears=(-.7, -.5), eye=1.2, brow=0., grin=1.1, tongue=1., look=(-1.6, .6), tail=((18, -70), (30, -78), (42, -74), (48, -64), (44, -56))), dict(hip=(-34, -47), rot=-.86, head=(-8, -16, .62), sp=(-70, -27, -3.38), n=-6., n2=-30., f1=(-8, -68), f2=(-2, -54), toe=(-1.6, -1.4), ears=(1.5, 1.4), eye=1.15, brow=1., grin=1.2, look=(-1.6, .6), tail=((-24, -58), (-12, -74), (-2, -88), (-10, -98), (-20, -95)), bits=((-104, -44), (-126, -60), (-88, -58))), dict(hip=(-46, -31), rot=-.20, head=(-8, -17, .12), sp=(-70, -13, -3.15), n=None, h=(-34, -36, 2.4), n2=None, h2=(-66, -44, -2.2), f1=(-60, -17), f2=(-34, -16), toe=(0, 0), ears=(-.2, 0.), brow=.4, grin=1., tongue=0., look=(-1.2, 1.), tail=((-32, -26), (-18, -24), (-8, -32), (-10, -44), (-20, -46)), bits=((-128, -26), (-140, -8), (-80, -76))),
    dict(hip=(-28, -20), rot=.12, head=(-8, -17, 0.), sp=(-38, -40, -2.28), n=0., n2=-24., f1=(-40, -2), f2=(-14, 0), ears=(1.1, .9), grin=.4, brow=.4, look=(-1.4, -.8), bits=((-142, -2),), tail=((-14, -16), (0, -9), (10, -14), (14, -26), (8, -31))), dict(hip=(-12, -17), rot=.14, head=(-8, -17, .04), sp=(-14, -46, -1.36), n=4., n2=-23., f1=(-26, 0), f2=(4, -3), ears=(.4, .3), brow=0., look=(0, -1), bits=(), tail=((0, -13), (14, -7), (25, -11), (30, -21), (24, -28))), dict(hip=(0, -17), rot=.03, head=BASE['head'], sp=(-3, -38, -.72), n=6., n2=-22., f1=(-14, 0), f2=(13, 0), ears=(.9, .8), look=(-1.2, .3), tail=((12, -14), (25, -8), (36, -13), (39, -24), (33, -29))))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**{**AT[i], 't': i / 10})
    if i == 2: dust(f, CX + 88, GROUND - 1, 5, 14, .8, 2)
    if i == 4: sweep(f, CX + 2, GROUND - 40, 100, 5.55, 4.0, 22, 1.)
    if i == 5: sweep(f, CX - 44, GROUND - 40, 92, 4.35, 2.9, 20, .8); f.glow(blast(CX - 132, GROUND - 6, 25, 1.05, 3, .62) * (~f.solid), FIRE); dust(f, CX - 128, GROUND - 1, 9, 34, 1.1, 2); sparks(f, [(CX - 130 + 30 * math.cos(j * 1.3), GROUND - 10 - 24 * abs(math.sin(j * 2.2)), 1.2) for j in range(6)])
    if i == 6: dust(f, CX - 124, GROUND - 2, 9, 40, .8, 2)
    return f
STAND = dict(front=0, sp=(33., -43., -1.66), n=None, n2=None)
CT = steps(BASE, None, dict(sp=(12, -44, -.98), hip=(4, -17), rot=.10, look=(1.6, -.4), ears=(1., .8), tail=((16, -13), (30, -8), (42, -12), (46, -22), (40, -29))), dict(STAND, hip=(3, -17), rot=.16, h=(26, -30, 0.), h2=(-20, -24, 2.6), head=(-7, -17, .12), look=(2, .3), tail=((14, -12), (26, -6), (36, -12), (34, -24), (28, -30)), grin=.5), dict(strip=.6, hip=(0, -16), rot=-.10, h=(-22, -40, 3.4), h2=(-46, -40, 2.2), head=(-9, -18, -.05), look=(-1.4, .8), patch=.02, pp=(-36, -24), brow=.4, grin=.2, tail=((14, -12), (24, -6), (31, -13), (26, -24), (17, -30)), ears=(.4, .4)), dict(strip=1., patch=.34, h=(-16, -14, 2.6), h2=(-50, -36, 2.), hip=(1, -16), rot=.02, ears=(1.1, 1.)), dict(patch=.62, h=(-20, -40, 3.6), h2=(-52, -20, 2.6), hip=(0, -15), rot=-.06, ears=(.4, .5)), dict(patch=.88, h=(-17, -12, 2.4), h2=(-50, -38, 2.), hip=(1, -16), rot=.03, ears=(1.1, 1.), grin=.6), dict(patch=1., strip=0., pp=(-38, -31), h=(-17, -20, 3.), h2=(-58, -28, 2.6), hip=(-1, -19), rot=-.08, head=(-8, -18, .05), ears=(1.5, 1.4), grin=1., brow=-.6, eye=1.15, look=(-1.2, 0)),
    dict(pp=(-37, -29), h=(-16, -18, 3.), hip=(0, -17), ears=(1.2, 1.)), dict(pp=(-34, -27), h=(-13, -17, 3.), look=(1.6, 0), grin=.5, brow=0., eye=1.), dict(front=1, sp=(9, -42, -.92), n=6., n2=-22., patch=0., hip=(3, -17), rot=.04, head=(-8, -17, 0.), ears=(.8, .7), look=(-1.2, .3), grin=.4, tail=BASE['tail'], eye=1.), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12}); p = f.p
    if p['patch'] > .1:
        c = (CX + p['pp'][0], GROUND + p['pp'][1]); k = i - 3; d = np.hypot(X - c[0], Y - c[1]); g = (X - c[0]) * .7 + (Y - c[1]) * .7 - (-26 + 11 * k); z = f.solid & (d < 17) & (np.abs(g) < 1.8); f.glow(np.where(z, .9, 0), EYE)
        for j in range(5): a = j * 1.26 + i * .3; q = (c[0] + (25 + 2 * (i % 2)) * math.cos(a), c[1] + 25 * math.sin(a)); n = 2.2 + ((i + j) % 3) * 1.3; dx, dy = np.abs(X - .5 - round(q[0])), np.abs(Y - .5 - round(q[1])); f.glow(np.where(~f.solid & (Y < GROUND) & ((dx < .6) & (dy < n) | (dy < .6) & (dx < n)), .95 - .16 * (dx + dy), 0), EYE)
    return f
HT = steps(BASE, dict(hip=(12, -22), rot=.46, head=(-5, -18, .22), sp=(16, -44, -.12), f1=(-10, -16), f2=(16, -4), toe=(1., .4), ears=(-1., -.9), eye=.1, grin=1., brow=-1., screw=0., bits=((-34, -58), (-20, -84), (-44, -40)), tail=((22, -18), (32, -30), (36, -44), (28, -52), (20, -48))), dict(hip=(20, -20), rot=.66, head=(-4, -18, .30), sp=(26, -44, .05), f1=(-2, -20), f2=(22, -2), bits=((-52, -62), (-30, -96), (-62, -34)), tail=((30, -16), (42, -28), (46, -42), (38, -51), (29, -48))), dict(hip=(16, -16), rot=.20, head=(-7, -16, .02), sp=(13, -35, -.30), f1=(4, 0), f2=(26, 0), toe=(0, 0), ears=(.2, 0.), eye=.6, grin=.6, bits=((-70, -40), (-38, -72), (-78, -8)), tail=((26, -12), (38, -4), (50, -6), (55, -17), (48, -24))), dict(hip=(10, -17), rot=-.10, head=(-9, -16, -.12), sp=(5, -37, -.62), f1=(-6, -3), f2=(20, 0), ears=(1.3, 1.2), eye=.1, grin=.2, bits=((-80, -2), (-48, -24)), tail=((20, -13), (32, -6), (42, -13), (42, -25), (34, -28))), dict(hip=(5, -17), rot=.06, head=(-8, -17, .10), sp=(2, -36, -.46), f1=(-10, 0), f2=(17, -2), ears=(.2, .2), eye=.7, brow=.8, grin=.35, bits=((-82, -2), (-52, -2))), dict(new=1, brow=.4, ears=(1., .9), hip=(3, -17)), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 7})
#  the spanner has been waiting years for this
UP = dict(n=4., n2=-26., front=1)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], bits=((-70, -40),)), dict(UP, hip=(8, -18), rot=-.05, head=(-7, -18, .1), sp=(-4, -52, -1.28), f1=(-6, 0), f2=(20, 0), toe=(0, 0), ears=(1.2, 1.1), look=(1.2, -1.5), eye=1.15, brow=-1., grin=.8, screw=0., bits=(), tail=((20, -12), (32, -5), (42, -10), (43, -22), (36, -27))), dict(hip=(4, -19), rot=.06, sp=(-8, -56, -1.66), look=(-.6, -1.7), f1=(-10, -3), ears=(.4, .3), eye=1.25), dict(hip=(3, -17), rot=-.06, sp=(-2, -50, -1.05), look=(1.6, -1.4), f1=(-9, 0), f2=(16, -3), ears=(-.2, 0), grin=1.1), dict(hip=(2, -14), rot=0., sp=(0, -36, -.34), head=(-8, -13, .12), look=(1.8, -1.), f2=(18, 0), f1=(-14, 0), ears=(-.9, -.8), eye=1.3),
    dict(front=1, n=None, n2=None, hip=(18, -16), sp=(26, -13, .02), flat=.30, hw=(-38, -11, .55), head=(0, 0, -.08), h=(-6, -2, 3.1), h2=(-70, -2, 3.1), f1=(44, 0), f2=(62, 0), toe=(-1.4, -1.4), ears=(1.2, 1.2), eye=.1, grin=1., tongue=1., bits=((-30, -46),), tail=((54, -20), (64, -30), (74, -26), (82, -12), (90, -6))), dict(flat=.42, sp=(26, -18, .06), hw=(-39, -16, .72), bits=((-58, -60),), eye=1.1, look=(1., -1.)), dict(flat=.30, sp=(26, -13, 0.), hw=(-38, -12, .62), eye=.7, look=(-1.4, .6), bits=((-78, -36),)), dict(bits=((-90, -3),), eye=.45), dict(bits=((-97, -3),), eye=0., look=(-1.6, 1)))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 17})
    if i in (7, 8, 9): dust(f, CX + 14, GROUND - 1, 11, 58, 1.2 - .35 * (i - 7), 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'imp', EYE, STEEL
