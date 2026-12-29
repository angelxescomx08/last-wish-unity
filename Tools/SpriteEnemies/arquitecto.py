"""Arquitecto Imposible: his arm goes into one drawing and comes out of another, much bigger. Count his feet: the plans are fine, it is you who is wrong."""
import kit; CANVAS = (470, 226, 316, 202); kit.canvas(*CANVAS)
from kit import *
PAPER = ramp('34345a', '74769c', 'b0b2c8', 'e0dee2', 'fdfaf0'); BLUE = ramp('08103a', '10246c', '1c46ac', '3c78dc', '80b4f4', 'd4ebff'); BRASS = ramp('38180e', '8a4818', 'd08a26', 'f6c84c', 'fff4b8'); RED = ramp('3e0e22', '84243a', 'c8463e', 'f08a62', 'ffccaa'); STEEL = ramp('2a2c48', '6a7090', 'b4bcd0', 'f4f8fc')
CYAN = ramp('1a5cae', '2fa4e4', '78e2f6', 'd2fff8', 'ffffff')
PALETTE = PAPER + BLUE + BRASS + RED + STEEL
#  a gate is a drawing you can put your arm through: (middle, half its width, half its height). g1: where his arm goes in; g2: where it comes out, and there it is a giant's: w its wrist, hi, na, pe: the compass: hinge, needle, pencil
#  h2, h3: hands that push instead of holding (gate, wrist, which way: -1 left, 1 right); B: the other arm: elbow, wrist, where the hand points, what it does (0 holds the plan, 1 fist on the hip, 2 a finger up, 3 it is inside g3); plan: how much of it is unrolled
#  head; eyes; brow; mouth; hat: how the house on his head has moved; smoke: its chimney; tails: the coat arrives late; f: his feet (two or three, as you like)
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., head=(0., 0., 0.), eyes=.66, brow=.7, mouth=0., hat=(0., 0.), g1=((-36., -72.), (6., -3.), (0., 15.)), A=((-24., -66.),), g2=((-84., -112.), (24., -4.), (9., 5.)), w=(-83., -84.), hi=(-83., -66.), na=(-101., -3.), pe=(-62., -3.), hold=1, h2=None, h3=None, g3=None, B=((33., -66.), (41., -82.), -1.2, 0), plan=(1., .06, 0.), tails=0., f1=(-17., 0.), f2=(1., 0.), f3=(18., 0.), lit=1., look=(-1., .6), draw=None, walls=(), sheet=0., fort=0., house=None)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'] * .93, p['wide'], 100., .05); P = lambda *L: [at(q) for q in L]; F = lambda q: (CX + q[0], GROUND + q[1]); add = lambda a, b, k=1.: (a[0] + b[0] * k, a[1] + b[1] * k); tl = p['tails']; D = lambda *L: P(*[(q[0] + tl * max(0., min(1.4, (60 + q[1]) / 44)),) + tuple(q[1:]) for q in L])
    def line(a, b, k=1., w=.75):
        dx, dy = b[0] - a[0], b[1] - a[1]; t = np.clip(((X - a[0]) * dx + (Y - a[1]) * dy) / (dx * dx + dy * dy or 1), 0, 1); return np.where(np.hypot(X - a[0] - dx * t, Y - a[1] - dy * t) < w, k, 0)
    def gate(g, world=1):                                              # the paper on which the world is thinner
        c = F(g[0]) if world else at(g[0]); u, v = g[1], g[2]; Q = [add(add(c, u, i), v, j) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; m = poly(Q); f.part(m, BLUE, .10 + .12 * noise(X * .1, Y * .1, 3), 0, line=BLUE[0]); hot = np.zeros((H, W))
        for k in (-.5, 0, .5): f.flat(m & (line(add(add(c, u, k), v, -1), add(add(c, u, k), v, 1), 1, .5) > 0), BLUE[2]); f.flat(m & (line(add(add(c, v, k), u, -1), add(add(c, v, k), u, 1), 1, .5) > 0), BLUE[2])
        for a, b in zip(Q, Q[1:] + Q[:1]): e = ((b[0] - a[0]) * .10, (b[1] - a[1]) * .10); L = math.hypot(*e) or 1; e = (e[0] / L * 3.4, e[1] / L * 3.4); hot = np.maximum(hot, line(add(a, e, -1), add(b, e), .84, .95))
        f.glow(hot * p['lit'], CYAN); return c, m
    def through(L, wid, r, c, d, m, lo=0., tex=None):                  # a sleeve cut by the plane of the paper: d says towards where it exists
        z, v, q, e = tube(L, wid, 50); s = (X - c[0]) * d[0] + (Y - c[1]) * d[1]; z &= s >= 0; f.part(z, r, v + lo + (tex(q, e) if tex else 0)); return z, q, e
    folds = lambda n, k=.16: lambda q, d: -k * (np.sin(q * n + 2.2 * d) > .55) + .06 * (noise(X * .3, Y * .3, 6) - .5)
    # --- the compass, as tall as you are
    def compass(h, a, b):
        def leg(e, kind):
            L = math.hypot(e[0] - h[0], e[1] - h[1]) or 1; ux, uy = (e[0] - h[0]) / L, (e[1] - h[1]) / L; z = lambda k: (h[0] + ux * k, h[1] + uy * k)
            if kind: f.limb([z(L - 19), z(L - 6)], (3., 3.), RED, .14, n=14); f.limb([z(L - 6), z(L - 1)], (2.6, .5), PAPER, .2, n=10); f.flat(np.hypot(X - z(L - .6)[0], Y - z(L - .6)[1]) < 1.1, BLUE[0])
            else: f.limb([z(L - 20), z(L)], (1.7, .5), STEEL, .24, n=18)
            f.limb([z(2), z(L * .35), z(L - 17)], (3.2, 4., 2.6), BRASS, .08, lambda q, d: -.30 * (np.abs(q - .52) < .03) - .26 * (np.abs(d) < .22) * (q > .12) * (q < .46), n=36); q = z(L - 17); f.orb(q[0], q[1], 3.8, 3.8, BRASS, .16); f.orb(q[0], q[1], 1.4, 1.4, STEEL, .2)
        front = b[1] >= a[1]; front or leg(b, 1); front and leg(a, 0); g = lambda e, k: (h[0] + (e[0] - h[0]) * k, h[1] + (e[1] - h[1]) * k); r = [g(a, .42), ((g(a, .42)[0] + g(b, .42)[0]) / 2, (g(a, .42)[1] + g(b, .42)[1]) / 2 + 4), g(b, .42)]; f.limb(r, (1.5, 1.5, 1.5), STEEL, .1, lambda q, d: -.3 * ((q * 14) % 1 < .4), n=24); f.orb(r[1][0], r[1][1], 3.4, 3.4, BRASS, .1); leg(b, 1) if front else leg(a, 0)
        f.orb(h[0], h[1], 7.2, 7.2, BRASS, .06); f.flat(np.abs(np.hypot(X - h[0], Y - h[1]) - 4.4) < .55, BRASS[1]); f.orb(h[0], h[1], 2.2, 2.2, STEEL, .2)
    def grip(w, h):                                                    # the giant's hand round the handle
        a = math.atan2(h[1] - w[1], h[0] - w[0]) - math.pi / 2; c, s = math.cos(a), math.sin(a); Z = lambda *L: [(h[0] + u * c - v * s, h[1] + u * s + v * c) + tuple(z) for u, v, *z in L]
        f.limb(Z((0, -4), (0, -14)), (2.8, 3.2), BRASS, .1, n=12); f.form(Z((-9, -27), (9, -27), (12, -18), (10, -8), (2, -5.4), (-9, -7), (-12, -16)), BLUE, 6, .06)
        for n in range(4): f.form(Z((-14, -21.4 + 4.2 * n), (-7, -23.2 + 4.2 * n), (4, -22.4 + 4 * n), (6, -20 + 4 * n), (3, -18 + 4 * n), (-8, -18.6 + 4.2 * n)), BLUE, 2.4, .20 - .04 * n)
        f.form(Z((12, -24), (15, -15), (10, -6), (4, -3.6), (3, -7), (8, -11), (8, -20)), BLUE, 3, .14)
    def giant(g, w, h=None, dirn=0):
        c, m = gate(g); w = F(w); n = (w[0] - c[0], w[1] - c[1]); L = math.hypot(*n) or 1; n = (n[0] / L, n[1] / L); k = 0 if dirn else -14; e = add(w, n, k); b = add(c, n, -6); md = ((b[0] + e[0]) / 2 - n[1] * 3, (b[1] + e[1]) / 2 + n[0] * 3)
        u_ = max(g[1], g[2], key=lambda t: math.hypot(*t)); d_ = (-u_[1], u_[0]); d_ = d_ if d_[0] * n[0] + d_[1] * n[1] > 0 else (u_[1], -u_[0]); through([b, md, e], (14., 13., 12.), PAPER, c, d_, m, .02, folds(26)); q1, q2 = add(e, n, -4), add(e, n, 3); f.limb([add(q1, (-n[1], n[0]), 0), q2], (12.8, 13.4), PAPER, .12, n=12); f.stroke([add(add(e, n, -5), (-n[1], n[0]), -13), add(e, n, -4), add(add(e, n, -5), (-n[1], n[0]), 13)], BLUE[2], .9); q = add(add(e, n, 0), (-n[1], n[0]), 5); f.orb(q[0], q[1], 2.2, 2.2, BRASS, .2)
        if dirn:                                                       # an open palm that moves partitions
            Z = lambda *L: [(w[0] + dirn * u, w[1] + v) + tuple(z) for u, v, *z in L]; f.form(Z((-6, -8), (4, -14), (13, -13), (15, 0), (13, 12), (4, 12), (-6, 8)), BLUE, 6, .04)
            for n_, (y0, y1, x1) in enumerate(((-11, -27, 13), (-5, -25, 17), (1, -15, 17.4), (8, 12, 17), (11, 23, 13))): f.limb(Z((8, y0), (13, (y0 + y1) / 2), (x1, y1)), (4., 3.6, 2.8), BLUE, .14 - .02 * n_, n=20)
    def bricks(m, x0, y0, lo=0., seed=0):                              # what comes out of the drawing when he is serious
        r = np.floor((Y - y0) / 6.4); k = (X - x0) / 13. + .5 * (r % 2); n = noise(np.floor(k) * 5.3 + r * 3.1 + seed, r * 0 + 2, 61); a, b = (Y - y0) % 6.4, (k % 1) * 13; f.part(m, RED, .50 + lo + .34 * (n - .5) + .16 * (a < 1.8) - .10 * (a > 5) + .12 * (noise(X * .5, Y * .5, 62) - .5), .4); f.flat(m & ((a < .9) | (b < .9)), BLUE[1])
    def wall(x, h, w=11.):
        x0, y0 = CX + x - w, GROUND - h; t = np.floor((X - x0) / 7.4); rag = 5.5 * noise(t * 3.7 + x * 0, t * 0 + 5, 63); m = (X > x0) & (X < x0 + 2 * w) & (Y > y0 + rag) & (Y <= GROUND + .5); bricks(m, x0, GROUND, .04); f.ink(m & (X > x0 + 2 * w - 4.4), RED, .24, .3)
        if h > 60: q = (np.abs(X - x0 - w + 1) < 4.6) & (np.abs(Y - y0 - 30) < 7) | (np.hypot(X - x0 - w + 1, Y - y0 - 23) < 4.6); f.flat(grow(q) & m, PAPER[2]); f.flat(q, BLUE[0]); f.glow(np.where(q & (np.abs(X - x0 - w + 1) < 3.4) & (np.abs(X - x0 - w + 1) > .5) & (np.abs(Y - y0 - 30) > .5), .6, 0), CYAN); c_ = m & (Y > GROUND - 8); f.ink(c_, PAPER, .5 - .04 * (Y - GROUND + 8), .3)
    ROOMS = ((-1, -1, 1, -1), (-1, -1, -1, 1), (1, -1, 1, .3), (-1, 1, 1, 1), (-1, -.2, -.5, -.2), (-.2, -.2, .3, -.2), (.3, -1, .3, -.55), (.3, -.2, .3, .4), (.3, .4, .75, .4), (-.5, .3, -.5, 1), (-.5, .3, -.2, .3), (.62, -.55, 1, -.55), (-.1, .65, .3, .65), (.3, .65, .3, 1))
    if p['sheet'] > .02:                                              # more plans
        k = p['sheet']; c, w, h = F((6, 0)), 74., 146. * min(1, k); y1 = GROUND - 2; y0 = y1 - h; u = (X - c[0]) / w; m = (np.abs(u) < 1) & (Y > y0 + 3 * np.sin(u * 5)) & (Y < y1 + .5); f.part(m, BLUE, .22 + .10 * np.sin(u * 7 + 1) + .05 * (noise(X * .3, Y * .3, 4) - .5), .4); g = m & ((np.abs((X - c[0]) % 12 - 6) < .5) | (np.abs((Y - y1) % 12 - 6) < .5)); f.flat(g, BLUE[2]); hot = np.zeros((H, W))
        for a0, b0, a1, b1 in ROOMS: q0, q1 = (c[0] + a0 * 64, y1 - 74 + b0 * 62), (c[0] + a1 * 64, y1 - 74 + b1 * 62); hot = np.maximum(hot, line(q0, q1, .55 + .4 * p['lit'], .95))
        f.glow(np.where(m, hot, 0), CYAN); f.limb([(c[0] - w - 4, y0 - 1), (c[0], y0 + 1), (c[0] + w + 4, y0 - 1)], (5., 5., 5.), PAPER, .04, n=60); [f.orb(c[0] + s_ * (w + 5), y0 - 1, 3.4, 5.2, BRASS, .1) for s_ in (-1, 1)]
    def fort():
        h = 46 * p['fort']; x0, x1 = CX - 58, CX + 70; y0 = GROUND - h; t = np.floor((X - x0) / 9.14); m = (X > x0) & (X < x1) & (Y > y0 + 8 * (t % 2)) & (Y <= GROUND + .5); bricks(m, x0, GROUND, .02); f.ink(m & (Y < y0 + 8 * (t % 2) + 3), PAPER, .8 - .1 * (Y - y0 - 8 * (t % 2)), .3); f.ink(m & (X > x1 - 5), RED, .22, .3)
        if p['fort'] > .8: d = (np.abs(X - CX - 6) < 9) & (Y > y0 + 26) | (np.hypot(X - CX - 6, Y - y0 - 26) < 9); f.flat(grow(grow(d)) & m, PAPER[3]); f.flat(d & m, BLUE[0]); f.glow(np.where(d & m & (np.abs((X - CX - 6) % 6 - 3) < .6), .6, 0), CYAN)
    if p['draw']: p['draw'](f, line, F)
    for x, h in p['walls']: wall(x, h)
    if p['h2']: giant(p['h2'][0], p['h2'][1], None, p['h2'][2])
    if p['h3']: giant(p['h3'][0], p['h3'][1], None, p['h3'][2])
    if p['hi']:
        h, a, b = F(p['hi']), F(p['na']), F(p['pe'])
        if p['hold']: giant(p['g2'], p['w'], h)
        compass(h, a, b)
        if p['hold']: grip(F(p['w']), h)
    # --- rolls of plans on his back
    for x, y, x1, y1, w in ((15, -60, 37, -112, 4.6), (12, -58, 27, -118, 4.2), (17, -56, 47, -101, 4.)): a, b = P((x, y), (x1, y1)); f.limb([a, b], (w, w), PAPER, -.10, lambda q, d: -.3 * (np.abs(q - .72) < .03), n=30); f.orb(b[0], b[1], w, w * .7, PAPER, .1, .4); f.flat(np.hypot((X - b[0]) / (w * .6), (Y - b[1]) / (w * .4)) < 1, BLUE[1]); 
    # --- tails of the coat, from behind; blue inside
    f.form(D((2, -56), (16, -52), (27, -34), (36, -13, 1), (24, -9), (13, -12, 1), (6, -30)), BLUE, 6, -.04); 
    # --- his legs. Two of them. Or three
    for n, (x0, y0, q) in enumerate(((7, -44, p['f3']), (0, -23, p['f2']), (-7, -44, p['f1']))):
        a = at((x0, y0)); x, y = CX + p['x'] + q[0], GROUND + q[1]; b = (x + 1, y - 5); m, z, d = f.limb([a, ((a[0] + b[0]) / 2 - (2 if n != 1 else 0), (a[1] + b[1]) / 2), b], (5.6 if n != 1 else 4., 5., 3.6), BLUE, -.34 + .05 * n, n=36); s = (X - np.interp(Y, [a[1], b[1]], [a[0], b[0]])); f.flat(m & (np.abs(np.abs(s) - 1.9) < .6), BLUE[4 if n else 3])
        f.form([(x - 15, y - 1.6), (x - 12, y - 3.4), (x - 5, y - 6.6), (x + 3, y - 7.4), (x + 5.6, y - 4), (x + 5.4, y + .5, 1), (x - 13, y + .5, 1)], RED, 3, .0 + .05 * n); f.form([(x - 4, y - 7), (x + 4, y - 8.4), (x + 5, y - 3.6), (x - 3, y - 2.4)], PAPER, 2, .1); f.flat(np.hypot(X - x + .4, Y - y + 5) < .8, BLUE[1])
    # --- coat of white paper, with the plan of this place drawn on it
    c = f.form(D((-13, -84), (-18, -76), (-14, -62), (-10, -53), (-15, -40), (-19, -25, 1), (-10, -22), (-3, -26, 1), (-1, -46), (4, -46), (10, -28), (17, -15, 1), (27, -17), (32, -24, 1), (23, -40), (15, -54), (18, -70), (17, -82), (4, -88)), PAPER, 9, .06)
    f.form(P((-10, -82), (-11, -66), (-7, -50), (-1, -46), (5, -50), (3, -68), (2, -84)), BRASS, 5, -.06, .1); f.stroke(P((-6, -80), (-5, -62), (-2, -48)), BRASS[1], .8); [f.orb(*P((-3.4 + .5 * n, -72 + 7 * n))[0], 1.4, 1.4, RED, .2) for n in range(3)]
    f.form(P((3, -86), (8, -78), (7, -62), (3, -49), (12, -56), (15, -72), (12, -85)), PAPER, 3, .14); f.form(P((-11, -84), (-17, -76), (-13, -60), (-9.4, -52), (-10, -68)), PAPER, 3, .14)
    lines = ((9, -48, 13, -34), (13, -34, 21, -36), (13, -34, 16, -22), (16, -22, 26, -24), (21, -36, 25, -26), (17, -29, 23, -30), (-14, -40, -7, -39), (-7, -39, -6, -30), (-15, -31, -10, -30), (12, -76, 16, -76), (12, -70, 12, -62), (12, -66, 16, -66))
    for x0, y0, x1, y1 in lines: f.stroke(D((x0, y0), (x1, y1)), BLUE[2], .6, c, 14)
    # --- the arm that goes in
    if p['g1']:
        g = p['g1']; c1, m = gate(g, 0); e = at(p['A'][0]); S = at((-13, -78)); through([S, ((S[0] + e[0]) / 2 - 1, (S[1] + e[1]) / 2 + 2), e, (c1[0] - 6, c1[1] - 1)], (7., 6.8, 6.2, 6.6), PAPER, c1, (1, .1), m, .06, folds(17))
    # --- the other one, and the plan he checks (it is right)
    def plan():
        k, a, s = p['plan']; o = at(p['B'][1]); ca, sa = math.cos(a), math.sin(a); u, v = (X - o[0]) * ca + (Y - o[1]) * sa, -(X - o[0]) * sa + (Y - o[1]) * ca; hgt = 52 * k; b = np.clip(v / 52, 0, 1.2); u = u - s * b * b * 9 - 1.6 * np.sin(v * .10 + s); m = (np.abs(u - 2) < 15) & (v > -2) & (v < hgt); f.part(m, BLUE, .40 + .10 * np.sin(v * .10 + s + 1) - .012 * (u - 2) + .05 * (noise(X * .4, Y * .4, 4) - .5), .3)
        for a0, b0, a1, b1 in ((-10, 5, 13, 5), (-10, 5, -10, 24), (13, 5, 13, 40), (-10, 24, -2, 24), (3, 24, 13, 24), (3, 5, 3, 16), (-10, 32, -10, 46), (-10, 46, 13, 46), (-3, 32, 6, 32), (6, 32, 6, 40)):
            g = m & ((np.abs(v - b0) < .55) & (u > min(a0, a1) - .5) & (u < max(a0, a1) + .5) if b0 == b1 else (np.abs(u - a0) < .55) & (v > min(b0, b1) - .5) & (v < max(b0, b1) + .5)); f.flat(g, BLUE[5])
        z = m & (np.abs(np.hypot(u - 7.6, v - 14) - 3) < .6); f.flat(z, RED[3]); f.flat(m & (np.minimum(np.abs(u + 5 - (v - 38)), np.abs(u + 5 + (v - 38))) < .7) & (np.abs(v - 38) < 3), RED[3])
        q = [(o[0] + (x + s * (hgt / 52) ** 2 * 9) * ca - hgt * sa, o[1] + x * sa + hgt * ca) for x in (-14, 18)]; f.limb(q, (3.2, 3.2), PAPER, .06, n=16); f.orb(q[1][0], q[1][1], 2.4, 3.2, PAPER, .1); f.flat(np.hypot(X - q[1][0], Y - q[1][1]) < 1.2, BLUE[1]); q = [(o[0] + x * ca, o[1] + x * sa) for x in (-14, 18)]; f.limb(q, (1.8, 1.8), RED, .1, n=16)
    def other():
        E, w_, a, md = p['B']; S, e = at((14, -79)), at(E)
        if md == 3:
            c3, m = gate(p['g3'], 0); through([S, ((S[0] + e[0]) / 2, (S[1] + e[1]) / 2 + 2), e, (c3[0] + 6, c3[1])], (7., 6.8, 6.2, 6.6), PAPER, c3, (-1, .1), m, .0, folds(17)); return
        w = at(w_); md == 0 and p['plan'][0] > .05 and plan(); f.limb([S, ((S[0] + e[0]) / 2 + 1, (S[1] + e[1]) / 2 + 1), e, ((e[0] + w[0]) / 2, (e[1] + w[1]) / 2), w], (7.2, 6.8, 6., 5.8, 5.), PAPER, .0, folds(17), n=46); 
        ca, sa = math.cos(a), math.sin(a); Z = lambda *L: [(w[0] + u * ca - v * sa, w[1] + u * sa + v * ca) for u, v in L]; f.limb(Z((-3, 0), (1.4, 0)), (5.8, 6.2), PAPER, .16, n=8); f.form(Z((1, -4), (7, -5), (11, -2), (10, 3), (6, 4.6), (1, 4)), BLUE, 3, .10)
        if md == 2: f.limb(Z((8, -2.6), (13, -3.4), (18.4, -3)), (2.2, 1.9, 1.4), BLUE, .2, n=16)
        for v in (-1.6, 1.2): f.stroke(Z((6, v), (10.6, v)), BLUE[1], .5)
    if p['B'][3] != 4: other()
    # --- collar, head, and the house he lives in
    hx_, hy_, r = p['head']; o = at((-4 + hx_, -88 + hy_)); r += .006 * p['lean']; hd = about((-3, -86), r); K = lambda *L: [(q[0] + 3 + o[0], q[1] + 86 + o[1]) + tuple(q[2:]) for q in (hd(q) for q in L)]
    f.form(K((-5, -84), (6, -84), (6, -92), (-6, -92)), BLUE, 4, -.1); f.form(P((-14, -81), (-15, -90, 1), (-8, -85), (0, -82), (9, -90, 1), (10, -81), (0, -76)), PAPER, 3, .12)
    f.form(P((-10, -81), (-4, -79), (2, -82), (1, -75), (-3, -73), (-9, -74)), RED, 3, .10); f.form(P((-6, -75), (-1, -75), (0, -67), (-3, -63), (-6.6, -67)), RED, 3, .02)
    h = f.form(K((-13, -113), (6, -114), (11, -106), (9, -97), (3, -89), (-4, -83.6), (-9, -84), (-13, -91), (-15, -102)), BLUE, 8, .10)
    f.form(K((7, -104), (12, -106), (12.6, -99), (8, -97)), BLUE, 2, .1); f.stroke(K((9, -103.4), (10.6, -101)), BLUE[1], .6)
    mo = p['mouth']; q = K((-7.4, -90))[0]
    if mo > .1: f.flat(np.hypot((X - q[0]) / 4., (Y - q[1]) / (1. + 2.6 * mo)) < 1, BLUE[0]); f.flat((np.hypot((X - q[0]) / 3.2, (Y - q[1]) / (.6 + 2.2 * mo)) < 1) & (Y < q[1] - mo), PAPER[4])
    else: f.stroke(K((-11, -89.4), (-6.6, -90), (-2, -92)), BLUE[0], .8)
    for x, y, w, sl in ((-11.4, -102.6, 3.9, .3), (.6, -102.6, 4.4, -.3)):
        q = K((x, y))[0]; g = np.hypot(X - q[0], Y - q[1]) if x < -5 else np.maximum(np.abs(X - q[0]), np.abs(Y - q[1])); f.flat(g < w + 1.7, BRASS[0]); f.flat((g < w + 1.2) & (g > w - .5), BRASS[3]); f.flat((g < w + 1.2) & (g > w - .5) & (X + Y > q[0] + q[1] + 1), BRASS[2]); f.flat(g < w - .4, BLUE[0]); f.eye(q[0], q[1], w - .2, w - .2, CYAN, p['eyes'], sl * (.5 + p['brow']) + r, BLUE[0], look=p['look']); f.flat((g < w - .4) & (np.hypot(X - q[0] - p['look'][0], Y - q[1] - p['look'][1] * .6) < 1.1) & (p['eyes'] > .3), BLUE[0])
        b = 3. * p['brow']; s = 1 if x < -5 else -1; q = K((x - 6 * s, -109. - b * .7), (x - 1 * s, -110. + b * .1), (x + 5.4 * s, -108.6 + b)); f.stroke([(a_, b_ + 1.) for a_, b_ in q], BLUE[0], 1.5, h | f.solid); f.stroke(q, PAPER[4], 1.3, h | f.solid)
    f.form(K((-13, -101), (-19, -99.6), (-26.6, -97.4), (-27, -94.6), (-21, -93), (-12.4, -93.4)), BLUE, 3, .22); q = K((-22, -93.6))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < .8, BLUE[0]); f.stroke(K((-14, -99.4), (-20, -98), (-25.6, -96.4)), BLUE[5], .6)
    for s, L in ((-1, ((-10, -92), (-16, -89.6), (-21.6, -90), (-23, -93.4), (-20.6, -94.6))), (1, ((-7, -92.4), (0, -90.6), (6, -92), (7, -95.6), (4.4, -96.4)))): f.limb(K(*L), (1.7, 1.9, 1.3, 1., .8), PAPER, .2, n=30)
    hh = about((-3, -112), p['hat'][1], (0, -p['hat'][0])); J = lambda *L: K(*[hh(q) for q in L])
    # hair like the capital of a column
    f.form(K((-20, -119), (16, -120), (17, -111), (6, -109), (-3, -112), (-13, -109), (-21, -110)), PAPER, 4, .04); [f.stroke(K((x, -118), (x + .6, -111)), PAPER[1], .55) for x in (-10, -5, 0, 5)]
    for x, y, s in ((-20, -109, 1), (17, -110, -1)):
        q = K((x, y))[0]; f.orb(q[0], q[1], 8.6, 8.6, PAPER, .06); d = np.hypot(X - q[0], Y - q[1]); an = np.arctan2(Y - q[1], (X - q[0]) * s) / tau; f.flat((d < 8.) & (d > 1.4) & (np.abs((d / 3.1 - an + .25) % 1 - .5) < .17), PAPER[1]); f.orb(q[0], q[1], 1.7, 1.7, BRASS, .2)
    f.slab(K((-25, -123), (21, -124), (18, -119), (-22, -118)), PAPER, .80, .2, .5); f.stroke(K((-22, -119), (18, -120)), PAPER[1], .6)
    def house(J):
        f.slab(J((-13, -122), (-13, -130), (5, -131), (5, -123)), PAPER, .82, .1); f.slab(J((5, -123), (5, -131), (11, -130), (11, -123)), PAPER, .34); f.form(J((-17, -129, 1), (-5, -137.6, 1), (3, -138, 1), (9, -130.4, 1)), RED, 3, .12, .2); f.form(J((8.6, -130.4, 1), (3, -138, 1), (6, -137, 1), (14, -129.6, 1)), RED, 3, -.2)
        f.slab(J((4, -134), (4, -141), (8, -141), (8, -133)), RED, .5, .5); f.flat(poly(J((3, -142), (9, -142), (9, -140.4), (3, -140.4))), PAPER[3])
        for x in (-9.6, -1.4): q = J((x, -126.8))[0]; f.flat((np.abs(X - q[0]) < 2.4) & (np.abs(Y - q[1]) < 2.6), BLUE[0]); f.glow(np.where((np.abs(X - q[0]) < 1.6) & (np.abs(Y - q[1]) < 1.8) & (np.abs(X - q[0]) > .3), .75 * min(1, p['eyes'] + .2), 0), CYAN)
        q = J((-5.6, -124.4))[0]; f.flat((np.abs(X - q[0]) < 1.4) & (np.abs(Y - q[1]) < 2.), RED[1])
    f.house = house; f.chim = J((6, -143))[0]
    if p['house'] is None: house(J)
    if p['fort'] > .02: fort()
    f.p = p; return f
def behind(f, draw):                                                # light at his back
    k, l, c = f.solid.copy(), f.lit.copy(), f.light.copy(); draw(); f.lit = np.where(k, l, f.lit); f.light[k] = c[k]
def smoke(f, t, k=1.):                                               # somebody is at home
    x, y = f.chim; f.smoke([(x + 2 + 9 * q + 1.5 * math.sin(tau * (q * 1.3 + n * .3)), y - 1 - 17 * q, (1.2 + 3. * q) * math.sin(math.pi * min(1, q * 1.05 + .08)) * k + .3, 1.1) for n in range(3) for q in ((t + n / 3) % 1,)], SMOKE, seed=4)
def ringed(f, x, y, rx, ry, k, a0=None, w=.10):                        # the line that the pencil leaves
    d = np.abs(np.hypot((X - CX - x) / rx, (Y - GROUND - y) / ry) - 1) * min(rx, ry * 3); g = np.clip(1.1 - d / 1.5, 0, 1) * (Y <= GROUND + 1)
    if a0 is not None: g = g * (.25 + .75 * (1 - ((a0 - np.arctan2((Y - GROUND - y) / ry, (X - CX - x) / rx) / tau) % 1)) ** 1.4)
    f.glow(g * k, CYAN)
def idle(i):
    t, b, l, l2, l3 = sway(i); c, s = math.cos(tau * t), math.sin(tau * t); n = {8: .5, 9: 1., 10: 1., 11: 1., 12: 1., 13: 1., 14: .6}.get(i, 0.); no = {10: -1, 11: 1, 12: -1, 13: 1}.get(i, 0)          # he looks at his plan, and at you, and it is not the plan
    f = figure(sq=1 + .010 * b, lean=1.0 * l, head=(.4 * l2 + 1.0 * n + .8 * no, .5 * l2 - .8 * n, .02 * l2 + .05 * n), look=(-1 + 2 * n, .6 - .3 * n), brow=.7 + .4 * n, eyes={18: .3, 19: .08, 20: .35}.get(i, .66 + .3 * n), hat=(1.6 * abs(no) + .3 * (1 + l2), .04 * no), na=(-101, -5), pe=(-101 + 38 * c, -5 + 4 * s), hi=(-101 + 17 * c, -67 - 1.2 * s), w=(-101 + 17 * c, -85 - 1.2 * s), g2=((-94 + 10 * c, -112 + 1. * l2), (24., -4. + 1.4 * s), (9., 5.)), A=((-24, -66 + 1.4 * l),), g1=((-36, -72 + .8 * l2), (6., -3.), (0., 15.)), B=((33 + .5 * b, -66 - .7 * l), (41 + 1. * n, -82 - .8 * l2 - 3 * n), -1.2, 0), plan=(1., .06 + .03 * l2 - .10 * n, 1. * l3), tails=1.6 * l3)
    ringed(f, -101, -5, 38, 4, 1., t); smoke(f, t); return f
G1 = lambda x=-36., y=-72.: ((x, y), (6., -3.), (0., 15.)); UPR = (6., -3.), (0., 18.)
AT = steps(BASE, None, dict(x=2, lean=3, head=(1, 0, .04), g2=((-96., -128.), (24., -5.), (9., 5.)), w=(-97., -106.), hi=(-98., -88.), na=(-103., -26.), pe=(-84., -27.), A=((-25., -68.),), brow=.8, tails=1.), dict(x=6, lean=8, sq=.97, head=(2, 1, .08), g2=((-126., -152.), (24., -8.), (9., 6.)), w=(-128., -132.), hi=(-131., -114.), na=(-142., -52.), pe=(-133., -51.), A=((-20., -70.),), g1=G1(-32., -76.), brow=1.1, plan=(1., .22, 1.), B=((36., -66.), (46., -84.), -1.1, 0), tails=2.5, look=(-1.2, .3)), dict(x=9, lean=12, sq=.96, head=(2, 2, .10), g2=((-146., -166.), (24., -6.), (9., 6.)), w=(-148., -150.), hi=(-150., -132.), na=(-155., -69.), pe=(-149., -69.), A=((-16., -72.),), g1=G1(-29., -78.), brow=1.4, eyes=1., tails=3.), dict(x=-4, lean=-6, sq=1.03, head=(-2, -1, -.04), g2=((-150., -160.), (25., -3.), (9., 6.)), w=(-153., -116.), hi=(-153., -97.), na=(-154., -33.), pe=(-149., -33.), A=((-24., -72.),), g1=G1(-38., -74.), mouth=.6, f1=(-22, -4), tails=-2., plan=(1., -.14, -1.2)),
    dict(x=-10, lean=-13, sq=.95, wide=1.01, head=(-3, 2, -.10), g2=((-150., -138.), (26., -2.), (9., 6.)), w=(-152., -84.), hi=(-152., -65.), na=(-152., 0.), pe=(-146., 0.), A=((-25., -70.),), g1=G1(-37., -71.), mouth=1., f1=(-26, 0), f3=(24, 0), tails=-4., hat=(4., -.06), plan=(1., -.24, -2.), eyes=1.1), dict(pe=(-124., -5.), na=(-152., -2.), hi=(-146., -64.), w=(-146., -83.), g2=((-146., -134.), (26., -2.), (9., 6.)), sq=.94, hat=(0., -.03), tails=-1.), dict(x=-7, lean=-7, sq=.98, head=(-1, 1, -.03), pe=(-112., -8.), na=(-150., -8.), hi=(-134., -70.), w=(-133., -89.), g2=((-128., -126.), (25., -3.), (9., 5.)), mouth=.3, f1=(-20, 0), f3=(20, 0), tails=2., plan=(1., .05, .6), brow=.9), dict(x=-3, lean=-2, sq=.99, head=(0, 0, 0), na=(-124., -8.), pe=(-78., -10.), hi=(-104., -72.), w=(-104., -91.), g2=((-102., -120.), (24., -4.), (9., 5.)), mouth=0., A=((-24., -67.),), g1=G1(), brow=.6, B=BASE['B'], tails=1., f1=(-17, 0), f3=(18, 0), eyes=.66), dict(x=-1, lean=0, sq=1., na=(-104., -5.), pe=(-64., -6.), hi=(-86., -68.), w=(-86., -86.), g2=((-86., -113.), (24., -4.), (9., 5.)), plan=(1., .06, 0.), look=(-1., .6), brow=.7, tails=0.))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i]); smoke(f, i / 24)
    if i == 4: behind(f, lambda: [f.glow(np.where((np.abs(X - CX + 153 + 7 * k) < 1.2 - .2 * abs(k)) & (Y > GROUND - 170 + 9 * abs(k)) & (Y < GROUND - 40 - 8 * abs(k)), .8 - .16 * abs(k), 0), CYAN) for k in (-3, -2, 2, 3)])
    if i in (5, 6, 7): k = i - 5; behind(f, lambda: [ringed(f, -152, -3, 30 + 26 * k + 20 * j, 6 + 3 * j, (1.1 - .3 * k) * (1 - .24 * j)) for j in range(3 - k)])
    if i == 5: behind(f, lambda: [f.glow(blast(CX - 152, GROUND - 10, 36, 1.15, 4, .9), CYAN), f.glow(np.maximum(np.where((np.abs(Y - GROUND + 5) < .8) & (np.abs(X - CX + 152) < 96), .8, 0), np.where((np.abs(X - CX + 152) < .8) & (Y > GROUND - 74), .8, 0)), CYAN)]); dust(f, CX - 152, GROUND - 1, 8, 34, 1., 2); sparks(f, [(CX - 152 + 56 * math.cos(a), GROUND - 8 - 46 * abs(math.sin(a * 1.7)), 1.4) for a in range(12)], CYAN)
    if i == 6: dust(f, CX - 152, GROUND - 2, 8, 44, .8, 2)
    if i == 9: ringed(f, -104, -5, 38, 4, .5, 0.)
    return f
def sketch(k, xs, top=0.):                                             # first the drawing; the bricks come afterwards
    def go(f, line, F):
        hot = np.zeros((H, W))
        for x in xs:
            h = 112 * min(1, k); a, b, c, d = F((x - 11, 0)), F((x - 11, -h)), F((x + 11, -h)), F((x + 11, 0))
            for p0, p1 in ((a, b), (b, c), (c, d), ((a[0] - 9, a[1]), (d[0] + 9, d[1])), ((a[0], b[1] - 5), (a[0], b[1])), ((d[0], b[1] - 5), (d[0], b[1]))): hot = np.maximum(hot, line(p0, p1, .9, .9))
            if k > .6: hot = np.maximum(hot, line(a, c, .45, .6)); hot = np.maximum(hot, line(b, d, .45, .6))
        f.glow(hot * min(1, 1.3 - top), CYAN)
    return go
L_ = lambda x, d=0.: ((x - 50. - d, -62.), *UPR); R_ = lambda x, d=0.: ((x + 50. + d, -62.), *UPR)
def hands(xl, xr, d=0.): return dict(h2=(L_(xl, d), (xl - 26., -58.), 1), h3=(R_(xr, d), (xr + 26., -58.), -1))
SPREAD = dict(hold=0, hi=None, A=((-22., -70.),), g1=G1(-31., -75.), g3=((38., -76.), (6., 3.), (0., 15.)), B=((26., -70.), (30., -76.), 0., 3))
HV = steps(BASE, None, dict(x=5, lean=3, g2=((-90., -124.), (24., -4.), (9., 5.)), w=(-90., -114.), hi=(-90., -96.), na=(-94., -34.), pe=(-84., -34.), plan=(.5, .1, 1.), B=((34., -64.), (40., -80.), -1.1, 0), brow=.9, tails=1.), dict(SPREAD, x=12, lean=5, sq=.96, head=(1, 2, .06), draw=sketch(.45, (-196, -118)), brow=1.1, tails=2., look=(-1.2, .5)), dict(x=17, lean=6, sq=.97, head=(1, 1, .08), draw=sketch(1., (-200, -114)), walls=((-200, 26), (-114, 26)), mouth=.4, **hands(-200, -114, -14)), dict(x=20, lean=4, sq=1.0, draw=sketch(1., (-202, -112), .3), walls=((-202, 74), (-112, 74)), mouth=.6, tails=0., **hands(-202, -112, -6)), dict(x=21, lean=2, sq=1.02, head=(0, -1, .02), draw=None, walls=((-204, 112), (-110, 112)), mouth=.8, eyes=1.05, **hands(-204, -110)), dict(x=25, lean=10, sq=.95, wide=1.03, head=(2, 2, .12), walls=((-216, 112), (-98, 112)), A=((-26., -74.),), g1=G1(-38., -76.), g3=((45., -78.), (6., 3.), (0., 15.)), B=((33., -72.), (38., -78.), 0., 3), brow=1.5, eyes=1.15, mouth=.5, tails=3., f1=(-22, 0), f3=(24, 0), **hands(-216, -98)),
    dict(x=15, lean=-4, sq=1.04, wide=.98, head=(-1, -2, -.04), walls=((-190, 113), (-124, 113)), A=((-19., -72.),), g1=G1(-26., -74.), g3=((30., -76.), (6., 3.), (0., 15.)), B=((22., -70.), (26., -76.), 0., 3), mouth=1., tails=-3., hat=(3., 0.), **hands(-190, -124, 6)), dict(x=8, lean=-13, sq=.93, wide=1.03, head=(-3, 3, -.12), walls=((-168, 112), (-146, 112)), A=((-17., -70.),), g1=G1(-22., -72.), g3=((25., -74.), (6., 3.), (0., 15.)), B=((19., -68.), (22., -74.), 0., 3), f1=(-24, 0), f3=(26, 0), hat=(8., -.12), eyes=1.2, tails=-5., **hands(-168, -146, 16)), dict(walls=((-176, 111), (-138, 111)), hat=(2., .05), sq=.96, lean=-8, head=(-2, 1, -.06), tails=1., mouth=.7, **hands(-176, -138, 8)), dict(walls=((-168, 109), (-146, 109)), hat=(6., -.06), sq=.93, lean=-12, head=(-3, 3, -.10), tails=-3., mouth=.9, **hands(-168, -146, 16)),
    dict(x=8, lean=-3, sq=.98, wide=1., head=(-1, 1, 0.), draw=sketch(1., (-171, -143), .35), walls=((-171, 46), (-143, 46)), mouth=.3, eyes=.9, brow=.8, hat=(0., 0.), tails=2., A=((-20., -70.),), g1=G1(-29., -73.), f1=(-17, 0), f3=(18, 0), **hands(-171, -143, -6)), dict(BASE, x=5, lean=2, sq=.99, draw=sketch(.5, (-171, -143), .5), g2=((-88., -122.), (24., -4.), (9., 5.)), w=(-88., -110.), hi=(-88., -92.), na=(-96., -30.), pe=(-80., -30.), plan=(.5, .1, .6), brow=.6, tails=1.), dict(x=2, lean=1, sq=1., draw=None, g2=((-86., -115.), (24., -4.), (9., 5.)), w=(-86., -92.), hi=(-86., -74.), na=(-101., -12.), pe=(-68., -13.), plan=(.85, .08, .3), tails=.4))
def heavy(i):
    if i == 0: return idle(0)
    f = figure(**HV[i]); smoke(f, i / 24)
    if i in (3, 4, 5): [dust(f, CX + x, GROUND - 1, 5, 18, .8, 3 + i) for x in ((-200, -114), (-202, -112), (-204, -110))[i - 3]]
    if i == 7:
        def go():
            st = noise(Y * .34, X * 0 + 3, 71); f.glow(np.where((((X > CX - 246) & (X < CX - 202)) | ((X > CX - 112) & (X < CX - 70))) & (Y > GROUND - 108) & (Y < GROUND - 4) & (st > .60), (.3 + .5 * st) * np.clip(np.minimum((X - CX + 250 - 22 * st) / 30, (CX - 66 - 22 * st - X) / 30), 0, 1), 0), CYAN)
        behind(f, go)
    if i in (8, 10):
        k = 1. if i == 8 else .72; c = (CX - 157, GROUND - 62)
        def go():
            f.glow(blast(*c, 92 * k, 1.2, 5 + i, .95), CYAN); an, r = np.arctan2(Y - c[1], X - c[0]), np.hypot(X - c[0], Y - c[1]); q = (an * 10 / math.pi + .1) % 1; f.glow(np.where((np.abs(q - .5) < .26 * (1 - r / (136 * k))) & (r > 40) & (r < 136 * k) & (Y < GROUND), 1.1 - .8 * r / (136 * k), 0), CYAN)
        behind(f, go); dust(f, CX - 157, GROUND - 1, 14, 92 * k, 1.2 * k, 3)
    if i in (8, 9, 10, 11):                                            # bits of brick
        k = i - 7
        for j in range(12): a = j * 2.4; x = CX - 157 + math.cos(a) * (18 + 21 * k) * (.6 + .5 * (j % 3) / 2); y = min(GROUND - 2.5, GROUND - 104 - (16 + 5 * (j % 4)) * k * abs(math.sin(a)) + 9 * k * k); c, s = math.cos(j + k), math.sin(j + k); f.slab([(x + u * c - v * s, min(GROUND + .5, y + u * s + v * c)) for u, v in ((-4, -2.4), (4, -2.4), (4, 2.4), (-4, 2.4))], RED, .7 - .2 * (j % 2))
    if i in (9, 11): dust(f, CX - 157, GROUND - 2, 12, 96, .9 if i == 9 else .6, 3)
    return f
CT = steps(BASE, None, dict(x=1, lean=2, B=((34., -70.), (42., -92.), -1.2, 0), plan=(1.1, .0, -1.), head=(1, 0, .06), brow=.7, tails=-1.), dict(lean=3, sq=1.02, B=((33., -84.), (38., -108.), -1.4, 0), plan=(1.25, -.1, 1.5), head=(1, -1, .08), pe=(-68., -8.), sheet=.0, brow=.9), dict(lean=2, sq=1.0, B=((34., -84.), (38., -106.), -1.4, 2), plan=(0., 0., 0.), sheet=.38, fort=.12, eyes=1., mouth=.3, tails=1.), dict(lean=0, sq=1.01, sheet=.80, fort=.45, lit=1.1, mouth=.5, eyes=1.1), dict(lean=-1, sq=1.02, sheet=1., fort=.85, lit=1.3, B=((34., -86.), (37., -110.), -1.5, 2), hat=(2., 0.), mouth=.7), dict(fort=1.04, lit=1.4, hat=(0., 0.)), dict(fort=1., lit=1.3, mouth=.4), dict(lit=1.1, sq=1.01, mouth=.2), dict(sheet=.55, fort=.5, lit=.9, sq=1., lean=0, mouth=0., eyes=.9, B=((34., -78.), (40., -98.), -1.3, 2)), dict(sheet=0., fort=.10, lit=1., B=((33., -70.), (41., -88.), -1.2, 0), plan=(.6, .04, .5), brow=.6, eyes=.66), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); smoke(f, i / 24); k = {3: .4, 4: .7, 5: 1., 6: 1.1, 7: .9, 8: .6, 9: .3}.get(i, 0.); ringed(f, -101, -5, 38, 4, .8, i / 24)
    if k: behind(f, lambda: [f.glow(np.where((np.abs(np.maximum(np.abs(X - CX - 6) - 84 - 10 * j, np.abs(Y - GROUND + 74) * 1. - 82 - 10 * j)) < 1.1) & (Y < GROUND), (.9 - .3 * j) * min(1, k) * (.4 + .9 * noise(X * .05 + i, Y * .05, 72)), 0), CYAN) for j in range(2)]); dust(f, CX + 6, GROUND - 1, 8, 70, .7 * (i < 7), 3)
    if i in (5, 6, 7): sparks(f, [(CX + 6 + 78 * math.cos(a * 1.7 + i), GROUND - 40 - 66 * abs(math.sin(a * 1.3 + i * .2)), 1.4) for a in range(10)], CYAN)
    return f
HT = steps(BASE, dict(x=9, lean=13, sq=.97, head=(5, -2, .28), eyes=.2, brow=-1., mouth=.9, hat=(10., .22), lit=.35, tails=-4., g1=G1(-40., -74.), A=((-27., -72.),), B=((36., -72.), (48., -90.), -.8, 0), plan=(1., -.5, -2.), g2=((-78., -116.), (24., 2.), (9., 5.)), w=(-78., -92.), hi=(-76., -74.), na=(-112., -16.), pe=(-34., -22.), f1=(-18, -5), f2=(2, -2)), dict(x=14, lean=18, sq=.95, head=(6, 0, .36), hat=(15., .36), lit=.2, B=((37., -74.), (52., -94.), -.6, 0), plan=(1., -.75, -3.), na=(-118., -24.), pe=(-28., -30.), tails=-6., f1=(-20, -8), f2=(2, -4)), dict(x=12, lean=9, sq=.95, head=(4, 1, .16), hat=(7., .12), eyes=.5, mouth=.5, lit=.6, B=((34., -68.), (45., -84.), -1., 0), plan=(1., -.2, 1.5), na=(-108., -9.), pe=(-48., -10.), g2=((-82., -114.), (24., -3.), (9., 5.)), w=(-80., -88.), hi=(-79., -70.), f1=(-17, 0), f2=(1, 0), tails=3.), dict(x=7, lean=4, sq=.97, head=(2, 1, .06), hat=(0., -.05), eyes=.7, brow=.9, mouth=.2, lit=.9, B=BASE['B'], plan=(1., .10, 1.), na=(-102., -5.), pe=(-58., -5.), tails=2.), dict(x=3, lean=1, sq=.99, head=(1, 0, .02), hat=(0., .02), brow=1., mouth=0., lit=1., g1=BASE['g1'], A=BASE['A'], g2=BASE['g2'], w=BASE['w'], hi=BASE['hi'], plan=(1., .06, .3), tails=-.6), None)
def hurt(i):
    if i == 6: return idle(0)
    f = figure(**HT[i]); smoke(f, .3 + i / 24)
    if i < 4: sparks(f, [(CX - 80 + 40 * math.cos(a * 1.9) * (1 + .3 * i), GROUND - 60 - 40 * math.sin(a * 2.3) * (1 + .2 * i), 1.3) for a in range(7)], CYAN)
    return f
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=11, lean=8, sq=.95, head=(4, 1, .14), hat=(4., .1), eyes=.6, brow=-.4, mouth=.3, lit=.6, B=((33., -72.), (30., -100.), -1.5, 0), plan=(1., .1, 0.), look=(1.4, 0.), tails=1., f1=(-17, 0), f2=(1, 0), na=(-108., -10.), pe=(-50., -12.)), dict(x=9, lean=5, sq=.96, head=(5, -1, .10), eyes=1.1, brow=-1.2, mouth=.2, look=(1.6, -.2), lit=.4, B=((33., -76.), (24., -104.), -1.6, 0), hold=0, hi=(-80., -62.), na=(-112., -3.), pe=(-46., -3.)), dict(eyes=1.25, mouth=1., lit=.25, look=(-1., 0.), hi=(-92., -50.), na=(-134., -4.), pe=(-62., -2.), brow=-1.6), dict(head=(4, 1, .04), mouth=.8, hi=(-100., -22.), na=(-160., -4.), pe=(-150., -9.), lit=.2, plan=(1., .3, 2.), B=((36., -64.), (42., -78.), -1., 0)), dict(hi=(-98., -8.), na=(-162., -2.), pe=(-160., -7.), lean=4, eyes=.9, mouth=.5, sq=.95), dict(lean=3, eyes=.8, mouth=.3), dict(eyes=.7), dict(eyes=.6), dict(eyes=.6))
def undraw(f, k):
    """He goes back to what he was: some lines on a paper, from the shoes up."""
    y = GROUND + 4 - 152 * k + 2.5 * np.sin(X * .3); g = f.solid & (Y > y) & (X > CX - 62); L = f.rgb.astype(int).sum(-1); e = ~(f.solid & np.roll(f.solid, 1, 0) & np.roll(f.solid, -1, 0) & np.roll(f.solid, 1, 1) & np.roll(f.solid, -1, 1)); d = np.zeros((H, W), bool)
    for ax in (0, 1): d |= np.abs(L - np.roll(L, 1, ax)) > 190
    dark = L < 150; f.solid &= ~g; f.lit &= ~g; f.glow(np.where(g & (e | d & ~dark), np.where(e, .62, .34), 0), CYAN); f.glow(np.where(g & (np.abs(Y - y - 1) < 1.3), 1., 0), CYAN)
def death(i):
    n = min(i, len(DT) - 1); hy = {7: (-6., .10), 8: (-30., .5), 9: (-78., .9), 10: (-112., .12)}.get(i); f = figure(**{**DT[n], 'house': 1 if i > 7 else None}); smoke(f, i / 24, 1. if i < 8 else 0.)
    if i > 6: undraw(f, (.18, .52, .86, 1.1)[min(3, i - 7)])
    if i > 7:                                                          # the house is the only thing that he had built well
        h = {8: (-6., 26., .5), 9: (-22., 84., 1.2), 10: (-30., 113., .22)}.get(i, (-31., 116.4, .0)); c, s = math.cos(h[2]), math.sin(h[2]); f.p['eyes'] = .8; f.house(lambda *L: [(CX + h[0] + (q[0] + 2) * c - (q[1] + 126) * s, GROUND - 121 + h[1] + (q[0] + 2) * s + (q[1] + 126) * c) for q in L]); f.chim = (CX + h[0] + 8, GROUND - 121 + h[1] - 17); i > 10 and smoke(f, i / 24)
    if i == 6: dust(f, CX - 130, GROUND - 1, 7, 44, .7, 3)
    if i in (10, 11): dust(f, CX - 30, GROUND - 1, 7, 28, .9 if i == 10 else .5, 5)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 14), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, HEAVY_VOICE, LIGHT, BITS = 'clockmaker', 'slagcolossus_crush', CYAN, PAPER
