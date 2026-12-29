"""La Máquina que Piensa: a typewriter with a body. She climbed on the plinth by herself, sat down like the statue, and has been thinking ever since; now and then she looks up, and it is about you."""
import kit; CANVAS = (404, 224, 236, 204); kit.canvas(*CANVAS)
from kit import *
MINT = ramp('0b1c2a', '17424c', '2f7472', '62a893', 'a6d6b4', 'e8fbdc'); CREAM = ramp('3a3040', '80717a', 'c4b49c', 'ece0c0', 'fffbe8'); RUB = ramp('0b0a14', '1e1d2c', '3a3a50', '64667e'); STEEL = ramp('242840', '566080', '98a6bc', 'd8e4ea', 'ffffff'); WOOD = ramp('1c0e16', '44242a', '78423a', 'a86a4c'); STONE = ramp('4a4660', '8a8698', 'bcb8bc', 'e2ded6'); BRASS = ramp('3e2210', '8a5a1e', 'd0a03c', 'ffe48a')
EYE = ramp('3c0a34', '96145c', 'ee2e74', 'ff7e96', 'ffd2cc', 'ffffff'); LAMP = ramp('0e3a30', '1f8a5a', '5ce08a', 'd8ffd0'); PALETTE = MINT + CREAM + RUB + STEEL + WOOD + STONE + BRASS
FONT = dict(P=('####', '#..#', '####', '#...', '#...'), I=('#', '#', '#', '#', '#'), E=('####', '#...', '###.', '#...', '####'), N=('#...#', '##..#', '#.#.#', '#..##', '#...#'), S=('####', '#...', '####', '...#', '####'), O=('####', '#..#', '#..#', '#..#', '####'))
HIP = (18., -54.)
#  hip: how far she has risen from the seat. r: the lean of the back. head: x, y, turn, over the neck. jaw: the keyboard drops. smile. lens: how bright; lid: 0 open 1 shut. look: where the pupils go. e, w: elbow and fist of the near arm, open_: 0 fist 1 finger up. fe, fw: the far arm, tap: its finger. car: the carriage. line: what it has typed of the line. reel: turn of the reels. tape: how much tape is loose
BASE = dict(x=0., hip=(0., 0.), r=0., head=(0., 0., 0.), jaw=0., smile=.5, lens=.85, lid=.22, look=(-.6, 1.6), e=(-25., -69.), w=(-40., -82.), wa=-1.75, point=0., fe=(-22., -74.), fw=(-46., -66.), tap=0., car=0., line=.4, page=0., reel=0., lamps=0, bulb=0., cocoon=0., f1=(-22., -20.), f2=(-40., -20.), k1=(-32., -61.), k2=(-41., -58.), spring=0., word='PIENSO', off=0., loose=0., t=0., keys=(), bits=())
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); G = lambda q: (CX + q[0], min(GROUND + .5, GROUND + q[1] + 3)) + tuple(q[2:]); t = p['t']; on = 1 - p['off']; hx_, hy_ = HIP[0] + p['hip'][0], HIP[1] + p['hip'][1]
    ub = about(HIP, p['r'], p['hip']); U = lambda *L: [G(ub(q)) for q in L]; L_ = lambda *L: [G(q) for q in L]
    # the plinth, with its little brass plate
    S_ = lambda *L: [(CX + x, GROUND + y) for x, y in L]
    f.slab(S_((-62, -3), (-62, .5), (70, .5), (70, -3)), STONE, .5, .3); f.slab(S_((-57, -13), (-57, -3), (65, -3), (65, -13)), STONE, .62, .35, .25); f.slab(S_((-62, -17), (-62, -13), (70, -13), (70, -17)), STONE, .86, .3); f.stroke(S_((-61, -13.4), (69, -13.4)), STONE[1], .5); f.stroke(S_((-56, -12.4), (64, -12.4)), STONE[0], .6)
    for V in (((-50, -12), (-44, -8), (-46, -4)), ((34, -12), (40, -9), (38, -6), (44, -3)), ((52, -17), (55, -14), (52, -12))): f.stroke(S_(*V), STONE[1], .5)
    f.slab(S_((-22, -12.4), (-22, -2.6), (18, -2.6), (18, -12.4)), BRASS, .5, .2, .3); tw = sum(len(FONT[c][0]) + 1 for c in p['word'].replace('É', 'E')) - 1; x0 = int(CX) - 2 - tw // 2; y0 = int(GROUND) - 9; q = (Y > GROUND - 11.4) & (Y < GROUND - 3) & (X > CX - 21) & (X < CX + 17); f.flat(q, RUB[0])
    for c in p['word']:
        z = FONT['E' if c == 'É' else c]
        for r_, row in enumerate(z):
            for c_, v in enumerate(row):
                if v == '#': f.rgb[y0 + r_, x0 + c_] = BRASS[3]
        if c == 'É': f.rgb[y0 - 2, x0 + 1] = f.rgb[y0 - 2, x0 + 2] = BRASS[3]
        x0 += len(z[0]) + 1
    # what she sits on: a cabinet of punched cards, one drawer left open
    f.slab(L_((4, -54), (4, -20), (58, -20), (58, -54)), WOOD, .62, .35, .1); f.slab(L_((1, -57), (1, -53), (61, -53), (61, -57)), WOOD, .9, .3)
    for a in range(3):
        for b in range(3):
            x, y = 7 + a * 17, -51 + b * 10.4
            if (a, b) != (2, 1): f.slab(L_((x, y), (x, y + 8.4), (x + 15, y + 8.4), (x + 15, y)), WOOD, .72 - .1 * a, .2, .2); f.slab(L_((x + 4, y + 2), (x + 4, y + 5), (x + 11, y + 5), (x + 11, y + 2)), BRASS, .7, .2); f.flat((np.abs(X - CX - x - 7.5) < 2.4) & (np.abs(Y - GROUND - y - 3.5) < .8), CREAM[3])
    # cables of the nape: they go down to the cabinet
    N0 = U((20, -113), (28, -112), (34, -106))
    for q, (x, y, s) in zip(N0, ((66, -40, 0), (69, -36, 1), (64, -46, 2))): w = 2 * math.sin(tau * (t - .2 - .1 * s)); f.limb([q, (q[0] + 20 + s * 2 + w, q[1] - 4 + s * 3), (CX + x + 6 - s * 2 + w * .7, GROUND + y - 34 + s * 4), G((x - 6, y))], (2.4, 2.6, 2.6, 2.2), (RUB, CREAM, MINT)[s], .06, lambda q, d: .16 * (np.sin(q * 80) > .2), n=60)
    x, y = 41, -40.6; f.flat(poly(L_((x, y), (x, y + 8.4), (x + 15, y + 8.4), (x + 15, y))), WOOD[0])
    for k in range(4): f.slab(L_((x + 3 + k * 3.4, y - 5 - (k * 3) % 4), (x + 3 + k * 3.4, y + 3), (x + 9 + k * 3.4, y + 4), (x + 9 + k * 3.4, y - 4 - (k * 3) % 4)), CREAM, .9 - .08 * k)
    f.slab(L_((x + 3, y + 2), (x + 3, y + 11), (x + 19, y + 11), (x + 19, y + 2)), WOOD, .8, .2, .2); f.slab(L_((x + 7, y + 4), (x + 7, y + 7), (x + 15, y + 7), (x + 15, y + 4)), BRASS, .7)
    # legs
    def leg(kn, ft, off, lo):
        h, k, a = G((hx_ + off, hy_ + 2)), G(kn), G((ft[0], ft[1] - 5)); f.limb([h, k], (12, 9.6), MINT, lo, n=26); q0, q1 = curve([h, k], .55), curve([h, k], .68); f.limb([q0, q1], (10.8, 10.4), CREAM, lo, n=8); f.stroke([(h[0] - 4, h[1] - 4), (q0[0] + 3, q0[1] - 3)], MINT[2] if lo > -.1 else MINT[0], .6); q = curve([h, k], .42); f.orb(q[0], q[1] - 6, 1.2, 1.2, MINT, .2, line=MINT[1]); f.orb(q[0] + 1, q[1] + 5, 1.2, 1.2, MINT, .1, line=MINT[1])
        f.limb([k, ((k[0] + a[0]) / 2 + 1, (k[1] + a[1]) / 2), a], (6, 5, 4.6), RUB, lo + .1, lambda q, d: .3 * (np.sin(q * 44) > 0), n=24); q = [(k[0] * (1 - u) + a[0] * u, k[1] * (1 - u) + a[1] * u) for u in (.22, .86)]; f.limb(q, (7.6, 6.4), MINT, lo + .02, n=18); f.stroke([(q[0][0] - 2, q[0][1]), (q[1][0] - 1.6, q[1][1])], MINT[5] if lo > -.05 else MINT[3], .7)
        f.orb(k[0], k[1], 8., 7.6, CREAM, lo + .03); f.orb(k[0], k[1], 3.2, 3., STEEL, lo); f.flat((np.abs(X - k[0]) < 2.4) & (np.abs(Y - k[1]) < .6), STEEL[0])
        x, y = G(ft); f.form([(x - 17, y + .5, 1), (x - 17, y - 4), (x - 10, y - 8), (x - 2, y - 10.4), (x + 7, y - 10), (x + 10, y - 5), (x + 10, y + .5, 1)], MINT, 5, lo + .06); f.slab([(x - 17.6, y - 2.4), (x - 17.6, y + .5), (x + 10.6, y + .5), (x + 10.6, y - 2.4)], RUB, .6); f.stroke([(x - 10, y - 7.4), (x - 8, y - 2.6)], MINT[1], .7)
    leg(p['k2'], p['f2'], -6, -.20)
    def hand(w, a, pt, lo, near=True):                             # a square fist of plates; pt: the index comes out
        c, s = math.cos(a), math.sin(a); K = lambda *L: [(w[0] + u * c - v * s, w[1] + u * s + v * c) + tuple(z) for u, v, *z in L]
        f.form(K((-3, -7), (1, -9), (9, -9), (13, -6), (13.6, 5), (10, 9), (0, 8), (-4, 5)), CREAM, 4, lo)
        for k in range(3): f.stroke(K((8.6 - k * .1, -4.6 + k * 4.4), (14, -4.8 + k * 4.4)), CREAM[1], .8)
        f.stroke(K((8, -8), (8, 8)), CREAM[1], .7); f.form(K((0, 3), (7, 2), (10, 5), (7, 10), (0, 9)), CREAM, 3, lo + .06)
        for k in range(4): q = K((10.8, -6.6 + k * 4.4))[0]; f.orb(q[0], q[1], 1.3, 1.3, BRASS, .1)
        if pt > .1: f.limb(K((9, -6), (13 + 8 * pt, -6.6), (15 + 13 * pt, -6.4)), (3.2, 2.8, 2.), CREAM, lo + .08, n=18); f.stroke(K((12 + 4 * pt, -9), (12 + 4 * pt, -4)), CREAM[1], .6)
        return K
    # the far arm rests along the thigh, and its finger taps
    def far():
        s0, e, w = U((-6, -98))[0], G(p['fe']), G(p['fw']); f.limb([s0, e, w], (7, 6.6, 5.6), MINT, -.2, n=30); q0, q1 = curve([s0, e, w], .48), curve([s0, e, w], .60); f.limb([q0, q1], (6.4, 6.2), RUB, 0, lambda q, d: .3 * (np.sin(q * 20) > 0), n=12)
        f.form([(w[0] + 5, w[1] - 6), (w[0] - 5, w[1] - 6.4), (w[0] - 9, w[1] - 1), (w[0] - 6, w[1] + 5), (w[0] + 4, w[1] + 5)], CREAM, 3, -.16)
        for k in range(3): z = p['tap'] * 5 if k == 0 else 0; f.limb([(w[0] - 7 + k * 3.4, w[1] + 1 + k), (w[0] - 11 + k * 3.4 - z * .5, w[1] + 5 - z), (w[0] - 11 + k * 3.6 - z * .3, w[1] + 12 - z * 1.7)], (2.4, 2.1, 1.5), CREAM, -.12 - .04 * k, n=16)
    # ribbons of tape: the half that passes behind
    def ribbon(front):
        c_ = p['cocoon']
        if c_ <= 0: return
        for k in range(4):
            u = min(1., max(0., c_ * 1.6 - k * .2)); y, rx, ry = -36 - k * 27, (70 + 8 * (k % 2)) * (.7 + .3 * u), 11
            if u <= 0: continue
            a0 = tau * (t * (1.4 if k % 2 else -1.4) + k * .3); n = 46; A = [math.pi * (j / (n - 1)) + (0 if front else math.pi) for j in range(n)]; P_ = [(CX - 6 + rx * math.cos(a), GROUND + y + ry * math.sin(a) + 9 * math.cos(a) * (1 if k % 2 else -1)) for a in A]; z = int(n * u)
            if z < 3: continue
            B = [(x, min(GROUND, y_ - 4.6)) for x, y_ in P_[:z]] + [(x, min(GROUND, y_ + 4.6)) for x, y_ in P_[:z][::-1]]; m = f.form(B, CREAM, 3, .10 if front else -.34, soft=False)
            for j in range(30):
                a = (a0 + j * tau / 30) % tau
                if (a < math.pi) != front or (a - (0 if front else math.pi)) / math.pi > u: continue
                x, y_ = CX - 6 + rx * math.cos(a), GROUND + y + ry * math.sin(a) + 9 * math.cos(a) * (1 if k % 2 else -1)
                for v in ((-2, 1) if j % 3 else (-2, 0, 2)): f.glow(np.where((np.abs(X - x) < 1.1) & (np.abs(Y - y_ - v) < .8) & m, .62 if front else .35, 0), EYE)
    ribbon(False)
    # the trunk: one bent cabinet, with the reels where the ribs would be
    m = f.form(U((-9, -104), (4, -116), (22, -118), (38, -110), (50, -92), (53, -72), (46, -56), (24, -49), (0, -51), (-10, -62), (-14, -84)), MINT, 15, .04)
    f.stroke(U((9, -116), (13, -86), (10, -51)), MINT[0], .9, m); f.stroke([(x + 1.5, y) for x, y in U((9, -116), (13, -86), (10, -51))], MINT[4], .6, m); f.stroke(U((-13, -70), (12, -66), (52, -66)), MINT[1], .8, m)
    d = f.form(U((17, -112), (33, -106), (45, -92), (48, -74), (43, -60), (28, -55), (17, -57)), CREAM, 4, -.02); f.stroke(U((18, -110), (32, -104), (43, -91), (46, -74), (41, -61)), CREAM[4], .6, d)
    for (x, y), r_, k in (((27, -93), 12., 1), ((33, -68), 9.6, 1.25)):
        q = U((x, y))[0]; an = tau * p['reel'] * k; f.orb(q[0], q[1], r_, r_, STEEL, -.02); dd, aa = np.hypot(X - q[0], Y - q[1]), np.arctan2(Y - q[1], X - q[0]) - an; tape = r_ * (.80 if k == 1 else .66); f.flat((dd < tape) & (dd > r_ * .32), RUB[1]); f.flat((dd < tape) & (dd > r_ * .32) & (np.cos(dd * 3.1) > .6), RUB[2])
        f.flat((dd < r_ * .93) & (dd > r_ * .40) & (np.cos(aa * 3) > .72), STEEL[2]); f.flat((dd < r_ * .34), CREAM[2]); f.flat((dd < r_ * .16), RUB[0]); f.flat((np.abs(dd - r_ + .8) < .6) & (np.cos(np.arctan2(Y - q[1], X - q[0]) + 2.2) > .5), STEEL[4])
    a, b = U((16, -86))[0], U((24, -66))[0]; f.stroke([a, U((15, -74))[0], b], RUB[1], .7)
    f.form(U((-9, -89, 1), (13, -89, 1), (12, -71, 1), (-8, -71, 1)), RUB, 2, -.1)
    for k in range(15):                                            # the lamps: they count
        q = U((-5.4 + (k % 5) * 3.7, -86 + (k // 5) * 4.4))[0]; lit = ((k * 5 + p['lamps'] * 7) % 11 < 5) and k / 15 < on * 1.01; g = np.hypot(X - q[0], Y - q[1]) < 1.4; f.flat(g, RUB[2]); f.glow(np.where(g, .75 if lit else 0, 0), EYE if k % 4 == 3 else LAMP)
    for a, b in ((-3, -110), (4, -113), (-8, -56), (48, -62), (50, -84), (15, -114)): q = U((a, b))[0]; f.orb(q[0], q[1], 1.3, 1.3, MINT, .2, line=MINT[0])
    leg(p['k1'], p['f1'], 4, .03)
    if p['loose'] > 0:                                             # the thread of what she was thinking
        o = p['loose']; q = U((27, -93))[0]; T = [q, (q[0] + 16, q[1] - 10 * (1 - o)), (q[0] + 22 + 8 * o, q[1] + 34 * o), (q[0] + 6, q[1] + 56 * o), (q[0] - 14, q[1] + 58 * o), (q[0] - 20, q[1] + 72 * o), (q[0] + 4, q[1] + 78 * o), (q[0] + 26, q[1] + 72 * o), (q[0] + 18 + 24 * o, q[1] + 84 * o), (q[0] + 26 + 30 * o, q[1] + 92 * o)]; f.limb([(x, min(GROUND - 1, y)) for x, y in T], (1.7, 1.7), RUB, .30, lambda q, d: .3 * np.sin(q * 60), n=150)
    # neck of bellows
    H0 = ub((-24, -114)); hd = about((0, 0), p['head'][2] + p['r'] * .5, (H0[0] + p['head'][0], H0[1] + p['head'][1]), 1.12); Q = lambda *L: [G(hd(q)) for q in L]; nk = U((0, -106))[0]; hc = Q((10, 8))[0]; sp = p['spring']
    f.limb([nk, ((nk[0] + hc[0]) / 2 + 2 * sp, (nk[1] + hc[1]) / 2 + 2), hc], (9 - 3 * sp, 7.6 - 3 * sp, 8 - 3 * sp), STEEL if sp > .3 else RUB, .06, lambda q, d: .42 * (np.sin(q * (26 + 10 * sp)) > 0) - .1, n=34)
    far()
    # the near arm: the elbow on the knee, the fist under the chin. The forearm comes out of itself when it is wanted
    def near():
        s0, e, w = U((8, -101))[0], G(p['e']), G(p['w']); L = math.hypot(w[0] - e[0], w[1] - e[1]) or 1; ux, uy = (w[0] - e[0]) / L, (w[1] - e[1]) / L; f.limb([s0, e], (8.4, 7.2), RUB, .1, lambda q, d: .26 * (np.sin(q * 34) > 0), n=26); q0, q1 = curve([s0, e], .12), curve([s0, e], .74); f.limb([q0, q1], (9.6, 8.4), MINT, .08, n=18); f.stroke([(q0[0] - 4, q0[1] - 2), (q1[0] - 4, q1[1] - 2)], MINT[5], .8); a, b = curve([s0, e], .56), curve([s0, e], .66); f.limb([a, b], (8.9, 8.7), CREAM, .06, n=6); f.stroke([(a[0] + 2, a[1] + 3), (b[0] + 2, b[1] + 3)], EYE[1], 1.5)
        cs = min(L - 2, 20.)
        if L > 28:
            for u0, u1, w_ in ((cs - 4, cs + (L - cs) * .40, 6.), (cs + (L - cs) * .36, cs + (L - cs) * .74, 4.9), (cs + (L - cs) * .70, L, 3.8)): f.limb([(e[0] + ux * u0, e[1] + uy * u0), (e[0] + ux * u1, e[1] + uy * u1)], (w_, w_), STEEL, .06, n=30); q = (e[0] + ux * u1, e[1] + uy * u1); f.limb([(q[0] - ux * 2, q[1] - uy * 2), q], (w_ + 1.4, w_ + 1.4), BRASS, .02, n=6)
        else: f.limb([(e[0] + ux * (cs - 3), e[1] + uy * (cs - 3)), (w[0], w[1])], (5.4, 5.4), RUB, .1, n=8)
        f.limb([(e[0] - ux, e[1] - uy), (e[0] + ux * cs, e[1] + uy * cs)], (9.4, 8.2), MINT, .10, n=20); a, b = (e[0] + ux * (cs - 3), e[1] + uy * (cs - 3)), (e[0] + ux * cs, e[1] + uy * cs); f.limb([a, b], (9., 8.8), CREAM, .06, n=8); f.stroke([(e[0] + ux * 3 - uy * -4, e[1] + uy * 3 + ux * -4), (e[0] + ux * (cs - 5) - uy * -3.6, e[1] + uy * (cs - 5) + ux * -3.6)], MINT[5], .8)
        f.orb(e[0], e[1], 7.6, 7.2, CREAM, .02); f.orb(e[0], e[1], 3., 2.8, STEEL, 0.); q = U((8, -101))[0]; f.orb(q[0], q[1], 11.4, 10.6, MINT, .10); f.orb(q[0], q[1], 5., 4.6, CREAM, .04); f.flat((np.abs(X - q[0]) < 3) & (np.abs(Y - q[1]) < .7), CREAM[0]); return hand(w, p['wa'], p['point'], .08)
    K = near()
    # the head. Paper first: every thought is typed
    cx_ = p['car']; pg = p['page']
    s_ = f.form(Q((cx_ - 14, -20, 1), (cx_ - 15, -33 - pg), (cx_ - 12, -38 - pg, 1), (cx_ + 4, -36.8 - pg), (cx_ + 15, -39 - pg, 1), (cx_ + 15, -20, 1)), CREAM, 3, .24)
    for k in range(5):
        y = -26 - k * 3.2; full = p['line'] if k == 0 else 1.
        if y < -36 - pg: break
        for a, b in ((-11, -6), (-4, 1), (3, 5), (7, 11)):
            b = min(b, -11 + 22 * full)
            if b > a: f.stroke(Q((cx_ + a, y), (cx_ + b, y)), CREAM[1] if k else CREAM[0], .55, s_)
    if p['bulb'] > 0: q = Q((cx_ + .5, -34 - pg))[0]; f.flat((np.abs(X - q[0]) < 1.5) & (np.abs(Y - q[1] + 1) < 5) & s_ | (np.hypot(X - q[0], Y - q[1] - 7) < 1.8) & s_, EYE[2])
    f.limb(Q((cx_ - 24, -21), (cx_ + 25, -21)), (5.2, 5.2), RUB, .12, n=30); f.stroke(Q((cx_ - 22, -23.4), (cx_ + 23, -23.4)), RUB[3], .7)
    for x in (-26, 27): f.limb(Q((cx_ + x - 1.6, -21), (cx_ + x + 1.6, -21)), (4.6, 4.6), CREAM, .06, n=6); f.limb(Q((cx_ + x + 3.4 * (1 if x > 0 else -1), -21), (cx_ + x + 4 * (1 if x > 0 else -1), -21)), (3., 3.), BRASS, .06, n=5)
    f.limb(Q((cx_ - 20, -23), (cx_ - 29, -28), (cx_ - 37, -28)), (1.6, 1.5, 2.2), STEEL, .16, n=24)
    j = p['jaw'] * 9
    if j > .6: f.flat(ring(Q((-21, 0), (18, 0), (16, 10 + j), (-26, 10 + j))), RUB[0]); f.glow(np.where(ring(Q((-12, 1), (14, 1), (12, 6 + j), (-16, 6 + j))), on * (.10 + .30 * noise(X * .2, Y * .2 - t * 6, 4)), 0), EYE); [f.limb(Q((-17 + k * 5, 2 + j * .2), (-20 + k * 4.7, 6 + j)), (1.2, 1.5), STEEL, .16, n=12) for k in range(8)]
    h = f.form(Q((-20, -17), (-12, -20), (14, -20), (22, -16), (26, -4), (25, 11), (18, 17), (6, 14), (2, 3), (-14, 2), (-24, 3), (-25, -8)), MINT, 8, .08)
    f.stroke(Q((-18, -16.4), (14, -17), (21, -13)), MINT[5], .6, h); f.form(Q((13, 0), (19, -3), (22, 3), (20, 10), (14, 11)), CREAM, 2, -.02); [f.stroke(Q((14.4, 2.4 + k * 2.6), (20, 1.4 + k * 2.6)), CREAM[0], .6) for k in range(3)]
    if True:                                                       # the bulb of ideas: it is seldom lit
        q0, q = Q((20, -15))[0], Q((23, -25))[0]; f.limb([q0, Q((22, -20))[0]], (2.8, 2.6), BRASS, 0, n=8); f.orb(q[0], q[1], 4.4, 4.8, STEEL, .1)
        if p['bulb'] > 0: dd = np.hypot(X - q[0], Y - q[1]); an = np.arctan2(Y - q[1], X - q[0]); f.glow(np.where(dd < 4.6, 1.2 - dd * .05, np.where((dd < 6 + 9 * p['bulb'] * (np.cos(an * 8) > .5)) & (dd > 6.4), .6, 0)) * p['bulb'] * ((dd < 4.8) | ~f.solid), ramp('8a5a1e', 'd0a03c', 'ffe48a', 'fffbe8', 'ffffff'))
    # keyboard: jaw and grin in one piece
    J = lambda *L: Q(*[(x, y + j) + tuple(z) for x, y, *z in L]); sm = p['smile']
    f.form(J((-25, 1), (-10, 3), (16, 1), (19, 6), (15, 17), (4, 21), (-24, 21.6), (-33, 18), (-34, 12)), MINT, 5, .10); f.form(J((-24, 3), (-10, 4.4), (14, 3), (15.6, 6), (12, 15), (-1, 16.4), (-26, 16.4), (-31, 13)), RUB, 3, -.05)
    n = 0
    for r_, (y, x0, x1, k) in enumerate(((6., -21, 11.6, 7), (10.4, -25, 9.4, 7), (14.6, -27, 6.6, 6))):
        for i in range(k):
            n += 1
            if n in p['keys']: continue
            u = i / (k - 1); q = J((x0 + (x1 - x0) * u, y - sm * 3.4 * (2 * u - 1) ** 2 + sm * 1.2))[0]; f.orb(q[0], q[1] + .5, 2.5, 2.3, CREAM, .16 - .05 * r_, line=RUB[0]); f.flat((np.abs(X - q[0]) < .6) & (np.abs(Y - q[1]) < .6 + (n % 2)), CREAM[0])
    f.limb(J((-21, 19), (-2, 18.8)), (1.7, 1.7), CREAM, .05, n=16)
    # eyes: two lenses with their shutters
    f.form(Q((-21, -14), (-8, -15), (14, -14.6), (17, -8), (15, -.6), (0, .6), (-20, 0), (-23, -7)), RUB, 3, -.08)
    for x, y, r_, e in ((-14.6, -6.8, 5.4, 0), (3.2, -7, 8.2, 1)):
        q = Q((x, y))[0]; r_ *= 1.12; dd = np.hypot(X - q[0], Y - q[1]); f.orb(q[0], q[1], r_, r_, STEEL, .04); f.flat(dd < r_ - 1.8, RUB[0]); z = r_ - 2.2; lx, ly = q[0] + p['look'][0] * z * .28, q[1] + p['look'][1] * z * .22; d2 = np.hypot(X - lx, Y - ly); g = dd < z
        f.glow(np.where(g, on * p['lens'] * (1.14 - .74 * dd / z) * (.62 if e == 0 else .8), 0), EYE); f.flat(g & (d2 < z * .52), EYE[0]); f.glow(np.where(g & (d2 < z * .30), on * p['lens'] * 1.05, 0), EYE); f.flat((np.hypot(X - q[0] + z * .4, Y - q[1] + z * .45) < z * .2) & g, STEEL[4])
        ld = min(1.1, p['lid'] + (.1 if e else 0)); th = q[1] - z + 2 * z * ld + (X - q[0]) * (.22 if e else -.16) * (1 if ld < .8 else 0); g2 = (dd < r_ - .6) & (Y < th); f.ink(g2, MINT, np.clip(.72 - (Y - q[1] + z) / z * .16, 0, .95)); f.flat(g2 & (Y > th - 1.1), MINT[0]); f.flat((dd < r_ - .6) & (np.abs(Y - q[1] + z * .45 - ld) < .6) & (Y < th - 1.4), MINT[2])
    ribbon(True)
    for x, y, r_ in p['bits']: f.orb(CX + x, min(GROUND - r_, GROUND + y), r_, r_ * .9, CREAM, .12)
    f.p = p; f.Q, f.K, f.U = Q, K, U; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); k = i // 3; c = 4.5 - k * 1.5 if i < 21 else (-3., 1.5, 4.5)[i - 21]; up = 7 <= i <= 15        # she types a line, the carriage comes back; half way she looks up, and it is at you
    return figure(t=t, r=.006 * b, head=(-.3 if up else 0., -.6 * b - (1.6 if up else 0), (-.035 if up else .01) + .008 * l2), lid={14: .6, 15: 1., 16: .6}.get(i, .06 if up else .24), look=(-2.2, .2) if up else (-.5, 1.7), lens=.98 if up else .86, smile=.9 if 9 <= i <= 14 else .5, car=c, line=min(1., (k + .4) / 6.4) if i < 21 else 1., reel=t / 3 * 2, lamps=i // 3, tap=1. if i % 6 in (1, 2) and i < 20 else 0., w=(-40, -82 - .5 * b))
AT = steps(BASE, None, dict(r=.03, head=(1, -5, -.05), lid=.12, look=(-2.4, 0), e=(-19, -72), w=(-32, -80), wa=-2., smile=.1, reel=.08, lamps=1), dict(r=.10, head=(2, -6, -.05), lid=.34, look=(-2.4, .6), e=(4, -70), w=(-15, -84), wa=-2.8, smile=.5, reel=.2, lamps=3), dict(r=.20, head=(3, -4, .02), e=(40, -78), w=(20, -80), wa=3.1, lens=1.15, smile=1., reel=.45, lamps=4, hip=(2, -2)), dict(r=-.08, head=(-3, -1, .03), hip=(-3, -5), e=(-18, -88), w=(-86, -82), wa=3.05, jaw=.5, lid=.1, reel=.8, lamps=6),
    dict(r=-.22, head=(-4, -2, .08), hip=(-5, -7), e=(-32, -84), w=(-150, -64), wa=2.98, jaw=1., lens=1.25, lid=0., reel=1.1, lamps=8), dict(w=(-143, -65), r=-.20, jaw=.8, lamps=9), dict(r=-.12, head=(-2, -2, .04), hip=(-3, -4), e=(-24, -84), w=(-92, -76), wa=3., jaw=.2, lens=1., lid=.2, reel=1.25, lamps=10), dict(r=-.04, head=(0, -4, 0), hip=(-1, -1), e=(-18, -76), w=(-48, -82), wa=-2.6, jaw=0., look=(-2, .6), reel=1.3), dict(r=0., head=(0, -3, 0), hip=(0, 0), e=(-24, -70), w=(-40, -80), wa=-1.8, look=(-1, 1.4), lid=.24, smile=.6, lens=.9))
def star(f, x, y, R, k, seed=0, n=9): an = np.arctan2(Y - y, X - x); d = np.hypot(X - x, Y - y); g = R * (.45 + .55 * np.abs(np.cos(an * n / 2 + seed)) ** 3 * (.7 + .5 * noise(np.cos(an) * 2 + 7, np.sin(an) * 2 + seed, 3))); f.glow(np.where(d < g, k * (1.15 - .8 * d / g), 0), EYE)
def attack(i):
    if i == 0: return idle(0)
    f = figure(**{**AT[i], 't': i / 10})
    if i == 4: f.glow(sum(np.where((np.abs(Y - (GROUND - 88 + 6 * k)) < 1.) & (X < CX - 40 - k * 5) & (X > CX - 74 + 6 * k), .5, 0) for k in range(4)) * (~f.solid), EYE)
    if i in (5, 6): star(f, CX - 172, GROUND - 60, (34, 22)[i - 5], (1.2, .7)[i - 5], i); sparks(f, [(CX - 172 + math.cos(k * 2.1) * (22 + 12 * (i - 5)), GROUND - 60 + math.sin(k * 2.1) * (24 + 10 * (i - 5)), 1.3) for k in range(9)], EYE)
    return f
UPR = dict(hip=(-4., -12.), k1=(-28., -58.), k2=(-38., -56.))
HV = steps(BASE, None, dict(head=(0, -5, -.06), lid=0., look=(-.4, -1.6), lens=1.05, e=(-22, -70), w=(-34, -77), smile=.2, tap=0., page=1., line=1.), dict(r=.03, head=(2, -7, -.10), e=(8, -72), w=(-4, -92), wa=-1.6, point=.4, bulb=.4, page=2.5, look=(0, -2.4), lamps=2, reel=.2), dict(UPR, r=.05, head=(1, -6, -.08), e=(38, -106), w=(28, -132), wa=-1.62, point=1., bulb=1., jaw=.6, smile=1., page=4., lamps=4, reel=.5), dict(head=(1, -7, -.10), w=(28, -135), bulb=.9, lamps=6, reel=.7), dict(r=-.02, head=(0, -4, .0), e=(-10, -104), w=(-60, -104), wa=3.1, point=1., bulb=.7, look=(-2.6, .4), lid=.3, jaw=.2, lens=1.15, lamps=8, reel=1.), dict(r=.10, head=(3, -3, .0), e=(34, -84), w=(12, -74), wa=2.7, point=0., bulb=.4, lens=1.25, lid=.1, jaw=0., smile=1., lamps=9, reel=1.4), dict(r=.17, head=(4, -3, .06), e=(38, -82), w=(16, -72), lens=1.4, lid=0., jaw=.5, bulb=.2, lamps=10, reel=1.9),
    dict(r=-.08, hip=(-8, -10), head=(-4, -1, -.02), e=(26, -88), w=(10, -70), wa=2.4, lens=1.5, jaw=1., bulb=0., look=(-2, .6), lamps=11, reel=2.5), dict(r=-.05, head=(-2, -2, -.05), lamps=12, reel=3.), dict(r=-.04, head=(-1, -2, -.06), lens=1.3, lamps=13, reel=3.4), dict(r=0., hip=(-3, -6), head=(1, -3, -.08), lens=.7, jaw=.5, lid=.3, page=2., k1=(-30, -60), k2=(-40, -57), reel=3.6), dict(BASE, r=.03, head=(1, -4, -.04), e=(-10, -72), w=(-24, -80), wa=-1.9, lens=.35, lid=.66, smile=.7, reel=3.7), dict(r=.01, head=(0, -1, 0), e=(-24, -69), w=(-39, -81), wa=-1.78, lens=.75, lid=.35, reel=3.7))
def heavy(i):
    if i == 0: return idle(0)
    f = figure(**{**HV[i], 't': i / 14}); z = f.Q((3.2, -7))[0]
    if i in (3, 4): x, y = f.K((30, -6))[0]; sparks(f, [(x + math.cos(k * .785) * (6 + 3 * (i - 3)), y - 2 + math.sin(k * .785) * (6 + 3 * (i - 3)), 1.2) for k in range(8)], ramp('8a5a1e', 'd0a03c', 'ffe48a', 'fffbe8', 'ffffff'))
    if i in (6, 7): sparks(f, [(z[0] + math.cos(k * 2.4 + i) * R_, z[1] + math.sin(k * 2.4 + i) * R_ * .8, 1.3) for k in range(16) for R_ in ((34 - (k * 5) % 18) / (i - 5) ** .5,)], EYE); star(f, z[0], z[1], (13, 20)[i - 6], 1.2, i, 7)
    if 8 <= i <= 11:
        k = i - 8; e = (CX - 188, GROUND - 46); w = (9.5, 12, 8, 1.6)[k]; dx, dy = e[0] - z[0], e[1] - z[1]; L = math.hypot(dx, dy); u = ((X - z[0]) * dx + (Y - z[1]) * dy) / L; v = np.abs((X - z[0]) * dy - (Y - z[1]) * dx) / L; wd = w * (.55 + .45 * np.clip(u / 40, 0, 1)) * (.86 + .3 * noise(u * .12 + i * 9, v * 0, 8)); g = (u > 0) & (u < L + 4)
        hot = np.where(g & (v < wd), 1.18 - .95 * (v / wd) ** 2, 0) * (1.1, 1.1, .95, .5)[k]; coil = g & (np.abs(v - (wd + 3) * np.abs(np.sin(u * .09 - i * 1.7))) < 1.2) & (v > wd); f.glow(np.where(coil, .42 if k < 3 else 0, hot), EYE)
        if k < 3: b = blast(e[0], e[1] + 4, (32, 38, 28)[k], (1.25, 1.1, .7)[k], i, 1.1); f.glow(b * (~f.solid), EYE); star(f, z[0], z[1], (22, 18, 13)[k], 1.2, i, 7)
        dust(f, e[0] + 2, GROUND, 9, (24, 30, 34, 34)[k], (.7, 1., 1., .7)[k], 4, None, .7)
        sparks(f, [(e[0] + math.cos(q * 2.4) * (20 + 7 * k), e[1] + math.sin(q * 2.4) * (24 + 8 * k), 1.3) for q in range(9)], EYE)
    if i in (12, 13): f.smoke([(z[0] - 3 + 4 * math.sin(j * 1.1 + i), z[1] - 10 - j * 8, 2.6 + j * 1.3 - (i - 12), 1.1) for j in range(4)], STEEL[:4], False, 6)
    return f
CT = steps(BASE, None, dict(head=(0, -4, -.04), lid=.5, look=(-1, 0), e=(-22, -70), w=(-34, -78), smile=.2, reel=.1), dict(r=.03, head=(1, -6, -.08), lid=.1, jaw=.9, e=(-6, -68), w=(-24, -72), wa=-2.4, cocoon=.12, reel=.4, lamps=2, lens=1.), dict(cocoon=.32, jaw=1., reel=.9, lamps=5, head=(1, -5, -.05)), dict(r=.0, cocoon=.58, jaw=.7, reel=1.5, lamps=7, e=(-14, -66), w=(-34, -74), lens=1.15), dict(cocoon=.85, r=-.03, head=(-1, -2, .02), jaw=.2, lid=.3, look=(-2.4, .2), smile=1., reel=2.2, lamps=9, lens=1.25), dict(cocoon=1.05, reel=2.9, lamps=11), dict(cocoon=1.05, reel=3.5, lamps=12), dict(cocoon=.85, reel=4., lamps=13), dict(cocoon=.5, r=0., head=(0, -3, 0), smile=.8, reel=4.4, lens=1.), dict(cocoon=.2, head=(0, -2, 0), e=(-22, -69), w=(-37, -80), wa=-1.85, look=(-1, 1.2), lid=.25, reel=4.6, lens=.9), None)
def cast(i): return idle(0) if i in (0, 11) else figure(**{**CT[i], 't': i / 12})
HT = steps(BASE, dict(r=.12, head=(16, -14, .42), spring=1., jaw=1., lid=0., look=(1, -1.6), lens=1.2, e=(-12, -84), w=(-34, -102), wa=-2.2, keys=(3, 9, 16), smile=-.6, hip=(3, -3), fe=(-14, -80), fw=(-38, -78), tap=1.), dict(r=.17, head=(26, -17, .66), w=(-28, -108), look=(1.6, 1.), hip=(5, -4)), dict(r=.10, head=(6, -12, -.22), look=(-1.6, -1.), jaw=.6, w=(-34, -94), e=(-16, -78), hip=(2, -1), fe=BASE['fe'], fw=BASE['fw'], tap=0.), dict(r=.04, head=(-3, -5, .14), spring=.6, look=(1, 0), jaw=.3, lid=.4, w=(-32, -82), e=(-20, -72), hip=(0, 0), smile=-.3), dict(r=.02, head=(1, -4, -.06), spring=.1, look=(-2.4, 0), jaw=0., lid=.42, smile=0., w=(-36, -80), e=(-23, -70), wa=-1.9), dict(r=0., head=(0, -1, 0), spring=0., lid=.3, keys=(), look=(-1.4, 1), w=(-39, -81), e=(-25, -69), wa=-1.75, smile=.3), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 12, 'reel': -i * .15, 'lamps': i * 3, 'bits': [(-52 - k * 9 - i * (5 + 3 * k), -104 + k * 8 + i * i * 6 - i * 8, 2.6) for k in range(3)] if i < 5 else ()})
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(r=.06, head=(3, -9, -.12), spring=.3, look=(0, -1.8), lens=1.4, jaw=1., bulb=1., page=4., w=(-30, -96), e=(-14, -78), wa=-1.7, point=1., hip=(0, 0), fe=BASE['fe'], fw=BASE['fw'], tap=0., loose=.12), dict(r=.03, head=(1, -7, .05), look=(1.4, .6), lens=1., bulb=.3, off=.2, point=.6, w=(-30, -88), loose=.4), dict(r=0., head=(0, -4, -.03), look=(0, 1.8), lens=.8, bulb=0., off=.4, point=0., jaw=.5, lid=.3, w=(-34, -82), e=(-22, -70), loose=.7, spring=0.), dict(r=-.03, head=(-1, 0, .02), off=.6, lid=.55, jaw=.2, loose=.9, w=(-39, -80), e=(-25, -69), wa=-1.75), dict(r=-.05, head=(-2, 3, .03), off=.8, lid=.8, jaw=0., loose=1., smile=.2), dict(r=-.08, head=(-3, 9, -.12), off=1., lid=1., w=(-46, -66), wa=2.6, e=(-28, -70)), dict(r=-.12, head=(-14, 26, -.62), spring=1., w=(-50, -52), wa=1.9), dict(r=-.14, head=(-19, 41, -.95), jaw=.6), dict(head=(-17, 36, -.86), jaw=.4))
def death(i):
    k = min(i, 10); f = figure(**{**DT[k], 't': i / 12, 'reel': (0, -.15, .4, 1.1, 1.6, 1.9, 2.05, 2.1)[min(i, 7)], 'lamps': i * 3, 'word': 'PENSÉ' if i >= 8 else 'PIENSO', 'keys': (3, 9, 16) if i < 9 else (3, 5, 9, 12, 16, 19), 'bits': [(-52 - q * 9 - i * (5 + 3 * q), -104 + q * 8 + i * i * 6 - i * 8, 2.6) for q in range(3)] if i < 5 else [(-66 + q * 11, -20 - max(0, (10 - i)) * (14 + 5 * q), 2.6) for q in range(2)] if i >= 9 else ()})
    if i >= 8: z = f.U((0, -108))[0]; f.smoke([(z[0] + 5 * math.sin(j + i * .8), z[1] - 8 - j * 9, 3 + j * 1.5, 1.1) for j in range(4)], seed=4)
    if i == 9: dust(f, CX - 60, GROUND - 14, 6, 16, .7, 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 14), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, HEAVY_VOICE, LIGHT, BITS = 'automaton', 'sentinel_burst', EYE, MINT
