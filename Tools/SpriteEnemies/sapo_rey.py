"""Sapo con Corona: he was a prince, he says. The kiss on his cheek proves that somebody tried."""
import kit; CANVAS = (304, 184, 188, 164); kit.canvas(*CANVAS)
from kit import *
HIDE = ramp('28141c', '5c3424', '9c642c', 'd09a44', 'f2d088'); BELLY = ramp('6a4038', 'b08860', 'e6cc92', 'fbf0c4'); WART = ramp('4a1c24', '8a3c30', 'c46a48'); ROBE = ramp('160c34', '33206c', '5c3aa8', '8f68d8'); FUR = ramp('4a4664', 'a29cb4', 'e2dee4', 'ffffff'); GOLD = ramp('5a2c10', 'b0701c', 'f0b030', 'ffe474', 'fffde0'); RUBY = ramp('3c0818', '9c1830', 'e84450', 'ffa09a'); PINK = ramp('5c1040', 'd8386c', 'ff80a0', 'ffd4dc', 'ffffff'); EYE = ramp('5a2a08', 'c87a14', 'ffc93c', 'fff6b8')
PALETTE = HIDE + BELLY + WART + ROBE + FUR + GOLD + RUBY
#  puff: how proud he is (0..1); crown: where the crown is from its place on his head and its turn, or, with loose=1, on the paper; kiss: 0 the usual face, 1 lips out; cape: how far its two edges fly up; legs: how the two thighs hang (x and y of each foot); cu: the cushion, 0 free 1 sat on; rod: the sceptre (hand, turn)
BASE = dict(x=0., y=7., lean=0., sq=1., wide=1., puff=0., head=(0., 0., 0.), eyes=.52, brow=0., jaw=0., kiss=0., crown=(0., 0., -.16), loose=0, cape=(0., 0.), f1=(-37., 0.), f2=(36., 0.), rod=(-40., -31., -.05), arm=(-6., -29.), cu=1., cux=0., hearts=())
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at0 = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], 80.); u = p['puff']; swell = lambda q: (-2 + (q[0] + 2) * (1 + .36 * u * math.exp(-((q[1] + 28) / 30.) ** 2)), q[1] - (9 * u * max(0, min(1, -q[1] / 44.)))) + tuple(q[2:]); at = lambda q: at0(swell(q)); P = lambda *L: [at(q) for q in L]; c0, c1 = p['cape']; free = np.ones((H, W), bool)
    # the cushion, that stays where it is when he jumps
    k = p['cu']; ux = CX + p['cux']; hh = 13 - 5 * k; w = 31 + 5 * k; G = GROUND
    f.form([(ux - w, G - 1, 1), (ux - w + 3, G - hh * .55), (ux - w, G - hh, 1), (ux - w * .5, G - hh - 1.5 + 1.5 * k), (ux, G - hh - 2 + 2 * k), (ux + w * .5, G - hh - 1.5 + 1.5 * k), (ux + w, G - hh, 1), (ux + w - 3, G - hh * .55), (ux + w, G - 1, 1), (ux + w * .5, G + .4), (ux - w * .5, G + .4)], RUBY, 5, -.10, .1); f.stroke([(ux - w + 3, G - hh * .5), (ux - w * .4, G - hh * .40), (ux + w * .4, G - hh * .40), (ux + w - 3, G - hh * .5)], GOLD[2], .7)
    for sx, sy in ((-1, -1), (1, -1), (-1, 0), (1, 0)): x, y = ux + sx * (w + 1), G - 2 + sy * (hh - 2.4); f.orb(x, y, 1.8, 1.7, GOLD, .1); f.stroke([(x, y + 1), (x + sx * 2.4, y + 3.4)], GOLD[2], .6, free, 8); f.stroke([(x, y + 1), (x + sx * 4, y + 1.6)], GOLD[1], .6, free, 8)
    # the robe, spread behind him, with its edge of ermine
    L1, R1 = (-40 - .3 * c0, -7 - c0), (45 + .2 * c1, -7 - c1); hem = [(L1[0] - 4, L1[1] + 2), (-28, -2 - .5 * c0), (-10, -3), (10, -3), (30, -2 - .5 * c1), (R1[0] + 5, R1[1] + 2)]
    f.form(P((-20, -56), (-37, -38 - .4 * c0), L1, *hem[1:5], R1, (40, -38 - .4 * c1), (20, -56)), ROBE, 10, .0, .06)
    for a, b in (((-26, -46), (-34, -10 - .9 * c0)), ((28, -46), (32, -9 - .7 * c1)), ((31, -42), (40, -10 - .95 * c1))): f.stroke(P(a, ((a[0] + b[0]) / 2 + (2 if a[0] > 0 else -2), (a[1] + b[1]) / 2), b), ROBE[0], .9); f.stroke(P((a[0] + 1.8, a[1]), ((a[0] + b[0]) / 2 + (3.8 if a[0] > 0 else -.2), (a[1] + b[1]) / 2), (b[0] + 1.8, b[1])), ROBE[3], .55)
    for (a, b), sg in (((hem[0], hem[1]), 1), ((hem[5], hem[4]), -1)): f.limb(P(a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 1.4), b), (4.2, 4., 3.4), FUR, .04, n=24); [f.flat(np.hypot(X - q[0], (Y - q[1]) * .7) < 1.1, ROBE[0]) for q in (curve(P(a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 1.4), b), t) for t in (.2, .6, .95))]
    def leg(ft, sg, lo):                                          # a ham on each side, and the foot of somebody who has never walked far
        h = at((sg * 19, -14)); t = (CX + p['x'] + ft[0], min(G, G + ft[1])); kn = ((h[0] + t[0]) / 2 + sg * 7, min(h[1], t[1]) - 9 + .25 * abs(h[1] - t[1]))
        for a, b in ((-9, -.6), (-3, .4), (4, .4), (10, -.8)): f.limb([(t[0] - sg * 2, t[1] - 4), (t[0] + sg * 4 + a * .6, t[1] - 3.2), (t[0] + sg * 7 + a, t[1] - 1.6 + b)], (3., 2.4, 2.), HIDE, lo + .05, n=16)
        m = f.form([(h[0] - sg * 5, h[1] - 9), (kn[0] - sg * 5, kn[1] - 2), (kn[0] + sg * 5, kn[1] + 2), (t[0] + sg * 6, t[1] - 8), (t[0] + sg * 3, t[1] - 1.6), (t[0] - sg * 9, t[1] - 1.6), (h[0] - sg * 7, h[1] + 6)], HIDE, 9, lo + .05, .16); f.stroke([(h[0] - sg * 4, h[1] + 5), ((h[0] + t[0]) / 2, (h[1] + t[1]) / 2 + 2), (t[0] + sg * 1, t[1] - 5)], HIDE[1], .7, m)
        for a, b, z in ((.2, .1, 2.), (.75, .1, 1.7), (.45, .45, 1.5)): f.orb(h[0] + (kn[0] + sg * 3 - h[0]) * a, h[1] + (t[1] - h[1]) * b - 2, z, z * .85, WART, lo + .12, line=HIDE[1])
    leg(p['f2'], 1, -.02)
    # one single heap of toad, from the chin to the seat
    m = f.form(P((-24, -52), (-31, -38), (-34, -20), (-28, -8), (-14, -5), (4, -5), (22, -8), (31, -20), (30, -38), (22, -52), (0, -58)), HIDE, 16, .04, .14)
    b = f.form(P((-20, -46), (-28, -32), (-28, -17), (-19, -7.6), (-4, -5.6), (10, -7.6), (19, -17), (18, -32), (9, -46), (-6, -50)), BELLY, 13, .06, .05, line=HIDE[1])
    for k in range(3): f.stroke(P((-26 + k * 1.6, -13 - k * 7), (-14, -9.6 - k * 7), (0, -9 - k * 7), (14 - k, -13.6 - k * 7)), BELLY[1], .7, b)
    q = at((-5, -17)); f.flat((np.abs(X - q[0]) < 1.4) & (np.abs(Y - q[1]) < 1.), BELLY[0])
    for a, c, z in ((25, -34, 2.6), (26, -22, 2.1), (22, -44, 1.8), (-31, -30, 1.8)): q = at((a, c)); f.orb(q[0], q[1], z, z * .86, WART, .12, line=HIDE[1])
    leg(p['f1'], -1, .06)
    # sceptre: a stick with the only subject who came to the coronation
    rx, ry, rr = p['rod']; h = at((rx, ry)); D = lambda s: (h[0] + math.sin(rr) * s, h[1] - math.cos(rr) * s); f.limb([D(-26), D(25)], (1.5, 1.5), GOLD, -.05, n=40); q = D(28); f.orb(*q, 4., 3.8, RUBY, .12); [f.stroke([D(24), (D(28)[0] + 4.6 * a, D(28)[1] + .4), D(32)], GOLD[3], .6, free, 14) for a in (-1, 0, 1)]
    q = D(35); f.form([(q[0], q[1]), (q[0] - 3, q[1] - 5), (q[0] - 8, q[1] - 5), (q[0] - 6, q[1] - .6)], FUR, 2, .1); f.form([(q[0], q[1]), (q[0] + 3, q[1] - 5), (q[0] + 8, q[1] - 5), (q[0] + 6, q[1] - .6)], FUR, 2, -.05); f.orb(q[0], q[1] - .6, 2.2, 3.2, GOLD, .15)
    def arm(s, w, sg, lo):                                        # they do not reach each other across that belly
        a, e = at(s), at(((s[0] + w[0]) / 2 + sg * 7, (s[1] + w[1]) / 2 + 3)); f.limb([a, e, w_ := at(w)], (6.6, 4.8, 3.4), HIDE, lo, lambda q, d: .16 * (noise(X * .35, Y * .35, 4) - .5), n=34); return w_
    w = arm((-23, -45), (rx + 2, ry), -1, .0); [f.limb([(w[0] + 1, w[1] - 2.4 + k * 2.5), (w[0] - 4.4, w[1] - 2.8 + k * 2.5)], (1.7, 1.5), HIDE, .14, n=10) for k in range(3)]
    w = arm((23, -44), p['arm'], 1, .08); [f.limb([(w[0] + 1, w[1]), (w[0] - 4, w[1] - 3 + k * 2.4), (w[0] - 7.6, w[1] - 3.4 + k * 3)], (1.8, 1.6, 1.3), HIDE, .12, n=12) for k in range(3)]; f.orb(w[0] - 3, w[1] - .6, 1.6, 1.5, RUBY, .3)
    # ermine
    f.form(P((-24, -56), (-31, -47), (-24, -41), (-10, -38), (6, -38), (22, -41), (31, -47), (24, -56), (0, -52)), FUR, 6, .06, .05)
    for a, c in ((-26, -46.6), (-17, -42.6), (-8, -43), (2, -41.4), (11, -43.4), (20, -43.6), (27, -47.6)): q = at((a, c)); f.flat((np.abs(X - q[0]) < 1.) & (np.abs(Y - q[1]) < 1.6), ROBE[0])
    # the head: wider than it is anything else
    hx_, hy_, r = p['head']; o = at((-2, -56)); r2 = r + p['lean'] * .010; T = about((o[0], o[1]), r2, (hx_, hy_)); wd = p['wide'] * (1 + .10 * u); sq = .5 + .5 * p['sq']; K = lambda *L: [T((o[0] + (q[0] + 2) * wd, o[1] + (q[1] + 56) * sq)) + tuple(q[2:]) for q in L]; j = p['jaw']; ki = p['kiss']
    if j > .05: f.form(K((-32, -58), (-31, -50 + 7 * j), (-18, -42 + 10 * j), (4, -42 + 9 * j), (22, -48 + 6 * j), (27, -60)), HIDE, 7, -.06); g = ring(K((-31, -58), (-28, -51 + 6 * j), (-16, -46 + 9 * j), (3, -46 + 8 * j), (18, -52 + 5 * j), (24, -60))); f.flat(g, RUBY[0]); f.flat(g & ring(K((-24, -48 + 7 * j), (-14, -53 + 6 * j), (2, -52 + 6 * j), (12, -49 + 6 * j), (0, -44 + 8 * j), (-14, -44 + 8 * j))), RUBY[2])
    z = 5 * u
    h = f.form(K((-33 - z, -56), (-32 - z, -64), (-24, -71), (-8, -73), (8, -73), (21, -70), (28 + z, -63), (28 + z, -54), (20, -48 if j <= .05 else -55), (4, -45 if j <= .05 else -53), (-14, -45 if j <= .05 else -52.6), (-27, -49 if j <= .05 else -53)), HIDE, 11, .08, .16)
    if j <= .05: f.form(K((-26, -51), (-12, -48.6), (4, -48.6), (19, -51.6), (14, -46.6), (0, -44), (-16, -44.4)), BELLY, 4, .02, line=HIDE[2])
    if ki < .3 and j <= .05: f.stroke(K((-32.4 - z, -55 + 2.4 * p['brow']), (-24, -54), (-10, -52), (6, -52.4), (18, -55), (27.4 + z, -57 + 2.4 * p['brow'])), HIDE[0], 1.); f.stroke(K((-26, -51.6), (-10, -49.6), (6, -50), (18, -52.6)), HIDE[4], .5); f.stroke(K((25 + z, -60), (28.6 + z, -56), (26 + z, -52)), HIDE[0], .7)
    elif j <= .05:                                                 # here it comes
        f.stroke(K((-26, -58), (-14, -55.6), (2, -56), (12, -58)), HIDE[1], .7); q = K((-20 - 4 * ki, -54.6))[0]; f.orb(q[0], q[1] - 2.2, 5.6 + ki, 3.2, RUBY, .12); f.orb(q[0] + .6, q[1] + 2.6, 5. + ki, 3., RUBY, .06); f.stroke([(q[0] - 5.4 - ki, q[1]), (q[0], q[1] + .6), (q[0] + 5, q[1])], RUBY[0], .7)
    q = K((-24, -62.6))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < .9, HIDE[0]); q = K((-16.6, -62.4))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < .9, HIDE[0])
    q = K((16, -60.6))[0]; c, s = math.cos(r2 - .3), math.sin(r2 - .3); a, d = (X - q[0]) * c + (Y - q[1]) * s, -(X - q[0]) * s + (Y - q[1]) * c; g = (np.abs(np.hypot((np.abs(a) - 2.4) / 3.2, (d + 1.7) / 1.9)) < 1) | (np.hypot(a / 4.4, (d - 2.3) / 1.8) < 1); f.flat(g & h & ~(np.abs(d - .1) < .55), RUBY[2])        # the proof
    for a, c, z_ in ((25, -65, 2.3), (-29, -66, 1.8), (21, -52, 1.6), (-3, -66, 1.6), (3, -69.6, 1.4)): q = K((a, c))[0]; f.orb(q[0], q[1], z_, z_ * .86, WART, .14, line=HIDE[1])
    e0 = p['eyes']
    for ex, ey, R, sl in ((-17.6, -72.6, 7.4, 1), (10, -73.4, 8.4, -1)):         # hooded, very tired of commoners
        q = K((ex, ey))[0]; f.orb(q[0], q[1], R, R * .95, HIDE, .08); w = (np.hypot(X - q[0] + 1, Y - q[1] - .6) < R - 1.9); f.flat(w, HIDE[0]); lid = -R + 2 * R * (1 - e0) * .86; v = Y - q[1] + sl * p['brow'] * .4 * (X - q[0]) - .10 * sl * (X - q[0]); e = w & (v > lid); f.flat(w & ~e, HIDE[2]); f.flat(w & ~e & (v > lid - 1.2), HIDE[0]); f.flat(w & ~e & (v < lid - 3.4), HIDE[3])
        if e0 > .1: f.glow(np.where(e, .60 - .48 * np.hypot(X - q[0] + 1.8, (Y - q[1] - 1.4)) / R, 0), EYE); f.flat(e & (np.abs(X - q[0] + 1.8) < R * .42) & (np.abs(Y - q[1] - 2.2) < 1.1), HIDE[0])
    # crown, one size too small
    cx, cy, cr = p['crown']; o2 = (CX + cx, G + cy) if p['loose'] else (lambda q: (q[0] + cx, q[1] + cy))(K((-4.6, -75.6))[0]); cr = cr + (0 if p['loose'] else r2); C_ = about(o2, cr); C = lambda *L: [C_((o2[0] + q[0], o2[1] + q[1])) + tuple(q[2:]) for q in L]
    f.form(C((-9, -4), (-8, -11), (0, -13), (8, -11), (9, -4)), RUBY, 4, .0); f.slab(C((-10.6, 1), (-12.4, -13), (-7, -6.6), (-4.4, -15.4), (0, -7), (4.4, -15.4), (7, -6.6), (12.4, -13), (10.6, 1)), GOLD, .62, .34); f.slab(C((-10.8, 1.6), (-11.2, -2.6), (11.2, -2.6), (10.8, 1.6)), GOLD, .84, .3)
    for a, b in ((-12.4, -14.4), (-4.4, -16.8), (4.4, -16.8), (12.4, -14.4)): q = C((a, b))[0]; f.orb(q[0], q[1], 1.9, 1.9, GOLD, .22)
    for a, R_ in ((-6.6, FUR), (0, RUBY), (6.6, FUR)): q = C((a, -.6))[0]; f.orb(q[0], q[1], 1.6, 1.4, R_, .25, line=GOLD[0])
    for x, y, z in p['hearts']: x, y = CX + x, G + y; a, d = (X - x) / z, (Y - y) / z; g = (a * a + d * d * 1.1 - 1) ** 3 - a * a * (-d) ** 3 * 1.6 < 0; f.glow(np.where(g, 1.0 - .55 * np.hypot(a + .35, d + .35), 0) * (~f.solid), PINK)
    f.p = p; f.top = at((-2, -34)); return f
def idle(i):                                                      # he breathes like a bellows, and once in a while he tries his luck again
    t, b, l, l2, l3 = sway(i); ki = {14: .3, 15: .8, 16: 1., 17: 1., 18: .5}.get(i, 0.); u = (i - 16) / 7.
    return figure(puff=.10 + .10 * b - .10 * 0, sq=1 - .010 * b, head=(-1.4 * ki - .5 * l, -.7 * b, -.02 * l2 + .05 * ki), kiss=ki, crown=(.4 * l3, -.5 * b, -.16 + .06 * l3), cape=(1.2 * l3, 1.6 * l3), rod=(-40 - .4 * l2, -31 - .8 * b, -.05 - .03 * l2), arm=(-6 - .5 * b, -29 - 1.6 * b), eyes={5: .3, 6: .06, 7: .3, 15: .34, 16: .12, 17: .12, 18: .4}.get(i, .52),
        hearts=((-46 - 9 * u + 2.4 * math.sin(tau * u), -66 - 15 * u, 2.4 + 1. * u),) if 0 <= u < .95 else ())
AT = steps(BASE, None, dict(sq=.93, wide=1.04, head=(0, 1, .02), puff=.12, brow=.7, eyes=.6, crown=(0, 0, -.1), rod=(-41, -30, .1), cape=(-1, -1)), dict(x=3, y=5, sq=.83, wide=1.11, head=(1, 3, .06), brow=1.1, eyes=.7, rod=(-41, -31, .3), f1=(-42, 0), f2=(41, 0), cape=(-2, -2)), dict(x=5, y=4, sq=.75, wide=1.17, head=(2, 4, .09), puff=.2, brow=1.3, eyes=.8, rod=(-41, -34, .5), arm=(-2, -26), f1=(-45, 0), f2=(44, 0), cu=1.15, crown=(1, 0, 0.)),
    dict(x=-34, y=38, sq=1.08, wide=.95, puff=.0, lean=-6, head=(-2, -2, .10), brow=.6, eyes=1., kiss=0., jaw=.25, rod=(-40, -44, -.3), arm=(6, -44), f1=(-31, -22), f2=(29, -25), cape=(26, 34), crown=(3, -12, .12), cu=0.),
    dict(x=-56, y=-5, sq=.72, wide=1.22, lean=0, puff=.34, head=(-2, 6, -.04), jaw=0., brow=1.2, eyes=.5, rod=(-42, -36, -.55), arm=(4, -32), f1=(-49, -9), f2=(48, -8), cape=(9, 14), crown=(-2, -5, -.2), cu=.12), dict(sq=.80, wide=1.16, puff=.26, head=(-1, 3, -.02), f1=(-46, 0), f2=(45, 0), cape=(3, 4), crown=(-1, 1, -.12), rod=(-41, -32, -.2), cu=-.1, brow=.4, eyes=.42),
    dict(x=-32, y=20, sq=1.02, wide=.97, puff=.05, lean=3, head=(1, -1, .04), rod=(-40, -38, -.1), arm=(2, -36), f1=(-33, -10), f2=(30, -12), cape=(14, 18), crown=(1, -5, 0.), cu=0., brow=.2), dict(x=-4, y=7, sq=.88, wide=1.08, puff=.2, lean=0, head=(0, 2, 0.), rod=(-40, -30, -.1), arm=(-4, -28), f1=(-41, 0), f2=(36, 0), cape=(4, 6), crown=(0, 1, -.1), cu=1.1), dict(x=-1, y=7, sq=1.02, wide=.99, puff=.1, head=(0, -1, 0.), brow=0., eyes=.52, f1=(-38, 0), crown=(0, -1, -.16), cape=(0, 0), rod=(-40, -31, -.05), arm=(-6, -29), cu=1.))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: dust(f, CX, GROUND - 3, 6, 26, .8, 3); [f.glow(np.where((np.abs(X - CX + 4 + 13 * k) < .8) & (Y > GROUND - 34 + 3 * k) & (Y < GROUND - 16 + (k % 2) * 5), .5, 0) * (~f.solid), STEELARC) for k in range(5)]
    if i == 5: dust(f, CX - 56, GROUND - 1, 13, 62, 1.2, 5); f.glow(np.maximum(blast(CX - 112, GROUND - 12, 21, 1., 3, .9), blast(CX - 4, GROUND - 9, 14, .8, 5, .8)) * (Y < GROUND + 1), GOLD); sparks(f, [(CX - 116 + 24 * math.cos(k * .7 + 2.4), GROUND - 14 - 24 * abs(math.sin(k * .7 + 2.4)), 1.2) for k in range(6)], GOLD)
    if i == 6: dust(f, CX - 56, GROUND - 3, 12, 64, .75, 5)
    return f
CT = steps(BASE, None, dict(sq=.96, wide=1.02, puff=0., head=(0, 2, -.04), eyes=.3, rod=(-41, -30, .05), arm=(-4, -27)), dict(sq=.93, puff=.1, head=(1, 3, -.08), eyes=.1, crown=(0, 1, -.2)), dict(sq=1., puff=.6, wide=1., head=(1, -1, .02), eyes=.05, rod=(-42, -34, -.1), arm=(4, -35), brow=.4), dict(sq=1.03, puff=1.15, head=(0, -3, .06), eyes=.36, brow=-.3, rod=(-43, -40, -.3), arm=(13, -40), f1=(-41, 0), f2=(40, 0), crown=(0, -9, -.05), cape=(6, 8)), dict(puff=1.4, sq=1.04, crown=(0, -13, .06), rod=(-43, -42, -.36)), dict(puff=1.3, crown=(0, -10, .12)), dict(puff=1.42, crown=(0, -12, .0), rod=(-43, -43, -.4)), dict(puff=1.2, crown=(0, -7, -.08), cape=(4, 5)), dict(puff=.7, sq=1., head=(0, -1, 0.), crown=(0, 1, -.2), rod=(-41, -34, -.1), arm=(2, -33), eyes=.5, brow=0., f1=(-38, 0), f2=(37, 0), cape=(1, 1)), dict(puff=.25, crown=(0, 0, -.12), rod=(-40, -31, -.05), arm=(-5, -29), f1=BASE['f1'], f2=BASE['f2'], cape=(0, 0)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:                                                # his own private sunrise
        c = (CX - 2, GROUND - 50); an = np.arctan2(Y - c[1], X - c[0]); d = np.hypot((X - c[0]) / 1.1, Y - c[1]); k = (.55, .85, .75, .9, .5)[i - 4]; n = np.round(an * 18 / tau); r = np.abs(an - n * tau / 18) * d; e = 66 + 7 * ((n + i) % 2); f.glow(np.where((d > 44) & (d < e) & (r < 3.4 * (1 - (d - 44) / (e - 43))) & (Y < GROUND - 20), .35 + k * (1. - (d - 44) / 34), 0) * (~f.solid), GOLD)
    return f
HT = steps(BASE, dict(x=6, y=8, lean=12, sq=.97, puff=.0, head=(5, -2, .16), eyes=.1, jaw=.7, rod=(-37, -40, .5), arm=(2, -42), crown=(10, -16, .5), cape=(10, -4), f1=(-32, -10), f2=(40, 0), cu=.8), dict(x=11, lean=17, head=(8, -1, .22), eyes=.05, jaw=.9, rod=(-35, -46, .7), crown=(15, -25, 1.), cape=(16, -5), f1=(-27, -15), f2=(44, 0)), dict(x=8, y=7, lean=8, sq=.98, head=(4, 1, .1), jaw=.4, eyes=.3, rod=(-38, -38, .3), arm=(-1, -36), crown=(9, -21, .6), cape=(4, 5), f1=(-32, -4), cu=1.), dict(x=5, lean=2, sq=.94, wide=1.04, puff=.25, head=(1, 2, 0.), jaw=0., eyes=.6, brow=1.2, rod=(-40, -31, 0.), arm=(-5, -29), crown=(2, 1, 0.), cape=(0, 1), f1=(-36, 0), f2=(39, 0)), dict(x=3, lean=0, sq=1.01, wide=1., puff=.2, head=(0, 0, 0.), brow=1., crown=(0, -1, -.2)), dict(x=1, brow=.4, puff=.12, eyes=.52, crown=(0, 0, -.16), f1=BASE['f1'], f2=BASE['f2'], rod=BASE['rod'], cape=(0, 0)), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
FLY = dict(loose=1)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(FLY, x=8, y=7, lean=6, sq=1.02, puff=.4, head=(3, -1, .1), eyes=1., brow=-1.4, jaw=.5, crown=(8, -112, .6), rod=(-41, -38, -.3), arm=(-2, -40), cape=(5, 5), f1=(-36, 0), f2=(40, 0), cu=1.), dict(x=6, lean=2, puff=.75, head=(1, -2, .04), eyes=.9, jaw=.0, kiss=.6, crown=(-6, -120, .2), rod=(-42, -38, -.6)),      # one last try
    dict(x=4, lean=0, sq=.93, wide=1.05, puff=.45, head=(-2, 2, .0), kiss=1., eyes=.1, crown=(-24, -108, -.6), rod=(-44, -28, -.9), arm=(-3, -29), hearts=((-46, -58, 3.2),)), dict(sq=.80, wide=1.12, puff=.2, head=(-2, 5, -.04), kiss=.8, eyes=.3, crown=(-42, -76, -1.4), rod=(-46, -21, -1.2), arm=(-2, -23), hearts=((-52, -64, 3.),), f1=(-43, 0), f2=(43, 0)), dict(sq=.64, wide=1.2, puff=.05, head=(-3, 8, -.06), kiss=.0, brow=-1.4, eyes=.42, crown=(-60, -38, -2.8), rod=(-46, -12, -1.45), arm=(0, -18), hearts=((-56, -68, 2.2),), f1=(-49, 0), f2=(48, 0)), dict(y=5, sq=.5, wide=1.27, puff=0., head=(-4, 10, -.08), eyes=.28, crown=(-72, -6, -4.4), rod=(-46, -6, -1.55), arm=(2, -14), hearts=(), f1=(-53, 0), f2=(52, 0), cu=1.2), dict(y=3, sq=.42, wide=1.31, head=(-5, 11, -.10), eyes=.16, crown=(-79, -11, -5.5), f1=(-55, 0), f2=(54, 0)), dict(sq=.38, wide=1.33, eyes=.08, crown=(-86, -2.4, -6.55)), dict(crown=(-87, -2, -6.28), eyes=.04, sq=.37))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (7, 8): dust(f, CX, GROUND - 1, 10, 54, 1. if i == 7 else .6, 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'toad', GOLD, HIDE
