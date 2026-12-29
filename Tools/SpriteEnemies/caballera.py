"""Amazona de la Ventisca: side-saddle, like a lady, on a bird that ate its last stable. The holed shields on its rump belonged to people who thought they were safe behind them."""
import kit; CANVAS = (412, 232, 246, 206, .86); kit.canvas(*CANVAS)
from kit import *
PLUME = ramp('23244a', '555c90', '95a4ca', 'd2dce8', 'f4f6f4', 'ffffff'); BEAK = ramp('30101e', '7c2a26', 'c85a2e', 'f39a48', 'ffd98e'); INDIGO = ramp('0c0a20', '20204e', '3c3c86', '6a6abc', 'a9a8e6'); SKIN = ramp('3a1826', '824434', 'bc7a50', 'e6ae7a', 'ffdcac'); HAIR = ramp('3c0c18', '92251e', 'd8501e', 'ffa03c'); GOLD = ramp('4a2810', 'a06a1e', 'e2ae38', 'fff0a0')
BONE = ramp('40324a', '8e7e80', 'cfc2a6', 'f8f0d2'); GALE = ramp('1c3f7a', '4a82d0', '93bdf2', 'd8ecff', 'ffffff'); EYE = ramp('7a2408', 'e0641a', 'ffc040', 'fff6b8')
PALETTE = PLUME + BEAK + INDIGO + SKIN + HAIR + GOLD + BONE
#  r: how the bird pitches (> 0 it sits back on its hips); n1, hd: the bend of its neck and where the head is, with its turn; beak, eye, brow; legs: (hock, ankle, turn of the foot, spread of the toes) near and far; wing: how open that ridiculous wing is
#  ra, rx, ry: how she sits; h: her head; E, W: rein arm; E2, W2, la: lance arm and where the lance points; leg: the swing of her crossed boots; hair, crest, tail, pen: what the wind takes (back, up); sh: the trophies; sink: down in the snow
LEGS = ((18., -26., 1., -4., 0., 1.), (31., -27., 23., -4., 0., 1.))
BASE = dict(x=0., y=0., bob=0., r=0., n1=(-32., -79.), hd=(-36., -103., 0.), beak=.12, eye=1., brow=.4, legs=LEGS, wing=0., ra=0., rx=0., ry=0., h=(0., 0., 0.), hj=0., he=.9, E=(17., -88.), W=(-3., -84.), E2=(-6., -92.), W2=(-15., -87.), la=2.72, leg=0., hair=(0., 0.), crest=0., tail=(0., 0.), pen=0., sh=(0., 0., 0.), feathers=(), loose=(), helm=(0., 0., 0.), lance=1, dug=0., t=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); t = p['t']; c, s = math.cos(p['r']), math.sin(p['r']); ln = lambda a, b, k: (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k); fl = lambda k, a=1.: a * math.sin(tau * (2 * t + k))
    B0 = lambda q: (CX + p['x'] + 12 + (q[0] - 12) * c - (q[1] + 50) * s, min(GROUND + .5, GROUND - p['y'] + p['bob'] - 50 + (q[0] - 12) * s + (q[1] + 50) * c)) + tuple(q[2:]); B = lambda *L: [B0(q) for q in L]; sd = about((12, -78), p['ra'], (p['rx'], p['ry'])); R = lambda *L: [B0(sd(q)) for q in L]; G = lambda u, v: (CX + p['x'] + u, min(GROUND + .5, GROUND + v))
    # tail: a bride's bouquet of plumes, all of them running away from the wind
    ta, tb = p['tail']; q0 = B0((42, -64))
    for k, (dx, dy, w) in enumerate(((24, 30, 5.), (34, 17, 5.6), (22, -22, 5.), (36, -11, 6.), (40, 3, 6.4))):
        u = 1 + .012 * ta; ex, ey = q0[0] + dx * u + ta, q0[1] + dy - tb * (1 + .02 * dx) + fl(k * .23, 1.2); L = [(q0[0] - 4, q0[1]), (q0[0] + dx * .4 + ta * .3, q0[1] + dy * .3 - 3 - tb * .3), (q0[0] + dx * .78 + ta * .7, q0[1] + dy * .72 - 2 - tb * .8), (ex, ey + 3)]; f.limb(L, (4, w, w * .96, 1.), PLUME, -.16 + .045 * k, lambda q, d: .13 * np.sin(q * 34 + d * 3) - .5 * np.clip((q - .74) / .12, 0, 1), n=44); f.stroke(L[:3] + [((L[2][0] + ex) / 2, (L[2][1] + ey) / 2)], PLUME[2], .5)
    # its legs: two war hammers with toes
    def leg(k, hip, lo):
        hx_, hy_, fx, fy, ang, sp = p['legs'][k]; a = B0(hip); h, e = G(hx_, hy_ - p['y']), G(fx, fy - p['y']); co, si = math.cos(ang), math.sin(ang); Z = lambda *L: [(e[0] + u * co - v * si, min(GROUND + .5, e[1] + u * si + v * co)) + tuple(z) for u, v, *z in L]; d = math.hypot(e[0] - h[0], e[1] - h[1]) or 1; nx, ny = (e[1] - h[1]) / d, -(e[0] - h[0]) / d
        for T in (((-1, 0), (-10 * sp, -2.6), (-17 * sp, 1.6)), ((0, 0), (-5 * sp, 0), (-12 * sp, 3.4)), ((1, 0), (6 * sp, .4), (10 * sp, 3.4))): f.limb(Z(*T), (3.2, 2.7, 2.2), BEAK, lo, n=22); q = Z(T[2])[0]; f.form([(q[0] + 2.4 * co, q[1] - 2.2), (q[0] - 2 * co, q[1] - 1.6)] + Z((T[2][0] - (4.6 if T[2][0] < 0 else -4.), T[2][1] + 1.4, 1)) + [(q[0] + 1, q[1] + 1.4)], INDIGO, 2, .12 + lo)
        f.limb([ln(a, h, .7), h, ln(h, e, .5), e], (5., 4.2, 3., 3.3), BEAK, lo, lambda q, d: .13 * np.sign(np.sin(q * 52)), n=50)
        f.form([(h[0] + 1, h[1] - 3.6), (h[0] + 6.4, h[1] + .6, 1), (h[0] + 1.6, h[1] + 3.4)], BEAK, 2, lo - .06)
        n = (-(h[1] - a[1]), h[0] - a[0]); L = math.hypot(*n) or 1; n = (n[0] / L, n[1] / L); v = lambda q, k: (q[0] + n[0] * k, q[1] + n[1] * k); f.form([v(a, 14), v(ln(a, h, .34), 14.6), v(ln(a, h, .66), 9.6), v(ln(a, h, .94), 6) + (1,), v(ln(a, h, .84), 1.6), v(ln(a, h, 1.08), -.6) + (1,), v(ln(a, h, .84), -3), v(ln(a, h, .96), -7) + (1,), v(ln(a, h, .6), -11.6), v(ln(a, h, .24), -13.6), v(a, -12)], PLUME, 11, lo - .10, .14, k); [f.stroke([v(ln(a, h, u), w), v(ln(a, h, u + .14), w - 1), v(ln(a, h, u + .2), w - 4)], PLUME[2], .5) for u, w in ((.2, 7), (.36, 2), (.12, -1), (.42, 7.6), (.3, -4.6))]
        if p['legs'][k][3] < -40 or ang > .5: pass
    leg(1, (24, -50), -.2)
    # the lance: a narwhal's tooth that did not want to come out. It goes on the far side
    W2 = R(p['W2'])[0]; la = p['la'] + p['ra'] + p['r']; cl, sl = math.cos(la), math.sin(la); up = -1. if cl < 0 else 1.; K2 = lambda *L: [(W2[0] + u * cl - v * sl * up, W2[1] + u * sl + v * cl * up) + tuple(z) for u, v, *z in L]
    def lance():
        f.limb(K2((-30, 0), (0, 0), (20, 0)), (1.8, 2.2, 2.4), HAIR, -.1, n=30); f.limb(K2((18, 0), (44, -.6), (70, -1), (86, -.6)), (3.6, 3., 2., .5), BONE, .08, lambda q, d: -.30 * (np.sin(q * 58 + d * 1.4) > .35), n=60); f.form(K2((15, -5.4), (21, -4), (22, 0), (21, 4), (15, 5.4), (17, 0)), GOLD, 2, .1); q = K2((-31, 0))[0]; f.orb(q[0], q[1], 2.4, 2.4, GOLD, .1)
        o = K2((56, 1))[0]; w = p['pen']; P = lambda u, v: (o[0] + u + w * .3 * u / 10, o[1] + v + fl(-u * .03, u * .08) - w * u * .02); f.form([P(-1, 0), P(9, 2), P(19, 1), P(31, 5) + (1,), P(21, 7), P(27, 13) + (1,), P(13, 11), P(2, 9)], INDIGO, 3, .10); f.stroke([P(2, 3), P(12, 5), P(22, 5)], GOLD[2], .8)
    if p['lance']: lance()
    def limb_arm(s0, e, w, lo, wd=1.):                              # one arm, all of it muscle: shoulder, biceps, forearm, bracer
        a, b_, d = R(s0)[0], R(e)[0], R(w)[0]; f.limb([a, ln(a, b_, .5), b_, ln(b_, d, .35), ln(b_, d, .8), d], (6. * wd, 5.8 * wd, 4.3 * wd, 4.8 * wd, 3.4, 3.2), SKIN, lo, n=54); f.limb([ln(b_, d, .42), ln(b_, d, .88)], (5.2, 4.4), INDIGO, lo + .12, n=20); z = ln(b_, d, .44); L = math.hypot(d[0] - b_[0], d[1] - b_[1]) or 1; n = (-(d[1] - b_[1]) / L, (d[0] - b_[0]) / L)
        for u in (.44, .86): z = ln(b_, d, u); f.stroke([(z[0] + n[0] * 5, z[1] + n[1] * 5), (z[0] - n[0] * 5, z[1] - n[1] * 5)], GOLD[2], .8)
        return a, b_, d, n
    limb_arm((3, -103), p['E2'], p['W2'], -.16, .92)
    if p['lance']: f.limb(K2((-5, 0), (5, 0)), (2.1, 2.1), HAIR, -.1, n=12); [f.limb(K2((u, -2.8), (u + .4, 2.6)), (1.7, 1.6), SKIN, -.02, n=8, line=SKIN[1]) for u in (-3.4, -.6, 2.2)]
    else: f.orb(W2[0], W2[1], 3.6, 3.4, SKIN, -.04)
    # the bird
    bd = f.form(B((-22, -56), (-19, -70), (-6, -78), (14, -79), (33, -76), (46, -66), (45, -55), (34, -44), (15, -37), (-4, -38), (-17, -45)), PLUME, 16, -.04, .10, 2)
    for u, v in ((-14, -50), (-6, -45), (4, -42), (14, -41), (24, -44), (34, -49), (-17, -58), (20, -49), (30, -55), (40, -57), (-8, -52)): f.stroke(B((u, v), (u + 4, v + 2.4), (u + 8, v + .6)), PLUME[2], .55, bd)
    leg(0, (7, -52), .04)
    # neck: a chimney of feathers, and a ruff that stands up
    n1 = p['n1']; H_ = p['hd']; NK = B((0, -60), (-17, -65), n1, ln(n1, (H_[0] + 5, H_[1] + 3), .6), (H_[0] + 5, H_[1] + 2)); f.limb(NK, (17, 15, 11, 8.6, 8.2), PLUME, .0, lambda q, d: .11 * np.sin(q * 40 + d * 2.6), n=70)
    for k, u in enumerate((.10, .2, .3, .4, .5)): q, q2 = curve(NK, u), curve(NK, u + .03); a = math.atan2(q2[1] - q[1], q2[0] - q[0]); nx, ny = -math.sin(a), math.cos(a); w = 14.6 - 1.4 * k; f.form([(q[0] + nx * w * .3, q[1] + ny * w * .3), (q[0] + nx * w, q[1] + ny * w), (q[0] + nx * (w + 4) - math.cos(a) * 7, q[1] + ny * (w + 4) - math.sin(a) * 7, 1), (q[0] + nx * w * .5 - math.cos(a) * 5, q[1] + ny * w * .5 - math.sin(a) * 5), (q[0] - math.cos(a) * 7, q[1] - math.sin(a) * 7, 1), (q[0] - nx * w * .3, q[1] - ny * w * .3)], PLUME, 3, .12, line=PLUME[2])
    # the cloth, and on it the shields that did not help
    m = f.form(B((-7, -77), (8, -79), (30, -78), (36, -62), (34, -51, 1), (26, -56), (18, -48, 1), (9, -54), (0, -47, 1), (-6, -53), (-13, -50, 1), (-12, -64)), INDIGO, 5, .03); f.stroke(B((-11.6, -53), (-6, -55.6), (0, -50), (9, -56.6), (18, -51), (26, -58.6), (33.4, -54)), GOLD[2], .8, m)
    sw, sl2, sr = p['sh']
    def shield(u, v, rr, ra_, dec, k):
        q = B0((u, v)); z = B0((u - 1, v - rr - 5)); q = (q[0] + sw * (1 + .3 * k), min(GROUND - rr, q[1] - sl2)); f.stroke([z, (q[0], q[1] - rr + 1)], BONE[0], .8, np.ones((H, W), bool)); d = np.hypot(X - q[0], Y - q[1]); f.orb(q[0], q[1], rr, rr, GOLD, -.06); m = d < rr - 1.9; an = np.arctan2(Y - q[1], X - q[0]) - ra_ - sr; C1, C2 = dec; g = (np.floor(an / tau * 4) % 2 == 0) if k == 0 else (d > rr * .52) if k == 1 else np.abs((X - q[0]) * math.cos(ra_) + (Y - q[1]) * math.sin(ra_)) < 2.6; v_ = .62 + .28 * ((X - q[0]) * LX + (Y - q[1]) * LY) / rr
        f.ink(m, C1, v_, .3); f.ink(m & g, C2, v_, .3); f.flat(m & (np.abs(d - rr + 2.2) < .5), INDIGO[0]); hole = ring([(q[0] + math.cos(j * tau / 8 + k) * (4. if j % 2 else 2.2), q[1] + math.sin(j * tau / 8 + k) * (4. if j % 2 else 2.2), 1) for j in range(8)]); f.flat(grow(hole), BONE[2]); f.flat(hole, INDIGO[0])
        for a, l in ((.5, rr - 3), (3.4, rr - 3)): f.stroke([(q[0] + math.cos(a + k) * 3, q[1] + math.sin(a + k) * 3), (q[0] + math.cos(a + k + .2) * l, q[1] + math.sin(a + k + .2) * l)], INDIGO[0], .5)
    if not p['loose']: shield(45, -54, 9., .9, (BONE, INDIGO), 2); shield(43, -37, 8.4, 1.1, (INDIGO, BONE), 1); shield(30, -46, 10.6, .1, (HAIR, BONE), 0)
    # that wing. Nobody mentions it
    wg = p['wing']; W0 = B0((-9, -64)); w_ = lambda u, v: (W0[0] + u * math.cos(wg) + v * math.sin(wg), W0[1] - u * math.sin(wg) + v * math.cos(wg)); f.form([w_(-5, -2), w_(1, -6), w_(8, -3), w_(17, 6) + (1,), w_(10, 5), w_(13, 12) + (1,), w_(5, 8), w_(5, 14) + (1,), w_(-2, 7)], PLUME, 4, .10); [f.stroke([w_(a, b), w_(a + 5, b + 5)], PLUME[2], .5) for a, b in ((0, -1), (4, -1), (0, 3))]
    # saddle; her legs, both on this side, crossed at the ankle
    f.form(B((-5, -80, 1), (0, -77), (14, -77), (28, -80), (35, -90, 1), (37, -80), (31, -73), (12, -71), (-3, -73)), HAIR, 4, -.12); f.stroke(B((-3, -74), (12, -72.4), (30, -74.4), (35, -82)), GOLD[2], .7)
    hr, hu = p['hair']; J = R((21, -112))[0]; q = [J, (J[0] + 11 + hr * .4, J[1] + 5 - hu * .4), (J[0] + 20 + hr * .9, J[1] + 17 - hu * 1.2), (J[0] + 27 + hr * 1.3, J[1] + 25 - hu * 1.7 + fl(.2, 1.4)), (J[0] + 38 + hr * 1.6, J[1] + 27 - hu * 2.3 + fl(.05, 2.4))]; f.limb(q, (4., 5.2, 5., 4.2, 3.), HAIR, .06, lambda k, d: -.34 * (np.abs(np.sin(k * 24 + d * 1.6)) > .84), n=70); z = curve(q, .97); e = q[-1]; f.limb([z, e], (3.6, 3.6), GOLD, .1, n=6)
    a = math.atan2(e[1] - z[1], e[0] - z[0]); o = (e[0] + math.cos(a) * 7, e[1] + math.sin(a) * 7); [f.form([(o[0] + math.cos(j) * 4, o[1] + math.sin(j) * 4), (o[0] + math.cos(j + .4) * 8.6, o[1] + math.sin(j + .4) * 8.6, 1), (o[0] + math.cos(j + .8) * 4, o[1] + math.sin(j + .8) * 4)], INDIGO, 2, .2) for j in np.arange(0, tau, tau / 7)]; f.orb(o[0], o[1], 5.4, 5.4, INDIGO, .02)
    sg = p['leg']
    def boot(k, f0, lo):                                            # knee to toe in one line
        K = R(k)[0]; e = R((f0[0] - sg * 3, f0[1] - abs(sg)))[0]; f.form([(K[0] - 5, K[1] - 4), (K[0] + 4.4, K[1] - 5), (K[0] + 5.6, K[1] + 3), (ln(K, e, .5)[0] + 5.4, ln(K, e, .5)[1]), (e[0] + 3.4, e[1] - 3), (e[0] + 4.4, e[1] + 2.4, 1), (e[0] - 3, e[1] + 3), (e[0] - 10, e[1] + 2.6), (e[0] - 12.6, e[1] - 1.4, 1), (e[0] - 6, e[1] - 2), (e[0] - 2.6, e[1] - 5), (ln(K, e, .5)[0] - 4.4, ln(K, e, .5)[1])], HAIR, 4, lo - .24); f.form([(K[0] - 6, K[1] + 1), (K[0] + 5.6, K[1] + .6), (K[0] + 6.4, K[1] + 4.6), (K[0], K[1] + 6.4), (K[0] - 6, K[1] + 5)], PLUME, 2, lo + .06); f.stroke([(e[0] - 4, e[1] - 1), (e[0] + 3, e[1] - 2)], GOLD[2], .8); f.stroke([(K[0] + 1, K[1] + 8), (ln(K, e, .6)[0] + 1.4, ln(K, e, .6)[1])], HAIR[2], .5)
    boot((12, -72), (0, -44), -.18); boot((1, -73), (8, -46), .02)
    m = f.form(R((7, -87), (25, -87), (31, -78), (24, -70, 1), (17, -72), (11, -66, 1), (4, -69), (-5, -65, 1), (-8, -74), (-2, -82)), INDIGO, 6, .10); f.stroke(R((-6.6, -68), (4, -71.6), (11, -69), (17, -74.4), (25, -72)), GOLD[2], .8, m); f.stroke(R((10, -84), (3, -78), (-2, -70)), INDIGO[0], .8, m); f.stroke(R((18, -84), (15, -76), (12, -69)), INDIGO[0], .8, m); f.stroke(R((12, -84), (5, -78), (0, -70)), INDIGO[4], .5, m)
    # trunk: scales the colour of night over a back that has pulled that lance out of worse things
    m = f.form(R((5, -85), (13, -83.6), (23, -85), (24, -93), (28, -102), (21, -109), (8, -110), (0, -105), (2, -94)), INDIGO, 7, .06)
    for v in range(5):
        for u in range(6): q = R((3 + u * 4.4 + 2.2 * (v % 2), -104 + v * 4.2))[0]; g = (np.abs(np.hypot(X - q[0], Y - q[1]) - 2.3) < .5) & (Y > q[1]) & m; f.flat(g, INDIGO[1])
    f.form(R((3, -88), (13, -86.6), (25, -88), (25, -84), (13, -82), (4, -84)), GOLD, 2, -.04); q = R((9, -85))[0]; f.orb(q[0], q[1], 3., 3., GOLD, .16); f.flat(np.hypot(X - q[0], Y - q[1]) < 1.2, HAIR[1])
    F = [(-6, -103), (-1, -110), (8, -114), (20, -114), (29, -109), (35, -101)]; f.form(R(*F, (37, -96, 1), (31, -98), (30, -92, 1), (24, -97), (20, -91, 1), (14, -97), (8, -92, 1), (3, -98), (-3, -94, 1), (-4, -99)), PLUME, 4, -.10, .14, 6); [f.stroke(R((u, -108), (u + 1, -103), (u + d, -98)), PLUME[1], .55) for u, d in ((0, -2), (7, 0), (14, 1), (21, 3), (28, 4))]
    # her head: a jaw to break walnuts, war paint, and the skull of the previous bird
    hx_, hy_, r = p['h']; hh = about((11, -112), r, (hx_, hy_)); K = lambda *L: R(*[hh(((q[0] - 11) * 1.16 + 11, (q[1] + 112) * 1.16 - 112) + tuple(q[2:])) for q in L]); j = p['hj']
    f.form(R((6, -106), (17, -106)) + K((17, -114), (7, -114)), SKIN, 4, -.2)
    f.form(K((12, -127), (21, -125), (24, -115), (24, -106), (20, -101, 1), (17, -106), (13, -112)), HAIR, 4, .0); f.stroke(K((19, -122), (20, -113), (19, -105)), HAIR[0], .7)
    fc = f.form(K((3, -127), (.8, -121), (.8, -116.6), (1.6, -112.4 + j), (4.4, -108.8 + 2 * j), (8.6, -108.4 + 1.6 * j), (13.6, -112), (16, -117), (16, -125), (10, -129)), SKIN, 6, .08)
    f.stroke(K((12.4, -118), (11, -113.4), (8.6, -110.4 + j)), SKIN[1], .5, fc); f.stroke(K((8.4, -115.6), (13.4, -114)), INDIGO[2], .9, fc)
    for u, w, k in ((3., 2.2, 1), (9.4, 3., -1)):
        q = K((u, -119.8))[0]; f.flat((np.hypot((X - q[0]) / (w + 1), (Y - q[1]) / 3.4) < 1) & fc, INDIGO[0]); f.eye(q[0], q[1] + .1, w + .2, 2.9, GALE, p['he'], .4 * k, INDIGO[0], look=(-.6, .1), cut=fc); f.flat((np.abs(X - q[0] + .8) < .7) & (np.abs(Y - q[1] - .3) < 1.2 * min(1, p['he'])), INDIGO[1]) if p['he'] > .3 else None
    f.stroke(K((11.6, -121), (14, -122.6)), INDIGO[0], .7); f.stroke(K((1, -123), (4.6, -121.6)), HAIR[1], .8); f.stroke(K((7, -121.6), (13, -124)), HAIR[1], .9)
    f.form(K((5, -120), (2.2, -117), (.2, -115), (2.4, -113.8), (5.4, -114.4)), SKIN, 2, .2, line=SKIN[1])
    if j > .2: f.flat(ring(K((1.8, -111.8), (6, -112.4), (9.6, -111.8), (7, -108.9 + 1.6 * j), (3, -109 + 1.6 * j))), HAIR[0]); f.stroke(K((2.6, -111.6), (8, -111.6)), BONE[3], .7); f.stroke(K((3, -109 + 1.6 * j), (7, -108.9 + 1.6 * j)), HAIR[1], .7)
    else: f.stroke(K((2, -111.8), (4.6, -112.2), (8.4, -111.4)), HAIR[1], .8); f.stroke(K((3.2, -110.8), (6.4, -110.8)), HAIR[2], .6)
    mx, my, mr = p['helm']; hq = about((10, -124), mr, (mx, my)); V = lambda *L: K(*[hq(q) for q in L]); cr = p['crest']
    for k, (u, v, L, d) in enumerate(((10, -134, 17, -17), (15, -132, 23, -12), (19, -129, 25, -5), (21, -125, 23, 1), (21, -120, 18, 6))): a = V((u, v))[0]; f.form([(a[0] - 3, a[1] - 2), (a[0] + L * .5 + cr * .4, a[1] + d * .7 - 3), (a[0] + L + cr, a[1] + d + fl(k * .2, 1.2), 1), (a[0] + L * .55 + cr * .4, a[1] + d * .6 + 3), (a[0] - 1, a[1] + 4)], BEAK if k % 2 else HAIR, 2, .06)
    f.form(V((18, -125), (21, -119), (20, -112), (17, -107, 1), (15, -113), (14, -121)), BONE, 2, .0)
    f.form(V((21, -121), (23, -128), (18.6, -135), (9, -137.4), (1, -134.6), (-6, -131), (-12.6, -126), (-15.4, -118, 1), (-11, -121.4), (-4, -122.8), (2, -123.4), (6, -125.6), (12, -125), (17, -121)), BONE, 6, .08); f.stroke(V((-11, -123.6), (-4, -126), (2, -127)), BONE[1], .6); q = V((7, -130))[0]; f.flat(((X - q[0]) / 4.2) ** 2 + ((Y - q[1]) / 3.4) ** 2 < 1, BONE[1]); f.flat(((X - q[0]) / 3.4) ** 2 + ((Y - q[1]) / 2.7) ** 2 < 1, INDIGO[0]); q = V((-4.6, -128.6))[0]; f.flat(((X - q[0]) / 2.) ** 2 + ((Y - q[1]) / .9) ** 2 < 1, BONE[0]); f.stroke(V((13, -136), (15, -131), (13.6, -127)), BONE[1], .6); f.stroke(V((15, -131), (18, -129)), BONE[1], .5)
    # rein arm
    a, b_, d, n = limb_arm((19, -103), p['E'], p['W'], .04, 1.12); f.stroke([(a[0] + 2, a[1] + 3), (ln(a, b_, .6)[0] + 2.6, ln(a, b_, .6)[1])], SKIN[1], .5); rs = B0((H_[0] - 9 * math.cos(H_[2]), H_[1] + 5 - 9 * math.sin(H_[2]))) if not p['dug'] else B0((-24, -60)); f.stroke([d, ((d[0] + rs[0]) / 2 + 3, (d[1] + rs[1]) / 2 + 8), rs], HAIR[1], .8, np.ones((H, W), bool)); f.orb(d[0], d[1], 3.9, 3.7, SKIN, .1); [f.stroke([(d[0] - 3 + 2 * k, d[1] - 2.4), (d[0] - 3.4 + 2 * k, d[1] + 2)], SKIN[1], .45) for k in range(3)]
    f.form([(a[0] - 7, a[1] + 1), (a[0] - 3, a[1] - 7), (a[0] + 5, a[1] - 6), (a[0] + 9, a[1] + 2), (a[0] + 5, a[1] + 5, 1), (a[0] + 1, a[1] + 2), (a[0] - 3, a[1] + 6, 1)], PLUME, 3, .06, .1)
    # its head: three spans of beak and very little else
    if not p['dug']:
        o = B0(H_[:2]); a = H_[2] + p['r'] * .5; c2, s2 = math.cos(a), math.sin(a); Q = lambda *L: [(o[0] + (u * c2 - v * s2) * 1.12, o[1] + (u * s2 + v * c2) * 1.12) + tuple(z) for u, v, *z in L]; j = p['beak']; cc = p['crest']
        for k, (u, v, L, d) in enumerate(((4, -5, 13, 5), (3, -8, 17, -1), (0, -10, 17, -7), (-4, -10, 13, -11))): q = Q((u, v))[0]; f.form([(q[0] - 3, q[1] + 1), (q[0] + L * .5 + cc * .3, q[1] + d * .6 - 2), (q[0] + L + cc * .8, q[1] + d + fl(k * .3, 1), 1), (q[0] + L * .5 + cc * .3, q[1] + d * .5 + 3), (q[0], q[1] + 5)], PLUME, 3, -.08 + .07 * k)
        jw = about((-1, 4), -.62 * j); f.form(Q(*[jw(q) for q in ((1, 3), (-9, 5), (-20, 6), (-27, 7, 1), (-21, 11), (-10, 13), (1, 10))]), BEAK, 3, -.08)
        if j > .25: f.flat(ring(Q((0, 3), (-10, 3), (-22, 3.4), *[jw(q) for q in ((-22, 7), (-10, 6.6), (0, 6))])), HAIR[0]); f.limb(Q((-2, 5), jw((-10, 4)), jw((-17, 3.4))), (1.8, 1.7, .7), HAIR, .3, n=14, line=HAIR[0])
        hd = f.form(Q((9, -2), (6, -9), (-2, -12), (-9, -10), (-12, -4), (-10, 4), (-3, 9), (5, 8)), PLUME, 6, .06, .08)
        f.form(Q((-9, -10), (-17, -10.4), (-25, -7), (-31, -1), (-33.6, 6), (-33, 13.6, 1), (-29, 7.6), (-22, 5), (-12, 5.4), (-4, 6), (-5, -1), (-7, -5)), BEAK, 5, .08); m = ring(Q((-26, -10), (-36, -4), (-37, 15), (-31, 15), (-28.6, 5), (-25, 1))) & f.solid & (f.rgb == np.array(BEAK, np.uint8)[:, None, None]).all(-1).any(0); z = Q((-30, 2))[0]; f.ink(m, INDIGO, .56 + .04 * (z[0] - X) - .03 * (Y - z[1]), .4); f.stroke(Q((-10, -8), (-18, -7.6), (-24, -4.8)), BEAK[4], .8); f.stroke(Q((-5, 3), (-14, 2), (-23, 1.4), (-29, 4)), BEAK[1], .6); q = Q((-15, -4))[0]; f.flat(((X - q[0]) / 2.6) ** 2 + ((Y - q[1]) / 1.2) ** 2 < 1, BEAK[0]); [f.stroke(Q((u, -9), (u - 1.6, -5)), BEAK[1], .5) for u in (-12, -20)]
        q = Q((-3.4, -3.4))[0]; f.flat(((X - q[0]) / 5.6) ** 2 + ((Y - q[1]) / 5.) ** 2 < 1, BEAK[1]); f.flat(((X - q[0]) / 4.4) ** 2 + ((Y - q[1]) / 4.) ** 2 < 1, INDIGO[0]); f.eye(q[0], q[1] + .3, 3.8, 3.5, EYE, p['eye'], -.3 - .3 * p['brow'], INDIGO[0], look=(-.8, .3)); f.flat((np.abs(X - q[0] + 1.) < .8) & (np.abs(Y - q[1] - .6) < 1.5 * min(1, p['eye'])), INDIGO[0]) if p['eye'] > .3 else None
        b = p['brow'] * 1.6; f.form(Q((-12, -4.4 + b, 1), (-9, -8 + b * .6), (-2, -10), (5, -9.6 - b * .3, 1), (1, -6.4), (-6, -5.6 + b * .5)), PLUME, 2, .14); f.stroke(Q((3, -9), (1, -3), (3, 2)), PLUME[1], .6); f.stroke(Q((5.6, -7), (4, -1)), PLUME[1], .5)
    for k, (x, y, a) in enumerate(p['loose']): x, y = CX + x, min(GROUND - 1.5, GROUND + y); rr = 8. - .5 * k; q = max(.2, abs(math.cos(a))); m = ((X - x) / rr) ** 2 + ((Y - y + rr * q) / (rr * q)) ** 2; f.ink(m < 1, GOLD, .5); f.ink(m < .62, (INDIGO, HAIR, BONE)[k % 3], .6); f.flat(m < .12, INDIGO[0])
    for k, (x, y, a) in enumerate(p['feathers']): x, y = CX + x, min(GROUND - 1, GROUND + y); u, v = math.cos(a), math.sin(a); f.form([(x - u * 6, y - v * 6, 1), (x - v * 2.2, y + u * 2.2), (x + u * 6, y + v * 6, 1), (x + v * 2.2, y - u * 2.2)], PLUME, 2, .2)
    if p['dug']:                                                   # what it cannot see is not there
        q = curve(NK, 1.); k = p['dug']; f.form([(q[0] - 17 * k, GROUND + .5, 1), (q[0] - 12 * k, GROUND - 5 * k), (q[0] - 4, GROUND - 9 * k), (q[0] + 5, GROUND - 8 * k), (q[0] + 13 * k, GROUND - 4 * k), (q[0] + 19 * k, GROUND + .5, 1)], PLUME, 5, .16, .1)
    f.p = p; f.B = B0; f.R = R; f.K2 = K2; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); hx_, hy_, hr = ((0, 0, 0.), (-3, 1.5, -.05), (-3, 1.5, -.05), (1, -1, .08))[i // 6] if i % 6 > 1 else (0, 0, 0.) if i < 12 else (-1.5, .5, .02); hx_, hy_, hr = (hx_, hy_, hr) if i else (0, 0, 0.)
    k = {13: .4, 14: 1., 15: .7, 16: 0., 17: .8, 18: 1., 19: .6, 20: .1}.get(i, 0); rake = {15: 8, 16: 12, 19: 8, 20: 10}.get(i, 0)          # the bird nods like the chicken it is and sharpens a claw on the floor; she swings a boot
    L = ((18 - 5 * k, -26 - 8 * k, 1 - 12 * k + rake * .8, -4 - 9 * k, .25 * k, 1.), LEGS[1])
    return figure(t=t, bob=.9 * b, r=.012 * l, legs=L, n1=(-32 + .4 * hx_, -79 + .5 * hy_), hd=(-36 + hx_, -103 + hy_ + .6 * b, hr + .02 * l), beak=.12 + .28 * (i in (15, 19)) + .1 * k, eye={7: .4, 8: .1, 9: .5}.get(i, 1.), wing=.10 * l + .35 * (i in (4, 5)), ra=.02 * l2, h=(.4 * l2, .4 * b, .04 * l2), he={16: .4, 17: .1, 18: .5}.get(i, .95), W2=(-15 + .4 * l, -87 + .5 * b), la=2.72 + .03 * l2, leg=1.1 * math.sin(tau * (2 * t)), hair=(2.4 * l3, 2.2 * l2), crest=1.8 * l3, tail=(1.8 * l3, 1.6 * l2), pen=2.4 * l3, sh=(.8 * l3, 0, .04 * l3))
CR = ((20., -21., 1., -4., 0., 1.), (33., -22., 23., -4., 0., 1.))
RUN1 = ((-6., -33., -28., -16., .5, 1.), (42., -31., 60., -21., -1.1, .8)); RUN2 = ((38., -30., 52., -17., -.9, .8), (-2., -32., -20., -15., .45, 1.)); PL = ((2., -24., -22., -4., 0., 1.), (40., -25., 46., -5., -.35, 1.))
def snow(f, x, y, n, R, k, seed=0): dust(f, CX + x, GROUND + y, n, R, k, seed, PLUME[1:5])
def flakes(f, L, k=1.): sparks(f, [(CX + x, GROUND + y, z * k) for x, y, z in L], GALE)
AT = steps(BASE, None,
    dict(r=.06, bob=2, ra=.05, hd=(-32, -101, .02), n1=(-30, -78), W2=(-12, -90), la=2.9, legs=CR, hair=(-2, 0), crest=-1, tail=(-2, 1), wing=.4, brow=.8, h=(1, 0, .05), beak=.2),
    dict(x=8, bob=7, r=.14, ra=.06, hd=(-24, -96, -.04), n1=(-27, -76), W2=(-8, -92), E2=(-2, -92), la=3.02, legs=((23, -17, 1, -4, 0, 1.), (36, -18, 23, -4, 0, 1.)), wing=.9, tail=(-4, 3), hair=(-4, -1), crest=-3, brow=1.1),
    dict(x=14, bob=11, r=.20, hd=(-17, -91, -.10), n1=(-24, -74), W2=(-3, -93), E2=(3, -92), la=3.05, legs=((26, -13, 1, -4, 0, 1.1), (39, -14, 23, -4, 0, 1.1)), wing=1.3, beak=.5, eye=1.1, tail=(-6, 5), hj=.4),
    dict(x=-28, y=9, bob=0, r=-.10, ra=-.04, hd=(-50, -80, -.10), n1=(-34, -71), W2=(-19, -94), E2=(-6, -94), la=3.20, legs=RUN1, wing=1.8, beak=.8, tail=(9, 7), hair=(12, 11), crest=8, pen=9, h=(-1, 0, -.05), hj=.8, leg=-2, sh=(6, 5, .4)),
    dict(x=-60, y=0, bob=3, r=-.17, ra=-.10, hd=(-50, -72, -.16), n1=(-34, -68), W2=(-28, -96), E2=(-13, -97), la=3.30, legs=PL, wing=2.1, beak=1., tail=(12, 9), hair=(14, 14), crest=10, pen=12, hj=1., sh=(8, 7, .8)),
    dict(x=-59, bob=5, r=-.12, W2=(-21, -95), la=3.20, hair=(4, 3), crest=2, tail=(3, 2), pen=3, wing=1., beak=.7, hj=.7, sh=(-3, 1, .3), hd=(-47, -76, -.08)),
    dict(x=-42, y=3, bob=0, r=.04, ra=.03, hd=(-36, -102, .05), n1=(-31, -79), W2=(-15, -88), E2=(-6, -92), la=2.95, legs=((10, -31, -8, -11, .3, 1.), (30, -26, 27, -4, 0, 1.)), hair=(-4, -2), crest=-3, tail=(-4, -2), pen=-3, wing=.3, beak=.2, hj=0., h=(0, 0, .04), sh=(-3, 0, 0.)),
    dict(x=-20, y=2, r=.03, legs=((20, -27, 6, -4, 0, 1.), (24, -32, 14, -12, .3, 1.)), la=2.8, hair=(-2, 0), crest=-1, tail=(-2, 0), sh=(-1, 0, 0), brow=.6), dict(x=-5, y=0, r=.01, legs=((14, -29, 0, -7, .15, 1.), LEGS[1]), la=2.74, W2=(-15, -87), hair=(1, 1), crest=1, tail=(1, 1), pen=1, brow=.4, wing=.1, sh=(0, 0, 0)))
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 't': i / 10})
    if i in (2, 3): snow(f, 26, -1, 5, 12, .6 + .2 * (i - 2), i)
    if i == 4: snow(f, 30, -1, 8, 24, 1., 3); flakes(f, [(20 + 9 * j, -30 - (j * 37 % 80), 1.) for j in range(9)])
    if i in (4, 5): gust(f, (-20 if i == 4 else -50), 1. if i == 5 else .6)
    if i == 5: q = f.K2((86, 0))[0]; f.glow(blast(q[0] - 6, q[1], 27, 1.08, 5, 1.15) * (~f.solid), GALE); snow(f, -72, -1, 8, 26, 1., 4); flakes(f, [((q[0] - CX) + 34 * math.cos(j * 2.4), (q[1] - GROUND) + 34 * math.sin(j * 1.9), 1.3) for j in range(12)])
    if i == 6: q = f.K2((86, 0))[0]; snow(f, -72, -3, 8, 34, .7, 4); flakes(f, [((q[0] - CX) + 46 * math.cos(j * 2.4 + .4), (q[1] - GROUND) + 44 * math.sin(j * 1.9 + .3), 1.) for j in range(12)])
    return f
def gust(f, x0, k):                                                # the wind it rides on, or that rides on it
    for j in range(7): y = GROUND - 12 - j * 19 - 5 * (j % 2); L = 70 + (j * 31 % 50); x = CX + x0 + 34 + (j * 23 % 34); u = np.clip((X - x) / L, 0, 1); d = np.abs(Y - y + 3 * np.sin(u * 5 + j)); f.glow(np.where((X > x) & (X < x + L) & (d < 1.5 * (1 - u) + .4), k * (.78 * (1 - u) + .1), 0) * (~f.solid), GALE)
TUCK = ((22., -36., 4., -26., .5, .9), (32., -34., 16., -22., .4, .9)); KICK = ((-10., -52., -40., -58., 1.25, 1.), (-2., -36., -34., -36., 1.1, 1.))
HV = steps(BASE, None,
    dict(r=.03, bob=3, hd=(-38, -99, -.12), n1=(-32, -77), beak=.3, brow=.9, legs=CR, la=2.8, h=(-1, 1, -.05), wing=.3), dict(x=6, bob=8, r=.10, hd=(-30, -94, -.12), n1=(-29, -75), legs=((23, -16, 1, -4, 0, 1.), (36, -17, 23, -4, 0, 1.)), wing=-.5, tail=(-3, 4), hair=(-3, 2), W2=(-12, -88), la=2.9),
    dict(x=10, bob=15, r=.14, hd=(-24, -89, -.10), n1=(-26, -73), legs=((28, -9, 1, -4, 0, 1.2), (41, -10, 23, -4, 0, 1.2)), wing=-.9, tail=(-5, 8), hair=(-4, 5), crest=-3, brow=1.3, hj=.4, h=(0, 2, 0.)),
    dict(x=-4, y=24, bob=0, r=.02, hd=(-38, -110, .22), n1=(-31, -82), legs=((22, -20, 12, 6, -.7, .7), (34, -20, 26, 8, -.7, .7)), wing=1.9, beak=.9, tail=(2, -10), hair=(2, -8), crest=-4, pen=-4, hj=.8, h=(0, -1, .08), la=2.6, sh=(0, -6, .2), leg=1),
    dict(x=-24, y=42, r=.10, hd=(-38, -108, .10), legs=((24, -30, 10, -12, -.1, .8), (35, -28, 22, -8, -.1, .8)), wing=-.9, beak=.5, tail=(6, -6), hair=(8, -4), crest=3, sh=(4, -2, .4)),
    dict(x=-46, y=50, r=.26, hd=(-34, -104, -.10), n1=(-30, -79), legs=TUCK, wing=1.9, tail=(8, 2), hair=(9, 4), crest=5, pen=5, brow=1.5, eye=1.15, la=2.5, sh=(4, 4, .6)),
    dict(x=-72, y=40, r=.50, hd=(-26, -102, -.30), n1=(-28, -78), legs=((4, -46, -16, -44, .9, .9), (12, -36, -8, -30, .8, .9)), wing=-.6, beak=.8, tail=(10, 6), hair=(12, 8), crest=8, ra=-.12, la=2.4, hj=.9),
    dict(x=-96, y=22, r=.66, hd=(-22, -100, -.42), n1=(-28, -77), legs=KICK, wing=2.2, beak=1.1, tail=(14, 10), hair=(16, 14), crest=11, pen=10, ra=-.20, la=2.35, hj=1.1, sh=(9, 9, 1.), leg=-2),
    dict(x=-93, y=21, r=.72, legs=((-8, -50, -38, -56, 1.3, 1.25), (0, -34, -32, -34, 1.15, 1.25)), hair=(7, 4), tail=(6, 2), crest=4, wing=.6, sh=(2, 2, .6)),
    dict(x=-70, y=18, r=.30, hd=(-36, -106, .05), n1=(-31, -80), legs=TUCK, wing=2., beak=.5, tail=(-3, -8), hair=(-4, -6), crest=-3, ra=-.06, la=2.55, hj=.4, pen=-3, sh=(-3, -4, .2)),
    dict(x=-48, y=0, bob=12, r=.02, hd=(-34, -96, -.05), n1=(-30, -76), legs=((26, -12, 1, -4, 0, 1.2), (39, -13, 23, -4, 0, 1.2)), wing=.5, beak=.2, tail=(-5, 5), hair=(-6, 6), ra=0., la=2.75, hj=0., brow=.8, h=(0, 3, 0.), sh=(0, 0, 0)),
    dict(x=-24, bob=0, y=2, r=.03, hd=(-36, -104, .06), n1=(-32, -80), legs=((20, -27, 6, -4, 0, 1.), (24, -32, 14, -12, .3, 1.)), wing=.2, tail=(-2, -1), hair=(-2, -2), crest=-1, h=(0, 0, 0), eye=1.), dict(x=-6, y=0, r=.01, legs=((14, -29, 0, -7, .15, 1.), LEGS[1]), hd=(-36, -103, 0.), n1=(-32, -79), la=2.72, W2=(-15, -87), hair=(1, 1), crest=1, tail=(1, 1), pen=1, brow=.4, wing=.05, beak=.12))
def heavy(i):
    if i == 0: return idle(0)
    f = figure(**{**HV[i], 't': i / 14})
    if i in (2, 3): snow(f, 26, -1, 6, 16, .5 + .3 * (i - 2), i)
    if i == 4: snow(f, 16, -1, 11, 40, 1.2, 2)
    if i == 5: snow(f, 14, -2, 10, 48, .8, 2)
    if i == 7: gust(f, -50, .6)
    if i == 8:
        gust(f, -70, 1.); x, y = CX - 146, GROUND - 68; f.glow(blast(x, y, 42, 1.12, 6, 1.35) * (~f.solid) * (X > CX - 246 / .86), GALE); an = np.arctan2(Y - y, X - x); d = np.hypot(X - x, (Y - y)); f.glow(np.where((np.abs(np.mod(an * 11 / tau + .3, 1) - .5) < .13 * (1.35 - d / 64)) & (d < 62) & (d > 26) & (X < x + 34), .8, 0) * (~f.solid), GALE)
        flakes(f, [(-146 + 60 * math.cos(j * 2.4), -68 + 58 * math.sin(j * 1.9), 1.4) for j in range(18)]); snow(f, -120, -1, 9, 44, 1., 3)
    if i == 9: flakes(f, [(-150 + 74 * math.cos(j * 2.4 + .5), -62 + 66 * math.sin(j * 1.9 + .4), 1.1) for j in range(18)]); f.glow(blast(CX - 152, GROUND - 68, 26, .6, 9, 1.4) * (~f.solid), GALE); snow(f, -124, -3, 9, 54, .8, 3)
    if i == 11: snow(f, -32, -1, 11, 40, 1.2, 4)
    if i == 12: snow(f, -32, -3, 9, 48, .6, 4)
    return f
UPL = 4.60
CT = steps(BASE, None,
    dict(ra=.03, h=(0, -1, .05), la=3.1, W2=(-14, -90), hd=(-35, -104, .05), wing=.3, brow=0.), dict(bob=3, r=.03, legs=CR, la=3.7, W2=(-13, -95), E2=(-6, -91), hd=(-32, -101, .0), wing=.8, tail=(-2, 2), hair=(-2, 1), he=.6, hj=.2),
    dict(bob=-1, r=.07, legs=LEGS, la=4.2, W2=(-12, -101), E2=(-7, -92), hd=(-30, -110, .4), n1=(-31, -82), beak=.6, wing=1.4, tail=(2, 7), hair=(4, 6), crest=3, pen=5, hj=.6, he=1.),
    dict(bob=-3, r=.10, la=UPL, W2=(-11, -108), E2=(-7, -95), hd=(-27, -112, .72), n1=(-32, -84), beak=1.1, wing=2., tail=(5, 12), hair=(8, 12), crest=6, pen=9, sh=(2, 7, .3), hj=1.1, eye=.8, h=(0, -2, .12)), dict(hair=(4, 16), tail=(3, 15), crest=3, wing=1.6, sh=(-2, 9, .6), pen=6, W2=(-11, -110)), dict(hair=(9, 13), tail=(6, 12), crest=7, wing=2.1, sh=(3, 8, .9), pen=10, beak=.9), dict(hair=(4, 16), tail=(3, 15), crest=3, wing=1.6, sh=(-2, 9, 1.2), pen=6, W2=(-11, -108), beak=1.1),
    dict(hair=(7, 9), tail=(4, 8), wing=1.2, sh=(1, 5, 1.4), beak=.6, hd=(-30, -109, .4), hj=.5, la=4.3, W2=(-12, -102)), dict(bob=2, r=.03, la=3.5, W2=(-13, -94), E2=(-6, -92), hd=(-34, -102, .02), n1=(-32, -79), beak=.2, wing=.5, tail=(-2, 0), hair=(-3, 0), crest=-1, pen=-2, sh=(0, 0, 0), hj=0., brow=.6, eye=1., h=(0, 0, 0)), dict(bob=.5, r=.01, la=2.9, W2=(-15, -88), hd=(-36, -103, 0.), wing=.2, tail=(1, 1), hair=(1, 1), pen=1, crest=1, brow=.4), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12}); k = {3: .4, 4: .8, 5: 1., 6: 1., 7: 1., 8: .7, 9: .3}.get(i, 0)
    if k:                                                          # she calls the squadron. The squadron is her
        air = ~f.solid
        for j, x in enumerate((-86, -62, 74, 98)):
            h = (104 + 12 * (j in (1, 2))) * min(1, k * 1.2); x0 = CX + x; y1 = GROUND - 4 - h; m = (Y > y1) & (Y < GROUND - 2); w = np.clip((Y - y1) / 40, .12, 1) * 3.3 + 3.2 * (np.abs(Y - y1 - 64) < 2); tw = np.sin((Y - y1) * .42) > .3; f.glow(np.where(m & (np.abs(X - x0) < w), (.8 - .3 * tw * (Y < y1 + 62)) * k, 0) * air, GALE)
            u = (X - x0) / 26; v = Y - y1 - 34 - 3 * np.sin(u * 5 - i * 1.3); f.glow(np.where((u > .05) & (u < 1) & (np.abs(v) < 6 * (1 - .4 * u)) & ~((u > .7) & (np.abs(v) < 14 * (u - .7))), .46 * k, 0) * air, GALE)
        for j in range(5):
            cy = GROUND - 14 - j * 27; rx, ry = 74 + 12 * math.sin(j * 1.7 + i), 13; a = np.arctan2((Y - cy) / ry, (X - CX - 4) / rx); d = np.hypot((X - CX - 4) / rx, (Y - cy) / ry); st = noise(a * 3 + 9 - i * .9 + j * 4, d * 3, 5); f.glow(np.where((np.abs(d - 1) < .13) & (st > .42), k * (.35 + .75 * (st - .42)), 0) * air, GALE)
        flakes(f, [(4 + (60 + (j * 13 % 40)) * math.cos(j * 2.4 - i * .8), -20 - (j * 29 % 130), 1.2) for j in range(16)], k); snow(f, 4, -1, 12, 70, .8 * k, i)
    return f
FE = lambda k, n=5: tuple((-20 - 16 * j * k + 6 * (j % 2), -92 - 14 * math.sin(j * 1.7) + 26 * k * k * (.6 + .2 * (j % 3)) - 14 * k, j * 1.3 + 1.6 * k) for j in range(n))
HT = steps(BASE, dict(x=12, bob=-2, r=.20, ra=.12, hd=(-24, -108, .62), n1=(-29, -80), beak=1.1, eye=1.1, brow=-1., wing=2., h=(3, -1, .22), hj=1., he=.2, W=(-6, -98), E=(12, -92), la=2.4, W2=(-10, -92), legs=((14, -30, -10, -12, .5, 1.), (33, -25, 25, -4, 0, 1.)), hair=(-14, 6), crest=-7, tail=(-7, 9), pen=-7, helm=(1, 3, -.12), sh=(-6, 6, .5), feathers=FE(.3)),
    dict(x=18, r=.26, hd=(-16, -108, .85), n1=(-28, -80), h=(4, 0, .32), hair=(-17, 9), wing=1.2, la=2.2, sh=(-8, 8, .8), feathers=FE(.8), helm=(0, 5, -.18)), dict(x=14, r=.10, bob=2, ra=.03, hd=(-28, -104, .3), n1=(-31, -79), beak=.5, wing=.5, legs=((22, -25, 7, -4, 0, 1.), (32, -27, 26, -6, .1, 1.)), hj=.4, he=.5, h=(1, 1, .08), W=(-3, -86), E=(17, -88), la=2.6, W2=(-15, -87), hair=(3, -2), crest=3, tail=(3, -3), pen=3, sh=(4, 0, .2), feathers=FE(1.3), helm=(0, 5, -.16)),
    dict(x=9, r=.03, bob=1, hd=(-36, -101, -.06), n1=(-32, -78), beak=.15, brow=1.2, eye=1., wing=.2, legs=LEGS, hj=0., h=(0, 0, 0.), hair=(-2, 1), crest=-1, tail=(-1, 1), pen=-1, sh=(-2, 0, 0), la=2.75, feathers=FE(1.7), helm=(0, 3, -.10)), dict(x=5, r=.01, helm=(0, 1, -.04), brow=.9, he=.9, hair=(1, 0), feathers=FE(2.1, 4)), dict(x=2, r=0., bob=0, helm=(0, 0, 0), brow=.6, feathers=(), hd=(-36, -103, 0.), n1=(-32, -79), sh=(0, 0, 0), crest=0, tail=(0, 0), pen=0, la=2.72, wing=0.), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 7})
SIT = ((30., -6., 4., -3., 0., 1.), (42., -7., 22., -3., 0., 1.))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=14, bob=3, r=.05, hd=(-32, -103, .12), n1=(-31, -79), beak=.4, brow=-1.2, eye=1.15, wing=.4, h=(1, 0, .08), hj=.5, he=1., legs=((22, -25, 7, -4, 0, 1.), (34, -26, 28, -4, 0, 1.)), la=2.6, helm=(0, 4, -.12), feathers=FE(1.4), sh=(0, 0, 0)),
    dict(x=12, bob=9, r=.02, hd=(-37, -98, -.18), n1=(-33, -76), legs=((25, -17, 5, -4, 0, 1.), (38, -18, 25, -4, 0, 1.)), beak=.2, wing=.2, hair=(1, 2), feathers=FE(2.)), dict(x=10, bob=20, r=-.02, hd=(-43, -88, -.45), n1=(-36, -74), legs=((29, -10, 4, -3, 0, 1.), (41, -11, 23, -3, 0, 1.)), wing=.6, hair=(0, 6), tail=(0, 6), crest=-2, h=(0, 1, 0), hj=.2, la=2.66, helm=(0, 3, -.10), feathers=()),
    dict(x=9, bob=31, r=-.03, hd=(-50, -64, -.9), n1=(-42, -72), legs=SIT, wing=.2, tail=(2, -4), hair=(1, -4), beak=.3, he=1.1, h=(-1, 2, -.12), hj=.5, la=2.72), dict(hd=(-55, -30, -1.4), n1=(-46, -70), dug=.7, bob=33, wing=1.2, tail=(3, 6), h=(-2, 2, -.2), sh=(0, 4, .2)),
    dict(dug=1., wing=.2, tail=(2, 0), h=(-1, 1, .10), hj=0., he=.5, la=2.80, E2=(-4, -88), W2=(-13, -82)), dict(h=(-2, 2, -.06), he=.3, helm=(-1, 4, -.12), ra=-.04, loose=((36, -12, 0.), (52, -14, .3), (50, -4, .5))), dict(h=(-3, 4, -.18), he=.1, helm=(-3, 7, -.24), ra=-.10, W=(-7, -78), E=(15, -84), loose=((26, -4, 1.0), (66, -6, 1.1), (54, 0, 1.3)), tail=(2, -3), hair=(1, -5)), dict(h=(-4, 6, -.26), he=0., helm=(-4, 9, -.30), ra=-.16, loose=((22, 0, 1.4), (76, 0, 1.4), (54, 0, 1.45)), hair=(1, -6), wing=-.1), dict(helm=(-4, 10, -.32), ra=-.18))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': 0 if i > 6 else i / 17})
    if i in (5, 6): snow(f, 24 if i == 5 else -34, -1, 10, 38 if i == 5 else 18, 1. if i == 5 else 1.1, 4)
    if i == 7: snow(f, -36, -3, 7, 24, .7, 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17), heavy=(heavy, 14)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, LIGHT, BITS, HEAVY_VOICE = 'commander', GALE, PLUME, 'commander_lance'
