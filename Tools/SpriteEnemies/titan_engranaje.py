"""Titán de Engranajes: a thousand pieces that turn at once. Three were left over when he was put together, and he has not slept since."""
import kit; CANVAS = (430, 212, 276, 188); kit.canvas(*CANVAS)
from kit import *
IRON = ramp('110d20', '2a2446', '4c4474', '776fa2', 'aaa6c8', 'e6e4f2'); BRASS = ramp('3a180e', '7c4216', 'c08226', 'eebe48', 'fff0a4'); ROSE = ramp('340c1a', '7a2830', 'b85448', 'e4947a', 'ffd4b8'); CHROME = ramp('34405c', '7a94b0', 'c2d8e4', 'fbffff'); PAPER = ramp('8a7868', 'dccfae', 'fdf6de'); OIL = ramp('08060e', '1c1628')
LAMP = ramp('0c3428', '1c8450', '66dc72', 'd2ff9c', 'ffffff')
PALETTE = IRON + BRASS + ROSE + CHROME + PAPER + OIL
#  c: the middle of the great wheel (its pieces turn round it), turn: how many teeth everything has gone round; wh: the wheel squeezed (rx, ry); A, B: far and near arm: elbow, wrist, where the fist points, how open it is; fa, fb: feet; head: moved and turned; jaw; gaze; spare: how high the three spare pieces jump; can: his oil can (x, y, turn); ball: he is rolled up and this is his turn; apart: he has come undone
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., c=(9., -65.), turn=0., wh=(1., 1.), A=((-51., -61.), (-54., -21.), 1.66), B=((63., -65.), (56., -22.), 1.50), sa=(-29., -82.), sb=(45., -93.), fa=(-12., 0.), fb=(27., 0.), head=(0., 0., 0.), jaw=.0, eyes=.9, brow=0., gaze=(-1., .6), spare=0., can=None, pour=0., ball=None, shine=0., apart=None, back=0, chips=())
SPARE = ((-97., 0.), (-86., 0.), (-75., 0.))
def cog(f, x, y, R, N, ph, r, h=3., hub=.34, lo=0., holes=0, inner=0., wh=(1., 1.), ih=0., iN=0, bolts=0, line=None, rot=0.):
    """A toothed wheel seen from the front: its teeth, its bevel, the brushed face, and what is cut out of it."""
    dx, dy = (X - x) / wh[0], (Y - y) / wh[1]
    if rot: dx, dy = dx * math.cos(rot) + dy * math.sin(rot), dy * math.cos(rot) - dx * math.sin(rot)
    d = np.hypot(dx, dy); a = np.arctan2(dy, dx) / tau; tooth = lambda n, s: np.clip((.5 - np.abs((a * n + s) % 1 - .5)) * 4.4 - .62, 0, 1)
    edge = R + h * tooth(N, ph); m = d < edge; ux, uy = dx / np.maximum(d, .1), dy / np.maximum(d, .1); sh = -(ux * .55 + uy * .80)
    v = .56 + lo + .13 * np.cos(2 * tau * a + 1.7); v = np.where(edge - d < 1.8, .58 + lo + .42 * sh, v)
    if inner: ie = inner - ih * tooth(iN, ph * iN / N) if iN else inner; m &= d > ie; v = np.where(d - ie < 1.6, .52 + lo - .34 * sh, v)
    f.part(m, r, v, .22, line=line)
    if inner: k = (np.abs(d - R - .2) < .75) & m; f.flat(k & (sh > -.2), r[1]); f.flat((np.abs(d - R + 1.) < .55) & m & (sh < .1), r[-1])
    if holes: z = (d > R * hub + 1.6) & (d < R * .80) & (np.abs((a * holes + ph * holes / N) % 1 - .5) < .33) & m; f.flat(z, r[0]); f.flat(z & (d > R * .80 - 1.2) & (uy > .1), r[3])
    if not inner: k = d < R * hub; f.ink(k & m, r, .60 + lo + .34 * sh * np.clip(d / (R * hub), 0, 1), .4); f.flat((np.abs(d - R * hub) < .6) & m, r[0]); f.flat(d < max(.9, R * hub * .34), r[0])
    if inner and bolts: k = (np.abs(d - (R + inner) / 2 - .2) < 1.5) & (np.abs((a * bolts + ph * bolts / N) % 1 - .5) < .27) & m; f.flat(k, r[0]); f.flat(np.roll(k, 1, 0) & ~k & m, r[4])
    for b in range(bolts): q = (b / bolts - ph / N + 0.) * tau; rb = (R + inner) / 2 if inner else R * .7; bx, by = x + rb * math.cos(q) * wh[0], y + rb * math.sin(q) * wh[1]; f.flat(np.hypot(X - bx, Y - by) < 1.9, r[0]); f.flat(np.hypot(X - bx + .4, Y - by + .4) < 1.1, r[-1])
    return m
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); T = p['turn']; at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=92.); P = lambda *L: [at(q) for q in L]; F = lambda x, y: (CX + x, min(GROUND + .5, GROUND + y))
    def barrel(a, b, w0, w1, r, lo=0., line=None):                    # a turned piece of metal: its shine runs along it
        L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L; nx, ny = (-uy, ux) if (-uy * LX + ux * LY) > 0 else (uy, -ux); m = poly([(a[0] + nx * w0, a[1] + ny * w0), (b[0] + nx * w1, b[1] + ny * w1), (b[0] - nx * w1, b[1] - ny * w1), (a[0] - nx * w0, a[1] - ny * w0)])
        s = ((X - a[0]) * nx + (Y - a[1]) * ny) / np.maximum(.5, w0 + (w1 - w0) * np.clip(((X - a[0]) * ux + (Y - a[1]) * uy) / L, 0, 1)); f.part(m, r, .20 + lo + .72 * np.exp(-((s - .38) / .40) ** 2) + .14 * (s < -.72), .35, line=line); return m
    def spares(up):                                                   # one wheel, one bolt, one spring: nobody has ever asked for them
        for n, (x, y) in enumerate(SPARE):
            h = up * (.7 + .3 * ((n * 2) % 3)); x, y = CX + x, GROUND - h
            if n == 0: cog(f, x, y - 6.4, 4.6, 9, .3 + h * .05, BRASS, 2., .36)
            elif n == 1: f.slab([(x - 2.2, y), (x - 2.2, y - 9), (x + 2.2, y - 9), (x + 2.2, y)], CHROME, .62, .5); [f.stroke([(x - 2, y - 1.6 - 2 * k), (x + 2, y - 2.4 - 2 * k)], CHROME[0], .45) for k in range(3)]; f.form([(x - 4.6, y - 8.4, 1), (x - 4.6, y - 12.6, 1), (x + 4.6, y - 12.6, 1), (x + 4.6, y - 8.4, 1)], ROSE, 2, .16)
            else: [f.limb([(x - 3.4, y - 1.4 - 2.9 * k), (x + 3.4, y - 2.8 - 2.9 * k)], (1.15, 1.15), CHROME, .12, n=10) for k in range(4)]
    def fist(w, a, lo, k=1.):                                        # an anvil with knuckles
        c, s = math.cos(a), math.sin(a); Z = lambda *L: [(w[0] + (u * c - v * s) * k, min(GROUND + .8, w[1] + (u * s + v * c) * k)) + tuple(z) for u, v, *z in L]
        m = f.form(Z((-3, -8), (3, -12.4), (14, -13), (19.6, -10, 1), (20.4, 0), (19.6, 10, 1), (14, 13), (3, 12), (-3, 8)), IRON, 7, .08 + lo, .10)
        for v in (-6.4, 0, 6.4): f.stroke(Z((8, v), (20, v * 1.02)), IRON[0], 1., m, 16)
        f.stroke(Z((7.4, -12), (7, 0), (7.4, 12)), IRON[1], .9, m, 20); f.stroke(Z((1.6, -10.6), (1, 0), (1.6, 10)), BRASS[2], 1.5, m, 20)
        for v in (-9.4, -3.2, 3.2, 9.4): q = Z((11.4, v))[0]; f.orb(q[0], q[1], 1.9 * k, 1.9 * k, BRASS, .16)
    def arm(S, E, W, a, lo, W0=1.):                                   # a shoulder that is a wheel, a sleeve that is a cylinder, and the bright rod that comes out of it
        s, e, w = at(S), at(E), at(W); f.limb([s, ((s[0] + e[0]) / 2 - .10 * (e[1] - s[1]), (s[1] + e[1]) / 2 + .10 * (e[0] - s[0])), e], (9.6, 8.8, 7.4), IRON, lo, lambda q, d: .14 * (noise(X * .3, Y * .3, 5) - .5) - .3 * (np.abs(q - .52) < .035), n=36)
        L = math.hypot(w[0] - e[0], w[1] - e[1]) or 1; ux, uy = (w[0] - e[0]) / L, (w[1] - e[1]) / L; z = lambda u: (e[0] + ux * u, e[1] + uy * u); k = min(26., L * .62)
        barrel(z(k - 3), z(L + 1), 4.2, 4.2, CHROME, lo * .6); barrel(z(-5), z(k), 9.4, 8.8, IRON, .02 + lo); barrel(z(k - 4.6), z(k + 1.6), 10.2, 10.2, BRASS, lo); barrel(z(3), z(6), 9.8, 9.8, ROSE, lo)
        hx, hy = -uy * 11, ux * 11; o = (e[0] + hx * .1, e[1] + hy * .1); cog(f, o[0], o[1], 6.8, 10, -T * 1. + .3, ROSE, 2.6, .4, lo); fist(w, a, lo)
    def foot(h, q, lo):
        a, b = at(h), at((q[0], q[1] - 8)); g = lambda u: (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u); barrel(a, g(.55), 10., 8.4, IRON, lo); barrel(g(.45), g(1.05), 4., 4., CHROME, lo)
        for u in (.60, .74, .88, 1.): z = g(u); f.limb([(z[0] - 6.6, z[1] + 1), (z[0] + 6.6, z[1] - 1.4)], (1.5, 1.5), ROSE, lo + .06, n=12)
        x, y = at(q)[:2]; f.form([(x - 18, y + .5, 1), (x - 17, y - 6), (x - 9, y - 10.6), (x + 6, y - 10.6), (x + 12, y - 6), (x + 12, y + .5, 1)], IRON, 5, lo + .06, .1); f.form([(x - 18, y + .5, 1), (x - 17.4, y - 5.4), (x - 11, y - 7), (x - 9.4, y + .5, 1)], BRASS, 3, lo + .04); f.stroke([(x - 8, y - 2), (x + 11, y - 2)], IRON[0], .7)
    def wheel(c, wh, T, lo=0.):                                       # the great one: a ring with teeth on both sides, three planets and a sun, and all of them mesh
        x, y = c; R = 36.; bk = (np.hypot((X - x) / wh[0], (Y - y) / wh[1]) < 30); f.flat(bk, OIL[0]); f.flat(bk & (noise(X * .2, Y * .2, 3) > .62), OIL[1])
        g = np.hypot((X - x) / wh[0], (Y - y) / wh[1]) < 27
        for n in range(3):                                            # behind the works, the lamp that keeps him awake
            q = tau * (n / 3 + 1 / 4); f.stroke([(x, y), (x + 24 * math.cos(q) * wh[0], y + 24 * math.sin(q) * wh[1])], IRON[2], 2.6, g, 20); f.stroke([(x, y - .8), (x + 24 * math.cos(q) * wh[0], y - .8 + 24 * math.sin(q) * wh[1])], IRON[3], .8, g, 20)
        f.glow(np.where(g & (f.rgb == np.array(OIL[0], np.uint8)).all(-1) | g & (f.rgb == np.array(OIL[1], np.uint8)).all(-1), np.clip(.62 + .3 * p['shine'] - np.hypot((X - x) / wh[0], (Y - y) / wh[1]) / 42, 0, 1) * p['eyes'], 0), LAMP)
        cog(f, x, y, R, 18, T * 18 / 27., BRASS, 6.8, 0, .02 + lo, inner=26.8, wh=wh, ih=2.6, iN=27, bolts=9)
        for n in range(3): q = tau * (n / 3 - 1 / 12); cog(f, x + 18.6 * math.cos(q) * wh[0], y + 18.6 * math.sin(q) * wh[1], 6.4, 8, -T + 8 * (n / 3 - 1 / 12) + .5 + (.5 if n == 1 else 0), (ROSE, CHROME, ROSE)[n], 2.6, .42, .06 + lo, wh=wh)
        cog(f, x, y, 9.4, 11, T, IRON, 2.8, .52, .12 + lo, wh=wh); d = np.hypot((X - x) / wh[0], (Y - y) / wh[1]); f.flat(d < 4.2, OIL[0]); f.glow(np.where(d < 4., 1.15 - d / 5.2, 0) * min(1, p['eyes'] + p['shine']), LAMP)
    def headpiece(K, wear=1.):
        j = p['jaw'] * 9
        for x, y, h in ((-1, -104, 13), (4, -100, 10)): a, b = K((x, y))[0], K((x + 5, y - h))[0]; f.limb([a, K((x + 5.4, y - 1))[0], b], (2.4, 2.4, 2.2), ROSE, -.02, n=18); f.orb(b[0], b[1], 3.2, 1.8, BRASS, .1)
        f.form(K((-12, -100), (-2, -100), (4, -88), (-2, -78), (-14, -78)), IRON, 5, -.16)
        f.flat(ring(K((-42, -93), (-40, -84 + j), (-24, -80 + j), (-8, -84 + j), (-5, -94))), OIL[0])
        if p['jaw'] > .35:                                          # what does the grinding
            for x in (-31, -17): q = K((x, -88 + j * .35))[0]; cog(f, q[0], q[1], 4.2, 8, T * 1.5 if x < -20 else -T * 1.5, ROSE, 2.2, .3, .0)
        m = f.form(K((-44, -88 + j, 1), (-46, -80 + j), (-38, -71 + j), (-22, -69 + j), (-7, -73 + j), (0, -84 + j * .6), (0, -92, 1), (-8, -86 + j * .9), (-26, -84 + j)), IRON, 7, .10, .08); f.stroke(K((-42, -78 + j), (-24, -74.6 + j), (-5, -79 + j)), IRON[1], .8, m)
        for x in (-38, -30, -22, -14): q = K((x, -73.6 + j - (x + 26) ** 2 * -.012))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1.2, BRASS[3])
        for k in range(5): x = -41 + 7.4 * k; y = -85.6 + j + (1.6 if k in (0, 4) else 0) - (1 if k == 4 else 0); f.slab(K((x - 3., y), (x - 2.6, y - 7.4 - (2 if k == 1 else 0)), (x + 2.4, y - 7.4 - (2 if k == 1 else 0)), (x + 2.8, y)), CHROME, .74, .5)
        h = f.form(K((-41, -93, 1), (-42, -103), (-35, -113), (-22, -117), (-8, -115), (1, -107), (2, -94), (-6, -90, 1), (-24, -92)), IRON, 8, .06, .12)
        for x in (-35, -27, -19): f.slab(K((x - 2.6, -93), (x + 2.8, -92.6), (x + 2.2, -88), (x - 2.2, -88.4)), CHROME, .84, .4)
        f.stroke(K((-41, -95), (-24, -94), (-4, -92.6)), IRON[1], .8, h); f.stroke(K((-10, -115), (-7, -105), (-5, -92)), IRON[1], .7, h); [f.flat(np.hypot(X - K((x, y))[0][0], Y - K((x, y))[0][1]) < 1.1, IRON[4]) for x, y in ((-3, -106), (-1.6, -99), (-37, -96), (-14, -95.4))]
        ex, ey = K((-14.6, -102.6))[0]; f.flat((np.hypot(X - ex, Y - ey) < 5) & h, OIL[0]); f.eye(ex, ey, 4., 3.6, LAMP, p['eyes'], -.35 - .3 * p['brow'], OIL[0], look=(p['gaze'][0], p['gaze'][1])); f.flat((np.abs(X - ex - p['gaze'][0]) < 1.) & (np.abs(Y - ey - p['gaze'][1]) < 1.6) & (p['eyes'] > .3), OIL[0])
        ex, ey = K((-30, -103))[0]; cog(f, ex, ey, 6.8, 11, T, BRASS, 1.9, .3, .08); f.flat(np.hypot(X - ex, Y - ey) < 5.4, OIL[0]); f.eye(ex, ey, 5., 4.8, LAMP, p['eyes'] * 1.05, .3 + .3 * p['brow'], OIL[0], look=(p['gaze'][0] * 1.4, p['gaze'][1] * 1.4)); f.flat((np.hypot(X - ex - p['gaze'][0] * 1.5, Y - ey - p['gaze'][1] * 1.4) < 1.5) & (p['eyes'] > .3), OIL[0])
        b = 1.6 * p['brow']; f.form(K((-44, -108 + b * .2, 1), (-38, -114), (-22, -112), (-6, -114), (0, -110 - b, 1), (-9, -106.6 - b * .3), (-21, -105.4 + b), (-32, -108.6 + b)), IRON, 4, .24)
        ck = lambda u: -21 + 18 * u                                     # his crown is a wheel lying down
        for n in range(9):
            q = tau * (n / 9 + T / 9); c_, s_ = math.cos(q), math.sin(q)
            if s_ < 0: x = ck(c_); f.slab(K((x - 2, -115), (x - 1.6, -121.4), (x + 1.6, -121.4), (x + 2, -115)), BRASS, .34)
        f.form(K((-39.6, -114.6, 1), (-39, -119.6, 1), (-21, -118), (-3, -119.6, 1), (-2.4, -114.6, 1), (-21, -112.4)), BRASS, 4, .06)
        for n in range(9):
            q = tau * (n / 9 + T / 9); c_, s_ = math.cos(q), math.sin(q)
            if s_ >= 0: x, w = ck(c_), 2.6 * (.35 + .65 * s_); y = -119.4 + 1.6 * s_; f.slab(K((x - w, y + 1), (x - w * .8, y - 5.6), (x + w * .8, y - 5.6), (x + w, y + 1)), BRASS, .82 - .3 * (x > -14))
        f.stroke(K((-38, -115.6), (-21, -113.6), (-4, -115.6)), BRASS[1], .7)
    if p['ball'] is not None:                                          # rolled up: nothing but a wheel with a grudge
        c = at((0, -44)); r = p['ball']
        wheel(c, p['wh'], -r / tau * 27, .04)
        for u, k in ((.2, 1), (3.5, 1), (1.9, 0), (5.1, 0)):          # two fists and two boots that hold on to the rim
            a = r + u; q = (c[0] + 45 * math.cos(a) * p['wh'][0], c[1] + 45 * math.sin(a) * p['wh'][1])
            if k: b = (c[0] + 20 * math.cos(a + 1.25), c[1] + 20 * math.sin(a + 1.25)); barrel(((q[0] + b[0]) / 2, (q[1] + b[1]) / 2), q, 6., 6., IRON, -.02); fist(q, a + 3.4, .0, .74)
            else: Z = lambda *L: [(q[0] + (-u_ * math.sin(a) + v * math.cos(a)) * .9, min(GROUND + .5, q[1] + (u_ * math.cos(a) + v * math.sin(a)) * .9)) + tuple(z) for u_, v, *z in L]; f.form(Z((-15, 1, 1), (-14, -6), (-7, -11), (6, -11), (12, -6), (12, 1, 1)), IRON, 5, .02, .1); f.form(Z((-15, 1, 1), (-14.4, -5.4), (-8, -7), (-6.4, 1, 1)), BRASS, 3)
        q = np.hypot((X - c[0]) / 13, (Y - c[1]) / 10.6); f.flat(q < 1.12, IRON[0]); f.flat(q < 1, OIL[1])
        for e, k in ((-5.4, 1), (5., -1)): f.eye(c[0] + e, c[1] - .4, 4.8, 4.8, LAMP, .95, .62 * k, OIL[0], look=(-1, .6))
        spares(p['spare']); f.p = p; return f
    if p['apart'] is not None:                                         # undone: every piece goes its own way
        q = p['apart']
        for x, y, R, N, ph, r in q['cogs']: cog(f, CX + x, min(GROUND - R - 1.6, GROUND + y), R, N, ph, r, 2.6, .4, .02)
        for x, y, a in q['feet']: Z = lambda *L: [(CX + x + u * math.cos(a) - v * math.sin(a), min(GROUND + .5, GROUND + y + u * math.sin(a) + v * math.cos(a))) + tuple(z) for u, v, *z in L]; f.form(Z((-16, 0, 1), (-15, -6), (-8, -10.6), (6, -10.6), (12, -6), (12, 0, 1)), IRON, 5, -.04, .1); f.form(Z((-16, 0, 1), (-15.4, -5.4), (-9, -7), (-7.4, 0, 1)), BRASS, 3)
        for x, y, x2, y2 in q['rods']: a, b = F(x, y), F(x2, y2); barrel(a, b, 4., 4., CHROME, -.04); g = lambda u: (a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u); barrel(g(.4), g(1.), 7.6, 7.6, IRON, 0.); barrel(g(.36), g(.44), 8.6, 8.6, BRASS, 0.)
        x, y, ph, wh = q['wheel']; wheel((CX + x, min(GROUND - 42.4 * wh[1], GROUND + y)), wh, ph)
        for x, y, a in q['fists']: fist(F(x, y), a, 0.)
        x, y, a = q['head']; hd = about((-20, -90), a, (x + 20, y + 90)); headpiece(lambda *L: [F(*hd(z)[:2]) + tuple(z[2:]) for z in L]); spares(p['spare']); f.p = p; return f
    c = at(p['c'])[:2]
    for x, y, R, N, r in p['chips']: cog(f, CX + x, min(GROUND - R - 2, GROUND + y), R, N, x * .13, r, 2., .4)
    # behind: the yoke that carries the shoulders, and the pipes of his back
    for x0, y0, x1, y1 in ((14, -98, 19, -119), (26, -98, 34, -116)): a, b = P((x0, y0), (x1, y1)); f.limb([a, ((a[0] + b[0]) / 2 + 3, (a[1] + b[1]) / 2 + 2), b], (4.4, 4.2, 4.), ROSE, -.10, lambda q, d: -.2 * (np.abs(q - .7) < .06), n=24); f.orb(b[0], b[1], 5.4, 2.6, BRASS, .0, .2); f.flat(np.hypot((X - b[0]) / 3.6, (Y - b[1] + .4) / 1.4) < 1, OIL[0])
    f.form(P((-36, -92), (-28, -101), (6, -106), (40, -100), (48, -90), (44, -76), (20, -70), (-20, -70), (-34, -78)), IRON, 8, -.24, .1)
    if not p['back']: arm(p['sa'], *p['A'], -.10)
    foot((24, -36), p['fb'], -.08); foot((-6, -36), p['fa'], -.02)
    wheel(c, p['wh'], T)
    if p['back']: arm(p['sa'], *p['A'], -.04)
    for S, lo in ((p['sa'], -.04),): s = at(S); f.orb(s[0], s[1], 13., 12., IRON, lo, 0, .12); cog(f, s[0] - 1, s[1], 7.4, 11, -T + .2, ROSE, 2.4, .4, lo)
    hd = about((-14, -90), p['head'][2] - .06, (p['head'][0] - 9, p['head'][1] + 4), 1.06); headpiece(lambda *L: P(*[hd(q) for q in L]))
    def oil():                                                      # a drop for the shoulder, a drop for the elbow, and the rest for him
        x, y, a = p['can']; o = at((x, y)); Z = lambda *L: [(o[0] + u * math.cos(a) - v * math.sin(a), o[1] + u * math.sin(a) + v * math.cos(a)) + tuple(z) for u, v, *z in L]; f.limb(Z((-6, -6), (-16, -12), (-25, -21)), (2.6, 1.8, .9), ROSE, .1, n=24); f.form(Z((-13, 11, 1), (-11.6, -4), (-5, -14), (5, -14), (11.6, -4), (13, 11, 1)), ROSE, 7, .12); f.stroke(Z((-12, 6), (0, 7.4), (12, 6)), BRASS[3], 1.2); f.form(Z((-5, -13), (-4, -18), (4, -18), (5, -13)), BRASS, 2, .14)
        q = Z((-3, -3))[0]; f.glow(np.where((np.abs(X - q[0]) + np.abs(Y - q[1]) < 3.4), .8, 0), LAMP); tip = Z((-26, -22))[0]
        if p['pour']: g = p['pour']; f.glow(np.where((np.abs(X - tip[0] + .5 * np.sin(Y * .4)) < 1.5) & (Y > tip[1]) & (Y < tip[1] + 30 * g), 1., 0), LAMP)
    arm(p['sb'], *p['B'], .02); p['can'] and oil(); s = at(p['sb']); f.orb(s[0], s[1], 16.4, 15., IRON, .06, 0, .12); [f.orb(s[0] + 13 * math.cos(u), s[1] + 12 * math.sin(u), 1.5, 1.5, BRASS, .1) for u in (3.5, 4.2, 4.9, 5.6)]; cog(f, s[0], s[1] + 2, 8.6, 12, T + .4, ROSE, 2.8, .4, .04)
    spares(p['spare']); f.p = p; return f
def behind(f, draw):                                                # light at his back
    k, l, c = f.solid.copy(), f.lit.copy(), f.light.copy(); draw(); f.lit = np.where(k, l, f.lit); f.light[k] = c[k]
def puff(f, k, s=1.):                                               # his pipes let go
    for x, y in ((21, -123), (36, -120)):
        if 0 < k < 1: f.smoke([(CX + x + 5 * k * a + 7 * k * s, GROUND + y - (5 + 9 * a) * k * 2.2, (2.4 + 1.5 * a) * math.sin(math.pi * min(1, k * 1.1)) + .4, 1.05) for a in range(3)], SMOKE, seed=5)
def idle(i):
    t, b, l, l2, l3 = sway(i); g = {8: .4, 9: .8, 10: 1., 11: 1., 12: 1., 13: 1., 14: .7, 15: .3}.get(i, 0.)          # again he looks at the three of them; again he does not know
    f = figure(turn=3 * t, sq=1 + .012 * b, lean=-.7 * l, sa=(-29, -82 - 1. * l), sb=(45, -93 - 1.2 * l), A=((-51 - .8 * b, -61 - .8 * l), (-54, -21), 1.66), B=((63 + 1. * b, -65 - .9 * l), (56, -22), 1.5), head=(-.6 * l2 - 2.4 * g, .7 * l2 + 2.6 * g, .02 * l2 - .10 * g), jaw=.04 + .05 * b + .12 * g, gaze=(-1 - .8 * g, .6 + 1.0 * g), brow=-.7 * g, eyes={16: .5, 17: .08, 18: .5}.get(i, .9), shine=.06 * l2); puff(f, (i - 17) / 7.); return f
AT = steps(BASE, None, dict(turn=.4, x=2, lean=5, sq=.96, head=(1, 2, .04), sb=(48, -92), B=((74, -70), (66, -40), 1.9), brow=.6, gaze=(-1.4, 0)), dict(turn=.2, x=5, lean=11, sq=.94, wide=1.02, head=(2, 3, .10), sb=(51, -90), B=((86, -82), (61, -72), 2.9), brow=1., jaw=.15, fa=(-15, 0), A=((-53, -62), (-60, -21), 1.7)), dict(turn=-.2, x=8, lean=16, sq=.91, wide=1.03, head=(2, 5, .15), sb=(54, -88), B=((92, -80), (66, -70), 3.0), brow=1.3, jaw=.3, eyes=1.1, fa=(-18, 0), A=((-56, -62), (-65, -21), 1.75)),
    dict(turn=1.6, x=-14, lean=-10, sq=1.03, wide=.99, head=(-1, -3, -.10), sa=(-24, -84), sb=(30, -88), B=((6, -66), (-38, -56), 3.05), jaw=.7, eyes=1.15, A=((-40, -62), (-36, -28), 1.3), fa=(-26, -7), fb=(38, 0), spare=2., back=0), dict(turn=2.6, x=-30, lean=-19, sq=.93, wide=1.03, head=(-2, 2, -.16), sa=(-18, -84), sb=(16, -82), B=((-22, -59), (-85, -44), 3.12), jaw=1., eyes=1.25, A=((-28, -58), (-20, -21), 1.4), fa=(-22, 0), fb=(54, 0), spare=7.), dict(turn=2.8, x=-29, lean=-17, sq=.92, head=(-2, 3, -.12), B=((-19, -58), (-78, -44), 3.1), jaw=.8, spare=3.),
    dict(turn=2.9, x=-18, lean=-8, sq=.96, wide=1.01, head=(-1, 2, -.06), sa=(-24, -82), sb=(30, -88), B=((22, -62), (-22, -46), 2.8), jaw=.4, eyes=1., brow=.8, A=((-42, -60), (-40, -21), 1.5), fa=(-14, 0), fb=(42, 0), spare=0.), dict(turn=2.95, x=-7, lean=0, sq=.98, wide=1., head=(0, 1, 0.), sa=(-28, -82), sb=(41, -92), B=((52, -60), (32, -36), 2.1), jaw=.15, brow=.4, A=((-49, -61), (-50, -21), 1.6), fa=(-9, 0), fb=(33, -4)), dict(turn=3., x=-1, lean=0, sq=.99, sb=(45, -93), B=((62, -63), (54, -25), 1.6), jaw=.05, brow=.1, A=BASE['A'], sa=BASE['sa'], fa=(-12, 0), fb=(27, 0), head=(0, 0, 0)))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 3: puff(f, .45, 1.6)
    if i == 4: behind(f, lambda: [sweep(f, CX - 6, GROUND - 40, 52 - 5 * k, 5.9, 3.6, 4., .8 - .15 * k, STEELARC, .55) for k in range(3)])
    if i == 5: behind(f, lambda: f.glow(blast(CX - 142, GROUND - 46, 30, 1.15, 4), LAMP)); [behind(f, lambda k=k: f.glow(np.where(np.abs(Y - GROUND + 46 - 11 * k) < 2.2 * np.clip((X - CX + 122) / 14, 0, 1) * np.clip((CX - 62 - 10 * abs(k) - X) / 52, 0, 1), .15 + .6 * np.clip((CX - 70 - X) / 50, 0, 1), 0), STEELARC)) for k in (-1, 1)]; sparks(f, [(CX - 142 + 36 * math.cos(a), GROUND - 46 + 30 * math.sin(a * 1.7), 1.3) for a in range(10)], LAMP); dust(f, CX - 50, GROUND - 1, 6, 26, .8, 2)
    if i == 6: behind(f, lambda: f.glow(blast(CX - 146, GROUND - 52, 21, .36, 7), LAMP)); sparks(f, [(CX - 144 + 46 * math.cos(a * 1.3), GROUND - 48 + 38 * math.sin(a * 1.9), .9) for a in range(8)], LAMP); puff(f, .3)
    if i == 7: puff(f, .6)
    return f
BT = steps(BASE, None, dict(turn=.5, x=5, lean=5, sq=.93, wide=1.02, head=(2, 4, .08), sb=(47, -90), B=((68, -62), (52, -26), 1.4), brow=.8, jaw=.1), dict(turn=1.2, x=12, lean=10, sq=.82, wide=1.05, head=(8, 10, .22), sa=(-22, -80), sb=(44, -86), A=((-48, -72), (-46, -40), 1.2), B=((70, -68), (50, -40), 1.9), brow=1.2, eyes=1.1), dict(turn=2.2, x=16, lean=6, sq=.72, wide=1.02, head=(20, 14, .5), sa=(-12, -80), sb=(36, -84), A=((-36, -84), (-24, -60), .6), B=((62, -80), (40, -56), 2.4), fa=(-6, 0), fb=(20, 0), jaw=0.),
    dict(new=1, x=22, ball=-1.1, wh=(1.05, .95)), dict(x=24, ball=-2.6, wh=(1.08, .92)), dict(x=-4, y=12, ball=-4.4, wh=(.98, 1.02)), dict(x=-52, y=20, ball=-6.4, wh=(1.0, 1.0)), dict(x=-104, y=0, ball=-8.6, wh=(1.10, .90), spare=0.), dict(x=-108, y=1, ball=-10.4, wh=(1.03, .97)), dict(x=-110, y=0, ball=-12., wh=(1.02, .98)),
    dict(new=1, x=-74, lean=8, sq=.78, wide=1.04, head=(10, 10, .3), sa=(-18, -80), sb=(42, -84), A=((-46, -74), (-44, -44), 1.2), B=((66, -70), (56, -44), 1.4), brow=1., eyes=1.1, jaw=.5, turn=1.), dict(x=-36, lean=3, sq=.92, wide=1.02, head=(3, 4, .08), sa=BASE['sa'], sb=BASE['sb'], A=((-52, -64), (-56, -26), 1.6), B=((64, -66), (58, -28), 1.5), fa=(-18, -8), fb=(25, 0), jaw=.2, brow=.5, turn=2.2), dict(x=-6, lean=0, sq=.98, wide=1., head=(0, 1, 0), A=BASE['A'], B=BASE['B'], fa=(-12, 0), fb=(29, 0), jaw=.05, brow=.1, eyes=.9, turn=2.9))
def heavy(i):
    f = idle(0) if i == 0 else figure(**{**BT[i], 'spare': {4: 1., 5: 2., 8: 13., 9: 6., 10: 3.}.get(i, 0.)})
    if i == 2: puff(f, .4, 1.6)
    if i in (4, 5):                                                  # it turns before it moves: the floor pays for it
        x = CX + 24; sparks(f, [(x + 14 + (10 + 13 * (a % 5)) * (1. + .2 * (i - 4)), GROUND - 3 - 5 * ((a * 7 + i) % 6) * (.4 + .16 * (a % 5)), 1.3 if a % 2 else .8) for a in range(16)], LAMP); dust(f, x + 44, GROUND - 1, 7, 26 + 6 * (i - 4), 1., 3)
    if i in (6, 7):
        c = (CX - 4 - 48 * (i - 6), GROUND - 56 - 8 * (i - 6)); behind(f, lambda: [sweep(f, c[0] + 9 + 11 * k, c[1] + 3 * k, 55 - 4 * k, 7.6 - .1 * k, 4.9, 7. - k, 1. - .15 * k, STEELARC) for k in range(5)]); sparks(f, [(c[0] + 52 + 9 * a, c[1] + 22 * math.sin(a * 2.1), .9) for a in range(7)], LAMP)
    if i == 8: behind(f, lambda: f.glow(blast(CX - 122, GROUND - 26, 62, 1.15, 5, .95), LAMP)); dust(f, CX - 104, GROUND - 1, 14, 78, 1.25, 3); sparks(f, [(CX - 112 + 66 * math.cos(a), GROUND - 14 - 74 * abs(math.sin(a * 1.7)), 1.3) for a in range(18)], LAMP)
    if i in (9, 10):                                                 # and there he stays for a while, grinding
        k = i - 9; behind(f, lambda: f.glow(blast(CX - 134, GROUND - 12, 34 - 8 * k, .8 - .3 * k, 8 + i, .8), LAMP)); sparks(f, [(CX - 134 - (4 + 5 * (a % 5)) * (1 + .3 * k), GROUND - 4 - (9 * ((a * 5 + i * 3) % 9)) * (.5 + .14 * (a % 5)), 1.3 if a % 2 else .8) for a in range(18)], LAMP); dust(f, CX - 100, GROUND - 2, 12, 84 + 6 * k, .95 - .25 * k, 3 + k)
    if i == 11: puff_ = [(CX - 76 + 9 * a, GROUND - 104 - 6 * a, 4.4 - .5 * a, 1.) for a in range(5)]; f.smoke(puff_, SMOKE, seed=6)
    return f
GOOD = dict(B=((74, -92), (54, -112), 3.6), sb=(46, -94))
CT = steps(BASE, None, dict(turn=.2, lean=2, sq=.97, head=(-1, 2, -.05), B=((70, -66), (60, -40), 1.2), brow=-.5, gaze=(1.2, .8), jaw=.1), dict(GOOD, turn=.3, lean=3, sq=.98, head=(-2, 1, -.04), B=((76, -84), (62, -92), 4.2), can=(58, -112, 0.), gaze=(1.6, -.6)), dict(GOOD, turn=.4, lean=2, sq=1., head=(-3, 0, -.06), can=(42, -124, -.55), gaze=(1.6, -1.), eyes=1.), dict(turn=.8, can=(39, -126, -1.0), pour=1., head=(-4, 0, -.10), shine=.3), dict(turn=1.6, pour=1., can=(39, -127, -1.06), shine=.7, sq=1.01, jaw=.35), dict(turn=2.8, pour=1., can=(39, -126, -1.02), shine=1., head=(-3, -2, -.02), jaw=.5, brow=-.2, eyes=1.1), dict(turn=4.2, pour=0., can=(44, -123, -.4), shine=1., sq=1.02, head=(-1, -3, .04), jaw=.6), dict(turn=5.4, can=(58, -112, 0.), B=((76, -84), (62, -92), 4.2), shine=.8, sq=1.01, brow=.6, gaze=(-1.2, .4), jaw=.4), dict(turn=6.2, can=None, B=((74, -66), (64, -40), 1.2), shine=.5, jaw=.2, head=(0, 0, 0), sq=.98), dict(turn=6.8, B=((64, -64), (57, -24), 1.45), sb=BASE['sb'], shine=.2, lean=0, eyes=.95, jaw=.05, brow=.2), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); k = {4: .45, 5: .8, 6: 1., 7: .95, 8: .65, 9: .35}.get(i, 0.)
    if k:                                                            # oiled, everything he is turns twice as fast: even the light does it with teeth
        def halo():
            d, a = np.hypot(X - CX - 6, Y - GROUND + 64), np.arctan2(Y - GROUND + 64, X - CX - 6) / tau; R = 78 + 6 * (i - 5) / 3; e = R + 7 * np.clip((.5 - np.abs((a * 26 + CT[i]['turn'] * .6) % 1 - .5)) * 4 - .6, 0, 1); f.glow(np.where((d < e) & (d > R - 5) & (Y < GROUND - 1), k * (.95 - .5 * (d < e - 2)), np.where((np.abs(d - R + 11) < 1) & (Y < GROUND - 1), .4 * k, 0)), LAMP)
        behind(f, halo); sparks(f, [(CX + 6 + (70 + 5 * (a % 3)) * math.cos(a * 1.7 + i), GROUND - 64 - 66 * abs(math.sin(a * 1.3 + i * .7)), 1.2) for a in range(8)], LAMP)
    if i == 7: puff(f, .4, .4)
    if i == 8: puff(f, .65, .4)
    return f
def bits(k): return tuple((x * k - 8, -64 + y * k + 58 * k * k, R, N, c) for x, y, R, N, c in ((-44, -52, 4., 8, BRASS), (-66, -20, 3., 7, ROSE), (24, -70, 3.4, 8, CHROME), (-26, -84, 2.6, 7, ROSE)))
HT = steps(BASE, dict(turn=-1.4, x=8, lean=13, sq=.97, head=(5, -3, .28), jaw=1., eyes=1.1, brow=-1., gaze=(1, -1), sa=(-24, -86), sb=(50, -96), A=((-46, -72), (-62, -48), 2.2), B=((72, -72), (74, -40), 1.1), fa=(-20, -5), chips=bits(.35), spare=5.), dict(turn=-2., x=15, lean=18, sq=.94, head=(8, -2, .40), jaw=1.1, eyes=.3, A=((-42, -78), (-66, -66), 2.8), B=((78, -76), (88, -50), .8), fa=(-26, -9), chips=bits(.75), spare=8.), dict(turn=-1.2, x=12, lean=8, sq=.94, wide=1.02, head=(4, 2, .14), jaw=.5, eyes=.7, brow=-.4, sa=BASE['sa'], sb=(46, -92), A=((-52, -64), (-62, -30), 1.8), B=((68, -66), (66, -26), 1.4), fa=(-24, 0), chips=bits(1.15), spare=2.), dict(turn=-.6, x=7, lean=1, sq=.96, head=(-2, 4, -.10), jaw=.2, eyes=.9, brow=-.8, gaze=(-1.8, 1.8), A=((-52, -61), (-60, -21), 1.7), B=((64, -64), (59, -22), 1.5), fa=(-19, 0), chips=bits(1.5), spare=0.), dict(turn=-.2, x=2, lean=0, sq=.98, head=(-1, 2, -.05), brow=.8, gaze=(-1, .6), jaw=.05, A=((-51, -61), (-56, -21), 1.66), B=((63, -65), (57, -22), 1.5), fa=(-14, 0), chips=()), dict(turn=0., x=0, sq=.99, head=(0, 0, 0), brow=.4), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
def heap(wheel, head, fists, feet, rods, cogs, spare=0.): return dict(apart=dict(wheel=wheel, head=head, fists=fists, feet=feet, rods=rods, cogs=cogs), spare=spare)
CG = ((6.8, 10, ROSE), (8.6, 12, ROSE), (6.4, 8, CHROME), (6.8, 10, BRASS), (4.6, 9, ROSE))
def cogs(*L): return tuple((x, y, CG[n][0], CG[n][1], x * .16, CG[n][2]) for n, (x, y) in enumerate(L))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(turn=0., x=8, lean=3, sq=1.02, head=(0, -3, 0.), jaw=.5, eyes=1.2, brow=-1., gaze=(-1.8, 1.8), sa=(-30, -86), sb=(46, -97), A=((-54, -66), (-60, -30), 1.7), B=((66, -70), (62, -30), 1.4), fa=(-19, 0), chips=(), spare=0.), dict(x=9, lean=5, turn=.5, eyes=.7, head=(3, 0, .12), jaw=.9, A=((-58, -68), (-70, -36), 2.1), B=((72, -74), (76, -40), 1.0), chips=((-30, -110, 4, 8, BRASS), (20, -124, 3, 7, ROSE))), dict(x=7, lean=-4, turn=.2, eyes=1.1, sq=1.04, head=(-5, -6, -.22), jaw=1.3, A=((-56, -72), (-74, -46), 2.4), B=((74, -80), (84, -52), .6), sa=(-34, -90), sb=(52, -102), chips=((-48, -104, 4, 8, BRASS), (36, -120, 3, 7, ROSE), (70, -100, 3.4, 8, CHROME))),
    dict(new=1, eyes=1.1, jaw=1.1, brow=-1., gaze=(-1, 1), **heap((12, -68, .4, (1, 1)), (-40, -92, -.35), ((-74, -36, 2.4), (80, -48, .9)), ((-14, 0, 0.), (30, 0, 0.)), ((-52, -76, -68, -46), (66, -80, 78, -58), (-4, -30, -12, -12), (28, -30, 30, -12)), cogs((-60, -92), (58, -112), (4, -116), (88, -80), (-20, -120)))), dict(eyes=.9, **heap((14, -58, .4, (1, 1)), (-46, -70, -.6), ((-84, -18, 2.2), (92, -26, 1.1)), ((-18, 0, -.1), (34, 0, .1)), ((-58, -52, -76, -30), (72, -52, 92, -34), (-2, -22, -20, -8), (30, -22, 38, -8)), cogs((-76, -70), (70, -92), (4, -110), (102, -58), (-30, -112)))),
    dict(eyes=.8, jaw=.7, **heap((18, -46, .8, (1.04, .96)), (-50, -36, -.9), ((-86, -14, 1.7), (100, -14, 1.4)), ((-24, 0, 0), (40, 0, 0)), ((-34, -18, -66, -8), (60, -14, 92, -6), (-6, -10, -34, -6), (34, -12, 60, -5)), cogs((-88, -34), (82, -56), (-2, -82), (112, -24), (-44, -80)), spare=6.)), dict(eyes=.7, brow=-.6, gaze=(-1.8, 1.4), jaw=.3, **heap((26, -42, 2., (1, 1)), (-48, -22, -.5), ((-86, -14, 1.7), (102, -13, 1.5)), ((-22, 0, 0), (42, 0, 0)), ((-30, -6, -64, -5), (62, -5, 94, -5), (-4, -6, -34, -5), (36, -5, 62, -5)), cogs((-98, -12), (90, -22), (-10, -44), (118, -8), (-60, -40)), spare=2.)),
    dict(eyes=.6, **heap((38, -42, 3.4, (.94, 1)), (-46, -20, -.2), ((-86, -14, 1.7), (102, -13, 1.5)), ((-22, 0, 0), (42, 0, 0)), ((-30, -5, -64, -5), (62, -5, 94, -5), (-4, -6, -34, -5), (36, -5, 62, -5)), cogs((-106, -8), (96, -10), (-14, -16), (122, -8), (-70, -12)), spare=0.)), dict(eyes=.45, **heap((42, -42, 3.9, (.80, 1)), (-46, -19, -.14), ((-86, -14, 1.7), (102, -13, 1.5)), ((-22, 0, 0), (42, 0, 0)), ((-30, -5, -64, -5), (62, -5, 94, -5), (-4, -6, -34, -5), (36, -5, 62, -5)), cogs((-108, -8), (98, -10), (-12, -8), (122, -8), (-72, -8)))), dict(eyes=.3, **heap((43, -42, 4., (.66, 1)), (-46, -19, -.12), ((-86, -14, 1.7), (102, -13, 1.5)), ((-22, 0, 0), (42, 0, 0)), ((-30, -5, -64, -5), (62, -5, 94, -5), (-4, -6, -34, -5), (36, -5, 62, -5)), cogs((-108, -8), (98, -10), (-12, -8), (122, -8), (-72, -8)))), dict(eyes=.12, brow=0.), dict(eyes=0.))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (3, 4): puff(f, .4 + .2 * (i - 3), -.6)
    if i in (7, 8, 9): dust(f, CX, GROUND - 1, 12, 96, 1.15 - .3 * (i - 7), 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 14), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, HEAVY_VOICE, LIGHT, BITS = 'colossus', 'hellengine_heavy', LAMP, IRON
