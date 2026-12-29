"""La Ballena Pálida: she swallowed a whole town, and the town has gone on with its life. The bell tower did not fit."""
import kit; CANVAS = (460, 290, 280, 262); kit.canvas(*CANVAS)
from kit import *
PALE = ramp('1b1a30', '413f60', '726f94', 'aaa5bd', 'dcd4d6', 'fff8ec'); MAW = ramp('26070f', '5e152a', 'ac3a48', 'ee8c78'); BRICK = ramp('341018', '862c28', 'c8583a', 'f0a06c'); WALL = ramp('28222e', '5a4c52', '96847c', 'd2c0a4'); POOL = ramp('0a1a2a', '123648', '1f6072', '4c9fa4', 'b2e6d8')
BRASS = ramp('4a2a10', 'a8742a', 'f2cc62'); LAMP = ramp('8a3410', 'ee8c2c', 'ffd268', 'fff8d0'); SPRAY = ramp('1c5a78', '3fb0c4', '9ceee4', 'ffffff')
PALETTE = PALE + MAW + BRICK + WALL + POOL + BRASS
#  x, y: all of her; r: how her head tips about her neck; jaw: how open; back: her spine from the neck to where the water takes it, and how thick; tail: root, bend, end; its flukes: turn, how spread, size
BASE = dict(x=0., y=0., r=0., jaw=.38, eye=1., brow=0., puff=0., back=((14., -70.), (45., -62.), (72., -38.), (88., -6.)), tail=((99., 4.), (113., -42.), (109., -80.)), fl=(-.06, 1., .88), fin=0., bell=0., lift=0., lamp=1., wind=0., t=0., big=None, gulp=0., drops=(), burst=(), boats=(), up=1., swell=0.)
SEA = -11.
def flukes(f, x, y, a, sp, k, lo=0.):                                # the tail she waves you off with. a: where it points (0, up)
    c, s = math.cos(a), math.sin(a); Q = lambda u, v: (x + (u * c - v * s) * k, y + (u * s + v * c) * k); w = sp
    for sd in (1, -1):
        m = f.form([Q(0, 5), Q(sd * 8 * w, -2), Q(sd * 19 * w, -4), Q(sd * 31 * w, -10), Q(sd * 38 * w, -19) + (1,), Q(sd * 30 * w, -21), Q(sd * 17 * w, -18), Q(sd * 7 * w, -15), Q(0, -10) + (1,)], PALE, 7 * k, lo + (.02 if sd < 0 else -.07), .16, 4)
        for q in (.32, .5, .68): f.stroke([Q(sd * 38 * w * q, -5 - 6 * q), Q(sd * 38 * w * (q + .10), -11 - 6 * q), Q(sd * 38 * w * (q + .12), -16 - 3 * q)], PALE[2], .6, m)
        f.stroke([Q(sd * 30 * w, -20), Q(sd * 27 * w, -16)], PALE[0], .8)
def barnacles(f, x, y, n, seed, k=1.):
    for j in range(n):
        a = j * 2.4 + seed; q = 3.1 * k * math.sqrt(j); u, v = x + math.cos(a) * q * 1.3, y + math.sin(a) * q; z = (2.6 - .16 * j) * k; f.orb(u, v, z, z * .9, WALL, .14 + .08 * (j % 2)); f.flat(np.hypot(X - u, Y - v) < z * .42, WALL[0])
def surface(p): return GROUND + SEA + .9 * np.sin(X[:1] * .16 + p['t'] * tau) + .8 * np.sin(X[:1] * .07 - p['t'] * tau) - p['swell'] * 4 * np.exp(-((X[:1] - CX - p['x'] * .6) / 60) ** 2)
def basin(f, p, front):
    e = ((X - CX - 2) / 123) ** 2 + ((Y - GROUND - SEA) / 11.) ** 2 < 1; wl = surface(p); m = e & ((Y > wl) if front else np.ones_like(e)); v = .30 + .16 * np.sin((Y - GROUND) * 1.15 + 1.6 * np.sin(X * .055 + tau * p['t']) + X * .03) + .10 * (noise(X * .07 + p['t'] * 2, Y * .4, 5) - .5) + (0 if front else -.10)
    if front: f.ink(m, POOL, v, .3)
    else: f.ink(m, POOL, v, .3)
    if front:                                                       # foam where something comes out of it
        w = wl[0]; row = np.clip(w.astype(int) - 1, 0, H - 1); wet = f.solid[row, np.arange(W)] & f.wet[row, np.arange(W)]; d = (Y - wl); n = noise(X * .22 + p['t'] * 3, X * 0, 7); near = np.zeros(W, bool)
        for k in range(-3, 4): near |= np.roll(wet, k)
        f.flat(near[None, :] & (d > -.6) & (d < .8 + 2.2 * n) & e, POOL[4]); f.flat(near[None, :] & (d > 3.2 + 1.5 * n) & (d < 4.3 + 1.5 * n) & e & (noise(X * .12 - p['t'] * 2, X * 0, 9) > .4), POOL[3])
def house(f, x, y, w, h, rh, a, cut, lamp, k):
    c, s = math.cos(a), math.sin(a); Q = lambda u, v: (x + u * c - v * s, y + u * s + v * c); m = poly([Q(-w / 2, 1), Q(-w / 2, -h), Q(w / 2, -h), Q(w / 2, 1)]) & cut; f.part(m, WALL, .62 - .20 * ((X - x) / w)); m = poly([Q(-w / 2 - 1.6, -h + .4), Q(-w / 2 + 1.4 * (k % 2), -h - rh), Q(w / 2 - 1.8, -h - rh - .6), Q(w / 2 + 1.6, -h + .4)] if k % 3 else [Q(-w / 2 - 1.4, -h + .4), Q(0, -h - rh), Q(w / 2 + 1.4, -h + .4)]) & cut; f.part(m, BRICK, .60 + .16 * ((Y.astype(int) % 2) - .5) - .2 * (X - x) / w)
    for j, (u, v) in enumerate(((-w * .24, -h * .68), (w * .24, -h * .68), (w * .1, -h * .30))):
        if j == 2 and h < 14: continue
        z = Q(u, v); g = (np.abs(X - z[0]) < 1.15) & (np.abs(Y - z[1]) < (1.5 if j < 2 else 2.)) & cut; f.flat(g, MAW[0]); L = lamp - .22 * ((k * 3 + j) % 4)
        if L > .12: f.glow(np.where(g, min(1, .34 + .42 * L), 0), LAMP)
def boat(f, x, y, k):                                                # those who had been waiting for her to yawn
    m = f.form([(x - 11, y - 5) + (1,), (x - 6, y + 1), (x + 5, y + 1), (x + 10, y - 5) + (1,), (x, y - 3)], BRICK, 3, -.05); f.form([(x - 1, y - 3), (x, y - 9), (x + 3, y - 10), (x + 6, y - 3)], WALL, 3, .0); f.orb(x + 2, y - 12, 2.4, 2.6, BRICK, .42); f.slab([(x - 1.6, y - 13), (x + 5.4, y - 13), (x + 2, y - 17)], WALL, .8); f.stroke([(x + 1, y - 7), (x - 4, y - 4), (x - 9, y + 1 + math.sin(k) * 1.4)], WALL[3], .6, np.ones((H, W), bool)); f.stroke([(x - 9, y - 5), (x - 9, y - 12)], BRICK[0], .6, np.ones((H, W), bool)); f.glow(np.clip(1.15 - np.hypot(X - x + 9, Y - y + 13) / 3.4, 0, 1), LAMP)
def tower(f, x, y, a, sw, lamp, k=.80):                                     # stone, a bell, a roof of tiles and a cock that has not known where the wind is for years
    c, s = math.cos(a), math.sin(a); Q = lambda u, v: (x + (u * c - v * s) * k, y + (u * s + v * c) * k)
    m = f.slab([Q(-8, 5), Q(-7, -20), Q(7, -20), Q(8, 5)], WALL, .62, .5); L = (-(X - x) * s + (Y - y) * c) / k; U = ((X - x) * c + (Y - y) * s) / k; row = np.floor(L / 5.); f.rgb[m & ((np.abs(L / 5. - row - .06) < .13) | (np.abs((U / 6. + .5 * (row % 2)) % 1 - .1) < .10))] = WALL[1]; f.slab([Q(-9.4, -20), Q(-9.4, -23), Q(9.4, -23), Q(9.4, -20)], WALL, .84, .3)
    for u in (-7, 5.4): f.slab([Q(u, -23), Q(u, -35), Q(u + 2.4, -35), Q(u + 2.4, -23)], WALL, .74 - .02 * u, .2)
    f.flat(poly([Q(-4.6, -23), Q(-4.6, -35), Q(5.4, -35), Q(5.4, -23)]), MAW[0]); b = Q(.4, -34); B = about(b, a + sw); f.form([B((b[0] - 1.2, b[1])), B((b[0] + 1.2, b[1])), B((b[0] + 2.2, b[1] + 3)), B((b[0] + 3.6, b[1] + 6.4)), B((b[0] - 3.6, b[1] + 6.4)), B((b[0] - 2.2, b[1] + 3))], BRASS, 3, .16, line=MAW[0]); z = B((b[0] + sw * 3, b[1] + 7.6)); f.flat(np.hypot(X - z[0], Y - z[1]) < 1.1, BRASS[1])
    m = f.slab([Q(-10.4, -34), Q(0, -51), Q(10.4, -34)], BRICK, .62, .5); f.rgb[m & ((np.floor((L + 60) % 3.4) < 1))] = BRICK[1]; f.stroke([Q(0, -50), Q(0, -59)], WALL[0], .6, np.ones((H, W), bool)); f.form([Q(-6.4, -58) + (1,), Q(-4, -61), Q(-1, -58.4), Q(5, -63) + (1,), Q(5.4, -57), Q(0, -54.4)], BRASS, 2, .1); z = Q(0, -11); g = (np.abs(X - z[0]) < 1.7) & (np.abs(Y - z[1]) < 3.); f.flat(g, MAW[0]); f.glow(np.where(g, .8 * lamp, 0), LAMP)
def figure(q=None, **kw):
    p = {**BASE, **(q or {}), **kw}; f = Fig(); f.wet = np.zeros((H, W), bool); ox, oy = CX + p['x'], GROUND + p['y']; O = lambda q: (ox + q[0], oy + q[1]) + tuple(q[2:]); t = p['t']; pf = 1 + .05 * p['puff']; r = p['r']; c, s = math.cos(r), math.sin(r); N = (24., -66.); HD = lambda q: (ox + N[0] + (q[0] - N[0]) * c - (q[1] - N[1]) * s, oy + N[1] + (q[0] - N[0]) * s + (q[1] - N[1]) * c) + tuple(q[2:])
    hinge = (-4., -44.); K = lambda *q: HD((hinge[0] + q[0], hinge[1] + q[1]) + tuple(q[2:])); J = lambda *q: K(*about((0., 0.), -p['jaw'])(q)); U, V = (X - K(0, 0)[0]) * c + (Y - K(0, 0)[1]) * s, -(X - K(0, 0)[0]) * s + (Y - K(0, 0)[1]) * c
    basin(f, p, False); wr = lambda q, d: .055 * np.sin((Y - oy) * .42 + 2.2 * np.sin((X - ox) * .05) + 9 * noise((X - ox) * .05, (Y - oy) * .06, 4)) * (d < .92) + .20 * (noise((X - ox) * .3, (Y - oy) * .3, 8) - .5) + .12 * (noise((X - ox) * .09, (Y - oy) * .09, 6) - .5)
    def below():                                                     # what the water covers is not there
        g = Y > surface(p); f.wet |= f.solid & ~g; f.solid &= ~g; f.lit &= ~g
    if p['up']:
        T = [O(q) for q in p['tail']]; a, sp, k = p['fl']; f.limb(T, (17, 10., 6.2), PALE, -.08, wr, n=44); flukes(f, T[-1][0], T[-1][1] + 2, a, sp, k, -.03)
        # the far fin, the body, its knuckled back
        S = [O(q) for q in p['back']]; WD = (41 * pf, 37 * pf, 27, 15)
        for k in (.46, .57, .67, .76, .84): z, e = curve(S, k), curve(S, k + .03); wd = np.interp(k, (0, .333, .667, 1), WD); g = math.atan2(e[1] - z[1], e[0] - z[0]); f.orb(z[0] + math.sin(g) * wd * .90, z[1] - math.cos(g) * wd * .90, 9.5 - 4 * k, 6.6 - 2 * k, PALE, .0, g)
        f.limb(S, WD, PALE, .0, wr, n=60)
        for q_ in (((48, -44), (62, -40), (72, -30)), ((44, -34), (60, -29), (70, -20)), ((58, -72), (70, -62), (77, -50))): f.stroke([O(u) for u in q_], PALE[1], .7)
        # throat: a bag with pleats
        th = f.form([K(20, 4), J(-8, 8), J(-40, 12), J(-66, 10), J(-50, 20 + 4 * p['gulp']), J(-20, 32 + 10 * p['gulp']), K(12, 46 + 8 * p['gulp']), K(40, 44), K(40, 10)], PALE, 10, -.06)
        for k in range(6): f.stroke([J(-56 + 5 * k, 13 + k), J(-30 + 7 * k, 18 + 4 * k), K(8 + 6 * k, 12 + 6 * k)], PALE[1 if k % 2 else 2], .7, th)
        # inside: the palate, the tongue for a street, and the town
        j = p['jaw']; inn = ring([K(4, 4), K(-20, -8), K(-50, -14), K(-86, -20) + (1,), J(-90, -4) + (1,), J(-60, 6), J(-24, 7), J(2, 6)])
        if j > -.30:
            f.part(inn, MAW, np.clip(.16 + .30 * p['lamp'] * np.clip(1 - np.abs(U + 50) / 60, 0, 1) - .10 * (np.floor((U + V * .3) / 5) % 2), 0, .7), .4); inn &= f.solid
            for k, (u, w, h, rh) in enumerate(((-19, 9, 6, 4), (-79, 8, 9, 5), (-30, 11, 11, 5), (-68, 11, 15, 6), (-43, 12, 15, 7), (-56, 11, 19, 8))): z = J(u, 0); house(f, z[0], z[1], w, h, rh, r - .45 * j + .06 * (-1) ** k, inn, p['lamp'], k)
        # lower jaw: a bar with pegs
        for k in range(7): z = J(-85.5 + 12.4 * k, 1.4); u = J(-84.5 + 12.4 * k, -5.4); w = J(-82 + 12.4 * k, 1.4); f.form([z, u + (1,), w], PALE, 2, .30)
        lj = f.form([J(6, 1), J(-20, 2), J(-50, 2), J(-80, 0), J(-91, -4), J(-94, 2), J(-86, 10), J(-60, 14), J(-26, 16), J(6, 16)], PALE, 6, .04, .16, 2); f.stroke([J(-86, 3.4), J(-50, 5.6), J(-10, 5.6)], MAW[2], .9, lj)
        # the head: one block of forehead, and the eye far back, low, tired
        hd = f.form([K(10, 8), K(-14, -5), K(-48, -12), K(-80, -18), K(-92, -24), K(-98 - 2 * p['puff'], -40), K(-96 - 2 * p['puff'], -55), K(-86, -65 - 1.5 * p['puff']), K(-62, -70 - 2 * p['puff']), K(-34, -70 - 2 * p['puff']), K(-6, -66), K(22, -57), K(40, -40), K(42, -12), K(28, 8)], PALE, 20, .06, .14, 3, add=.07 * np.sin(V * .5 + 1.6 * np.sin(U * .07) + 5 * noise(X * .06, Y * .06, 4)) * np.clip((U + 60) / 50, 0, 1))
        f.stroke([K(-90, -24), K(-60, -16.4), K(-30, -10), K(-6, -2), K(6, 6)], PALE[1], .9, hd); f.stroke([K(-88, -27.6), K(-60, -20), K(-30, -13.6), K(-8, -6)], PALE[5], .55, hd)
        for L_, wd in (([K(-90, -50), K(-76, -42), K(-66, -30)], .8), ([K(-84, -56), K(-68, -47), K(-58, -34)], .7), ([K(-79, -60), K(-62, -52), K(-52, -40)], .6)): f.stroke(L_, MAW[2], wd, hd); f.stroke([(q[0] + 1, q[1] - 1.2) for q in L_], PALE[5], .5, hd)
        for u, v, R in ((-30, -54, 5.), (-19, -47, 4.), (-40, -44, 3.6), (10, -42, 4.6), (22, -31, 3.6)): z = K(u, v); g = np.hypot(X - z[0], (Y - z[1]) * 1.1); f.flat((np.abs(g - R) < .7) & hd, PALE[2]); f.flat((g < .8) & hd & (R > 3.6), PALE[2])      # what something with suckers left on her
        ex, ey = K(-13, -20)[:2]; f.form([K(-25, -21), K(-18, -30), K(-8, -30), K(0, -22), K(-4, -13), K(-14, -11), K(-22, -14)], PALE, 4, -.22, cut=hd, line=PALE[2]); f.flat((np.hypot((X - ex) / 7.3, (Y - ey) / 6.2) < 1), PALE[0]); f.eye(ex, ey, 6.2, 5.4, LAMP, p['eye'], .06 + r, PALE[0], (-1.6, .6), None, 1.)
        if p['eye'] > .3: f.flat(np.hypot(X - ex + 2., Y - ey - .8) < 1.7, PALE[0])
        b = p['brow'] * 3; f.form([K(-24, -21 + b), K(-19, -27.6 + b * .6), K(-10, -29), K(-1, -26 - b * .3), K(1, -21) + (1,), K(-8, -23.6), K(-16, -22 + b * .7)], PALE, 3, .16)
        for k in range(3): f.stroke([K(-23 + 2 * k, -11 + 3 * k), K(-13, -8.4 + 3.2 * k), K(-3 - 2 * k, -11 + 3 * k)], PALE[2], .6, hd)
        for k in range(3): f.stroke([K(2 + 3 * k, -26 + 2 * k), K(7 + 3 * k, -20 + 2 * k), K(8 + 3 * k, -13 + k)], PALE[2], .6, hd)
        z = K(-90, -58); barnacles(f, *K(-84, -61)[:2], 7, 1); barnacles(f, *K(26, -46)[:2], 6, 3); barnacles(f, *K(-58, -21)[:2], 4, 2, .8); barnacles(f, *K(12, -4)[:2], 5, 5, .9)
        # harpoons: nobody came for them
        hp = [(K(6, -62), -1.16, 30), (O((57, -91)), -.80, 25)]; tips = []
        for (x, y), g, L in [(q[0][:2], q[1], q[2]) for q in hp]:
            e = (x + math.cos(g) * L, y + math.sin(g) * L); f.limb([(x - math.cos(g) * 3, y - math.sin(g) * 3), e], (1.3, 1.3), BRICK, .05, n=30); f.orb(x, y + 1, 3.6, 2.2, MAW, .1); f.limb([(e[0] - 1.6, e[1] + 1.4), e], (2.1, 2.1), WALL, .2, n=8); tips.append(e)
        # blowhole, tower, and the washing
        tx, ty = K(-60, -66)[:2]; lf = p['lift']; f.orb(tx, ty + 1, 12.5, 4.4, PALE, -.16); f.flat(((X - tx) / 10) ** 2 + ((Y - ty) / 2.8) ** 2 < 1, PALE[0]); ta = r * .7 - .07 + .05 * p['bell']; tb = (tx + lf * 2, ty - lf * 44)
        tower(f, tb[0], tb[1], ta, p['bell'] * .5, p['lamp']); f.form([(tx - 13, ty + 1), (tx - 6, ty + 4), (tx + 6, ty + 4), (tx + 13, ty + 1), (tx + 9, ty + 7), (tx - 9, ty + 7)], PALE, 3, .08) if lf < .1 else None
        a0, b0 = (tb[0] + 6 * math.cos(ta) + 17 * math.sin(ta), tb[1] - 17 * math.cos(ta) + 6 * math.sin(ta)), (tips[0][0] - 1, tips[0][1] + 3); sg = 6 + 2 * p['wind']; L_ = [a0, ((a0[0] + b0[0]) / 2, (a0[1] + b0[1]) / 2 + sg), b0]; f.stroke(L_, WALL[3], .55, np.ones((H, W), bool), 60)
        for k, u in enumerate((.20, .40, .62, .82)):
            z = curve(L_, u); w = p['wind'] * (3 + k * .4); x, y = z
            if k == 0: f.form([(x - 5, y), (x + 5, y), (x + 8 + w * .5, y + 4) + (1,), (x + 4.6 + w * .4, y + 5) + (1,), (x + 4 + w, y + 12) + (1,), (x - 5 + w, y + 12) + (1,), (x - 4.6 + w * .4, y + 5) + (1,), (x - 8 + w * .5, y + 4) + (1,)], BRICK, 3, .12)
            elif k == 1: f.form([(x - 4, y), (x + 4, y), (x + 5 + w, y + 14) + (1,), (x + 1 + w, y + 14) + (1,), (x + w * .5, y + 6) + (1,), (x - 1 + w, y + 14) + (1,), (x - 5 + w, y + 14) + (1,)], POOL, 3, .14)
            elif k == 2: f.form([(x - 2, y), (x + 2, y), (x + 2 + w, y + 7), (x - 1 + w, y + 11), (x - 5 + w, y + 10), (x - 2 + w * .6, y + 6)], BRASS, 3, .2)
            else: f.form([(x - 3.6, y), (x + 3.6, y), (x + 3 + w, y + 8) + (1,), (x - 4 + w, y + 7) + (1,)], PALE, 3, .2)
        # the near fin
        g = p['fin']; P = lambda u, v: O(about((22, -34), g)((22 + u, -34 + v))); m = f.form([P(-9, -5), P(-1, -11), P(12, -9), P(28, 1), P(44, 14), P(51, 24), P(46, 30), P(33, 28), P(16, 20), P(0, 11), P(-9, 4)], PALE, 8, .04, .14, 6)
        for k in range(3): f.stroke([P(6 + 3 * k, -2 + 5 * k), P(22 + 2 * k, 5 + 6 * k), P(38 - 1 * k, 17 + 4 * k)], PALE[2], .6, m)
        below()
    for q_ in p['burst']: splash(f, *q_)
    if p['big']:                                                     # the same tail, close to
        B = p['big']; T = [O(q) for q in B['sp']]; f.limb(T, B['w'], PALE, .0, wr, n=70)
        for k in (.25, .4, .55, .7): z, e = curve(T, k), curve(T, k + .03); g = math.atan2(e[1] - z[1], e[0] - z[0]); wd = np.interp(k, np.linspace(0, 1, len(B['w'])), B['w']); f.stroke([(z[0] + math.sin(g) * wd * .8, z[1] - math.cos(g) * wd * .8), (z[0] + math.cos(g) * 3, z[1] + math.sin(g) * 3), (z[0] - math.sin(g) * wd * .8, z[1] + math.cos(g) * wd * .8)], PALE[2], .7)
        flukes(f, T[-1][0], T[-1][1], B['a'], B['sp_'], B['k'], .03); z = curve(T, .62); barnacles(f, z[0], z[1], 6, 2, 1.1); below()
    basin(f, p, True)
    for x, y, k in p['boats']: boat(f, CX + x, GROUND + y, k)
    for x, y, z in p['drops']: f.orb(CX + x, min(GROUND - 1, GROUND + y), z, z * 1.15, POOL, .42)
    f.p = p; return f
def splash(f, x, h, w, k, seed=0, y=-6.):                             # water thrown up: one sheet, torn above, that opens, goes hollow and falls to pieces (k: 0 just now .. 1 gone)
    by = GROUND + y; g = (by - Y) / h; q = (X - CX - x) / (w * (.74 + .52 * np.clip(g, 0, 1.2) * (1 + .5 * k))); u = np.clip(q, -1, 1); body = np.sqrt(1 - u * u)
    top = body * (.40 + .34 * noise(u * 4.5 + seed * 3.1, u * 0, 3)) + .62 * body ** .7 * np.clip((noise(u * 7.5 + seed * 1.7, u * 0, 4) - .52) * 2.6, 0, 1) ** 1.3; top *= 1 - .62 * k * (1 - np.abs(u) ** 1.4) - .30 * k
    st = noise(q * w * .30, g * h * .05 + k * 3, 6); m = (np.abs(q) < 1) & (g < top) & (g > -.06) & ~((st < .16 + .34 * k) & (g > .12)) & ~((noise(X * .28, Y * .28 + seed, 8) < .46 * k) & (g > .10)); e = grow(m) & ~m & f.solid; f.rgb[e] = POOL[1]
    crest = np.clip(1 - (top - g) * h / 5.5, 0, 1); f.ink(m, POOL, np.clip(.24 + .46 * st + .22 * np.clip(g / np.maximum(top, .05), 0, 1) + .6 * crest * (.5 + st), .1, .999), .6); f.lit &= ~e
    rng = np.random.default_rng(seed + 5)
    for j in range(13):
        a = -2.75 + j * .195 + rng.uniform(-.08, .08); r_ = rng.uniform(.80, 1.28) * (1 + .22 * k); z = rng.uniform(1.1, 2.4) * (1 - .4 * k); f.orb(CX + x + math.cos(a) * r_ * w * 1.02, min(GROUND - 1, by + math.sin(a) * r_ * h * .92 + 30 * k * k), z, z * 1.2, POOL, .46, line=POOL[1])
    f.smoke([(CX + x + w * 1.05 * ((j + .5) / 10 - .5) * 2, GROUND - 3 - 1.5 * (j % 2), (4.4 + 1.6 * (j % 3)) * (1 - .6 * k), 1.35) for j in range(10)], POOL[2:], over=True, seed=seed + 3)
def star(f, cx, cy, L_, w=4.5):
    hot = np.zeros((H, W))
    for a, L in L_: hot = np.maximum(hot, np.where(poly([(cx - w * math.sin(a), cy + w * math.cos(a)), (cx + math.cos(a) * L, cy + math.sin(a) * L), (cx + w * math.sin(a), cy - w * math.cos(a))]), 1.05 - .75 * np.hypot(X - cx, Y - cy) / L, 0))
    f.glow(np.where(f.solid, 0, hot), SPRAY)
def idle(i):
    t, b, l, l2, l3 = sway(i); g = {17: .3, 18: .8, 19: 1., 20: .6, 21: .2}.get(i, 0)
    return figure(t=t, y=2 - 2.4 * b, r=.028 * l, jaw=.38 + .05 * l2 - .50 * g, gulp=g, puff=.7 * b, back=((14, -70), (45, -62 - .8 * l), (72, -38 - 1.2 * l2), (88, -6)), tail=((99, 4), (113 + 1.4 * l2, -42), (109 + 4 * l3, -80 - 1.5 * l2)), fl=(-.06 + .13 * l3, 1 - .07 * l3, .88), fin=.07 * l2, bell=.55 * math.sin(tau * 2 * t), wind=.5 + .6 * math.sin(tau * (2 * t - .2)), eye={9: .5, 10: .1, 11: .55}.get(i, 1. - .25 * g), brow=.12 * b, lamp={13: .5, 14: .75, 18: .7, 19: .5, 20: .75}.get(i, 1.))
AT = steps(BASE, None, dict(x=6, y=8, r=.05, jaw=.22, brow=.5, tail=((100, 4), (116, -36), (117, -70)), fl=(.12, .95, .88), wind=-.6, bell=-.5, fin=.12), dict(x=13, y=20, r=.10, jaw=.0, brow=.9, tail=((86, 4), (104, -44), (108, -78)), fl=(.25, .92, .88), bell=-.9, wind=-1.2, fin=.25, lamp=.8, swell=.6), dict(x=18, y=30, tail=((80, 4), (98, -54), (100, -90)), fl=(.15, .95, .88), r=.17, jaw=-.14, brow=1., eye=1.15, bell=-1.1, puff=1.2, swell=1.), dict(x=-32, y=-8, r=.30, jaw=.98, brow=.7, eye=1.2, tail=((90, 4), (96, -44), (76, -80)), fl=(-.7, 1.1, .95), bell=1.5, wind=2.4, fin=-.35, lamp=1.2, swell=-.4),
    dict(x=-70, y=2, r=-.05, jaw=-.20, brow=1., eye=.9, tail=((84, 4), (86, -50), (62, -84)), fl=(-.9, 1.1, .95), bell=-1.6, wind=2.8, fin=-.5, lamp=0., puff=.6), dict(x=-70, y=8, r=-.09, gulp=.7, bell=1.1, wind=1., puff=1.4, fin=-.2), dict(x=-52, y=10, r=-.02, jaw=-.08, gulp=1.2, eye=.6, brow=.2, lamp=.4, tail=((95, 4), (106, -45), (96, -82)), fl=(-.3, 1., .88), bell=-.7, wind=-.8, fin=.1), dict(x=-26, y=8, r=.02, jaw=.22, gulp=.5, eye=.8, lamp=.8, bell=.5, wind=-.6, tail=((98, 4), (111, -42), (105, -79)), fl=(-.12, 1., .88)), dict(BASE, x=-8, y=5, jaw=.32, bell=-.3, wind=.1))
def attack(i):                                                      # there is always room for one more house
    if i == 0: return idle(0)
    D = {3: ((-104, -20, 2.), (-92, -30, 1.5)), 4: ((-150, -40, 2.), (-120, -16, 2.4), (-168, -70, 1.6), (-60, -20, 2.2)), 7: ((-176, -12, 2.), (-150, -30, 1.8))}.get(i, ())
    f = figure(AT[i], t=i / 10, drops=D)
    if i == 4: splash(f, -64, 26, 60, .3, 2)
    if i in (5, 6): splash(f, -150, (62, 44)[i - 5], (56, 70)[i - 5], (.1, .75)[i - 5], 3)
    if i == 5: star(f, CX - 160, GROUND - 52, ((-3.6, 40), (-3.05, 54), (-2.5, 38), (2.6, 44)))
    return f
CT = steps(BASE, None, dict(y=6, r=.03, jaw=.2, puff=1., eye=.7, bell=-.4), dict(y=12, r=.07, jaw=-.04, puff=2.4, eye=.4, brow=.3, bell=.7, lift=.03, lamp=.7, tail=((99, 4), (116, -36), (116, -68)), fl=(.12, .95, .88)), dict(y=14, r=.08, jaw=-.20, puff=3.2, eye=.15, brow=.8, bell=-1.2, lift=.12, swell=.8), dict(y=-2, r=-.04, jaw=.12, puff=.8, eye=1.2, brow=.4, lift=.85, bell=1.5, wind=2.4, lamp=1.2, tail=((97, 4), (108, -48), (97, -88)), fl=(-.35, 1.1, .9), swell=0.), dict(y=-4, puff=.2, lift=1.25, bell=-1.6, wind=1.6), dict(lift=1.34, bell=1.6, wind=2.2, eye=1.), dict(lift=1.26, bell=-1.5, wind=1.5), dict(lift=1.0, bell=1.3, wind=2., puff=0.), dict(y=0, lift=.45, bell=-1.1, wind=2.6, r=0., tail=((99, 4), (112, -43), (107, -81)), fl=(-.1, 1., .88)), dict(BASE, y=5, lift=0., bell=.8, wind=-.8, jaw=.3, eye=.8), None)
def cast(i):                                                        # she blows, and the bells ring
    if i in (0, 11): return idle(0)
    f = figure(CT[i], t=i / 12); p = f.p; k = p['lift']
    if k > .3:
        c, s = math.cos(p['r']), math.sin(p['r']); u, v = -88., -44.; x, y = CX + p['x'] + 24 + u * c - v * s, GROUND + p['y'] - 66 + u * s + v * c; top = y - k * 44 + 4; g = ~f.solid
        d = np.abs(X - x - 1.4 * np.sin(Y * .16 + i * 2)) / np.interp(Y[:, 0], (top, y), (8.5, 5.5))[:, None]; st = noise(X * .7, Y * .09 + i * 1.7, 11); col = np.where((Y > top) & (Y < y + 2) & (d < 1), .16 + .62 * st + .16 * (d < .45), 0); f.glow(np.where(g, col, 0), SPRAY)
        hot = np.zeros((H, W)); w = {4: .5, 5: .8, 6: .96, 7: 1., 8: .95, 9: .85}[i]; fl = {4: .45, 5: .9}.get(i, 1.)
        for j in range(14):                                         # and it comes down round her like a bell of glass
            q = (j - 6.5) / 6.5; ex = x + 24 + q * 132 * w; tp = top - 16 - 16 * (1 - abs(q)) * w; bot = GROUND - 10; m, _, a, dd = tube([(x + q * 5, top + 2), (x + (ex - x) * .42, tp + 10 * q * q), (x + (ex - x) * .82, tp + 24 + 22 * q * q), (x + (ex - x) * .97, (tp + bot) / 2 + 14), (ex, bot)], (3.4, 3.2, 2.5, 2., 1.6), 190); br = noise(a * 15 - i * 2.3 + j * 7, a * 0 + j, 9); hot = np.maximum(hot, np.where(m & (a < fl) & (br > .14 + .30 * a), (.24 + .42 * br - .10 * a) * (1.15 - .55 * dd), 0))
        f.glow(np.where(g, hot, 0), SPRAY)
        if i >= 5: sparks(f, [(CX - 116 + 21 * j + 5 * math.sin(i + j), GROUND - 12 - 9 * abs(math.sin(i * 1.7 + j * 2.3)), 1.4) for j in range(12)], SPRAY)
        z = x + 2, top - 22
        for r_ in (16 + 5 * ((i - 4) % 3), 27 + 5 * ((i - 4) % 3)): d = np.hypot(X - z[0], Y - z[1]); an = np.abs(np.arctan2(Y - z[1], np.abs(X - z[0]))); f.glow(np.where((~f.solid) & (np.abs(d - r_) < .8) & (an < .5), .6, 0), LAMP)    # the bell, heard from inside
    return f
T_ = lambda sp, w, a, sq, k: dict(sp=sp, w=w, a=a, sp_=sq, k=k)
HV = steps(BASE, None, dict(y=0, r=.12, jaw=.5, puff=1.6, eye=1.1, brow=.4, bell=-.6, wind=.8), dict(y=14, r=-.10, jaw=.0, puff=.6, brow=.9, bell=1., tail=((97, 4), (100, -48), (84, -84)), fl=(-.5, 1.1, .92), wind=2.), dict(y=52, r=-.20, jaw=-.20, lamp=.6, bell=-1.4, tail=((90, 4), (92, -56), (76, -100)), fl=(-.3, 1.1, .95), swell=1.), dict(y=98, x=-6, r=-.14, lamp=.3, bell=1.2, tail=((80, 24), (80, -20), (74, -60)), fl=(.1, .9, .95), swell=1.4), dict(y=140, x=-14, r=-.05, bell=-.8, tail=((70, 60), (70, 40), (70, 20)), swell=2.),
    dict(up=0., swell=2.4, x=-20, y=0, big=T_(((-10, 30), (-10, 0), (-8, -36)), (24, 21, 11), .05, .75, 1.35)), dict(swell=1., big=T_(((-12, 30), (-6, -40), (4, -104)), (27, 21, 11), .18, .95, 1.5)), dict(swell=.3, big=T_(((-14, 30), (0, -56), (26, -128)), (28, 21, 11), .42, 1.08, 1.6)), dict(big=T_(((-14, 30), (-8, -70), (-34, -138)), (28, 21, 12), -.75, 1.1, 1.65)), dict(big=T_(((-14, 30), (-22, -84), (-84, -110), (-126, -52)), (29, 22, 15, 11), -2.66, 1.15, 1.85)), dict(big=T_(((-16, 30), (-28, -76), (-86, -98), (-128, -46)), (29, 22, 15, 11), -2.74, 1.18, 1.85)), dict(big=T_(((-16, 30), (-34, -50), (-82, -64), (-116, -22)), (27, 20, 14, 11), -2.6, 1.08, 1.75), swell=1.), dict(big=None, up=1., x=-8, y=92, r=.10, jaw=-.15, lamp=.6, bell=.9, tail=((90, 40), (92, 20), (90, 10)), swell=2., eye=1.), dict(x=-4, y=34, r=.12, jaw=.3, bell=-1.2, tail=((95, 4), (104, -20), (100, -44)), fl=(-.1, .9, .9), swell=.8, wind=-1.4, lamp=1.), dict(BASE, y=-4, r=.04, jaw=.46, bell=.8, wind=1., puff=1.))
def heavy(i):                                                       # she goes under, bell and all. And then the other end of her comes up
    if i == 0: return idle(0)
    D = {7: ((-60, -90, 2.4), (48, -84, 2.), (-40, -40, 2.4), (30, -30, 2.6)), 8: ((-52, -96, 2.4), (74, -92, 2.4), (-22, -60, 2.), (52, -40, 2.4)), 9: ((60, -110, 2.4), (30, -140, 2.), (20, -60, 2.4)), 14: ((-100, -44, 2.), (-60, -100, 1.8), (30, -70, 2.))}.get(i, ())
    f = figure(HV[i], t=i / 16, drops=D, burst=((-138, (172, 158, 84)[i - 10], (76, 92, 102)[i - 10], (.0, .45, .95)[i - 10], 1),) if 10 <= i <= 12 else ())
    if i in (3, 4): splash(f, 10, 22, 84, .4 + .3 * (i - 3), i)
    if i in (4, 5): sparks(f, [(CX - 60 + 15 * j + 4 * math.sin(i * 3 + j), GROUND - 16 - 7 * ((j * 3 + i) % 4), 1.6) for j in range(9)], SPRAY)
    if i in (6, 7): splash(f, -10, (52, 34)[i - 6], (52, 66)[i - 6], (.15, .7)[i - 6], 5)
    if i == 9: [sweep(f, CX - 24, GROUND - 40, 178 - 12 * k, 5.05, 3.95, 5., .8, SPRAY) for k in range(3)]
    if 10 <= i <= 12: splash(f, -134, (32, 30, 16)[i - 10], (88, 98, 104)[i - 10], (.1, .5, .9)[i - 10], 4)
    if i == 10: star(f, CX - 134, GROUND - 14, ((-2.95, 88), (-2.5, 74), (-2.05, 112), (-1.1, 104), (-.6, 84), (-.2, 100)), 6)
    if i == 14: splash(f, -20, 30, 88, .6, 2)
    return f
HT = steps(BASE, dict(x=12, y=4, r=.14, jaw=.72, eye=.2, brow=-.8, bell=1.6, wind=-2.6, lamp=.4, tail=((86, 4), (106, -40), (110, -72)), fl=(.42, 1.08, .9), fin=-.4, swell=1.), dict(x=18, y=6, r=.19, jaw=.85, eye=.1, bell=-1.7, wind=-3., lamp=.2), dict(x=13, y=10, tail=((86, 4), (104, -42), (104, -76)), fl=(.2, 1., .88), r=.09, jaw=.5, eye=.7, brow=0., bell=1.3, wind=1., lamp=.6, fin=.1), dict(x=7, y=8, r=.01, jaw=.22, brow=.9, eye=1.1, bell=-.9, wind=1.6, lamp=.9, tail=((99, 4), (114, -41), (112, -78)), fl=(.04, 1., .88), swell=.4), dict(x=3, y=5, r=-.03, jaw=.3, brow=.6, bell=.6, wind=.8, lamp=1., swell=0.), dict(x=1, y=3, r=-.01, jaw=.36, brow=.2, eye=1., bell=-.3, wind=.5, tail=BASE['tail'], fl=BASE['fl'], fin=0), None)
def hurt(i):
    if i == 6: return idle(0)
    f = figure(HT[i], t=i / 8, drops=((-112 - 12 * i, -50 + 7 * i * i - 14 * i, 2.), (-96 - 16 * i, -80 + 8 * i * i - 12 * i, 1.6)) if i < 4 else ()); return f
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=10, y=2, r=.24, jaw=1.0, eye=1.2, brow=-1., lamp=1.2, bell=1.6, wind=1.6, puff=1.4, tail=((97, 4), (110, -42), (104, -78)), fl=(-.1, 1.1, .92), fin=-.4), dict(x=6, y=4, r=.18, jaw=.95, eye=.9, bell=-1.4, wind=.6, puff=.6), dict(x=3, y=9, r=.10, jaw=.9, eye=.7, bell=1.2, wind=.8, puff=0.), dict(x=2, y=16, r=.05, jaw=.8, eye=.55, bell=-1., lamp=.85, tail=((98, 4), (112, -34), (111, -66)), fl=(.12, .9, .88)), dict(x=1, y=26, r=.02, jaw=.62, eye=.4, bell=.8, lamp=.65, brow=-.5), dict(x=0, y=40, r=.0, jaw=.42, eye=.22, bell=-.7, lamp=.45, tail=((97, 14), (106, 0), (106, -22)), fl=(.2, .85, .88)), dict(y=56, jaw=.1, eye=.0, bell=.6, lamp=.3), dict(y=74, jaw=-.15, bell=-.5, lamp=.3, tail=((97, 40), (110, 20), (116, 6))), dict(y=92, bell=.4), dict(y=106, bell=-.4), dict(y=118, bell=.3), dict(y=128, bell=-.2), dict(y=138), dict(y=146), dict(y=150))
def death(i):                                                       # at last she lets everybody out
    B = []
    for j, t0 in enumerate((3, 4, 6)):
        k = i - t0
        if k < 0 or i > 15: continue
        a = [(-72, -22), (-86, -17), (-100, -11), (-108, -8), (-116, -7), (-122, -7), (-128, -6), (-134, -6), (-140, -5), (-146, -5), (-152, -5), (-158, -5), (-164, -5)][k]; B.append((a[0] + 4 * j * (k > 3) + 16 * j * min(1, k / 6), a[1] + 1.2 * math.sin(i * 1.4 + j) + (8 if j == 2 and k < 2 else 0), i * 1.5 + j))
    f = figure(DT[min(i, len(DT) - 1)], t=i / 17, boats=tuple(B))
    if 8 <= i <= 14: sparks(f, [(CX - 50 + 17 * j + 5 * math.sin(i * 3 + j), GROUND - 14 - 6 * ((j * 3 + i) % 4), 1.4) for j in range(7)], SPRAY)
    f.gone = {11: .04, 12: .10, 13: .22, 14: .42, 15: .72, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), heavy=(heavy, 16), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[10]); VOICE, HEAVY_VOICE, LIGHT, BITS = 'kraken', 'kraken_heavy', LAMP, PALE
