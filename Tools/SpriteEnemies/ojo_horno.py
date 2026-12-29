"""Mirilla del Horno: a village oven that has been watching the bread for two hundred years and has never blinked at the right moment. The little door is its lid; the fire inside is its eye."""
import kit; CANVAS = (326, 196, 184, 176); kit.canvas(*CANVAS)
from kit import *
LIME = ramp('1e2038', '55607c', '93a4b4', 'c8d4d4', 'eef0e2', 'ffffff'); COBALT = ramp('0c1440', '1c3690', '3a68cc', '86b4f0'); CLAY = ramp('30101a', '702c22', 'b45630', 'e08a4c', 'f8c08a'); IRON = ramp('0a0a14', '22222e', '45465a', '787a90', 'b8bccc'); SOOT = ramp('0d0a14', '241e2c', '40384a'); LOG = ramp('240f10', '5a2c1c', '96562c', 'd0904c', 'f4cc8c'); MITT = ramp('40081c', '94182e', 'dc3e3c', 'ff8a68', 'ffd0ac'); EMBER = ramp('3c0a14', '9c1c14', 'e8541a', 'ffa02e', 'ffdc6c', 'fffbe0')
PALETTE = LIME + COBALT + CLAY + IRON + SOOT + LOG + MITT
#  door: how far the little door is swung open (0 shut, 1 wide); lid: how far its upper lid of soot falls; look: where the pupil goes; pup: how wide the pupil; bolt: the latch; hand: where the mitten is, from the feet; aim: the turn of the shovel; pipe: how the elbow of the chimney bends; legs: four logs (x, y each); jaw: the ash drawer; puff: what the chimney lets go; bread
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., door=1., lid=.10, look=(-3., .5), pup=1., bolt=0., hand=(43., -33.), aim=-1.36, pipe=(0., 0.), jaw=.2, legs=((-28., 0.), (-12., 0.), (14., 0.), (28., 0.)), heat=1., t=0., bread=1., shovel=1., bz=(0., 0., 0.))
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=70); P = lambda *L: [at(q) for q in L]; ux = X - CX - p['x']
    grime = noise(ux * .11 + 5, (Y - GROUND) * .11, 21) + .35 * noise(ux * .4, (Y - GROUND) * .4, 22)
    # it walks on its own firewood
    def log(k, lo):
        d = p['legs'][k]; x0 = (-28, -12, 14, 28)[k]; a, b = at((x0 * .86, -13)), (CX + d[0], min(GROUND, GROUND + d[1]) - 2.6); m, v, q, _ = tube([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), b], (5., 4.8, 5.), 24); f.part(m, LOG, v + lo + .22 * (noise((X - a[0]) * .9, Y * .12 + k, 7) - .5)); f.orb(b[0], b[1] + .4, 5., 2.4, LOG, .26 + lo); f.stroke([(b[0] - 2.4, b[1] + .6), (b[0] + 2.4, b[1] + .4)], LOG[1], .5)
    log(3, -.18); log(1, -.16)
    # the chimney has become an arm: pipe, elbow, pipe, and at the end an oven mitten
    hx_, hy = CX + p['hand'][0], GROUND + p['hand'][1]; e = p['pipe']; A = P((15, -60), (20, -77 - e[1])); el = (A[1][0] + 9 + e[0], A[1][1] - 3 - e[1] * .5)
    def shovel():
        if p['shovel'] < .5: return
        c, s = math.cos(p['aim']), math.sin(p['aim']); S = lambda *L: [(hx_ + u * c - v * s, hy + u * s + v * c) + tuple(z) for u, v, *z in L]; f.limb(S((-20, 0), (10, .4), (44, 0)), (1.7, 1.8, 1.9), LOG, .12, n=50)
        m = f.form(S((42, -2.4), (46, -8.4), (54, -10.6), (66, -10), (72, -7, 1), (72, 7, 1), (66, 10), (54, 10.6), (46, 8.4), (42, 2.4)), LOG, 4, .06, add=.16 * (noise(((X - hx_) * -s + (Y - hy) * c) * .8, ((X - hx_) * c + (Y - hy) * s) * .08, 3) - .5)); f.ink(m & (noise(X * .3, Y * .3, 8) > .74), SOOT, .7); f.stroke(S((50, -6), (66, -6)), LOG[1], .5, m); f.stroke(S((50, 1), (68, 1)), LOG[1], .5, m)
        if p['bread'] > .5:
            z = p['bz']; q = S((59 + z[0], 0))[0]; g = p['aim'] + z[2]; nx, ny = (-math.sin(p['aim']), math.cos(p['aim'])); sd = 1 if ny < 0 else -1; q = (q[0] + nx * 1 * sd, q[1] + ny * 1 * sd - z[1]); loaf(q[0], q[1], g)
    def loaf(x, y, g, burnt=0.):
        c, s = math.cos(g), math.sin(g); u, v = (X - x) * c + (Y - y) * s, -(X - x) * s + (Y - y) * c; m = np.hypot(u / 9.4, v / 8.6) < 1; f.part(m, CLAY, relief(m, 6) + .06 - .5 * burnt)
        for a_ in (.8, -.8): f.stroke([(x + 5.4 * math.cos(g + a_), y + 5 * math.sin(g + a_)), (x - 5.4 * math.cos(g + a_), y - 5 * math.sin(g + a_))], CLAY[4], 1.1, m); f.stroke([(x + 5.4 * math.cos(g + a_) + .9, y + 5 * math.sin(g + a_) + 1.2), (x - 5.4 * math.cos(g + a_) + .9, y - 5 * math.sin(g + a_) + 1.2)], CLAY[1], .5, m)
    f.loaf = loaf; back = p['hand'][0] > 20
    def arm():
        C = [A[0], A[1], el, ((el[0] + hx_) / 2 + (5 if back else 1), (el[1] + hy) / 2 - 1), (hx_, hy)]; m, v, q, _ = tube(C, (5.4, 5.6, 5.6, 5., 4.4), 70); f.part(m, IRON, v + .02 + .10 * (noise(X * .3, Y * .3, 2) - .5))
        for k in (.12, .30, .52, .74): z, z2 = curve(C, k), curve(C, k + .02); u, w = z2[0] - z[0], z2[1] - z[1]; h = math.hypot(u, w) or 1; f.limb([(z[0] - w / h * 6, z[1] + u / h * 6), (z[0], z[1]), (z[0] + w / h * 6, z[1] - u / h * 6)], (1.4, 1.6, 1.4), IRON, .24, n=12)
    def mitten():
        c, s = math.cos(p['aim']), math.sin(p['aim']); sd = 1 if c > -.2 else -1; S = lambda *L: [(hx_ + u * c - v * s * sd, hy + u * s + v * c * sd) + tuple(z) for u, v, *z in L]; m = f.form(S((-9, -5), (-8, -9.4), (0, -10.4), (8, -8.6), (11, -2), (8.4, 4), (0, 6), (-8, 5)), MITT, 5, .08); qx, qy = (X - hx_) * c + (Y - hy) * s, -(X - hx_) * s + (Y - hy) * c; f.flat(m & (np.hypot((qx + qy + 40) % 6 - 3, (qx - qy + 40) % 6 - 3) < .9), MITT[1]); f.stroke(S((-8.6, -6.6), (-8, 3)), MITT[4], 1., m); f.form(S((2, 2), (5, 7.6), (10, 6.4), (10.6, 2), (6, -.4)), MITT, 3, .16)
    if back: shovel(); arm(); mitten()
    # the dome: limewash over limewash, two hundred springs of it
    D = P((-38, -10, 1), (-38.6, -22), (-37, -38), (-31, -53), (-19, -65), (-2, -70), (15, -67), (29, -56), (37, -40), (39, -22), (38.6, -10, 1)); m = ring(D); f.part(m, LIME, relief(m, 17) - .02 + .10 * (noise(ux * .22, (Y - GROUND) * .22, 4) - .5)); dome = m
    f.ink(m & (grime > 1.02), CLAY, relief(m, 14) + .06, .4); f.stroke(P((-31, -44), (-25, -54), (-15, -62)), LIME[5], 1.1, m)
    f.stroke(P((17, -58), (14, -52), (20, -47), (18, -39), (25, -33), (23, -27)), LIME[1], .7, m); f.stroke(P((20, -47), (27, -46)), LIME[1], .6, m)
    # a skirting of cobalt, with its line, and the slab of brick it sits on
    m2 = dome & (Y > at((0, -18.4))[1]); f.ink(m2, COBALT, .60 - .011 * ux + .12 * (noise(ux * .3, Y * .3, 5) - .5)); f.stroke(P((-38, -20.6), (0, -20.6), (39, -20.6)), COBALT[2], .7, dome); [f.flat((np.abs(X - q[0]) + np.abs(Y - q[1]) < 1.8) & dome, LIME[4]) for q in P(*[(x, -14.6) for x in (-32, -24, 25, 32)])]
    S0 = P((-41, -13, 1), (41, -13, 1), (42, -6, 1), (-42, -6, 1)); m = ring(S0); f.part(m, CLAY, .62 - .008 * ux - .10 * (Y > at((0, -9.4))[1]) + .18 * (noise(np.floor((ux + 4 * (Y > at((0, -9.4))[1])) / 9), Y * 0, 6) - .5)); f.stroke(P((-41, -9.4), (41, -9.4)), CLAY[0], .6, m)
    for k in range(10): f.stroke(P((-40 + 9 * k, -13), (-40 + 9 * k, -9.6)), CLAY[0], .55, m); f.stroke(P((-36 + 9 * k, -9.2), (-36 + 9 * k, -6)), CLAY[0], .55, m)
    # a little roof of tiles, where the chimney leaves
    for k in range(4): x = 6.4 + 5.4 * k; h = 2.2 * k; f.form(P((x - 3.4, -61 + h), (x - 2.8, -69.6 + h * .9), (x, -71.4 + h * .9), (x + 2.8, -69.4 + h * .9), (x + 3.4, -60.4 + h), (x, -58.6 + h)), CLAY, 2.4, .12 - .05 * k)
    # the mouth of the oven: an arch of brick, black from so much smoke, and all of it eye
    ex, ey = -9., -36.; arch = lambda g: [(ex - 18.4 - g, -20.6 + g * .5, 1), (ex - 18.4 - g, ey - 1), (ex - 13.6 - g * .8, ey - 11.6 - g * .7), (ex, ey - 16.6 - g), (ex + 13.6 + g * .8, ey - 11.6 - g * .7), (ex + 18.4 + g, ey - 1), (ex + 18.4 + g, -20.6 + g * .5, 1)]
    sm = ring(P(*[(x, y - 4 * (y < -40), *z) for x, y, *z in arch(7)])) & dome; f.ink(sm & (noise(ux * .2, Y * .2, 9) > .34 + .018 * (at((0, -56))[1] - Y + 14) * 0), LIME, .42 + .2 * (noise(ux * .3, Y * .3, 10) - .5), .7)
    br = ring(P(*arch(4.6))) & dome; an = np.arctan2(Y - at((ex, ey))[1], X - at((ex, ey))[0]); low_ = Y > at((ex, ey))[1]; f.part(br, CLAY, relief(br, 4) + .02 - .1 * (X > at((ex, ey))[0])); f.flat(br & np.where(low_, np.abs((Y - at((0, ey))[1]) % 6 - 3) < .5, np.abs((an * 6.4) % 2 - 1) < .11), CLAY[0])
    pit = ring(P(*arch(0))); f.flat(pit, SOOT[0]); q = at((ex, ey + .6)); lk = p['look']; hot = p['heat']
    if p['door'] > .08:
        e_ = np.hypot((X - q[0]) / 16.6, (Y - q[1]) / 14.4); ball_ = (e_ < 1) & pit; top = at((ex, ey - 14.6 + 29 * min(1, p['lid'])))[1]; seen = ball_ & (Y > top + .010 * (X - q[0]) ** 2 * (1 - 2 * p['lid']) + .10 * (X - q[0]))
        gx, gy = q[0] + lk[0] * 1.6, q[1] + lk[1] * 1.4; r = np.hypot(X - gx, Y - gy); a_ = np.arctan2(Y - gy, X - gx); ir = 10.4 + 1.5 * noise(np.cos(a_) * 4 + 9, np.sin(a_) * 4 - p['t'] * 3, 12)
        f.glow(np.where(seen, np.where(r < ir, (.42 + .34 * (1 - r / ir) + .24 * noise(a_ * 3.2, r * .16 - p['t'] * 5, 13)) * (.55 + .5 * hot), (.98 - .30 * e_ ** 3) * min(1, .4 + .7 * hot)), 0), EMBER)
        f.lit &= ~(ball_ & (np.abs(r - ir) < .8)); f.rgb[ball_ & (np.abs(r - ir) < .8)] = CLAY[0]
        w_ = 2.7 * p['pup']; pu = ((np.abs(X - gx) / w_) ** 1.4 + (np.abs(Y - gy) / 8.4) ** 1.7 < 1) & seen; f.flat(pu, SOOT[0]); f.glow(np.where((np.hypot(X - gx + 4.4, Y - gy + 4.6) < 1.7) & seen, 1., 0), EMBER)
        for k in range(5): z = at((ex - 12.6 + 6.3 * k, ey - 15.4 + 1.2 * abs(k - 2) + 29 * min(1, p['lid']) * .92)); z = (z[0], max(z[1], at((ex, ey - 15.4))[1])); f.form([(z[0] - 3.6, z[1] - 4), (z[0] - 2, z[1] + 1.8), (z[0] - .8, z[1] + 5 + (k % 2)), (z[0] + 1.6, z[1] + 1.8), (z[0] + 3.6, z[1] - 4)], SOOT, 2, .10, cut=pit)
    # the ash drawer: it is how it talks
    j = p['jaw']; m = f.slab(P((ex - 12, -19), (ex + 13, -19), (ex + 13, -7.6), (ex - 12, -7.6)), IRON, .10); D2 = P((ex - 11, -18 + 5.4 * j), (ex + 12, -18 + 5.4 * j), (ex + 12.6 + j, -8 + 5.6 * j), (ex - 12 - 1.4 * j, -8 + 5.6 * j))
    if j > .12: f.glow(poly(P((ex - 10.6, -18.4), (ex + 11.6, -18.4), (ex + 11.6, -17.4 + 5.4 * j), (ex - 10.6, -17.4 + 5.4 * j))) * (.36 + .4 * noise(X * .5, Y * .4 + p['t'] * 9, 6)) * min(1, hot), EMBER)
    m = f.slab(D2, IRON, .62, .16, .2); [f.stroke([(D2[0][0] + (D2[1][0] - D2[0][0]) * u, D2[0][1] + 1.6), (D2[3][0] + (D2[2][0] - D2[3][0]) * u, D2[3][1] - 1.4)], IRON[0], .8, m) for u in (.14, .28, .72, .86)]; z = ((D2[0][0] + D2[2][0]) / 2, (D2[0][1] + D2[2][1]) / 2); f.orb(z[0], z[1], 2.8, 2.6, CLAY, .2)
    # the little door, with its hinges on the side of her left hand, and a latch
    d = p['door'] * .80; ca = math.cos(d * 2.5); hg = ex - 19; W2 = 38 * ca; th = 2.4 * math.sin(d * 2.5); DL = lambda u, y: at((hg + W2 * u, y - 3.4 * math.sin(d * 2.5) * u)); prof = [(0, -20.4), (0, ey - 1), (.13, ey - 11.6), (.5, ey - 16.8), (.87, ey - 11.6), (1, ey - 1), (1, -20.4)]
    L = [DL(*z) for z in prof]
    if abs(ca) > .06:
        ed = [(x - th * (1 if ca > 0 else -1) * .8, y + .4) for x, y in L]; f.part(ring([(*ed[0], 1), *ed[1:-1], (*ed[-1], 1)]), IRON, .24); m = ring([(*L[0], 1), *L[1:-1], (*L[-1], 1)]); inside = ca < 0; f.part(m, SOOT if inside else IRON, relief(m, 4) + (.10 if inside else .02) + .16 * (noise(X * .3, Y * .3, 14) - .5))
        if inside: w_ = 1.05 - np.hypot((X - q[0]) / 40, (Y - q[1]) / 26); f.ink(m & (w_ > .10), CLAY[:4], np.clip(w_, 0, 1) * 1.25 * min(1, hot), .8)
        for y in (ey + 9, ey - 8): f.limb([DL(0, y), DL(.4, y - .4), DL(.8, y)], (2., 1.7, 1.2), IRON, .22, n=20); z = DL(.04, y); f.orb(z[0], z[1], 2.4, 2.8, IRON, .2)
        if not inside and ca > .5:                                     # from outside it has a hole, to look through when it is shut: the peephole
            z = DL(.5, ey - 1); f.orb(z[0], z[1], 9.4 * ca, 9.2, CLAY, .02); f.flat(np.hypot((X - z[0]) / (7. * ca), (Y - z[1]) / 6.8) < 1, SOOT[0]); f.eye(z[0], z[1], 6.4 * ca, 6., EMBER, 1.05 - p['lid'], .12, SOOT[0], look=(lk[0] * .5, lk[1] * .5)); f.flat((np.hypot((X - z[0] - lk[0] * .5) / 1.3, (Y - z[1] - lk[1] * .5) / 3.) < 1) & (p['lid'] < .7), SOOT[0]); [f.flat(np.hypot(X - z[0] - 8.2 * ca * math.cos(g), Y - z[1] - 8 * math.sin(g)) < .9, CLAY[0]) for g in np.arange(6) * tau / 6]
        if not inside: z = DL(.94, ey + 1); f.orb(z[0], z[1], 2.6, 2.6, CLAY, .24)
        if p['bolt'] > .05: b0, b1 = DL(.62, ey + 11), at((ex + 21.5 * p['bolt'] + 8 * (1 - p['bolt']), ey + 11)); f.limb([b0, ((b0[0] + b1[0]) / 2, (b0[1] + b1[1]) / 2), b1], (2.6, 2.6, 2.6), LOG, .16, n=20)
    log(2, -.02); log(0, .06)
    if not back: arm(); shovel(); mitten()
    f.p = p; f.eyeat = q; f.el = el; f.hand = (hx_, hy); return f
def embers(f, n, x, y, w, h, k, r=EMBER): sparks(f, [(x + ((j * 37 + 11) % 100) / 100 * w - w / 2, y - (((j * 53) % 100) / 100 + k * (.6 + .1 * (j % 4))) % 1. * h, 1.15 if j % 3 else .8) for j in range(n)], r)
def idle(i):
    t, b, l, l2, l3 = sway(i); g = {10: .3, 11: .8, 12: 1., 13: 1., 14: 1., 15: .8, 16: .3}.get(i, 0.)                         # it looks her over: one side, then the other, to see how she is coming along
    f = figure(sq=1 + .012 * b, wide=1 - .008 * b, lean=.7 * l - 1.6 * g, door=1 - .10 * max(0, l2) - .05 * g, lid={4: .5, 5: 1., 6: .5}.get(i, .10 + .16 * g), look=(-3. + 6.4 * g if 10 <= i <= 16 else -3 + .4 * l2, .5 + .5 * g), pup=1 + .12 * l - .35 * g, hand=(43 + .8 * l2, -33 - 1.4 * b), aim=-1.36 + .035 * l3, pipe=(.8 * l2, 1.2 * b), jaw=.2 + .14 * max(0, l3), heat=1 + .06 * l2, t=t)
    embers(f, 3, CX - 30, GROUND - 58, 24, 26, t * 2); return f
ZERO = idle(0).p
AT = steps(ZERO, None, dict(lean=4, sq=.97, hand=(47, -28), aim=-1.0, lid=.3, pipe=(3, -2), t=.1, door=.95), dict(lean=9, sq=.94, wide=1.03, x=3, hand=(56, -38), aim=-.72, lid=.42, pup=.7, pipe=(9, 2), jaw=.05, t=.2, door=.9), dict(lean=12, sq=.96, wide=1.01, x=5, hand=(58, -62), aim=-.92, lid=.45, pup=.55, pipe=(14, 8), t=.3, legs=((-30, 6), (-12, 0), (16, 0), (31, 0)), door=.85), dict(lean=-7, sq=1.05, wide=.97, x=-16, y=6, hand=(-10, -104), aim=-2.25, bread=1., lid=0., pup=1.2, look=(-4, 0), pipe=(-6, 14), jaw=.9, door=1.05, t=.4, legs=((-48, 7), (-32, 5), (-1, 4), (13, 7))), dict(lean=-12, sq=.93, wide=1.05, x=-26, y=0, hand=(-54, -82), aim=-3.74, bread=0., lid=.2, look=(-4, 1.4), pipe=(-30, 9), jaw=1., t=.5, door=1., legs=((-58, 0), (-40, 0), (-12, 0), (3, 0))), dict(lean=-9, sq=.97, wide=1.02, hand=(-54, -76), aim=-3.30, pipe=(-28, 12), look=(-3.6, -2.4), lid=.05, jaw=.6, t=.6), dict(lean=-2, sq=1.01, wide=1., x=-19, hand=(-32, -88), aim=-2.60, pipe=(-18, 12), look=(-2, -3.4), jaw=.3, t=.7, legs=((-48, 3), (-32, 0), (-8, 0), (7, 3))), dict(lean=3, x=-9, hand=(28, -68), aim=-1.72, pipe=(4, 6), look=(1, -3.2), t=.8, legs=((-36, 0), (-20, 3), (6, 3), (19, 0))), dict(lean=1, sq=.98, x=-1, hand=(42, -30), aim=-1.30, bread=1., look=(-2.4, .5), pipe=(1, 0), lid=.12, jaw=.2, t=.9, legs=ZERO['legs']))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 5:                                                        # flat, with all the wood; and then over she goes
        f.glow(blast(CX - 112, GROUND - 38, 22, 1.15, 5) * ~f.solid, EMBER); sweep(f, CX - 34, GROUND - 52, 84, -.6 - math.pi / 2 + .4, -math.pi + .12, 22, .9, EMBER); f.lit &= ~(f.solid & (np.hypot(X - CX + 34, Y - GROUND + 52) > 52) & (X < CX - 74)); dust(f, CX - 60, GROUND - 1, 9, 48, 1., 3); embers(f, 7, CX - 112, GROUND - 14, 44, 50, .2); f.loaf(CX - 92, GROUND - 80, -.6)
    if i == 6: f.loaf(CX - 78, GROUND - 116, -2.2); embers(f, 6, CX - 112, GROUND - 24, 54, 56, .5); dust(f, CX - 60, GROUND - 2, 9, 54, .6, 3); f.glow(blast(CX - 112, GROUND - 44, 15, .6, 7) * ~f.solid, EMBER)
    if i == 7: f.loaf(CX - 34, GROUND - 138, -4.2)
    if i == 8: f.loaf(CX + 18, GROUND - 124, -5.8)
    return f
CT = steps(ZERO, None, dict(lid=0., pup=1.3, look=(-3, 0), sq=1.02, jaw=.5, t=.1), dict(door=.92, lid=.1, pup=.8, lean=1, sq=.99, hand=(44, -32), t=.2), dict(door=.42, lid=.2, lean=2, sq=.98, pup=.6, hand=(45, -30), aim=-1.26, t=.3, jaw=.1), dict(door=0., lid=0., lean=-1, sq=.90, wide=1.05, bolt=0., hand=(44, -28), aim=-1.42, pipe=(0, -4), look=(-3, 0), jaw=0., t=.4), dict(sq=.98, wide=1.02, bolt=1., lean=0, hand=(43, -31), aim=-1.34, pipe=(0, 0), heat=1.15, t=.5), dict(sq=1.02, wide=1.01, look=(3.4, .4), t=.6, heat=1.2), dict(sq=1.03, look=(3.4, .4), t=.7), dict(sq=1.02, look=(-3, .4), t=.8), dict(sq=1., wide=1., bolt=.1, t=.88, heat=1.05), dict(door=.6, bolt=0., lid=.1, pup=.9, t=.95, heat=1., jaw=.1, look=(-3, .5)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i == 4: dust(f, CX, GROUND - 1, 10, 48, 1., 5); embers(f, 8, CX - 9, GROUND - 24, 62, 44, .3)
    if 5 <= i <= 9:                                                # shut, and hotter than ever: the light gets out by every crack
        k = i - 5; q = (np.hypot((X - f.eyeat[0]) / 20.6, (Y - f.eyeat[1]) / 18.4)); g = (np.abs(q - 1) < .055) & (Y < f.eyeat[1] + 14) | (np.abs(Y - f.eyeat[1] - 15) < .9) & (np.abs(X - f.eyeat[0]) < 19); f.glow(np.where(g & f.solid, (.86 - .10 * abs(k - 2)) * (.7 + .5 * noise(X * .3, Y * .3 + k, 7)), 0), EMBER)
        e = grow(grow(grow(f.solid))) & ~grow(f.solid) & (Y < GROUND - 14) & (X < CX + 36); f.glow(np.where(e & (noise(X * .2 + i, Y * .16 + i * .8, 5) > .42), .52 - .07 * abs(k - 2), 0), EMBER); embers(f, 10, CX - 4, GROUND - 40, 92, 62, .22 * k)
    return f
HT = steps(ZERO, dict(x=7, lean=11, sq=.97, door=.55, lid=.8, look=(-1, 2), pup=.4, hand=(52, -44), aim=-.85, bz=(4., 8., .5), pipe=(4, 6), jaw=.9, legs=((-20, 7), (-4, 0), (22, 0), (37, 0)), heat=1.2, t=.1), dict(x=12, lean=14, door=.35, lid=.9, hand=(58, -48), aim=-.7, bz=(6., 17., 1.1), pipe=(7, 9), legs=((-14, 11), (0, 3), (28, 0), (43, 0)), t=.2), dict(x=11, lean=2, sq=.92, wide=1.05, door=1.12, lid=.35, pup=1.4, look=(-3, 1), hand=(53, -28), aim=-1.3, bz=(3., 11., 1.6), pipe=(1, -4), jaw=.4, legs=((-17, 0), (-1, 0), (25, 0), (39, 0)), t=.35), dict(x=7, lean=-3, sq=.98, wide=1.02, door=.92, lid=.4, pup=.6, hand=(48, -33), aim=-1.26, bz=(0., 0., .2), pipe=(0, 0), jaw=.1, legs=((-22, 3), (-6, 0), (20, 0), (34, 3)), t=.5), dict(x=3, lean=1, sq=1.01, wide=1., door=1.04, lid=.3, pup=.7, hand=(45, -35), aim=-1.16, bz=(0., 0., 0.), legs=((-26, 0), (-10, 3), (16, 3), (30, 0)), t=.7, look=(-3.2, .6)), dict(x=1, lean=0, sq=.99, door=.98, lid=.2, pup=.9, hand=(43, -33), aim=-1.34, legs=ZERO['legs'], t=.88, heat=1.), None)
def hurt(i):
    if i == 6: return idle(0)
    f = figure(**HT[i])
    if i < 3: embers(f, 8, CX - 30, GROUND - 30, 70, 60, .2 + .2 * i)
    return f
DT = steps(ZERO, dict(HT[0]), dict(HT[1]), dict(x=10, lean=0, sq=.97, door=1.1, lid=0., pup=1.7, look=(-1, 0), hand=(54, -44), aim=-1.0, bz=(0., 0., 0.), pipe=(3, 4), jaw=.8, legs=((-18, 0), (-2, 0), (24, 0), (38, 0)), heat=.95, t=.3), dict(lean=-2, pup=2.2, heat=.8, hand=(57, -32), aim=-.6, pipe=(5, -4), t=.4), dict(lean=2, sq=.96, pup=2.7, heat=.62, hand=(59, -20), aim=-.24, bread=0., pipe=(7, -10), t=.5, lid=.12, legs=((-23, 0), (-6, 0), (28, 0), (42, 0))), dict(lean=1, sq=.94, wide=1.03, y=-3, pup=3.1, heat=.46, hand=(58, -9), aim=-.03, pipe=(9, -15), t=.6, lid=.25, door=.9, legs=((-30, 0), (-12, 0), (34, 0), (49, 0)), jaw=.6), dict(y=-6, sq=.90, wide=1.06, lean=0, pup=3.4, heat=.32, hand=(58, -7), aim=.0, pipe=(10, -18), t=.7, lid=.42, door=.72, legs=((-38, 0), (-18, 0), (40, 0), (56, 0)), jaw=.4), dict(y=-6, heat=.2, lid=.6, door=.5, t=.8, jaw=.2), dict(heat=.12, lid=.74, door=.30, t=.9), dict(heat=.06, lid=.95, door=.12, t=1.), dict(heat=0., lid=1.1, door=.03, t=1.1, jaw=0.))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)]); L = {4: (120, -40, .8), 5: (124, -22, 2.), 6: (126, -9.4, 3.2), 7: (119, -9.4, 2.3), 8: (113, -9.4, 1.6), 9: (110, -9.4, 1.3)}.get(min(i, 9))
    if i >= 4: f.loaf(CX + L[0], GROUND + L[1], L[2], .16)
    if i in (6, 7): dust(f, CX + 6, GROUND - 1, 10, 48, 1.1 if i == 6 else .65, 6)
    if i >= 8: k = i - 8; f.smoke([(CX - 6 + (2 + 1.2 * j) * math.sin(j * .9 - k * .8), GROUND - 60 - 6.6 * j - 2 * k, (2 + .7 * j) * (1 - .10 * k), .95) for j in range(7)], SMOKE, seed=2)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'furnace', EMBER, CLAY
