"""Tiburón de Aljibe: the well is much too small for him. He has tied his napkin on, just in case."""
import kit; CANVAS = (260, 152, 160, 132); kit.canvas(*CANVAS)
from kit import *
HIDE = ramp('0c1220', '22303f', '3b5266', '5c7c8e', '8fb0b6', 'd2e8e0'); PALE = ramp('4a4a62', '8e8c9c', 'cac8c4', 'f4f0e2'); GUM = ramp('28060f', '741828', 'c23844', 'f08878'); RED = ramp('4c0c1c', 'a02234', 'e04a44'); STONE = ramp('191520', '3a3240', '655860', '94826f', 'c2ae8a'); MOSS = ramp('10241c', '2c5a2c', '6a9a3a'); WATER = ramp('08202e', '10424f', '1f7078', '5cb8ac', 'd0f4e0'); EYE = ramp('5a2a08', 'c8761a', 'ffc840', 'fff8c8'); WAKE = ramp('0e4a5a', '2a9aa0', '7ce4d0', 'e8fff4')
PALETTE = HIDE + PALE + GUM + RED + STONE + MOSS + WATER
WX, WY, WR, WH = CX + 6., GROUND - 15., 43., 7.                    # the mouth of the well: middle and radii of the water
#  sp: his body from the water to the nape; w: how thick; head: the middle of the skull and how much the snout is up; f1, f2: tips of the near and the far fin (f1: also where it bends); dors: how much the back fin stands, and its lean; tail: where the tail comes out (x, y, turn); bib: how the napkin flies; lone: (x, y, size) only his fin is seen
BASE = dict(sp=((14., -8.), (19., -30.), (14., -50.), (2., -64.)), w=(19., 19.5, 18.5, 16.), head=(-9., -67., .04), jaw=.22, eyes=.9, brow=.4, f1=((-7., -29.), (-25., -13.)), f2=(-41., -22.), dors=1., tail=(41., -14., 0.), bib=0., wave=0., drops=(), lone=None, tongue_=0., cross=0., shroud=0.)
def well(f, front, wv):
    if not front:
        m = ball(WX, WY - 1, WR + 6, WH + 4)[0]; f.ink(m, STONE, .34 + .3 * noise(X * .16, Y * .4, 4), .5)
        for k in range(11): a = math.pi * (1 + (k + .5) / 11); x = WX + (WR + 3.2) * math.cos(a); f.slab([(x - 4, WY - 2 + (WH + 2) * math.sin(a) - 3.4), (x + 4, WY - 2 + (WH + 2) * math.sin(a) - 3.4), (x + 4, WY + (WH + 2) * math.sin(a)), (x - 4, WY + (WH + 2) * math.sin(a))], STONE, .62 + .12 * (k % 3), line=STONE[0])
        m = ball(WX, WY, WR, WH)[0]; f.ink(m, WATER, .34 + .22 * np.sin((np.hypot(X - WX - 8, (Y - WY) * 5)) * .30 - tau * wv) + .1 * (Y - WY) / WH, .5); return
    e = np.clip(1 - ((X - WX) / WR) ** 2, 0, 1) ** .5; m = (np.abs(X - WX) < WR) & (Y > WY + 1.5) & (Y < WY + WH * e); f.ink(m, WATER, .40 + .24 * np.sin((np.hypot(X - WX - 8, (Y - WY) * 5)) * .30 - tau * wv), .5)
    e2 = np.clip(1 - ((X - WX) / (WR + 7)) ** 2, 0, 1) ** .5; lip = WY + WH * e; out = WY - 1 + (WH + 4.5) * e2; m = (np.abs(X - WX) < WR + 7) & (Y >= np.where(np.abs(X - WX) < WR, lip, WY - 1)) & (Y < out + 11) & (Y < GROUND + 1); f.part(m, STONE, .5 - .3 * (Y - out) / 14 - .22 * (X - WX) / WR + .14 * (noise(X * .3, Y * .3, 5) - .5))
    top = m & (Y < out + .5); f.ink(top, STONE, .84 - .16 * (X - WX) / WR, .5); f.flat(m & (np.abs(Y - out - 1) < .7), STONE[1])
    for k in range(-5, 6): x = WX + (WR + 6) * math.sin(k * .27); f.stroke([(x, WY + 3), (x + .4, WY + 9)], STONE[1], .55, top)
    for r, h, o in ((0, 6.4, 0), (1, 12, .5)):
        f.flat(m & (np.abs(Y - out - h) < .6), STONE[0])
        for k in range(-4, 6): x = WX + (WR + 7) * math.sin((k - o) * .33); f.flat(m & (np.abs(X - x) < .6) & (Y > out + h - 5.4) & (Y < out + h), STONE[0])
    for x, h, z in ((-43, 3, 3.4), (-37, 7, 2.6), (-41, 10, 2.), (22, 8, 3.2), (28, 9, 2.4), (25, 14, 2.)): f.orb(WX + x, WY + h - 1, z, z * .8, MOSS, .1, line=MOSS[0])
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); G = lambda q: (CX + q[0], GROUND + q[1]) + tuple(q[2:]); wv = p['wave']; well(f, False, wv)
    under = lambda m: m & ~((Y > WY + 1.5) & (X > WX - WR - 3))        # what is under the water is not seen
    def show(pts, r, R=6., lo=0., tex=0., line=None): m = under(ring(pts)); f.part(m, r, relief(ring(pts), R) + lo + (tex * (noise(X * .3, Y * .3, 8) - .5) if tex else 0), line=line); return m
    def fin(x, y, s, a, lo=0.):                                    # the fin of the back: bitten once, long ago
        c, u = math.cos(a), math.sin(a); Q = lambda *L: [(x + (q[0] * c - q[1] * u) * s, y + (q[0] * u + q[1] * c) * s) + tuple(q[2:]) for q in L]
        m = show(Q((-13, 3), (-6, -8), (2, -19), (10, -25, 1), (9.6, -17), (11, -14, 1), (7.6, -11.6, 1), (11, -7), (13, 3)), HIDE, 5, .0); [f.stroke(Q((-5 + k * 5, 0), (0 + k * 4, -9), (5 + k * 2, -16)), HIDE[1], .5, m) for k in range(3)]; f.stroke(Q((-10, -1), (-4, -9), (3, -18), (8, -22.6)), HIDE[4], .7, m)
    if p['lone']:
        x, y, z = p['lone']; x, y = WX + x, WY + y; m = ball(x + 1, y + 1.4, 16 * z, 3)[0] & ball(WX, WY, WR, WH)[0]; f.flat(m & (BAYER > .3), WATER[3]); f.flat(ball(x + 1, y + 1.4, 12 * z, 1.8)[0], WATER[0]); fin(x, y, z, .06); f.flat((np.abs(Y - y - 2.2) < 1.8) & (np.abs(X - x) < 13 * z), WATER[3]); f.flat((np.abs(Y - y - 3) < .8) & (np.abs(X - x) < 10 * z), WATER[4]); f.lonely = True; well(f, True, wv); f.p = p; return f
    tx, ty, tr = p['tail']                                         # the tail comes up by itself on the other side
    c, s = math.cos(tr), math.sin(tr); Q = lambda *L: [(CX + tx + q[0] * c - q[1] * s, GROUND + ty + q[0] * s + q[1] * c) + tuple(q[2:]) for q in L]
    m = show(Q((-5, 8), (-3.4, -8), (-6, -20), (-13, -32, 1), (0, -25), (5, -14), (12, -18), (20, -18, 1), (13, -8), (6, -2), (5, 8)), HIDE, 5, -.06); f.stroke(Q((-9, -28), (-1, -20), (2, -8), (1, 4)), HIDE[1], .6, m); f.stroke(Q((-9.6, -30), (-3.4, -19), (-2, -8)), HIDE[4], .6, m)
    S = curve([G(q) for q in p['sp']], np.linspace(0, 1, 13)); W_ = np.interp(np.linspace(0, 1, 13), np.linspace(0, 1, len(p['w'])), p['w']); D = np.gradient(S, axis=0); L = np.hypot(*D.T); N = np.stack([-D[:, 1], D[:, 0]], 1) / L[:, None]      # N: towards his back
    off = lambda k: [tuple(q) for q in S + N * (W_ * k)[:, None]]; at = lambda k, u: tuple(np.array([np.interp(k, np.linspace(0, 1, 13), S[:, i]) + np.interp(k, np.linspace(0, 1, 13), N[:, i]) * np.interp(k, np.linspace(0, 1, 13), W_) * u for i in (0, 1)]))
    # far fin
    a = at(.56, -.7); t = G(p['f2']); mx, my = (a[0] + t[0]) / 2, (a[1] + t[1]) / 2; show([(a[0] + 6, a[1] - 5), (mx - 1, my - 7), t + (1,), (mx + 5, my + 5), (a[0] + 7, a[1] + 9)], HIDE, 5, -.18)
    d = p['dors']; b = at(.52, .86); an = math.atan2(N[6][1], N[6][0]) + math.pi / 2; fin(b[0], b[1], .98 * d, an - .12)
    hd = G(p['head'][:2]); body = show(off(1.) + off(-1.)[::-1], HIDE, 13, -.06, .18)
    k = under(poly(off(.10) + off(-1.05)[::-1])) & body; f.ink(k, PALE, relief(ring(off(1.) + off(-1.)[::-1]), 12) * .9 + .16, .5); f.stroke(off(.12), HIDE[1], .8, body)
    for z in (.2, .34, .48): f.stroke([at(z, .84), at(z + .015, .5), at(z - .01, .2)], HIDE[2], .55, body)
    for z in (.72, .79, .86): f.stroke([at(z, .60), at(z - .02, .30), at(z, -.02)], HIDE[0], .9, body)                                          # gills
    f.stroke([at(.32, .72), at(.42, .42), at(.50, .56)], HIDE[4], .6, body); f.stroke([at(.38, .78), at(.46, .5)], HIDE[4], .5, body)                 # an old scar
    # the head
    r = p['head'][2]; j = p['jaw']; r1, r2 = r + .24 * j, r - .50 * j
    def frame_(r, o=(0, 0)): c, s = math.cos(r), math.sin(r); return lambda *L: [(hd[0] - (q[0] - o[0]) * c - (q[1] - o[1]) * s + (-o[0] * math.cos(p['head'][2]) - o[1] * math.sin(p['head'][2])), hd[1] - (q[0] - o[0]) * s + (q[1] - o[1]) * c + (-o[0] * math.sin(p['head'][2]) + o[1] * math.cos(p['head'][2]))) + tuple(q[2:]) for q in L]
    U, V_ = frame_(r1, (-8, 4)), frame_(r2, (-8, 6))
    jw = V_((-14, 0), (-15, 11), (-4, 17), (8, 17), (17, 12), (20.4, 6.6), (16, 5), (4, 8), (-6, 7)); f.form(jw, PALE, 6, .06); f.stroke(V_((-10, 14), (2, 15.4), (12, 13)), PALE[1], .6)
    if j > .12: f.flat(ring(U((-8, 4), (4, 4), (18, 1), (22, 3)) + V_((18.6, 6.4), (10, 10.6), (0, 11), (-9, 8))), GUM[1]); f.flat(ring(U((-7, 6), (3, 5.4), (12, 3.4)) + V_((10, 8), (2, 9), (-7, 8))), GUM[0])
    if p['tongue_'] or j > .5: z = p['tongue_']; f.form(V_((-6, 8), (3, 7 - 2 * j), (11 + 6 * z, 6 - j + 5 * z), (13 + 8 * z, 9 + 7 * z), (6, 11), (-4, 11)), GUM, 3, .22)
    up = f.form(U((-20, 9), (-20, -8), (-9, -16), (5, -17), (18, -12.4), (30, -5), (34.6, -.6), (30, 3.4), (20, 3.6), (8, 6), (-4, 9), (-12, 14)), HIDE, 11, -.06, .15)
    lowr = up & ring(U((-26, 6), (-10, 2), (6, 0), (20, 0), (30, 1), (36, -2), (36, 8), (8, 10), (-6, 22), (-26, 20))); f.ink(lowr, PALE, relief(up, 9) * .9 + .12, .5); f.stroke(U((-22, 5), (-10, 1.6), (6, -.6), (20, -.8), (31, .4)), HIDE[1], .7, up)
    # three rows of teeth, as promised
    n = 7
    for rw in ((2, 1, 0) if j > .5 else (0,)):
        for s_, K, a, b in ((1, U, (20.6 - rw * 3.4, 3.2 + rw * .6), (-5 + rw * 2, 8.4 - rw * .6)), (-1, V_, (17.6 - rw * 2.6, 6.6 + rw * 1.2), (-6 + rw * 2, 8.6 + rw * .5))):
            for q in range(n): z = (q + .5) / n; x, y = a[0] + (b[0] - a[0]) * z, a[1] + (b[1] - a[1]) * z + 1.2 * math.sin(math.pi * z) * (1 if s_ < 0 else -.6); hgt = (3.6 + 1.5 * min(1, j)) * (1 - .30 * z) * (.7 if rw else 1); f.slab(K((x + 1.9, y), (x - 1.9, y), (x - .5, y + s_ * hgt)), PALE, (.99, .62, .4)[rw], line=GUM[0])
    if j <= .12: f.stroke(U((21, 4), (12, 6.6), (0, 9), (-8, 9), (-12, 4)), HIDE[0], .9)
    f.stroke(U((-8, 9), (-12, 4.6), (-12.6, .6)), GUM[0], 1.)        # the smile goes up to behind the eye
    for x, y in ((29, -1.6), (26.4, -3)): q = U((x, y))[0]; f.flat((np.abs(X - q[0]) < .9) & (np.abs(Y - q[1]) < .7), HIDE[0])
    for u, v, z, k in ((18.6, -8.4, 2.5, -1), (5.6, -7.6, 3.7, 1)):
        q = U((u, v))[0]; f.flat((np.hypot(X - q[0], Y - q[1]) < z + 1.2) & up, HIDE[0])
        if p['cross']: [f.stroke([(q[0] - z * .7, q[1] - g * z * .7), (q[0] + z * .7, q[1] + g * z * .7)], EYE[2], .7) for g in (1, -1)]
        else:
            f.eye(q[0], q[1], z, z * .9, EYE, p['eyes'], 0, HIDE[0], look=(-.6, .2), cut=up, k=.84)
            if p['eyes'] > .3: f.flat((np.abs(X - q[0] + 1.) < (.6 if z < 3 else 1.05)) & (np.abs(Y - q[1]) < z * .66 * p['eyes']) & up, HIDE[0])
        b = 2.4 * p['brow']; f.form(U((u - 5.4 * k, v - 5), (u, v - 5.8 + b * .5), (u + 5.4 * k, v - 3.8 + b), (u + 4.4 * k, v - 1.6 + b * .9), (u - 1 * k, v - 3.2 + b * .3), (u - 5.4 * k, v - 2.2)), HIDE, 2, .16)
    f.stroke(U((-14, -11), (-3, -14.6), (8, -14.4), (18, -10)), HIDE[5], .7, up); f.stroke(U((22, -9.4), (24, -4.6)), HIDE[1], .6, up); f.stroke(U((24, -8.4), (22, -5)), HIDE[1], .5, up)
    # the napkin: a red check, tied behind the neck
    n0, n1 = at(.90, .92), at(.80, -.92); bb = p['bib']; mid = at(.80, -.1); dx, dy = (n1[0] - n0[0]), (n1[1] - n0[1]); L_ = math.hypot(dx, dy); ux, uy = dx / L_, dy / L_
    kx, ky = n0; [f.form([(kx, ky), (kx + 4 + 3 * bb, ky - 6 + z * 7), (kx + 11 + 4 * bb, ky - 9 + z * 13 - 5 * bb, 1), (kx + 7, ky + 1 + z * 4)], PALE, 2, .0) for z in (0, 1)]; f.orb(kx, ky, 2.6, 2.6, RED, .2)
    P0, P1 = (n0[0] - uy * 0, n0[1]), n1; q0 = (n1[0] - 6 - 8 * bb, n1[1] + 8 - 5 * bb); tip = (mid[0] - 7 - 17 * bb, mid[1] + 27 - 16 * bb); q1 = (mid[0] + 9 - 5 * bb, mid[1] + 17 - 5 * bb)
    z = under(ring([P0, ((P0[0] + P1[0]) / 2 + 2, (P0[1] + P1[1]) / 2 - 1), P1, q0, tip + (1,), q1])); g = relief(ring([P0, ((P0[0] + P1[0]) / 2 + 2, (P0[1] + P1[1]) / 2 - 1), P1, q0, tip + (1,), q1]), 7); f.part(z, PALE, g + .16)
    uu, vv = (X - P0[0]) * ux + (Y - P0[1]) * uy, -(X - P0[0]) * uy + (Y - P0[1]) * ux; chk = ((np.floor((uu + 40 + bb * vv * .3) / 4.4) % 2) + (np.floor((vv + 42) / 4.4) % 2)); f.ink(z & (chk == 1), RED, np.clip(g * .8 + .34, 0, .99), .3); f.ink(z & (chk == 2), RED, g * .5 + .1, .3)
    f.stroke([q1, tip, q0], PALE[3], .6, z); f.stroke([((P0[0] + P1[0]) / 2, (P0[1] + P1[1]) / 2 + 2), (mid[0] - 3 - 6 * bb, mid[1] + 14 - 4 * bb)], RED[0], .6, z)
    well(f, True, wv)
    # near fin: he leans on it like an elbow on a bar
    e, t = G(p['f1'][0]), G(p['f1'][1]); a = at(.40, .16); g = math.atan2(t[1] - e[1], t[0] - e[0]); nx, ny = -math.sin(g), math.cos(g); nx, ny = (nx, ny) if nx > 0 else (-nx, -ny)
    m = f.form([(a[0] - 8, a[1] - 7), (e[0] - 2, e[1] - 5), ((e[0] + t[0]) / 2 - nx * 3.8, (e[1] + t[1]) / 2 - ny * 3.8), t + (1,), ((e[0] + t[0]) / 2 + nx * 6, (e[1] + t[1]) / 2 + ny * 6), (e[0] + nx * 9.6, e[1] + ny * 9.6 + 1), (a[0] + 6, a[1] + 7), (a[0] + 4, a[1] - 4)], HIDE, 6, .10, .12, cut=(Y < WY + 2) if p['f1'][1][1] > -11 and p['f1'][1][0] > -30 else None)
    for k in (.2, .5, .8): f.stroke([(e[0] + nx * 9 * k, e[1] + ny * 9 * k), ((e[0] + t[0]) / 2 + nx * 5.4 * k, (e[1] + t[1]) / 2 + ny * 5.4 * k), (t[0] * .8 + e[0] * .2, t[1] * .8 + e[1] * .2)], HIDE[1], .5, m)
    f.stroke([(a[0] - 5, a[1] - 4), (e[0] - .6, e[1] - 4), ((e[0] + t[0]) / 2 - nx * 2.6, (e[1] + t[1]) / 2 - ny * 2.6)], HIDE[5], .6, m)
    for x, y, z in p['drops']: f.orb(CX + x, min(GROUND - z * .6, GROUND + y), z, z * 1.15, WATER, .34)
    low = Y > GROUND + 1; f.solid &= ~low; f.lit &= ~low; f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); sniff = {14: .5, 15: 1., 16: .6, 17: 1., 18: .5}.get(i, 0)         # it smells of somebody
    return figure(sp=((14, -8), (19 + .6 * l, -30 - .4 * b), (14 + 1. * l2, -50 - 1. * b), (2 + 1.2 * l2 - sniff, -64 - 1.5 * b - sniff)), head=(-9 + 1.2 * l3 - 2 * sniff, -67 - 1.7 * b - 2 * sniff, .04 + .04 * l2 + .13 * sniff), jaw=.20 + .10 * b - .14 * sniff, eyes={6: .5, 7: .08, 8: .5}.get(i, .9 - .3 * sniff), f1=((-7 + .4 * l, -29 - .6 * b), (-25, -13)), f2=(-41, -22 + .4 * l), dors=1. + .02 * l2, tail=(41 + .6 * l, -14 - .8 * l3, .13 * l3), bib=.05 * l3, wave=2 * t,
        drops=((-34, -44 + 38 * ((t * 3) % 1) ** 2, 1.3),) if .34 < t < .66 else ())
AT = steps(BASE, None, dict(sp=((14, 0), (21, -20), (20, -39), (10, -53)), head=(-1, -55, .12), jaw=.1, brow=.9, f1=((-1, -22), (-23, -13)), f2=(-40, -20), tail=(41, -9, .2), bib=-.05, wave=.2), dict(sp=((14, 16), (23, -4), (24, -22), (15, -34)), head=(4, -36, .2), jaw=0., brow=1.2, f1=((2, -11), (-18, -10)), f2=(-38, -14), tail=(41, 2, .3), wave=.5), dict(sp=((14, 34), (22, 14), (22, -4), (13, -15)), head=(2, -14, .28), jaw=.0, eyes=1., tail=(41, 14, .4), f1=((6, 10), (-10, 4)), f2=(-20, 10), wave=.8, drops=((-20, -26, 1.6), (38, -30, 1.4))),
    dict(sp=((10, -8), (4, -34), (-10, -56), (-30, -66)), w=(18, 17, 16.5, 15), head=(-42, -68, .30), jaw=1.25, eyes=1.1, f1=((-22, -40), (-14, -22)), f2=(-54, -44), tail=(43, -18, -.3), bib=.35, wave=1.1, dors=1.05, drops=((-20, -20, 2.4), (28, -40, 2.), (40, -28, 1.6), (-34, -26, 1.8))), dict(sp=((6, -8), (-6, -32), (-26, -48), (-47, -48)), w=(17.5, 16, 15.5, 15), head=(-59, -43, -.22), jaw=.42, brow=1.3, f1=((-30, -26), (-42, -10)), f2=(-66, -24), tail=(44, -20, -.5), bib=-.45, wave=1.4, drops=((-30, -12, 2.2), (34, -50, 1.8), (48, -22, 1.6), (-12, -50, 1.6))), dict(sp=((6, -8), (-6, -31), (-26, -46), (-47, -45)), head=(-59, -40, -.26), jaw=.12, bib=-.2, tail=(43, -17, -.2), wave=1.7, drops=((38, -34, 1.8), (52, -8, 1.6), (-10, -30, 1.4))),
    dict(sp=((9, -8), (4, -32), (-10, -50), (-28, -56)), w=(18, 18, 17, 15.5), head=(-40, -56, -.1), jaw=.2, brow=.8, f1=((-20, -30), (-30, -12)), f2=(-52, -26), bib=-.1, tail=(42, -14, .1), wave=2., drops=((40, -16, 1.8),)), dict(sp=((13, -7), (16, -30), (8, -49), (-5, -61)), w=BASE['w'], head=(-17, -63, 0.), jaw=.3, brow=.5, f1=((-10, -28), (-26, -13)), f2=(-43, -22), bib=-.05, tail=(41, -13, .12), wave=2.3, drops=()), dict(sp=((14, -8), (18, -30), (13, -50), (0, -64)), head=(-11, -67, .04), jaw=.24, f1=BASE['f1'], f2=BASE['f2'], bib=.02, brow=.4, tail=(41, -14, .04), wave=2.7))
def splash(f, x, y, k, w=20):                                      # water that jumps, and the crown it leaves
    for q in range(9): a = -math.pi * (.12 + .76 * q / 8); r = (10 + 7 * ((q * 5) % 3)) * k; f.orb(x + math.cos(a) * w * (.6 + .5 * k), y + math.sin(a) * r * 1.5, 1.1 + .8 * ((q * 3) % 3), 1.5 + 1.1 * ((q * 3) % 3), WATER, .3)
def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i])
    if i == 3: splash(f, CX + 18, WY - 6, .5, 20)
    if i == 4: splash(f, CX + 10, WY - 2, 1., 24); a, b = f.lit.copy(), f.light.copy(); sweep(f, CX - 4, GROUND - 14, 76, 5.6, 4.0, 11, .9, WAKE); m = f.solid; f.lit[m] = a[m]; f.light[m] = b[m]
    if i == 5:
        x, y = CX - 99, GROUND - 38; hot = blast(x, y, 20, 1.15, 4, .95)
        for k in range(7): a = math.pi + (k - 3) * .36; c, s = math.cos(a), math.sin(a); u, v = (X - x) * c + (Y - y) * s, -(X - x) * s + (Y - y) * c; hot = np.maximum(hot, np.where((u > 14) & (u < 25 + 5 * (k % 2)) & (np.abs(v) < 1.9 * (1 - (u - 14) / (12 + 5 * (k % 2)))), .8, 0))
        f.glow(hot * (~f.solid), HEXED)
    if i == 6: f.glow(blast(CX - 100, GROUND - 36, 17, .5, 6, .95) * (~f.solid), HEXED)
    return f
CT = steps(BASE, None, dict(sp=((14, 4), (20, -17), (17, -36), (6, -50)), head=(-5, -52, .1), jaw=.05, brow=.7, f1=((-3, -20), (-24, -13)), tail=(41, -6, .2), wave=.3), dict(sp=((14, 26), (20, 6), (18, -12), (8, -25)), head=(-3, -26, .22), jaw=0., f1=((2, 4), (-14, 2)), f2=(-22, 8), tail=(41, 8, .3), wave=.7), dict(lone=(24, .5, .95), wave=1.), dict(lone=(-22, 3.2, 1.05), wave=1.5), dict(lone=(18, -3.2, .8), wave=2.1), dict(lone=(-14, 2.4, .95), wave=2.8), dict(lone=(11, -2.4, .78), wave=3.5), dict(lone=(-3, 1.4, .95), wave=4.2),
    dict(lone=None, sp=((14, 20), (20, 0), (18, -19), (8, -32)), head=(-3, -33, .2), jaw=.0, eyes=1.1, brow=1.1, f1=((2, -4), (-14, -6)), f2=(-22, 0), tail=(41, 4, .1), wave=4.6), dict(sp=((14, -4), (20, -26), (16, -46), (5, -60)), head=(-6, -63, .1), jaw=.3, f1=((-5, -26), (-24, -13)), f2=BASE['f2'], tail=(41, -11, -.1), brow=.7, eyes=.95, wave=4.8, drops=((-20, -30, 1.6), (30, -40, 1.6))), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:                                                # the water turns with him, faster and narrower
        k = (i - 3) / 5; d = np.hypot((X - WX) / WR, (Y - WY) / WH); a = np.arctan2((Y - WY) / WH, (X - WX) / WR); s = np.sin(a * 2 + d * 9 + i * 2.1); f.glow(np.where((d < .97) & (s > .45 - .3 * k), .25 + .62 * k * (1.1 - d), 0) * (Y < WY + WH * .82) * (np.abs(f.rgb.astype(int) - np.array(WATER[1])).sum(-1) < 150) * ball(WX, WY, WR, WH)[0], WAKE)
        for q in range(8): b = q * tau / 8 + i * .9; h = (3 + 17 * k) * (.35 + .65 * ((q * 3 + i) % 4) / 3); z = .9 + .5 * (q % 3); f.orb(WX + math.cos(b) * WR * (.95 + .22 * k), WY - 3 + 4 * math.sin(b) - h, z, z * 1.3, WATER, .36)
    return f
HT = steps(BASE, dict(sp=((14, -6), (23, -28), (25, -48), (19, -64)), head=(10, -70, .42), jaw=.9, eyes=.2, brow=-.8, f1=((-6, -40), (-26, -44)), f2=(-30, -46), bib=.5, tail=(43, -18, .4), wave=.2, drops=((-22, -30, 1.8), (-32, -44, 1.6))), dict(sp=((14, -4), (25, -25), (31, -44), (28, -61)), head=(20, -68, .60), jaw=1.05, eyes=.1, f1=((-2, -42), (-20, -56)), f2=(-22, -56), bib=.7, tail=(44, -20, .55), wave=.4, drops=((-32, -22, 1.8), (-44, -40, 1.6))), dict(sp=((14, -6), (22, -28), (21, -48), (12, -63)), head=(2, -67, .22), jaw=.5, eyes=.5, f1=((-6, -34), (-26, -24)), f2=(-36, -32), bib=.2, tail=(42, -15, .2), wave=.6, drops=((-38, -2, 1.6),)), dict(sp=((14, -7), (19, -29), (15, -48), (4, -61)), head=(-7, -63, .0), jaw=.1, eyes=.8, brow=1.1, f1=((-7, -28), (-25, -13)), f2=BASE['f2'], bib=-.08, tail=(41, -13, 0.), wave=.8, drops=()), dict(sp=((14, -8), (19, -30), (14, -49), (2, -63)), head=(-9, -65, .02), jaw=.12, brow=.9, wave=.9), dict(sp=BASE['sp'], head=(-9, -67, .04), jaw=.2, brow=.5, bib=0., wave=.97), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(sp=((14, -8), (22, -31), (21, -53), (13, -70)), head=(4, -76, .72), jaw=1.2, eyes=1.1, brow=-1., f1=((-8, -44), (-28, -54)), f2=(-34, -58), bib=.3, drops=()), dict(sp=((14, -8), (19, -31), (12, -52), (-2, -67)), head=(-13, -71, .34), jaw=.9, eyes=.9, f1=((-10, -36), (-31, -34)), f2=(-42, -40), bib=.1, tail=(41, -14, .1), wave=.4), dict(sp=((13, -8), (12, -31), (-1, -49), (-19, -58)), w=(18.5, 18, 17, 15.5), head=(-31, -58, .0), jaw=.7, eyes=.7, brow=-.8, f1=((-16, -28), (-32, -12)), f2=(-46, -26), bib=.1, wave=.7), dict(sp=((11, -8), (4, -29), (-14, -40), (-35, -42)), w=(18, 17, 16, 15), head=(-47, -37, -.35), jaw=.5, eyes=.4, tongue_=.4, f1=((-24, -20), (-40, -6)), f2=(-56, -14), bib=-.2, tail=(41, -10, .2)),
    dict(sp=((9, -8), (-1, -26), (-20, -33), (-41, -29)), w=(18, 16.5, 15.4, 14.6), head=(-51, -19, -.42), jaw=.45, cross=1, tongue_=.9, f1=((-30, -13), (-46, -2)), f2=(-62, -4), bib=-.35, tail=(41, -4, .3), wave=1., drops=((-60, -20, 1.8), (-20, -44, 1.6))), dict(sp=((9, -8), (-1, -24), (-20, -30), (-41, -26)), head=(-52, -16.6, -.36), jaw=.3, tongue_=1., bib=-.3, tail=(41, 4, .4), wave=1.2, drops=()), dict(bib=-.3, tail=(41, 14, .4), sp=((9, -8), (-1, -23), (-20, -29), (-41, -25)), head=(-52, -16, -.36), wave=1.4), dict(wave=1.6), dict(wave=1.8))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i == 7: dust(f, CX - 62, GROUND - 1, 8, 22, 1., 3)
    if i == 8: dust(f, CX - 62, GROUND - 2, 8, 26, .6, 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'anglerfish', WAKE, HIDE
