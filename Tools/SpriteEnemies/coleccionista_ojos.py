"""Óptico Ambulante: he comes up on tiptoe and opens his coat, as those who sell watches do. They are not watches, and all of them are looking at you."""
import kit; CANVAS = (280, 164, 172, 144); kit.canvas(*CANVAS)
from kit import *
TWEED = ramp('20120f', '54301a', '935c26', 'c88f36', 'eccb72'); VELVET = ramp('14081e', '34103e', '5c1c56', '8a3270', 'bc5c90'); PANTS = ramp('0d0c1a', '20213c', '3a3e62', '646a92'); SKIN = ramp('2a2032', '6a5a58', 'a89a78', 'dacb9c', 'f6efcc'); BRASS = ramp('3a1c10', '8a561c', 'd09a34', 'f8d870', 'fffbd8'); PAPER = ramp('4c4660', '9c96a4', 'd8d4cc', 'f6f4ea'); BALL = ramp('5a4a68', 'b4a8b4', 'ece6e0', 'ffffff'); GLASS = ramp('0e4456', '1c94a4', '68e0d8', 'dcfff2', 'ffffff'); TIP = ramp('4a0c1c', 'b02430', 'f0584c')
PALETTE = TWEED + VELVET + PANTS + SKIN + BRASS + PAPER + BALL + TIP
IRIS = ((40, 156, 172), (190, 98, 28), (86, 148, 52), (176, 36, 48), (96, 84, 190))
#  o: his hip; r, lean: how the trunk is turned and how it curves; n1, f1: knee and foot of the leg in front (the foot: x, y, how far up on its toes), n2, f2: the other; nh, fh: near and far hand (measured from the hip), ne, fe: their elbows; opn, opf: how open each side of the coat is; hc, hcf: the hem corner of each side
#  cane: its turn (0 hanging down, 1.57 to the left), None if he does not hold it; lids: how open every eye of the coat is, one number a row; look: where they look; specs: the glasses, on his nose (1) or not
BASE = dict(o=(7., -43.), r=-.10, lean=-5., sq=1., n1=(-9., -26.), f1=(-9., 0., .5), n2=(9., -24.), f2=(19., 0., .7), nh=(29., -17.), ne=(21., -25.), fh=(-29., -11.), fe=(-18., -4.), opn=1., opf=.0, hc=(29., 12.), hcf=(-9., 13.), tail=(0., 0.), head=(-9., -45., 0.), eyes=.8, brow=0., grin=.4, cane=.10, lids=(1., 1., 1., 1.), look=(-.8, 0.), specs=1., tie=0., lost=(), cane2=None, gl=None, balls=())
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); c, s = math.cos(p['r']), math.sin(p['r']); ox, oy = p['o']
    def at(q):
        x, y = q[0] + p['lean'] * math.copysign(abs(q[1] / 45) ** 1.5, -q[1]) * (q[1] < 0), q[1] * p['sq']; return (CX + ox + x * c - y * s, min(GROUND + .5, GROUND + oy + x * s + y * c)) + tuple(q[2:])
    P = lambda *L: [at(q) for q in L]; F = lambda *L: [(CX + q[0], min(GROUND + .5, GROUND + q[1])) + tuple(q[2:]) for q in L]
    def ball(x, y, z, k, o, look, lid):                             # an eye: round and wet, with its lid
        m = np.hypot(X - x, Y - y) < z; e = np.hypot(X - x, Y - y) < z + .9; f.flat(e & f.solid, VELVET[0]) if lid else None
        if o < .12 and lid: f.ink(m, VELVET, np.clip(.62 - .07 * (Y - y), 0, 1)); f.stroke([(x - z * .8, y + .6), (x, y + 1.4), (x + z * .8, y + .6)], VELVET[0], .5); return
        f.ink(m, BALL, np.clip(.78 - .09 * (X - x) - .10 * (Y - y), 0, 1)) if lid else f.orb(x, y, z, z, BALL, .16)
        u, v = x + look[0] * z * .3, y + look[1] * z * .3; f.flat(m & (np.hypot(X - u, Y - v) < z * .62), IRIS[k % 5]); f.flat(m & (np.hypot(X - u, Y - v) < z * .30), SKIN[0]); f.flat(m & (np.hypot(X - u + z * .3, Y - v + z * .34) < .62), BALL[3])
        if lid and o < .95: f.ink(m & (Y < y - z + 2 * z * (1 - o)), VELVET, np.full((H, W), .66))
    def leg(hip, n, q, lo):                                         # a stork's, in pin-striped trousers, and a shoe that ends long after the foot
        h, k, (x, y, u) = at(hip), F(n)[0], q; a = F((x + 1, y - 5 - 5 * u))[0]; m = lambda A, B, t, d: (A[0] + (B[0] - A[0]) * t + d, A[1] + (B[1] - A[1]) * t)
        f.form(F((x + 4, y - 7 - 5 * u), (x + 5.4, y - 1.6 - 4 * u), (x + 2, y - 4 * u + .4), (x - 4, y + .4), (x - 13, y + .4), (x - 17.6, y - 3.4, 1), (x - 11, y - 3.4), (x - 5, y - 6 - 2 * u), (x - 2, y - 8 - 4 * u)), TWEED, 3, lo - .20); f.stroke(F((x - 12, y - 2.4), (x - 5, y - 4 - u)), TWEED[3], .5)
        f.slab(F((x + 1.4, y - 4 * u), (x + 5, y - 2 - 4 * u), (x + 5, y + .4), (x + 2.6, y + .4)), PANTS, .1)
        f.limb([h, m(h, k, .5, -1), k, m(k, a, .45, 1), a], (6., 4.6, 3.4, 3.2, 3.), PANTS, lo + .06, n=44)
        for d in (-1.8, .2, 2.2): f.stroke([(h[0] + d, h[1]), m(h, k, .5, d - 1), (k[0] + d * .8, k[1]), m(k, a, .45, 1 + d * .7), (a[0] + d * .7, a[1])], PANTS[3], .32)
        f.stroke([(k[0] - 3, k[1] + 2), (k[0], k[1] + 1), (k[0] + 3, k[1] + 2.6)], PANTS[0], .6)
    def tweed(m): X_, Y_ = X - CX - ox, Y - GROUND - oy; g = ((X_ - Y_ * .1) % 7 < 1) ^ ((Y_ + X_ * .1) % 7 < 1); f.rgb[m & g & (BAYER < .72)] = TWEED[1]
    def sleeve(sh, e, h, lo):                                       # one single sleeve, wide at the elbow, with its cuff
        a, b, d = at(sh), at(e), at(h); m, _, _ = f.limb([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 1), b, ((b[0] + d[0]) / 2, (b[1] + d[1]) / 2 + 1), d], (5.8, 5.6, 5., 4.4, 3.8), TWEED, lo, n=44); tweed(m); f.stroke([(b[0] - 2, b[1] + 2), (b[0] + 2, b[1])], TWEED[0], .7)
        g = math.atan2(d[1] - b[1], d[0] - b[0]); n = (-math.sin(g), math.cos(g)); t = (math.cos(g), math.sin(g)); f.slab([(d[0] + n[0] * 4.4 - t[0] * 2, d[1] + n[1] * 4.4 - t[1] * 2), (d[0] + n[0] * 4 + t[0] * 1.4, d[1] + n[1] * 4 + t[1] * 1.4), (d[0] - n[0] * 4 + t[0] * 1.4, d[1] - n[1] * 4 + t[1] * 1.4), (d[0] - n[0] * 4.4 - t[0] * 2, d[1] - n[1] * 4.4 - t[1] * 2)], PAPER, .86 + lo); return d, g
    def hand(d, g, lo, curl):
        t, n = (math.cos(g), math.sin(g)), (-math.sin(g), math.cos(g)); L = lambda *M: [(d[0] + t[0] * u + n[0] * v, d[1] + t[1] * u + n[1] * v) for u, v in M]
        for k in range(4): v = -2.4 + 1.6 * k; f.limb(L((3, v), (6.6, v * 1.25), (8.6 - 2.4 * curl, v * 1.2 + 3. * curl)), (1.25, 1.1, .7), SKIN, lo + .06, n=16, line=SKIN[1])
        f.form(L((1, -2.6), (4.4, -3.2), (5.6, 0), (4.4, 3.2), (1, 2.6)), SKIN, 3, lo + .08)
    leg((3, -1), p['n2'], p['f2'], -.16); leg((-3, -1), p['n1'], p['f1'], .02)
    tx, ty = p['tail']
    # the coat, seen from inside: a tent with two tails behind the legs
    b = f.form(P((-6, -35), (5, -36), (13, -28), (15, -12), (17 + tx * .5, 2), (22 + tx, 15 + ty, 1), (13 + tx * .8, 11), (9 + tx * .7, 18 + ty, 1), (1 + tx * .4, 10), (-6, 14, 1), (-10, 2), (-11, -14), (-11, -28)), VELVET, 9, -.14)
    if p['cane'] is not None:
        h0 = at(p['fh']); a = p['cane']; d = (-math.sin(a), math.cos(a)); K = lambda u, v=0.: (h0[0] + d[0] * u - d[1] * v, min(GROUND + .4, h0[1] + d[1] * u + d[0] * v)); L0 = 52
        f.limb([K(-9), K(L0 * .5), K(L0)], (1.5, 1.4, 1.2), PAPER, .22, n=60); f.limb([K(L0 - 15), K(L0)], (1.5, 1.5), TIP, .15, n=30); f.limb([K(-8), K(-13, 0), K(-14.4, 3.4), K(-11, 6)], (1.7, 1.7, 1.6, 1.4), BRASS, .1, n=26)
    sl = sleeve((9, -30), p['ne'], p['nh'], -.10)
    # what he wears under it: the chart, from the neck to the knees
    k = p['tie']; T = lambda u, v: at((-8.4 + u * 11.4 - .8 * v + k * v ** 1.6 + (1 - v) * 1.4, -31 + v * 45)); m = f.form([T(*q) for q in ((0, 0), (1, 0), (1.05, .4), (1.12, .8), (1.14, 1), (.6, 1.02), (-.14, 1), (-.1, .8), (-.05, .4))], PAPER, 3, .34, soft=False)
    BIG = (('###', '#..', '##.', '#..', '###'),), (('###', '#..', '##.', '#..'), ('###', '#.#', '###', '#..')), (('###', '.#.', '.#.'), ('###', '#.#', '###'), ('##.', '.#.', '.##'))
    for v, rows, z in ((.16, BIG[0], 2), (.40, BIG[1], 1), (.56, BIG[2], 1)):                            # what one has to read
        for j, g in enumerate(rows):
            x, y = T((j + .5) / len(rows) * .92 + .06, v); x, y = round(x - 1.5 * z) , round(y - len(g) / 2 * z)
            for b_, row in enumerate(g):
                for a_, ch in enumerate(row):
                    if ch == '#': f.flat((X > x + a_ * z) & (X < x + a_ * z + z) & (Y > y + b_ * z) & (Y < y + b_ * z + z) & m, PANTS[1])
    for v, n in ((.69, 4), (.78, 5)):
        for j in range(n): x, y = T((j + .5) / n * .9 + .06, v); f.flat((np.abs(X - .5 - round(x - .5)) < .6) & (np.abs(Y - .5 - round(y - .5)) < .6 - .2 * (n > 4)) & m, PANTS[1 if n < 5 else 2])
    f.stroke([T(.1, .92), T(.9, .92)], TIP[1], .5)
    def side(z, op, hnd, hc, lo):                                   # one side of the coat: shut it is tweed, open it is the shop
        A = lambda v: curve([(z * 2 - 2., -34), (z * 5.6 - 2.6, -20), (z * 6.4 - 3, -4), (z * 7 - 3, 12)], v); o1 = [(z * 9, -32), (z * 11 + (hnd[0] - z * 11) * op, -18 + (hnd[1] + 18) * op), (z * 11.6 + ((hnd[0] + hc[0]) / 2 - z * 11.6) * op, -4 + ((hnd[1] + hc[1]) / 2 + 4) * op), (z * 12 + (hc[0] - z * 12) * op, 14 + (hc[1] - 14) * op)]; B = lambda v: curve(o1, v)
        M = lambda u, v: at(tuple(A(v) * (1 - u) + B(v) * u)); n = 13; E = [M(0, i / n) for i in range(n + 1)] + [M(1, 1 - i / n) for i in range(n + 1)]
        if op < .25: m = f.form(E, TWEED, 6, lo + .06, soft=False); tweed(m); f.stroke([M(0, i / 6) for i in range(7)], TWEED[4], .5); [f.orb(*M(.35, v), 1.4, 1.4, BRASS, .2) for v in (.5, .68, .86)]; return
        m = f.form(E, VELVET, 7, lo + .10, soft=False); f.stroke([M(.5, i / 6) for i in range(1, 7)], VELVET[1], .5)
        for e in ((1, 0), (0, 1)): f.stroke([M(*((e[0], i / 9) if e[0] else (i / 9, 1))) for i in range(10)], TWEED[3 if e[0] else 2], 1.2)
        for r, v in enumerate((.20, .43, .66, .87)):
            for j, u in enumerate((.30, .72)):
                x, y = M(u, v); w = math.hypot(M(1, v)[0] - M(0, v)[0], M(1, v)[1] - M(0, v)[1]); q = min(3.7, w * .20)
                if q > 1.6 and (r, j, z) not in p['lost']: f.stroke([(x - q, y - q - .6), (x, y - q - 1.4), (x + q, y - q - .6)], BRASS[2], .5); ball(x, y, q, r * 2 + j + (z > 0), p['lids'][r], p['look'], 1)
                elif q > 1.6: f.flat(np.hypot(X - x, Y - y) < q, VELVET[0])
    side(-1, p['opf'], p['fh'], p['hcf'], -.06); side(1, p['opn'], p['nh'], p['hc'], .04)
    if p['opn'] > .4: d, g = sl; [f.limb([(d[0] + 4.6, d[1] - 3 + q * 2.2), (d[0] + .8, d[1] - 2.4 + q * 2.3)], (1.4, 1.1), SKIN, .1, n=10, line=SKIN[1]) for q in range(4)]
    else: hand(*sl, .02, .3)
    # collar, up to the ears
    f.form(P((3, -29), (12, -31), (14, -42, 1), (7, -40), (1, -36)), TWEED, 4, .02)
    hd = about((0, 0), p['head'][2], p['head'][:2]); K = lambda *L: P(*[hd(q) for q in L]); gr = p['grin']
    f.limb(P((-1, -31), ((p['head'][0]) * .5, (p['head'][1] - 31) / 2 + 2), hd((2, 7))), (4.6, 3.6, 4.), SKIN, -.10, n=16); f.stroke(P((-3, -33), hd((-.6, 9))), SKIN[1], .5)
    f.form(P((-9, -28), (-11, -36, 1), (-5, -32), (0, -28)), TWEED, 3, .10); q = at((-4.6, -31)); f.form([(q[0] - 5, q[1] - 2.6), (q[0], q[1]), (q[0] + 5, q[1] - 2.6), (q[0] + 5, q[1] + 2.8), (q[0], q[1] + .6), (q[0] - 5, q[1] + 2.8)], TIP, 2, .1)
    # head: an egg with two tufts, and in front of it, all the glass he could find
    f.form(K((6, -7), (12, -8), (14.6, -3), (12, 2), (14, 5), (9, 6.4), (5, 2)), PAPER, 3, .04)
    h = f.form(K((-7.6, -6), (-4, -12.6), (3, -13.6), (8.6, -8.6), (9.6, -1), (7, 5), (3.4, 12), (-2.4, 16), (-6.6, 12.6), (-7.6, 2)), SKIN, 7, .10); f.stroke(K((-2, -11.6), (2, -12.2), (5, -10.4)), SKIN[4], .7)
    f.form(K((7.4, -3.4), (11, -4.6), (11.6, -.6), (8.6, 2.6)), SKIN, 2, .02); f.stroke(K((8.6, -2.6), (10.2, -2), (9, .6)), SKIN[1], .5)
    f.flat(ring(K((-5.6, 10), (-2, 9.6), (5.6, 6.4 - gr), (4.6, 9.4 + gr), (.6, 12 + 1.4 * gr), (-4, 12 + gr))) & h, SKIN[0]); f.teeth(K((-5, 9.8))[0], K((4.8, 7.4 - gr * .6))[0], 5, 1.6 + gr, BALL, .9)
    def frame_(C, big, wd):                                         # the trial frame: C puts its points on the paper
        x, y = C((-5., -4.))
        f.orb(x, y, 8.4 * wd, 8.4, BRASS, .06); m = np.hypot((X - x) / wd, Y - y) < 7.; f.flat(m, GLASS[0]); u, v = x + p['look'][0] * 1.2 + .4, y + p['look'][1] * 1.4
        if big > .1: q = m & (np.hypot((X - x) / wd, Y - y) < 6.2) & (np.abs(Y - y) < 6.4 * min(1, big)); f.ink(q, BALL, np.clip(.86 - .05 * (X - x) - .06 * (Y - y), 0, 1)); f.flat(q & (np.hypot(X - u, Y - v) < 3.7), IRIS[0]); f.flat(q & (np.hypot(X - u, Y - v) < 2.7), GLASS[1]); f.flat(q & (np.hypot(X - u, Y - v) < 1.7), SKIN[0])
        elif big < 0: f.flat(m & (X - x + Y - y < 3.4), GLASS[1]); f.glow(np.where(m & (np.abs(X - x + Y - y + 3) < 1.5), .7, 0), GLASS)
        else: f.ink(m, SKIN, np.clip(.66 - .05 * (Y - y), 0, 1)); f.stroke([(x - 5.4, y + 1.4), (x, y + 2.6), (x + 5.4, y + 1.4)], SKIN[0], .7)
        g = np.where(m & (np.hypot((X - x) / wd, Y - y) > 5.4) & (X - x + Y - y < 0), .9, 0); f.glow(g, GLASS); f.glow(np.where(np.hypot(X - x + 2.8, Y - y + 3) < 1.3, 1., 0), GLASS)
        x, y = C((5., -3.4)); f.orb(x, y, 4.8 * wd, 4.8, BRASS, .0); m = np.hypot((X - x) / wd, Y - y) < 3.6; f.flat(m, GLASS[0]); f.glow(np.where(m, .55 + .3 * ((X - x + Y - y) < -1.6), 0), GLASS); f.flat(m & (np.hypot(X - x + .8, Y - y) < 1.1), SKIN[0]) if big > .1 else None
        a, b = C((8.6, -4.6)), C((10.4, -12)); f.stroke([a, C((10.4, -7)), b], BRASS[2], .7, np.ones((H, W), bool)); x, y = b; f.orb(x, y - 1, 3.6, 3.6, BRASS, .1); f.flat(np.hypot(X - x, Y - y + 1) < 2.4, VELVET[3]); f.flat(np.hypot(X - x + .8, Y - y + 1.8) < .8, VELVET[4])
        for j in range(3): x, y = C((-11.6 + j * .4, -8.6 + j * 1.9)); f.orb(x, y, 1.3, 1.1, BRASS, .1)
    f.stroke(K((-7.4, -9.2), (0, -11), (8.4, -8)), PANTS[1], 1.1)
    if p['specs']: frame_(lambda q: K(q)[0], p['eyes'], 1.); b = p['brow']; f.stroke(K((-11, -11.6 - b), (-6.4, -13.6 + b * .4), (-1, -12.4 + b)), PAPER[2], 1.2, np.ones((H, W), bool))
    else:
        for e in (-4, 3.4): x, y = K((e, -2.6))[0]; f.flat(np.hypot(X - x, Y - y) < .95, SKIN[0]); f.stroke([(x - 2.6, y + 2.2), (x, y + 3), (x + 2.6, y + 2.2)], SKIN[1], .4)
        f.stroke(K((-6.6, -6.4), (-3.4, -7.4), (-1, -6)), PAPER[1], .7); f.stroke(K((1.4, -6), (4, -7.4), (6.6, -6.2)), PAPER[1], .7)
    f.form(K((.6, -3.4), (-1.6, 1), (-7, 4), (-13, 8.4), (-14.6, 11.2), (-11, 11.4), (-4, 8), (2.4, 5.4), (3, 0)), SKIN, 4, .14); f.stroke(K((-2.4, 6.6), (.4, 6), (1.8, 3.6)), SKIN[1], .5); f.flat(np.hypot(X - K((-10.6, 9.8))[0][0], Y - K((-10.6, 9.8))[0][1]) < .7, SKIN[1])
    x, y = K((1, -11.6))[0]; f.orb(x, y, 3.6, 3.4, BRASS, .1); f.flat(np.hypot(X - x, Y - y) < 2.3, PAPER[1]); f.flat(np.hypot(X - x + .7, Y - y + .7) < 1.2, PAPER[3])   # the little mirror on his forehead
    d, g = sleeve((-10, -30), p['fe'], p['fh'], .06); hand(d, g, .06, .9 if p['cane'] is not None or p['opf'] > .3 else .1)
    if p['gl']: x, y, a = p['gl']; frame_(lambda q: (CX + x + q[0] * math.cos(a) - q[1] * math.sin(a), min(GROUND - 5, GROUND + y + q[0] * math.sin(a) + q[1] * math.cos(a))), -1, .9)
    for x, y, z, k, lk in p['balls']: ball(CX + x, min(GROUND - z + .4, GROUND + y), z, k, 1, lk, 0)
    if p['cane2']: x, y, a = p['cane2']; f.limb(F((x - 25 * math.cos(a), y - 25 * math.sin(a)), (x, y), (x + 25 * math.cos(a), y + 25 * math.sin(a))), (1.4, 1.4, 1.4), PAPER, .2, n=60); f.limb(F((x - 25 * math.cos(a), y - 25 * math.sin(a)), (x - 12 * math.cos(a), y - 12 * math.sin(a))), (1.5, 1.5), TIP, .15, n=30)
    f.p = p; f.at = at; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); show = max(0., math.sin(tau * (t - .10))) ** 2; row = tuple(max(.05, min(1., abs((i - 13 - k * 1.3)) * .55 - .1)) for k in range(4))              # the eyes close one row after the other, like a shiver
    return figure(o=(7 + .5 * l, -43 - 1.1 * b), r=-.10 - .015 * l2, lean=-5 - .6 * l2, n1=(-9 + .3 * l, -26 - .5 * b), f1=(-9, 0, .5 + .22 * b), n2=(9 + .3 * l, -24 - .5 * b), f2=(19, 0, .7 + .22 * b), nh=(28 + 3 * show, -17 - 2.4 * show), ne=(20.5 + 1.5 * show, -25 - show), hc=(28 + 3.4 * show + l3, 12 - 1.4 * show + .6 * l3), hcf=(-9 + .6 * l3, 13),
        fh=(-29 + .3 * l2, -11 + .6 * l), fe=(-18 + .3 * l2, -4 + .5 * l), head=(-9 - .7 * l2 - .8 * show, -45 - .4 * l2, -.03 * l2 - .05 * show), tie=.8 * l3, tail=(1.4 * l3, .5 * l2), look=(-.8 + 1.1 * max(0, math.sin(tau * (t + .32))), .35 * l), lids=row, eyes={8: .5, 9: .05, 10: .6}.get(i, .85), grin=.4 + .3 * show, brow=.6 * show)
AT = steps(BASE, None, dict(o=(11, -40), r=-.04, n1=(-6, -24), f1=(-9, 0, .3), n2=(13, -21), f2=(21, 0, .5), fh=(-24, -13), fe=(-14, -4), cane=.5, head=(-9, -44, .04), nh=(26, -20), hc=(25, 11), opn=.85, eyes=.6, brow=1., look=(-1., 0), tie=-1), dict(o=(18, -35), r=.10, lean=-2, n1=(-2, -23), f1=(-10, 0, 0.), n2=(21, -17), f2=(26, 0, .5), fh=(-17, -13), fe=(-8, -3), cane=1.05, head=(-8, -44, .02), nh=(24, -22), hc=(20, 12), opn=.6, eyes=.5, brow=1.6, tie=-2, tail=(-2, 1)),
    dict(o=(24, -30), r=.22, lean=0, n1=(3, -23), f1=(-10, -2, .2), n2=(27, -13), f2=(30, 0, .5), fh=(-11, -12), fe=(2, -3), cane=1.4, head=(-8, -43, -.06), nh=(22, -24), hc=(16, 13), opn=.4, eyes=.45, brow=2., grin=1., tie=-3, tail=(-3, 2)),
    dict(o=(-8, -37), r=-.22, lean=-6, n1=(-26, -31), f1=(-37, -6, 0.), n2=(8, -20), f2=(24, 0, 1.2), fh=(-38, -26), fe=(-24, -26), cane=1.5, head=(-10, -45, .12), nh=(32, -28), ne=(22, -31), hc=(42, -2), opn=1., eyes=1., brow=1., grin=1.2, tie=6, tail=(10, -6), look=(-1.2, 0), lids=(1, 1, 1, 1)),
    dict(o=(-28, -29), r=-.32, lean=-8, n1=(-51, -26), f1=(-56, 0, 0.), n2=(-4, -13), f2=(23, 0, 1.4), fh=(-46, -29), fe=(-28, -30), cane=1.46, head=(-12, -44, .22), nh=(34, -24), ne=(22, -30), hc=(48, -8), eyes=1.1, grin=1.5, tie=9, tail=(16, -9), look=(-1.3, .1)),
    dict(o=(-27, -28), r=-.30, fh=(-43, -29), fe=(-27, -29), cane=1.5, head=(-12, -44, .18), nh=(32, -18), ne=(22, -27), hc=(40, 6), tie=4, tail=(8, 0), grin=1.), dict(o=(-14, -34), r=-.20, lean=-6, n1=(-33, -27), f1=(-40, 0, 0.), n2=(4, -19), f2=(21, 0, 1.), fh=(-34, -18), fe=(-21, -14), cane=1.1, head=(-10, -45, .06), nh=(29, -15), ne=(21, -24), hc=(28, 14), tie=-2, tail=(-3, 2), eyes=.8, brow=.4, grin=.6, look=(-.8, 0)),
    dict(o=(-2, -39), r=-.14, lean=-5, n1=(-19, -27), f1=(-21, -3, .4), n2=(6, -22), f2=(20, 0, .8), fh=(-31, -13), fe=(-19, -6), cane=.5, head=(-9, -45, 0.), nh=(28, -16), hc=(26, 13), tie=-1.5, tail=(-2, 1), brow=.1), dict(o=(5, -42), r=-.11, n1=(-11, -26), f1=(-11, 0, .5), n2=(8, -24), f2=(19, 0, .7), fh=(-29, -11), fe=(-18, -4), cane=.16, nh=(29, -17), hc=(28, 12), tie=.4, tail=(.6, 0), grin=.4, brow=0.))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i in (4, 5, 6):                                             # three little taps, and the third one hurts
        h = AT[i]['fh']; hx_, hy_ = f.at(h); a = AT[i]['cane']; tx, ty = hx_ - 52 * math.sin(a), hy_ + 52 * math.cos(a); air = ~grow(f.solid)
        if i >= 5:
            for k in (-1, 0, 1): d = np.abs(Y - ty - 13 * k - (X - tx) * .05); q = (X - tx + 2) / (46 - 12 * abs(k)); f.glow(np.where((q > 0) & (q < 1) & (d < 1.7 * (1 - q)), (.95 - .5 * q) * (1 if i == 5 else .5), 0) * air, STEELARC)
            f.glow(blast(tx, ty, 13 if i == 5 else 11, 1. if i == 5 else .45, 3 + i) * air, GLASS); f.glow(blast(tx + 8, ty - 14, 6.5 if i == 5 else 8, .8 if i == 5 else .4, 7) * air, GLASS); f.glow(blast(tx + 7, ty + 14, 5.5 if i == 5 else 7.5, .7 if i == 5 else .4, 9) * air, GLASS)
        else: d = np.abs(Y - ty - (X - tx) * .05); q = (X - tx + 2) / 50; f.glow(np.where((q > 0) & (q < 1) & (d < 1.5 * (1 - q)), .8 - .5 * q, 0) * air, STEELARC)
    if i == 5: dust(f, CX - 52, GROUND - 1, 5, 12, .8, 2); dust(f, CX + 26, GROUND - 1, 4, 9, .7, 5)
    return f
WIDE = dict(o=(4., -47.), r=-.02, lean=-2., n1=(-10., -25.), f1=(-11., 0., .9), n2=(14., -25.), f2=(20., 0., .9), nh=(33., -27.), ne=(21., -31.), hc=(36., 9.), opn=1., fh=(-33., -26.), fe=(-21., -29.), hcf=(-35., 10.), opf=1., cane=.02, head=(-5., -45., .04))
SHUT = (.02,) * 4
CT = steps(BASE, None, dict(o=(9, -40), r=-.12, nh=(23, -13), hc=(21, 13), opn=.75, fh=(-22, -14), fe=(-16, -6), head=(-8, -44, .02), eyes=.6), dict(o=(10, -37), r=-.16, lean=-7, nh=(9, -14), ne=(20, -18), hc=(12, 14), opn=.0, fh=(-14, -17), fe=(-19, -8), cane=.16, head=(-8, -41, -.12), eyes=.2, brow=1., grin=.8, n1=(-9, -22), n2=(12, -20)), dict(o=(7, -43), r=-.08, lean=-3, nh=(24, -24), ne=(20, -28), hc=(24, 11), opn=.8, fh=(-24, -24), fe=(-19, -24), hcf=(-24, 12), opf=.8, cane=.05, head=(-6, -45, 0.), eyes=.9, brow=-.5, n1=(-9, -25), n2=(11, -24)),
    dict(WIDE, eyes=1., grin=1.2, brow=-1., lids=(1, 1, 1, 1), look=(0, 0)), dict(eyes=0., lids=SHUT, brow=.6, o=(4, -45), hc=(34, 10), hcf=(-33, 11)), dict(eyes=1., lids=(1, 1, 1, 1), brow=-1.4, o=(4, -47.6), hc=(38, 8), hcf=(-37, 9), tie=1), dict(eyes=0., lids=SHUT, brow=.6, o=(4, -45), hc=(34, 10), hcf=(-33, 11), tie=0), dict(eyes=1., lids=(1, 1, 1, 1), brow=-1.2, o=(4, -47), hc=(37, 8), hcf=(-36, 9), look=(-1, 0)),
    dict(o=(6, -44), r=-.07, lean=-4, nh=(30, -21), ne=(21, -28), hc=(31, 12), opf=.7, fh=(-28, -20), fe=(-19, -18), hcf=(-24, 12), cane=.06, head=(-8, -45, .02), eyes=.8, brow=0., grin=.6, n1=(-9, -26), f1=(-9, 0, .6), n2=(10, -24), f2=(19, 0, .7), look=(-.8, 0), tie=-1), dict(o=(7, -42), r=-.10, lean=-5, nh=(29, -17), ne=(21, -25), hc=(28, 13), opf=0., fh=(-28, -13), fe=(-18, -7), hcf=(-9, 13), cane=.1, head=(-9, -45, 0.), eyes=.8, grin=.4, tie=-.5), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:                                                # and the air blinks with them: an eye as big as he is
        o = (1., .16, 1.12, .16, .9)[i - 4]; x, y = CX + 4, GROUND - 58; u = np.clip((X - x) / 74, -1, 1); e = 52 * o * (1 - u * u) ** .8; far = ~grow(grow(f.solid)); dn = 17 * (1 - o) * (1 - u * u); up_ = np.abs(Y - (y - e + dn)); lo_ = np.abs(Y - (y + e * .84 + dn)); k = (.95, .7, 1., .7, .8)[i - 4]
        f.glow(np.where((np.abs(X - x) < 74) & (Y < GROUND - 2), np.maximum(np.clip(1.3 - up_ / 1.5, 0, 1), .8 * np.clip(1.2 - lo_ / 1.2, 0, 1) * (o > .5)), 0) * k * far, GLASS)
        for j in range(-4, 5):                                     # lashes
            u0 = j * .19; ex, ey = x + 74 * u0, y - 52 * o * (1 - u0 * u0) ** .8 + 17 * (1 - o) * (1 - u0 * u0); g = u0 * 1.2; sg = -1 if o > .5 else 1; n = (math.sin(g), -math.cos(g) if o > .5 else math.cos(g)); q = (X - ex) * n[0] + (Y - ey) * n[1]; d = np.abs((X - ex) * n[1] - (Y - ey) * n[0]); f.glow(np.where((q > 0) & (q < 9) & (d < 1.5 * (1 - q / 9) + .2), .8 * k, 0) * far, GLASS)
    return f
HT = steps(BASE, dict(o=(14, -45), r=.24, lean=3, n1=(-2, -29), f1=(-12, -9, .2), n2=(17, -24), f2=(24, 0, .4), fh=(-25, -33), fe=(-20, -17), cane=1.9, head=(-4, -45, .40), nh=(30, -30), ne=(21, -30), hc=(36, 4), eyes=0., lids=SHUT, grin=1.6, brow=-1.5, tie=-5, tail=(-6, 0)), dict(o=(20, -44), r=.36, lean=5, n1=(6, -30), f1=(-6, -14, .2), n2=(24, -23), f2=(28, 0, .2), fh=(-22, -40), cane=2.2, head=(-3, -45, .52), nh=(31, -34), hc=(40, 0), tie=-8, tail=(-9, -2)), dict(o=(19, -39), r=.16, lean=0, n1=(4, -25), f1=(-5, 0, 0.), n2=(24, -20), f2=(31, 0, .3), fh=(-26, -16), fe=(-15, -6), cane=.7, head=(-7, -44, .15), nh=(28, -20), hc=(27, 12), eyes=.3, lids=(.3, .1, .3, .1), grin=.7, brow=1., tie=3, tail=(4, 1)),
    dict(o=(14, -40), r=-.02, lean=-3, n1=(-2, -25), f1=(-6, 0, .2), n2=(17, -21), f2=(26, 0, .5), cane=.3, fh=(-28, -12), fe=(-17, -5), head=(-9, -44, -.05), eyes=.6, lids=(.7, .4, .8, .5), brow=2., grin=.2, nh=(28, -16), tie=1.5, tail=(2, 0)), dict(o=(10, -42), r=-.08, lean=-4, n1=(-6, -26), f1=(-8, 0, .4), n2=(12, -23), f2=(22, 0, .6), cane=.16, head=(-9, -45, -.02), lids=(1, .8, 1, 1), eyes=.8, brow=1., grin=.3, tie=-.5, tail=(0, 0)), dict(o=(8, -43), r=-.10, brow=.3, f1=(-9, 0, .5), n1=(-9, -26), f2=(19, 0, .7), n2=(9, -24), lids=(1, 1, 1, 1), tie=.3), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
ALL = tuple((r, j, z) for r in range(4) for j in range(2) for z in (-1, 1)); H1 = ((3, 1, 1), (2, 0, 1)); H2 = H1 + ((1, 1, 1), (3, 0, 1), (0, 0, 1))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(o=(14, -42), r=.10, lean=0, n1=(0, -26), f1=(-7, 0, .2), n2=(19, -22), f2=(27, 0, .4), specs=0, gl=(-24, -108, -.5), cane=None, cane2=(-46, -52, .9), fh=(-27, -34), fe=(-19, -20), nh=(27, -26), ne=(20, -29), hc=(28, 10), head=(-7, -45, .05), grin=1.2, lids=(1, 1, 1, 1), look=(-.8, -1.), tie=2, tail=(3, 0)),
    dict(o=(9, -39), r=-.10, lean=-4, n1=(-9, -23), f1=(-8, 0, .2), n2=(13, -20), f2=(24, 0, .4), gl=(-38, -66, -1.2), cane2=(-74, -24, .5), fh=(-34, -26), fe=(-20, -20), head=(-10, -44, -.10), look=(-1, 0), lost=H1, balls=((26, -28, 3.6, 0, (0, 1)), (18, -20, 3.6, 4, (-1, 0)))),
    dict(o=(4, -33), r=-.30, lean=-7, n1=(-17, -19), f1=(-10, 0, .3), n2=(8, -16), f2=(22, 0, .6), gl=(-46, -6, -1.7), cane2=(-94, -1.4, 0.), fh=(-37, -10), fe=(-22, -12), nh=(24, -14), hc=(22, 12), head=(-12, -43, -.12), look=(-.6, 1), lost=H2, balls=((36, -14, 3.6, 0, (1, 0)), (14, -4, 3.6, 4, (0, 1)), (24, -24, 3.6, 3, (1, 0)), (-2, -14, 3.6, 1, (-1, 0)), (30, -34, 3.6, 2, (0, -1)))),
    dict(o=(7, -21), r=-.52, lean=-8, n1=(-10, -4), f1=(12, 0, 1.), n2=(4, -4), f2=(28, 0, 1.), gl=(-54, -6, -1.5), fh=(-34, 8), fe=(-21, -4), nh=(18, -8), ne=(17, -18), hc=(20, 8), opn=.8, head=(-13, -42, .0), lost=ALL, balls=((44, -4, 3.6, 0, (1, 0)), (18, -4, 3.6, 4, (0, -1)), (33, -10, 3.6, 3, (0, 1)), (-14, -4, 3.6, 1, (-1, 0)), (39, -18, 3.6, 2, (0, 0)), (-26, -10, 3.6, 0, (-1, 0)), (12, -14, 3.6, 3, (0, 0)))),
    dict(o=(5, -19), fh=(-39, 4), fe=(-22, -8), head=(-14, -42, .10), gl=(-56, -6, -1.4), balls=((50, -4, 3.6, 0, (1, 0)), (22, -4, 3.6, 4, (-1, 0)), (37, -4, 3.6, 3, (1, 0)), (-22, -4, 3.6, 1, (1, 0)), (44, -12, 3.6, 2, (0, 1)), (-38, -4, 3.6, 0, (-1, 0)), (12, -5, 3.6, 3, (0, -1)))),
    dict(o=(4, -18), r=-.62, fh=(-34, 14), head=(-14, -42, -.08), grin=.2, balls=((53, -4, 3.6, 0, (0, 1)), (24, -4, 3.6, 4, (0, 0)), (39, -4, 3.6, 3, (0, 1)), (-26, -4, 3.6, 1, (0, 0)), (46, -10.6, 3.6, 2, (0, 0)), (-42, -4, 3.6, 0, (1, 0)), (13, -4, 3.6, 3, (1, 0)))),
    dict(o=(6, -11), r=-1.0, lean=-6, n1=(16, -4), f1=(36, 0, 1.), n2=(18, -3), f2=(40, 0, .8), fh=(-28, 14), fe=(-14, 4), head=(-10, -44, .22), nh=(12, -10), hc=(14, 6), opn=.5, grin=.6), dict(o=(6, -7), r=-1.24, lean=-3, fh=(-20, 4), fe=(-10, 6), head=(-8, -44, .30), nh=(6, -16), ne=(14, -20), hc=(12, 8), opn=.3, n1=(20, -4), n2=(20, -3)), dict(balls=((54, -4, 3.6, 0, (-1, 0)), (25, -4, 3.6, 4, (-1, 0)), (40, -4, 3.6, 3, (-1, 0)), (-29, -4, 3.6, 1, (1, 0)), (47, -10.6, 3.6, 2, (-1, 0)), (-43, -4, 3.6, 0, (1, 0)), (13, -18, 3.6, 3, (0, 0)))), dict())
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)]); f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'tinkerer', GLASS, TWEED
