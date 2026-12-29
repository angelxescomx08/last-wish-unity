"""Aprendiz sin Sombra, or the other way round: of the boy only the boots are left. His shadow got up one evening, long as it was, and kept the apron and the job."""
import kit; CANVAS = (310, 172, 186, 150); kit.canvas(*CANVAS)
from kit import *
DARK = ramp('07070d', '151622', '262838', '3c4056', '686e8c'); LINEN = ramp('39324a', '82788a', 'c6bab4', 'eee4d4', 'fffcf2'); HIDE = ramp('26121c', '6a3a2e', 'ae7044', 'e2aa6a', 'fcdca4'); CLOTH = ramp('300a18', '7c1826', 'c83a34', 'f47c56'); STEEL = ramp('1a1c2c', '4a5064', '8c94a4', 'd4d8d8'); MOONY = ramp('3a4478', '7c90d0', 'c4d8f8', 'f6fbff', 'ffffff')
PALETTE = DARK + LINEN + HIDE + CLOTH + STEEL
#  sp: the spine, from the hips to the neck; b1, b2: the near and the far boot, that never leave the floor on purpose (x, y, turn); bw: how thick what comes out of them is; hk: how big the head
#  ef, hf: far elbow and hand (the little hammer), ham: where it points, hot; en, hn: near elbow and hand; note: None or (turn, open); quill: the far hand writes, and the hammer (stow) hangs from the apron
#  head; lid; look; grin 0..1; tongue; cap: (dx, dy, turn), loose: cap and gloves by themselves; frill: how what is frayed trails; apron: 1 on him, 0 on the floor
BASE = dict(x=0., sp=((1., -44.), (6., -56.), (5., -69.), (-4., -78.)), b1=(9., 0., 0.), b2=(-7., 0., 0.), bw=1., hk=1., ef=(-25., -50.), hf=(-31., -66.), ham=-1.9, hot=.9, en=(31., -55.), hn=(25., -42.), note=(.1, 1.), quill=0, stow=0, head=(0., 0., 0.), lid=1., brow=.4, look=(-1., .2), grin=.5, tongue=.6, cap=(0., 0., 0.), loose=0, frill=(0., 0.), apron=1., t=0., peep=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); ox, t = CX + p['x'], p['t']; G = lambda q: (ox + q[0], min(GROUND + .5, GROUND + q[1])) + tuple(q[2:]); bw, hk = p['bw'], p['hk']; S = [G(q) for q in p['sp']]; fx, fy = p['frill']
    def R(u, v):                                                   # a place of him: how far up the spine, how far to the front
        c, e, g = curve(S, u), curve(S, max(0, u - .04)), curve(S, min(1, u + .04)); d = g - e; L = math.hypot(*d) or 1; w = max(0, u - 1) * 30; z = min(0, u) * 30; return (c[0] + d[1] / L * v + d[0] / L * (w + z), min(GROUND + .5, c[1] - d[0] / L * v + d[1] / L * (w + z)))
    def boot(q, lo):
        x, y = G(q[:2]); c, s = math.cos(q[2]), math.sin(q[2]); B = lambda *L: [(x + u * c - v * s, min(GROUND + .5, y + u * s + v * c)) + tuple(z) for u, v, *z in L]
        f.form(B((-6, -16), (0, -14.6), (7.4, -16.4), (7, -9), (8.4, -3), (8.4, .5, 1), (-13, .5, 1), (-15.6, -3.4), (-12, -7.6), (-6.6, -8.8)), HIDE, 5, lo, .08); f.stroke(B((-13.4, -1), (8, -1)), HIDE[0], 1.); f.flat(ring(B((-5, -15.4), (0, -13.8), (6.4, -15.6), (1, -17.2))), DARK[0]); [f.stroke(B((-6.4 + k, -8.6 - 2.4 * k), (-1.4 + .6 * k, -7.6 - 2.4 * k)), LINEN[3], .6) for k in (0, 1, 2)]; f.stroke(B((-12, -5.6), (-9, -6.6)), HIDE[4], .7); f.form(B((-6.6, -17.4), (0, -15.4), (8, -17.8), (8, -14.4), (0, -12.2), (-6.4, -14)), HIDE, 1.6, lo + .12)
        return B((.6, -15))[0]
    def leg(q, side, lo):
        c, s = math.cos(q[2]), math.sin(q[2]); x, y = G(q[:2]); a = (x + .6 * c + 13 * s, y + .6 * s - 13 * c); h = R(.06, side); m1 = (a[0] * .70 + h[0] * .30 + .3 * side + fx * .2, a[1] * .70 + h[1] * .30); m2 = (a[0] * .34 + h[0] * .66 + fx * .3, a[1] * .34 + h[1] * .66); f.limb([a, m1, m2, h], [w * bw for w in (3.4, 2.2, 2.9, 4.8)], DARK, lo, n=44)
    if .05 < p['apron'] <= .5:
        g = lambda *L: [(ox + 13 + u, min(GROUND + .5, GROUND + v)) + tuple(z) for u, v, *z in L]; m = f.form(g((-21, .5, 1), (-19, -5), (-12, -9), (-6, -17), (2, -20), (9, -17), (15, -10), (23, -6), (27, .5, 1), (16, -2), (4, -1), (-8, -2.4)), LINEN, 6, .04, .06, 2); [f.stroke(g(*L), LINEN[1], .8, m) for L in (((-10, -9), (-13, -3)), ((-2, -17), (-4, -6)), ((6, -16), (9, -6)), ((13, -9), (18, -4)))]; f.stroke(g((-16, -5), (0, -8.6), (20, -5)), HIDE[1], 1.4, m)
    if p['bw'] > .12: leg(p['b2'], 3, -.16)
    boot(p['b2'], -.16)
    if p['bw'] > .12: leg(p['b1'], -3, .02)
    boot(p['b1'], .04)
    def arm(s0, e, h, lo, side):                                   # long, boneless, and a glove that was somebody else's
        a, b, c = s0, G(e), G(h); f.limb([a, ((a[0] + b[0]) / 2 + side * 1.6, (a[1] + b[1]) / 2), b, ((b[0] + c[0]) / 2 + side * .6, (b[1] + c[1]) / 2 + .6), c], [w * max(.5, bw) for w in (5., 3.4, 2.2, 2.2, 1.8)], DARK, lo, n=50)
    def glove(e, h, lo, fist=1):
        b, c = G(e), G(h); g = math.atan2(c[1] - b[1], c[0] - b[0]) if not p['loose'] else 1.3; V = lambda *L: [(c[0] + u * math.cos(g) - v * math.sin(g), min(GROUND + .5, c[1] + u * math.sin(g) + v * math.cos(g))) + tuple(z) for u, v, *z in L]
        f.form(V((-9, -6.4, 1), (-4, -3.8), (0, -5), (5, -4.6), (7.4, -1), (6.4, 3.4), (2, 5.2), (-3, 4), (-9, 5.8, 1), (-7.6, 0)), HIDE, 3, lo + .04); f.stroke(V((-4.6, -3.6), (-3.8, 0), (-4.6, 3.8)), HIDE[1], .7); [f.stroke(V((2.4, v), (6.6, v + .2)), HIDE[0], .5) for v in (-1.8, .6, 2.8)]
    # the far arm with the little hammer, that is small but red-hot
    def hammer():
        c, a = (G(p['hf']), p['ham']) if not p['stow'] else (R(.42, -4), 1.5 + .03 * fx); V = lambda *L: [(c[0] + u * math.cos(a) - v * math.sin(a), min(GROUND + .5, c[1] + u * math.sin(a) + v * math.cos(a))) + tuple(z) for u, v, *z in L]; f.limb(V((-7, 0), (17, 0)), (1.3, 1.3), HIDE, .1, n=20); m = f.form(V((13.4, -6.6, 1), (20, -6.6, 1), (20.6, 0), (20, 6, 1), (13.4, 6, 1), (13, 0)), STEEL, 2, .1); q = V((16.8, 0))[0]; p['tip'] = q; k = p['hot']
        if k > .05: e_ = V((16.8, -6))[0]; f.glow(np.where(m & np.roll(m, 1, 0) & np.roll(m, 1, 1), k * (1.02 - np.hypot(X - e_[0], Y - e_[1]) / 21), 0), FIRE); f.glow(np.where(grow(grow(m)) & ~f.solid & CHECK, .3 * k, 0), FIRE); f.glow(tongue(e_[0], e_[1] - .6, 5 * k, 1.7, 1.2 * math.sin(tau * t), t * 3) * .7 * (~f.solid), FIRE)
    if bw > .12 and not p['loose']: arm(R(.80, 7 * bw), p['ef'], p['hf'], -.10, -1)
    if not p['stow']: hammer()
    if not p['quill']: glove(p['ef'], p['hf'], -.06)
    # the body: thin at the bottom, as shadows are at that hour
    if bw > .12:
        for u, v, L, w, k in ((.92, -7, 15, 3., 0), (.72, -8, 18, 3.2, 1), (.50, -5.6, 14, 2.6, 2), (.26, -4.4, 11, 2.2, 1)): a = R(u, v * bw); f.limb([a, (a[0] + L * .5 + fx * .5, a[1] + 2 + fy * .4 + k), (a[0] + L + fx, a[1] + 3 + fy + 2 * math.sin(tau * t + k * 1.7))], (w * 1.3, w * .8, .4), DARK, -.12, n=22)      # where he is fraying
        W = ((0., 4.2, 4.4), (.18, 4.8, 5.), (.38, 4.8, 5.2), (.60, 6.8, 7.), (.80, 8.6, 8.8), (.93, 6.4, 7.), (1.02, 3.2, 3.4)); f.form([R(u, a * bw) for u, a, _ in W] + [R(u, -b * bw) for u, _, b in W[::-1]], DARK, 6, .04, .05)
        arm_ = lambda: arm(R(.80, -6.4 * bw), p['en'], p['hn'], .06, 1)
    # the apron, made for somebody half as tall
    if p['apron'] > .5:
        m = f.form([R(.90, 6), R(.90, -1.6), R(.62, -5.4), R(.44, -5.8), R(.20, -7.4), R(-.36, -8.6) + (1,), R(-.42, 0), R(-.34, 9.4) + (1,), R(.10, 8.6), R(.44, 6.6), R(.62, 8)], LINEN, 6, .06, .06, 2); f.stroke([R(.48, 7), R(.45, 1), R(.47, -6)], HIDE[1], 1.6); f.stroke([R(.50, 7), R(.47, 1), R(.49, -6)], HIDE[3], .5)
        for a, b, c in (((.36, 4), (.04, 5.4), (-.3, 6)), ((.36, -2.6), (.04, -3.4), (-.32, -4))): f.stroke([R(*a), R(*b), R(*c)], LINEN[1], .8, m)
        q = [R(.26, 4.4), R(.26, -2.6), R(-.02, -2.8), R(-.04, 4.8)]; f.stroke(q + [q[0]], LINEN[1], .6, m)
        for u, v, r in ((-.18, 5.6, 2.), (.70, 3.6, 1.5), (-.26, -5.4, 1.6)): c = R(u, v); d = np.hypot(X - c[0], Y - c[1]); f.flat((d < r) & m, DARK[0]); f.flat((np.abs(d - r - .5) < .5) & m & (Y < c[1]), HIDE[1])          # too close to the forge
        f.stroke([R(.90, 5.4), R(.99, 4)], LINEN[2], 1.1); f.stroke([R(.90, -1.6), R(1., -2.6)], LINEN[2], 1.1)
        for k, (u, v) in enumerate(((.63, 3.2), (.70, 1.2), (.62, -.4), (.565, 1.6))): c = R(u, v); f.flat((np.hypot(X - c[0], Y - c[1]) < (1.5 if k < 3 else 2.2)) & m, DARK[2])                                             # a hand he wiped there
    if p['stow']: hammer()
    # kerchief, head
    if hk > .12:
        nk = R(1., 0); hr = p['head'][2]; hx_, hy_ = p['head'][:2]; K = lambda *L: [(nk[0] + hx_ + ((u) * math.cos(hr) - (v) * math.sin(hr)) * hk, min(GROUND + .5, nk[1] + hy_ + (u * math.sin(hr) + v * math.cos(hr)) * hk)) + tuple(z) for u, v, *z in L]
        if bw > .3: f.form([R(.93, 7.6), R(1.05, 4.6), R(1.06, -4), R(.95, -8), R(.84, -4), R(.80, 2), R(.84, 6)], CLOTH, 3, .06); c = R(.92, -8); f.form([(c[0] - 1, c[1] - 1.6), (c[0] + 7 + fx * .5, c[1] - 3 + fy * .5, 1), (c[0] + 4 + fx * .3, c[1] + 1), (c[0] + 7 + fx * .6, c[1] + 6 + fy * .5, 1), (c[0] - 1, c[1] + 2.4)], CLOTH, 2, .0)
        for A, w in ((((8, -12), (15, -13 + fy * .3), (21 + fx * .5, -11 + fy * .6)), 3.2), (((7, -7), (14, -6 + fy * .3), (18 + fx * .6, -2 + fy * .7)), 2.8)): f.limb(K(*A), (w * hk, w * .7 * hk, .4), DARK, -.06, n=22)
        h = f.form(K((-9, -19), (0, -22), (8, -19), (11, -11), (8, -3), (1, 1.4), (-7, .6), (-12, -4), (-13.4, -11)), DARK, 7, .08)
        o = p['lid']; lx, ly = p['look']
        for u, w, k in ((-7.8, 3.2, 1), (1.4, 4.3, -1)):
            q = K((u + lx * .5, -11 + ly * .7))[0]; dx, dy = X - q[0], Y - q[1]; r = np.hypot(dx / (w * hk), dy / (4.8 * hk * max(.12, min(1.2, o)))); f.glow(np.where((r < 1) & h & (dy > -3.4 * hk * min(1, o) + k * p['brow'] * .55 * dx), 1.04 - .34 * r, 0), MOONY)
        g = p['grin']
        if g > .05:
            m = ring(K((-11, -4.6), (-6, -3.4), (0, -4), (5.6, -7), (3, -2.4 + 2 * g), (-3, .2 + 2.4 * g), (-9.4, -1.4 + 1.8 * g))) & h; f.flat(m, LINEN[4]); [f.stroke(K((u, -5), (u + .3, 2)), DARK[0], .45, m) for u in (-8, -5, -2, 1, 3.6)]; f.stroke(K((-10, -2.8 + .8 * g), (-3, -2 + 1. * g), (4, -4.4 + .6 * g)), DARK[0], .4, m)
        else: f.stroke(K((-8, -2.4), (-5, -3.6), (-1, -3), (2, -4)), LINEN[4], .8, h)
        if p['tongue'] > .1: k = p['tongue']; f.form(K((-9.6, -2.6), (-6, -2), (-6.2, .6 + 1.4 * k), (-8.6, 1.6 + 1.8 * k), (-10.6, .2 + 1. * k)), CLOTH, 2, .22)
    # the boy's cap
    cx_, cy_, cr = p['cap']
    if p['loose']: C = lambda *L: [(ox + cx_ + (u * math.cos(cr) - (v + 14) * math.sin(cr)), min(GROUND + .5, GROUND + cy_ + u * math.sin(cr) + (v + 14) * math.cos(cr))) + tuple(z) for u, v, *z in L]
    else: T = about((2, -16), cr, (cx_, cy_)); C = lambda *L: [(nk[0] + hx_ + u * math.cos(hr) - v * math.sin(hr), min(GROUND + .5, nk[1] + hy_ + (1 - hk) * 9 + u * math.sin(hr) + v * math.cos(hr))) + tuple(z) for u, v, *z in (T(q) for q in L)]
    f.form(C((-10, -15), (-10, -22), (-3, -27), (6, -26.4), (13, -21), (12.4, -14.6), (4, -16)), HIDE, 5, .06, .08); f.stroke(C((-1, -26.6), (0, -21), (-1, -16.4)), HIDE[1], .7); f.stroke(C((6, -26), (7.6, -20), (6.6, -16)), HIDE[1], .6); f.form(C((-7, -17), (-16, -15.4), (-20, -12.6, 1), (-12, -13), (-3, -14), (4, -15)), HIDE, 2, -.10); q = C((2, -26.6))[0]; f.orb(q[0], q[1], 1.7, 1.4, CLOTH, .2)
    if not p['loose'] and not p['quill']: f.limb(C((13, -17), (6, -19), (-1, -18.2)), (1.1, 1.1), CLOTH, .24, n=16); f.stroke(C((-1, -18.2), (-3.4, -17.8)), LINEN[3], .8)                                              # the pencil
    if bw > .12 and not p['loose']: arm_()
    hn = G(p['hn'])
    if p['note']:
        a, op = p['note']; V = lambda *L: [(hn[0] - 7 + u * math.cos(a) - v * math.sin(a), min(GROUND + .5, hn[1] - 6 + u * math.sin(a) + v * math.cos(a))) + tuple(z) for u, v, *z in L]; f.slab(V((-9.6, -10), (9.6, -10), (9.6, 5), (-9.6, 5)), CLOTH, .55, .2)
        for s, k in ((-1, .9), (1, .74)): f.slab(V((0, -8.8), (s * 8.6, -9.2), (s * 8.6, 3.6), (0, 4)), LINEN, k, .1)
        f.stroke(V((0, -9), (0, 4)), LINEN[1], .7); f.flat(np.abs(np.hypot(X - V((-4.6, -6))[0][0], Y - V((-4.6, -6))[0][1]) - 1.5) < .55, DARK[1])
        for L in (((-4.6, -4.4), (-4.6, -.6)), ((-7, -3.4), (-2.4, -2.6)), ((-4.6, -.6), (-6.6, 2.4)), ((-4.6, -.6), (-2.6, 2.4)), ((2, -6), (7, -6.4)), ((2, -3), (6, -3)), ((2, 0), (7, .4))): f.stroke(V(*L), DARK[1], .5)
    if p['quill']:
        q = G(p['hf']); f.limb([(q[0] + 9, q[1] + 1), (q[0] - 3, q[1] - 9)], (1.3, 1.3), CLOTH, .24, n=16); f.stroke([(q[0] + 9, q[1] + 1), (q[0] + 10.6, q[1] + 2.2)], LINEN[4], .9); glove(p['ef'], p['hf'], .02)
    glove(p['en'], p['hn'], .06)
    if p['peep'] > .05:                                            # and what is left at the bottom of the boots
        for q, s in ((p['b2'], -2.2), (p['b2'], 2.8)): x, y = G(q[:2]); f.glow(np.where(np.hypot((X - x - s) / 1.8, (Y - y + 18) / (2.5 * p['peep'])) < 1, .95, 0), MOONY)
    f.p = p; return f
def scrawl(f, x, y, z, k, hot, t):                                 # his notes: that is you, or it was meant to be
    L = [[(3 * math.cos(a), -9 + 3.2 * math.sin(a)) for a in np.arange(-.4, tau, .7)], [(0, -6), (.6, 1)], [(.6, 1), (-3.4, 8)], [(.6, 1), (5, 7.4)], [(-6, -.6), (0, -3), (5.4, -5)], [(5.4, -5), (9, -14)], [(3.6, -8), (8.4, -5.4)], [(-2, -11.6), (-4.6, -14)], [(.4, -12), (1, -15)], [(-1.2, -9.4), (-1.1, -8.8)], [(1.3, -9.4), (1.4, -8.8)]]; n = len(L) * k; g = np.zeros((X.shape))
    for j, q in enumerate(L):
        if j >= n: break
        m = min(1, n - j); q = [(x + u * z + .8 * math.sin(j * 3 + t * 9), y + v * z + .7 * math.cos(j * 2 + t * 9)) for u, v in q]; q = [tuple(curve(q, w * m)) for w in np.linspace(0, 1, max(3, len(q)))]; d = tube(q, (1.05, 1.05), 40)[3]; g = np.maximum(g, np.where(d < 1, .95, np.where(d < 2.4, .34, 0)))
    f.glow(g * hot * (~f.solid), MOONY)
def rib(t, k=1., x=0., y=0.): return tuple((u + x + k * a * math.sin(tau * (t - o)), v + y * o + .5 * k * math.cos(tau * (t - o))) for (u, v), a, o in zip(BASE['sp'], (.5, 1.1, 1.8, 2.4), (.05, .15, .28, .4)))       # he moves as a flag does: the wave goes up him
def idle(i):
    t, b, l, l2, l3 = sway(i); n = {9: .3, 10: .7, 11: 1., 12: 1., 13: 1., 14: 1., 15: .7, 16: .3}.get(i, 0.); h = {18: -.5, 19: -.9, 20: 1., 21: .7, 22: .2}.get(i, 0.)       # he looks it up in his notes… and tries it on the air
    return figure(t=t, sp=rib(t), head=(.5 * l3 + 1.2 * n, .4 * l2 + 1. * n, .04 * l3 - .10 * n), look=(-1. + 2.4 * n, .2 + 1.3 * n), lid={5: .5, 6: .1, 7: .6}.get(i, 1. - .2 * n), brow=.4 - .5 * n + .4 * abs(h), grin=.5 - .3 * n + .3 * (h > .5), tongue=.6 + .4 * n, ef=(-25 - 1.2 * l2, -50 - .8 * l), hf=(-31 - 1.4 * l3 - 4 * max(0, h), -66 - 1.4 * l2 + 8 * h), ham=-1.9 + .10 * l3 - .85 * h, hot=.9 + .08 * math.sin(tau * 3 * t) + .2 * (h > .5), en=(31 + 1.2 * l3, -55 - .6 * l - 1.6 * n), hn=(25 + 1. * l3 - 5 * n, -42 - .6 * l2 - 6 * n), note=(.1 + .05 * l3 - .12 * n, 1.), frill=(2.4 * l3, 2.4 * l2), cap=(0., 0., .02 * l3))
AT = steps(BASE, None, dict(sp=((3, -40), (12, -50), (13, -63), (4, -73)), hf=(-22, -76), ef=(-22, -56), ham=-1.6, head=(0, 0, -.06), brow=.9, grin=.3, frill=(-3, 2), hn=(29, -40), en=(35, -54)), dict(sp=((8, -35), (22, -43), (25, -55), (17, -67)), ef=(-6, -78), hf=(4, -95), ham=-1.0, head=(1, 1, -.10), brow=1.2, grin=.6, hot=1.05, frill=(-6, 0), hn=(39, -34), en=(43, -48)), dict(sp=((12, -29), (30, -35), (37, -46), (31, -59)), ef=(10, -82), hf=(30, -95), ham=-.35, head=(1, 1, -.16), grin=.9, hot=1.2, frill=(-8, -3), hn=(50, -27), en=(53, -42), b1=(9, 0, .14)),
    dict(sp=((-7, -52), (-28, -69), (-50, -78), (-66, -78)), ef=(-64, -100), hf=(-78, -106), ham=-2.2, head=(-2, 0, .04), brow=1.2, grin=1., tongue=1., frill=(16, 5), hn=(-22, -74), en=(-36, -84), note=(-.5, 1.), b1=(9, 0, -.05), cap=(3, -2, .10)), dict(sp=((-15, -46), (-42, -58), (-68, -53), (-88, -40)), ef=(-106, -36), hf=(-113, -17), ham=2.62, hot=.42, head=(-2, 2, -.10), grin=1.1, frill=(14, -7), hn=(-34, -76), en=(-52, -76), note=(-.9, 1.), b1=(9, 0, -.12), b2=(-7, 0, -.08), cap=(4, -5, .20)), dict(sp=((-14, -47), (-41, -60), (-67, -56), (-86, -43)), ef=(-104, -44), hf=(-112, -30), ham=2.95, hot=.8, frill=(4, 6), cap=(1, -2, .08), hn=(-35, -66), note=(-.4, 1.)),
    dict(sp=((-6, -48), (-18, -62), (-33, -73), (-47, -76)), ef=(-70, -62), hf=(-84, -56), ham=2.9, hot=1., head=(-1, 0, .10), grin=.6, brow=.4, tongue=.8, frill=(-10, 3), hn=(-4, -48), en=(0, -66), note=(.3, 1.), b1=(9, 0, 0.), b2=(-7, 0, 0.), cap=(0, 0, 0.)), dict(sp=((5, -43), (14, -54), (15, -68), (7, -79)), ef=(-20, -58), hf=(-28, -72), ham=-2.4, head=(0, 0, -.08), frill=(9, -4), hn=(30, -46), en=(35, -60), note=(-.05, 1.), grin=.5), dict(sp=((0, -44), (4, -56), (2, -69), (-7, -78)), ef=(-26, -50), hf=(-32, -64), ham=-1.85, head=(0, 0, .02), hot=.92, frill=(-3, 2), hn=(24, -41), en=(30, -54), note=(.12, 1.), tongue=.6))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**{**AT[i], 't': i / 10}); was, had = f.lit.copy(), f.light.copy()
    if i == 4: sweep(f, CX - 22, GROUND - 62, 82, 5.9, 3.9, 13, .85, FIRE, .9)
    if i == 5: sweep(f, CX - 82, GROUND - 48, 56, 5.0, 2.75, 19, 1., FIRE, .95)
    b = f.solid; f.lit[b] = was[b]; f.light[b] = had[b]; x, y = CX - 132, GROUND - 11
    if i == 5: f.glow(blast(x, y, 26, 1.12, 5, .85) * (~f.solid) * (Y < GROUND), FIRE); sparks(f, [(x + (27 + 6 * (j % 3)) * math.cos(j * .42 + 3.1), y + (25 + 6 * (j % 3)) * math.sin(j * .42 + 3.1), 1.6 if j % 2 else 1.) for j in range(8)]); dust(f, x + 6, GROUND - 1, 7, 24, .9, 3)
    if i == 6: f.glow(blast(x, y, 17, .65, 9, .8) * (~f.solid) * (Y < GROUND), FIRE); sparks(f, [(x + (36 + 5 * (j % 3)) * math.cos(j * .42 + 3.1), y + (33 + 5 * (j % 3)) * math.sin(j * .42 + 3.1), .9) for j in range(8)]); dust(f, x + 6, GROUND - 2, 7, 31, .65, 3)
    return f
CT = steps(BASE, None, dict(sp=rib(.1, 1., -1, 1), quill=1, stow=1, ef=(-22, -58), hf=(-12, -74), hn=(14, -48), en=(27, -57), note=(0., 1.), look=(.6, 1.2), tongue=.7, brow=.1, grin=.3, head=(0, 1, -.06)), dict(sp=((2, -43), (8, -54), (9, -67), (1, -77)), ef=(-24, -50), hf=(-27, -53), hn=(-5, -46), en=(21, -47), note=(-.08, 1.), look=(-.8, 1.7), lid=.72, tongue=1., head=(0, 2, -.14), frill=(3, -2)), dict(hf=(-23, -57), look=(-1.2, 1.7), frill=(-2, 1), head=(0, 2, -.10)), dict(hf=(-26, -51), look=(-.5, 1.8), frill=(3, 3), head=(0, 1, -.15)), dict(hf=(-22, -56), look=(-1.2, 1.7), frill=(-3, -1), head=(0, 2, -.10)), dict(sp=((1, -45), (5, -58), (3, -72), (-5, -82)), hf=(-25, -62), ef=(-25, -52), look=(-1.4, -.8), lid=1.15, grin=1., brow=-.5, head=(-1, -1, .10), frill=(5, 5)), dict(hf=(-27, -66), ef=(-27, -54), frill=(7, 6), grin=1.1), dict(frill=(4, 5), head=(-1, -1, .06), lid=.9),
    dict(sp=((1, -44), (6, -55), (4, -68), (-4, -77)), hf=(-14, -72), ef=(-22, -56), hn=(13, -46), en=(26, -55), note=(.04, 1.), look=(-.6, .6), lid=1., brow=.3, grin=.6, tongue=.7, head=(0, 1, -.02), frill=(-2, 0)), dict(sp=rib(-.06), quill=0, stow=0, hf=(-28, -62), ef=(-24, -49), ham=-1.8, hot=.9, hn=(23, -41), en=(30, -54), note=(.1, 1.), look=(-1, .2), grin=.5, brow=.4), None)
def cast(i):
    if i in (0, 11): return idle(0)
    k = {3: .25, 4: .55, 5: .85, 6: 1., 7: 1., 8: .7, 9: .3}.get(i, 0.)
    f = figure(**{**CT[i], 't': i / 12}); out = ~f.solid
    if k:                                                          # what he writes down gets up, as he did
        f.glow(np.maximum.reduce([tongue(CX + u, GROUND + .5, h * k, 8.5, 6 * math.sin(j * 2 + i), (i * .19 + j * .3) % 1, 1.5) for j, (u, h) in enumerate(((-30, 30), (-20, 58), (-8, 92), (6, 112), (20, 98), (32, 66), (42, 34)))]) * (.38 + .22 * k) * out * (Y < GROUND), MOONY)
        scrawl(f, CX - 52, GROUND - 84 + (0 if i < 6 else 1.6 * (i % 2)), 1.7, min(1., k * 1.12) if i < 8 else 1., 1. if i < 8 else .8 if i == 8 else .42, i / 12)
        if i in (6, 7, 8): scrawl(f, CX + 50, GROUND - 70 - (i % 2), 1.15, 1., .8 if i < 8 else .5, i / 12 + .3)
        sparks(f, [(CX - 4 + (40 + 7 * (j % 3)) * math.cos(j * 1.9 + i * .5), GROUND - 12 - (j * 29 + i * 8) % 96, 1.4 if j % 2 else 1.) for j in range(9)], MOONY)
    return f
HT = steps(BASE, dict(x=5, sp=((7, -42), (21, -52), (29, -64), (27, -77)), head=(3, -1, .34), cap=(4, -11, .5), lid=1.2, brow=-1.2, grin=0., tongue=0., ef=(-8, -72), hf=(-22, -84), ham=-1.4, en=(47, -58), hn=(46, -44), note=(.7, 1.), frill=(-12, 4), b2=(-7, -4, -.2)), dict(x=8, sp=((9, -41), (26, -50), (36, -62), (36, -76)), head=(4, 0, .46), cap=(8, -18, .8), hf=(-18, -92), ef=(0, -78), ham=-1.0, hn=(56, -48), en=(56, -62), note=(1., 1.), frill=(-16, 2), b2=(-6, -7, -.3)), dict(x=7, sp=((3, -43), (6, -55), (2, -68), (-8, -76)), head=(-1, 1, -.08), cap=(1, -5, .1), lid=.9, brow=-.4, hf=(-32, -60), ef=(-24, -50), ham=-2.2, hn=(28, -36), en=(33, -52), note=(-.1, 1.), frill=(11, -5), b2=(-7, 0, 0.)), dict(x=5, sp=((1, -43), (9, -54), (10, -67), (3, -77)), head=(1, 0, .06), cap=(0, 0, 0.), brow=.9, grin=.3, hf=(-29, -68), ham=-1.75, hn=(26, -43), en=(32, -55), note=(.15, 1.), frill=(-5, 3)), dict(x=2, sp=((0, -44), (4, -56), (2, -69), (-7, -78)), head=(0, 0, 0.), brow=.8, tongue=.4, hf=(-32, -65), ham=-1.95, frill=(3, -2), note=(.08, 1.)), dict(x=1, sp=rib(-.08), brow=.5, grin=.45, tongue=.6, hf=(-31, -66), ham=-1.9, hn=(25, -42), en=(31, -55), frill=(-1, 1)), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 7})
def low(k, x=0.): return tuple((1 + (u - 1) * (.35 + .65 * k) + x * j / 3, -15 + (v + 15) * k) for j, (u, v) in enumerate(BASE['sp']))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=7, sp=low(.97, -3), head=(-1, 1, -.10), cap=(1, -4, .1), lid=1., brow=-.6, grin=0., tongue=0., hf=(-31, -56), ef=(-24, -48), ham=-2.3, hn=(28, -36), en=(33, -51), note=(0., 1.), frill=(9, -5), b2=(-7, 0, 0.)), dict(x=7, sp=low(.84, 3), head=(0, 1, -.16), cap=(0, 0, 0.), lid=1.2, brow=-1.2, look=(-.2, 1.8), bw=.9, hk=.94, hf=(-31, -44), ef=(-25, -40), ham=-2.6, hot=.75, hn=(27, -33), en=(32, -46), frill=(4, 3)), dict(sp=low(.64, -2), bw=.76, hk=.84, head=(0, 1, .10), look=(-1.2, -1.2), hf=(-34, -36), ef=(-23, -36), ham=-2.9, hot=.6, hn=(33, -30), en=(28, -36), frill=(7, 5), grin=0.), dict(sp=low(.44, 3), bw=.60, hk=.70, head=(0, 1, -.08), hf=(-37, -24), ef=(-21, -26), ham=2.9, hot=.45, hn=(37, -20), en=(25, -26), look=(-.8, .6), frill=(-3, 4)), dict(sp=low(.27, -2), bw=.42, hk=.52, loose=1, cap=(-2, -34, .1), hf=(-39, -9), hn=(41, -9), ham=3.0, hot=.3, note=(.5, 1.), apron=.9, lid=1.2),
    dict(sp=low(.12), bw=.22, hk=.30, cap=(-9, -30, -.35), hf=(-38, -4.6), hn=(42, -4.6), ham=3.1, hot=.15, note=(1.1, 1.), apron=.3, frill=(0, 0)), dict(sp=low(.04), bw=0., hk=0., cap=(-20, -16, -.8), hot=.05, peep=1., note=(1.35, 1.)), dict(cap=(-28, .6, -.10), hot=0., peep=1.1), dict(peep=.35), dict(peep=1.))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 17})
    if i in (4, 5, 6, 7, 8): k = {4: .5, 5: .75, 6: 1., 7: .9, 8: .5}[i]; f.smoke([(CX + 8 + (4 + 1.4 * j) * math.sin(j * 1.1 + i * .8), GROUND - 20 - 6 * j - 5 * (i - 4), (8.4 - .7 * j) * k, 1.05) for j in range(9)], DARK[1:], seed=i)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'shade', FIRE, DARK
