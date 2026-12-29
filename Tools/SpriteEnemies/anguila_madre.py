"""La Tormenta de Abajo: fins on her hips, a thunderhead for a hairdo and lightning for hairpins. The little ones are hers."""
import kit; CANVAS = (396, 228, 238, 210); kit.canvas(*CANVAS)
from kit import *
SAF = ramp('2c1220', '6c3418', 'b46e18', 'e8a822', 'ffdc5a', 'fff5bc'); SPOT = ramp('1a1430', '33264c', '54406e'); CREAM = ramp('7c4a44', 'c8946c', 'f0d09a', 'fff3d2'); CLOUD = ramp('141832', '2a3158', '495484', '7886b0', 'b0bcd6', 'e6ecf6'); FIN = ramp('0b2f40', '15666f', '36a89e', '9ce6c6'); MOUTH = ramp('330822', '862046', 'dc5c78'); WATER = ramp('0a1a2a', '11384e', '1d6680', '46a2b2', 'b0e8e4'); VOLT = ramp('2742a8', '3a9cf0', '8ce8ff', 'e4ffff', 'ffffff')
PALETTE = SAF + SPOT + CREAM + CLOUD + FIN + MOUTH + WATER
#  the thunderhead, measured from the middle of her head: its rim, its trunk, and the anvil on top
PUFF = ((-25, -25, 10), (31, -11, 10), (-14, -32, 12), (25, -25, 13), (6, -35, 14), (-2, -45, 13), (19, -45, 15), (-20, -45, 9), (43, -45, 11), (59, -46, 9.5), (-20, -62, 8), (45, -62, 8.5), (0, -65, 8.5), (24, -65, 9.5), (-47, -50, 7), (-36, -54, 9.5), (86, -47, 6.5), (74, -50, 9), (-14, -54, 12), (60, -54, 11), (36, -54, 13.5), (10, -56, 15))
#  sp: her spine, from the water to the nape; far, near: elbow and wrist of each fin; pin: the bolt in her hand (which hand 0 far / 1 near, where it points, how long); left: how many are still in her hair
BASE = dict(sp=((32., 12.), (38., -18.), (30., -42.), (9., -60.), (-8., -72.)), fat=1., head=(-18., -79., 0.), jaw=.22, eyes=.62, brow=0., look=(-2.2, .3), cl=(0., 0., 1.), dark=0., bris=0., flash=0., far=((-46., -47.), (-22., -27.)), near=((73., -51.), (54., -25.)), pin=None, left=3, kids=(0., 0., 0., 0.), tail=((78., 4.), (101., -4.), (113., -18.), (110., -35.)), rain=.7, spark=0., neck=.6, t=0., wave=0., sink=0., drops=())
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); t = p['t']; G = lambda q: (CX + q[0], GROUND - 3 + p['sink'] + q[1]) + tuple(q[2:]); P = lambda *L: [G(q) for q in L]
    hx_, hy_, hr = p['head']; K = about((0, 0), hr, (hx_, hy_)); Q = lambda *L: P(*[K(q) for q in L]); hc, hs = math.cos(hr), math.sin(hr); o = Q((0, 0))[0]; U, V = (X - o[0]) * hc + (Y - o[1]) * hs, -(X - o[0]) * hs + (Y - o[1]) * hc
    # ---- rain, behind her: it falls from the back of the anvil
    cdx, cdy, ck = p['cl']; C = lambda x, y: (o[0] + cdx + x * ck, o[1] + cdy + (y + 25) * ck - 25)
    if p['rain'] > .02:
        hot = np.zeros((H, W))
        for j in range(46):
            x = C(40 + (j * 29) % 50, -46)[0] if j % 3 else C(-44 + (j * 17) % 30, -46)[0]; y0 = C(0, -44)[1]; q = (t * 3 + j * .377) % 1; y = y0 + q * (GROUND - 6 - y0); L = 9 + (j * 5) % 7
            if j / 46 > p['rain']: continue
            hot = np.maximum(hot, np.where((np.abs(X - x + (Y - y) * .16) < .55) & (Y > y - L) & (Y < min(GROUND - 5, y)) & (Y > y0), .30 + .25 * ((Y - y + L) / L), 0))
        f.glow(hot, VOLT)
    # ---- her tail, that comes up to see
    T = P(*p['tail']); f.limb(T, (8.5, 7.5, 5.4, 3.4), SAF, -.10, lambda q, d: -.36 * (noise(q * 9 + 3, d * 2, 5) > .60), n=46); e, e0 = T[-1], curve(T, .9); a = math.atan2(e[1] - e0[1], e[0] - e0[0]); f.form([(e[0] + math.cos(a + u) * v, e[1] + math.sin(a + u) * v) + z for u, v, z in ((2.2, 5, ()), (.75, 11, (1,)), (.35, 8, ()), (.1, 18, (1,)), (-.42, 9, ()), (-.95, 15, (1,)), (-2.2, 5, ()))], FIN, 3, .05)
    def fan(sh, el, w, lo, back):
        """An arm that is a fin: it bends, it has webbing, and it knows how to scold."""
        s0, e0_, w0 = sh, el, w; dx, dy = e0_[0] - s0[0], e0_[1] - s0[1]; L = math.hypot(dx, dy) or 1; ax, ay = w0[0] - e0_[0], w0[1] - e0_[1]; M = math.hypot(ax, ay) or 1; ax, ay = ax / M, ay / M; ox, oy = dx / L - ax, dy / L - ay; O = math.hypot(ox, oy) or 1; ox, oy = ox / O, oy / O          # out of the elbow
        tip = [(e0_[0] + ox * 11 - ax * 9, e0_[1] + oy * 11 - ay * 9 - 5), (e0_[0] + ox * 17 - ax * 1, e0_[1] + oy * 17 - ay * 1), (e0_[0] + ox * 12 + ax * 9, e0_[1] + oy * 12 + ay * 9)]
        sg = max(0., 1 - abs(dx * ay - dy * ax) / L * 1.5) * 15          # stretched out, the web hangs like a sleeve
        wb = f.form(P(s0, (s0[0] + dx * .5, s0[1] + dy * .5), e0_, (e0_[0] + ax * M * .5, e0_[1] + ay * M * .5), w0 + (1,), ((w0[0] * .6 + s0[0] * .4) + ox * 5, (w0[1] * .6 + s0[1] * .4) + oy * 5 + 2 + sg * .8) + ((1,) if sg > 4 else ()), ((w0[0] * .3 + s0[0] * .7) + ox * 5, (w0[1] * .3 + s0[1] * .7) + oy * 5 + 2 + sg)), FIN, 5, lo - .10, add=.08 * np.sin(X * .8 - Y * .5)); [f.stroke(P(e0_, ((e0_[0] + z[0]) / 2 + 1, (e0_[1] + z[1]) / 2 + 1), z), FIN[0], .6, wb) for z in ((s0[0] + (w0[0] - s0[0]) * u, s0[1] + (w0[1] - s0[1]) * u) for u in (.2, .45, .7))]
        m = f.form(P((s0[0] + dx * .6, s0[1] + dy * .6), tip[0] + (1,), (e0_[0] + ox * 7 - ax * 2, e0_[1] + oy * 7 - 1), tip[1] + (1,), (e0_[0] + ox * 7 + ax * 5, e0_[1] + oy * 7 + ay * 5), tip[2] + (1,), (e0_[0] + ax * M * .6, e0_[1] + ay * M * .6)), FIN, 4, lo + .04); [f.stroke(P(e0_, z), FIN[0], .6, m) for z in tip]
        am, aq, ad = f.limb(P(s0, (s0[0] + dx * .5 - ox * 1, s0[1] + dy * .5 - 2), e0_, (e0_[0] + ax * M * .5 + ox * 1.6, e0_[1] + ay * M * .5 + oy * 1.6), w0), (7.4, 6.6, 5., 4.4, 3.4), SAF, lo + .02, n=44); sp_ = am & (np.abs((aq * 6.4 + (0 if back else .4)) % 1 - .5) < .27 - .22 * np.abs(ad - .2)); f.ink(sp_, SPOT, .62 - .5 * ad + lo, .5)
        for k, (u, r) in enumerate(((-.9, 9), (0., 12), (.9, 9))): an0 = math.atan2(-dy, -dx) + u; f.form(P((s0[0] + dx * .16 - dy / L * 5 * (1 - k), s0[1] + dy * .16 + dx / L * 5 * (1 - k)), (s0[0] + math.cos(an0) * r, s0[1] + math.sin(an0) * r, 1), (s0[0] + dx * .16 - dy / L * 5 * (0 - k), s0[1] + dy * .16 + dx / L * 5 * (0 - k))), FIN, 2, lo + .1) if k == 1 else None
        f.limb(P((s0[0] + dx * .10 - dy / L * 7, s0[1] + dy * .10 + dx / L * 7), (s0[0] + dx * .02, s0[1] + dy * .02), (s0[0] + dx * .10 + dy / L * 7, s0[1] + dy * .10 - dx / L * 7)), (2.4, 4.4, 2.4), FIN, lo + .08, lambda q, d: .2 * np.sin(q * 24), n=20)
        for k, b in enumerate((-.75, -.25, .28, .8)): c_, s_ = math.cos(b), math.sin(b); vx, vy = ax * c_ - ay * s_, ax * s_ + ay * c_; f.limb(P((w0[0], w0[1]), (w0[0] + vx * 7, w0[1] + vy * 7), (w0[0] + vx * 13, w0[1] + vy * 13)), (3.4, 2.7, 1.3), FIN, lo + .12 + .05 * (k % 2), n=16)
        f.limb(P((w0[0] - ay * 4.6, w0[1] + ax * 4.6), w0, (w0[0] + ay * 4.6, w0[1] - ax * 4.6)), (2.2, 2.6, 2.2), CREAM, lo + .05, n=12)
    def bolt_(w, an, L, hot=1.):
        c, s = math.cos(an), math.sin(an); z = [(-9, 2.2), (L * .30, 4.2), (L * .24, .6), (L * .64, 3), (L * .58, -.6), (L, .4), (L * .50, -3.8), (L * .56, -.6), (L * .16, -4), (L * .22, -.8), (-9, -2.2)]; g = poly([(w[0] + c * u - s * v, w[1] + s * u + c * v) for u, v in z]); e = grow(g) & ~g; f.flat(e, CLOUD[1]); f.flat(g, SAF[5]); f.glow(np.where(g, .80 + .18 * np.sin(X * .7 + t * 40), 0) * hot, VOLT)
    def hold(back):
        if p['pin'] and p['pin'][0] == (0 if back else 1): w = G(p['far'][1] if back else p['near'][1]); bolt_((w[0] + 7 * math.cos(p['pin'][1]), w[1] + 7 * math.sin(p['pin'][1])), p['pin'][1], p['pin'][2])
    sp = p['sp']; near_sh, far_sh = ((sp[2][0] + sp[3][0]) / 2 + 14, (sp[2][1] + sp[3][1]) / 2 + 1), ((sp[2][0] + sp[3][0]) / 2 - 24, (sp[2][1] + sp[3][1]) / 2 + 1); hold(True); fan(far_sh, *p['far'], -.12, True)
    # ---- the frill down her back, then all of her: one body, thick as a tree
    B = P(*sp); wd = [w * p['fat'] for w in (38, 36, 30, 25, 23)]
    for k in range(9):
        q0, q1 = .10 + k * .095, .10 + (k + 1) * .095; a, b, c = curve(B, q0), curve(B, q1), curve(B, min(1, q1 + .03)); d = math.hypot(c[0] - a[0], c[1] - a[1]) or 1; nx, ny = -(c[1] - a[1]) / d, (c[0] - a[0]) / d; w = np.interp((q0 + q1) / 2, np.linspace(0, 1, 5), wd); h = 8 + 4 * (k % 2) + 1.4 * math.sin(tau * (t - k * .11)) + 6 * p['bris']; g = f.form([(a[0] + nx * (w - 5), a[1] + ny * (w - 5)), (a[0] + nx * (w + h * .5), a[1] + ny * (w + h * .5)), (b[0] + nx * (w + h), b[1] + ny * (w + h) + 3, 1), (b[0] + nx * (w - 5), b[1] + ny * (w - 5))], FIN, 3, -.02 - .06 * (k % 2)); f.stroke([(a[0] + nx * w, a[1] + ny * w), (b[0] + nx * (w + h - 2), b[1] + ny * (w + h - 2) + 2)], FIN[0], .6, g)
    m, v, q, d = tube(B, wd, 80); cq = curve(B, q[m]); c2 = curve(B, np.minimum(1, q[m] + .02)); tx, ty = c2[:, 0] - cq[:, 0], c2[:, 1] - cq[:, 1]; n_ = np.hypot(tx, ty) + 1e-6; sd = np.zeros((H, W)); sd[m] = ((X[m] - cq[:, 0]) * ty - (Y[m] - cq[:, 1]) * tx) / n_ / np.interp(q[m], np.linspace(0, 1, 5), wd); f.part(m, SAF, v + .02 + .05 * (noise(X * .3, Y * .3, 2) - .5))
    L = 105.; bu, bv = q * L, sd * 34          # her skin: up along the spine, and round her
    cell = np.full((H, W), 9.); gu, gv = np.floor(bu / 12), np.floor(bv / 12)
    for i in (-1, 0, 1):
        for j in (-1, 0, 1): cu, cv = gu + i, gv + j; h1, h2 = np.sin(cu * 12.9 + cv * 78.2) * 43758.5, np.sin(cu * 39.3 + cv * 11.1) * 24634.6; h1, h2 = h1 - np.floor(h1), h2 - np.floor(h2); cell = np.minimum(cell, np.hypot(bu / 12 - cu - .2 - .6 * h1, bv / 12 - cv - .2 - .6 * h2) / (.55 + .75 * h2))
    belly = m & (sd > .40 + .05 * np.sin(bu * .6)) & (q < .93)
    bl = m & (cell < .44) & ~belly; f.ink(bl, SPOT, v + .02, .5); f.ink(bl & (cell < .16), SPOT, v + .22, .5)
    if p['spark'] > 0: f.glow(np.where(bl & (cell < .36), p['spark'] * (1.05 - cell * 1.4) * (.75 + .25 * np.sin(bu * .3 - t * 60)), 0), VOLT)
    f.ink(belly, CREAM, v + .04, .5); f.flat(belly & ((bu % 8.4) < 1.), CREAM[0]); f.ink(belly & ((bu % 8.4) >= 1.) & ((bu % 8.4) < 2.3), CREAM, v - .16, .4); f.flat(m & (np.abs(sd - .40 - .05 * np.sin(bu * .6)) < .018) & (q < .93), SAF[1])
    # ---- the cloud behind her head, then the head
    def puff(ids):
        best = np.full((H, W), -9e9); lv = np.zeros((H, W)); br = p['bris']
        for k in ids:
            x, y, r = PUFF[k]; x, y = x + 1.1 * math.sin(tau * (t + k * .21)), y + .9 * math.cos(tau * (t + k * .33)); u = math.hypot(x - 10, y + 30) or 1; x, y = x + (x - 10) / u * 7 * br, y + (y + 30) / u * 9 * br; x, y = C(x, y); r = r * ck * (1 + .05 * math.sin(tau * (2 * t + k * .37)))
            d2 = (X - x) ** 2 + (Y - y) ** 2; an = np.arctan2(Y - y, X - x); R = r * (1 + (.34 * br * np.abs(np.sin(an * 5 + k)) ** 3 if br > .02 else 0)); z2 = 1 - d2 / (R * R); z = np.where(z2 > 0, np.sqrt(np.clip(z2, 0, 1)) * r + (k % 3) * 1.2, -9e9); g = z > best; best[g] = z[g]; lv[g] = np.clip(.40 + .56 * ((X - x) / r * LX + (Y - y) / r * LY + np.sqrt(np.clip(z2, 0, 1)) * LZ), 0, 1)[g]
        m = best > -1e8; y0 = C(0, -58)[1]; f.part(m, CLOUD, lv - .04 + .16 * (noise(X * .16 + .3 * math.sin(tau * t), Y * .22, 5) - .5) - .22 * np.clip((Y - y0) / 46, 0, 1) - .26 * p['dark'] + p['flash'] * .55 * np.clip(noise(X * .06 + 7 * p['flash'], Y * .09 + 3, 14) * 2.2 - .9, 0, 1)); fl = p['flash']
        if fl > .3: n = noise(X * .06 + 7 * fl, Y * .09 + 3, 14) + .16 * (lv - .5); f.glow(np.where(m & (n > .74 - .16 * fl), fl * (.50 + 2.6 * (n - .74 + .16 * fl)), 0), VOLT)
        return m
    puff((0, 1, 2, 3, 4)) if ck > .04 else None
    j = p['jaw']; jd = 10 * j
    f.form(Q((16, 6), (2, 9), (-20, 7), (-39, 4 + jd * .3), (-49, -1 + jd * .8, 1), (-51, 8 + jd), (-43, 18 + jd), (-24, 25 + jd * .9), (0, 26 + jd * .5), (18, 20)), SAF, 9, .0, .08, 2); f.form(Q((-46, 9 + jd), (-38, 17 + jd), (-22, 23 + jd * .9), (0, 25 + jd * .5), (-6, 18 + jd * .5), (-26, 14 + jd * .9)), CREAM, 4, .04); [f.stroke(Q((x, 14 + jd * .9 + abs(x + 22) * -.12), (x + 3, 23 + jd * .8 - abs(x + 22) * .1)), CREAM[1], .6) for x in (-34, -25, -16, -7)]
    hole = ring(Q((-45, 4 + jd * .7), (-38, -3), (-18, 0), (6, 2), (12, 7), (-4, 10 + jd * .4), (-26, 8 + jd * .8))); f.flat(hole, MOUTH[0]); f.ink(hole & (j > .3) & (((U + 14) / 18) ** 2 + ((V - 9 - jd * .7) / (2.4 + 2.6 * j)) ** 2 < 1), MOUTH, .7, .3)
    h = f.form(Q((-41, -4), (-43, -11), (-36, -18), (-24, -22), (-10, -29), (8, -29), (23, -20), (29, -4), (26, 12), (16, 21), (8, 14), (2, 6), (-14, 3.6), (-30, 3)), SAF, 13, .06, .06, 5)
    cu, cv = np.floor(U / 9), np.floor(V / 9); cell2 = np.full((H, W), 9.)
    for a in (-1, 0, 1):
        for b in (-1, 0, 1): x, y = cu + a, cv + b; h1, h2 = np.sin(x * 21.9 + y * 58.2) * 43758.5, np.sin(x * 9.3 + y * 31.1) * 24634.6; h1, h2 = h1 - np.floor(h1), h2 - np.floor(h2); cell2 = np.minimum(cell2, np.hypot(U / 9 - x - .2 - .6 * h1, V / 9 - y - .2 - .6 * h2) / (.5 + .7 * h2))
    g = h & (cell2 < .40) & ((U > 9) | (V < -19)); f.ink(g, SPOT, relief(h, 13) + .02, .5)
    f.limb(Q((-40, 1.6), (-26, 3), (-10, 4.4), (4, 7), (12, 13)), (1.7, 2., 2., 1.7, 1.1), SAF, -.12, n=34); f.teeth(Q((-39, 3.6))[0], Q((2, 7.6))[0], 7, 4.6 + 2.6 * j, CREAM, .84, .62)
    f.teeth(Q((-49, 5 + jd * .8))[0], Q((0, 12 + jd * .35))[0], 7, -(8.8 + 1.5 * j), CREAM, .99, .52)
    f.stroke(Q((14, -2), (19, 5), (17, 13)), SAF[1], .8, h); f.stroke(Q((19, -4), (24, 4), (22, 12)), SAF[1], .7, h)
    for x, y in ((-37, -15), (-30, -19)): f.limb(Q((x, y), (x - 2.4, y - 4), (x - 5, y - 5.4)), (2.4, 2., 1.8), SAF, .08, n=14); z = Q((x - 5.4, y - 5.6))[0]; f.flat(np.hypot(X - z[0], Y - z[1]) < 1.1, SAF[0])
    for k, (ex, w) in enumerate(((-23.5, 5.4), (-3, 7.4))):          # she is looking at you over it all
        ey, oe = -9.4, p['eyes']; f.ink(h & (((U - ex) / (w + 2.6)) ** 2 + ((V - ey) / (w + 1.8)) ** 2 < 1), SPOT, .55, .3); g = ((U - ex) / w) ** 2 + ((V - ey) / (w * .92)) ** 2 < 1; top = ey - w * .92 + 2 * w * .92 * (1 - min(1.1, oe)) + (.16 if k == 0 else -.16) * (U - ex) * (1 + p['brow']); f.ink(g, FIN, .55 - .1 * (V < ey - 4), .3); f.flat(g & (V > top), CREAM[3]); lx, ly = ex + p['look'][0] * w / 7, ey + 1.4 + p['look'][1]; iq = np.hypot(U - lx, V - ly); f.flat(g & (V > top) & (iq < w * .52), FIN[1]); f.glow(np.where(g & (V > top) & (iq < w * .44), (.55 + .5 * p['flash'] + .4 * p['spark']) * (1.3 - iq / w), 0), VOLT); f.flat(g & (V > top) & (np.abs(U - lx) < w * .13) & (np.abs(V - ly) < w * .42), SPOT[0]); f.flat(g & (np.abs(V - top) < .75), SPOT[0])
        f.stroke(Q((ex - w, ey + 1), (ex - w * .4, ey + w * .92), (ex + w * .5, ey + w * .9), (ex + w, ey + .6)), SPOT[0], .5); s_ = 1 if k else -1
        for u in ((.55, 1.0, 1.4) if k else (-.6, -1.1)): z = 2 * (1 - oe) * w * .9; f.stroke(Q((ex + u * w * .8, ey - w * .55 + z * .6), (ex + u * w * 1.18 + s_ * 1.4, ey - w * .95 + z * .6)), SPOT[0], .8)
        b = 2.6 * p['brow']; f.form(Q((ex - w - 2, ey - w - (.6 - b if k else 1.4 + b * .4)), (ex, ey - w - 5.4 + b * .3), (ex + w + 2, ey - w - (1.6 + b * .4 if k else .4 - b)), (ex + w * .4, ey - w - 1.4 + b * .3), (ex - w * .4, ey - w - 1.4 + b * .3)), CLOUD, 2, .0)
    z = Q((-17, 12 + jd * .9))[0]; f.flat(np.hypot(X - z[0], Y - z[1]) < 1.7, SPOT[0])
    if ck > .04:
        pins = ((38, -36, .5, 26), (66, -58, -.62, 20), (-20, -40, 2.55, 26))[:p['left']]
        for x, y, a, L_ in pins: z = C(x, y); bolt_((z[0], z[1]), a + .05 * math.sin(tau * t), L_ * ck, .85)
        puff(range(5, 22))
        for k, (x, y, r) in enumerate(((33, -5, 5), (30, -13, 6), (-27, -23, 5.4), (24, -21, 6.6), (-19, -28, 6), (15, -27, 6.6), (-9, -31, 6.6), (3, -31, 7))): z = C(x, y + .7 * math.sin(tau * (t + k * .3))); f.orb(z[0], z[1], r * ck, r * .9 * ck, CLOUD, .04 - .2 * p['dark'] - (.1 if x > 20 else 0), line=CLOUD[1]); f.stroke([(z[0] - r * .4, z[1] + r * .3), (z[0] + r * .2, z[1] + r * .4), (z[0] + r * .4, z[1] - r * .1), (z[0], z[1] - r * .2)], CLOUD[2 if x < 20 else 1], .55)
        for a_, b_, c_ in (((-30, -47), (-18, -43), (-6, -46)), ((26, -45), (40, -40), (54, -43)), ((62, -46), (72, -43), (80, -46)), ((4, -50), (12, -46), (22, -48))): f.stroke([C(*a_), C(*b_), C(*c_)], CLOUD[1], .8, f.solid)
    # ---- a necklace of ball lightning, and the other fin
    N = P(*[(sp[4][0] - 21 + 7.4 * k, sp[4][1] + 26 + 7 * math.sin(math.pi * k / 6) + 1.6 * k) for k in range(7)]); f.stroke(N, SPOT[0], .8)
    for k, z in enumerate(N): r = (2.4, 2.9, 3.4, 4.2, 3.4, 2.9, 2.4)[k]; f.orb(z[0], z[1], r, r, WATER, .2); dd = np.hypot(X - z[0], Y - z[1]); f.glow(np.where(dd < r * .8, p['neck'] * (1.25 - dd / r * .7) + .12 * math.sin(tau * (2 * t + k / 7)), 0), VOLT)
    fan(near_sh, *p['near'], .05, False); hold(False)
    # ---- her children
    def kid(x, dive, k, s_, ph):
        if dive >= .98: return
        y = 30 * dive; w = 1.6 * math.sin(tau * (t + ph)); n1 = G((x, -1.5)); hx, hy = x - 4 * k * s_ + w, -17 * k + y; f.limb([n1, G((x + 3 * k * s_, -5 * k + y)), G((x + 1 * k + w * .5, -12 * k + y)), G((hx, hy))], (4.6 * k, 4.4 * k, 4 * k, 3.8 * k), SAF, .04, lambda q, d: -.4 * ((q * 6 % 1) < .28), n=24); z = G((hx - 2.6 * k * s_, hy)); f.orb(z[0], z[1], 6.4 * k, 5.2 * k, SAF, .10)
        for e, r in ((-2.2, 1.9), (2.4, 2.3)): f.flat(np.hypot(X - z[0] - e * k, Y - z[1] + 1.4 * k) < r * k, CREAM[3]); f.flat(np.hypot(X - z[0] - e * k + .7 * s_, Y - z[1] + 1.2 * k) < .95 * k, SPOT[0])
        f.flat((np.abs(X - z[0] + 1.6 * k * s_) < 2.6 * k) & (np.abs(Y - z[1] - 2.6 * k) < .8), MOUTH[1]); f.flat((np.abs(X - z[0] + 2.4 * k * s_) < .7) & (np.abs(Y - z[1] - 3.4 * k) < .9), CREAM[3])
        for a, b, r in ((-3, -5.4, 2.6), (3, -5.6, 2.8), (0, -7.4, 3.2)): f.orb(z[0] + a * k, z[1] + b * k, r * k, r * k * .9, CLOUD, .16, line=CLOUD[1])
        if p['spark'] > .3: f.glow(bolt((z[0] - 3, z[1] - 9 * k), (z[0] + 4 * s_, z[1] - 17 * k), int(t * 24) + int(x) + 200, 2.4, .8, 0) * p['spark'], VOLT)
    kd = p['kids']; kid(-40, kd[1], .82, 1, .3); kid(70, kd[3], .8, -1, .8)
    # ---- the cistern
    wy = GROUND - 2; wv = p['wave']; d = ((X - CX - 12) / (92 + 10 * wv)) ** 2 + ((Y - wy) / 7.4) ** 2; tp = wy - 4 + 1.5 * np.sin(X * .15 + tau * t) + 1.1 * np.sin(X * .33 - tau * t * 2) - 3.4 * wv * np.abs(np.sin(X * .11 + t * 9)); below = Y > wy + 4; f.solid &= ~below; f.lit &= ~below; m = (d < 1 + .10 * np.sin(X * .25 - tau * t)) & (Y > tp); f.part(m, WATER, .30 + .24 * np.sin(X * .15 + Y * .9 - tau * t) + .34 * (Y < tp + 1.8), line=WATER[1]); f.norim |= m
    for x, w in ((32, 38), (-40, 8), (-62, 10), (84, 10)): f.ink((np.abs(((X - CX - x) / w) ** 2 + ((Y - wy + 1) / 3.4) ** 2 - 1) < .20) & m & (Y > wy - 1), WATER, np.full((H, W), .9), 0)
    f.ink(m & (np.abs(((X - CX + 6 + 1.5 * np.sin(Y * 1.4 + tau * t)) / 15)) < 1) & (np.abs((Y - wy) % 3 - 1) < .55) & (np.sin(X * .5 + Y) > -.2), SAF, .62, 0)
    kid(-62, kd[0], 1.05, 1, 0.); m2 = m & (np.abs(X - CX + 62) < 9) & (Y > wy + .4); f.ink(m2, WATER, .34 + .24 * np.sin(X * .15 + Y * .9 - tau * t), .5)
    for x, y, z in p['drops']: f.orb(CX + x, GROUND + y, z, z * 1.25, WATER, .3)
    if p['rain'] > .1:
        for j in range(int(7 * p['rain'])): x = CX + (38 + (j * 31) % 58 if j % 2 else -72 + (j * 23) % 40); q = (t * 3 + j * .29) % 1; f.flat(m & (np.abs(((X - x) / (1 + 5 * q)) ** 2 + ((Y - wy + .4 - j % 3) / (.6 + 1.8 * q)) ** 2 - 1) < .5) & (q < .8), WATER[4])
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); tap = max(0., math.sin(tau * 4 * t)) * (.5 < t < .76)
    return figure(t=t, sp=((32, 12), (38 + .8 * l, -18 - .5 * b), (30 + 1.2 * l, -42 - 1.0 * b), (9 + 1. * l2, -60 - 1.4 * b), (-8 + .8 * l2, -72 - 1.6 * b)), fat=1 + .012 * b, head=(-18 + 1.2 * l2, -79 - 1.9 * b, .028 * l2), jaw=.22 + .06 * l3, eyes={10: .3, 11: .05, 12: .35}.get(i, .62), look=(-2.2 + .5 * l3, .3), cl=(.9 * l3, .8 * l2, 1 + .008 * l3), far=((-46 + .6 * l, -47 - 1.2 * b), (-22 + .6 * l, -27 - .6 * b)), near=((73 + 1.4 * l, -51 - 1.4 * b), (54 + .8 * l, -25 - .7 * b - 2.4 * tap)), tail=((78, 4), (101 + 1.4 * l, -4), (113 + 2.4 * l2, -18 + l), (110 + 5 * l3, -35 + 2 * l2)), flash={4: .75, 5: .4, 18: .5}.get(i, 0.), neck=.55 + .15 * l2, kids=(.10 + .10 * l, .14 + .12 * l2, 0, .16 + .12 * l3))
def pose(d, i, **k): return figure(**{**d, **k, 't': i / 24})
#  she takes a hairpin out, and you had better run
AT = steps(BASE, None, dict(sp=((32, 12), (40, -17), (34, -41), (13, -60), (-4, -73)), head=(-14, -81, .05), far=((-58, -64), (-48, -94)), dark=.25, brow=.6, eyes=.72, cl=(-1, 1, 1.), kids=(.3, .35, 0, .3)), dict(sp=((32, 12), (42, -17), (38, -41), (18, -61), (1, -75)), head=(-9, -83, .10), far=((-54, -84), (-38, -118)), left=2, pin=(0, 2.7, 26), dark=.45, brow=1., eyes=.85, cl=(-2, 1, 1.), jaw=.4, flash=.3), dict(sp=((32, 12), (44, -16), (42, -40), (23, -61), (7, -76)), head=(-2, -85, .17), far=((-52, -92), (-52, -132)), pin=(0, -2.2, 34), dark=.6, brow=1.2, eyes=1., cl=(-4, 2, .98), jaw=.65, flash=.5, near=((78, -56), (57, -30)), kids=(.6, .7, 0, .5)),
    dict(sp=((29, 12), (30, -18), (14, -44), (-10, -60), (-29, -70)), head=(-40, -76, -.08), far=((-76, -92), (-102, -100)), pin=(0, 2.75, 42), cl=(9, -3, 1.03), jaw=1., near=((60, -66), (74, -84)), flash=.7, wave=.5), dict(sp=((28, 12), (25, -17), (4, -39), (-22, -52), (-42, -58)), head=(-54, -62, -.16), far=((-84, -66), (-112, -44)), pin=(0, 2.42, 50), cl=(11, 3, 1.04), jaw=1.25, near=((46, -62), (62, -84)), flash=1., spark=.5, wave=1., kids=(1., 1., 0, .8), eyes=1.1), dict(head=(-52, -63, -.13), far=((-82, -65), (-110, -40)), pin=(0, 2.5, 44), jaw=.9, flash=.4, cl=(5, 4, 1.02), spark=.2),
    dict(sp=((30, 12), (31, -18), (17, -43), (-6, -59), (-23, -70)), head=(-34, -76, -.04), far=((-68, -66), (-80, -48)), pin=None, jaw=.4, flash=.15, spark=0., cl=(-3, 2, 1.), near=((66, -58), (60, -36)), dark=.4, wave=.5, brow=.6, eyes=.8, kids=(.7, .8, 0, .5)), dict(sp=((32, 12), (36, -18), (26, -42), (5, -60), (-12, -71)), head=(-22, -78, .02), far=((-52, -52), (-34, -32)), jaw=.25, flash=0., dark=.2, cl=(-2, 0, 1.), near=((73, -52), (54, -27)), wave=.2, brow=.3, eyes=.7, kids=(.4, .5, 0, .3)), dict(BASE, dark=.08, left=3, head=(-19, -79, .01), kids=(.2, .25, 0, .2)))
def attack(i):
    if i == 0: return idle(0)
    f = pose(AT[i], i, drops=[(-134 + k * 9, -6 - ((k * 17) % 26) - (i - 5) * 12 + 7 * (i - 5) ** 2, 2.6 - .3 * (k % 3)) for k in range(9)] if i in (5, 6) else ())
    if i == 4: sweep(f, CX - 44, GROUND - 74, 92, 4.6, 3.3, 13, .95, VOLT)
    if i in (5, 6):
        k = i - 5; o = (CX - 153, GROUND - 6); hot = np.zeros((H, W))
        for j in range(5): hot = np.maximum(hot, bolt(o, (o[0] + (-46, -28, 4, 34, 52)[j] * (1 + .15 * k), o[1] - (12, 44, 58, 40, 6)[j] * (1 + .1 * k)), 5 * i + j, 6, 1.5 - .5 * k, 1) * (1 - .35 * k))
        f.glow(np.maximum(hot, blast(o[0], o[1], 30 + 8 * k, 1.4 - .7 * k, i, .8)) * (~f.solid) * (Y < GROUND), VOLT)
    return f
#  open sky: first it goes quiet, then you see it, then you hear it
RISE = dict(sp=((32, 12), (36, -22), (26, -52), (6, -76), (-8, -90)), head=(-17, -98, .06), far=((-54, -84), (-74, -112)), near=((66, -86), (90, -110)), kids=(1., 1., 0, 1.))
HV = steps(BASE, None, dict(sink=5, sp=((32, 12), (40, -17), (34, -38), (12, -53), (-6, -62)), head=(-17, -69, .06), dark=.3, brow=.7, eyes=.5, far=((-48, -40), (-26, -22)), kids=(.4, .5, 0, .4), rain=.4, neck=.3), dict(sink=10, dark=.65, eyes=.25, cl=(0, 3, .95), kids=(.8, .9, 0, .8), rain=.15, neck=.12, jaw=.05), dict(sink=13, dark=.95, eyes=.08, cl=(0, 4, .92), rain=0., kids=(1., 1., 0, 1.), neck=0.), dict(RISE, sink=2, dark=.95, eyes=1., cl=(0, 6, .98), flash=.35, neck=.5, jaw=.4, bris=.2, spark=.2, wave=.6), dict(sink=-4, cl=(-2, -1, 1.08), flash=.65, spark=.45, jaw=.7, neck=.9, bris=.35, head=(-16, -101, .09)), dict(cl=(-6, -1, 1.12), flash=.45, spark=.6, eyes=1.15, far=((-56, -90), (-72, -122)), near=((66, -92), (86, -122))), dict(cl=(-8, 0, 1.13), flash=.9, spark=.8, head=(-14, -102, .12)),
    dict(sink=0, sp=((30, 12), (30, -20), (15, -46), (-8, -66), (-25, -77)), head=(-36, -84, -.12), far=((-74, -70), (-100, -50)), near=((62, -66), (84, -84)), cl=(-4, 0, 1.12), jaw=1.3, flash=1., spark=1., bris=.5, brow=1.2, wave=1.2, neck=1.1), dict(flash=.6, head=(-35, -83, -.10), jaw=1.2, spark=.7), dict(flash=1., jaw=1.25, spark=.9, cl=(-2, 0, 1.10), head=(-37, -83, -.13)), dict(flash=.4, spark=.4, jaw=.8, bris=.2, cl=(0, 1, 1.06), wave=.7, dark=.75), dict(sp=((32, 12), (35, -18), (24, -42), (2, -60), (-15, -71)), head=(-25, -78, -.03), far=((-58, -54), (-42, -34)), near=((72, -56), (62, -34)), flash=.15, spark=.15, jaw=.4, bris=.05, cl=(1, 1, 1.03), rain=1., dark=.5, brow=.5, wave=.4, eyes=.8, neck=.7), dict(BASE, dark=.3, rain=1., head=(-20, -78, .02), cl=(-1, 0, 1.01), kids=(.6, .7, 0, .5)), dict(BASE, dark=.15, rain=.9, kids=(.4, .4, 0, .3)), dict(BASE, dark=.05, rain=.8, kids=(.2, .25, 0, .2)))
def heavy(i):
    if i == 0: return idle(0)
    f = pose(HV[i], i, drops=[(-160 + k * 7, -8 - ((k * 23) % 50) - (i - 8) * 14 + 6 * (i - 8) ** 2, 2.8 - .3 * (k % 3)) for k in range(12)] if 8 <= i <= 10 else ()); o = (CX - 150, GROUND - 3); top = (CX - 70, GROUND - 150) if i < 8 else (CX - 82, GROUND - 138); hot = np.zeros((H, W))
    if i in (5, 6): hot = bolt(top, (top[0] - 22, top[1] + 50 + 40 * (i - 5)), i, 7, .8, 1) * .6
    if i == 7: hot = np.maximum(bolt(top, o, 21, 9, .9, 2) * .8, blast(o[0], o[1], 13, .9, 2, .6))
    if i in (8, 10):
        s_ = 21 if i == 8 else 44; hot = np.maximum(bolt(top, o, s_, 9, (4.6, 3.4)[i == 10], 5), bolt((top[0] - 20, top[1] + 4), (o[0] - 34, o[1] - 30 + 28 * (i == 10)), s_ + 3, 8, 1.6, 2)); hot = np.maximum(hot, bolt((top[0] + 10, top[1] + 12), (o[0] + 46, o[1]), s_ + 5, 7, 1.5, 1))
    if i in (9, 11): hot = bolt(top, o, 21 if i == 9 else 44, 9, 1.3, 1) * (.75 if i == 9 else .5)
    if 8 <= i <= 11: k = i - 8; hot = np.maximum(hot, blast(o[0], o[1] - 3, (40, 48, 54, 56)[k], (1.45, .85, 1.1, .4)[k], 3 + k, .75)); r_ = 58 + 15 * k; hot = np.maximum(hot, np.where((np.abs(np.hypot(X - o[0], (Y - o[1]) * 1.5) - r_ * .9) < 1.8 - .3 * k) & (X > 4), .7 - .15 * k, 0) if k else 0)
    if 5 <= i <= 11: f.glow(hot * ~f.solid * (Y < GROUND) * (X > 3), VOLT)
    return f
#  she rubs her fins together until everything stands on end
CT = steps(BASE, None, dict(eyes=.4, far=((-46, -52), (-10, -40)), near=((66, -54), (24, -36)), brow=.4, dark=.15, head=(-17, -78, .04), kids=(.1, .1, 0, .1)), dict(eyes=.12, far=((-44, -46), (-2, -32)), near=((64, -48), (12, -42)), dark=.3, neck=.8, spark=.15), dict(far=((-46, -52), (-8, -44)), near=((66, -54), (18, -30)), spark=.35, bris=.2, neck=1., head=(-18, -79, .0)), dict(eyes=.9, far=((-52, -62), (-60, -34)), near=((76, -62), (84, -32)), spark=.7, bris=.6, neck=1.2, flash=.4, jaw=.5, cl=(0, -2, 1.04), dark=.35, fat=1.03, head=(-18, -82, .03)), dict(eyes=1.15, spark=1.05, bris=1., flash=.7, jaw=.8, cl=(0, -4, 1.07), brow=-.6, far=((-54, -66), (-66, -38)), near=((77, -66), (89, -36))), dict(bris=1.1, spark=1.1, flash=.5), dict(bris=1.05, spark=1.05, flash=.8, eyes=1.05), dict(bris=.75, spark=.75, flash=.35, jaw=.5, cl=(0, -2, 1.04), eyes=.9), dict(bris=.35, spark=.4, flash=.15, jaw=.3, cl=(0, 0, 1.01), brow=.2, dark=.2, fat=1.01, head=(-18, -80, .01), far=((-50, -54), (-36, -30)), near=((75, -56), (66, -30)), neck=.9), dict(bris=.08, spark=.12, flash=0., eyes=.7, far=BASE['far'], near=BASE['near'], neck=.7, dark=.08, cl=(0, 0, 1.), fat=1.), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = pose(CT[i], i)
    if 3 <= i <= 9:
        k = min(1., (.35, .7, 1., 1., 1., .7, .4)[i - 3]); hot = np.zeros((H, W)); R_ = [(math.cos(a) * 104 + 8, -70 - math.sin(a) * 84) for a in np.linspace(-.35, math.pi + .35, 9)]
        for j in range(8):
            if (j * 3 + i) % 4 != 0 or k > .6: hot = np.maximum(hot, bolt((CX + R_[j][0], GROUND + R_[j][1]), (CX + R_[j + 1][0], GROUND + R_[j + 1][1]), i * 9 + j, 6, 1.1, 0) * k * (.55 + .45 * ((i + j) % 2)))
        f.glow(hot * ~f.solid * (Y < GROUND - 3) * (Y > 2), VOLT)
    return f
HT = steps(BASE, dict(sp=((32, 12), (45, -15), (44, -38), (26, -58), (11, -72)), head=(4, -80, .24), jaw=1., eyes=.1, brow=-.8, cl=(-12, 3, .94), far=((-28, -70), (-50, -88)), near=((90, -60), (104, -80)), flash=.6, kids=(.7, .7, 0, .7), wave=.7, neck=1.2, rain=1.), dict(sp=((32, 12), (48, -14), (52, -35), (36, -55), (22, -68)), head=(16, -76, .36), jaw=1.2, eyes=.06, cl=(-19, 6, .90), far=((-14, -72), (-34, -98)), near=((98, -58), (116, -76)), wave=1., kids=(1., 1., 0, 1.)), dict(sp=((32, 12), (43, -16), (42, -40), (23, -60), (7, -73)), head=(-1, -81, .18), jaw=.7, eyes=.4, cl=(6, -4, 1.02), far=((-36, -62), (-40, -38)), near=((84, -58), (70, -36)), flash=.2, wave=.6), dict(sp=((32, 12), (37, -18), (27, -42), (5, -60), (-13, -71)), head=(-24, -78, -.05), jaw=.4, eyes=.7, brow=1., cl=(7, 0, 1.03), far=((-49, -48), (-26, -28)), near=((72, -52), (54, -27)), flash=0., wave=.3, kids=(.6, .6, 0, .5)), dict(BASE, brow=.7, head=(-19, -79, .03), cl=(-3, 0, 1.), kids=(.35, .4, 0, .3), eyes=.7), dict(BASE, brow=.3, cl=(1, 0, 1.), kids=(.2, .25, 0, .2)), None)
def hurt(i): return idle(0) if i == 6 else pose(HT[i], i)
#  the storm rains itself out
UPSET = dict(far=((-46, -56), (-34, -84)), near=((64, -62), (36, -88)))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(BASE, head=(-10, -82, .10), jaw=.9, eyes=1.15, brow=-1., cl=(4, -6, 1.06), flash=1., rain=1., bris=.4, wave=.6, kids=(.3, .3, 0, .3), sp=((32, 12), (41, -17), (36, -42), (17, -62), (0, -75))), dict(flash=.3, cl=(0, 0, .92), rain=1.1, left=2, bris=0., look=(0, -2.4), dark=-.15, jaw=.6), dict(flash=0., cl=(0, 2, .76), left=1, dark=-.3, look=(.4, -3), neck=.4), dict(UPSET, cl=(0, 2, .58), left=0, look=(0, -3.2), head=(-14, -79, .04), jaw=.5, kids=(.1, .1, 0, .1)), dict(cl=(0, 2, .38), rain=.8, neck=.25), dict(cl=(0, 2, .16), rain=.4), dict(cl=(0, 0, 0.), rain=0., eyes=.9, brow=-1.4, jaw=.2, neck=.12, look=(-2.4, 0)), dict(sink=16, eyes=.6, look=(-2.4, 1), wave=.3, neck=0., kids=(.1, .1, 0, .1)), dict(sink=40, eyes=.35), dict(sink=66, eyes=.12, kids=(.3, .2, 0, .3)), dict(sink=92, kids=(.6, .5, 0, .6)), dict(sink=112, kids=(.9, .9, 0, .9)), dict(sink=130, kids=(1., 1., 0, 1.), wave=0.))
def death(i):
    f = pose(DT[min(i, len(DT) - 1)], i, drops=[(-20 + (k * 29) % 90 - 40, -40 - ((k * 37 + i * 23) % 60), 2.2) for k in range(9)] if 4 <= i <= 7 else ())
    k = {8: .18, 9: .36, 10: .56, 11: .66, 12: .66, 13: .56, 14: .40, 15: .2}.get(i, 0)                    # and afterwards, what there always is
    if k: r = np.hypot(X - CX - 14, (Y - GROUND + 4) * .94); q = np.floor((r - 84) / 3.6).astype(int); g = (q >= 0) & (q < 6) & (BAYER < k) & ~f.solid & (Y < GROUND - 4); f.airrgb[g] = np.array([WATER[3], FIN[2], FIN[3], SAF[4], SAF[3], MOUTH[2]], np.uint8)[np.clip(q, 0, 5)[g]]; f.air |= g
    f.gone = {13: .12, 14: .40, 15: .75, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 16), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, LIGHT, BITS = 'serpent', VOLT, SAF; HEAVY_VOICE = 'fallenstar_nova'
