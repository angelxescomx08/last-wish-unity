"""Afilador Ambulante: he rides his own grindstone from door to door. He leaves everything as good as new, except the customer."""
import kit; CANVAS = (340, 190, 212, 166); kit.canvas(*CANVAS)
from kit import *
COAT = ramp('171b16', '38401f', '66702c', '9ba23e', 'd2cf6c'); STONE = ramp('1a1b2c', '3d4258', '6d758a', 'a3abb6', 'dadeda'); SKIN = ramp('331722', '7d3f38', 'c07c56', 'eab680', 'fde0b0'); STEEL = ramp('1b2136', '566580', 'a3b8c8', 'e8f4f4', 'ffffff'); WOOD = ramp('1d0f14', '4c2a20', '875030', 'c08850'); BERET = ramp('140a1c', '361a3c', '643260', '9a5a88'); RED = ramp('3e0814', '981628', 'e03c3a'); SHIRT = ramp('6e6070', 'c4b4ac', 'f8ecd8'); HAIR = ramp('2a2430', '6a6070', 'aaa0a4'); BOOT = ramp('120c14', '35242a', '664640')
PALETTE = COAT + STONE + SKIN + STEEL + WOOD + BERET + RED + SHIRT + HAIR + BOOT
#  v: the machine (forward, up, its turn on the big wheel); spin: how far the stone has turned; st: the stone, when it goes its own way; crank: where the pedals are
#  mv: where he is when the machine and he part company; hold: he still has the knife; stand: the trestle that keeps the stone off the floor
#  hip, sh, head: seat, shoulders and head (with its turn); h, el, ka: near hand, its elbow and where the blade points; h2, el2: the other hand; tail: skirts of the coat; load: knives in the basket; stuck: knives in the floor
BASE = dict(v=(0., 2.6, .05), spin=0., st=None, crank=.5, hip=(9., -49.), sh=(3., -69.), head=(-13., -80., 0.), h=(-19., -52.), el=(3., -48.), ka=2.55, h2=(-42., -45.), el2=(-24., -60.), tail=0., load=1., jaw=0., eye=.9, brow=0., tongue=0., hat=(0., 0., 0.), back=0, feet=None, spark=.8, hot=0., gleam=0., stuck=(), t=0., rattle=0., frame=1, mv=None, hold=1, stand=1.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); vx, vy, vr = p['v']; T = about((-20, -21), vr, (vx, -vy)); P = lambda *L: [(CX + q[0], min(GROUND + .5, GROUND + q[1])) + tuple(q[2:]) for q in (T(q) for q in L)]; G = lambda *L: [(CX + q[0], min(GROUND + .5, GROUND + q[1])) + tuple(q[2:]) for q in L]
    mx, my, mr = p['mv'] or p['v']; T2 = about((-20, -21), mr, (mx, -my)); M = lambda *L: [(CX + q[0], min(GROUND + .5, GROUND + q[1])) + tuple(q[2:]) for q in (T2(q) for q in L)]
    s0 = P((-20, -21.5))[0] if p['st'] is None else G(p['st'])[0]; tl = p['tail']; R_ = 21.
    def blade(o, a, L, w, kind=0, lo=0.):                         # each knife is another knife
        c, s = math.cos(a), math.sin(a); Q = lambda *Z: [(o[0] + u * c - v * s, o[1] + u * s + v * c) + tuple(z) for u, v, *z in Z]
        f.form(Q((-9, -1.6), (-10, 1.8), (0, 2.2), (0, -2)), WOOD if kind != 1 else RED, 2, .12 + lo); f.slab(Q((0, -2.6), (0, 2.8), (2, 2.8), (2, -2.6)), STEEL, .4)
        if kind == 1: f.form(Q((2, -3, 1), (L, -3.4, 1), (L, w - 2, 1), (2, w - 2, 1)), STEEL, 3, -.04 + lo); z = Q((L - 3.4, -.6))[0]; f.flat(np.hypot(X - z[0], Y - z[1]) < 1., STEEL[0])
        elif kind == 2:
            m = f.form(Q((2, -2, 1), (L, -1.4, 1), (L, .6, 1), (2, w * .7, 1)), STEEL, 2, -.10 + lo)
            for k in range(int(L / 4)): z = Q((4 + 4 * k, w * .7 - .16 * k))[0]; f.flat(np.hypot(X - z[0], Y - z[1]) < .8, STEEL[0])
        else: f.form(Q((2, -2, 1), (L * .7, -2.2), (L, 1.4, 1), (L * .72, w * .55), (2, w * .6, 1)), STEEL, 2, -.02 + lo); f.stroke(Q((3, -.6), (L * .8, -.4)), STEEL[1], .5)
        return Q
    # basket behind the saddle, full of other people's kitchens
    if p['frame']:
        rt = p['rattle']
        for k, (x, y, a, L, w, kd) in enumerate(((22, -36, -1.20, 27, 6, 2), (29, -37, -1.02, 30, 6, 0), (36, -36, -.74, 24, 10, 1), (41, -34, -.42, 24, 6, 0))[:int(round(4 * p['load']))]): blade(P((x, y - rt * (k % 2) * 2))[0], a + vr + .05 * rt * (1 if k % 2 else -1) + .04 * tl, L, w, kd, -.06)
        f.form(P((18, -40), (21, -24), (38, -23), (45, -38), (32, -40)), WOOD, 5, .02); m = ring(P((18, -40), (21, -24), (38, -23), (45, -38), (32, -40))); u, w_ = (X - s0[0]) * math.cos(vr) + (Y - s0[1]) * math.sin(vr), -(X - s0[0]) * math.sin(vr) + (Y - s0[1]) * math.cos(vr); g = m & ((np.floor(u / 3) + np.floor(w_ / 3)) % 2 == 0); f.ink(g, WOOD, relief(m, 5) + .24); f.limb(P((17, -40), (31, -38.4), (46, -39)), (1.8, 1.8, 1.8), WOOD, .2, n=30)
        # little wheel behind, and the bow of iron that joins it to the stone
        z = P((36, -8))[0]; f.orb(z[0], z[1], 8.2, 8.2, WOOD, .06); f.flat(np.hypot(X - z[0], Y - z[1]) < 5.6, BOOT[0]); [f.stroke([(z[0] + 6 * math.cos(a), z[1] + 6 * math.sin(a)), (z[0] - 6 * math.cos(a), z[1] - 6 * math.sin(a))], WOOD[3], .8) for a in (p['spin'] * 2.6 + j * tau / 6 for j in range(3))]; f.orb(z[0], z[1], 2., 2., STEEL, .1)
        f.limb(P((-18, -45), (-4, -48), (14, -42), (28, -26), (36, -9)), (2.6, 2.8, 2.8, 2.6, 2.), STONE, -.08, n=60); f.form(P((-1, -49), (6, -52), (17, -51), (20, -47), (10, -45), (2, -45.6)), WOOD, 3, .08)
    if p['stand'] > 0: k = p['stand']; a0 = P((-20, -21.5))[0]; [f.limb([(a0[0] + u * .2, a0[1]), (a0[0] + u * (.4 + .6 * k), min(GROUND, a0[1] + (24.) * k + 4 * (1 - k)))], (2.2, 2.6), WOOD, lo, n=24) for u, lo in ((23, -.12), (-20, .02))]
    ax = P((-20, -21.5))[0]; ca = p['crank']
    H_, SH = M(p['hip'])[0], M(p['sh'])[0]
    def leg(sg, lo):
        if p['feet']: x, y = G(p['feet'][0 if sg > 0 else 1])[0]; kx, ky = G(p['feet'][2 if sg > 0 else 3])[0]
        else: x, y = ax[0] + 9 * math.cos(ca) * sg, ax[1] + 9 * math.sin(ca) * sg; mx, my = (H_[0] + x) / 2, (H_[1] + y) / 2; d = math.hypot(x - H_[0], y - H_[1]) or 1; b = math.sqrt(max(4, 25 ** 2 - (d / 2) ** 2)); kx, ky = mx + (y - H_[1]) / d * b * -1, my + (x - H_[0]) / d * b; y -= 2
        a = math.atan2(y - ky, x - kx); f.limb([(H_[0], H_[1] + 1), ((H_[0] + kx) / 2, (H_[1] + ky) / 2 - 1), (kx, ky), ((kx + x) / 2, (ky + y) / 2), (x + 1, y - 3)], (7., 5.6, 4.6, 4.2, 3.4), COAT, lo - .10, n=60)
        if lo > -.1: f.slab([(kx - 3.4, ky - 1.4), (kx + 1.6, ky - 3.4), (kx + 3.4, ky + 1.6), (kx - 1.6, ky + 3)], COAT, .92, line=COAT[1])
        f.form([(x - 2.6, y - 6), (x + 4.4, y - 6), (x + 5, y + 2.6, 1), (x - 11, y + 2.6, 1), (x - 11.6, y - .4), (x - 5, y - 2.6)], BOOT, 3, lo + .1); f.stroke([(x - 10, y + 1.8), (x + 4, y + 1.8)], BOOT[0], .6)
    leg(-1, -.18)
    # the stone: thick, chipped, and thirsty at the edge
    f.orb(s0[0] + 5, s0[1], R_, R_, STONE, -.24); m = f.orb(s0[0], s0[1], R_, R_, STONE, .0, tex=.30, seed=2)[0]; d = np.hypot(X - s0[0], Y - s0[1]) / R_; an = np.arctan2(Y - s0[1], X - s0[0]) + p['spin']; f.ink(m, STONE, relief(m, 4) * .55 + .24 + .10 * np.sin(d * 24) + .26 * (noise(np.cos(an) * d * 7 + 20, np.sin(an) * d * 7 + 20, 5) - .5) - .10 * ((X - s0[0]) + (Y - s0[1])) / R_)
    f.ink(m & (noise(np.cos(an) * 3 + 9, np.sin(an) * 3 + 9, 7) > .56) & (d + .16 * noise(np.cos(an) * 9 + 30, np.sin(an) * 9 + 30, 3) > .98), RED[:2] + RED[1:2], .8)
    for k in range(6):
        a = k * tau / 6 - p['spin']; c, s = math.cos(a), math.sin(a); f.stroke([(s0[0] + R_ * .40 * c, s0[1] + R_ * .40 * s), (s0[0] + R_ * .62 * math.cos(a + .1), s0[1] + R_ * .62 * math.sin(a + .1)), (s0[0] + R_ * .74 * c, s0[1] + R_ * .74 * s)], STONE[1], .8)
        if k % 3 == 0: f.flat(np.hypot(X - s0[0] - R_ * .99 * c, Y - s0[1] - R_ * .99 * s) < 2., STONE[1])
    if p['hot'] > 0: f.glow(np.where(m & (d > 1.02 - .42 * p['hot']), p['hot'] * (.25 + .8 * np.clip((d - .55) / .45, 0, 1)) * (.7 + .5 * noise(an * 3 + 20, d * 4, 9)), 0), FIRE)
    if p['frame']: f.limb([P((-17, -46))[0], P((-15, -34))[0], ax], (2.2, 2.2, 2.4), STONE, -.02, n=30)
    if p['st'] is None or p['frame']: q = (ax[0] + 9 * math.cos(ca), ax[1] + 9 * math.sin(ca)); f.limb([ax, q], (1.9, 1.7), STONE, -.05, n=16); f.orb(ax[0], ax[1], 3.8, 3.8, STONE, .1); f.orb(q[0], q[1], 1.8, 1.8, WOOD, .2)
    # man: all elbows, folded over his work
    ux, uy = SH[0] - H_[0], SH[1] - H_[1]; n_ = math.hypot(ux, uy) or 1; ux, uy = ux / n_, uy / n_; k_ = n_ / 21.; B = lambda *L: [(H_[0] + ux * a * k_ + uy * b, H_[1] + uy * a * k_ - ux * b) + tuple(z) for a, b, *z in L]     # a: up the spine; b: towards us (+ the belly)
    f.form(B((6, -8), (-4, -10), (-14, -13 - tl), (-21, -17 - tl * 1.8, 1), (-19, -10 - tl * 1.4), (-24, -5 - tl * 1.4, 1), (-14, -1 - tl * .6), (-2, 5)), COAT, 6, -.08); f.stroke(B((-2, -6), (-12, -8 - tl * .8), (-19, -11 - tl * 1.5)), COAT[1], .8)
    def arm(S, E, D, lo, w=1.):
        q = (E[0] * .22 + D[0] * .78, E[1] * .22 + D[1] * .78); f.limb([S, ((S[0] + E[0]) / 2, (S[1] + E[1]) / 2), E, ((E[0] + q[0]) / 2, (E[1] + q[1]) / 2), q], (6. * w, 5. * w, 4.6 * w, 4.4 * w, 4.4 * w), COAT, lo, n=50); f.limb([q, D], (2.6, 2.5), SKIN, lo + .04, n=12); c, s = D[0] - E[0], D[1] - E[1]; l = math.hypot(c, s) or 1; c, s = c / l, s / l; f.form([(q[0] - s * 4.4 - c, q[1] + c * 4.4 - s), (q[0] - s * 3.8 + c * 2.6, q[1] + c * 3.8 + s * 2.6), (q[0] + s * 3.8 + c * 2.6, q[1] - c * 3.8 + s * 2.6), (q[0] + s * 4.4 - c, q[1] - c * 4.4 - s)], SHIRT, 2, .1)
        if lo > 0: f.form([(E[0] - 3.4, E[1] - 2.6), (E[0] + 2, E[1] - 3.6), (E[0] + 3.6, E[1] + 1.6), (E[0] - 1, E[1] + 3.4)], BERET, 2, .16); f.stroke([(S[0] - 2, S[1] + 4), ((S[0] + E[0]) / 2 - 1, (S[1] + E[1]) / 2 + 2)], COAT[1], .7)
        return c, s
    D1, D2 = M(p['h'])[0], M(p['h2'])[0]
    c, s = arm(B((17, 4))[0], M(p['el2'])[0], D2, -.14, .9)
    knife = lambda: blade((D1[0] + 5 * math.cos(p['ka'] + mr), D1[1] + 5 * math.sin(p['ka'] + mr)), p['ka'] + mr, 34, 13, 0, .04)
    def finger(): f.orb(D2[0], D2[1], 3.2, 3., SKIN, .02); [f.limb([(D2[0] - 1 + 2.4 * k, D2[1]), (D2[0] - 2.4 + 2.4 * k, D2[1] + 3.6)], (1.2, .9), SKIN, .14, n=10) for k in range(3)]
    def near():
        arm(B((18, -1))[0], M(p['el'])[0], D1, .08); p['hold'] and knife(); f.orb(D1[0], D1[1], 3.8, 3.6, SKIN, .1); a = p['ka'] + mr; [f.stroke([(D1[0] + (k - 1) * 2 * math.cos(a) - 2.6 * math.sin(a), D1[1] + (k - 1) * 2 * math.sin(a) + 2.6 * math.cos(a)), (D1[0] + (k - 1) * 2 * math.cos(a) + 1.4 * math.sin(a), D1[1] + (k - 1) * 2 * math.sin(a) - 1.4 * math.cos(a))], SKIN[1], .5) for k in (.4, 1.5)]; finger()
    if p['back']: near()
    f.form(B((-4, -8), (4, -11), (14, -13), (22, -10), (25, -3), (23, 4), (14, 7), (4, 8), (-4, 7)), COAT, 8, .05, .10, 2); f.form(B((22, 2), (12, 5.4), (1, 7.6), (-1, 4.6), (10, 1), (20, -2)), SHIRT, 3, .02)
    for a in (3, 9, 15): z = B((a, 5.4 - .2 * a))[0]; f.flat(np.hypot(X - z[0], Y - z[1]) < .9, RED[1])
    f.stroke(B((-2, 4), (9, .6), (19, -3)), COAT[1], .8); f.stroke(B((3, -9), (13, -10.4), (21, -7.6)), COAT[4], .6); z = B((5, -4))[0]; f.slab(B((8, -7), (8, -1), (2, -.6), (2, -7)), COAT, .72, line=COAT[1])
    leg(1, .06)
    # neckerchief
    f.form(B((24, -7), (28, -3), (28, 4), (24, 7), (20, 4), (20, -4)), RED, 3, .16); z = B((20, 5))[0]; f.form([z, (z[0] - 4 - tl * .4, z[1] + 5), (z[0] - 1, z[1] + 11 + .4 * tl, 1), (z[0] + 3, z[1] + 5)], RED, 2, .1)
    # head: an axe with a beret on
    hd = p['head']; o = M(hd[:2])[0]; r = hd[2] + mr; c, s = math.cos(r), math.sin(r); K = lambda *L: [(o[0] + q[0] * c - q[1] * s, min(GROUND + .5, o[1] + q[0] * s + q[1] * c)) + tuple(q[2:]) for q in L]; j = p['jaw']
    f.limb([B((22, 0))[0], K((6, 6))[0]], (5., 4.6), SKIN, -.16, n=16); f.form(K((3, -8), (12, -8), (14, 0), (11, 7), (6, 5)), HAIR, 3, .0)
    f.form(K((-6, 5), (-16, 10 + 2 * j), (-19, 15 + 4 * j), (-14, 18 + 4.4 * j), (-5, 15 + 3 * j), (5, 7)), SKIN, 5, -.02)
    h = f.form(K((-11, -9), (-13, -2), (-15, 6), (-12, 11), (-4, 11), (5, 7), (9, 0), (9, -9)), SKIN, 8, .06, .06)
    f.form(K((6, -3), (11, -6), (13.4, -1), (9, 4), (6, 3)), SKIN, 3, .04); z = K((9.4, -1))[0]; f.flat(np.hypot(X - z[0], Y - z[1]) < 1.2, SKIN[1])
    # smile: the only thing he sharpens for himself
    M_ = [(-16.6, 5.6), (-11, 7.4), (-4, 6.4), (3.4, 1.6)]; N_ = [(3, 4.4 + 1.6 * j), (-3.6, 10.6 + 3.4 * j), (-11, 13 + 4 * j), (-16.6, 11.4 + 3 * j)]; z = ring(K(*[(a, b) + ((1,) if k in (0, 3) else ()) for k, (a, b) in enumerate(M_)], *[(a, b) + ((1,) if k in (0, 3) else ()) for k, (a, b) in enumerate(N_)])); f.flat(grow(z) & f.solid, SKIN[0]); f.flat(z, RED[0])
    if p['tongue'] > 0: f.form(K((-7, 10 + 3 * j), (-13, 11 + 3 * j), (-19, 8 + 2 * j), (-20.4, 3), (-17, 5.4), (-11, 8)), RED, 2, .3)
    for k in range(7):
        a, b = curve(M_, (k + .2) / 7.), curve(M_, (k + 1.) / 7.); e = curve(N_[::-1], (k + .6) / 7.); f.slab(K(tuple(a), tuple(b), (a[0] * .30 + b[0] * .30 + e[0] * .4, (a[1] + b[1]) / 2 * .30 + e[1] * .70)), STEEL, .95 - .22 * (k % 2))
    for k in range(6): a, b = curve(N_[::-1], (k + .5) / 7.), curve(N_[::-1], (k + 1.3) / 7.); e = curve(M_, (k + .9) / 7.); f.slab(K(tuple(a), tuple(b), (e[0] * .5 + a[0] * .5, e[1] * .42 + a[1] * .58)), STEEL, .70)
    # eyes, sunk; and a nose that arrives before him
    for a, w in ((-10., 2.7), (-.6, 3.6)):
        z = K((a, -4.2))[0]; f.flat((np.hypot((X - z[0]) / (w + .9), (Y - z[1]) / 3.7) < 1) & h, SKIN[0]); sl = .34 if a < -5 else -.34
        f.eye(z[0], z[1], w, 3., FIRE[2:] + FIRE[-1:], p['eye'], sl * (1 + p['brow']) + r * .7, SKIN[0], look=(-1, .4), cut=h); p['eye'] > .3 and f.flat((np.hypot(X - z[0] + 1.2, Y - z[1] - .2) < 1.) & h, RED[0])
        b = p['brow']; f.stroke(K((a - w - 1.4, -8.4 - (1.4 * b if a < -5 else -1.6 * b)), (a, -9.2), (a + w + 1.6, -8.6 + (1.6 * b if a < -5 else -1.4 * b))), HAIR[2], 1.2)
    f.form(K((-6.4, -3), (-4.4, 1.6), (-6, 4.4), (-12, 5), (-19, 8), (-23.4, 7.4, 1), (-20.4, 3.6), (-14.6, .6), (-9, -1.8)), SKIN, 3, .14); f.stroke(K((-18, 7), (-12, 4)), SKIN[1], .6); f.stroke(K((-19.4, 3.8), (-14, 1.2)), SKIN[4], .6)
    # beret, as big as an umbrella
    ht = p['hat']; t_ = about((0, -9), ht[2] + .06, (ht[0] + .6, ht[1] - 2.4)); N = lambda *L: K(*[t_(q) for q in L]); f.form(N((-14, -8), (0, -6.4), (12, -8), (12, -12), (-13, -12)), BERET, 2, -.12); f.form(N((-15, -9.6), (-21, -11), (-22, -15), (-14, -20), (0, -22.4), (13, -21), (22, -15), (24, -9), (17, -7.4), (10, -10), (-2, -10.4)), BERET, 7, .06, .10, 3); f.limb(N((1, -21), (1.4, -24), (3, -26)), (1.3, 1.1, 1.), BERET, .1, n=14); f.stroke(N((-14, -13), (-2, -16), (12, -14.6)), BERET[3], .5)
    if not p['back']: near()
    # sparks where steel and stone meet
    if p['spark'] > 0:
        q = (s0[0] - R_ * .72, s0[1] - R_ * .74); k = p['spark']; t = p['t']; f.glow(np.where(np.hypot(X - q[0], Y - q[1]) < 3.4 * k + .6, 1.1 - .2 * np.hypot(X - q[0], Y - q[1]), 0), FIRE); L = []
        for j in range(int(9 + 8 * k)): u = (t * 5 + j * .37) % 1; a = 2.42 + .62 * math.sin(j * 5.3); d_ = (14 + 26 * k * (.5 + .5 * math.sin(j * 3.1) ** 2)) * u; L.append((q[0] + d_ * math.cos(a), min(GROUND - 1.5, q[1] + d_ * math.sin(a) + 15 * u * u), 1.25 * (1 - u) + .25))
        sparks(f, L)
    if p['gleam'] > 0: Q = (D1[0] + 37 * math.cos(p['ka'] + mr), D1[1] + 37 * math.sin(p['ka'] + mr)); dx, dy = np.abs(X - .5 - round(Q[0])), np.abs(Y - .5 - round(Q[1])); k = 9 * p['gleam']; f.glow(np.where((dx < .6) & (dy < k) | (dy < .6) & (dx < k) | (dx + dy < 2.4), 1 - .07 * (dx + dy), 0), STEEL)
    for x, y, a, kd in p['stuck']: z = G((x, y))[0]; blade(z, a, 26 if kd != 1 else 20, 9 if kd == 1 else 6, kd)
    f.p = p; f.stone = s0; f.tip = (D1[0] + 38 * math.cos(p['ka'] + mr), D1[1] + 38 * math.sin(p['ka'] + mr)); return f
def idle(i):
    t, b, l, l2, l3 = sway(i); k = {11: .3, 12: .8, 13: 1, 14: 1, 15: 1, 16: 1, 17: 1, 18: .8, 19: .35}.get(i, 0); m = lambda u, v: tuple(mix(u, v, k)); g = math.sin(tau * 3 * t) * (1 - k)      # he works, holds the edge up to the light, and approves
    return figure(t=t, spin=tau * t, crank=.5 - tau * t, v=(0, 2.6 + .3 * math.sin(tau * 2 * t), .05 + .006 * l), hip=(9, -49 - .5 * b), sh=(3 + .5 * l, -69 - 1. * b), head=m((-13 + .5 * l2, -80 - 1. * b + .3 * g, .03 * l2), (-12, -83 - .8 * b, .10)), h=m((-19 + 1.6 * g, -52 + .5 * g), (-29, -61)), el=m((3 + .8 * g, -48), (-7, -47)), ka=2.55 + .03 * g + (3.55 - 2.55 + .06 * l3) * k, h2=m((-42 + 1.6 * g, -45 + .7 * g), (-31, -49)), el2=m((-24, -60), (-22, -56)), tail=1. * l3 + .4 * g,
        eye={4: .5, 5: .1, 6: .55}.get(i, .9 + .15 * k), jaw=.35 * k + .06 * g, tongue=1. if i in (15, 16, 17) else 0., gleam={14: .7, 15: 1., 16: .5}.get(i, 0), spark=(.8 + .25 * g) * max(0, 1 - 2.2 * k), brow=-.4 * k, rattle=.25 * math.sin(tau * 4 * t), hat=(0, -.4 * abs(g), .02 * l3))
RUN = dict(stand=0., spark=0.)
AT = steps(BASE, None, dict(RUN, stand=.4, v=(4, 1, .03), spin=-.2, crank=.8, sh=(5, -70), head=(-10, -83, .08), h=(-24, -66), el=(-2, -56), ka=3.9, h2=(-30, -50), el2=(-18, -52), jaw=.2, brow=.4, tail=-1.), dict(v=(14, 0, 0.), spin=-.7, crank=1.3, stand=0., back=1, sh=(11, -69), head=(-3, -82, .14), h=(22, -88), el=(28, -70), ka=-.9, h2=(-28, -46), el2=(-10, -54), jaw=.4, brow=.8, tail=-2., hat=(0, 0, .05)), dict(v=(20, 17, .42), spin=-1.1, crank=1.7, sh=(14, -68), head=(-1, -80, -.06), h=(33, -80), el=(34, -62), ka=-.35, h2=(-24, -48), jaw=.7, brow=1., eye=1.1, tail=-3., rattle=1., hat=(1, 0, .08)),
    dict(v=(-32, 9, .10), spin=.6, crank=-.4, sh=(-3, -70), head=(-21, -78, -.06), h=(6, -103), el=(20, -86), ka=-1.7, h2=(-34, -44), el2=(-24, -54), jaw=1., eye=1.1, tail=5., hat=(3, -4, .16)), dict(v=(-60, 0, -.15), spin=2., crank=-1.8, back=0, sh=(-11, -67), head=(-30, -77, .10), h=(-60, -50), el=(-36, -55), ka=3.02, h2=(-4, -62), el2=(-8, -78), jaw=1.1, brow=1., tail=6., hat=(4, -5, .2), hot=.5), dict(v=(-66, 0, -.08), spin=2.4, crank=-2.2, sh=(-10, -66), head=(-29, -72, .06), h=(-46, -33), el=(-30, -50), ka=2.0, h2=(4, -66), el2=(4, -82), jaw=.8, tail=1., hat=(1, 0, .04), hot=.3, tongue=1.),
    dict(v=(-48, 0, 0.), spin=1.5, crank=-1.3, sh=(-2, -69), head=(-19, -79, 0.), h=(-32, -46), el=(-12, -48), ka=2.6, h2=(-28, -48), el2=(-14, -56), jaw=.4, tail=-2., hat=(-1, 0, -.04), hot=0., brow=.3), dict(v=(-22, 0, 0.), spin=.6, crank=-.3, sh=(2, -70), head=(-14, -81, .04), h=(-24, -54), el=(0, -48), ka=2.8, h2=(-38, -47), tongue=0., jaw=.1, tail=-2., hat=(0, 0, 0.)), dict(v=(-3, 1.5, .03), spin=.1, crank=.4, stand=.7, sh=(3, -69), head=(-13, -80, .02), h=(-20, -54), el=(2, -48), ka=2.65, h2=(-41, -46), el2=(-24, -60), jaw=0., brow=0., tail=-.5))
def slash(f, *a, **k):                                             # the trail passes behind him: his face is never covered
    l, m = f.light.copy(), f.lit.copy(); sweep(f, *a, **k); f.light[f.solid] = l[f.solid]; f.lit[f.solid] = m[f.solid]
def attack(i):
    if i == 0: return idle(0)
    f = figure(**{**AT[i], 't': i / 10}); x, y = f.stone
    if i == 2: dust(f, x - 14, GROUND - 1, 4, 14, .7, 2)
    if i == 3: dust(f, CX + 58, GROUND - 1, 5, 16, .8, 2)
    if i == 4: slash(f, CX - 38, GROUND - 78, 74, 5.9, 3.9, 20, .9)
    if i == 5: [slash(f, CX - 72 + 3 * k, GROUND - 66 + 4 * k, 76 - 9 * k, 4.9, 2.55, 11 - 3 * k, 1. - .2 * k, STEEL if k != 1 else RED + STEEL[3:]) for k in range(3)]
    if i == 6: slash(f, CX - 74, GROUND - 58, 72, 3.7, 2.0, 9, .7)
    if i in (4, 5, 6): sparks(f, [(x + 12 + 9 * j + 5 * math.sin(j * 3 + i), GROUND - 2 - (j * 7 + i * 5) % 17, 1.2) for j in range(8)]); dust(f, x + 16, GROUND - 1, 7, 28, 1. - .2 * (i - 4), 2)
    return f
CT = steps(BASE, None, dict(spin=.35, crank=.1, head=(-15, -78, -.04), sh=(1, -68), spark=1.1, brow=.5, jaw=.1), dict(spin=.9, crank=-.6, hot=.35, spark=1.5, brow=.8, sh=(0, -67), head=(-17, -76, -.08), h=(-20, -51), h2=(-43, -44), rattle=.6, tail=1.), dict(spin=1.7, crank=-1.7, hot=.7, spark=2., jaw=.4, rattle=-1., tail=3., hat=(1, -1, .05)), dict(spin=2.7, crank=-3., hot=1., spark=2.4, jaw=.8, eye=1.15, rattle=1., tail=5., v=(1, 3.6, .05), hat=(2, -3, .10)), dict(spin=3.8, crank=-4.4, rattle=-1.2, tail=4.4, v=(-1, 2.6, .06), hat=(2, -2, .06)), dict(spin=4.9, crank=-5.8, rattle=1.2, tail=5.4, v=(1, 3.8, .04), hat=(2, -4, .12)), dict(spin=5.9, crank=-7.1, rattle=-1., tail=4.6, v=(0, 2.6, .05), hat=(2, -2, .08)),
    dict(spin=6.7, crank=-8.1, hot=.8, spark=0., rattle=.3, tail=2., h=(-29, -62), el=(-7, -48), ka=3.6, h2=(-31, -49), el2=(-22, -56), head=(-12, -84, .10), sh=(3, -70), brow=-.6, gleam=1.4, hat=(0, 0, 0.)), dict(spin=7.1, crank=-8.6, hot=.45, tongue=1., gleam=.7, tail=0.), dict(new=1, spin=7.4, crank=-8.9, hot=.15, spark=.3, h=(-22, -55), el=(0, -48), ka=2.8, h2=(-38, -46), head=(-13, -81, .03)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12}); x, y = f.stone
    if 3 <= i <= 8:                                                # a second wheel, all of sparks, around the first
        k = min(1, (i - 2) / 3.) if i < 8 else .55; d = np.hypot(X - x, Y - y); an = np.arctan2(Y - y, X - x) + CT[i]['spin'] * 1.3; r_ = 22 + 24 * k; w = noise(an * 4.4 + d * .10 + 40, d * .30 - i, 6)
        f.glow(np.where(~f.solid & (Y < GROUND) & (d > 23) & (d < r_ + 6 * w) & (w > .60 + .12 * (d - 22) / 24), 1.02 - .75 * (d - 22) / (r_ - 18), 0), FIRE); sparks(f, [(x + (r_ + 5 * ((j * 7) % 5)) * math.cos(j * .7 - i), min(GROUND - 2, y + (r_ + 5 * ((j * 7) % 5)) * math.sin(j * .7 - i)), 1.2) for j in range(9)])
    return f
HT = steps(BASE, dict(RUN, v=(12, 8, .34), stand=.6, spin=-.4, crank=.9, sh=(9, -69), head=(-3, -83, .30), h=(-38, -64), el=(-12, -58), ka=3.7, h2=(-20, -76), el2=(-8, -62), jaw=1., eye=.15, brow=-1., tail=-4., hat=(3, -9, .30), rattle=2.), dict(v=(20, 10, .44), spin=-.8, crank=1.3, head=(1, -83, .42), h=(-38, -72), el=(-12, -60), ka=4.1, h2=(-12, -84), el2=(-2, -66), hat=(6, -15, .5), rattle=-2., eye=.1), dict(v=(15, 0, -.05), spin=-.6, crank=1.1, stand=.2, sh=(4, -68), head=(-12, -78, -.06), h=(-26, -56), el=(-4, -50), ka=3.1, h2=(-34, -50), el2=(-18, -54), jaw=.3, eye=.6, tail=3., hat=(1, -6, .1), rattle=1.5), dict(v=(9, 0, .02), spin=-.4, crank=.9, hat=(0, 1, -.06), eye=.9, brow=1., jaw=.1, tail=-1., rattle=-.6, head=(-13, -79, .02)), dict(v=(4, 1, .04), spin=-.2, crank=.7, stand=.7, hat=(0, 0, 0.), h=(-22, -54), ka=2.8, h2=(-39, -47), el2=(-22, -58), rattle=.3, brow=.7, tail=.6), dict(new=1, v=(1, 2, .05), spin=-.05, crank=.55, spark=.4, brow=.3), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 7})
#  the stone leaves without him, and then everything he ever sharpened comes back
SIT = dict(mv=(0., 0., 0.), v=(12., -11., -.36), hip=(0., -8.), sh=(6., -28.), head=(-9., -40., .05), feet=((-32., -2.), (-26., -2.), (-15., -17.), (-10., -15.)), h=(-12., -5.), el=(6., -12.), h2=(20., -4.), el2=(18., -18.), hold=0, load=0.)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], stand=0.), dict(RUN, stand=0., v=(12, -6, -.24), st=(-34, -21), spin=.6, crank=.6, mv=(10, 0, -.14), sh=(0, -68), head=(-18, -76, -.05), h=(-36, -54), el=(-12, -50), ka=2.95, h2=(-30, -62), el2=(-22, -62), jaw=.7, eye=1.15, brow=-1.4, tail=1., hat=(0, -2, 0.), rattle=1.), dict(v=(12, -11, -.36), st=(-58, -21), spin=1.8, mv=(0, 14, .22), feet=((-34, -46), (-24, -36), (-20, -62), (-12, -52)), h=(-26, -88), el=(-8, -76), ka=4.4, h2=(8, -92), el2=(12, -76), hat=(2, -12, .2), jaw=1.1, load=.5, tail=3.),
    dict(SIT, st=(-80, -21), spin=2.9, h=(-18, -14), hat=(2, -22, .1), jaw=.6, eye=.15, tail=-1., stuck=((-46, -84, 1.7, 2), (48, -98, 1.45, 0), (-28, -126, 1.6, 1), (62, -76, 1.5, 0))), dict(st=(-94, -21), spin=3.6, eye=1.25, hat=(1, -14, .05), jaw=.8, head=(-8, -41, .02), h2=(17, -10), stuck=((-48, -25, 1.7, 2), (50, -26, 1.45, 0), (-22, -84, 1.6, 1), (64, -26, 1.62, 0))), dict(st=(-100, -21), spin=3.9, hat=(0, 0, 0.), eye=1.25, jaw=.2, head=(-9, -39, .06), stuck=((-48, -25, 1.7, 2), (50, -26, 1.45, 0), (-22, -19, 1.62, 1), (64, -26, 1.62, 0))), dict(st=(-101, -21), spin=3.95, eye=.5, jaw=0., head=(-7, -38, .22), sh=(8, -27), brow=-.6), dict(eye=0., sh=(15, -14), hip=(-2, -7), head=(16, -21, 1.), h=(0, -4), el=(12, -8), h2=(24, -3), el2=(22, -9), jaw=.3, tongue=0., hat=(1, 0, .1)), dict(sh=(16, -9), head=(26, -12, 1.42), hat=(2, -1, .1), h2=(22, -2), jaw=.1))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 17})
    if i == 5: dust(f, CX + 2, GROUND - 1, 9, 30, 1.1, 3)
    if i in (6, 7): sparks(f, [(CX - 44 + 24 * j + 3 * math.sin(j * 4 + i), GROUND - 3 - 5 * ((j + i) % 3), 1.2) for j in range(5)]); dust(f, CX, GROUND - 1, 8, 48, .6, 3)
    if i == 10: dust(f, CX + 26, GROUND - 1, 6, 22, .7, 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'executioner', FIRE, STONE
