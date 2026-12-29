"""Funcionario del Vacío: window thirteen. After so many aeons at his post he and the furniture are one thing: a filing cabinet on a swivel chair, with an arm for each procedure and a mouth that only gives out numbers."""
import kit; CANVAS = (296, 186, 176, 168); kit.canvas(*CANVAS)
from kit import *
METAL = ramp('10191c', '2a3c3a', '4a6254', '7a9274', 'b4c496'); COAT = ramp('1c1216', '40282a', '6c4838', 'a0724c', 'd0a470'); SKIN = ramp('2a2140', '5c5080', '9688b2', 'c8badc', 'f0e8f4'); PAPER = ramp('4a4252', '9a8e92', 'd8ceb8', 'f8f2de'); RED = ramp('3c0a16', '8c1a24', 'd63a30', 'ff8a5e'); DARK = ramp('0c0c14', '22222e', '474856', '8a8c98'); BRASS = ramp('4a2c12', 'b07c28', 'f4cc58')
STAMP = ramp('6a0c1c', 'c8202c', 'ff5a44', 'ffb08c', 'fff4e4'); LAMP = ramp('6a3a14', 'c07c2c', 'ffc860', 'fff0b8', 'ffffff'); STEAM = ramp('6a5a6e', '9a8894', 'cabcb8', 'f2e8d8')
PALETTE = METAL + COAT + SKIN + PAPER + RED + DARK + BRASS + STEAM
FONT = {'1': (2, 6, 2, 2, 7), '3': (7, 1, 3, 1, 7), 'N': (9, 13, 11, 9, 9), 'O': (6, 9, 9, 9, 6)}
#  up: how far the column of the chair has gone up. Six arms, elbow and hand: n1 the stamp, n2 the telephone, n3 the coffee; f1 the form, f2 the pen, f3 the paddle with the number. st: how the stamp is turned; tk: how much ticket hangs from the mouth; dr: the three drawers, how open; cas: turn of the wheels; tie: how it swings; fly: papers in the air
BASE = dict(x=0., up=0., lean=0., sq=1., head=(-6., -73., 0.), n1=((-24., -40.), (-35., -34.)), n2=((31., -52.), (14., -69.)), n3=((27., -38.), (36., -50.)), f1=((-23., -64.), (-36., -80.)), f2=((-29., -53.), (-23., -65.)), f3=((21., -70.), (29., -81.)), st=0., ph=0., tk=1., dr=(0., 0., 0.), cas=0., tie=0., eyes=.55, brow=0., jaw=0., t=0., steam=1., sheet=0., pad=0., mug=0., fly=(), drop=0., back=0)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); t, up = p['t'], p['up']; at = bend(p['x'], 0., p['lean'], p['sq'], tall=80.); U = lambda q: at((q[0], q[1] - up) + tuple(q[2:])); P = lambda *L: [U(q) for q in L]; anyw = np.ones_like(f.solid); bx = CX + p['x']
    # the foot of the chair: five little wheels that squeak
    for k, (x, y) in enumerate(((15, -7), (-14, -7.4), (22, -3.4), (0, -2.8), (-21, -3.6))):
        if k > 1: f.limb([(bx, GROUND - 11), (bx + x * .6, GROUND + y - 5), (bx + x, GROUND + y - 2.4)], (3., 2.4, 1.8), DARK, .10, n=20)
        z = 3.3 if k > 1 else 2.6; f.orb(bx + x, GROUND + y + (0 if k > 1 else 2), z, z, DARK, .04 - .2 * (k < 2)); a = p['cas'] + k; f.flat(np.hypot(X - bx - x - 1.2 * math.cos(a), Y - GROUND - y - 1.2 * math.sin(a)) < .8, DARK[3])
    c0, c1 = (bx, GROUND - 9), at((0, -22 - up)); f.limb([c0, c1], (4.2, 4.2), DARK, .0, n=20); f.limb([((c0[0] + c1[0]) / 2, (c0[1] + c1[1]) / 2 + 1), c1], (2.7, 2.7), METAL, .24, n=20); f.stroke([(c0[0] - 1.4, c0[1] - 2), (c1[0] - 1.4, c1[1] + 2)], PAPER[3], .5)
    f.limb([at((3, -20 - up)), at((14, -19 - up)), at((17, -16 - up))], (1.1, 1.1, 1.5), DARK, .2, n=14)
    def arm(s0, q, lo, near=1):                                    # a coat sleeve worn thin, cuff, wrist. Gives back the hand
        s_, e, h = U(s0), U(q[0]), U(q[1]); a = math.atan2(h[1] - e[1], h[0] - e[0]); b = math.atan2(e[1] - s_[1], e[0] - s_[0]); m1 = ((s_[0] + e[0]) / 2, (s_[1] + e[1]) / 2 + 1.4); w = (h[0] - math.cos(a) * 3.4, h[1] - math.sin(a) * 3.4)
        f.limb([(w[0] - math.cos(a) * 3, w[1] - math.sin(a) * 3), w], (3.1, 3.), PAPER, lo + .14, n=10)
        m, v, d = f.limb([s_, m1, e, ((e[0] + w[0]) / 2, (e[1] + w[1]) / 2 + .6), (w[0] - math.cos(a) * 2.6, w[1] - math.sin(a) * 2.6)], (5.4, 4.6, 3.9, 3.6, 3.5), COAT, lo, n=44); f.flat(m & (np.abs(v - .5) < .055) & (d < .78), COAT[1]); f.flat(m & (np.abs(v - .5) < .035) & (d < .5), COAT[2])
        for z in (.36, .43, .60): f.flat(m & (np.abs(v - z) < .012) & (d < .8), COAT[1 if lo > -.1 else 0])
        return h, a
    def fist(h, a, lo, back=0):                                    # long fingers, closed
        ca, sa = math.cos(a), math.sin(a); B = lambda *L: [(h[0] + i * ca - j * sa, h[1] + i * sa + j * ca) for i, j in L]; f.form(B((-2.6, -2.6), (2, -3.6), (5, -2.4), (5, 2.6), (2, 3.6), (-2.6, 2.6)), SKIN, 3, lo + .06)
        for j in (-1.6, .2, 1.9): f.stroke(B((1.6, j), (4.8, j * .95)), SKIN[1], .5)
    far, nr = (-9., -57.), (11., -57.)
    # paddle with the number
    h, a = arm((8, -58), p['f3'], -.16); z = p['pad']; c, s = math.cos(z), math.sin(z); T = (h[0] + 13 * s, h[1] - 13 * c); f.limb([(h[0] - 4 * s, h[1] + 4 * c), T], (1.1, 1.1), BRASS, .1, n=16); f.orb(T[0], T[1], 8.4, 8.4, RED, .02); f.flat(np.hypot(X - T[0], Y - T[1]) < 6.6, PAPER[3]); f.flat((np.hypot(X - T[0], Y - T[1]) < 6.6) & (np.hypot(X - T[0] + 1.4, Y - T[1] + 1.4) > 6.8), PAPER[2])
    def text(w, x, y, col, sz=1, light=None):
        x, y = round(x), round(y)
        for ch in w:
            n = 4 if ch in 'NO' else 3
            for r_, bits in enumerate(FONT[ch]):
                for c_ in range(n):
                    if bits >> (n - 1 - c_) & 1: f.rgb[y + r_ * sz:y + r_ * sz + sz, x + c_ * sz:x + c_ * sz + sz] = col
            x += (n + 1) * sz
    text('13', T[0] - 3.4, T[1] - 2.4, RED[1]); fist(h, a, -.14)
    # the form, and who fills it in
    h, a = arm(far, p['f1'], -.14); z = p['sheet']; c, s = math.cos(z), math.sin(z); S = lambda *L: [(h[0] + 1 + i * c - j * s, h[1] + i * s + j * c) for i, j in L]; f.slab(S((-8, -14), (8, -13), (7.4, 7), (-8.6, 6)), PAPER, .84, .14, .2)
    for k in range(4): f.stroke(S((-5.6, -10 + k * 3.2), (4.8 - 3 * (k % 2), -9.6 + k * 3.2)), PAPER[1], .5)
    f.flat(np.abs(np.hypot(X - S((3, 1.6))[0][0], Y - S((3, 1.6))[0][1]) - 2.2) < .7, RED[2]); f.form([(h[0] - 4, h[1] + 3), (h[0] - 1, h[1] + 1.6), (h[0] + 4, h[1] + 3), (h[0] + 5, h[1] + 7), (h[0], h[1] + 9), (h[0] - 4, h[1] + 7)], SKIN, 2, -.06); f.limb([(h[0] + 2, h[1] + 5), (h[0] + 2.4, h[1] + 1), (h[0] + 1.4, h[1] - 2)], (1.7, 1.5, 1.2), SKIN, .04, n=10, line=SKIN[0])
    h, a = arm((-9, -52), p['f2'], -.10); fist(h, a, -.08); f.limb([(h[0] + 4, h[1] + 3), (h[0] - 1, h[1] - 3), (h[0] - 5, h[1] - 8)], (1.4, 1.4, .5), BRASS, .24, n=14)
    # the cabinet he used to file things in, and is now
    f.slab(P((9, -58), (9, -22), (18, -25), (18, -59)), METAL, .30, .1, .1); f.slab(P((-14, -58), (-14, -22), (9, -22), (9, -58)), METAL, .60, .14, .22)
    for x0, y0 in ((13, -50), (14, -38), (12, -31)): f.stroke(P((x0, y0), (x0 + 2.6, y0 + 2)), METAL[2], .6)
    for k, y in enumerate((-57, -46, -35)):
        o = p['dr'][k] * 11; y1 = y + 10; a_ = [(-12.6, y), (-12.6, y1), (7.6, y1), (7.6, y)]
        if o > .6:
            f.slab(P(*a_), DARK, .1); f.slab(P((7.6, y), (7.6, y1), (7.6 - o, y1 + o * .5), (7.6 - o, y + o * .5)), METAL, .28)
            for j in range(3): f.slab(P((-11 - o * (.3 + .25 * j), y - 3.4 + o * (.12 + .12 * j)), (-11 - o * (.3 + .25 * j), y + 5), (5 - o * (.3 + .25 * j), y + 5), (5 - o * (.3 + .25 * j), y - 3 + o * (.12 + .12 * j))), PAPER, .55 + .12 * j, .1)
        f.slab(P(*[(x - o, y_ + o * .5) for x, y_ in a_]), METAL, .72 - .05 * k, .16, .3); q = P((-8 - o, y + 2.4 + o * .5), (-8 - o, y + 5.4 + o * .5), (-1 - o, y + 5.4 + o * .5), (-1 - o, y + 2.4 + o * .5)); f.flat(poly(q), PAPER[3 if k else 2]); f.stroke(P((-7 - o, y + 4 + o * .5), (-3 - o, y + 4 + o * .5)), DARK[2], .5); f.stroke(P((1.4 - o, y + 6.8 + o * .5), (5.6 - o, y + 6.8 + o * .5)), DARK[0], .8); f.stroke(P((1.4 - o, y + 5.8 + o * .5), (5.6 - o, y + 5.8 + o * .5)), BRASS[2], .7)
    for x, y in ((-10, -26), (-12, -30), (4, -27)): q = U((x, y)); f.flat((np.hypot((X - q[0]) / 2, Y - q[1]) < 1) & f.solid, COAT[2])
    f.form(P((-17, -24), (-15, -20), (0, -18.6), (16, -20), (20, -25), (9, -22.6), (-6, -22)), RED, 3, -.04)
    # shoulders of a coat that hangs from him as from a hanger
    f.form(P((-17, -54), (-16, -61), (-9, -66), (3, -67), (14, -64), (21, -58), (21, -48), (16, -42), (13, -50), (9, -52), (6, -44), (2, -53), (-5, -53), (-9, -45), (-12, -51), (-15, -46)), COAT, 6, .04); [f.stroke(P(a_, b_), COAT[1], .5) for a_, b_ in (((-13, -61), (-13.6, -50)), ((10, -64), (12, -51)), ((15, -62), (17, -47)))]
    f.form(P((-8, -65), (-9, -57), (-3, -54), (1, -56), (4, -65)), PAPER, 3, .04); w = p['tie']; f.form(P((-5, -60), (-1, -60), (-.4, -56.6), (1.4 + w, -45), (-1.6 + w * 1.3, -41, 1), (-5 + w, -45), (-4.6, -56.6)), RED, 2, .10); f.stroke(P((-4.6, -56.8), (-.6, -56.8)), RED[0], .7); [f.stroke(P((-4.4 + w * z, -56 + 13 * z), (-.2 + w * z, -53 + 13 * z)), BRASS[1], .5) for z in (.2, .5)]
    def stamp():                                                   # DENIED, always
        h, a = arm((-12, -47), p['n1'], .04); z = p['st']; c, s = math.cos(z), math.sin(z); B = lambda *L: [(h[0] + i * c - j * s, min(GROUND + .4, h[1] + i * s + j * c)) + tuple(k) for i, j, *k in L]
        f.limb(B((0, -7), (0, 6)), (2.1, 2.1), BRASS, .1, n=12); f.orb(*B((0, -8))[0], 4.4, 3.8, COAT, .16); f.form(B((-9, 6, 1), (9, 6, 1), (10, 11, 1), (-10, 11, 1)), COAT, 3, .1); f.form(B((-10.6, 11, 1), (10.6, 11, 1), (10.6, 15, 1), (-10.6, 15, 1)), RED, 2, .2); fist(h, a, .1)
    if p['back']: stamp()
    # head
    hd = about(p['head'][:2], p['head'][2]); K = lambda *L: P(*[hd((p['head'][0] + q[0], p['head'][1] + q[1]) + tuple(q[2:])) for q in L]); j = p['jaw']
    f.limb(P((0, -62), (-1, -66)) + K((2, 8)), (4., 3.6, 3.8), SKIN, -.24, n=14)
    f.form(K((9, -4), (13, -6), (14, -1), (11, 3), (8, 2)), SKIN, 2, -.08); f.stroke(K((10, -3), (12, -2.6), (10.6, .4)), SKIN[1], .5)
    m = f.form(K((-11, -2), (-10, -12), (-3, -19), (5, -18), (10, -10), (10, 1), (7, 9 + j), (0, 12.6 + j), (-8, 11 + j), (-11.4, 5)), SKIN, 9, .06)
    for L in (((-8.6, -12.6), (-3, -17), (4, -16.4), (9, -8)), ((-9.4, -10.6), (-3, -14.6), (3, -13.8), (8.4, -7)), ((-6.4, -15.6), (0, -18.4), (6, -16.4), (10, -9)), ((-7, -15), (-9.6, -17), (-9, -20))): f.stroke(K(*L), COAT[0], .5, inside=anyw)          # what is left of the hair, combed from one side to the other
    f.form(K((6.4, -9), (10, -13), (12.4, -8), (11.6, -1), (8.6, 0)), COAT, 2, -.16)
    f.stroke(K((-7, -9.8), (-1, -10.6), (4, -9.8)), SKIN[2], .6)
    ey = p['eyes']
    for e, w_ in ((-6.6, 3.5), (2.6, 4.)):
        q = K((e, -3))[0]; f.flat((np.hypot((X - q[0]) / (w_ + 1), (Y - q[1] - .8) / 4.4) < 1) & m, SKIN[1]); f.flat((np.hypot((X - q[0]) / w_, (Y - q[1]) / 3.4) < 1) & m, SKIN[0])
        lid = (Y - q[1]) > 3.2 - 6.2 * min(1.05, ey) + p['brow'] * (.35 if e < 0 else -.35) * (X - q[0]); g = (np.hypot((X - q[0]) / (w_ - .5), (Y - q[1]) / 2.9) < 1) & lid & m; f.glow(np.where(g, .92, 0), STAMP) if p['brow'] > 1.1 else f.flat(g, PAPER[3]); f.flat(g & (np.abs(X - q[0] + 1.2) < 1.1) & (np.abs(Y - q[1] - .4) < 1.6), DARK[0])
        f.flat((np.hypot((X - q[0]) / w_, (Y - q[1]) / 3.4) < 1) & ~lid & m, SKIN[2]); f.stroke(K((e - w_, 1.6), (e, 2.6), (e + w_, 1.4)), SKIN[1], .5)
        b = p['brow'] * (1 if e < 0 else -1); f.stroke(K((e - 3.6, -7.4 - b), (e, -8.2), (e + 3.6, -7.2 + b)), COAT[1], .9)
    f.form(K((-4.4, -4), (-8.6, 1), (-9.6, 4), (-5.4, 5.2), (-2, 3.4), (-1.6, -2)), SKIN, 3, .12)
    for a_, b_ in (((-11, 1.4), (-6, 1.4)), ((-1.4, 1.4), (4.4, 1.4))): f.flat((np.abs(np.hypot((X - K(((a_[0] + b_[0]) / 2, 1.2))[0][0]) / 1.3, Y - K((0, 1.8))[0][1]) - 2.4) < .55) & (Y > K((0, .6))[0][1]), BRASS[2])
    f.stroke(K((4.4, 1), (9.6, -2.4)), BRASS[1], .6)
    # the slot, and its ticket
    f.form(K((-8.4, 6.6), (3.4, 6.4), (3.6, 9.6 + j), (-8.2, 9.8 + j)), DARK, 2, .22); f.flat(ring(K((-7, 7.6), (2.2, 7.4), (2.2, 8.8 + j), (-7, 9 + j))), DARK[0])
    def ticket():
        if p['tk'] < .05: return
        q = K((-2.6, 8.4 + j * .5))[0]; L = 5 + 16 * p['tk']; w = lambda k: 1.4 * math.sin(tau * (t + k)) * k + w0 * k * k; w0 = 3 * p['tie'] * .5; R = [(q[0] + w(k / 6), q[1] + L * k / 6) for k in range(7)]; W2 = 4.6; f.slab([(x - W2, y) for x, y in R] + [(R[-1][0], R[-1][1] - 1.6)] + [(x + W2, y) for x, y in R[::-1]], PAPER, .88, .1, .2)
        for k in range(1, 6):
            if k < 5 * p['tk'] and k not in (3, 4): f.stroke([(R[k][0] - 2.8, R[k][1]), (R[k][0] + 2.6, R[k][1])], PAPER[1], .5)
        if p['tk'] > .8: text('13', R[4][0] - 3, R[4][1] - 3, RED[2])
    # telephone: nobody at the other end either
    h, a = arm(nr, p['n2'], .02); z = p['ph']; c, s = math.cos(z), math.sin(z); B = lambda *L: [(h[0] + i * c - j * s, h[1] + i * s + j * c) for i, j in L]; g0, g1 = B((-1, 9))[0], U((17, -44)); f.limb([g0, ((g0[0] + g1[0]) / 2 + 3, (g0[1] + g1[1]) / 2 + 10), g1], (1.2, 1.2, 1.2), DARK, .1, lambda q, d: .3 * np.sin(q * 60), n=40) if p['drop'] < .5 else None
    f.limb(B((-1, -9), (2.4, 0), (-1, 9)), (2.4, 2.2, 2.4), DARK, .12, n=20); f.orb(*B((-2.6, -9.6))[0], 3.6, 3.2, DARK, .1); f.orb(*B((-2.6, 9.6))[0], 3.6, 3.2, DARK, .02); fist(h, a, .06)
    # coffee
    h, a = arm((14, -52), p['n3'], .06); z = p['mug']; c, s = math.cos(z), math.sin(z); B = lambda *L: [(h[0] + i * c - j * s, h[1] + i * s + j * c) + tuple(k) for i, j, *k in L]; f.limb(B((6, -8), (11, -8), (11, -2), (6, -1)), (1.2, 1.3, 1.2), PAPER, .1, n=20); f.form(B((-6, -11, 1), (-5.4, 1, 1), (0, 2.4), (5.4, 1, 1), (6, -11, 1)), PAPER, 5, .08); f.form(B((-6, -11), (0, -9.4), (6, -11), (0, -12.6)), COAT, 1, -.1); f.stroke(B((-5.4, -6), (0, -4.6), (5.4, -6)), RED[2], 1.1)
    f.form([(h[0] - 5, h[1] - 2), (h[0] + 3, h[1] - 3), (h[0] + 4, h[1] + 2), (h[0] - 1, h[1] + 4), (h[0] - 5, h[1] + 2)], SKIN, 2, .1); [f.stroke([(h[0] - 5, h[1] - 1 + k * 1.8), (h[0], h[1] - 1.2 + k * 1.8)], SKIN[1], .5) for k in (0, 1)]
    if p['steam'] > .05: q = B((0, -13))[0]; f.smoke([(q[0] + 2.4 * math.sin(tau * (t - n * .2)) * (.3 + .3 * n), q[1] - 1 - n * 4.4, (1.5 + .55 * n) * p['steam'], 1.) for n in range(4)], STEAM, seed=5)
    if not p['back']: stamp()
    ticket()
    for x, y, a, z in p['fly']: x, y = CX + x, min(GROUND - 1.6, GROUND + y); c, s = math.cos(a), math.sin(a); k = .3 + .7 * abs(math.cos(a * 1.7 + z)); f.slab([(x + i * c - j * s * k, min(GROUND + .4, y + i * s + j * c * k)) for i, j in ((-6, -5), (6, -5), (6, 5), (-6, 5))], PAPER, .86 - .3 * (1 - k), .1); f.stroke([(x - 3 * c, y - 3 * s), (x + 3 * c, y + 3 * s)], PAPER[1], .5)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); tap = {8: .5, 9: 1., 10: .3, 11: 1., 12: .4}.get(i, 0.); pen = math.sin(tau * 4 * t); sigh = max(0., math.sin(tau * (t - .5))) * (t > .5)          # every arm minds its own business; the head thinks of lunch
    return figure(t=t, up=1.6 * b, lean=.8 * l2, head=(-6 - .5 * l2, -73 + .4 * l + .8 * sigh, .03 * l2 + .05 * sigh), n1=((-24 - .4 * l, -40 - 1.4 * tap), (-35, -34 - 4.4 * tap)), n2=((31 + .6 * l2, -52 + .5 * l), (14, -69 + .3 * l)), n3=((27, -38 + .6 * l2), (36 + .5 * l3, -50 - 1.6 * max(0, l3))), f1=((-23, -64 + .5 * l3), (-36 - .6 * l2, -80 - .8 * l2)), f2=((-29, -53), (-23 + 1.1 * pen, -65 - .5 * abs(pen))), f3=((21 + .4 * l2, -70), (29 + 1.4 * l3, -81 + .5 * l3)), pad=.10 * l3, st=.04 * l2, tie=.5 * l3, tk=1 + .06 * l2, sheet=.05 * l2, eyes={2: .4, 3: .05, 4: .05, 5: .4}.get(i, .55 - .15 * sigh))
AT = steps(BASE, None, dict(t=.06, up=-4, lean=3, head=(-5, -72, .05), eyes=.8, brow=.5, n1=((-24, -46), (-32, -54)), st=-.1, f3=((22, -68), (33, -78)), pad=.3, tie=-.5), dict(t=.12, x=4, up=6, lean=7, cas=.8, head=(-5, -73, .08), eyes=.9, brow=1., back=1, n1=((-27, -62), (-33, -82)), st=-.3, f1=((-24, -58), (-38, -66)), sheet=-.2, f2=((-28, -48), (-24, -56)), n3=((28, -36), (39, -45)), tie=-1), dict(t=.18, x=8, up=16, lean=12, cas=1.6, head=(-6, -74, -.06), eyes=1.05, brow=1.5, jaw=2.6, n1=((-22, -76), (-4, -101)), st=-1.3, f1=((-25, -56), (-40, -58)), sheet=-.4, f3=((25, -70), (39, -78)), pad=.8, n3=((29, -36), (42, -41)), tk=.8, tie=-1.6),
    dict(back=0, t=.26, x=-14, up=12, lean=-12, cas=-2., head=(-10, -72, -.12), jaw=4., n1=((-34, -70), (-54, -74)), st=-.7, f1=((-20, -66), (-24, -88)), sheet=.4, f2=((-27, -58), (-22, -70)), f3=((25, -66), (37, -76)), pad=.7, n3=((28, -40), (38, -48)), mug=.35, tk=1.5, tie=3.), dict(t=.34, x=-28, up=-5, lean=-24, cas=-4., head=(-12, -70, -.18), jaw=3., n1=((-33, -52), (-56, -38)), st=-.03, f1=((-18, -68), (-20, -92)), sheet=.7, f2=((-26, -60), (-20, -73)), f3=((23, -72), (27, -86)), pad=-.4, mug=-.3, tk=1.7, tie=4.), dict(t=.40, up=-3, lean=-20, jaw=1., n1=((-32, -52), (-55, -39)), tie=1.5, tk=1.3, pad=-.1, mug=0.),
    dict(t=.5, x=-22, up=2, lean=-8, cas=-3., head=(-8, -73, -.04), jaw=0., brow=.6, eyes=.7, n1=((-26, -60), (-38, -68)), st=-.2, f1=((-22, -64), (-32, -82)), sheet=.1, f2=((-29, -54), (-23, -66)), f3=((22, -70), (31, -80)), tie=-1.5, tk=1.), dict(t=.7, x=-10, up=1, lean=2, cas=-1.4, head=(-6, -73, .02), brow=.2, eyes=.6, n1=((-25, -46), (-36, -44)), st=-.05, f1=BASE['f1'], sheet=0., f2=BASE['f2'], f3=BASE['f3'], n3=BASE['n3'], pad=.1, tie=-.4), dict(t=.88, x=-2, up=0, lean=1, cas=-.3, brow=0., eyes=.55, n1=((-24, -41), (-35, -36)), st=0., tie=0.))
def verdict(f, x, y, k):                                           # what the rubber leaves written in the air
    m = np.zeros_like(f.solid); x0, y0 = int(x) - 15, int(y) - 9; m[y0:y0 + 19, x0:x0 + 31] = True; m[y0 + 2:y0 + 17, x0 + 2:x0 + 29] = False; m[[y0, y0, y0 + 18, y0 + 18], [x0, x0 + 30, x0, x0 + 30]] = False; c = x0 + 5
    for ch in 'NO':
        for r_, bits in enumerate(FONT[ch]):
            for c_ in range(4):
                if bits >> (3 - c_) & 1: m[y0 + 4 + r_ * 2 + (r_ > 2):y0 + 6 + r_ * 2 + (r_ >= 2), c + c_ * 2 + (c_ > 1):c + c_ * 2 + 2 + (c_ >= 1)] = True
        c += 11
    f.glow(np.where(m & ((noise(X * .5, Y * .5, 4) < k) | (k > .9)), .35 + .55 * k, 0) * (~f.solid), STAMP)
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: sweep(f, CX - 40, GROUND - 62, 50, 5.6, 3.6, 13, 1., STAMP)
    if i == 5: x, y = CX - 94, GROUND - 24; e = np.hypot((X - x) / 26, (Y - y) / 9); f.glow(blast(x, y, 23, 1.1, 5, .8) * (~f.solid), STAMP)
    if i in (6, 7, 8): verdict(f, CX - 98, GROUND - (26 if i == 6 else 30), {6: 1., 7: .95, 8: .45}[i])
    return f
REST = dict(n1=((-24., -38.), (-33., -26.)), n2=((30., -46.), (22., -52.)), f1=((-24., -54.), (-36., -50.)), f2=((-28., -46.), (-24., -48.)), f3=((23., -68.), (35., -70.)))
CT = steps(BASE, None, dict(t=.08, eyes=.3, head=(-5, -72, .06), n3=((27, -42), (32, -58)), tk=.6), dict(REST, t=.16, up=-3, eyes=.05, head=(-5, -72, .10), n3=((28, -47), (18, -62)), tk=.2, sheet=-.5, pad=.9, ph=-.5), dict(t=.25, up=-4, n3=((29, -50), (2, -57)), mug=-.2, tk=0., head=(-4, -72, .02), eyes=.2), dict(t=.33, up=-5, mug=-.55, head=(-4, -73, .12), eyes=0., steam=1.3), dict(t=.42, up=-4, mug=-.75, head=(-4, -73, .18)), dict(t=.5, up=-5, mug=-.6, head=(-4, -73, .14)), dict(t=.58, up=-4, mug=-.8, head=(-4, -73, .2)), dict(t=.67, up=-3, mug=-.3, head=(-5, -73, .08), n3=((29, -48), (10, -58)), eyes=.25, steam=1.), dict(t=.76, up=1, mug=0., n3=((28, -42), (28, -54)), eyes=.7, brow=-.6, tk=.3, head=(-6, -74, 0.), n1=((-24, -39), (-34, -30)), n2=((31, -50), (17, -64)), ph=-.2, f1=((-23, -60), (-36, -68)), f2=((-29, -50), (-24, -58)), f3=((22, -68), (32, -77)), sheet=-.1, pad=.3), dict(t=.88, up=1, n3=BASE['n3'], n1=BASE['n1'], n2=BASE['n2'], f1=BASE['f1'], f2=BASE['f2'], f3=BASE['f3'], pad=.05, ph=0., tk=.8, brow=0., eyes=.6, sheet=0., head=BASE['head']), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:                                                # the shutter of window thirteen comes down behind him
        k = {4: .4, 5: .85, 6: 1., 7: 1., 8: .55}[i]; dx, y = np.abs(X - CX - 2), Y - (GROUND - 107); hot = np.where((dx < 47.6) & (dx > 45.8) & (y > 0) & (y < 104), .42, 0); hot = np.maximum(hot, np.where((dx < 48) & (y > 0) & (y < 3), .6, 0)); hot = np.maximum(hot, np.where((dx < 54) & (y > 102) & (y < 105), .5, 0)); q = 6 + 96 * k
        hot = np.maximum(hot, np.where((dx < 43.6) & (y > 7) & (y < q) & (((Y - q) % 8) < 1), .30, 0)); hot = np.maximum(hot, np.where((dx < 43.6) & (np.abs(y - q) < 1.1), .7, 0)); f.glow(hot * (~f.solid), LAMP)
    return f
SPRUNG = ((-22., -66., .4, 0.), (-30., -52., 1.4, .5), (-14., -84., 2.2, 1.), (-38., -72., .9, 1.7), (24., -100., 2.7, 2.))
def papers(k, n=5): return tuple((x0 - (10 + 5 * (j % 3)) * k * (1 if j != 4 else -1.1), min(-1.6, y0 - 26 * k + 24 * k * k), a + 2.1 * k if y0 - 26 * k + 24 * k * k < -2 else 0., z) for j, (x0, y0, a, z) in enumerate(SPRUNG[:n]))
HT = steps(BASE, dict(t=.1, x=7, up=5, lean=11, cas=1., head=(-2, -74, .28), jaw=3.6, eyes=1.05, brow=-1.2, dr=(1., .3, .7), n1=((-26, -52), (-40, -58)), st=-.5, n2=((32, -58), (24, -78)), ph=.6, n3=((29, -44), (42, -60)), mug=.5, f1=((-24, -68), (-34, -90)), sheet=-.3, f2=((-30, -58), (-36, -72)), f3=((24, -70), (37, -82)), pad=.6, tie=-3, tk=1.4, fly=papers(.1)), dict(t=.2, x=14, up=8, lean=16, cas=2.2, head=(0, -74, .38), dr=(1.1, .8, 1.), n1=((-27, -56), (-42, -66)), n3=((30, -46), (44, -64)), mug=.7, f3=((24, -74), (40, -84)), pad=.9, tie=-4, fly=papers(.45)), dict(t=.35, x=15, up=1, lean=6, cas=2.6, head=(-4, -72, .10), jaw=1.6, eyes=.9, dr=(.9, .8, .7), n1=((-25, -46), (-37, -46)), st=-.1, n2=((31, -53), (16, -70)), ph=.1, n3=((28, -38), (38, -50)), mug=.1, f1=((-23, -62), (-37, -76)), f2=((-29, -54), (-26, -66)), f3=((22, -70), (31, -80)), pad=-.2, tie=2, tk=1.1, fly=papers(.95)), dict(t=.5, x=11, up=-3, lean=-3, cas=2., head=(-7, -72, -.05), jaw=0., eyes=.6, brow=1., dr=(.4, .5, .3), tie=1, pad=.1, fly=papers(1.4)), dict(t=.65, x=6, up=0, lean=-1, cas=1., head=BASE['head'], brow=.8, dr=(.1, .15, 0.), n1=BASE['n1'], st=0., n2=BASE['n2'], ph=0., n3=BASE['n3'], mug=0., f1=BASE['f1'], sheet=0., f2=BASE['f2'], f3=BASE['f3'], pad=0., tie=0, tk=1., fly=papers(1.9)), dict(t=.85, x=2, lean=0, cas=.3, brow=.3, eyes=.55, dr=(0., 0., 0.), fly=()), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(t=.3, x=14, up=3, lean=4, cas=2.5, head=(-5, -73, .05), jaw=2., eyes=1., brow=-1., dr=(1., .9, .9), n1=((-25, -46), (-38, -44)), st=0., n2=((31, -53), (16, -70)), ph=.1, n3=((28, -38), (38, -50)), mug=.2, f1=((-23, -60), (-37, -72)), sheet=0., f2=((-29, -52), (-27, -62)), f3=((22, -70), (31, -81)), pad=0., tie=0, tk=1.5), dict(t=.38, x=12, lean=0, eyes=.8, brow=-.8, tk=1.9, jaw=2.6, f2=((-28, -46), (-32, -34))), dict(t=.45, up=1, eyes=.55, tk=2.3, f1=((-26, -52), (-38, -40)), sheet=-1.2, n2=((31, -46), (34, -30)), ph=1.4, drop=1.), dict(t=.52, up=-3, lean=-3, eyes=.4, tk=2.6, n3=((28, -36), (36, -22)), mug=1.2, steam=0., f1=((-26, -48), (-34, -30)), sheet=-1.8, dr=(1., 1.1, 1.)), dict(t=.6, up=-8, lean=-7, head=(-9, -71, -.2), eyes=.25, jaw=2., n1=((-26, -36), (-36, -20)), f3=((26, -68), (40, -62)), pad=1.4, tie=1.), dict(t=.7, up=-10, lean=-11, sq=.96, head=(-13, -68, -.45), eyes=.1, f3=((28, -56), (38, -38)), pad=2.4), dict(t=.8, up=-11, lean=-14, sq=.92, head=(-16, -64, -.7), eyes=0., jaw=1., f3=((27, -50), (35, -30)), pad=2.9, dr=(1., 1.2, 1.1), tk=2.4), dict(t=.9, sq=.90, lean=-15, head=(-17, -62, -.78)), dict(t=1.))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 'fly': papers(min(2.6, (i + .3) * .36))}); f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'clockmaker', STAMP, PAPER
