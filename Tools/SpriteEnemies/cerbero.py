"""Cerbero: three heads, one body and one ball. The first has it, the second wants it and the third is too good to ask. He bows to her: that is how a dog says «let's play»."""
import kit; CANVAS = (436, 222, 276, 196); kit.canvas(*CANVAS)
from kit import *
FUR = ramp('090914', '191a33', '2c2f56', '495081', '7884b4'); TAN = ramp('341624', '743522', 'b56633', 'e5a35c', 'ffdca0'); RED = ramp('360716', '861429', 'd43449', 'ff8086'); IRON = ramp('191a2b', '4a4f68', '8f98b2', 'dfe6f2'); BONE = ramp('6e5668', 'c4ae9a', 'f4e6cc', 'fffdf2'); BALL = ramp('27480f', '64991a', 'b2dc2c', 'edff86')
LIME = ramp('365209', '94c814', 'e2ff50', 'ffffdc'); GRIM = ramp('3a0d4c', '84189a', 'e03cae', 'ff94b8', 'fff0ea'); ASH = ramp('282238', '413a54', '625a76', '8c84a0')
PALETTE = FUR + TAN + RED + IRON + BONE + BALL
#  S: the spine, from the shoulders to the rump (a bow: his chest on the floor and the rest of him in the air)
#  near and far legs: FN, FF elbow and paw of the front ones; HN, HF knee, hock and paw of the hind ones
#  A the one with the ball, B the bulldog, C the one that begs: where each skull meets its neck, how it turns, jaw, eye. ears: they arrive late
#  tail: which way it goes; mane: how high it burns; ball: in A's mouth (None) or where it flies; chain: the ends of what used to hold him
BASE = dict(x=0., y=0., S=((-14., -50.), (20., -53.), (56., -76.)), FN=((-4., -12.), (-52., -5.)), FF=((-24., -12.), (-84., -5.)), HN=((62., -46.), (74., -24.), (64., -4.)), HF=((42., -44.), (52., -24.), (40., -4.)),
            A=(-16., -114., .14, .62, .8), B=(-42., -67., .02, .16, .9), C=(-39., -26., .0, .2, .9), ears=0., tail=0., droop=0., mane=1., ball=None, squash=0., chain=0., t=0., bone=None, breath=0., pull=(), grit=.0, over=0, look=(-1.3, .5), lookC=(.2, -1.5))


def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); gx, gy = p['x'], p['y']; F = lambda q: (CX + gx + q[0], min(GROUND + .5, GROUND - gy + q[1])) + tuple(q[2:]); P = lambda *L: [F(q) for q in L]; t = p['t']
    def local(o, a, k=1., fy=1.): c, s = math.cos(a) * k, math.sin(a) * k; return lambda *L: [(o[0] + u * c - v * s, min(GROUND + .6, o[1] + u * s + v * c)) + tuple(z) for u, v, *z in L]
    S = [np.array(F(q)) for q in p['S']]; sp = curve([tuple(s) for s in S], np.linspace(0, 1, 9)); tg = np.gradient(sp, axis=0); tg /= np.hypot(tg[:, 0], tg[:, 1])[:, None]; nr = np.stack([tg[:, 1], -tg[:, 0]], 1)      # nr: out of his back
    at = lambda k, v: tuple(np.array([np.interp(k * 8, range(9), sp[:, n]) for n in (0, 1)]) + v * np.array([np.interp(k * 8, range(9), nr[:, n]) for n in (0, 1)]))
    short = lambda q, d: .16 * (noise(X * .55, Y * .30, 5) - .5)

    # ---- pieces of him that move by themselves
    def paw(o, lo, k=1., up=0.):                                       # four toes and what they are for
        Z = local(o, up, k); f.form(Z((-15, 5, 1), (-16, -1), (-11, -6), (-1, -8), (8, -6), (11, 1), (10, 5, 1)), TAN, 5, lo + .08, .06); [f.stroke(Z((u, 4), (u - 1, -.6)), TAN[0], .8) for u in (-9.6, -4, 1.4)]
        for u in (-14.6, -9, -3.6): f.form(Z((u - .4, .6), (u - 3.6, 3.4), (u - 4.6, 5.4, 1), (u + .8, 4)), BONE, 2, lo * .5 + .06)
    def front(s0, e, w, lo):
        s0, e, w = s0, F(e), F(w); f.limb([s0, ((s0[0] + e[0]) / 2 + 3, (s0[1] + e[1]) / 2), e], (15, 12.6, 9.4), FUR, lo, short, n=26); m, q, d = f.limb([e, ((e[0] + w[0]) / 2, (e[1] + w[1]) / 2 - 2), w], (9.6, 7.6, 6.2), FUR, lo, short, n=26); f.ink(m & (q > .30 + .18 * noise(X * .35, Y * .5, 6)), TAN, relief(m, 6) + lo, .5); paw(w, lo, 1., 0. if w[1] > GROUND - 9 else -.35)
    def hind(h, k, ho, w, lo):
        k, ho, w = F(k), F(ho), F(w); f.limb([k, ((k[0] + ho[0]) / 2 + 2, (k[1] + ho[1]) / 2), ho, ((ho[0] + w[0]) / 2, (ho[1] + w[1]) / 2), w], (11, 8., 5.6, 5., 5.6), FUR, lo, short, n=34); m, q, d = tube([ho, ((ho[0] + w[0]) / 2, (ho[1] + w[1]) / 2), w], (5.8, 5., 5.6), 20)[0], 0, 0; f.ink(m & f.solid, TAN, relief(m, 5) + lo, .5); f.stroke([(ho[0] - 3, ho[1] - 7), (ho[0] + 3, ho[1] - 1), (ho[0] + 1, ho[1] + 6)], FUR[0], .7); paw(w, lo, 1., 0. if w[1] > GROUND - 9 else .5)
        f.form([(h[0] - 17, h[1] - 9), (h[0] - 4, h[1] - 17), (h[0] + 12, h[1] - 12), (h[0] + 19, h[1] + 2), (max(h[0] + 12, k[0] + 11), (h[1] + k[1]) / 2 + 4), (k[0] + 8, k[1] + 6), (k[0] - 5, k[1] + 9), (k[0] - 12, k[1]), (h[0] - 17, h[1] + 8)], FUR, 13, lo + .05, .08, 3)
        f.stroke([(h[0] + 8, h[1] - 4), (h[0] + 11, h[1] + 8), (k[0] + 5, k[1] - 2)], FUR[4], .6); f.stroke([(k[0] - 8, k[1] - 6), (k[0] - 5, k[1] + 4)], FUR[0], .8)
    def neck(b, h, wd, lo, bow=0.):                                    # ends in a collar with nails in it
        b, h = b, h; m = ((b[0] + h[0]) / 2 + bow, (b[1] + h[1]) / 2 + abs(bow) * .3); f.limb([b, m, h], wd, FUR, lo, short, n=40); C = curve([b, m, h], (.52, .60, .68)); d = C[2] - C[0]; d = d / (np.hypot(*d) or 1); n = np.array([-d[1], d[0]]); w = np.interp(.60, (0, .5, 1), wd); c = C[1]
        for v in (-.92, -.48, 0, .48, .92): q = c + n * w * v; f.form([tuple(q - d * 2.4 + n * 0), tuple(q + d * 2.4), tuple(q + n * (3 + 4 * abs(v)) * (1 if v >= 0 else -1) - (d * 0 if v else d * -5)) + (1,)], IRON, 2, .16) if abs(v) > .4 else None
        f.limb([tuple(c - n * w * 1.02), tuple(c + d * 2.6), tuple(c + n * w * 1.02)], (4.4, 4.6, 4.4), RED, lo + .10, n=26); f.stroke([tuple(c - n * w * .98 - d * 3), tuple(c - d * .6), tuple(c + n * w * .98 - d * 3)], RED[0], .6)
        for v in (-.62, -.05, .55): q = c + n * w * v + d * 1.6; f.orb(q[0], q[1], 2.1, 2.1, IRON, .18)
        return c, d, n, w
    def links(q, n, sw, lo=0.):                                        # chain that ends where he decided it did
        x, y = q
        for k in range(n):
            a = 1.571 + sw * (.10 + .10 * k); x2, y2 = x + math.cos(a) * 5.4, min(GROUND - 1.5, y + math.sin(a) * 5.4)
            if k % 2: f.limb([(x, y - .6), (x2, y2 + .6)], (1.3, 1.3), IRON, lo - .02, n=8)
            else: d = np.hypot((X - (x + x2) / 2) / 3.0, (Y - (y + y2) / 2) / 4.2); f.part((d < 1) & (d > .46), IRON, .62 + lo - .02 * (X - x))
            x, y = x2, y2
        if n: f.limb([(x, y), (x + 2.6, y + 2), (x + 4.4, y - .6)], (1.2, 1.1, .8), IRON, .12, n=10)
    def ball(x, y, r=8.6, sq=0.):
        m = f.orb(x, y, r * (1 + .16 * sq), r * (1 - .16 * sq), BALL, .10, 0, .10)[0]; f.stroke([(x - r * .5, y - r), (x - r * .1, y - r * .1), (x - r * .7, y + r * .8)], BONE[3], .8, m); f.stroke([(x + r * .7, y - r * .8), (x + r * .3, y + r * .1), (x + r * .9, y + r * .6)], BONE[3], .8, m); f.flat((np.hypot(X - x - 2, Y - y + 3) < 1.1) & m, BALL[0]); f.flat((np.hypot(X - x + 1, Y - y - 4) < .9) & m, BALL[0])
    def lids(q, w, h, o, sl, lk, m):                                   # their eyes are the colour of the only thing they think of
        if o < .12: f.flat((np.hypot((X - q[0]) / (w + .6), (Y - q[1]) / (h + .4)) < 1) & m, FUR[2]); f.stroke([(q[0] - w, q[1] + .6), (q[0], q[1] + 2.4), (q[0] + w, q[1] + .6)], FUR[0], .9); return
        f.eye(q[0], q[1], w, h, LIME, o, sl, FUR[0], look=lk, cut=m); f.flat((np.abs(X - q[0] - lk[0]) < 1.15) & (np.abs(Y - q[1] - lk[1]) < 1.6) & (o > .35), FUR[0])
    def drool(q, l): f.limb([q, (q[0] + .3, q[1] + l * .6), (q[0], q[1] + l)], (.7, .7, 1.4), BONE, .3, n=12) if l > 1 else None

    # ---- the three of them. The eldest: long, thin, and she has the ball
    def head_a(h, r, j, e):
        Z = local(h, r, 1.06); g = 11 * j; er = p['ears']
        f.form(Z((-3, -9), (4 + er * .4, -22), (8 + er, -29, 1), (10 + er * .3, -18), (9, -6)), FUR, 4, -.12)
        f.form(Z((-12, 6), (-24, 7 + g * .7), (-41, 5 + g * 1.0), (-44, 9 + g * 1.05), (-38, 12 + g * 1.05), (-22, 13.6 + g * .7), (-8, 14), (0, 9)), TAN, 4, -.08); f.flat(ring(Z((-10, 5), (-24, 6), (-42, 3), (-41, 5 + g), (-24, 7.6 + g * .7))), RED[0])
        if g > 2: f.form(Z((-12, 8 + g * .3), (-24, 5.6 + g * .7), (-36, 4 + g * .95), (-37, 6.4 + g), (-24, 9 + g * .7), (-13, 10 + g * .4)), RED, 2, .16); f.teeth(Z((-41, 6 + g))[0], Z((-22, 8 + g * .7))[0], 5, -4.2, BONE, .95)
        if p['ball'] is None: q = Z((-35, 5.4 + g * .5))[0]; ball(q[0], q[1], 9.4, p['squash'])
        m = f.form(Z((8, 2), (6, -9), (-3, -14), (-13, -13.6), (-19, -9), (-31, -7.6), (-43, -6), (-48, -2.6), (-47, 2.4), (-41, 4.6), (-28, 5), (-17, 8), (-6, 13), (5, 11)), FUR, 9, .05, .08, 1)
        f.ink(ring(Z((-47, -1.4), (-34, -2.4), (-22, -.6), (-12, 3), (-4, 10), (-12, 11), (-24, 7), (-42, 6), (-49, 3))) & m, TAN, relief(m, 8) + .06, .5); f.teeth(Z((-44, 4.4))[0], Z((-19, 6))[0], 6, 5., BONE, .95) if g > 1.4 else None
        q = Z((-46.6, -4))[0]; f.orb(q[0], q[1], 3.6, 2.9, FUR, -.02); f.flat(np.hypot(X - q[0] + 1, Y - q[1] + 1) < .8, FUR[4]); f.stroke(Z((-43, 4), (-30, 4.4), (-18, 7)), FUR[0], .8)
        q = Z((-14.6, -5.4))[0]; f.flat((np.hypot((X - q[0]) / 5.4, (Y - q[1]) / 4.6) < 1) & m, FUR[0]); lids(q, 4.4, 3.5, e, .30, p['look'], m); q = Z((-17, -10.8))[0]; f.orb(q[0], q[1], 3., 1.7, TAN, .12, r + .3); f.stroke(Z((-9, -4), (-1, 2), (-2, 8)), FUR[4], .6)
        f.form(Z((-6, -11), (-6 + er * .6, -26), (-7 + er * 1.4, -34, 1), (1 + er * .6, -25), (6, -10), (1, -7)), FUR, 5, .08); f.form(Z((-3, -13), (-4 + er * .6, -25), (-5 + er * 1.2, -29, 1), (0 + er * .5, -22), (2, -12)), RED, 3, -.16)
    # the middle one: a bulldog in a borrowed neck. He does all of the barking
    def head_b(h, r, j, e):
        Z = local(h, r, 1.04); g = 13 * j; er = p['ears']; gr = p['grit']
        f.form(Z((6, -14), (15 + er * .6, -23), (25 + er, -18), (23 + er, -9, 1), (14, -7)), FUR, 3, -.10)
        f.form(Z((-24, 8 + g * .8), (-25, 16 + g), (-16, 21 + g), (-2, 20 + g * .9), (9, 13 + g * .4), (10, 4), (-6, 6)), TAN, 6, -.06, .06)
        f.flat(ring(Z((-23, 7), (-22, 11 + g * .85), (-12, 14 + g * .9), (0, 13 + g * .8), (6, 6), (-8, 5))), RED[0])
        if g > 2.4: f.form(Z((-17, 11 + g * .5), (-10, 9 + g * .5), (0, 10 + g * .5), (-2, 13 + g * .8), (-12, 13.4 + g * .9)), RED, 3, .20)
        m = f.form(Z((16, 2), (17, -10), (9, -19), (-4, -22), (-16, -19), (-23, -10), (-24, 0), (-18, 7), (-4, 9), (10, 10)), FUR, 11, .05, .08, 2)
        for a in (((-14, -18.6), (-8, -15.6), (-1, -18)), ((-16, -15.4), (-9, -12.4), (0, -15)), ((11, -10), (8, -4), (10, 3))): f.stroke(Z(*a), FUR[0], .8); f.stroke([(x, y - 1.4) for x, y in Z(*a)], FUR[4], .5)
        for ex, w, sd in ((-19.4, 3.8, 1), (-3.6, 4.8, -1)):
            q = Z((ex, -8.4))[0]; f.flat((np.hypot((X - q[0]) / (w + 1.4), (Y - q[1]) / 5.) < 1) & m, FUR[0]); lids(q, w, 3.9, e, .42 * sd, p['look'], m); z = Z((ex + .6 * sd, -14.4 + 1.6 * gr))[0]; f.orb(z[0], z[1], 3.2, 1.8, TAN, .14, r + .35 * sd)
        for x, l in ((-20, -8.4), (-2.6, -9.4)): f.form(Z((x - 2.6, 12 + g * .85), (x - .8, 12 + l + g * .85, 1), (x + 2.6, 12.6 + g * .85)), BONE, 2, .16)      # the two fangs that never fitted
        f.form(Z((-12, -3), (-4, -3), (3, 1), (6, 9), (2, 16), (-4, 14), (-9, 8), (-13, 6)), TAN, 5, .10, .06); f.form(Z((-12, -3), (-20, -4), (-27, 1), (-29, 9), (-26, 14), (-21, 12), (-16, 7), (-12, 6)), TAN, 5, .16, .06)
        for x, y in ((-24, 5), (-22, 8.4), (-4, 7), (0, 9), (-1, 4)): q = Z((x, y))[0]; f.flat((np.abs(X - q[0]) < .6) & (np.abs(Y - q[1]) < .6), TAN[0])
        q = Z((-14.6, -3.4))[0]; f.orb(q[0], q[1], 5.4, 3.6, FUR, .0); f.flat((np.abs(np.abs(X - q[0]) - 2.4) < .9) & (np.abs(Y - q[1] - 1) < .9), FUR[0]); f.flat(np.hypot(X - q[0] + 1.6, Y - q[1] + 1.8) < .9, FUR[4]); f.stroke(Z((-13.4, .4), (-12.6, 6)), TAN[0], .8)
        f.form(Z((3, -17), (6 + er * .3, -27), (15 + er, -29), (17 + er * 1.2, -20, 1), (12, -14)), FUR, 4, .10); f.form(Z((6, -19), (9 + er * .4, -25), (13 + er * .8, -25), (12, -18)), RED, 2, -.14); drool(Z((-27, 13))[0], 5 + 5 * p['breath'])
    # the youngest: ears down to the floor and a face that has never been told no
    def head_c(h, r, j, e):
        Z = local(h, r, 1.04); g = 11 * j; er = p['ears']
        f.form(Z((-10, 7), (-24, 8 + g * .6), (-40, 7 + g), (-42, 11 + g), (-34, 14 + g), (-18, 14 + g * .6), (-2, 13)), TAN, 4, -.08); f.flat(ring(Z((-8, 5), (-22, 6), (-41, 5), (-39, 8 + g), (-22, 9 + g * .6))), RED[0])
        lo_ = 10 + 5 * p['breath']; f.form(Z((-20, 6 + g * .5), (-32, 5.6 + g * .8), (-41, 7 + g), (-46, 11 + g + lo_ * .3), (-45, 12 + g + lo_), (-39, 13 + g + lo_), (-37, 10 + g + lo_ * .4), (-28, 10 + g * .8)), RED, 3, .20); f.stroke(Z((-30, 8 + g * .8), (-41, 9.6 + g), (-42.4, 9 + g + lo_ * .7)), RED[1], .7)
        m = f.form(Z((12, 2), (10, -11), (0, -18), (-11, -17.6), (-18, -11), (-29, -8), (-41, -6), (-47, -1), (-46, 5), (-40, 7), (-32, 10), (-22, 8.6), (-10, 11), (4, 12)), FUR, 10, .06, .08, 4)
        f.ink(ring(Z((-48, 0), (-36, -4), (-24, -1), (-12, 4), (-6, 11), (-20, 11), (-34, 12), (-48, 8))) & m, TAN, relief(m, 8) + .08, .5); [f.flat((np.abs(X - q[0]) < .6) & (np.abs(Y - q[1]) < .6), TAN[0]) for q in Z((-38, 1.6), (-34, 4), (-40, 4.4), (-30, 2))]
        q = Z((-45.6, -3))[0]; f.orb(q[0], q[1], 4., 3.2, FUR, -.02); f.flat(np.hypot(X - q[0] + 1, Y - q[1] + 1.2) < .9, FUR[4]); f.teeth(Z((-37, 7.4))[0], Z((-21, 8))[0], 3, 3.4, BONE, .95) if g > 1.6 else None
        for ex, w in ((-20.6, 3.8), (-9, 4.8)):
            q = Z((ex, -7))[0]; f.flat((np.hypot((X - q[0]) / (w + 1.2), (Y - q[1]) / 5.6) < 1) & m, FUR[0]); lids(q, w, 4.6, e, -.14, p['lookC'], m); z = Z((ex + (1 if ex < -12 else -1), -14.6))[0]; f.orb(z[0], z[1], 3.2, 1.8, TAN, .14, r + (.5 if ex > -12 else -.4))
        f.stroke(Z((-14, 2), (-9, 1.6), (-5, -1)), FUR[4], .5)
        f.form(Z((-1, -16), (8, -17), (16, -6), (19 + er * .5, 8), (17 + er * 1.4, 21), (9 + er * 1.4, 25), (2 + er, 17), (0, 4)), FUR, 7, .14, .08, 6); f.stroke(Z((3, -12), (9, 0), (9 + er, 16)), FUR[0], .7); f.stroke(Z((12, -10), (15.6 + er * .3, 4), (14 + er, 17)), FUR[4], .6)

    # ---- behind: the tail, the legs of the other side
    b0 = at(.96, 12); tl = p['tail']; T = [b0, (b0[0] + 13 + 2 * tl, b0[1] - 8), (b0[0] + 20 + 9 * tl, b0[1] - 24), (b0[0] + 14 + 17 * tl, b0[1] - 42)]; mn = p['mane']; dr = p['droop']; T = [(a + (c - a) * dr, b + (d - b) * dr) for (a, b), (c, d) in zip(T, (b0, (b0[0] + 14, b0[1] + 4), (b0[0] + 26, min(GROUND - 5, b0[1] + 19)), (b0[0] + 44, GROUND - 3)))]
    if mn > .05: f.glow(np.where(f.solid, 0, np.maximum(tongue(T[-1][0], T[-1][1] + 8, 26 * mn, 6.4, 6 * tl + 3, t * 3), tongue(T[-1][0] + 2, T[-1][1] + 9, 16 * mn, 7, 10 + 4 * tl, t * 3 + .4)) * .82), GRIM)
    f.limb(T, (7.4, 6., 5., 2.6), FUR, .02, short, n=40); 
    front(at(.02, -8), *p['FF'], -.20); hind(at(.86, -4), *p['HF'], -.20)
    # what burns along his back, from the neck to the rump
    if mn > .05:
        hot = np.zeros((H, W))
        for k in range(13): u = -.02 + k * .078; o = at(max(0, u), 8 + 3 * (k % 2)); hot = np.maximum(hot, tongue(o[0] + 2, o[1] + 4, (23 + 7 * ((k * 5) % 4) - abs(k - 4)) * mn, 8.4, 13 + 5 * math.sin(tau * t + k), t * 2 + k * .37) * (1 - .02 * k))
        f.glow(np.where(f.solid, 0, hot), GRIM)
    # ---- the necks that come out behind the shoulder
    ha = F(p['A'][:2]); ca = neck(at(.06, 2), (ha[0] + 1, ha[1] + 4), (19, 13.4, 11), -.06, 5); 
    # ---- the body: a chest like a boiler and a waist like a wasp
    up = (17, 18, 15, 12, 11, 12, 14, 16, 13); dn = (24, 28, 27, 23, 18, 14, 13, 15, 15); e0 = sp[0] - tg[0] * 17; e1 = sp[-1] + tg[-1] * 11; add = .05 * np.sin(X * .32 + Y * .2)
    pts = [tuple(sp[k] + nr[k] * up[k]) for k in range(9)] + [tuple(e1 + nr[-1] * 5), tuple(e1 - nr[-1] * 7)] + [tuple(sp[k] - nr[k] * dn[k]) for k in range(8, -1, -1)] + [tuple(e0 - nr[0] * 15), tuple(e0 + nr[0] * 5)]
    m = f.form([(x, min(GROUND - 1, y)) for x, y in pts], FUR, 19, .0, .10, 1)
    for k in range(5): u = .24 + k * .082; f.stroke([at(u, 6 - k), at(u + .035, -7), at(u + .015, -19 + 1.4 * k)], FUR[0], 1., m); f.stroke([at(u - .022, 5 - k), at(u + .013, -7), at(u - .007, -18 + 1.4 * k)], FUR[3], .7, m)
    f.ink(ring([at(-.0, -14), at(.12, -17), at(.24, -21), at(.40, -20), at(.55, -14), at(.5, -30), at(.2, -40), at(-.05, -36)]) & m, TAN, relief(m, 12) + .06, .6)
    for a, b in (((.50, 4), (.62, -7)),): f.stroke([at(*a), at((a[0] + b[0]) / 2 + .01, (a[1] + b[1]) / 2), at(*b)], RED[2], .9, m); [f.stroke([at(a[0] + u * .12 - .02, 4 - 11 * u + 2), at(a[0] + u * .12 + .03, 4 - 11 * u - 2)], IRON[2], .6, m) for u in (.2, .5, .8)]
    hind(at(.90, -2), *p['HN'], .02)
    # his other two necks, and his near arm between them
    hb, hc = F(p['B'][:2]), F(p['C'][:2]); nb = lambda: neck(at(.0, -1), (hb[0] + 6, hb[1] + 2), (13, 15.5, 14.5), .0, -2); nc = lambda: neck(at(.0, -8), (hc[0] + 6, hc[1] - 1), (13, 13, 12), -.03, 0)
    links((ca[0] - ca[2] * ca[3] * .2 - ca[1] * 2), 0, 0)
    head_a(ha, *p['A'][2:]); z = ca[0] + ca[1] * 1; links((z[0] + 3, z[1] + 5), 3, p['chain'])
    c_ = nc(); 
    if not p['over']: head_c(hc, *p['C'][2:])
    front(at(.10, -4), *p['FN'], .03); f.stroke([at(.0, 8), at(.10, 2), at(.16, -12)], FUR[4], .7)
    c = nb(); z = c[0]; links((z[0] + 2, z[1] + c[3] * .8), 4, p['chain']); head_b(hb, *p['B'][2:])
    if p['over']: head_c(hc, *p['C'][2:])
    if p['ball'] is not None: q = F(p['ball']); ball(q[0] - gx, min(GROUND - 8, q[1] + gy), 9., p['squash'])
    if p['bone'] is not None:
        x, y, a, k = p['bone']; Z = local((CX + x, GROUND + y), a); f.limb(Z((-13, 0), (13, 0)), (3.4, 3.4), BONE, .06, n=20); [f.orb(*Z((u, v))[0], 4.4, 4.4, BONE, .12) for u in (-14, 14) for v in (-3.2, 3.2)]
        if k > 0: g = grow(grow(ring(Z((-19, -8), (0, -4), (19, -8), (19, 8), (0, 4), (-19, 8))))) & ~f.solid; f.glow(np.where(g, k * .7, 0), GRIM)
    f.p = p; f.Z = local; return f


def idle(i):
    t, b, l, l2, l3 = sway(i); wg = math.sin(tau * 3 * t); pant = .5 - .5 * math.cos(tau * 4 * t); gr = max(0, math.sin(tau * (t - .15)))            # the back half of him has already started to play
    return figure(t=t, S=((-14., -50. - .5 * b), (20., -53. - .8 * b), (56. + 1.3 * wg, -76. - .7 * abs(wg))), A=(-16. - .5 * l, -114. - .9 * l, .14 + .05 * l2, .62 - .07 * max(0, math.sin(tau * 2 * t)), {20: .4, 21: .06, 22: .5}.get(i, .8)), squash=max(0, math.sin(tau * 2 * t)), B=(-42. - 1.2 * gr, -67. - .5 * l + .8 * gr, .02 - .05 * gr, .16 + .16 * gr + .04 * gr * (i % 2), {13: .5, 14: .06, 15: .5}.get(i, .9)), grit=gr, C=(-39. + .3 * l2, -26. - .5 * b, .02 * l3 + .06 * max(0, l2), .2 + .10 * pant, {6: .5, 7: .06, 8: .5}.get(i, .9)), lookC=(.2, -1.5) if not 9 <= i <= 12 else (-1.4, .2), breath=pant, tail=.8 * math.sin(tau * 3 * t - .8), ears=.8 * l3, chain=.7 * l3)
FWD = dict(look=(-1.6, .2), lookC=(-1.6, .2), grit=1.)
AT = steps(BASE, None, dict(FWD, S=((-9., -46.), (25., -50.), (60., -80.)), A=(-10., -110., .20, .7, 1.), B=(-36., -64., .10, .3, 1.), C=(-33., -26., .06, .3, 1.), ears=-1., tail=.8), dict(S=((-3., -40.), (30., -48.), (64., -80.)), A=(-3., -104., .55, 1., 1.), B=(-28., -58., .16, .5, 1.1), C=(-26., -25., .10, .4, 1.1), ball=(-58., -140.), tail=-1., mane=1.2, ears=-2., chain=-1.), dict(S=((2., -36.), (32., -44.), (62., -68.)), HN=((66., -36.), (84., -20.), (70., -4.)), HF=((46., -34.), (62., -20.), (46., -4.)), A=(-1., -94., .10, .5, 1.1), B=(-24., -53., .12, .6, 1.2), C=(-22., -23., .06, .5, 1.2), ball=(-62., -160.), tail=-1.6, mane=1.4, ears=-3.),
    dict(x=-30, y=14, S=((-26., -60.), (14., -60.), (52., -48.)), FN=((-32., -34.), (-56., -12.)), FF=((-42., -32.), (-82., -15.)), HN=((66., -28.), (86., -12.), (92., 9.)), HF=((52., -26.), (70., -8.), (76., 10.)), A=(-44., -100., .02, 1.1, 1.2), B=(-62., -69., .02, 1.1, 1.2), C=(-56., -38., .06, 1.1, 1.2), ball=(-66., -166.), ears=4., tail=1.4, mane=1.5, chain=3.), dict(x=-46, y=0, S=((-24., -46.), (16., -54.), (54., -62.)), FN=((-26., -22.), (-46., -5.)), FF=((-42., -24.), (-70., -5.)), HN=((62., -38.), (82., -24.), (80., -4.)), HF=((44., -36.), (62., -22.), (58., -4.)), A=(-62., -86., -.26, .16, 1.3), B=(-60., -63., -.06, .3, 1.3), C=(-74., -25., .10, .3, 1.3), ball=(-60., -162.), ears=-2., tail=-1.2, chain=2., mane=1.3),
    dict(x=-46, A=(-58., -90., -.12, .06, 1.1), B=(-65., -55., -.16, .06, 1.1), C=(-72., -28., .0, .06, 1.1), ball=(-52., -152.), ears=2., tail=1., chain=-1.), dict(x=-32, S=((-20., -47.), (17., -53.), (55., -66.)), FN=((-16., -16.), (-46., -5.)), FF=((-34., -16.), (-74., -5.)), HN=((62., -40.), (78., -24.), (72., -4.)), HF=((44., -38.), (58., -22.), (49., -4.)), A=(-38., -98., .30, .8, 1.), B=(-58., -60., -.04, .2, .9), C=(-50., -28., .02, .2, .9), lookC=(0., -1.6), look=(.4, -1.6), ball=(-46., -136.), mane=1.1, tail=-.6), dict(x=-14, S=((-16., -49.), (19., -53.), (56., -73.)), FN=BASE['FN'], FF=BASE['FF'], HN=BASE['HN'], HF=BASE['HF'], A=(-20., -112., .42, .9, 1.), B=(-46., -65., .0, .1, .9), C=(-42., -27., .04, .1, .9), ball=None, squash=1., ears=1., tail=.6, chain=.6, look=(-.6, -1.), grit=0.), dict(x=-4, S=BASE['S'], A=(-16., -113., .10, .56, .8), B=BASE['B'], C=BASE['C'], squash=.4, look=BASE['look'], lookC=BASE['lookC'], ears=.4, tail=-.3, mane=1.), None)
def snap(f, x, y, r, a, k, col=LIME):                                # what three closing mouths leave in the air: two rows of teeth that met
    for sd in (-1, 1): sweep(f, x, y, r, a + sd * 1.7, a + sd * .12, r * .30, k, col)
def attack(i):
    if i in (0, 9): return idle(0)
    f = figure(**{**AT[i], 't': i / 9})
    if i == 5: [snap(f, CX - x, GROUND - y, r, math.pi, 1.) for x, y, r in ((158, 84, 20), (152, 50, 18), (177, 18, 17))]
    if i == 6: sparks(f, [(CX - 150 - (n * 11) % 26, GROUND - 12 - (n * 17) % 84, 1.3 if n % 2 else .8) for n in range(11)], LIME)
    if i in (5, 6, 7): [dust(f, CX + x, GROUND, 4, (9, 13, 15)[i - 5], (1.1, .8, .4)[i - 5], 2 + x, ASH) for x in (-96, -124, 22)]
    return f
GRAB = dict(FN=((-34., -20.), (-58., -5.)), FF=((-48., -22.), (-80., -5.)), HN=((62., -44.), (78., -24.), (72., -4.)), HF=((40., -42.), (56., -22.), (50., -4.)))
HV = steps(BASE, None, dict(FWD, S=((-10., -46.), (24., -51.), (52., -82.)), A=(-12., -112., .20, .6, 1.), C=(-36., -25., .02, .2, 1.1), tail=1.2, ears=1.), dict(S=((-6., -43.), (27., -50.), (67., -82.)), A=(-7., -110., .16, .6, 1.1), B=(-36., -61., .08, .3, 1.1), C=(-32., -24., .04, .3, 1.1), tail=-1.6, ears=-1., mane=1.2), dict(S=((-3., -40.), (28., -48.), (54., -80.)), A=(-3., -106., .10, .9, 1.2), B=(-31., -57., .12, .4, 1.2), C=(-28., -23., .06, .4, 1.2), tail=1.6, mane=1.35, ball=(-60., -84.)), dict(S=((4., -34.), (34., -42.), (62., -62.)), HN=((66., -34.), (86., -18.), (70., -4.)), HF=((46., -32.), (64., -18.), (46., -4.)), A=(2., -88., .20, .3, 1.3), B=(-20., -50., .14, .3, 1.3), C=(-18., -22., .08, .2, 1.3), tail=-1.8, ears=-3., mane=1.6, ball=(-52., -30.)),
    dict(x=-22, y=30, S=((-24., -74.), (8., -56.), (40., -34.)), FN=((-36., -50.), (-64., -34.)), FF=((-44., -52.), (-92., -44.)), HN=((58., -14.), (72., 6.), (66., 25.)), HF=((44., -12.), (56., 8.), (48., 26.)), A=(-32., -114., .34, 1., 1.3), B=(-54., -88., .28, 1.1, 1.3), C=(-48., -58., .24, 1., 1.3), tail=1.4, ears=4., chain=3.5, mane=1.7, ball=(-36., -8.)), dict(x=-56, y=48, S=((-26., -56.), (14., -58.), (54., -50.)), FN=((-36., -28.), (-62., -6.)), FF=((-46., -28.), (-92., -10.)), HN=((70., -30.), (92., -26.), (108., -12.)), HF=((58., -26.), (80., -18.), (94., -4.)), A=(-44., -94., -.05, 1.2, 1.3), B=(-64., -64., -.06, 1.2, 1.3), C=(-58., -34., -.02, 1.2, 1.3), tail=.4, ears=5., ball=(-18., -24.)),
    dict(GRAB, x=-72, y=0, S=((-22., -42.), (14., -62.), (48., -80.)), A=(-50., -64., -.66, .14, 1.4), B=(-62., -42., -.30, .14, 1.4), C=(-48., -24., .02, .14, 1.4), over=1, tail=-1.4, ears=-3., chain=-2., mane=1.6, ball=(0., -8.)), dict(S=((-22., -38.), (14., -58.), (48., -76.)), A=(-48., -62., -.70, .04, 1.2), B=(-61., -40., -.34, .04, 1.2), C=(-47., -23., .0, .04, 1.2), ears=1., ball=(14., -8.)), dict(x=-68, S=((-20., -46.), (16., -58.), (52., -74.)), A=(-26., -98., -.10, .10, 1.4), B=(-54., -56., -.06, .10, 1.4), C=(-54., -22., -.04, .10, 1.4), over=0, tail=1.6, ears=3., chain=2., ball=(18., -8.), pull=(1., .5, .6)), dict(x=-66, S=((-12., -48.), (20., -56.), (58., -70.)), A=(-40., -92., -.34, .08, 1.3), B=(-38., -62., .16, .08, 1.4), C=(-60., -22., -.10, .08, 1.4), tail=-1.6, ears=-3., pull=(.6, 1., .8)),
    dict(x=-64, S=((-8., -54.), (22., -58.), (58., -70.)), A=(-14., -110., .50, .16, 1.4), B=(-34., -72., .40, .16, 1.4), C=(-64., -30., .22, .16, 1.4), tail=1.8, ears=5., chain=4., mane=1.8, pull=()), dict(x=-60, S=((-10., -52.), (22., -56.), (57., -70.)), A=(-18., -110., .30, .8, 1.), B=(-40., -68., .20, .9, 1.), C=(-52., -28., .12, .6, 1.), breath=1., tail=-1., ears=-2., mane=1.4, ball=(16., -8.)), dict(x=-40, S=((-14., -50.), (20., -54.), (56., -74.)), FN=((-12., -14.), (-50., -5.)), FF=((-30., -14.), (-80., -5.)), HN=BASE['HN'], HF=BASE['HF'], A=(-16., -106., .10, .2, .9), B=(-44., -66., .04, .2, .9), C=(-44., -26., .04, .3, .9), ears=1., tail=1., chain=-1., mane=1.2, look=(1., 1.4), lookC=(1.4, .2), grit=0.), dict(x=-18, FN=BASE['FN'], FF=BASE['FF'], A=(-14., -100., -.30, .8, .9), ball=(-52., -74.), tail=-1., ears=-1., look=(-.6, 1.6), lookC=(-.8, -1.4), mane=1.1), dict(x=-5, A=(-16., -112., .08, .6, .8), B=BASE['B'], C=BASE['C'], ball=None, squash=.8, tail=.5, ears=.6, look=BASE['look'], lookC=BASE['lookC'], chain=.3, mane=1.), None)
def heavy(i):                                                    # each one pulls to its own side, and she is in the middle
    if i in (0, 15): return idle(0)
    f = figure(**{**HV[i], 't': i / 9}); c = (CX - 158, GROUND - 14)
    if i in (7, 8): k = i - 7; f.glow(np.where(f.solid, 0, blast(c[0], c[1], (40, 44)[k], (1.15, .6)[k], 5 + k, .8)), GRIM); [dust(f, CX + x, GROUND, 5, (15, 21)[k], (1.2, .8)[k], 3 + x, ASH) for x in (-190, -150, -110, -40)]
    if i in (9, 10):
        for (hx_, hy_, hr, *_), k, n in zip((HV[i]['A'], HV[i]['B'], HV[i]['C']), HV[i]['pull'], range(3)):
            q = (CX + HV[i]['x'] + hx_ - 44 * math.cos(hr), GROUND + hy_ - 44 * math.sin(hr) + 4); f.glow(np.where(tube([c, ((c[0] + q[0]) / 2 - 9 + 9 * n, (c[1] + q[1]) / 2 + 6), q], (1.2, 3.2 * k, 3.6 * k), 40)[0] & ~f.solid, (.45 + .5 * k) * (.5 + .6 * noise(X * .3, Y * .3 - i, 4)), 0), GRIM)
    if i == 11: f.glow(np.where(f.solid, 0, np.maximum.reduce([blast(c[0], c[1] - 8, 30, 1.2, 8, .9)] + [jet(c[0], c[1] - 6, a, r_, 17, .3, .08, 1.1, .3) for a, r_ in ((-1.05, 92), (-1.95, 78), (-2.9, 66))])), GRIM)
    if i in (12, 13): f.glow(np.where(f.solid, 0, blast(c[0], c[1], (26, 14)[i - 12], (.55, .35)[i - 12], 9, .7)), GRIM)
    if i in (9, 10, 11, 12): dust(f, c[0], GROUND, 6, 24, (.7, .6, 1., .5)[i - 9], i, ASH)
    return f
DIG = dict(S=((-12., -44.), (22., -52.), (56., -78.)), grit=0., look=(-.6, 1.6), lookC=(-.6, 1.6))
CT = steps(BASE, None, dict(DIG, A=(-14., -110., .02, .6, .8), B=(-40., -66., -.10, .3, .9), C=(-34., -34., .10, .1, 1.), bone=(-76., -50., .12, 0.), ears=.6, tail=.8), dict(DIG, S=((-10., -46.), (23., -53.), (58., -80.)), FN=((-18., -24.), (-50., -30.)), A=(-10., -108., -.06, .6, .9), B=(-34., -70., .0, .3, .9), C=(-26., -40., .14, .1, 1.), bone=(-68., -56., -.05, 0.), ears=2., tail=-1.2), dict(DIG, FN=((-8., -14.), (-38., -5.)), FF=((-36., -30.), (-74., -34.)), bone=(-68., -54., .08, 0.), ears=-1., tail=1.2), dict(DIG, FN=((-18., -24.), (-50., -28.)), FF=((-28., -12.), (-64., -5.)), B=(-38., -62., -.16, .9, 1.), bone=(-74., -28., .5, .5), tail=-1.2, ears=1.5, mane=1.3), dict(S=((-14., -40.), (22., -46.), (58., -62.)), HN=((66., -34.), (80., -20.), (62., -4.)), HF=((46., -32.), (60., -18.), (42., -4.)), FN=((-8., -12.), (-50., -5.)), FF=((-24., -12.), (-92., -5.)), A=(-22., -100., -.10, .6, 1.), B=(-42., -62., -.06, .2, 1.1), C=(-34., -38., .06, .1, 1.1), bone=(-74., -9., .06, 1.), look=(-1.4, 1.), lookC=(-1.4, 1.), mane=1.55, tail=.6),
    dict(S=((-14., -34.), (22., -37.), (56., -44.)), HN=((62., -24.), (80., -14.), (56., -4.)), HF=((44., -22.), (58., -14.), (34., -4.)), A=(-22., -90., -.06, .6, 1.2), B=(-44., -53., .0, .3, 1.2), C=(-40., -25., .02, .1, 1.2), look=(-1.6, .2), lookC=(-1.6, .2), grit=1., mane=1.75, tail=-.4, bone=None), dict(mane=1.85, A=(-23., -89., -.08, .6, 1.2), tail=.5, ears=1.), dict(mane=1.7, tail=-.5, ears=-1.), dict(S=((-14., -42.), (21., -46.), (56., -60.)), HN=((63., -36.), (78., -20.), (61., -4.)), HF=((44., -34.), (56., -20.), (38., -4.)), A=(-18., -102., .04, .6, 1.), B=(-43., -60., .02, .2, 1.), C=(-39., -26., .02, .1, 1.), mane=1.5, grit=.4, tail=.8), dict(S=((-14., -48.), (20., -52.), (56., -72.)), HN=BASE['HN'], HF=BASE['HF'], A=(-16., -111., .10, .62, .8), B=(-42., -66., .02, .16, .9), look=BASE['look'], lookC=BASE['lookC'], mane=1.15, grit=0.), None)
def cast(i):                                                     # a bone is buried; whoever wants it will have to ask six eyes
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 9, 'breath': 0.})
    if 5 <= i <= 9:
        k = (.6, 1., 1.08, .9, .4)[i - 5]; hot = np.zeros((H, W))
        for n in range(15): x = CX - 112 + n * 14.5; hot = np.maximum(hot, tongue(x, GROUND - 2 - (n % 2) * 2, (40 + 17 * ((n * 7) % 4)) * k, 8.4, 6 * math.sin(i * 1.7 + n), i * .31 + n * .37))
        f.glow(np.where(f.solid, 0, hot * .86), GRIM)
    if 2 <= i <= 5: [f.flat(m_ & ~f.solid, ASH[2 + n % 2]) for n in range(9) for m_ in [np.hypot(X - (CX - 40 + n * 13 + (i * 7 + n * 5) % 9), Y - (GROUND - 6 - 34 * math.sin(math.pi * ((n + 1 + (i % 2) * .5) / 10.5)))) < 1.5 + n % 2]]
    if i >= 2: k = (.5, .8, 1., 1., 1., 1., 1., .8, .4)[i - 2]; f.form([(CX - 98, GROUND + .5, 1), (CX - 90, GROUND - 5 * k), (CX - 76, GROUND - 9 * k), (CX - 62, GROUND - 5 * k), (CX - 54, GROUND + .5, 1)], ASH, 5, .05, .2)
    return f
YELP = dict(look=(1.2, -.6), lookC=(1.2, -.6))
HT = steps(BASE, dict(YELP, x=8, y=2, S=((-6., -58.), (26., -56.), (58., -72.)), FN=((-8., -26.), (-46., -22.)), FF=((-22., -28.), (-66., -30.)), A=(2., -116., .52, 1., .3), B=(-24., -82., .42, 1., .3), C=(-20., -50., .40, 1., .3), ball=(-66., -140.), ears=4., tail=1.6, chain=3., mane=.7), dict(x=16, y=1, S=((-2., -62.), (28., -56.), (58., -66.)), FN=((-6., -30.), (-40., -34.)), FF=((-18., -34.), (-56., -44.)), HN=((64., -42.), (80., -22.), (70., -3.)), HF=((44., -40.), (58., -20.), (46., -3.)), A=(9., -114., .72, 1.1, .06), B=(-17., -84., .60, 1.1, .06), C=(-13., -54., .55, 1.1, .06), ball=(-74., -156.), ears=6., mane=.5), dict(x=14, y=0, S=((-8., -54.), (24., -54.), (57., -72.)), FN=((-6., -18.), (-46., -8.)), FF=((-22., -20.), (-70., -10.)), A=(-4., -114., .40, .8, .5), B=(-30., -74., .26, .7, .5), C=(-26., -38., .22, .6, .5), ball=(-72., -150.), ears=-2., tail=-1., chain=-1., mane=.7), dict(x=9, S=((-14., -48.), (20., -52.), (56., -76.)), FN=BASE['FN'], FF=BASE['FF'], HN=BASE['HN'], HF=BASE['HF'], A=(-14., -110., .22, .9, .9), B=(-42., -66., .02, .3, 1.), C=(-38., -26., .02, .2, .9), look=(-1.2, -1.2), lookC=(-.6, -1.6), ball=(-62., -128.), ears=-1., tail=.6, mane=.9), dict(x=4, A=(-16., -113., .22, .8, .8), ball=None, squash=1., grit=.8, look=BASE['look'], lookC=BASE['lookC'], ears=1., tail=-.4, mane=1.), dict(x=1, A=(-16., -114., .15, .6, .8), squash=.3, grit=.3, ears=.3, tail=.2), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 9})
#  the three go to sleep in order of age, and the ball is nobody's
LIE = dict(FN=((-6., -10.), (-50., -5.)), FF=((-26., -10.), (-84., -5.)), HN=((60., -20.), (78., -10.), (46., -4.)), HF=((44., -18.), (58., -10.), (26., -4.)))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(new=1, x=12, S=((-10., -56.), (22., -55.), (56., -66.)), FN=((-10., -26.), (-30., -5.)), FF=((-26., -26.), (-54., -5.)), A=(-6., -114., .30, .9, .6), B=(-32., -76., .16, .6, .6), C=(-30., -40., .10, .5, .6), ball=(-70., -134.), look=(-.6, -1.), lookC=(-.6, -1.4), mane=.6, tail=-.6, ears=-1.), dict(x=10, S=((-12., -52.), (21., -52.), (56., -62.)), A=(-10., -112., .20, .7, .6), B=(-36., -72., .10, .3, .5), C=(-34., -34., .04, .4, .4), ball=None, squash=1., mane=.5, tail=0., ears=0.), dict(x=9, S=((-14., -46.), (20., -45.), (55., -50.)), FN=BASE['FN'], FF=BASE['FF'], HN=((62., -32.), (80., -18.), (60., -4.)), HF=((44., -30.), (58., -18.), (38., -4.)), A=(-14., -106., .10, .6, .55), B=(-42., -64., -.04, .2, .35), C=(-39., -24., .0, .2, .06), breath=.6, squash=0., mane=.42), dict(LIE, x=8, S=((-14., -36.), (20., -35.), (54., -36.)), A=(-20., -92., -.08, .5, .45), B=(-46., -52., -.10, .1, .06), C=(-39., -22., .0, .1, .06), mane=.34, tail=-.5, ears=-.8), dict(S=((-14., -28.), (20., -28.), (54., -28.)), A=(-28., -74., -.20, .5, .30), B=(-46., -44., -.08, .06, .06), C=(-39., -21., .0, .04, .06), mane=.26, tail=-1.2, droop=.4), dict(S=((-14., -27.), (20., -26.), (54., -26.)), A=(-34., -64., -.10, .5, .06), B=(-46., -43., -.04, .06, .06), mane=.2, tail=-1.2, droop=.85), dict(A=(-35., -62., -.04, .7, .06), ball=(-94., -34.), mane=.14, ears=0., droop=1.), dict(A=(-35., -62., -.02, .12, .06), ball=(-106., -8.), mane=.08), dict(ball=(-116., -9.), mane=.0), dict(ball=(-122., -8.)))
def death(i):
    f = figure(**{**DT[min(i, 11)], 't': i / 9}); f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0)
    if i in (5, 6, 7): [dust(f, CX + x, GROUND, 4, (12, 16, 18)[i - 5], (1., .8, .4)[i - 5], 3 + x, ASH) for x in (-70, 0, 40, 90)]
    return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 16), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[7, 9, 11])
VOICE, LIGHT, BITS, HEAVY_VOICE = 'emberhound', LIME, FUR, 'emberhound_pounce'
