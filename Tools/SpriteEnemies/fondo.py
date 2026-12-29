"""Lo del Fondo: every floor you walked is on its back or between its teeth. Its tongue is a staircase. It goes down."""
import kit; CANVAS = (384, 232, 230, 210); kit.canvas(*CANVAS)
from kit import *
BRICK = ramp('171424', '353047', '5d566d', '8f8694', 'c6bcb0'); EARTH = ramp('190d13', '37201f', '5c3627', '885634', 'b5824c'); CLAY = ramp('3b1a12', '76371a', 'b46226', 'e09a44', 'f8d286'); CORE = ramp('1f0d1c', '47202c', '793537', 'a9554b'); GUM = ramp('2a0616', '600f2b', 'a42642', 'df545b', 'ff9f8c'); BONE = ramp('4a3a40', '958170', 'd5c69e', 'f8f0ce'); ICE = ramp('2a5a8c', '7cc2e2', 'def7ff'); ACID = ramp('173a12', '4c8c1a', 'a8dc30', 'f0ff90', 'ffffff')
PALETTE = BRICK + EARTH + CLAY + CORE + GUM + BONE + ICE
TOPL = ((-90, -92), (-88, -103), (-74, -114), (-56, -117), (-41, -128), (-18, -136), (10, -137), (38, -128), (62, -109), (80, -79), (90, -42), (95, 4))
LIP = ((-90, -92), (-78, -84), (-50, -80), (-20, -74), (8, -62), (24, -50))
#  its eyes: x, y, size, whether it sleeps with it open, which piece it is on (0 the skull, 1 the lower jaw)
EYES = ((-37, -104, 10.5, 1, 0), (-65, -101, 4.6, 1, 0), (-10, -117, 5.6, 0, 0), (-9, -91, 4.4, 0, 0), (15, -105, 7.4, 1, 0), (41, -95, 5., 0, 0), (28, -76, 4.6, 0, 0), (59, -74, 6.6, 0, 0), (44, -52, 4., 0, 0), (76, -44, 5.2, 0, 0), (-30, -19, 5., 0, 1), (-66, -19, 4.2, 0, 1))
#  jaw: 0 agape, -1 shut, 1 as far as it goes. eyes: the ones it always has open; more: the others, one after another. paw: near paw (x, y of the wrist, its turn), up: the far one, over its head. rim: where the floor is broken, how much; tongue: how far out; steps: the stairs move
BASE = dict(x=0., y=0., r=0., sq=1., jaw=0., eyes=1., more=0., look=(-2.6, .8), paw=(48., -18., 0.), dig=0., up=None, rim=(0., 1.), tongue=1., steps=0., t=0., crack=0., wind=0., rocks=(), body=1, brow=0., torch=1., lick=(0., 0.))
HINGE = (24., -52.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); r, sq, t = p['r'], p['sq'], p['t']; c, s = math.cos(r), math.sin(r); wx = 1 / math.sqrt(sq); ox, oy = CX + p['x'], GROUND - p['y']
    def at(q): x, y = q[0] * wx - 40, q[1] * sq + 10; return (ox + 40 + x * c - y * s, oy - 10 + x * s + y * c) + tuple(q[2:])
    ju, jl = .085 + .20 * p['jaw'] + (.10 * p['jaw'] if p['jaw'] < 0 else 0), .13 * p['jaw'] + (.10 * p['jaw'] if p['jaw'] < 0 else 0)
    def turn(q, a): x, y = q[0] - HINGE[0], q[1] - HINGE[1]; return (HINGE[0] + x * math.cos(a) - y * math.sin(a), HINGE[1] + x * math.sin(a) + y * math.cos(a)) + tuple(q[2:])
    wt = lambda x: min(1., max(0., (52 - x) / 60)); up = lambda q: at(turn(q, ju * wt(q[0]))); lo = lambda q: at(turn(q, -jl)); A = lambda *L: [at(q) for q in L]; S = lambda *L: [up(q) for q in L]; J = lambda *L: [lo(q) for q in L]
    dx, dy = X - ox - 40, Y - oy + 10; U, V = (dx * c + dy * s + 40) / wx, (-dx * s + dy * c - 10) / sq; w = np.clip((52 - U) / 60, 0, 1) * ju; u0, v0 = U - HINGE[0], V - HINGE[1]; Us, Vs = HINGE[0] + u0 * np.cos(w) + v0 * np.sin(w), HINGE[1] - u0 * np.sin(w) + v0 * np.cos(w)          # the paper, seen from the skull
    nz = lambda k, a=0, b=0: noise(U * k + a, V * k + b, 21)
    if p['body']:
        def paw(w, a, k, lo_, back=False):
            K = about((0, 0), a, w); Q = lambda *L: A(*[K((q[0] * k, q[1] * k) + tuple(q[2:])) for q in L]); dg = p['dig']
            m = f.form(Q((-9, -11), (3, -16), (16, -13), (23, -1), (19, 12), (4, 16), (-9, 12), (-12, 0)), CORE, 8, .04 + lo_, .24, 4); f.stroke(Q((2, -13), (6, -6), (14, -5), (20, 1)), CORE[0], .8, m); f.stroke(Q((4, 14), (7, 6), (15, 6)), CORE[0], .8, m)
            for j in (3, 2, 1, 0):
                x, y = -7 + 5 * (3 - j) * .9, -6 + 3.4 * (3 - j); tx, ty = -43 + 11.5 * (3 - j) - dg * 6, 16.4 + dg * 5; mx, my = (x + tx) / 2 - 5, (y + ty) / 2 - 7; g = f.form(Q((x + 5, y - 6), (x - 5, y - 6.4), (mx - 1, my - 2), (tx, ty, 1), (mx + 6, my + 8), (x - 1, y + 5), (x + 6, y + 5)), BONE, 4, .06 - .05 * j + lo_); f.stroke(Q((x - 3, y - 2), (mx + 2, my + 2), (tx + 4, ty - 4)), BONE[1], .6, g); f.limb(Q((x - 1, y - 5), (x - 2.6, y), (x - .4, y + 4.6)), (3., 3.7, 3.), CLAY, lo_ - .02, n=16)
        # ---- the far paw, when it comes up over everything
        if p['up'] is not None: (w0, w1, w2) = p['up']; f.limb(A((52, -96), ((52 + w0) / 2 + 14, (w1 - 96) / 2 - 6), (w0 + 14, w1 + 6)), (17, 14, 11), CORE, -.14, lambda q, d: .16 * (noise(X * .2, Y * .2, 3) - .5), n=34); paw((w0, w1), w2, .92, -.10)
        # ---- what is left of a floor, on its back
        def arch(x, y, h, k):
            f.form(S((x - 5, y + 6), (x - 5, y - h), (x + 4, y - h - 9), (x + 15, y - h - 10), (x + 20, y - h - 6, 1), (x + 15, y - h - 3), (x + 7, y - h - 2), (x + 3, y - h + 4), (x + 3, y + 6)), BRICK, 3, .10 - .08 * k); [f.stroke(S((x - 5, y - j * 5), (x + 3, y - j * 5 - .6)), BRICK[1], .55) for j in range(int(h / 5) + 1)]; f.stroke(S((x + 5, y - h - 8), (x + 6.4, y - h - 2)), BRICK[1], .55); f.stroke(S((x + 12, y - h - 10), (x + 12, y - h - 3)), BRICK[1], .55)
        arch(30, -128, 8, 0)
        for x, y, h, a in ((56, -112, 16, .22), (64, -104, 9, .3), (-2, -136, 7, -.05), (8, -136, 10, .06)): f.limb(S((x, y + 4), (x + a * h, y - h)), (2., 1.8), BRICK, .0, n=14); z = S((x + a * h, y - h - 1))[0]; f.orb(z[0], z[1], 2.6, 2.2, BRICK, .16)
        f.stroke(S((-1, -141), (9, -144)), BRICK[2], 1.2, np.ones((H, W), bool)); z = S((-26, -141))[0]; f.limb(S((-22, -132), (-24, -138), (-26, -143)), (1.6, 1.7, 2.4), EARTH, .2, n=12)
        if p['torch'] > .05: f.glow(tongue(z[0], z[1] - 3, 10 * p['torch'] + 1.4 * math.sin(tau * t * 3), 3.3, 1.5 * math.sin(tau * t * 2) + 1.6, t * 2) * ~f.solid, ACID)
        # ---- the inside: a passage, and then another, and then another
        hole = ring([up((-88, -90)), up((-50, -81)), up((-14, -76)), up((14, -62)), at((30, -52)), lo((14, -40)), lo((-30, -33)), lo((-92, -34))]); f.part(hole, GUM, .12 + .10 * nz(.12))
        P0, P1 = up((-58, -86)), lo((-62, -34)); Z = at((14, -53)); hh = max(3, (P1[1] - P0[1]) / 2)
        for k in range(6):
            q = (k / 5.6) ** .78; mx, my = (P0[0] + P1[0]) / 2 * (1 - q) + Z[0] * q, (P0[1] + P1[1]) / 2 * (1 - q) + Z[1] * q; h_, w_ = hh * (1.12 - q) + 1.4, (hh * .62 + 4) * (1.08 - q) + 1; e = ((X - mx) / w_) ** 2 + ((Y - my) / h_) ** 2; e2 = ((X - mx - 1.6 * (1 - q)) / max(.8, w_ - 4.6 * (1 - q) - .8)) ** 2 + ((Y - my) / max(.8, h_ - 4.2 * (1 - q) - .8)) ** 2; g = (e < 1) & hole; an = np.arctan2((Y - my) / h_, (X - mx) / w_)
            f.ink(g & (e2 >= 1), BRICK, .74 - .075 * k - .20 * (np.abs(np.sin(an * 6)) < .28) - .16 * ((X - mx) / w_), .5); f.flat(g & (e2 < 1), (GUM[0], BRICK[0], GUM[0], BRICK[0], GUM[0], EARTH[0])[k])
            if k in (1, 3): z = (mx - w_ * .15, my - h_ * .50 + 1); lq = np.hypot(X - z[0], (Y - z[1]) * .8) / (3.4 - .5 * k); f.glow(np.where(hole & (lq < 1.5), np.clip(1.2 - lq * .7, 0, 1), 0) * p['torch'], ACID)
        # ---- the skull: five floors of ground, one over another
        m = ring([up(q) for q in TOPL] + [at((60, 8)), at((14, 8)), at((20, -26))] + [up(q) for q in LIP[:0:-1]]); yt = np.interp(Us, [q[0] for q in TOPL[1:]], [q[1] for q in TOPL[1:]]); d = Vs - yt + np.where(Us > 87, 90, 0); wav = 3.2 * np.sin(Us * .10) + 5 * (noise(Us * .09, Vs * .05, 22) - .5) + 2.4 * (noise(Us * .3, Vs * .2, 23) - .5); d2 = d + wav
        sh = relief(m, 26) + .03 + .15 * (noise(Us * .16, Vs * .22, 24) - .5); f.part(m, EARTH, sh); l0, l1, l2 = 12, 28, 60
        g = m & (d2 < l0); bk = (np.floor(d2 / 4).astype(int), ); joint = (d2 % 4 < .9) | (((Us + 4 * (bk[0] % 2)) % 8) < 1); f.ink(g, BRICK, sh + .06 - .30 * joint, .4)
        g = m & (d2 >= l1) & (d2 < l2); f.ink(g, CLAY, sh + .06 + .09 * np.sin(d2 * .9 + 1.5 * np.sin(Us * .08)), .5); f.ink(m & (d2 >= l2), CORE, sh + .04, .5)
        for l in (l0, l1, l2): f.flat(m & (np.abs(d2 - l) < .8), EARTH[0])
        st = noise(Us * .19 + 9, Vs * .23, 25); g = m & (d2 > l0 + 2) & (d2 < l1 - 2); f.ink(g & (st > .70), BRICK, sh + .18, .4); f.flat(g & (st > .66) & (st < .70), EARTH[0])
        g = m & (d2 > l2 + 2); f.flat(g & (np.abs(noise(Us * .07 + 3, Vs * .07, 26) - .5) < .012), CORE[0]); f.flat(m & (d2 > l1 + 3) & (d2 < l2 - 3) & (np.abs(noise(Us * .06, Vs * .11 + 7, 27) - .55) < .014), CLAY[0])
        if p['crack'] > 0: k = p['crack']; v = np.abs(noise(Us * .055 + 1, Vs * .055 + 4, 28) - .5); f.flat(m & (v < .016 + .02 * k), EARTH[0]); f.glow(np.where(m & (v < .012 + .020 * k), k * (1.1 - v * 14), 0), ACID)
        # things it has kept
        def skull(x, y, k): z = S((x, y))[0]; f.orb(z[0], z[1], 4.8 * k, 4.4 * k, BONE, .02); f.slab([(z[0] - 2.6 * k, z[1] + 3 * k), (z[0] + 2.2 * k, z[1] + 3 * k), (z[0] + 1.8 * k, z[1] + 6 * k), (z[0] - 2 * k, z[1] + 6 * k)], BONE, .6); [f.flat(np.hypot(X - z[0] - e * k, Y - z[1] - .6) < 1.35 * k, EARTH[0]) for e in (-2.1, 1.7)]
        skull(26, -113, 1.); skull(75, -73, .8)
        z = S((66, -91))[0]; gd, ga = np.hypot(X - z[0], Y - z[1]), np.arctan2(Y - z[1], X - z[0]); g = (gd < 6 + 1.8 * (np.cos(ga * 8) > .1)) & m; f.part(g, BRICK, .62 - .04 * gd); f.flat(gd < 2.2, EARTH[0])
        f.limb(S((47, -76), (53, -84), (49, -90)), (2.2, 1.9, 1.6), BONE, -.04, n=14); f.limb(S((-3, -104), (3, -99), (8, -101)), (1.8, 1.4, 1.8), BONE, .0, n=14)
        for a, b, c_ in (((86, -58), (96, -52), (101, -40)), ((72, -98), (84, -98), (90, -90)), ((91, -30), (101, -26), (104, -14))): f.limb(S(a, b, c_), (2.4, 1.6, .6), EARTH, .06, n=18)
    # ---- the broken floor it comes out of
    rx, rk = p['rim']
    def rubble(front):
        for j in range(17):
            x = -92 + j * 11.6; h = (7, 11, 6, 13, 8, 10, 5, 12)[(j * 5) % 8] * rk; e = (x / 100) ** 2; a = .5 * (x / 100) * (1 if front else -1); yb = 1 if front else -5; q = [(-7, 1), (-6 - 2 * a * h * .3, -h * .8), (1 + a * h * .5, -h), (7 + a * h * .4, -h * .6), (7, 1)]
            if h > 1: g = f.form([(CX + rx + x + u, GROUND + yb + v) for u, v in q], BRICK if j % 3 else EARTH, 3, -.02 - (0 if front else .18), .12, j, soft=False); f.stroke([(CX + rx + x - 5, GROUND + yb - h * .5), (CX + rx + x + 5, GROUND + yb - h * .62)], BRICK[1], .6, g)
    if p['body']:
        # ---- teeth: a grave, a column, an icicle, a door, a sword it did not chew
        def tooth(kind, base, a, L, W_, lo_=0.):
            K = about((0, 0), a, base); Q = lambda *q: [K(z) for z in q]
            if kind == 'tomb': g = f.form(Q((-W_, -4), (-W_, L * .55), (-W_ * .7, L * .9), (0, L), (W_ * .7, L * .9), (W_, L * .55), (W_, -4)), BRICK, 3, .16 + lo_); f.stroke(Q((0, L * .35), (0, L * .8)), BRICK[1], .8, g); f.stroke(Q((-W_ * .5, L * .62), (W_ * .5, L * .62)), BRICK[1], .8, g)
            elif kind == 'column':
                g = f.form(Q((-W_ * .8, -4), (-W_ * .8, L * .8), (-W_ * .5, L, 1), (-W_ * .1, L * .84, 1), (W_ * .4, L * .98, 1), (W_ * .8, L * .8), (W_ * .8, -4)), BONE, 4, .04 + lo_); [f.stroke(Q((u * W_, 1), (u * W_, L * .8)), BONE[1], .55, g) for u in (-.4, .05, .45)]; f.form(Q((-W_ * 1.2, -4), (-W_ * 1.2, 1.4), (W_ * 1.2, 1.4), (W_ * 1.2, -4)), BONE, 2, .12 + lo_)
            elif kind == 'ice': g = f.form(Q((-W_, -4), (-W_ * .6, L * .5), (0, L, 1), (W_ * .5, L * .45), (W_, -4)), ICE, 3, .1 + lo_); f.stroke(Q((-W_ * .3, 0), (-W_ * .1, L * .6)), ICE[2], .8, g)
            elif kind == 'door':
                g = f.form(Q((-W_, -4), (-W_, L * .7), (-W_ * .6, L * .94), (0, L), (W_ * .6, L * .94), (W_, L * .7), (W_, -4)), EARTH, 3, .26 + lo_); [f.stroke(Q((u * W_, 0), (u * W_, L)), EARTH[1], .55, g) for u in (-.35, .35)]; [f.stroke(Q((-W_, v * L), (W_, v * L)), BRICK[3], .9, g) for v in (.22, .68)]; z = Q((W_ * .45, L * .45))[0]; f.flat(np.hypot(X - z[0], Y - z[1]) < 1.3, CLAY[4])
            elif kind == 'sword': f.form(Q((-1.9, -2), (-1.8, L * .85), (0, L, 1), (1.8, L * .85), (1.9, -2)), BRICK, 2, .30); f.limb(Q((-5, 0), (5, 0)), (1.4, 1.4), CLAY, .2, n=10)
            else: g = f.form(Q((-W_, -4), (-W_ * .75, L * .45), (W_ * .2, L, 1), (W_ * .75, L * .45), (W_, -4)), BONE, 4, .06 + lo_); f.stroke(Q((-W_ * .3, 1), (-W_ * .1, L * .5)), BONE[1], .5, g)
        UP = [(-83, -87.5), (-70, -83.6), (-55, -81.4), (-41, -79.4), (-28, -76.6), (-16, -73.4), (-5, -69), (4, -64.6)]; DN = [(-84, -34.5), (-71, -33), (-58, -33), (-45, -34), (-32, -35), (-20, -37), (-8, -40), (3, -43)]
        # far row of below, then the tongue, then the jaw and its near row
        for k, (x, y) in enumerate(DN[:5]): tooth('fang', lo((x + 7, y - 2)), math.pi - .1 + r, 9 - k, 3.6, -.22)
        if p['tongue'] > .05:
            tk, (tx, ty) = p['tongue'], p['lick']; TP = [at((12, -48)), lo((-24, -41)), lo((-55, -41)), lo((-76, -41)), lo((-86, -40))]; nst = 12
            tm, tq, td = f.limb(TP, (3, 6, 9, 9, 6.6), GUM, .10, lambda q, d: .20 * ((((1 - (1 - q) ** 1.25) * nst - p['steps']) % 1) < .34) - .16 * ((((1 - (1 - q) ** 1.25) * nst - p['steps']) % 1) > .80), n=80); fr = ((1 - (1 - tq) ** 1.25) * nst - p['steps']) % 1; f.flat(tm & (fr > .88) & (td < .9), GUM[0]); f.flat(tm & (np.abs(td - .80) < .07) & (fr < .8), GUM[4])
        lj = f.form(J((28, -48), (14, -43), (-16, -35), (-50, -31), (-78, -32), (-93, -36), (-99, -28), (-95, -14), (-74, 0), (-30, 6), (30, 6), (52, -8), (48, -34)), CORE, 14, .06, .20, 7) if not p['tongue'] > 9 else None
        lU, lV = HINGE[0] + (U - HINGE[0]) * math.cos(jl) - (V - HINGE[1]) * math.sin(jl), HINGE[1] + (U - HINGE[0]) * math.sin(jl) + (V - HINGE[1]) * math.cos(jl); ly = np.interp(lU, (-99, -93, -50, -16, 14, 48), (-30, -36, -31, -35, -43, -46)); q = lV - ly + 2 * np.sin(lU * .13); f.ink(lj & (q < 6), GUM, relief(lj, 5) + .02, .5); g = lj & (q >= 6) & (q < 20); f.ink(g, CLAY, relief(lj, 14) - .02 + .1 * np.sin(q * .9), .5); f.flat(lj & ((np.abs(q - 6) < .8) | (np.abs(q - 20) < .8)), CORE[0]); f.flat(lj & (q > 21) & (np.abs(noise(lU * .08, lV * .08, 29) - .5) < .02), CORE[0])
        if p['tongue'] > .05:                                       # it hangs over the lip
            l0_ = lo((-88, -47)); bx_, by_ = l0_[0] - (31 * tk) + tx, min(GROUND - .5, l0_[1] + 47 * tk + ty); ns = 5; ph = p['steps'] % 1; pt = lambda q: (l0_[0] + (bx_ - l0_[0]) * q, l0_[1] + (by_ - l0_[1]) * q + 3 * math.sin(math.pi * q)); prof = [l0_]; tr = []
            for j in range(ns + 1):
                q0, q1 = max(0, min(1, (j - ph) / ns)), max(0, min(1, (j + 1 - ph) / ns))
                if q1 - q0 < .02: continue
                a0, a1 = pt(q0), pt(q1); prof += [(a1[0], a0[1]), a1]; tr.append((a0, a1))
            und = [(bx_ + 7, by_), (bx_ + 14, by_ - 1), (l0_[0] + (bx_ - l0_[0]) * .30, l0_[1] + (by_ - l0_[1]) * .72), (l0_[0] + 3, l0_[1] + 21), (l0_[0] + 12, l0_[1] + 14), (l0_[0] + 12, l0_[1] + 1)]; g = poly(prof + und); f.part(g, GUM, relief(g, 9) - .04)
            for a0, a1 in tr: f.flat(g & (X > a1[0] - .5) & (X < a0[0] + 9) & (Y > a0[1] - .5) & (Y < a0[1] + 1.8), GUM[4]); f.flat(g & (X > a1[0] - .5) & (X < a0[0] + 8) & (Y > a0[1] + 1.8) & (Y < a0[1] + 2.9), GUM[1]); f.flat(g & (np.abs(X - a1[0] - .5) < .6) & (Y > a0[1] + 1) & (Y < a1[1]), GUM[3])
            for j in range(3): q = curve([l0_, ((l0_[0] + bx_) / 2 + 5, (l0_[1] + by_) / 2 + 5), (bx_ + 9, by_ - 2)], .2 + .3 * j); f.flat(g & (np.hypot((X - q[0] - 5) / 1.6, Y - q[1] - 5) < 1), GUM[1])
        for k, kd, L, w_ in ((1, 'fang', 13, 5), (2, 'column', 13, 5.4), (3, 'fang', 10, 4.4), (4, 'tomb', 11, 5.4), (5, 'fang', 9, 4.2), (6, 'ice', 9, 3.8), (7, 'fang', 7, 3.2)): tooth(kd, lo((DN[k][0], DN[k][1] + 1)), math.pi + r - jl + (.10, -.06, .12, -.04, .1, .0, .1, 0)[k], L, w_)
        # the upper gum, and what grows in it
        f.limb(S((-89, -91), (-78, -85.6), (-50, -81.4), (-20, -75.4), (8, -63.4), (22, -52)), (3.4, 4.4, 4.2, 3.8, 3.2, 2.4), GUM, .04, n=50)
        for k, kd, L, w_ in ((0, 'fang', 23, 5.6), (1, 'column', 18, 5.6), (2, 'tomb', 16, 6.2), (3, 'ice', 18, 4.4), (4, 'door', 14, 5.6), (5, 'fang', 11, 4.4), (6, 'sword', 14, 3), (7, 'fang', 7, 3.2)): tooth(kd, up(UP[k]), r + ju + (-.10, .04, -.05, .06, .0, .08, .16, .1)[k], L, w_)
        # ---- eyes
        for k, (x, y, e, awake, jaw) in enumerate(EYES):
            o = p['eyes'] if awake else min(1., max(0., p['more'] * 1.9 - .1 * k)); z = (lo if jaw else up)((x, y)); bl = 0 if (int(t * 24) - 5 * k) % 24 not in (0, 1) else 1; o *= (.12 if bl and k else 1); f.orb(z[0], z[1], e * 1.36, e * 1.2, CORE if y > -80 else EARTH, .05 + .05 * (o > .3), r)
            if o > .1:
                a, b = (X - z[0]) / e, (Y - z[1]) / (e * .92); hh_ = np.sqrt(np.clip(1 - a * a, 0, 1)); g = (np.abs(a) < 1) & (b > -hh_ * (1.1 * o - .1 + .16 * a * (k == 0))) & (b < hh_ * min(1, .5 + .5 * o)); f.flat(g, EARTH[0]); lx, ly = p['look'][0] * e / 10, p['look'][1] * e / 10; q = np.hypot(X - z[0] - lx, Y - z[1] - ly); f.glow(np.where(g, np.clip(1.16 - q / e * .80 + .10 * np.sin(np.arctan2(Y - z[1] - ly, X - z[0] - lx) * 7) * (e > 6), .14, 1.05), 0), ACID); f.flat(g & (((X - z[0] - lx) / max(.9, e * .17)) ** 2 + ((Y - z[1] - ly) / (e * .62)) ** 2 < 1), EARTH[0])
                if e > 6: f.glow(np.where(g & (np.hypot(X - z[0] - lx + e * .34, Y - z[1] - ly + e * .36) < e * .14 + .3), 1., 0), ACID)
            else: f.stroke([(z[0] - e, z[1] - .4), (z[0] - e * .3, z[1] + e * .42), (z[0] + e * .5, z[1] + e * .4), (z[0] + e, z[1] - .4)], EARTH[0], .9)
        b = 3 * p['brow']; f.form(S((-52, -111 + b * .2), (-44, -119 + b * .4), (-30, -119 + b), (-22, -110 + b * 1.4), (-25, -108 + b * 1.4), (-36, -112.6 + b), (-47, -109 + b * .5)), BRICK, 3, .16, .1, 2); f.stroke(S((-38, -118 + b * .7), (-37, -112 + b)), BRICK[1], .7)
        z = up((-84, -99)); f.flat(np.hypot((X - z[0]) / 2., (Y - z[1]) / 1.5) < 1, EARTH[0]); f.stroke(S((-88, -98), (-83, -102.6), (-79, -99)), CLAY[4], .7)
    # what is broken in front of it
    rubble(True)
    if p['body'] and p['paw'] is not None:
        w0, w1, w2 = p['paw']; f.limb(A((66, -70), (82, -46), ((82 + w0) / 2 + 6, (w1 - 34) / 2 - 2), (w0 + 14, w1 - 1)), (17, 16, 14, 11), CORE, .05, lambda q, d: .18 * (noise(X * .2, Y * .2, 3) - .5) + .10 * np.sin(q * 12), n=44); [f.form(A(*[(x + a_ * k_, y + b_ * k_) for a_, b_ in ((-7, 1), (-3, -5), (4, -5), (8, 2), (3, 5), (-4, 5))]), BRICK, 3, .12 - .04 * j, .12, j) for j, (x, y, k_) in enumerate(((87, -50, .8), (80, -61, 1.05), (68, -69, 1.2)))]; paw((w0, w1), w2, 1., .04)
    for x, y, h, k in p['rocks']: h2 = h * .8; f.form([(CX + x - h, min(GROUND, GROUND + y + h * .2 * (k % 3))), (CX + x - h * .3 * (k % 2), min(GROUND, GROUND + y - h * .9)), (CX + x + h * 1.1, min(GROUND, GROUND + y - h * .5)), (CX + x + h2, min(GROUND + .5, GROUND + y + h2)), (CX + x - h2 * .5, min(GROUND + .5, GROUND + y + h2 * .8))], (BRICK, EARTH, BRICK, CORE)[k % 4], h2, .04, soft=False)
    if p['wind'] > 0:                                                  # the air of the whole place goes in
        z = at((-30, -62)); hot = np.zeros((H, W))
        for j in range(17):
            q = (t * 3 + j * .381) % 1; a = -.80 + (j * 5 % 17) / 16 * 1.12; R0 = 62 + 96 * (1 - q); cu = .5 * (1 - q); x, y = z[0] - math.cos(a - cu * .5) * R0, z[1] + math.sin(a - cu * .5) * R0 * .82; L = (9 + 9 * p['wind']) * (1 - .3 * q); aa = a - cu; du, dv = (X - x) * math.cos(aa) - (Y - y) * math.sin(aa) * .82, (X - x) * math.sin(aa) * .82 + (Y - y) * math.cos(aa); u = du / L
            hot = np.maximum(hot, np.where((np.abs(u) < 1) & (np.abs(dv + 1.6 * u * u) < .5 + .9 * np.clip(1 - np.abs(u - .3), 0, 1)) & (Y < GROUND - 1), p['wind'] * (.30 + .55 * q) * (.6 + .4 * u), 0))
        f.glow(hot * ~f.solid, ACID)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); ch = math.sin(tau * 2 * t)
    return figure(t=t, steps=t * 3, sq=1 + .014 * b, r=.012 * l, jaw=.10 * l + .07 * ch * (t > .5), eyes={8: .5, 9: .1, 10: .5}.get(i, 1.), look=(-2.6 + 1.6 * l3, .8 + .6 * l2), paw=(48 - .8 * l2, -18 - .5 * b, .02 * l2), lick=(1.6 * l3, 0), wind=.0, brow=.15 * l2)
def pose(d, i, **k): return figure(**{**d, **k, 't': i / 24})
def rk(n, x, y, w, h, k, v=1., sd=0): return tuple((x + ((j * 37 + sd * 11) % 100 / 50 - 1) * w * (1 + .35 * k), min(-2, y - ((j * 53 + sd * 7) % 100) / 100 * h - v * (15 * k - 5.2 * k * k) * (.6 + .5 * ((j * 7) % 5) / 4)), 2.6 + (j * 5 + sd) % 4, j + sd) for j in range(n))
AT = steps(BASE, None, dict(x=5, r=.05, jaw=.5, sq=.98, paw=(54, -26, .15), look=(-4, 1), steps=.3), dict(x=10, r=.12, jaw=.95, sq=.96, paw=(52, -44, .5), eyes=1.1, brow=-.4, tongue=.8, steps=.7), dict(x=14, r=.20, jaw=1.4, sq=1.03, paw=(46, -62, .85), eyes=1.15, brow=-.7, tongue=.55, wind=.7, steps=1.), dict(x=-16, r=.05, jaw=1.2, sq=1.02, paw=(16, -52, .4), brow=.6, tongue=0., wind=0., rim=(-6, 1.1)), dict(x=-32, r=-.07, jaw=-1., sq=.96, paw=(8, -18, -.1), brow=1.3, eyes=.9, rim=(-10, 1.2), dig=1., look=(-4, 1.4)), dict(x=-31, r=-.055, jaw=-.92), dict(x=-20, r=.01, jaw=-.35, sq=1., paw=(26, -28, .12), brow=.6, dig=.3, rim=(-6, 1.1)), dict(x=-9, r=.03, jaw=.1, paw=(42, -26, .1), brow=.2, dig=0., tongue=.55, rim=(-2, 1.), eyes=1., look=(-3, 1)), dict(BASE, x=-2, r=.01, jaw=.1, tongue=.9, steps=.6))
def attack(i):
    if i == 0: return idle(0)
    f = pose(AT[i], i, rocks=rk(11, -128, -46, 20, 30, i - 5, 1., 2) if 5 <= i <= 7 else rk(6, 6, -20, 26, 8, i - 4, .7, 1) if i == 4 else ())
    if i in (5, 6):
        k = i - 5; o = (CX - 134, GROUND - 52); f.glow(blast(o[0], o[1], 34 + 8 * k, 1.35 - .65 * k, 3 + k) * ~f.solid, ACID); dust(f, CX - 118, GROUND + 1, 12, 34 + 9 * k, 1.3 - .4 * k, 3, EARTH[1:], .8)
    return f
#  it does not go round you: it goes under
HV = steps(BASE, None, dict(sq=.94, jaw=-.3, brow=1., paw=(50, -32, .3), up=(34, -132, .7), tongue=.6, look=(-3, 3)), dict(sq=1.04, r=.09, jaw=.9, eyes=1.15, brow=-.5, paw=(44, -70, .9), up=(0, -141, .75), tongue=.2, x=4), dict(sq=.95, r=-.07, x=-8, y=-14, jaw=-.6, brow=1.2, up=None, paw=(10, -20, -.1), tongue=0., dig=1., rim=(0, 1.35)), dict(y=-58, r=-.12, x=-12, jaw=-.7, paw=(4, -34, .1), rim=(0, 1.5), sq=1.), dict(y=-112, r=-.16, x=-18, rim=(-4, 1.5)), dict(body=0, rim=(-44, 1.3)), dict(rim=(-104, 1.7)),
    dict(body=1, x=-142, y=-34, r=1.02, jaw=1.1, eyes=1.2, brow=-.6, paw=None, rim=(-116, 1.9), sq=1.03, look=(-1, -3)), dict(y=-8, r=1.08, x=-146, jaw=1.45, rim=(-118, 1.8)), dict(y=-4, r=1.04, jaw=-1., brow=1.3, sq=.98, eyes=.8), dict(y=-46, r=.95, jaw=-.9, x=-140, rim=(-114, 1.6)), dict(y=-112, r=.85, x=-132, rim=(-110, 1.4)), dict(body=0, rim=(-46, 1.1)), dict(BASE, y=-72, r=.05, jaw=-.2, tongue=0., paw=(34, -60, .5), rim=(0, 1.4), brow=.6), dict(BASE, y=-16, r=-.02, jaw=.2, tongue=.35, paw=(46, -26, .2), rim=(0, 1.15), sq=1.03))
def heavy(i):
    if i == 0: return idle(0)
    k = i - 8; f = pose(HV[i], i, rocks=rk(9, -10, -6, 56, 12, i - 3, 1.1, 3) if 3 <= i <= 5 else rk(15, -116, -40, 44, 70, k, 1.3, 5) if 8 <= i <= 11 else rk(8, 0, -8, 70, 10, i - 14, .8, 2) if i >= 14 else ())
    if 3 <= i <= 5: dust(f, CX - 4, GROUND + 1, 14, 60 + 8 * (i - 3), (1., 1.3, 1.2)[i - 3], 4, EARTH[1:], .5)
    if i in (6, 7, 13): x = CX + HV[i]['rim'][0]; dust(f, x, GROUND + 1, 12, 48, .9, i, EARTH[1:], .3); f.glow(np.where((np.abs(Y - GROUND + 3 + 3 * np.sin(X * .21) + 2 * np.sin(X * .5)) < 1.5) & (np.abs(X - x) < (60 if i == 6 else 74)), .95 - np.abs(X - x) / 100, 0) * (i < 8), ACID)
    if i == 7: sparks(f, [(CX - 116 + (j * 37) % 80 - 40, GROUND - 14 - (j * 23) % 34, 1.6 - .2 * (j % 4)) for j in range(16)], ACID)
    if 8 <= i <= 10: f.glow(blast(CX - 118, GROUND - 8, (62, 74, 80)[k], (1.35, .95, .5)[k], 4 + k, .62) * ~f.solid * (Y < GROUND), ACID); dust(f, CX - 116, GROUND + 1, 15, 62 + 8 * k, (1.5, 1.4, .9)[k], 5, EARTH[1:], .6)
    if i == 10: f.glow(blast(CX - 108, GROUND - 140, 32, 1.25, 8) * ~f.solid, ACID)
    if i in (11, 12): dust(f, CX - 114, GROUND + 1, 11, 50, .9 - .4 * (i - 11), 6, EARTH[1:], .4)
    if i == 14: dust(f, CX, GROUND + 1, 13, 66, 1., 7, EARTH[1:], .4)
    return f
#  it had more
CT = steps(BASE, None, dict(eyes=.5, jaw=-.2, sq=.98, brow=.6, steps=.3), dict(eyes=.08, jaw=-.6, sq=.94, brow=1.2, tongue=.5, crack=.2, paw=(48, -17, 0)), dict(more=.25, sq=.93, jaw=-.7, crack=.4, tongue=.35), dict(more=.62, eyes=1.05, brow=-.6, sq=1.04, jaw=.7, crack=.7, tongue=.8, wind=.7, r=.03, look=(0, 0)), dict(more=1.05, eyes=1.2, brow=-1., sq=1.07, jaw=1.1, crack=1., tongue=1., wind=1., r=.05, look=(-1, 0)), dict(more=1.1, sq=1.06, crack=1.05, look=(-2.4, .6)), dict(more=1.1, sq=1.05, crack=.95, look=(-2.6, 1), r=.04), dict(more=1., sq=1.03, crack=.7, jaw=.7, wind=.6, brow=-.5, r=.02), dict(more=.62, crack=.4, sq=1.01, jaw=.4, wind=.2, brow=0., eyes=1.05), dict(more=.25, crack=.15, sq=1., jaw=.15, wind=0., eyes=1., r=0.), None)
def cast(i): return idle(0) if i in (0, 11) else pose(CT[i], i, steps=.25 * i)
HT = steps(BASE, dict(x=8, r=.09, jaw=1., eyes=.12, brow=1., sq=.97, tongue=.9, lick=(-5, -9), paw=(56, -30, .3), torch=.4, rim=(0, 1.2)), dict(x=15, r=.16, jaw=1.3, eyes=.08, sq=.94, lick=(-9, -17), paw=(60, -44, .5), torch=.2), dict(x=11, r=.10, jaw=.8, eyes=.5, lick=(-3, -6), paw=(56, -34, .3), torch=.6), dict(x=4, r=0., jaw=.2, eyes=.8, sq=1.02, lick=(2, 2), brow=.9, paw=(50, -20, .05), torch=.9, rim=(0, 1.)), dict(x=1, r=-.015, jaw=-.1, eyes=1., sq=1.01, brow=.6, lick=(0, 0), tongue=1., paw=(48, -18, 0)), dict(x=0, r=0., jaw=0., brow=.3, sq=1.), None)
def hurt(i): return idle(0) if i == 6 else pose(HT[i], i, rocks=rk(9, 20, -112, 56, 26, i, .9, 4) if i < 5 else ())
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(BASE, x=9, r=.07, jaw=1.2, eyes=1.25, more=1.1, brow=-1., crack=.5, sq=1.03, paw=(54, -40, .4), look=(1, -1)), dict(x=5, r=.02, jaw=1.4, crack=1., sq=1.05, look=(-2, -2), paw=(50, -30, .2), tongue=1.), dict(x=2, r=-.03, jaw=.9, eyes=.8, more=.75, crack=.9, y=-8, sq=1., rim=(0, 1.3), torch=.7, look=(-1, 3)), dict(x=-2, r=.02, jaw=.5, eyes=.55, more=.4, crack=.6, y=-24, brow=0., tongue=.7), dict(x=2, r=-.02, jaw=.3, eyes=.4, more=.2, crack=.3, y=-44, tongue=0., paw=(46, -44, .3), rim=(0, 1.4)), dict(x=-1, r=.015, y=-68, eyes=.3, more=0., crack=.1, jaw=0., paw=(42, -72, .5)), dict(x=1, r=0., y=-92, eyes=.18, crack=0., paw=(38, -100, .7)), dict(y=-112, eyes=.05, paw=(34, -118, .8), torch=.8), dict(y=-126, paw=None, torch=.7, rim=(0, 1.2)), dict(torch=.5), dict(torch=.25), dict(torch=0.))
def death(i):                                                       # it is not dead. It has gone further down
    f = pose(DT[min(i, len(DT) - 1)], i, rocks=rk(9, 20, -112, 56, 26, i, .9, 4) if i < 4 else rk(7, 0, -30, 62, 40, 1, .5, i) if i < 9 else ())
    if 4 <= i <= 10: dust(f, CX + (4 if i % 2 else -6), GROUND + 1, 15, 84, (.6, .9, 1.1, 1.2, 1.2, .9, .5)[i - 4], 4, EARTH[1:], .35)
    f.gone = {11: .06, 12: .2, 13: .42, 14: .66, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 16), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, LIGHT, BITS = 'golem', ACID, CLAY; HEAVY_VOICE = 'slagcolossus_stomp'
