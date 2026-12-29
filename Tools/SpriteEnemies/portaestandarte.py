"""Portaestandarte Roto: the pole is broken, the banner is in rags and the company fits on a piece of string. He still stands where they told them to stand."""
import kit; CANVAS = (336, 200, 208, 176); kit.canvas(*CANVAS)
from kit import *
FLAG = ramp('06241f', '0f4c3b', '1e7e56', '44b26e', '98e4a0'); GOLD = ramp('4a2410', 'a0621c', 'e0a030', 'ffdc6a', 'fffbd0'); COAT = ramp('1b1118', '46302e', '785644', 'ae8a68', 'dcc49e'); IRON = ramp('15182a', '3c4358', '737d92', 'b2bcc8', 'eef2f2'); SNOW = ramp('44486c', '8c94b4', 'c8d0e0', 'eef2f6', 'ffffff'); SKIN = ramp('381a2c', '94504e', 'd68c70', 'f6c09a'); WOOD = ramp('28161e', '684232', 'a8784e', 'e0bc8a'); BLOOD = ramp('4c0c1c', 'a82430', 'd8504a'); SOUL = ramp('0c4a4a', '1f9a8c', '68e8c0', 'ccffe6', 'ffffff')
PALETTE = FLAG + GOLD + COAT + IRON + SNOW + SKIN + WOOD + BLOOD
UP, DOWN = 62., 38.                                                      # how much pole there is above and below the hand that carries it
#  pole: the hand that carries it and its lean (0 upright, + the broken end goes to her); h2: where the other hand holds (up from the first); ft, fb: the upper and the lower edge of the banner, from the pole to the rags; ph: how far the folds have run
#  slide: how far the hand has slid down the pole; hy: the helmets thrown up; rise: the helmets pull at their cord like balloons; ghost: somebody is wearing them again; sun: the eyes of the sun light up
#  rest: where the near hand lies when it lets go; loose: the two corners of the cloth when it is no longer the pole that holds it; watch: where the others stand when they take over; front: the pole lies in front of everything
#  helms: how the helmets of the others swing; soul: they look; finial: how the broken eagle hangs; drape: the banner lies over him (0..1)
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., pole=(-24., -41., -.05), h2=22., ft=((20., -7.), (43., 0.), (65., -9.), (87., -1.)), fb=((18., 3.), (40., 10.), (61., 3.), (81., 15.)), ph=0., helms=0., soul=0., finial=0., head=(0., 0., 0.), eyes=.75, brow=.2, jaw=0., beard=0., f1=(-10., 0.), f2=(16., 0.), e1=(9., -33.), breath=None, drape=0., bits=(), held=1, slide=0., hy=0., rise=0., ghost=0., sun=0., rest=None, loose=None, watch=None, front=0)
def _cloth():                                                            # the sheet, with its rags, its holes and its cannon ball; no crumb of it hangs in the air
    U, V_ = np.meshgrid(np.linspace(0, 1, 330), np.linspace(0, 1, 200)); rag = 1 - .10 * np.abs(((V_ * 5.3) % 1) - .5) * 2 - .07 * np.sin(V_ * 17) - .13 * np.exp(-((V_ - .52) / .05) ** 2); hem = 1 - .09 * np.abs(((U * 7.4 + .2) % 1) - .5) * 2 * U - .30 * np.exp(-((U - .71) / .022) ** 2); keep = (U < rag) & (V_ < hem)
    for u, v, ru, rv in ((.33, .28, .03, .06), (.88, .22, .03, .075), (.40, .84, .022, .06), (.92, .66, .02, .05)): keep &= ((U - u) / ru) ** 2 + ((V_ - v) / rv) ** 2 > 1
    m = keep & (U < .1)
    while True:
        g = kit.grow(m) & keep
        if (g == m).all(): return U, V_, m
        m = g
CLOTH = _cloth()
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig()
    def at(q): h = max(0, -q[1]) / 72; return (CX + p['x'] + q[0] * p['wide'] + p['lean'] * h ** 1.3, min(GROUND + .6, GROUND - p['y'] + q[1] * p['sq'] * .92 + .10 * abs(p['lean']) * h * h)) + tuple(q[2:])
    P = lambda *L: [at(q) for q in L]; F = lambda *L: [(CX + q[0], min(GROUND + .6, GROUND + q[1])) + tuple(q[2:]) for q in L]
    # the banner: a sheet of points, each with its place in the cloth, so that the sun on it folds with it
    o = at(p['pole'][:2]) if p['held'] else F(p['pole'][:2])[0]; a = p['pole'][2]; c, s = math.cos(a), math.sin(a); J = lambda u, v=0., *z: (o[0] - u * s + v * c, min(GROUND + .6, o[1] - u * c - v * s)) + tuple(z); K = lambda u, v=0., *z: J(u + p['slide'], v, *z)
    def banner(over=False):
        A, B = F(*p['loose']) if p['loose'] else (K(UP - 9), K(UP - 50)); U, V_, keep = CLOTH; top = curve([A] + [(A[0] + x, A[1] + y) for x, y in p['ft']], U[0]); low = curve([B] + [(B[0] + x, B[1] + y) for x, y in p['fb']], U[0])
        x = top[None, :, 0] * (1 - V_) + low[None, :, 0] * V_; y = top[None, :, 1] * (1 - V_) + low[None, :, 1] * V_ + 2.2 * np.sin(tau * (1.7 * U - p['ph']) + 2 * V_) * np.sin(math.pi * V_) * U
        x, y, u, v = (q[keep] for q in (x, np.minimum(y, GROUND + .4), U, V_)); ix, iy = np.floor(x).astype(int), np.floor(y).astype(int); g = (ix >= 0) & (ix < W) & (iy >= 0) & (iy < H); ix, iy, u, v = ix[g], iy[g], u[g], v[g]; m = np.zeros((H, W), bool); m[iy, ix] = True; uu, vv = np.zeros((H, W)), np.zeros((H, W)); uu[iy, ix] = u; vv[iy, ix] = v
        w = np.sin(tau * (1.7 * uu - p['ph']) + 1.6 * vv); lum = .50 + .27 * w - .10 * vv - .08 * uu + .10 * np.cos(tau * (3.6 * uu - p['ph'] * 1) + 3 * vv) + .10 * (noise(X * .3, Y * .3, 4) - .5) + (.42 * p['drape'] * (relief(m, 12) - .55) if p['drape'] else 0); f.part(m, FLAG, lum)
        du, dv = (uu - .64) * 2.0, vv - .46; r_ = np.hypot(du, dv); an = np.arctan2(dv, du); sun = (r_ < .185) | (r_ < .33 + .05 * (np.floor((an + math.pi) / tau * 12) % 2)) & (np.abs(((an + math.pi) / tau * 12) % 1 - .5) < .30) & (r_ > .215); crack = np.abs(du * .8 + dv * .55 + .035 * np.sin(vv * 40)) < .022; edge = (vv < .075) | (vv > .885) & (vv < .945)
        f.ink(m & (sun & ~crack | edge), GOLD, lum + .10); f.flat(m & (r_ < .145) & (np.hypot(np.abs(du) - .062, dv + .02) < .026), FLAG[0]); f.glow(np.where(m & (r_ < .145) & (np.hypot(np.abs(du) - .062, dv + .02) < .034), p['sun'], 0), SOUL); f.flat(m & (np.abs(dv - .075 + du * du * 5) < .018) & (np.abs(du) < .075), FLAG[0])
        e = m & ~np.roll(m, 1, 0); f.ink(e, FLAG, lum + .25)
        z = m & (vv > .60) & (vv < .74) & (np.abs(uu - .30 - .03) > .05) & (uu > .10) & (uu < .22); f.ink(z, COAT, lum + .05); q = z & ~(np.roll(z, 2, 1) & np.roll(z, -2, 1) & np.roll(z, 2, 0) & np.roll(z, -2, 0)); f.flat(q & ((X + Y).astype(int) % 3 == 0), SNOW[3])
        return m
    def staff():
        f.limb([K(-DOWN), K(0), K(UP - 4)], (2.6, 2.5, 2.4), WOOD, .04, lambda q, d: .10 * np.sin(q * 70) * (d < .8), n=90); f.form([K(UP - 8, -2.8), K(UP - 1, -3.4, 1), K(UP - 3, -1.4), K(UP + 5, -.4, 1), K(UP - 2, 1), K(UP + 1, 3.2, 1), K(UP - 8, 2.8)], WOOD, 2, .22); f.form([K(-DOWN, -3.2), K(-DOWN + 6, -2.8), K(-DOWN + 6, 2.8), K(-DOWN, 3.2)], IRON, 2, .06)
        for u in (UP - 12, UP - 47): f.form([K(u - 2.4, -3.8), K(u + 2.4, -3.8), K(u + 2.4, 3.8), K(u - 2.4, 3.8)], SNOW, 2, .02); f.stroke([K(u - .6, -3.4), K(u + .8, 3.4)], SNOW[1], .5)
        q = K(UP - 1, 0); z = p['finial']; e = (q[0] - 7 + 5 * z, q[1] + 9 - abs(z) * 2); f.stroke([q, ((q[0] + e[0]) / 2 - 3, (q[1] + e[1]) / 2 - 3), e], WOOD[1], .8, np.ones((H, W), bool))       # the eagle hangs by a splinter
        ez = lambda *L: [(e[0] + u * math.cos(z) - v * math.sin(z), e[1] + u * math.sin(z) + v * math.cos(z)) + tuple(w) for u, v, *w in L]; f.form(ez(*[((9.4 if k % 2 == 0 else 4.2) * math.sin(k * math.pi / 5), 7.4 - (9.4 if k % 2 == 0 else 4.2) * math.cos(k * math.pi / 5), 1) for k in range(10)]), GOLD, 4, .06); f.stroke(ez((-3, 3.6), (0, 7.4), (2.4, 12)), GOLD[0], .7); f.orb(*ez((0, 7.4))[0], 1.9, 1.9, BLOOD, .2)
    if not p['drape']: banner()
    # boots of two different men
    for (x, up, *turn), hx, r, lo in ((p['f2'], 15, WOOD, -.10), (p['f1'], -5, IRON, .02)):
        a_ = at((hx, -16)); tc, ts = (math.cos(turn[0]), math.sin(turn[0])) if turn else (1., 0.); b = lambda *L: F(*[(x + u * tc - v * ts, u * ts + v * tc - up) + tuple(z) for u, v, *z in L])
        if abs(CX + x - a_[0]) > 17 or turn: h_, k_ = at((hx, -23)), b((0, -8))[0]; f.limb([h_, ((h_[0] + k_[0]) / 2 - 2, (h_[1] + k_[1]) / 2 - 1.6), k_], (9, 8, 6.4), COAT, lo - .06, n=30)
        else: f.form([(a_[0] - 7, a_[1] - 2), (a_[0] + 7, a_[1] - 2), b((6, -8))[0], b((-6, -8))[0]], COAT, 5, lo - .10)
        f.form(b((-6.6, -11), (7, -11), (7.4, -5), (8.4, .5, 1), (-13, .5, 1), (-14, -4), (-7, -6)), r, 4, lo + .04); f.stroke(b((-13, -.8), (8, -.8)), r[0], .7)
        if r is WOOD: [f.stroke(b((-6, y), (6.6, y - 1.6)), SNOW[2], 1.1) for y in (-9, -6)]
        else: f.stroke(b((-6, -7.4), (-1, -5.4), (6.6, -7)), IRON[0], .6); f.stroke(b((-12, -4), (-8, -5)), IRON[4], .6)
    # far arm, up the pole
    ph = J(p['h2']); s2 = at((-8, -56)); f.limb([s2, ((s2[0] + ph[0]) / 2 - 1, (s2[1] + ph[1]) / 2 + 5), (ph[0] + 3, ph[1] + 3)], (6.4, 5.4, 4.4), COAT, -.14, n=30)
    # greatcoat: a hill that somebody buttoned
    m = f.form(P((-8, -62), (-15, -50), (-16, -34), (-19, -16), (-20, -7, 1), (-10, -9), (-2, -5.6), (8, -9), (18, -5.6), (30, -8, 1), (30, -24), (33, -42), (28, -58), (16, -69), (2, -69)), COAT, 14, .02, .16, 5)
    for L in (((-4, -40), (-8, -24), (-9, -10)), ((6, -40), (6, -24), (8, -10)), ((18, -46), (21, -28), (21, -9))): f.stroke(P(*L), COAT[0], 1., m); f.stroke([(x - 1.7, y) for x, y in P(*L)], COAT[3], .6, m)
    q = P((8, -30), (19, -31), (20, -19), (9, -18)); f.form(q, FLAG, 2, -.06, cut=m, soft=False); [f.stroke([(z[0] - 1.2, z[1] - .6), (z[0] + 1.6, z[1] + .8)], SNOW[2], .5) for z in P((8, -27), (8.4, -22), (12, -18.4), (16, -18.8), (19.6, -23), (19.4, -28), (15, -30.6), (11, -30.2))]
    f.form(P((-16.6, -34), (-6, -30), (10, -29), (31, -34), (31.6, -29.6), (10, -24.6), (-6, -25.6), (-17, -29.6)), WOOD, 2, -.10); q = at((-6, -27.6)); f.slab([(q[0] - 3.4, q[1] - 3), (q[0] + 3.4, q[1] - 2.6), (q[0] + 3.4, q[1] + 3), (q[0] - 3.4, q[1] + 2.6)], IRON, .78, .4)
    # the company
    sw, up = p['helms'], p['rise']; hang = [at((u + sw * (1 + .5 * k) + up * a, v - abs(sw) * .2 - p['hy'] * (1 + .25 * k) - up * b)) for k, (u, v, a, b) in enumerate(((37, -51, 8, 19), (43, -33, 22, 26), (37, -16, 31, 21)))]
    if p['watch']: hang = F(*p['watch'])
    f.limb(P((14, -66), (28, -60)) * (not p['watch']) + [(x, y - 4) for x, y in hang], (1.3, 1.3), WOOD, .1, n=40); f.hang = hang
    for kind, q in enumerate(hang):
        k = kind; t = .10 * sw + (.16, -.12, .10)[k]; ch, sh = math.cos(t), math.sin(t); V = lambda *L: [(q[0] + x * ch - y * sh, q[1] + x * sh + y * ch) + tuple(z) for x, y, *z in L]
        f.flat(ring(V((-6, 2), (0, 4), (6, 2), (0, -1))), IRON[0])
        if kind == 0: f.form(V((-7, 1), (-6, -6), (0, -9), (6, -6), (7, 1), (0, -.6)), IRON, 4, .02); f.form(V((-10, 3, 1), (-5, -.4), (5, -.4), (10, 3, 1), (4, 2.4), (-4, 2.4)), IRON, 1, .16)
        if kind == 1: f.form(V((-7, 3), (-7, -4), (-2, -9), (0, -15, 1), (2, -9), (7, -4), (7, 3), (0, .6)), IRON, 4, -.06); f.slab(V((-1.2, -2), (-1.4, 5), (1.4, 5), (1.2, -2)), GOLD, .6)
        if kind == 2: f.form(V((-8, 4), (-8, -3), (-3, -8), (4, -8), (8, -2), (10, 5, 1), (4, 3), (-2, 4)), IRON, 4, .02); f.form(V((-3, -8), (2, -13), (8, -11), (11, -5, 1), (6, -7)), BLOOD, 2, .2)
        f.stroke(V((-4, -5), (-1, -7)), IRON[4], .7)
        if p['ghost'] > 0:                                             # whoever wore it, as far as he can remember them
            m = ring(V((-6, 1), (-7.6, 7), (-6 - sw * .3, 15, 1), (-2.6, 11), (.6 - sw * .5, 18, 1), (3.4, 11.4), (7 - sw * .4, 14, 1), (7.6, 7), (6, 1), (0, 3))); c0 = V((0, 6))[0]; f.glow(np.where(m, p['ghost'] * (.62 - .024 * np.hypot(X - c0[0], Y - c0[1]) - .10 * (np.hypot(X - c0[0] - 2, Y - c0[1] - 1) < 5)), 0), SOUL); z = V((-.6, 8.4))[0]; f.glow(np.where(np.hypot((X - z[0]) / 1.5, (Y - z[1]) / 1.9) < 1, .14, 0), SOUL)
        if p['soul'] > 0:
            for e in (-2.6, 2.6): z = V((e, 1.6))[0]; f.glow(np.clip(1 - np.hypot(X - z[0], Y - z[1]) / 3., 0, 1) * 1.7 * p['soul'], SOUL)
    f.form(P((-10, -61), (-2, -69), (8, -72), (19, -70), (28, -61), (31, -52), (24, -57), (17, -61), (10, -58), (4, -62), (-3, -59)), SNOW, 4, .06)
    staff(); q = ph; f.form([(q[0] - 4.4, q[1] - 3), (q[0], q[1] - 5), (q[0] + 4.6, q[1] - 2.6), (q[0] + 4.4, q[1] + 3.4), (q[0], q[1] + 4.6), (q[0] - 4.4, q[1] + 2.6)], SKIN, 3, -.02); [f.stroke([(q[0] - 3.8, q[1] - 1.6 + 2 * k), (q[0] + 1, q[1] - 1.8 + 2 * k)], SKIN[1], .5) for k in range(3)]
    # head: it hangs from the hill instead of standing on it
    n0 = at((-3, -56)); hd = about((-3, -56), p['head'][2] + .006 * p['lean'], (n0[0] - CX + 3 + p['head'][0], n0[1] - GROUND + 56 + p['head'][1])); N = lambda *L: [(CX + z[0], min(GROUND + .6, GROUND + z[1])) + tuple(z[2:]) for z in (hd(q) for q in L)]; j, bl = p['jaw'], p['beard']
    f.form(N((4, -72), (12, -70), (15, -62), (17, -54, 1), (11, -55), (10, -49, 1), (5, -54)), SNOW, 4, -.08)
    h = f.form(N((-15, -70), (-16, -61), (-13, -53), (-3, -50), (8, -53), (11, -62), (10, -72), (-2, -77)), SKIN, 8, .06, .10)
    f.form(N((7, -64), (11.6, -66), (12.4, -60), (8, -57)), SKIN, 2, .02)
    f.form(N((-15, -55), (-18 + .4 * bl, -45), (-15 + bl, -34 + 2 * j), (-9 + 1.4 * bl, -26 + 3 * j, 1), (-4 + 1.2 * bl, -33 + 2 * j), (2 + bl, -32 + 2 * j, 1), (5 + .6 * bl, -41), (10, -54), (3, -56), (-5, -53.6)), SNOW, 6, .0); [f.stroke(N((u, -52), (u - .6 + .6 * bl, -43), (u * .7 - 3 + bl, -34 + 2 * j)), SNOW[1], .8) for u in (-12, -6, 0, 5)]
    if j > .1: q = N((-8.6, -51))[0]; f.flat(np.hypot((X - q[0]) / 4.6, (Y - q[1]) / (1 + 3.4 * j)) < 1, SKIN[0])
    f.form(N((-6, -57.6), (-13, -57), (-21, -53, 1), (-14, -51.4), (-7, -53.4), (0, -51.6), (9, -54, 1), (3, -57.4)), SNOW, 3, .10)
    for u, w, z in ((-12., 3., .3), (-2.4, 3.9, -.3)):
        q = N((u, -63))[0]
        if p['eyes'] < .16:                                            # shut: a lid and its line
            f.flat((np.hypot((X - q[0]) / (w + 1.2), (Y - q[1]) / 3.6) < 1) & h, SKIN[1]); f.flat((np.hypot((X - q[0]) / (w + .4), (Y - q[1] + .8) / 2.6) < 1) & h, SKIN[2]); f.stroke(N((u - w, -62.4), (u, -61), (u + w, -62.6 - .6 * p['brow'])), SKIN[0], .7, h); continue
        f.flat((np.hypot((X - q[0]) / (w + 1.2), (Y - q[1]) / 4.1) < 1) & h, SKIN[1]); f.flat((np.hypot((X - q[0]) / (w + .5), (Y - q[1]) / 3.5) < 1) & h, SKIN[0]); f.eye(q[0], q[1], w, 3.1, SOUL, p['eyes'], z * (.4 + p['brow']), SKIN[0], cut=h, k=1.25)
        if p['eyes'] > .35: f.flat((np.abs(X - q[0] + .9) < .85) & (np.abs(Y - q[1] - .2) < 1.3), SKIN[0])
    f.form(N((-7, -62.4), (-12.6, -61.4), (-18.6, -57.6), (-18, -54.4), (-12.6, -54), (-7, -55.6)), SKIN, 3, .16); q = N((-15.6, -58.4))[0]; f.flat(np.hypot((X - q[0]) / 1.6, (Y - q[1]) / 1.) < 1, SKIN[3])
    b = 1.8 * p['brow']; f.form(N((-17, -67.4 - b * .4), (-9, -66.4 + b), (-8.6, -64.4 + b), (-16.4, -65.4 - b * .3)), SNOW, 1, .14); f.form(N((-6.6, -64.4 + b), (-6, -66.8 + b), (1, -68.8), (5.6, -66.6 - b * .4), (4, -65), (0, -66.4)), SNOW, 1, .14)
    f.form(N((-16.6, -70), (-4, -68.4), (11, -70), (12, -75), (4, -80), (-6, -80.4), (-14, -77)), SNOW, 4, .02); f.stroke(N((-16, -73), (-4, -71.6), (11.4, -73.4)), SNOW[1], .7); f.stroke(N((-14, -76.8), (-2, -75.4), (9, -77.4)), SNOW[1], .6); q = N((-5, -74.6))[0]; f.flat(np.hypot((X - q[0]) / 3.6, (Y - q[1]) / 2.6) < 1, BLOOD[1]); f.flat(np.hypot((X - q[0] + .4) / 1.8, (Y - q[1]) / 1.4) < 1, BLOOD[0])
    f.form(N((10, -75), (15, -78, 1), (14, -73), (19, -70, 1), (12, -70)), SNOW, 2, .0); f.form(N((-2, -80), (0, -85, 1), (3, -81), (7, -84, 1), (7, -79)), SNOW, 2, -.04)
    # near arm: a sleeve like a log, and the hand that has not let go
    e, w, s0 = at(p['e1']), o if p['held'] or not p['rest'] else F(p['rest'])[0], at((17, -58)); ey = (w[0] - e[0], w[1] - e[1]); n = math.hypot(*ey) or 1; ey = (ey[0] / n, ey[1] / n); t = (-ey[1], ey[0]); r1 = (w[0] - ey[0] * 7, w[1] - ey[1] * 7)
    if p['held'] or p['rest']:
        z = f.form([(s0[0] - 8, s0[1] - 3), (s0[0] + 2, s0[1] - 8), (s0[0] + 9, s0[1] - 1), (e[0] + 9, e[1] + 1), (e[0] + 5, e[1] + 8), (r1[0] - t[0] * 6.4, r1[1] - t[1] * 6.4) if t[1] < 0 else (r1[0] + t[0] * 6.4, r1[1] + t[1] * 6.4), (r1[0] + t[0] * 6, r1[1] + t[1] * 6) if t[1] < 0 else (r1[0] - t[0] * 6, r1[1] - t[1] * 6), (e[0] - 5, e[1] - 6)], COAT, 8, .10, .14, 7); f.stroke([(e[0] - 3, e[1] - 3), (e[0] + 2, e[1] + .6), (e[0] + 5, e[1] + 5)], COAT[1], .9, z); f.stroke([(e[0] - 6, e[1] - .4), (e[0] - 1, e[1] + 3), (e[0], e[1] + 7)], COAT[1], .8, z); f.stroke([(s0[0] - 1, s0[1] - 3), ((s0[0] + e[0]) / 2 + 4, (s0[1] + e[1]) / 2 - 1), (e[0] + 6, e[1])], COAT[4], .5, z)
        f.form([(r1[0] + t[0] * 6.6 - ey[0] * 2.4, r1[1] + t[1] * 6.6 - ey[1] * 2.4), (r1[0] + t[0] * 6.4 + ey[0] * 2, r1[1] + t[1] * 6.4 + ey[1] * 2), (r1[0] - t[0] * 6.4 + ey[0] * 2, r1[1] - t[1] * 6.4 + ey[1] * 2), (r1[0] - t[0] * 6.6 - ey[0] * 2.4, r1[1] - t[1] * 6.6 - ey[1] * 2.4)], FLAG, 3, .06)
        f.form([(w[0] - 5, w[1] - 3.6), (w[0] - .4, w[1] - 5.8), (w[0] + 5, w[1] - 4), (w[0] + 5.4, w[1] + 3.4), (w[0], w[1] + 5.4), (w[0] - 5, w[1] + 3.4)], SKIN, 3, .10); [f.stroke([(w[0] - 4.2, w[1] - 2 + 2.2 * k), (w[0] + 1.6, w[1] - 2.4 + 2.2 * k)], SKIN[1], .5) for k in range(3)]
    if p['drape']: banner()
    if p['front']: staff()
    if p['breath'] is not None: k = p['breath']; q = N((-20, -52))[0]; f.smoke([(q[0] - 2 - 12 * k - 3 * n_, q[1] - 4 * k + 2 * (n_ % 2), (1.6 + 2.2 * math.sin(math.pi * min(1, k * 1.1))) * (1 - .18 * n_), 1.) for n_ in range(3)], SNOW, seed=3)
    for x, y, r_ in p['bits']: f.form(F((x - r_, min(-.5, y)), (x, min(-.5, y) - r_ * .5), (x + r_, min(-.5, y) - r_ * .2), (x + r_ * .2, y + r_ * .5)), WOOD, 1, .2, soft=False)
    f.top = K(UP); f.p = p; return f
def wave(ph, a=1., x=0., y=0.):
    """The two edges of the banner in an even wind: the crest is born at the pole and runs out to the rags."""
    up = lambda u, q=0.: math.cos(tau * (1.7 * u - .35 - ph - q)); return dict(ph=ph % 1, ft=tuple((k + x * u - 1.2 * a * u * up(u, .25), m + y * u - A * a * up(u)) for k, m, u, A in ((20, -4, .23, 2.6), (43, -4, .49, 4.2), (65, -4.6, .75, 5.), (87, -4, 1., 5.4))),
        fb=tuple((k + x * u - 1.2 * a * u * up(u, .31), m + y * u - A * a * up(u, .06)) for k, m, u, A in ((18, 4.6, .23, 2.2), (40, 6.4, .49, 3.8), (61, 8, .75, 4.8), (81, 11.6, 1., 5.2))))
def idle(i):                                                              # he counts them over his shoulder; they are all there; he stands a little straighter
    t, b, l, l2, l3 = sway(i); g = ease((i - 10) / 3) * (1 - ease((i - 17) / 4)); pr = ease((i - 14) / 3) * (1 - ease((i - 19) / 5))
    return figure(**wave(2 * t, 1 + .12 * l2, 1.4 * l), sq=1 + .011 * b + .016 * pr, wide=1 - .006 * b, lean=.9 * l + .6 * pr, pole=(-24, -41 - .5 * b - .5 * pr, -.05 - .014 * l), e1=(9 + .5 * b, -33 - .7 * b), head=(.5 * l2 + 1.8 * g - .6 * pr, .5 * l2 + .5 * g - 1. * pr, .02 * l2 + .09 * g - .06 * pr), beard=1.3 * l3 - .8 * g, helms=1.7 * l3, finial=.26 * l2, eyes={7: .4, 8: .1, 9: .5}.get(i, .75 + .25 * pr), brow=.2 - .7 * g + .3 * pr, soul=.95 * max(0, math.sin(math.pi * min(1, max(0, (i - 12) / 8)))) ** .7, breath=(i - 1) / 7 if 1 <= i <= 7 else None)
# «To the chest», said the manual, and it did not say to let go of the banner first
AT = steps(BASE, None, dict(wave(.2, 1.2, -4), sq=1.03, lean=2.5, head=(.6, -1.2, .06), eyes=1.05, brow=-.8, pole=(-22, -44, -.17), e1=(11, -36), helms=-1.4, finial=.4, beard=-1),
    dict(x=4, sq=.95, lean=7, head=(1.4, 1, .05), eyes=.95, brow=.9, pole=(-14, -43, .52), h2=23, e1=(20, -36), ph=.45, ft=((20, -13), (43, -14), (64, -24), (84, -20)), fb=((18, -2), (39, 1), (58, -8), (76, -4)), helms=2.6, finial=-.5, beard=1.4, f1=(-12, 3), f2=(20, 0)),
    dict(x=8, sq=.86, lean=12, wide=1.03, head=(1, 2, .08), brow=1.3, jaw=.2, pole=(-7, -40, 1.25), h2=25, e1=(26, -38), ph=.7, ft=((10, -22), (30, -36), (54, -38), (76, -28)), fb=((9, -14), (25, -24), (44, -26), (60, -14)), helms=4, finial=-1., beard=2.4, f1=(-14, 9), f2=(25, 0)),
    dict(x=-14, sq=1.03, lean=-12, wide=.98, head=(-2, -1, -.05), eyes=1.15, jaw=1., pole=(-34, -46, 1.50), h2=21, e1=(-6, -44), ph=.1, ft=((14, -24), (38, -43), (66, -44), (92, -58)), fb=((15, -12), (36, -26), (58, -26), (80, -38)), helms=5, hy=5, finial=1.2, beard=5, f1=(-46, 8), f2=(10, 0)),
    dict(x=-20, sq=.90, lean=-19, wide=1.03, head=(-3, 1, -.10), eyes=1.2, brow=1.5, jaw=1.1, pole=(-38, -44, 1.60), e1=(-12, -40), ph=.6, ft=((-14, -14), (-30, -18), (-46, -10), (-60, 2)), fb=((-16, 13), (-36, 20), (-56, 19), (-74, 27)), helms=-4, hy=0, finial=-1.3, beard=-5, f1=(-52, 0), f2=(6, 0)),
    dict(sq=.92, lean=-17, head=(-2, 1, -.06), jaw=.7, brow=1.1, pole=(-37, -43, 1.64), ph=.8, ft=((-12, -6), (-24, 2), (-33, 14), (-38, 30)), fb=((-14, 12), (-26, 20), (-36, 28), (-44, 40)), helms=2.4, finial=.7, beard=3),
    dict(x=-12, sq=.97, lean=-7, wide=1., head=(-1, 0, 0.), eyes=.9, brow=.5, jaw=.2, pole=(-30, -43, 1.02), h2=22, e1=(2, -37), ph=.0, ft=((4, 14), (14, 28), (30, 36), (48, 44)), fb=((8, 10), (20, 18), (36, 20), (52, 28)), helms=2.4, finial=.4, beard=-1.4, f1=(-34, 4), f2=(12, 0)),
    dict(x=-4, sq=.99, lean=-1, head=(0, 0, .02), eyes=.8, brow=.2, jaw=0., pole=(-26, -42, .34), e1=(7, -34), ph=.4, ft=((18, -2), (40, 4), (63, -2), (85, 5)), fb=((16, 6), (37, 13), (58, 8), (78, 18)), helms=-1.4, finial=-.5, beard=1, f1=(-18, 0), f2=(16, 0)),
    dict(wave(.75, 1.1, 0, 5), x=-1, sq=1., lean=0, head=(0, 0, .01), pole=(-24, -41, .03), e1=(9, -33), helms=.6, finial=.2, beard=.4, f1=(-10, 0)))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i in (4, 5):
        o = f.top; [f.glow(np.where((np.abs(Y - o[1] - d) < .7) & (X > o[0] + a) & (X < o[0] + a + n) & ~f.solid, .72 - .011 * (X - o[0] - a), 0), STEELARC) for d, a, n in ((-9, 22, 52), (-4, 8, 40), (7, 26, 60), (14, 40, 46))]
    if i == 5: f.glow(blast(f.top[0] - 2, f.top[1] + 1, 21, 1.1, 4) * (~f.solid), STEELARC); f.glow(blast(f.top[0] - 1, f.top[1], 8, 1.1, 6), STEELARC); dust(f, CX - 44, GROUND - 1, 8, 30, 1., 2, SNOW)
    if i == 6: sparks(f, [(f.top[0] + 6 + 25 * math.cos(2.2 + .62 * j), f.top[1] - 4 - 17 * math.sin(.5 + .5 * j), 1.2 if j % 2 else .8) for j in range(6)], STEELARC); dust(f, CX - 44, GROUND - 2, 7, 36, .65, 2, SNOW)
    return f
# «Company!» he shouts, and the piece of string answers
CT = steps(BASE, None, dict(wave(.2, 1., -3), sq=1.025, lean=1.5, head=(0, -1.6, .08), eyes=.12, brow=-.7, pole=(-23, -43, -.14), e1=(10, -35), helms=-.8, finial=.3, beard=-.8),
    dict(x=3, sq=.93, lean=6, head=(1, 1, .02), eyes=.95, brow=1., jaw=.2, pole=(-21, -42, -.42), e1=(14, -34), ph=.4, ft=((16, 3), (36, 14), (54, 12), (72, 24)), fb=((14, 8), (32, 18), (49, 16), (64, 28)), helms=2.4, soul=.4, finial=.7, beard=1.4),
    dict(x=-3, sq=1.03, lean=-6, head=(-1, -1, .10), eyes=1.1, brow=.4, jaw=.9, pole=(-28, -42, .52), slide=8, h2=26, e1=(4, -33), ph=.75, ft=((20, -14), (44, -16), (68, -28), (90, -28)), fb=((18, -6), (40, -6), (62, -16), (80, -12)), helms=-3, soul=.8, rise=.25, ghost=.35, finial=-.8, beard=-2),
    dict(sq=1.05, lean=-7, head=(-1, -2, .14), jaw=1.1, pole=(-28, -44, .60), slide=9, h2=27, ph=.0, ft=((16, -16), (30, -34), (36, -52), (28, -66)), fb=((18, -10), (36, -26), (46, -44), (44, -60)), helms=1, soul=1., rise=.6, ghost=.8, sun=.6, finial=-.3, beard=-1),
    dict(x=0, sq=1.06, lean=-3, head=(0, -2, .14), jaw=1.2, eyes=1.2, brow=-.2, pole=(-32, -44, .08), slide=10, h2=30, e1=(5, -34), ph=.3, ft=((-18, -10), (-38, -8), (-58, -18), (-78, -16)), fb=((-16, 0), (-36, 6), (-56, -2), (-74, 6)), helms=3, rise=.9, ghost=1., sun=1., finial=1.),
    dict(x=2, sq=1.04, lean=2, head=(1, -2, .10), pole=(-34, -43, -.34), ph=.8, ft=((-20, 4), (-42, 0), (-64, 10), (-86, 6)), fb=((-18, 8), (-40, 14), (-61, 12), (-80, 22)), helms=-2, rise=1., finial=.5, beard=2),
    dict(x=1, sq=1.05, lean=0, pole=(-34, -44, -.24), ph=.2, ft=((-14, -12), (-22, -28), (-18, -44), (-4, -56)), fb=((-16, -4), (-30, -18), (-34, -36), (-24, -52)), helms=1, rise=.95, sun=.8, jaw=1., finial=-.4, beard=1),
    dict(x=-2, sq=1.02, lean=-4, head=(-1, -1, .06), eyes=1., brow=.2, jaw=.5, pole=(-29, -43, .30), slide=5, e1=(5, -35), h2=25, ph=.6, ft=((20, -10), (43, -8), (66, -18), (89, -14)), fb=((18, 0), (40, 4), (62, -4), (82, 4)), helms=-2.4, rise=.55, ghost=.7, soul=.9, sun=.4, finial=-.7, beard=-2),
    dict(wave(.45, 1.3), x=-1, sq=.98, lean=1, head=(0, 0, .02), jaw=.1, eyes=.85, pole=(-25, -42, .06), slide=0, h2=22, e1=(8, -34), helms=1.6, rise=.15, ghost=.25, soul=.6, sun=0., finial=.5, beard=1),
    dict(wave(.75, 1.1), x=0, sq=1.005, lean=0, head=(0, 0, 0.), eyes=.75, jaw=0., pole=(-24, -41, -.07), e1=(9, -33), helms=-.6, rise=0., ghost=0., soul=.2, finial=-.2, beard=-.4), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8: sparks(f, [(x + 9 * math.sin(j * 2.3 + i), y - 13 - (j * 7 + i * 5) % 24, 1.2 if (i + j) % 3 == 0 else .8) for k, (x, y) in enumerate(f.hang) for j in range(3 * k, 3 * k + 3)], SOUL)
    return f
HT = steps(BASE, dict(x=8, sq=.95, lean=15, head=(4, -3, .30), eyes=.1, brow=-1.2, jaw=1.2, beard=-6, pole=(-28, -44, -.16), h2=21, e1=(13, -37), ph=.3, ft=((12, -18), (20, -36), (8, -50), (-12, -54)), fb=((15, -4), (28, -18), (24, -34), (8, -40)), helms=-6, hy=5, finial=1.2, f1=(-4, 5), f2=(22, 0)),
    dict(x=15, sq=.90, lean=23, head=(6, -4, .40), jaw=1.3, beard=-8, pole=(-31, -42, -.40), e1=(13, -36), ph=.55, ft=((-10, -16), (-28, -24), (-48, -14), (-66, 0)), fb=((-14, -4), (-34, -6), (-52, 4), (-70, 16)), helms=2, hy=13, finial=1.6, f1=(4, 11), f2=(31, 0)),
    dict(x=11, sq=.93, lean=10, head=(2, 1, .12), eyes=.5, brow=-.6, jaw=.6, beard=3, pole=(-28, -43, -.28), h2=22, e1=(11, -35), ph=.8, ft=((16, -8), (34, 0), (52, -6), (68, 8)), fb=((15, 4), (33, 12), (50, 8), (64, 20)), helms=5, hy=1, finial=-1., f1=(4, 0), f2=(28, 0)), dict(wave(.1, 1.3, 2), x=6, sq=.96, lean=2, head=(-1, 1, -.04), eyes=1., brow=1., jaw=.2, beard=2, pole=(-26, -41, -.16), helms=-3, hy=0, finial=.7, f1=(-4, 0), f2=(22, 3)),
    dict(wave(.45, 1.1), x=2, sq=.985, lean=-1, head=(-1, 0, -.02), brow=.9, jaw=0., beard=-1, pole=(-24.4, -41, -.07), helms=1.6, finial=-.4, f1=(-8, 0), f2=(18, 0), e1=(9, -33)), dict(wave(.75, 1.), x=0, sq=1., lean=0, head=(0, 0, 0.), eyes=.85, brow=.5, beard=.5, pole=(-24, -41, -.05), helms=-.8, finial=.2, f1=(-10, 0), f2=(16, 0)), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
# the string goes quiet, then it does not. He may stand down now: they will take the next watch, and somebody tucks him in
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2]), dict(wave(.1, .8), x=2, sq=1.01, lean=1, head=(1, -1, .10), eyes=1.1, brow=-1.2, jaw=.3, beard=0., pole=(-25, -41, -.06), helms=1, hy=0, soul=.9, rise=.3, ghost=.6, finial=.2, f1=(-8, 0), f2=(18, 0), e1=(9, -33)),
    dict(x=1, sq=.99, lean=0, head=(0, 1, .02), eyes=.45, brow=-1., jaw=0., ph=.4, ft=((17, 2), (34, 12), (50, 20), (64, 32)), fb=((15, 9), (30, 18), (44, 24), (56, 34)), helms=0, soul=1., rise=.7, ghost=1.),
    dict(x=0, sq=.80, lean=-4, head=(-3, 5, -.12), eyes=.3, pole=(-27, -41, -.05), slide=8, ph=.6, ft=((12, 12), (24, 28), (34, 46), (42, 62)), fb=((11, 12), (21, 26), (30, 40), (36, 54)), rise=.9),
    dict(x=-2, sq=.60, lean=-9, head=(-5, 5, -.22), eyes=.2, pole=(-29, -33, -.20), slide=17, h2=20, e1=(6, -24), ph=.8, ft=((9, 12), (12, 30), (4, 46), (-8, 58)), fb=((10, 10), (14, 24), (8, 38), (0, 48)), rise=1., f2=(22, 0)),
    dict(x=-3, sq=.47, lean=-14, wide=1.04, head=(-8, 8, -.36), eyes=0., held=0, rest=(-9, -5), e1=(17, -22), pole=(-26, -16, -.78), slide=12, drape=1., ph=.1, ft=((-14, -16), (-36, -22), (-58, -12), (-78, 8)), fb=((-12, -8), (-30, -10), (-48, 2), (-62, 16)), f2=(38, 3), f1=(8, 0)),
    dict(x=0, sq=.38, lean=-14, wide=1.1, head=(-10, 11, -.42), rest=(-14, -5), pole=(-12, -5, -1.30), ph=.4, loose=((40, -20), (44, -4)), ft=((-17, -23), (-38, -31), (-62, -24), (-84, -8)), fb=((-14, 0), (-30, 1), (-46, -8), (-60, -14)), watch=((26, -42), (46, -45), (64, -37)), f2=(50, 8, 1.3), f1=(58, 9, 1.5)),
    dict(sq=.36, head=(-10, 10, -.44), pole=(15, -2.4, -1.57), front=1, finial=2.8, ph=.6, loose=((47, -13), (49, 0)), ft=((-16, -13), (-33, -18), (-50, -14), (-65, -2)), fb=((-15, 1), (-31, 1), (-47, 1), (-60, 0)), watch=((22, -46), (43, -52), (63, -45)), breath=.35),
    dict(ph=.66, ft=((-16, -10), (-33, -15), (-50, -12), (-65, -2)), breath=.7, watch=((22, -48), (43, -55), (63, -48))), dict(breath=None))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], **(dict(watch=[(22 - .4 * (i - 10) ** 1.5, -48 - 4 * (i - 10)), (43, -55 - 5 * (i - 10)), (63 + .4 * (i - 10) ** 1.5, -48 - 4.4 * (i - 10))]) if i > 10 else {})})
    if i in (8, 9): dust(f, CX + 12, GROUND - 1, 10, 56, .45 if i == 8 else .3, 3, SNOW, .12)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'bannerman', SOUL, FLAG
