"""Copista Congelado: he sat down to copy one page, forgot to light the fire and has not lifted the pen since. Nor could he."""
import kit; CANVAS = (320, 184, 190, 160); kit.canvas(*CANVAS)
from kit import *
ICE = ramp('0c2c44', '1f6480', '3fa6b8', '86dcdc', 'c8f8f0', 'ffffff'); ROBE = ramp('180e1e', '3e2438', '6c4050', '9e6a68', 'd0a088'); SCARF = ramp('3c1c10', '8a4a14', 'd08a20', 'f4c44a', 'fff0a4'); SKIN = ramp('30203e', '76587c', 'b492a8', 'e2ccd0', 'fff6f0'); NOSE = ramp('5a1430', 'c04458', 'f08a84'); WOOD = ramp('1c1018', '4a2a26', '80503a', 'b88058', 'e0b07c'); PAPER = ramp('564054', 'a48c80', 'dccaa4', 'faf2d8', 'fffdf2'); INKS = ramp('0a0820', '1e1a50', '3c3890', '6a6cd0'); WHITE = ramp('4a4a70', '9a9ec0', 'd8dcea', 'ffffff')
VERSE = ramp('2a1560', '5b2fb0', '9a5cf0', 'd6a8ff', 'fff2ff')
PALETTE = ICE + ROBE + SCARF + SKIN + NOSE + WOOD + PAPER + INKS + WHITE + SMOKE
#  rot: the whole block on one of its lower edges; lean, dip: what is left of him that can move; sh: shoulders; head (x, y, turn); e1, h1: the arm that writes; pen: where the feather points and how long it looks; e2, h2: the hand that holds the page; well: ink-well (x, y, turn) or None; page: the leaf that turns (dx, dy of its upper edge, how much it bends) or None; roll: how the copied strip swings; ln: how far this line has got; cover: how far up the ice has climbed; crack; breath; blot; pend: the feather when nobody holds it; over: 0, his arm passes behind his head
BASE = dict(x=0., y=0., rot=0., lean=0., dip=0., sh=(8., -68.), head=(-13., -77., 0.), e1=(12., -49.), h1=(-26., -57.), pen=(-1.82, 1.), e2=(-14., -56.), h2=(-39., -62.), well=(-49., -67., 0.), page=None, roll=0., ln=.3, eyes=.9, brow=0., jaw=.1, look=(-.6, 1.3), scarf=0., cover=0., crack=0., breath=0., blot=0., chips=(), icicle=1., pend=None, over=1)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); r = p['rot']; cr, sr = math.cos(r), math.sin(r); px = -42 if r < 0 else 40
    def at(q):
        u = max(0., (-q[1] - 40) / 40.); x, y = q[0] + p['lean'] * u ** 1.2 - px, q[1] + p['dip'] * min(1.2, u); return (CX + p['x'] + px + x * cr - y * sr, min(GROUND + .6, GROUND - p['y'] + x * sr + y * cr)) + tuple(q[2:])
    P = lambda *L: [at(q) for q in L]
    # ice that stands behind him, up his back
    for L, lo in ((((18, -30), (22, -58), (29, -76), (33, -54), (35, -28)), -.12), (((26, -24), (33, -46), (41, -58), (42, -36), (41, -18)), -.2)): f.form(P(*L), ICE, 4, lo + .06, soft=False)
    # the block
    out = ((-43, 0), (-48, -11), (-44, -25), (-37, -35), (-25, -39), (-12, -36), (2, -40), (16, -46), (26, -42), (36, -33), (44, -20), (46, -8), (42, 0)); b = f.form(P(*out), ICE, 9, -.06, .14, soft=False)
    # what is inside, seen through it: two thin legs on a stool, the foot of the desk, and books nobody can take out any more
    def inside():
        f.limb(P((-30, -44), (-29, -20), (-30, -3)), (3.4, 2.6, 3.4), WOOD, 0, n=30); f.limb(P((-40, -2), (-20, -2)), (2.4, 2.4), WOOD, 0, n=20); f.limb(P((4, -26), (22, -27)), (2.6, 2.6), WOOD, .1, n=20); f.limb(P((8, -25), (4, -2)), (1.8, 1.8), WOOD, 0, n=20); f.limb(P((19, -25), (23, -2)), (1.8, 1.8), WOOD, -.1, n=20)
        f.limb(P((14, -36), (0, -32), (-8, -28), (-9, -14), (-10, -5)), (7, 6, 4.6, 3.4, 2.6), ROBE, .06, n=40); f.form(P((-6, -7), (-7, -1.6), (-20, -1.6), (-18, -5), (-11, -8)), INKS, 2, .1); [f.slab(P((27, y - 5), (27, y), (40 - k, y), (40 - k, y - 5)), R, .6) for k, (y, R) in enumerate(((-2, NOSE), (-7.6, SCARF), (-13.2, INKS)))]
    inside(); m = b & f.solid; lum = f.rgb.sum(-1) / 765.; was = (f.rgb[..., None, :] == np.array(ICE, np.uint8)).all(-1).any(-1); g = m & ~was; f.rgb[g] = np.array(ICE, np.uint8)[np.clip(np.floor(lum * 3.4 + (BAYER - .5) * .7), 0, 3).astype(int)[g]]; f.rgb[g & (BAYER < .16)] = ICE[2]
    for L, c, w in ((((-37, -34), (-31, -22), (-35, -8), (-30, 0)), 1, .8), (((-12, -36), (-15, -22), (-8, -12)), 3, .6), (((16, -45), (12, -30), (18, -14), (15, 0)), 1, .8), (((36, -32), (30, -20), (33, -6)), 1, .8), (((-31, -22), (-15, -22)), 3, .5), (((12, -30), (30, -20)), 3, .5)): f.stroke(P(*L), ICE[c], w, b)
    for L in (((-41, -24), (-44, -12)), ((-38, -30), (-42, -20)), ((-22, -36), (-15, -34)), ((6, -39), (14, -43)), ((0, -14), (3, -22)), ((22, -8), (25, -16))): f.stroke(P(*L), ICE[5], .9, b)
    if p['crack'] > .05:
        for k, L in enumerate((((-46, -14), (-32, -18), (-24, -12), (-10, -20), (0, -16)), ((20, -44), (14, -32), (20, -24), (10, -12), (13, 0)), ((44, -18), (32, -22), (26, -14)), ((-10, -20), (-6, -30), (-12, -37)))): n = max(2, int(len(L) * min(1, p['crack'] + .2 * (k == 0)))); f.stroke(P(*L[:n]), ICE[5], 1.); f.stroke([(x + 1, y + 1) for x, y in P(*L[:n])], ICE[0], .7)
    # his body: a question mark in a mauve gown, with a scarf that somebody knitted before the frost
    sx, sy = p['sh']; f.form(P((sx - 9, sy + 1), (sx - 9, sy + 14), (-3, -44), (-6, -34), (4, -33), (20, -36), (25, -46), (24, -58), (sx + 11, sy + 1), (sx + 2, sy - 6)), ROBE, 9, .05); f.stroke(P((sx + 3, sy + 2), (sx + 8, -54), (12, -40)), ROBE[1], .9); f.stroke(P((sx - 4, sy + 9), (0, -50), (-1, -38)), ROBE[1], .8)
    for L in (((19, -39), (22, -52), (18, -60)), ((24, -42), (25, -50))): f.stroke(P(*L), ROBE[4], .6)
    frost = f.form(P((-8, -35), (-6, -41), (2, -38), (8, -43), (14, -40), (19, -47), (25, -50), (28, -40), (22, -36), (6, -33)), ICE, 3, .16)                                      # the ice at his waist
    # far arm
    def arm(sh, e, h, lo):
        a, b_, c = P(sh, e, h); f.limb([a, ((a[0] + b_[0]) / 2, (a[1] + b_[1]) / 2 + .8), b_, ((b_[0] + c[0]) / 2, (b_[1] + c[1]) / 2 + .6), c], (6., 5.4, 4.8, 4., 3.2), ROBE, lo, n=40); u = math.atan2(c[1] - b_[1], c[0] - b_[0]); x, y = math.cos(u), math.sin(u); f.form([(c[0] - x * 5 - y * 4.4, c[1] - y * 5 + x * 4.4), (c[0] + x - y * 4.6, c[1] + y + x * 4.6), (c[0] + x * 2, c[1] + y * 2), (c[0] + x + y * 4., c[1] + y - x * 4.), (c[0] - x * 5 + y * 3.8, c[1] - y * 5 - x * 3.8)], ROBE, 2, .1 + lo)
        for k in (-3, 0, 3): q = (c[0] - 4 * x * (.4 + .2 * k) + 1, c[1] + 4); f.slab([(q[0] - 1.2, q[1] - 1), (q[0] + 1.2, q[1] - 1), (q[0], q[1] + 4 + abs(k))], ICE, .8, .2) if p['icicle'] > .5 and y > -.3 else None
        return c, x, y
    # the desk: a sloping board, with everything that has frozen to it
    f.form(P((-55, -62), (-54, -56), (-13, -42), (-10, -47)), WOOD, 3, -.02, soft=False); board = f.slab(P((-57, -66), (-47, -70), (-7, -54), (-13, -47)), WOOD, .62, .12, .2); f.stroke(P((-56.6, -65), (-13, -46.4)), WOOD[4], .7)
    for x, l in ((-51, 9), (-46, 13), (-41, 7), (-34, 10), (-24, 6)): y = -57 + (x + 55) * .34; f.slab(P((x - 1.6, y), (x + 1.6, y), (x + .2, y + l)), ICE, .84, .3)
    # the strip he has copied goes over the edge and down to the floor, always the same line
    w = p['roll']; L = [at((-50, -66)), at((-56 - .6 * w, -58))]; e = L[1]; yb = GROUND - 3; L += [(e[0] - 2 - 2 * w, e[1] + (yb - e[1]) * .5), (e[0] - 1 - 4 * w, yb), (e[0] - 6 - 4 * w, GROUND - 1.5)]; k = [curve(L[1:4], t / 12) for t in range(13)]
    f.form([(q[0] - 5.6, q[1] + .6) for q in k] + [(q[0] + 5, q[1] - 1) for q in k[::-1]], PAPER, 3, .10); f.form([(L[4][0] - 5, GROUND + .4), (L[4][0] - 6, GROUND - 3), (L[3][0] - 2, GROUND - 5), (L[3][0] + 6, GROUND - 3), (L[3][0] + 6, GROUND + .4)], PAPER, 2, .06)
    for n in range(1, 12): q = k[n]; f.stroke([(q[0] - 3.6, q[1]), (q[0] + 1, q[1] - .4)], INKS[2], .5); f.flat((np.abs(X - q[0] - 3) < .8) & (np.abs(Y - q[1] + .4) < .5), INKS[2])
    sheet = f.form(P((-54, -65.4), (-46, -68.6), (-16, -56.6), (-21, -50.4)), PAPER, 2, .16, soft=False)
    for n in range(4): a, b_ = (-51 + n * 2.2, -64.4 - n * .75), (-22 + n * 1.6, -52.8 - n * .95); t = 1. if n > 1 else p['ln'] if n == 1 else 0.; f.stroke(P(a, (a[0] + (b_[0] - a[0]) * t, a[1] + (b_[1] - a[1]) * t)), INKS[2], .5, sheet) if t > .04 else None
    if p['blot'] > .05: q = at((-31, -59)); f.flat((np.hypot((X - q[0]) / 5.4, (Y - q[1]) / 3.) < p['blot']) & sheet, INKS[1])
    if p['well']:
        x, y, a = p['well']; T = about((x, y), a); well(f, P(*[T((x + u, y + v)) for u, v in ((-6, 1), (-6.6, -5), (-3.4, -8), (-3.4, -11), (3.4, -11), (3.4, -8), (6.6, -5), (6, 1))]), at((x, y - 4)), at((x, y - 11)))
    c, x, y = arm((p['sh'][0] - 6, p['sh'][1] + 5), p['e2'], p['h2'], -.14); f.form([(c[0] - 6, c[1] + 1), (c[0] - 3, c[1] - 2.6), (c[0] + 3, c[1] - 2.4), (c[0] + 3, c[1] + 2), (c[0] - 2, c[1] + 2.8)], SKIN, 2, .04); [f.limb([(c[0] - 2, c[1] + v), (c[0] - 8, c[1] + v * 1.5 + .6)], (1.4, 1.), SKIN, .1, n=10, line=SKIN[1]) for v in (-1.4, .8)]
    if p['page']: leaf(f, p, P)
    def writing():
        c, x, y = arm((p['sh'][0] + 1, p['sh'][1] + 5), p['e1'], p['h1'], .08)
        pa, pl = p['pen']; q = (c[0] - 5 + x, c[1] + 1)
        if pl > .05:
            u, v = math.cos(pa), math.sin(pa); F = lambda *L: [(q[0] + u * a * pl - v * b_, q[1] + v * a * pl + u * b_) + tuple(z) for a, b_, *z in L]; f.limb(F((-7, 0), (10, 0)), (.9, .9), WHITE, 0, n=20); f.form(F((6, 0), (10, -4), (20, -5.6), (30, -3.6), (37, 1.4, 1), (31, 3), (27, 2.4), (25, 5, 1), (21, 3.6), (12, 3.4)), WHITE, 3, .12); f.stroke(F((4, 0), (20, -.8), (34, .6)), WHITE[1], .6); f.flat(tube(F((31, 0), (36, 1)), (3, .5), 8)[0] & f.solid & (np.hypot(X - F((36, 1))[0][0], Y - F((36, 1))[0][1]) < 6), INKS[2]); f.stroke(F((-8, 0), (-5, 0)), INKS[1], 1., True)
        f.form([(c[0] - 6.4, c[1] - 1), (c[0] - 3, c[1] - 3.6), (c[0] + 3, c[1] - 3.2), (c[0] + 3.6, c[1] + 1.6), (c[0] - 1, c[1] + 3.6), (c[0] - 6, c[1] + 2.6)], SKIN, 2, .10); [f.stroke([(c[0] - 6, c[1] + v), (c[0] - 1.4, c[1] + v - .6)], SKIN[1], .5) for v in (.2, 1.8)]; f.flat((np.hypot(X - c[0] + 5.6, Y - c[1] - 1) < 1.5) & f.solid, INKS[2])
    if not p['over']: writing()
    head(f, p, P, at)
    if p['over']: writing()
    if p['pend']: qx, qy, qa = p['pend']; u, v = math.cos(qa), math.sin(qa); F = lambda *L: [(CX + qx + u * a - v * b_, min(GROUND + .5, GROUND + qy + v * a + u * b_)) + tuple(z) for a, b_, *z in L]; f.form(F((-14, 0), (-6, -4), (6, -5), (16, 1, 1), (8, 3), (-4, 3)), WHITE, 2, .12); f.stroke(F((-20, 0), (14, 0)), WHITE[1], .6, True)
    if p['cover'] > .02: shell(f, p, P)
    for x, y, z in p['chips']: x, y = CX + x, min(GROUND - z * .6, GROUND + y); f.slab([(x - z, y), (x - z * .2, y - z), (x + z, y - z * .3), (x + z * .4, y + z * .7)], ICE, .86, .3)
    f.p = p; return f
def well(f, Q, c, top):                                             # an ink-well with its ink, both of them solid
    f.form(Q, INKS, 3, .16); f.stroke([Q[1], Q[2]], ICE[4], .8); f.orb(top[0], top[1], 4., 1.7, ICE, .1); q = Q[1]; f.slab([(q[0] - 1.4, q[1] - 1), (q[0] + 1.6, q[1] - 1), (q[0], q[1] + 6)], INKS, .95)
def head(f, p, P, at):
    x0, y0, a = p['head']; H_ = about((0, 0), a); K = lambda *L: P(*[(x0 + H_(q)[0], y0 + H_(q)[1]) + tuple(q[2:]) for q in L]); j, sc = p['jaw'], p['scarf']; sx, sy = p['sh']
    f.limb([at((sx - 1, sy)), at(((sx + x0) / 2 + 1, (sy + y0) / 2 + 5)), K((6, 5))[0]], (5.4, 4.4, 4.4), SKIN, -.2, n=20)
    # the scarf: three turns, and an end as stiff as a board
    e0 = at((sx + 5, sy + 1)); f.form([e0, (e0[0] + 7, e0[1] + 1), (e0[0] + 17 + 2 * sc, e0[1] + 3 + 2 * sc), (e0[0] + 24 + 3 * sc, e0[1] - 1 + 4 * sc), (e0[0] + 25 + 3 * sc, e0[1] + 7 + 4 * sc), (e0[0] + 16 + 2 * sc, e0[1] + 11 + 2 * sc), (e0[0] + 5, e0[1] + 8)], SCARF, 4, .04)
    for k in range(4): q = (e0[0] + 24.6 + 3 * sc, e0[1] + 4 * sc + 2 * k); f.stroke([q, (q[0] + 4, q[1] + .6)], SCARF[3], .7, True)
    for t in (.35, .6, .85): q = (e0[0] + 26 * t + 3 * sc * t, e0[1] + 1 + 4 * sc * t * t); f.stroke([(q[0], q[1] - 1), (q[0] - 1, q[1] + 9)], SCARF[1], 1.)
    m = at(((sx + x0) / 2 + 3, (sy + y0) / 2 + 5)); u = math.atan2(at((sx, sy))[1] - K((6, 5))[0][1], at((sx, sy))[0] - K((6, 5))[0][0])
    for k, o in ((0, 5.4), (1, .6), (2, -4.2)): q = (m[0] + math.cos(u) * o, m[1] + math.sin(u) * o); f.limb([(q[0] - math.sin(u) * 8.6, q[1] + math.cos(u) * 8.6), (q[0] - math.cos(u) * 2.4, q[1] - math.sin(u) * 2.4 + 1.4), (q[0] + math.sin(u) * 8, q[1] - math.cos(u) * 8)], (3.4, 3.9, 3.2), SCARF, .06 + .03 * k, lambda t_, d: -.16 * (np.sin(t_ * 34) > .4), n=26)
    f.form(K((-9, 4), (-10, 10 + 3 * j), (-5, 13 + 4 * j), (2, 10 + 2 * j), (5, 4)), SKIN, 3, -.02) if j > .2 else None
    h = f.form(K((-9, 2), (-9.6, -5), (-5, -12), (4, -13), (11, -8), (12, 1), (8, 8), (1, 11), (-6, 11), (-9.6, 7)), SKIN, 8, .06)
    f.form(K((7, -2), (12, -4), (14, 0), (12, 4), (8, 4)), SKIN, 2, .08); f.stroke(K((9, -1), (11.6, 0), (10, 2.6)), NOSE[1], .7)
    if j > .2: f.flat(ring(K((-8, 6.6), (-4, 6), (1, 7), (0, 9.6 + 3 * j), (-4, 11 + 4 * j), (-7.4, 9.4 + 3 * j))), SKIN[0]); f.teeth(K((-7, 6.8))[0], K((-1, 6.8))[0], 3, 1.8, PAPER, .95)
    else: f.stroke(K((-8, 8), (-6, 7.2), (-4, 8.2), (-2, 7.2), (0, 8)), SKIN[0], .7)                                                                     # his teeth have been chattering since November
    o = p['eyes']
    for e, w in ((-6.4, 3.), (2.6, 4.2)):
        q = K((e, -2.4))[0]; d = np.hypot((X - q[0]) / w, (Y - q[1]) / 4.); f.flat((d < 1.2) & h, SKIN[1]); f.flat((d < 1.26) & h & (Y > q[1] + 1.4), NOSE[2]); y = q[1] + 4 - 8 * min(1, o)
        if o > .1: f.glow(np.where((d < 1) & h & (Y > y), .96, 0), VERSE); f.flat((d < 1) & h & (np.hypot(X - q[0] - p['look'][0] * (.6 if e < 0 else 1), (Y - q[1] - p['look'][1]) * .9) < 1.4) & (Y > y), INKS[0]); f.flat((d < 1) & h & (Y <= y), SKIN[2]); f.stroke([(q[0] - w, y), (q[0] + w, y)], SKIN[0], .5) if o < .95 else None
        else: f.stroke(K((e - w, -1.6), (e, -.2), (e + w, -1.6)), SKIN[0], .8)
    b = 2 * p['brow']; f.form(K((-11, -8 - b * .4), (-7, -9.6 - b), (-3, -7.6 + b * .3), (-3.4, -6 + b * .3), (-7, -7.6 - b)), WHITE, 2, .1); f.form(K((-1.4, -7.4 + b * .4), (4, -10 - b), (10, -9 - b * .4), (9.6, -7 - b * .4), (4, -7.8 - b), (-1, -5.8 + b * .4)), WHITE, 2, .1)
    f.form(K((-6, 0), (-12, 1), (-16.6, 4), (-16.4, 7.4), (-12, 8), (-7, 5.4)), SKIN, 3, .10); q = K((-14.6, 5.4))[0]; f.orb(q[0], q[1], 3.4, 3.2, NOSE, .24); f.slab([(q[0] - 1.8, q[1] + 2.4), (q[0] + 1.4, q[1] + 2.4), (q[0] - .4, q[1] + 2.4 + 8 * p['icicle'])], ICE, .86, .2) if p['icicle'] > .1 else None
    # hair the draught combed once, and a scholar's cap with snow on it
    for a_, b_, c in (((9, -6), (21, -9), (10, -1)), ((9, -1), (22, -1.6), (10, 4)), ((8, 3), (19, 6), (7, 8))): f.slab(K(a_, b_, c), WHITE, .7, .3)
    f.form(K((-10, -7), (-12, -13), (-4, -19), (8, -19), (19, -13), (22, -6, 1), (13, -7), (4, -10), (-4, -9)), INKS, 6, .10); f.stroke(K((-9.6, -8), (-4, -10), (4, -11), (13, -8)), INKS[3], .7); f.form(K((-10, -14), (-3, -20.6), (8, -21), (17, -15), (10, -16), (3, -15), (-3, -16.4)), ICE, 3, .22); f.stroke(K((2, -20), (3, -24)), INKS[2], 1., True)
    if p['breath'] > .05: q = K((-19, 9))[0]; z = p['breath']; f.smoke([(q[0] - 5 * n * z - 2, q[1] - 1.4 * n, (2 + 1.3 * n) * min(1, z), 1.) for n in range(4)], WHITE, over=True, seed=3)
def leaf(f, p, P):                                                 # the page that turns: from the board up, as tall as a door
    dx, dy, bd = p['page']; A, B = (-52, -65), (-14, -50); L = lambda q, t: (q[0] + dx * t + bd * math.sin(math.pi * t), q[1] + dy * t); m = f.form(P(*[L(A, t / 6.) for t in range(7)], *[L(B, 1 - t / 6.) for t in range(7)]), PAPER, 4, .08, soft=False); f.leaf = m
    f.leaflines = []
    for n in range(9):
        t = .14 + n * .09; a, b_ = L((A[0] + 4, A[1] + 1.6), t), L((B[0] - 4 - 6 * ((n * 3) % 4 == 1), B[1] - 1.6), t); f.stroke(P(a, b_), INKS[2] if abs(dy) > 24 else INKS[1], .6, m); f.leaflines.append(P(a, b_))
    q = P(L((A[0] + 6, A[1] + 2.4), .87))[0]; f.flat((np.abs(X - q[0]) < 2.6) & (np.abs(Y - q[1] - 1) < 2.8) & m, NOSE[1])                                   # the capital, in red
def shell(f, p, P):                                                # the ice gets to the end of the line before he does
    k = p['cover']; top = -38 - 66 * k; pts = [(-20 * min(1, k * 2) - 8, -33), (-30 * min(1, k * 1.6) - 2, -40 - 26 * min(1, k * 1.4)), (-34 * min(1, max(0, k - .2) * 1.5), max(top, -86)), (-20, max(top - 4, -98)), (-6, top - 6), (8, top + 2), (20, top + 6), (30, top + 18), (34, -44), (31, -32)]; m = poly(P(*pts)); s = m & f.solid; lum = f.rgb.sum(-1) / 765.; i = np.clip(np.floor(.9 + lum * 3.6 + (BAYER - .5) * .8), 0, 4).astype(int); lit = f.lit & m; f.rgb[s] = np.array(ICE, np.uint8)[i[s]]; f.lit &= ~m; f.rgb[lit] = ICE[4]
    o = m & ~f.solid; v = relief(m, 8); f.ink(o, ICE, v + .02); e = m & ~(np.roll(m, 1, 0) & np.roll(m, -1, 0) & np.roll(m, 1, 1) & np.roll(m, -1, 1)); f.rgb[e] = ICE[4]
    for L in (((-22, -50), (-16, -66), (-20, -80)), ((14, -52), (22, -66), (18, -80)), ((-4, -46), (0, -56))): f.stroke(P(*L), ICE[5], .9, m)
def idle(i):
    t, b, l, l2, l3 = sway(i); w = min(1., i / 13.); up = ease((i - 14) / 2.) * (1 - ease((i - 20) / 2.5)); back = ease((i - 20) / 3.); sh = up * (.5 if i % 2 else -.5); jot = (0, -1.3, .5, -1.)[i % 4] * (i < 14)            # thirteen strokes, and then he warms his fingers so that he can feel the next thirteen
    hx_ = -34 + 13.5 * w - 13.5 * back; hy_ = -59.4 + 4.6 * w - 4.6 * back
    return figure(lean=.5 * l, dip=.5 * b, sh=(8, -68 - .5 * b), head=(-13 + .4 * l2 + sh - 1. * up, -77 - .4 * l + 1. * up, .02 * l2 + .05 * w * (1 - back) - .06 * up), h1=(hx_ - 1.5 * up, hy_ + jot - 9.5 * up), e1=(12 - .8 * up + .4 * l, -49 - 1.5 * up), pen=(-1.82 + .07 * jot - .5 * up, 1.), ln=max(.05, w * (1 - (i >= 21))), scarf=.35 * l3, roll=.3 * l3, breath=1. * up if i > 15 else 0., eyes={6: .4, 7: 0., 8: .5}.get(i, .9 - .5 * up), look=(-.9 + .8 * w * (1 - back), 1.3), brow=.5 * up, icicle=.65 + .55 * t, chips=((-29, -64 + 3.4 * i * i, 1.6),) if 1 <= i <= 4 else ())
AT = steps(BASE, None, dict(rot=.03, lean=2, head=(-14, -78, -.04), h1=(-40, -70), e1=(-8, -56), pen=(0, 0.), pend=(-22, -56, .30), look=(-1.7, .2), brow=-1., eyes=1., e2=(-10, -54), h2=(-33, -60)), dict(rot=.09, lean=6, head=(-12, -76, .06), over=0, sh=(9, -67), h1=(5, -99), e1=(21, -80), well=(-1, -106, .3), brow=-1.2, scarf=-1, jaw=.3, roll=-.6), dict(rot=.15, lean=10, head=(-11, -74, .10), sh=(10, -65), h1=(17, -98), e1=(28, -76), well=(12, -107, .7), jaw=.5, scarf=-1.6, roll=-1.2, chips=((44, -4, 2.), (30, -1, 1.6))),
    dict(x=-10, y=5, rot=-.10, lean=-9, head=(-18, -78, -.12), sh=(5, -69), h1=(-40, -92), e1=(-17, -82), well=(-66, -98, -.9), jaw=1., eyes=1.05, scarf=2.4, roll=1.4, icicle=0., chips=((-74, -70, 2.2), (-6, -14, 2.), (26, -10, 1.8), (6, -18, 1.6))), dict(x=-15, y=0, rot=-.07, lean=-15, dip=3, head=(-19, -75, -.18), h1=(-48, -55), e1=(-20, -59), well=None, jaw=1.1, scarf=3., roll=1.8, chips=((-74, -58, 2.2), (-16, -20, 2.), (38, -14, 1.8), (-60, -8, 1.8), (10, -26, 1.6))), dict(lean=-13, dip=2, rot=-.05, h1=(-45, -52), e1=(-19, -57), jaw=.6, scarf=.6, roll=-.4, chips=((-84, -30, 2.2), (-24, -1, 2.), (46, -1, 1.8), (-66, -1, 1.8))),
    dict(over=1, x=-9, rot=.04, lean=-4, dip=0, head=(-14, -76, -.02), sh=(8, -68), h1=(-16, -50), e1=(8, -46), jaw=.1, brow=-.3, eyes=.9, scarf=-1., roll=-.8, icicle=.2, chips=((-86, -1, 2.2),)), dict(x=-4, rot=-.02, lean=0, head=(-14, -77, .03), h1=(-42, -70), e1=(-8, -56), well=(-48, -69, .1), brow=.2, look=(-1.4, .8), scarf=.4, roll=.4, icicle=.4, chips=()), dict(x=-1, rot=.0, head=(-13, -77, 0.), h1=(-29, -60), e1=(6, -50), well=BASE['well'], pend=None, pen=(-1.9, 1.), e2=BASE['e2'], h2=BASE['h2'], look=(-1., 1.2), scarf=0., roll=0., ln=.05, icicle=.55))
def behind(f, draw):
    lit, light = f.lit.copy(), f.light.copy(); draw(); f.lit[f.solid] = lit[f.solid]; f.light[f.solid] = light[f.solid]
def splash(f, x, y, k, seed=3):                                    # ink that had been solid for forty winters
    rng = np.random.default_rng(seed); m = np.zeros((H, W), bool); an = np.arctan2(Y - y, X - x); d = np.hypot(X - x, (Y - y) * 1.1); m |= d < 15 * k * (.55 + .9 * noise(np.cos(an) * 3 + 7, np.sin(an) * 3 + seed, 5))
    for _ in range(11): a, q, z = rng.uniform(0, tau), rng.uniform(17, 34) * k, rng.uniform(1.4, 3.6); m |= np.hypot(X - x - math.cos(a) * q, Y - y - math.sin(a) * q * .8) < z
    for _ in range(5): a, q = x + rng.uniform(-13, 13) * k, rng.uniform(10, 26) * k; m |= (np.abs(X - a) < 1.2) & (Y > y) & (Y < y + q) | (np.hypot(X - a, Y - y - q) < 2)
    m &= ~f.solid & (Y < GROUND); f.ink(m, INKS, relief(m, 6) + .05)
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: behind(f, lambda: sweep(f, CX - 22, GROUND - 58, 62, 5.4, 3.9, 14, .9, VERSE))
    if i == 5: splash(f, CX - 116, GROUND - 40, 1.); f.glow(blast(CX - 116, GROUND - 40, 15, .95, 4), VERSE); dust(f, CX - 12, GROUND - 1, 11, 66, 1., 2, WHITE); f.air &= Y < GROUND + 1
    if i == 6: splash(f, CX - 118, GROUND - 34, 1.12); f.glow(blast(CX - 117, GROUND - 36, 10, .5, 6), VERSE); dust(f, CX - 12, GROUND - 2, 11, 72, .6, 2, WHITE); f.air &= Y < GROUND + 1
    if i == 7: splash(f, CX - 118, GROUND - 18, .72)
    return f
CT = steps(BASE, None, dict(h1=(-24, -66), e1=(10, -52), pen=(-2.5, 1.), head=(-14, -77, .05), look=(-1.4, .6), brow=.6, ln=1.), dict(h1=(-4, -58), e1=(16, -52), pen=(0, 0.), pend=(-30, -57, .30), page=(20, -22, 8.), head=(-11, -79, .08), look=(-.2, 1.8), lean=2), dict(over=0, h1=(2, -92), e1=(20, -70), page=(6, -48, 14.), head=(-10, -79, .14), look=(-1., -.6), brow=.9, lean=4, scarf=.8, roll=.6), dict(h1=(-26, -92), e1=(8, -74), page=(-6, -62, 4.), pen=(-2.5, 1.), pend=None, head=(-11, -78, .10), look=(-1.7, -.6), lean=3), dict(h1=(-34, -80), page=(-8, -62, -4.), look=(-1.7, .2), brow=-.4, scarf=-.4), dict(over=0, h1=(-26, -72), page=(-6, -63, -1.), look=(-1.6, .8), e1=(8, -64)), dict(over=1, h1=(-36, -62), page=(-9, -61, -5.), look=(-1.6, 1.2), e1=(6, -58), scarf=.4), dict(h1=(-26, -62), page=(-20, -50, -12.), pen=(-1.9, 1.), brow=.8, look=(-1.7, 0.), lean=1, roll=-.8), dict(h1=(-26, -58), e1=(12, -49), page=(-32, -20, -10.), head=(-13, -77, .02), roll=1.2, brow=.4, lean=0), dict(page=None, h1=(-32, -59), look=(-1., 1.2), ln=.05, brow=.1, roll=-.4, scarf=0.), None)
SIGNS = (((0, 0), (1, 1), (2, 0), (1, 2), (1, 3)), ((0, 0), (0, 1), (0, 2), (1, 2), (2, 1), (2, 2), (2, 3)), ((1, 0), (0, 1), (1, 1), (2, 1), (1, 2), (1, 3)), ((0, 0), (1, 0), (2, 0), (2, 1), (1, 2), (0, 3), (1, 3), (2, 3)), ((0, 1), (1, 0), (2, 1), (2, 2), (1, 3), (0, 2)))              # an alphabet that is nobody's
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:
        k = {4: .55, 5: .8, 6: 1., 7: .95, 8: .55}[i]; done = {4: 2, 5: 5, 6: 7, 7: 9, 8: 9}[i]
        for n, L in enumerate(f.leaflines[::-1][:done]): f.glow(np.where(tube(L, (.7, .7), 30)[0] & f.leaf & (np.sin(X * 1.9 + n * 2) > -.75), k * (.98 - .05 * n), 0), VERSE)
        e = grow(grow(f.leaf)) & ~grow(f.solid); f.glow(np.where(e, k * .8, 0), VERSE)
        for n in range(13):                                        # and what he copies does not stay on the paper
            u = ((i - 4) * .14 + n * .29) % 1.; x, y = round(CX - 62 - 40 * u - 14 * ((n * n * .31) % 1)), round(GROUND - 52 - 78 * ((n * .618) % 1) - 8 * math.sin(u * 6 + n)); m = np.zeros((H, W), bool)
            for a, b in SIGNS[n % 5]: m[y + b, x + a] = True
            f.glow(np.where(m & ~f.solid, k * (1.1 - .7 * u), 0), VERSE)
    return f
HT = steps(BASE, dict(x=4, rot=.08, lean=13, dip=-1, head=(-8, -77, .30), sh=(8, -68), jaw=1., eyes=1., brow=1.4, look=(0, 0), h1=(-26, -72), e1=(6, -60), pen=(-2.4, 1.), h2=(-34, -72), e2=(-14, -64), well=(-48, -71, .3), scarf=-2, roll=-1.4, icicle=0., crack=.3, chips=((-44, -52, 2.4), (-36, -76, 1.8), (36, -60, 2.))), dict(x=8, rot=.14, lean=18, head=(-5, -76, .42), jaw=1.2, h1=(-22, -80), h2=(-28, -80), well=(-46, -76, .5), scarf=-3, roll=-2., chips=((-56, -60, 2.4), (-46, -84, 1.8), (48, -56, 2.), (-50, -14, 1.8))), dict(x=7, rot=-.05, lean=3, head=(-13, -76, .02), jaw=.5, brow=.6, h1=(-30, -57), e1=(10, -50), pen=(-1.6, 1.), h2=(-39, -62), e2=(-14, -56), well=(-49, -68, -.2), scarf=2., roll=1.6, blot=.7, look=(-1.2, 1.), chips=((-66, -34, 2.4), (-56, -50, 1.8), (56, -20, 2.), (-58, -1, 1.8))), dict(x=4, rot=.02, lean=0, head=(-13, -78, .10), jaw=.9, brow=1.6, eyes=1.1, look=(-1.5, 1.9), h1=(-24, -66), pen=(-2.3, 1.), well=(-49, -67, 0.), scarf=-.8, roll=-.6, blot=1., chips=((-74, -1, 2.4), (-64, -1, 1.8), (60, -1, 2.))), dict(x=2, rot=0., head=(-14, -77, .02), jaw=.2, brow=-1.2, eyes=.8, h1=(-29, -60), pen=(-1.9, 1.), scarf=.3, roll=.2, blot=1., crack=.15, icicle=.2, chips=()), dict(x=0, brow=-.6, blot=.6, crack=0., icicle=.4, h1=(-32, -59), jaw=.1, look=(-1., 1.3)), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
# the ice gets to the end of the line before he does. Only the hand with the pen is left outside, and it almost finishes
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], blot=0., crack=0., chips=(), icicle=.6), dict(BASE, x=5, cover=.12, look=(1.4, 1.8), brow=1.2, eyes=1.05, head=(-13, -78, .08), ln=.2, h1=(-31, -58)), dict(cover=.32, brow=-1., eyes=1., look=(-1., 1.4), head=(-14, -76, .0), ln=.4, h1=(-28, -58), pen=(-1.7, 1.), jaw=.3), dict(cover=.52, ln=.55, h1=(-26, -57), pen=(-1.95, 1.), head=(-14, -76, -.03)), dict(cover=.74, ln=.7, h1=(-24, -57), pen=(-1.7, 1.), eyes=.9), dict(cover=.92, ln=.8, h1=(-23, -56), pen=(-1.9, 1.), eyes=.7, brow=-.4, jaw=.1), dict(cover=1., ln=.88, h1=(-22, -56), eyes=.4, brow=.2, pen=(-1.8, 1.)), dict(pen=(0, 0.), pend=(-44, -34, 1.2), eyes=0.), dict(pend=(-60, -8, .3), crack=.5), dict(pend=(-62, -2, .0), crack=1.), dict(crack=1.1), dict(crack=1.2))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if 4 <= i <= 8: sparks(f, [(CX + 8 + 34 * math.cos(n * 1.9 + i), GROUND - 48 - 62 * (i - 3) / 6 + 7 * math.sin(n * 2.7 + i), 1.1 if n % 2 else .8) for n in range(8)], WHITE)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'grimoire', VERSE, ICE
