"""Coro de Percebes: four goose barnacles, one rock and a single song. They have been rehearsing it since the tide went out."""
import kit; CANVAS = (284, 160, 168, 138); kit.canvas(*CANVAS)
from kit import *
NECK = ramp('170c1c', '40203a', '6e3a48', '9c5e56', 'c98e72'); PLATE = ramp('34365a', '7078a0', 'aab4c8', 'dce2e2', 'fffcf0'); EDGE = ramp('4a0c1a', 'a02824', 'e2583a', 'ffa468'); THROAT = ramp('1a0616', '4e1030', '9a2648', 'e05a68'); PLUME = ramp('4a2408', 'b06a18', 'f0b83a', 'ffeea0'); STONE = ramp('10131c', '28303c', '46525c', '6e7c80', 'a0aca4'); WEED = ramp('0e2a2a', '1c5a4c', '3c9468', '8acc84'); BOW = ramp('0a0a18', '1e2240', '3e4a86'); EYE = ramp('5a2a08', 'd89020', 'fff0a0', 'ffffff'); SONG = ramp('5a2a10', 'c07a1c', 'ffc848', 'fff2b4', 'ffffff')
PALETTE = NECK + PLATE + EDGE + THROAT + PLUME + STONE + WEED + BOW
#  each voice: its neck (from the rock to the nape), where its beak points (0 is towards her, up is positive), how open it is, its eye (0 shut for pleasure), its brow. bass, tenor, alto and the little one
BASE = dict(x=0., y=0., tilt=0., bass=(((-10., -9.), (-13., -27.), (-23., -37.)), .22, .55, .7, .8), tenor=(((2., -14.), (10., -46.), (8., -64.), (-1., -74.)), .78, .9, 0., -.6), alto=(((24., -12.), (39., -32.), (46., -47.), (40., -57.)), .42, .6, .8, .2), little=(((14., -8.), (19., -18.), (19., -26.), (14., -30.)), .60, .8, .9, -.4), notes=(), t=0., crumbs=())
KIND = dict(bass=(1.12, (8.8, 7.2, 6.8), .06, .58), tenor=(.92, (6.4, 5., 4.6, 5.), -.02, .74), alto=(.90, (6.8, 5.4, 5., 5.4), 0., .66), little=(.62, (4.4, 3.4, 3.2, 3.4), .08, .55))
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); tc, ts = math.cos(p['tilt']), math.sin(p['tilt']); G = lambda q: (CX + p['x'] + q[0] * tc - (q[1] + 4) * ts, min(GROUND + .6, GROUND - p['y'] - 4 + q[0] * ts + (q[1] + 4) * tc)) + tuple(q[2:]); P = lambda *L: [G(q) for q in L]
    def voice(n):
        L, a, o, e, b = p[n]; s, w, lo, _ = KIND[n]; S = P(*L); k = len(S); f.limb(S, w, NECK, lo, lambda q, d: -.13 * (np.abs(((q * (9 if s > .7 else 6)) % 1) - .5) > .34) + .22 * (noise(X * .5, Y * .5, 7) - .5) * (d < .9), n=60)
        h = S[-1]; ang = math.pi + a + p['tilt']; c, sn = math.cos(ang), math.sin(ang); K = lambda *Z: [(h[0] + (q[0] * c + q[1] * sn) * s, min(GROUND + .6, h[1] + (q[0] * sn - q[1] * c) * s)) + tuple(q[2:]) for q in Z]; U, D = about((2, 0), .09 - .60 * o), about((2, 0), -.08 + .54 * o)         # the two halves of the beak turn on the nape
        # the bow tie: this is a serious choir
        z = curve(S, KIND[n][3]); z2 = curve(S, KIND[n][3] + .05); na = math.atan2(z2[1] - z[1], z2[0] - z[0]); B = lambda *Z: [(z[0] + (u * -math.sin(na) + v * math.cos(na)) * s, z[1] + (u * math.cos(na) + v * math.sin(na)) * s) for u, v, *_ in Z]
        # the throat and the feathers it fishes and sings with
        if o > .04:
            f.form(K(U((2, -3)), U((14, -3)), U((25, -1)), (16 - 3 * o, 0), D((23, 1)), D((13, 3)), D((2, 3)), (-2, 0)), THROAT, 5, -.14); f.form(K(D((2, 1)), D((9, -1 - 4 * o)), D((18, -1 - 3 * o)), D((21, 1)), D((13, 3))), THROAT, 3, .30)
            for j in range(5) if o > .18 else ():                                      # five plumes, that come out with the voice and curl
                q = (j - 2) / 2; wv = math.sin(tau * (p['t'] * 3 + j * .2)); L6 = K((14, q * 4 * o), (23 + 2 * o, q * 8 * o + .8 * wv), (30 + 5 * o - 4 * abs(q), q * (12 + 5 * o) + 1.6 * wv), (29 + 6 * o - 8 * abs(q), q * (19 + 6 * o) + (0 if j != 2 else -4) + 2.6 * wv)); f.limb(L6, (1.6 * s ** .5, 1.5, 1.2, .5), PLUME, .14 - .14 * (j % 2), n=34, line=THROAT[0])
                for g in (.45, .6, .74, .87): z0, z1 = curve(L6, g), curve(L6, g + .05); dx, dy = (z1[0] - z0[0]) * 1.3, (z1[1] - z0[1]) * 1.3; f.stroke([(z0[0], z0[1]), (z0[0] + dy + dx, z0[1] - dx + dy)], PLUME[2 - j % 2], .5, np.ones((H, W), bool), 8)
        def plates(Z, T, R, lo, sg):                               # half a shell: its growth lines, its seams and a red lip
            g = np.zeros((H, W))
            for k_, c_ in ((.42, .16), (.62, .14), (.80, .18)): g -= c_ * tube(K(*[T((26 + (q[0] - 26) * k_, -1 * sg + (q[1] + sg) * k_)) for q in Z[:6]]), (.8, .8, .7), 40)[0]
            m = f.form(K(*[T(q) for q in Z]), PLATE, R * s, lo, .10, add=g); return m
        D2 = [(-4, 2), (-6, 8), (0, 13.6), (11, 14.4), (21, 10.6), (27, 3.4, 1), (17, 1.8), (6, .8)]; m = plates(D2, D, 6, -.10, 1); f.stroke(K(D((8, 2.4)), D((10, 8)), D((7, 13.6))), EDGE[1], .8, m); f.stroke(K(*[D(q) for q in ((26.4, 3.4), (17, 2.4), (5, 1.6))]), EDGE[2], 1.2 * s ** .5)
        U2 = [(-4, 1), (-8, -7), (-4, -16), (6, -20), (17, -18), (26, -10.6), (30, -1.6, 1), (18, -1.4), (6, -.8)]; m = plates(U2, U, 8, .05, -1)
        f.stroke(K(U((1, -1)), U((1.4, -9)), U((-3, -15.4))), EDGE[1], .9, m); f.stroke(K(U((21, -2)), U((22, -9)), U((18, -17))), EDGE[1], .9, m); f.stroke(K(*[U(q) for q in ((29.4, -2), (18, -2), (4, -1.4))]), EDGE[2], 1.3 * s ** .5, m); f.stroke(K(*[U(q) for q in ((-6.4, -8), (-2.6, -15), (6, -18.8), (16, -17), (24.6, -10))]), PLATE[4], .7, m)
        for j, v in enumerate((-15, -9.6, -3.4, 3, 8.6, 13)): q = (-6.4 + .035 * (v + 1) ** 2, v); f.form(K((q[0] - 4.6, q[1] * 1.08, 1), (q[0] + .6, q[1] - 3.2), (q[0] + 3.4, q[1]), (q[0] + .6, q[1] + 3.2)), PLATE, 2, .02 + .06 * (j % 2), line=EDGE[0])           # the crown of little plates round the nape
        for u, k_, sg in ((14.4, .92, 1), (5.4, 1., -1)):
            q = K(U((u, -9.6)))[0]; r = 4.3 * max(.74, s) * k_
            if e > .12: f.flat(np.hypot(X - q[0], Y - q[1]) < r + .4, PLATE[0]); f.eye(q[0], q[1], r, r * .96, EYE, 1.1 * e, (.42 * b + .05) * sg, PLATE[0], look=(-1, 0)); f.flat((np.abs(X - q[0] + 1.1) < 1.05) & (np.abs(Y - q[1] - .2) < 2. * min(1, e)), PLATE[0])
            else: f.stroke(K(U((u - 3., -8)), U((u, -11)), U((u + 3., -8.2))), PLATE[0], .8)
            f.stroke(K(U((u - 3.4, -15.6 - 1.1 * b * sg)), U((u + 3.4, -15.6 + 1.1 * b * sg))), THROAT[0], .8 * s ** .3)
        f.form(B((0, 0), (-6, -4.4, 1), (-6.6, 0), (-6, 4.4, 1)) if s > .7 else B((0, 0), (-6.6, -4.6), (-6.6, 4.6)), BOW, 2, .2, soft=False); f.form(B((0, 0), (6, -4.4, 1), (6.6, 0), (6, 4.4, 1)) if s > .7 else B((0, 0), (6.6, -4.6), (6.6, 4.6)), BOW, 2, .1, soft=False); q = B((0, 0))[0]; f.orb(q[0], q[1], 1.9 * s ** .5, 1.9 * s ** .5, EDGE, .1)
    voice('tenor'); voice('alto')
    # the rock they were born on, and will not leave
    f.form(P((-37, .5), (-41, -7), (-31, -13), (-25, -19), (-10, -17), (-2, -22), (12, -20), (22, -16), (33, -18), (42, -10), (47, -3), (46, .5)), STONE, 9, -.02, .34)
    for L in (((-26, -17), (-20, -10), (-23, -3)), ((-2, -20), (3, -13), (0, -5), (5, 0)), ((27, -16), (30, -9), (26, -2))): f.stroke(P(*L), STONE[0], .9); f.stroke([(x + 1.2, y) for x, y in P(*L)], STONE[3], .5)
    voice('bass'); voice('little')
    m = f.form(P((-37, .5), (-34, -5), (-25, -8.4), (-14, -7), (-6, -9.4), (4, -7), (13, -8.6), (24, -6), (30, -1.6), (31, .5)), STONE, 5, .06, .3); f.stroke(P((-20, -7), (-18, -3), (-20, 0)), STONE[0], .8, m); f.stroke(P((2, -7), (5, -3), (3, 0)), STONE[0], .8, m)
    for x, y, r in ((-33, -7, 3.6), (-28, -4, 2.6), (37, -8, 3.2), (32, -3.6, 2.4), (-14, -4, 2.6), (41, -4, 2.2)): q = G((x, y)); f.form([(q[0] - r, q[1] + r * .7), (q[0] - r * .5, q[1] - r), (q[0] + r * .5, q[1] - r), (q[0] + r, q[1] + r * .7)], PLATE, 2, .0, soft=False); f.flat((np.abs(X - q[0]) < r * .42) & (np.abs(Y - q[1] + r * .8) < .9), PLATE[0])                  # those who do not know how to sing yet
    for x, y, n, h in ((-39, -5, 4, 8), (8, -3, 3, 6), (42, -4, 3, 7)):
        for j in range(n): o = 1.6 * math.sin(tau * (p['t'] + j * .2 + x)); f.limb(P((x + j * 2.2 - 3, 0), (x + j * 2.2 - 3 + o * .4, -h * .5), (x + j * 2.6 - 4 + o, -h - (j % 2) * 3)), (1.4, 1.5, .5), WEED, .05 + .1 * (j % 2), n=18, line=WEED[0])
    for x, y, r in p['crumbs']: f.orb(CX + x, min(GROUND - r * .7, GROUND + y), r, r * .85, STONE, .15)
    for x, y, k, z in p['notes']:                                    # what is heard of them
        x, y = CX + x, GROUND + y; hot = np.where(np.hypot((X - x) / 2.5, (Y - y) / 1.9) < 1, 1., 0) + np.where((np.abs(X - x - 1.9) < .7) & (Y < y) & (Y > y - 8), .9, 0)
        if z: hot = hot + np.where(np.hypot((X - x - 6.4) / 2.5, (Y - y - .4) / 1.9) < 1, 1., 0) + np.where((np.abs(X - x - 8.2) < .7) & (Y < y) & (Y > y - 8), .9, 0) + np.where((X > x + 1.2) & (X < x + 9) & (np.abs(Y - y + 7.6) < 1.1), .9, 0)
        else: hot = hot + np.where((np.abs(X - x - 3.6) < 1.9) & (np.abs(Y - y + 7.4 - (X - x - 3) * .7) < 1.), .9, 0)
        f.glow(np.minimum(hot, 1) * k * (~f.solid), SONG)
    f.p = p; return f
def move(v, dx=0., dy=0., da=0., o=None, e=None, b=None):          # a voice that leans: the nape goes the whole way, the root does not move
    L, a, o0, e0, b0 = v; n = len(L) - 1; return (tuple((q[0] + dx * (k / n) ** 1.4, q[1] + dy * (k / n)) for k, q in enumerate(L)), a + da, o0 if o is None else o, e0 if e is None else e, b0 if b is None else b)
def idle(i):
    t, b, l, l2, l3 = sway(i); B = BASE; A = lambda k: .5 + .5 * math.sin(tau * (2 * t - k)); u = t; n = lambda s, x, y, z: (x - 16 * ((u + s) % 1) + 2 * math.sin(9 * ((u + s) % 1)), y - 26 * ((u + s) % 1), .95 * min(1, 5 * (1 - (u + s) % 1), 8 * ((u + s) % 1)), z)
    return figure(t=t, bass=move(B['bass'], .8 * l, -.7 * b, .04 * l2, .22 + .50 * A(0), e={5: .3, 6: .13, 7: .4}.get(i, .7)), tenor=move(B['tenor'], 2.4 * l2, -.9 * b, .07 * l3, .55 + .5 * A(.25)), alto=move(B['alto'], 1.8 * l3, -.8 * b, .05 * l, .25 + .5 * A(.5), e={14: .3, 15: .13, 16: .4}.get(i, .8)), little=move(B['little'], 1. * l3, -.6 * b - 1.2 * A(.75), .06 * l2, .3 + .7 * A(.75), e={10: .3, 11: .13}.get(i, .9)), notes=(n(0, -38, -78, 1), n(.5, -62, -44, 0)))
def all_(bass=(), tenor=(), alto=(), little=(), **kw): return dict({n: move(BASE[n], *v) if not v or not isinstance(v[0], tuple) else v for n, v in (('bass', bass), ('tenor', tenor), ('alto', alto), ('little', little))}, **kw)
AT = steps(BASE, None, all_((5, 2, .12, .3, .7, .6), (6, 2, .10, .6, 0, 0), (4, 1, .10, .4, .8, .5), (3, 1, .10, .5, .9, .3), t=.1, notes=()), all_((11, 5, .34, .55, .5, .9), (15, 6, .30, .8, .3, .4), (10, 5, .34, .7, .5, .8), (6, 3, .36, .8, .6, .5), x=2, tilt=.05, t=.2), all_((15, 9, .50, .0, 1., 1.3), (24, 13, .42, .0, 1., 1.2), (14, 10, .54, .0, 1., 1.2), (8, 6, .56, .0, 1., 1.), x=5, tilt=.10, t=.3),
    all_((-4, -4, .10, .8, 1., 1.), (-14, 0, -.30, .9, 1., .8), (-12, 2, -.10, .8, 1., .8), (-4, -4, -.16, 1., 1., .6), x=-11, y=9, tilt=-.15, t=.4, crumbs=((-34, -4, 2.2), (38, -6, 2.6), (12, -3, 1.8))), all_((-15, 2, -.16, 1.35, .0, 1.), (-33, 9, -.58, 1.4, 1.1, 1.), (-31, 11, -.30, 1.35, 1.1, 1.), (-13, 1, -.44, 1.45, .0, .6), x=-22, y=0, tilt=-.08, t=.5, crumbs=((-78, -3, 2.4), (30, -10, 2.2), (-88, -10, 1.8))),
    all_((-17, 0, -.10, 1.2, .0, 1.), (-35, 5, -.50, 1.3, 1.1, 1.), (-33, 8, -.22, 1.2, 1.1, 1.), (-14, -1, -.36, 1.3, .0, .6), x=-22, tilt=-.05, t=.6, crumbs=((-84, -1, 2.4), (36, -1, 2.2))), all_((-6, 3, .0, .4, .5, .2), (-16, 9, -.20, .5, .3, 0), (-14, 9, -.12, .4, .5, 0), (-6, 3, -.10, .5, .5, 0), x=-13, y=3, tilt=.05, t=.7, crumbs=()), all_((0, 3, .06, .3, .7, .4), (-3, 5, .0, .4, 0, -.4), (-3, 4, 0., .3, .7, .2), (0, 2, 0., .4, .8, -.2), x=-5, y=0, tilt=.0, t=.8), all_((0, 1, .02, .3, .7, .7), (0, 1, .0, .5, 0, -.6), (0, 1, 0., .3, .8, .2), (0, 0, 0., .35, .9, -.4), x=-1, tilt=0., t=.9))
def waves(f, x, y, k, w=1.1):                                       # the chord: it opens as it goes, and one can almost see it
    for n in range(4): d = 14 + 15 * n + 9 * k; e = np.hypot(X - CX - x, (Y - GROUND - y) * .95); a = np.abs((np.arctan2(Y - GROUND - y, X - CX - x) % tau) - math.pi); z = 2.4 * np.sin(a * 11 + n + 4 * k); f.glow(np.where((np.abs(e - d - z) < 1.9 - .5 * k) & (a < w - .12 * n), (1. - .2 * n) * (1 - .42 * k), 0) * (~f.solid), SONG)
def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i])
    if i == 4: dust(f, CX + 6, GROUND - 1, 8, 36, .9, 3)
    if i in (5, 6): k = i - 5; waves(f, -68, -44, .9 * k); f.glow(blast(CX - 120, GROUND - 44, 15 - 2 * k, 1. - .5 * k, 5) * (~f.solid), SONG); dust(f, CX - 22, GROUND - 1 - k, 9, 44 + 5 * k, 1. - .4 * k, 2)
    return f
WALL = dict(bass=(((-10., -9.), (-13., -19.), (-18., -26.)), .30, 0., 0., 1.), tenor=(((2., -14.), (10., -27.), (11., -38.), (8., -46.)), .98, 0., 0., 1.), alto=(((24., -12.), (35., -21.), (38., -28.), (33., -34.)), .86, 0., 0., 1.), little=(((14., -8.), (17., -14.), (16., -18.), (12., -21.)), .52, 0., 0., 1.))
CT = steps(BASE, None, all_((1, 1, .06, .1, 1., 1.), (2, 2, -.10, .15, .9, .6), (0, 1, .06, .1, 1., .8), (0, 1, .1, .12, 1., .6), t=.1, notes=()), dict(bass=WALL['bass'], tenor=move(BASE['tenor'], 5, 12, .0, .1, .8, .9), alto=move(BASE['alto'], -2, 8, .1, .1, .9, .9), t=.2), dict(alto=WALL['alto'], tenor=move(BASE['tenor'], 9, 18, .1, .1, .6, 1.), little=move(BASE['little'], 0, 4, 0, .1, 1.1, -.6), t=.3), dict(WALL, tilt=.02, t=.4), dict(tilt=-.015, t=.5), dict(tilt=.0, t=.6), dict(t=.7), dict(little=move(WALL['little'], -1, -4, .06, .12, 1., -.6), t=.8),
    dict(little=BASE['little'], bass=move(BASE['bass'], 2, 5, 0., .1, .6, .6), alto=move(BASE['alto'], -2, 9, .1, .1, .6, .4), tenor=move(BASE['tenor'], 5, 14, .1, .1, .5, .2), t=.88), all_((0, 1, 0., .25, .7, .8), (1, 3, .02, .5, 0, -.6), (0, 2, .02, .3, .8, .2), (0, 0, 0., .5, .9, -.4), t=.95), None)
CLAC = {2: (-46, -40), 3: (12, -62), 4: (-6, -78)}
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    for j, (x, y) in CLAC.items():                                  # clac, clac, clac
        k = i - j
        if 0 <= k < 2: an = np.arctan2(Y - GROUND - y, X - CX - x); d = np.hypot(X - CX - x, Y - GROUND - y); f.glow(np.where((np.abs(np.sin(an * 4)) * d < 4.6 - 1.6 * k) & (d > 6 + 7 * k) & (d < 16 + 8 * k), 1. - .35 * k, 0) * (~f.solid), SONG)
    if 4 <= i <= 8:
        q = i - 4; d = np.hypot((X - CX - 4) / 1.1, Y - GROUND + 26); an = np.arctan2(Y - GROUND + 26, X - CX - 4); f.glow(np.where((np.abs(d - 50 - 3.4 * q) < 1.5) & (np.cos(an * 14) > -.2 + .2 * q) & (Y < GROUND - 3), .95 - .17 * q, 0) * (~f.solid), SONG)
        g = (X - CX) * .8 + (Y - GROUND + 34) * .6 + 44 - 24 * q; m = f.solid & (np.abs(g) < 1.8) & (Y < GROUND - 20); m &= (f.rgb.max(-1) > 130); f.flat(m, PLATE[4])
    return f
HT = steps(BASE, all_((12, -2, .50, 1., 0, -.6), (22, 4, .20, 1.1, 1.1, -.8), (13, 3, .40, 1., 0, -.6), (8, 0, .50, 1.2, 0, -.6), x=6, y=1, tilt=.12, t=.1, notes=(), crumbs=((-36, -14, 2.2), (-46, -24, 1.8))), all_((18, 0, .70, 1.1, 0, -.8), (31, 9, .10, 1.2, 1.1, -.9), (18, 7, .50, 1.1, 0, -.8), (11, 2, .70, 1.3, 0, -.8), x=12, y=2, tilt=.19, t=.2, crumbs=((-46, -20, 2.2), (-60, -26, 1.8))), all_((6, 1, .16, .5, .9, -.4), (14, 3, .05, .7, .9, -.6), (4, 3, .10, .5, .9, -.4), (3, 1, .10, .6, 1., -.6), x=9, y=0, tilt=.03, t=.35, crumbs=((-54, -1, 2.2), (-70, -4, 1.8))), all_((-3, 3, -.06, .1, 1., 1.3), (-5, 5, -.24, .12, 1., 1.2), (-4, 5, -.10, .1, 1., 1.3), (-2, 2, -.10, .1, 1., 1.), x=6, tilt=-.03, t=.5, crumbs=((-54, -1, 2.2), (-72, -1, 1.8))),
    all_((-1, 1, 0., .15, .9, 1.1), (-2, 2, -.1, .2, .8, .8), (-1, 2, 0., .15, .9, 1.), (0, 1, 0., .2, 1., .6), x=3, tilt=0., t=.7, crumbs=()), all_((0, 0, 0., .3, .8, .9), (0, 1, 0., .4, .4, 0), (0, 0, 0., .3, .8, .4), (0, 0, 0., .3, .9, -.2), x=1, t=.88), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
OUT = dict(bass=(((-10., -9.), (-22., -22.), (-37., -16.)), -.16, .35, 0., -.8), little=(((14., -8.), (17., -17.), (11., -19.), (3., -14.)), -.30, .4, 0., -.8), alto=(((24., -12.), (39., -27.), (52., -26.), (57., -15.)), -2.6, .4, 0., -.8), tenor=(((2., -14.), (13., -32.), (6., -40.), (-10., -32.)), -.40, .3, 0., -.8))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), all_((4, 0, .2, 1.1, 1.1, -.8), (8, 2, .1, 1.2, 1.1, -.8), (4, 1, .1, 1., 1.1, -.8), (3, 0, .1, 1.2, 1.1, -.8), x=9, y=0, tilt=.04, t=.3, crumbs=()), dict(bass=(((-10., -9.), (-19., -26.), (-34., -27.)), .02, .7, .3, -.8), tenor=move(BASE['tenor'], 2, 0, -.1, 1., 1., -.8), x=8, tilt=0., t=.42), dict(bass=OUT['bass'], alto=move(BASE['alto'], 6, 4, .3, .8, .5, -.8), little=move(BASE['little'], -2, 5, -.3, .6, .4, -.8), t=.54), dict(alto=(((24., -12.), (40., -30.), (52., -38.), (56., -32.)), -2.2, .6, .13, -.8), little=OUT['little'], tenor=move(BASE['tenor'], 0, -2, .1, .8, 1., -.6), t=.62), dict(alto=OUT['alto'], tenor=move(BASE['tenor'], -5, -8, .16, 1.35, 0, -.9), t=.72, notes=((-46, -98, .95, 0),)), dict(tenor=move(BASE['tenor'], -7, -9, .22, 1.2, 0, -.9), t=.84, notes=((-54, -108, .8, 0), (-36, -112, .95, 1))),
    dict(tenor=(((2., -14.), (13., -40.), (8., -54.), (-6., -56.)), .10, .7, .3, -.8), t=.92, notes=((-56, -114, .4, 0),)), dict(tenor=OUT['tenor'], t=.97, notes=()), dict(tenor=(((2., -14.), (13., -31.), (6., -38.), (-10., -29.)), -.44, .2, 0., -.8), t=1.))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    for j, x, y in ((4, -46, -4), (5, 0, -8), (6, 66, -3), (9, -24, -14)):
        if 0 <= i - j < 2: dust(f, CX + 8 + x, GROUND + y, 5, 12 + 3 * (i - j), .9 - .35 * (i - j), j)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'siren', SONG, PLATE
