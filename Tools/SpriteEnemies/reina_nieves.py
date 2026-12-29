"""La Emperatriz del Invierno: she does not live in the palace, she wears it. The sun has been inside her sceptre since January; he has asked twice to go home."""
import kit; CANVAS = (392, 232, 226, 206); kit.canvas(*CANVAS)
from kit import *
NIGHT = ramp('0b0926', '17164a', '29327e', '4761b0', '8cace6'); ROSE = ramp('2c0a34', '6e2064', 'b84a92', 'ee8cba', 'ffd4e4'); SNOW = ramp('4c5488', '93a6cc', 'd4e2f0', 'ffffff'); SKIN = ramp('3a3468', '8582ba', 'bcc2e4', 'e8ecfa', 'ffffff'); GOLD = ramp('4e2214', 'a8641c', 'eeb034', 'ffe680'); ICE = ramp('1b447e', '3e90c8', '8ad6f0', 'dcfaff')
SUN = ramp('5a1c10', 'c05a18', 'ffa62c', 'ffe270', 'fffce0'); AURORA = ramp('0c3a4c', '168a7c', '48dc9c', 'b0ffc8', 'ffffff'); DUSK = ramp('2c1458', '6a2a90', 'c450b4', 'ff9ccc', 'ffe8f0')
PALETTE = NIGHT + ROSE + SNOW + SKIN + GOLD + ICE
#  tilt, piv: the whole bell of the palace leaning on one edge of its hem; lean: only what is above the waist; head: moved and turned; lids: how open her eyes are; lips: how open her mouth is
#  e1, h1: elbow and hand of the sceptre, sa: how it leans (0 upright, negative to the left), gr: from her hand to the globe; e2, h2: the other arm, lor: the lorgnette in it (its turn); sun: how bright he is, sunp: where he is in the globe, face: 0 sad, 1 frightened, 2 asleep, 3 glad
#  lit: the windows; tow: how far the towers come out; wall: the ramparts; veil: the aurora she wears; sky: the one she lets go; socks: what is under a palace; melt; crack: the globe; free: the sun, out
BASE = dict(x=0., y=0., tilt=0., piv=0., sq=1., lean=0., head=(0., 0., 0.), lids=.62, brow=0., lips=0., e1=(-41., -70.), h1=(-60., -80.), sa=0., gr=36., e2=(37., -66.), h2=(47., -66.), lor=2.5, sun=1., sunp=(0., 0.), face=0, lit=.75, tow=0., wall=(), veil=1., vw=0., sky=0., socks=0., melt=0., crack=0., free=None, t=0., puff=0., cur=0., drop=None, crown=(0., 0., 0.), spikes=(), flakes=(), glare=0.)
PROF = ((0., 58.), (-23., 48.), (-24., 41.), (-42., 32.), (-43., 25.), (-60., 14.))                                              # the bell: three floors, each one a flounce
KY = .13
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); ct, st, pv, ml, t = math.cos(p['tilt']), math.sin(p['tilt']), p['piv'], p['melt'], p['t']; sy, sx = p['sq'] * (1 - .84 * ml), 1 + .42 * ml + (1 - p['sq']) * .5
    def at(q):
        h = max(0., (-q[1] - 56) / 88.); x = (q[0] + p['lean'] * h ** 1.3) * (sx if q[1] > -54 else 1 + (1 - p['sq']) * .5) - pv; y = max(q[1], -56.) * sy + min(0, q[1] + 56) * p['sq'] * (1 - .16 * ml)
        if ml: x += ml * 5 * math.sin(q[1] * .16 + 1) * min(1, -q[1] / 40.); y += ml * 5 * math.sin(q[0] * .22 + 2) * min(1., -q[1] / 30.)
        return (CX + p['x'] + pv + x * ct - y * st, min(GROUND + .5, GROUND - p['y'] + x * st + y * ct)) + tuple(q[2:])
    P = lambda *L: [at(q) for q in L]; dx, dy = X - CX - p['x'] - pv, Y - GROUND + p['y']; LX_, LY_ = (dx * ct + dy * st + pv) / sx, (-dx * st + dy * ct) / sy
    # ---- the surface of the bell, unrolled: A the turn round it, V the height, R how wide it is there
    vs, rs = [q[0] for q in PROF][::-1], [q[1] for q in PROF][::-1]; wide = lambda v: np.interp(v, vs, rs); V = LY_
    for _ in range(3): R = wide(V); A = np.arcsin(np.clip(LX_ / R, -1, 1)); V = LY_ + R * KY * (1 - np.cos(A))
    rim = lambda v, r, a: at((r * math.sin(a), v - r * KY * (1 - math.cos(a)))); arc = [-math.pi / 2 + math.pi * k / 16 for k in range(17)]
    glowing = np.zeros((H, W)); hot = max(0., p['lit'])
    def window(a, v, w, h, on=1., bars=1, frame=SNOW[2], m=None):   # arched, with its frame, and somebody at home
        u = (A - a) * R; g = lambda e: ((np.abs(u) < w + e) & (V < v + e) & (V > v - h) | (u * u + (V - v + h) ** 2 < (w + e) ** 2)) & (np.cos(A) > .12) & m; f.flat(g(1.3), frame); f.flat(g(1.3) & ~g(.2) & (u > 0), SNOW[1]); f.flat(g(.2), NIGHT[0]); np.maximum(glowing, np.where(g(.2), np.clip((.92 - .05 * np.abs(u) - .028 * (v - V)) * hot * on, 0, 1), 0), out=glowing)
        if bars: b = g(.2) & ((np.abs(u) < .5) | (np.abs(V - v + h * .55) < .5)); glowing[b] = 0; f.flat(b, NIGHT[1])
    def floor(k, lo, N):
        (v0, r0), (v1, r1) = PROF[k], PROF[k + 1]; m = poly([rim(v0, r0, a) for a in arc] + [rim(v1, r1, a) for a in arc[::-1]]); s, c = np.sin(A), np.cos(A)
        f.part(m, NIGHT, .16 + .56 * np.clip(-.42 * s + .74 * c, 0, 1) + lo + .085 * np.sin(A * N + .6) * np.clip((V - v1) / max(1, v0 - v1) + .25, 0, 1) - .10 * np.clip(1 - (V - v1) / 6, 0, 1), .45); return m, v0, v1, r0, r1
    def ermine(v, r, w, drops=0., n=13, lo=0.):                     # the cornice is fur, and the fur is snow
        L = [rim(v, r + .5, a) for a in arc]
        f.limb(L, (w * .8, w, w * 1.06, w, w * .8), SNOW, .06 + lo, lambda q, d: .24 * (noise(X * .55 + v, Y * .55, 6) - .5) - .10 * (np.sin(q * 60) > .55), n=60)
        for j in range(n if drops else 0):
            a = -1.36 + 2.72 * (j + .5) / n; z = rim(v, r + .4, a); h = drops * (.55 + .45 * math.sin(j * 2.7 + v)) * (1 + 1.4 * ml); q = (st * -h * -1, ct * h); z = (z[0], z[1] + w * .7); f.slab([(z[0] - 1.6, z[1]), (z[0] + 1.6, z[1]), (z[0] - q[0], z[1] + q[1])], ICE, .86 - .16 * (j % 2), line=NIGHT[0])
        for j in range(1, n): a = -1.3 + 2.6 * j / n; z = rim(v, r + .5, a); f.flat((np.abs(X - z[0]) < .9) & (np.abs(Y - z[1] - .4) < 1.5) & f.solid, NIGHT[1])
    def onion(c, r, h, a, ra, rb, lo=0., tw=.0, fin=1., n=5.2):     # a dome with its swirl and its gold
        a += p['tilt']; co, si = math.cos(a), math.sin(a); D = lambda *L: [(c[0] + u * co - v * si, c[1] + u * si + v * co) + tuple(z) for u, v, *z in L]; u, v = (X - c[0]) * co + (Y - c[1]) * si, -(X - c[0]) * si + (Y - c[1]) * co
        m = f.form(D((-r * .62, 1), (-r * .98, -h * .20), (-r * .93, -h * .44), (-r * .46, -h * .68), (-r * .10, -h * .88), (0, -h, 1), (r * .10, -h * .88), (r * .46, -h * .68), (r * .93, -h * .44), (r * .98, -h * .20), (r * .62, 1)), ra, r * .8, .02 + lo)
        w = np.maximum(1.5, r * np.interp(v, [-h, -h * .88, -h * .68, -h * .44, -h * .2, 1], [.05, .12, .46, .93, .98, .62])); g = np.arcsin(np.clip(u / w, -1, 1)); z = (g * 2 / math.pi * n * .5 + v / h * 2.6 + tw) % 1; s = m & (z < .42); light = relief(m, r * .8) + .06 + lo; f.ink(s, rb, np.where(s, light, 0), .4); e = m & (np.abs(z - .44) < .055); f.flat(e, ra[0])
        f.flat(m & (np.hypot((u + r * .46) / (r * .2), (v + h * .42) / (h * .13)) < 1), rb[-1]); q = D((0, -h - 1.4))[0]
        if fin: f.stroke([D((0, -h + 2))[0], D((0, -h - 5 * fin))[0]], GOLD[2], .8, np.ones((H, W), bool)); f.orb(q[0], q[1], 1.7 * fin, 1.7 * fin, GOLD, .16)
        return D
    def tower(x, v0, v1, r, lo, k):                                 # they flank her like the hoops of other ladies
        v1 -= 24 * p['tow']; m = f.form(P((x - r, v0), (x - r * .92, v1, 1), (x + r * .92, v1, 1), (x + r, v0), (x, v0 + 2)), NIGHT, r, lo + .10); n = 1 + round(2 * p['tow'])
        for j in range(n):
            z = at((x - .6, v1 + 13 + j * 12)); g = (np.abs(X - z[0]) < 1.9) & (np.abs(Y - z[1]) < 3.) | (np.hypot(X - z[0], Y - z[1] + 3) < 1.9); f.flat(grow(g) & m, SNOW[1]); f.flat(g & m, NIGHT[0]); np.maximum(glowing, np.where(g & m, .72 * hot, 0), out=glowing)
        f.limb(P((x - r - 1, v1 + .6), (x, v1 + 2.4), (x + r + 1, v1 + .6)), (2., 2.4, 2.), SNOW, .06 + lo, n=16); onion(at((x, v1)), r * 1.32, r * 2.9, ml * (.9 if x > 0 else -.9), ROSE, SNOW, lo, k + p['cur'] * .2)
    # ---- what nobody has ever seen: under the palace she is cold
    if p['socks'] > .02:
        f.flat(poly([rim(1, 55, a) for a in arc] + [at((x_, -30)) for x_ in (40, -40)]), NIGHT[0])
        for x_, s_ in ((-9, 0), (10, 1.6)):
            a, b = at((x_ * 1.2, -26)), (at((x_, 0))[0] + 3 * p['socks'] * (1 if s_ else -1), min(GROUND - 3, at((x_, -4))[1] + 21 * p['socks'])); m, q, d = f.limb([a, ((a[0] + b[0]) / 2 + 1, (a[1] + b[1]) / 2), b], (5.6, 5., 4.), SNOW, .02, n=30); w = m & (((q * 26 + s_) % 5) < 2.4); f.ink(w, ROSE, .55, .3)
            f.form([(b[0] - 10, b[1] + 3, 1), (b[0] - 9, b[1] - 1.6), (b[0] - 3, b[1] - 4), (b[0] + 3.6, b[1] - 2), (b[0] + 3.4, b[1] + 3, 1)], ROSE, 3, .10); f.stroke([(b[0] - 11, b[1] - 1.8), (b[0] - 7, b[1] - 1.)], SNOW[2], 1.2, np.ones((H, W), bool))
    # ---- the bell
    tower(-43, -20, -49, 7., -.02, .1); tower(46, -20, -42, 7., -.10, .5)
    m, v0, v1, r0, r1 = floor(4, -.02, 9.)
    m, v0, v1, r0, r1 = floor(2, .0, 13.); [window(a, -27.4, 2.5, 6.4, .8 + .2 * (j % 2), 1, SNOW[2], m) for j, a in enumerate((-1.12, -.66, -.2, .26, .72, 1.16))]; ermine(-43, 25, 3.2, 5., 9)
    m, v0, v1, r0, r1 = floor(0, .02, 17.)
    swag = m & (np.abs(V - (-20.4 + 4.6 * np.abs(np.sin(A * 2.5 + .3)) ** .7)) < 1.1); f.flat(swag, ROSE[3]); f.flat(np.roll(swag, 1, 0) & m & ~swag, ROSE[1])
    for a in (-1.38, -.98, .60, 1.02, 1.40): window(a, -4.4, 2.9, 7.4, .9, 1, SNOW[2], m)
    u = (A + .2) * R; g = lambda e: ((np.abs(u) < 6.4 + e) & (V > -10 - e * .2) | (u * u + (V + 10) ** 2 < (6.4 + e) ** 2)) & m; f.flat(g(2.6), SNOW[2]); f.flat(g(2.6) & ~g(1.6) & (u > 0), SNOW[1]); f.flat(g(.9), GOLD[1]); f.flat(g(0.), NIGHT[0]); np.maximum(glowing, np.where(g(0.), np.clip((1. - .055 * np.abs(u) - .03 * (-2 - V)) * hot, 0, 1), 0), out=glowing); b = g(0.) & ((np.abs(u) < .5) | (np.abs(np.abs(u) - 3.4) < .45) | (np.abs(V + 8) < .5)); glowing[b] = 0; f.flat(b, NIGHT[1])
    ermine(-24, 41, 3.6, 6.4, 13); ermine(-1.6, 57, 4.2, 0., 17)
    f.glow(glowing, SUN if p['sky'] < .3 else AURORA)
    # ---- her court: they were told not to move
    if ml < .5:
        def courtier(x, y, k, lo):
            C = lambda *L: P(*[(x + u * k, y + v) + tuple(z) for u, v, *z in L]); f.form(C((-3.4, .6, 1), (-2.4, -7), (-3, -11), (.4, -12.4), (2.6, -10), (2.4, -6), (4.4, .6, 1)), ICE, 3, .02 + lo); return C
        C = courtier(-31, -.6, 1, .06); f.limb(C((1.4, -10.6), (5.4, -8.6), (7.6, -11)), (1.5, 1.3, 1.), ICE, .1, n=14); f.limb(C((-1.6, -10.6), (-6.4, -8.4), (-8, -4.6)), (1.5, 1.3, .9), ICE, .1, n=14); z = C((-4.4, -14))[0]; f.orb(z[0], z[1], 2.9, 2.9, ICE, .16); f.form(C((-6, -15), (-3.4, -18.4), (.4, -16.4), (.6, -13), (-2.4, -14.6)), SNOW, 2, .1)    # he was bowing
        C = courtier(33, -1.4, 1, -.04); f.limb(C((-1.6, -10.6), (-5.6, -13), (-5., -18)), (1.5, 1.3, .9), ICE, .06, n=14); f.limb(C((1.6, -10.6), (5.6, -13), (6., -17.4)), (1.5, 1.3, .9), ICE, .06, n=14); z = C((.6, -15))[0]; f.orb(z[0], z[1], 2.9, 2.9, ICE, .08); f.flat(np.hypot(X - z[0] + .6, Y - z[1] - .8) < 1., NIGHT[1]); f.form(C((-1.6, -17), (.6, -23.4, 1), (2.8, -17)), NIGHT, 2, .1)      # and he had just asked for a rise
    # ---- arms
    def sleeve(s, e, h, lo, sd):
        a, b, c = at(s), at(e), at(h); f.limb([(a[0] * .45 + b[0] * .55, a[1] * .45 + b[1] * .55), b, ((b[0] + c[0]) / 2, (b[1] + c[1]) / 2 + .6), c], (4.8, 4.6, 3.7, 2.9), SNOW, lo - .02, lambda q, d: -.16 * (((q * 9) % 1) < .2) * (d < .9), n=36); g = math.atan2(b[1] - a[1], b[0] - a[0]) - math.pi / 2; q = ((a[0] * .56 + b[0] * .44), (a[1] * .56 + b[1] * .44)); co, si = math.cos(g), math.sin(g); L = math.hypot(b[0] - a[0], b[1] - a[1]) * .5 + 3
        Q = lambda *M: [(q[0] + u * co - v * si, q[1] + u * si + v * co) + tuple(z) for u, v, *z in M]; m = f.form(Q((-4, -L), (-9.6, -L * .4), (-10, L * .24), (-5, L * .8), (5, L * .8), (10, L * .24), (9.6, -L * .4), (4, -L)), NIGHT, 8, .06 + lo); u, v = (X - q[0]) * co + (Y - q[1]) * si, -(X - q[0]) * si + (Y - q[1]) * co; z = (np.arcsin(np.clip(u / 10.4, -1, 1)) * 1.15 + .3) % 1; s = m & (z < .36); f.ink(s, ROSE, np.where(s, relief(m, 8) + .08 + lo, 0), .4)
        f.limb(Q((-6, L * .82), (0, L * .82 + 1.6), (6, L * .82)), (2.2, 2.5, 2.2), SNOW, .1 + lo, n=14); return c
    def globe():
        h = at(p['h1']); a = p['sa'] + p['tilt'] * .0; n = (math.sin(a), -math.cos(a)); s = (-n[1], n[0]); z = lambda u, v=0.: (h[0] + n[0] * u + s[0] * v, h[1] + n[1] * u + s[1] * v); T = 111; g = p['gr']; foot = z(-(T - g)); foot = (foot[0], min(GROUND, foot[1])); c = z(g); m = f.limb([foot, z(0), z(g - 9)], (1.5, 1.7, 1.9), SNOW, .10, lambda q, d: -.34 * (((q * 21) % 1) < .3), n=60)[0]
        for k in (-T + g + 5, -8, 8, g - 15): q = z(k); f.orb(q[0], q[1], 2.9, 2.4, GOLD, .1, a)
        for v in (-1, 0, 1): f.limb([z(g - 13, v * 1.6), z(g - 9, v * 9), z(g + (1 if v else -8), v * 11.4)], (2., 1.8, .5), ICE, .10 + .06 * v, n=16)
        d = np.hypot(X - c[0], Y - c[1]); f.flat(d < 11.4, SNOW[1]); f.flat(d < 10.2, NIGHT[0]); f.flat((d < 10.2) & (d > 8.6) & ((X - c[0]) * .5 + (Y - c[1]) * .8 > 3), NIGHT[2])
        for v in (-1, 1): f.limb([z(g - 11, v * 5), z(g - 5, v * 10.6), z(g + 4, v * 11.6)], (1.9, 1.7, .5), ICE, .16 + .06 * v, n=16)
        if p['free'] is None or p['free'][2] < .1: sunny(c[0] + p['sunp'][0], c[1] + p['sunp'][1], 5.4, p['sun'], d < 9.6)
        q = z(g + 11.6); f.limb([z(g + 9.8, -5), z(g + 11.6), z(g + 9.8, 5)], (1.5, 1.9, 1.5), GOLD, .1, n=12); q2 = z(g + 19); f.form([z(g + 11.6, -2.2), z(g + 15, -1.2), z(g + 20.5) + (1,), z(g + 15, 1.2), z(g + 11.6, 2.2)], ICE, 2, .2)
        f.flat((np.hypot((X - c[0] + 5.2) / 1.6, (Y - c[1] + 5.6) / 2.4) < 1), SNOW[3])
        if p['crack']:
            for w in ((-.4, 9), (1.2, 8), (2.6, 9), (4.1, 8.6)): e = (c[0] + math.cos(w[0]) * w[1] * p['crack'], c[1] + math.sin(w[0]) * w[1] * p['crack']); f.stroke([c, ((c[0] + e[0]) / 2 + 1.6, (c[1] + e[1]) / 2 - 1), e], SNOW[3], .6)
        return h, z, c
    def sunny(x, y, r, on, cut, rays=1.):                           # the prisoner
        d = np.hypot(X - x, Y - y); a = np.arctan2(Y - y, X - x)
        if on < .25: f.flat((d < r * .86) & cut, NIGHT[1]); f.flat((d < r * .86) & (d > r * .55) & cut, NIGHT[2])
        else: e = r * (.94 + .46 * rays * np.clip(np.cos(a * 8 + tau * t * 1.) * 1.6 - .5, 0, 1)); f.glow(np.where((d < e) & cut, np.clip((1.22 - .62 * d / r) * min(1.1, on), 0, 1), 0), SUN); f.glow(np.where((d >= e) & (d < r * 2.2) & cut, .30 * on * (1.9 - d / r), 0), SUN) if on > .5 else None
        k = r / 5.4; fc = p['face']; ink = lambda m: (f.flat(m & cut, NIGHT[3] if on < .25 else SUN[0]))
        for sd in (-1, 1):
            ex, ey = x - .6 * k + sd * 2. * k, y - .4 * k
            if fc == 2 or on < .25: ink((np.abs(X - ex) < 1.2 * k) & (np.abs(Y - ey - .4) < .55 * k))
            elif fc == 3: ink((np.abs(np.hypot(X - ex, (Y - ey - 1 * k)) - 1.2 * k) < .5 * k) & (Y < ey + .8 * k))
            else: ink((np.abs(X - ex) < .75 * k) & (np.abs(Y - ey) < (1.1 if fc == 0 else 1.5) * k))
        if fc == 3: ink((np.abs(np.hypot(X - x + .6 * k, Y - y - 1. * k) - 1.6 * k) < .5 * k) & (Y > y + 1.4 * k))
        elif fc == 1: ink(np.hypot((X - x + .6 * k) / 1.1, (Y - y - 2.6 * k) / 1.3) < 1 * k)
        elif fc == 0: ink((np.abs(np.hypot(X - x + .6 * k, Y - y - 3.6 * k) - 1.4 * k) < .5 * k) & (Y < y + 3 * k))
    S1, S2 = (-19, -78), (21, -78); up = p['h2'][1] < -80
    def hold(): h, z, c = globe(); sleeve(S1, p['e1'], p['h1'], -.02, -1); [f.limb([z(1.6 - 2.1 * k, -3), z(1.2 - 2.1 * k, .4), z(.8 - 2.1 * k, 3.2)], (1.3, 1.5, 1.2), SNOW, .16 - .05 * k, n=10, line=SNOW[0]) for k in range(-1, 3)]; f.p_globe = c
    hold()
    def other():
        h = sleeve(S2, p['e2'], p['h2'], -.06, 1); L = p['lor']
        if L is None: f.form([(h[0] - 3.4, h[1] - 1.6), (h[0] - 1, h[1] - 3.4), (h[0] + 3, h[1] - 1.6), (h[0] + 5.4, h[1] + 3.4), (h[0] + 1, h[1] + 4.4), (h[0] - 3.4, h[1] + 2.4)], SNOW, 3, .12); [f.stroke([(h[0] - 1 + k * 1.8, h[1] + .6), (h[0] - .4 + k * 1.9, h[1] + 4)], SNOW[0], .45) for k in range(3)]
        else:                                                       # the look below zero comes through this
            c, s = math.cos(L), math.sin(L); Z = lambda *M: [(h[0] + u * c - v * s, h[1] + u * s + v * c) + tuple(z) for u, v, *z in M]; f.limb(Z((4, 2), (-12, -1)), (1.2, 1.), GOLD, .16, n=12)
            for u in (-15.6, -25.4): z = Z((u, -3))[0]; d = np.hypot(X - z[0], Y - z[1]); f.flat((d < 5.4) & (d > 3.9), GOLD[2]); f.flat((np.abs(d - 5.7) < .5) & f.solid, GOLD[0]); f.glow(np.where((d < 4.1), np.clip(.95 - .5 * p['glare'] * 0 - np.hypot(X - z[0] + .8, Y - z[1]) * .16, .25, 1), 0), FROST); f.flat(np.hypot(X - z[0] + .8, Y - z[1]) < 1.1, NIGHT[0])
            [f.limb(Z((-1.6 + 1.9 * k, -3), (-1.2 + 1.9 * k, .6), (-1 + 1.9 * k, 2.6)), (1.3, 1.5, 1.1), SNOW, .14, n=10, line=SNOW[0]) for k in range(4)]
    # ---- bodice, the heart at the middle of it, and the ermine
    m = f.form(P((-13.6, -55.6), (-14, -62), (-19, -70), (-20, -78), (-12, -84), (12, -84), (21, -78), (20, -70), (15, -62), (14.6, -55.6), (0, -51.6)), NIGHT, 11, .06); f.stroke(P((-9, -82), (-10, -70), (-7.6, -60)), NIGHT[1], .7, m); f.stroke(P((13, -82), (14, -70), (10.6, -60)), NIGHT[1], .7, m)
    f.form(P((-9.6, -79, 1), (6, -79, 1), (4.6, -66), (1, -50.6, 1), (-3, -50.6, 1), (-7.6, -66)), ROSE, 5, .06); [f.stroke(P((-7.4 + k * .9, -69 + 4.6 * k), (-1.4, -67.4 + 4.6 * k), (4.4 - k * .8, -69 + 4.6 * k)), SNOW[2], .6) for k in range(4)]
    if not up: other()
    for q0 in ((-22, -81.6), (-18, -78), (-12, -75), (-5, -73.4), (2, -73.4), (9, -74.6), (16, -77.4), (22.6, -81)): z = at((q0[0], q0[1])); f.orb(z[0], z[1], 6., 5., SNOW, .06, tex=.3, seed=int(q0[0]) + 40)
    f.limb(P((-24, -83.6), (-12, -79), (0, -77.4), (12, -78.6), (24, -83)), (3.4, 5.6, 5.6, 5.6, 3.4), SNOW, .10, lambda q, d: .26 * (noise(X * .5, Y * .5, 9) - .5), n=40)
    for x, y in ((-19, -79), (-12, -74.6), (-13, -81), (-5.6, -76), (8.6, -76), (4, -80.4), (15, -79.4), (13, -74.4), (20, -81)): z = at((x, y)); f.flat((np.abs(X - z[0]) < .9) & (np.abs(Y - z[1]) < 1.7) & f.solid, NIGHT[1])
    z = at((-1, -72.6)); u, v = (X - z[0]) / 9., (Y - z[1]) / 9.; h = (np.hypot(np.abs(u) - .27, v + .16) < .33) | ((np.abs(u) < .60 - .95 * (v + .06)) & (v > -.12) & (v < .58)); f.flat(grow(h), GOLD[1]); f.flat(h, ICE[1]); f.glow(np.where(h, np.clip((.55 + .45 * p['glare']) * (1.25 - np.hypot(u + .2, v + .2)), .15, 1), 0), FROST)
    # ---- the head: an empress has never had to hurry
    hx, hy, hr = p['head']; hd = about((1, -86), hr, (hx, hy)); K = lambda *L: P(*[hd(q) for q in L]); ra = hr + p['tilt']; lp = p['lips']
    for x, y, r in ((13, -101, 5.), (15.6, -94, 4.6), (14, -87.6, 3.8), (-13.6, -100, 3.4)): z = K((x, y))[0]; f.orb(z[0], z[1], r, r * .86, SNOW, -.04, ra); f.flat((np.abs(np.hypot((X - z[0]) / r, (Y - z[1]) / (r * .86)) - .5) < .10), SNOW[0])       # curls, one at a time, with tongs
    f.form(K((-8, -89), (-8.6, -82), (0, -78.6), (9, -82), (9.4, -90)), SKIN, 5, -.12)
    f.limb(K((-9.4, -82.6), (0, -79.4), (10, -82.4)), (1.8, 2.1, 1.8), ROSE, .10, n=20)
    m = f.form(K((-12.4, -102), (-6, -108), (5, -108), (12, -102), (13, -94), (11.4, -87), (5.4, -82.4 + lp), (-3, -81 + 1.6 * lp), (-9.4, -83.6 + 1.4 * lp), (-12.6, -89), (-12.8, -95)), SKIN, 9, .13)
    f.stroke(K((-9, -84.8 + lp), (-3, -83.2 + 1.5 * lp), (4, -84.6 + lp), (8.6, -88)), SKIN[1], .6, m); z = K((-8, -91))[0]; f.flat((np.hypot((X - z[0]) / 2.6, (Y - z[1]) / 1.9) < 1) & m, ROSE[4]); z = K((6, -91.4))[0]; f.flat((np.hypot((X - z[0]) / 3.2, (Y - z[1]) / 2.1) < 1) & m, ROSE[4])
    o = p['lids']; b = p['brow']
    for x, w, sl in ((-8., 3.1, .2), (2.6, 3.9, -.2)):
        z = K((x, -96.4))[0]; f.flat((np.hypot((X - z[0]) / (w + 1.3), (Y - z[1] + .7) / 4.2) < 1) & m, ROSE[2]); f.flat((np.hypot((X - z[0]) / (w + .3), (Y - z[1]) / 3.) < 1) & m, NIGHT[0]); f.eye(z[0], z[1] + .3, w, 2.8, FROST, o, sl * (.4 + b), NIGHT[0], look=(-1.2, .3), cut=m, k=1 + .3 * p['glare']); f.flat((np.abs(X - z[0] + 1.3) < .85) & (np.abs(Y - z[1] - .3) < 2.2 * o) & m, NIGHT[0])
        f.stroke(K((x - w - .6, -96.6 - .6 * (x > 0)), (x, -98.8 + 2.4 * (1 - min(1, o))), (x + w + .8, -96.8)), NIGHT[0], .8, m)      # her lids are heavier than yours
        s = 1 if x < 0 else -1; f.stroke(K((x - w - .4, -101.6 - 1.4 * b * s - (1.2 if x > 0 else 0)), (x, -103.4 - .4 * b), (x + w + .8, -101.6 + 1.4 * b * s)), NIGHT[1], .8, m)
    f.form(K((-4.6, -97), (-7.4, -92.4), (-8.4, -89.8, 1), (-5.8, -88.8), (-2.6, -89.8), (-2.4, -94)), SKIN, 3, .26, line=SKIN[1])
    if lp > .15: f.flat(ring(K((-7.6, -86.6), (-4.4, -87.8), (-.6, -86.6), (-1.4, -84.6 + 1.8 * lp), (-4.6, -84 + 2.2 * lp), (-7, -84.8 + 1.8 * lp))) & m, NIGHT[0])
    f.stroke(K((-7.4, -85.8 - .4 * lp), (-5.4, -86.9 - .4 * lp), (-4.2, -86.4 - .4 * lp), (-3, -86.9 - .4 * lp), (-.8, -85.6 - .3 * lp)), ROSE[1], .8, m); f.stroke(K((-6., -84.6 + 2. * lp), (-4., -84.2 + 2.2 * lp), (-2, -84.8 + 2. * lp)), ROSE[2], .7, m)
    z = K((2.6, -87.6))[0]; f.flat(np.hypot(X - z[0], Y - z[1]) < .9, NIGHT[0])                                                # the beauty spot: she had it brought
    for x, y in ((12.4, -88), (-12.6, -89)): z = K((x, y))[0]; f.slab([(z[0] - 1.4, z[1]), (z[0] + 1.4, z[1]), (z[0] + st * 6, z[1] + 8)], ICE, .8, .2); f.orb(z[0], z[1], 1.5, 1.5, GOLD, .1)
    # ---- the crown is the highest dome
    cr = p['crown']; ck = about((0, -108), cr[2], cr[:2]); C = lambda *L: K(*[ck(q) for q in L]); z = C((.6, -109))[0]; D = onion(z, 15.4, 31, hr + cr[2] + .7 * ml, NIGHT, ROSE, .08, .15 + p['cur'] * .1, 1.5, 6.4)
    f.limb(C((-13.6, -106.4), (0, -109.6), (14, -106)), (3., 3.7, 3.), SNOW, .10, lambda q, d: .2 * (noise(X * .6, Y * .6, 4) - .5), n=30)
    for k in range(5): z = C((-10.4 + k * 5.2, -107.6 - 1.4 * math.sin(math.pi * (k + .5) / 5)))[0]; f.orb(z[0], z[1], 1.8, 1.8, GOLD if k % 2 else ICE, .2)
    z = D((0, -37.6))[0]; w = p['vw']; f.form([(z[0], z[1] - 2), (z[0] + 6, z[1] - 3.4 + w), (z[0] + 13, z[1] - 1 - w, 1), (z[0] + 9.4, z[1] + 1.2 - w * .5, 1), (z[0] + 13, z[1] + 4 - w, 1), (z[0] + 6, z[1] + 3 + w), (z[0], z[1] + 3)], ROSE, 2, .14)
    if up: other()
    # ---- the ramparts, and what comes up out of the floor
    for x, h, k in p['wall']:
        if h < 1: continue
        W_ = lambda *L: [(CX + x + u, min(GROUND + .5, GROUND + v)) + tuple(z) for u, v, *z in L]; bl = np.where(((Y - GROUND) % 7 < 1) | ((X - CX - x + 4 * (((Y - GROUND) // 7) % 2)) % 9 < 1), -.20, 0); g = poly(W_((-11, .5), (-10, -h), (-10, -h - 5), (-6, -h - 5), (-6, -h), (-2.2, -h), (-2.2, -h - 5), (2.2, -h - 5), (2.2, -h), (6, -h), (6, -h - 5), (10, -h - 5), (10, -h), (11, .5))); f.part(g, ICE, np.clip(.70 - .30 * (X - CX - x) / 11 + bl - .10 * (k % 2), 0, 1), .3); f.flat(g & (Y < GROUND - h - 3.6), SNOW[3])
        for u in (-8, 0, 8): z = W_((u, -h - 5.4))[0]; f.orb(z[0], z[1], 3., 1.8, SNOW, .14)
        z = W_((0, -h * .5))[0]; g2 = (np.abs(X - z[0]) < 1.4) & (np.abs(Y - z[1]) < 5); f.flat(g2 & g, NIGHT[0]); f.glow(np.where(g2 & g, .7, 0), AURORA)
    for x, h, w, a in p['spikes']:
        if h < 2: continue
        b = (CX + x, GROUND + .5); e = (b[0] + math.sin(a) * h, b[1] - math.cos(a) * h); n = (math.cos(a) * w, math.sin(a) * w); md = (b[0] + (e[0] - b[0]) * .42, b[1] + (e[1] - b[1]) * .42); L = [(b[0] - n[0], GROUND + .5), (md[0] - n[0] * 1.12, md[1] - n[1]), e, (md[0] + n[0] * 1.12, md[1] + n[1]), (b[0] + n[0], GROUND + .5)]; side = (X - b[0]) * n[0] + (Y - b[1]) * n[1]; f.part(poly(L), ICE, np.where(side < -.12 * w * w, .92, np.where(side < .4 * w * w, .56, .24)) + .12 * (GROUND - Y) / max(20, h), .35); f.stroke([(b[0] - n[0] * .1, b[1]), e], ICE[3], .5)
    # ---- the veil: she took a piece of the northern lights and had it hemmed
    out = ~grow(f.solid); vk = p['veil']
    if vk > .02:
        top = C((3, -128))[0]; fx = CX + p['x']; hh = GROUND - top[1]; N_ = lambda q0, x_: (fx + x_ + (top[0] - fx - 3) * (1 - q0) ** 1.4, top[1] + hh * q0); s = np.linspace(0, 1, 30); wv = p['tilt'] * 60; a_ = curve([top, N_(.07, 25 + 3 * w), N_(.30, 47 + 5 * w - wv), N_(.65, 70 + 3 * w - wv * .6), N_(1., 74 + 5 * w)], s); b_ = curve([top, N_(.22, 12), N_(.45, 28 + w), N_(.72, 44), N_(1., 52 + 2 * w)], s); m = poly([tuple(q) for q in a_] + [tuple(q) for q in b_[::-1]]) & out
        q = np.clip((Y - top[1]) / max(1, GROUND - top[1]), 0, 1); xa, xb = np.interp(Y[:, 0], a_[:, 1], a_[:, 0])[:, None], np.interp(Y[:, 0], b_[:, 1], b_[:, 0])[:, None]; u = np.clip((X - xb) / np.maximum(3, xa - xb), 0, 1); fold = .5 + .5 * np.sin(u * 15 + 2.2 * np.sin(q * 5 + tau * t) + tau * t); ht = np.where(m, vk * np.clip(.16 + .46 * fold * (1 - .4 * q) + .42 * (u > .9), 0, 1) * np.clip((1.02 - q + .10 * np.sin(u * 34)) * 5, 0, 1), 0); f.glow(np.where(q < .42 + .10 * np.sin(u * 7), ht, 0), DUSK); f.glow(np.where(q >= .42 + .10 * np.sin(u * 7), ht, 0), AURORA)
    if p['sky'] > .02:                                              # polar night: it covers everything, and it is hers
        k = p['sky']
        for j, (y0, h, ph) in enumerate(((-128, 46, 0.), (-104, 40, 2.1))):
            yb = GROUND + y0 + 13 * np.sin((X - CX) * .030 + ph + tau * t * .5) + 5 * np.sin((X - CX) * .083 + ph * 2 - tau * t); ry = noise(X * .19 + 40 * ph, X * 0 + 1.4 * np.sin(tau * t), 5) * .75 + .35 * noise(X * .55 + 9 * ph, X * 0 + 2 * np.sin(tau * t + 1), 6); v = (yb - Y) / (h * (.4 + .3 * k + .55 * ry)); ed = np.clip(1.15 - np.abs(X - CX + 14) / (122 * k + 20), 0, 1); ht = np.where((v > 0) & (v < 1), k * ed * np.clip(1 - v, 0, 1) ** 1.1 * (.35 + .75 * ry), 0) + np.where((v > -.07) & (v <= 0), k * ed * .9, 0); f.glow(np.where(out & (v < .40), ht, 0), AURORA); f.glow(np.where(out & (v >= .40), ht * 1.25, 0), DUSK)
    if p['free']:
        x, y, r = p['free']; x, y = CX + x, GROUND + y; d = np.hypot(X - x, Y - y); a = np.arctan2(Y - y, X - x); L_ = r * (1.75 + 1.5 * np.abs(np.cos(a * 4 + 2 * t)) ** 9 + .7 * np.abs(np.sin(a * 4 + 2 * t)) ** 12); f.glow(np.where(~f.solid & (d > r * 1.2) & (d < L_), np.clip(1.05 - .8 * d / L_, 0, 1), 0), SUN); sunny(x, y, r, 1.1, np.ones((H, W), bool), 1.5) if r > 1 else None; f.solid |= False
    for x, y, k in p['flakes']: sparks(f, [(CX + x, GROUND + min(-1, y), k)], FROST)
    f.p = p; f.at = at; f.out = out; return f
def go(q, **k): return figure(**{**q, **k})
def snow(t, n=9, w=0.): return [(((-96 + 27 * k + 7 * math.sin(tau * (t + k * .3)) - w * ((t + k * .19) % 1) * 70 + 150) % 236) - 150, -150 + ((t + k * .19) % 1) * 148, 1.2 if k % 3 == 0 else .8) for k in range(n)]
LOOK = {8: dict(e2=(40, -67), h2=(48, -78), lor=2.), 9: dict(e2=(41, -70), h2=(38, -89), lor=1.3), 10: dict(e2=(38, -74), h2=(23, -93), lor=.45), 17: dict(e2=(39, -73), h2=(28, -92), lor=.7), 18: dict(e2=(40, -68), h2=(45, -81), lor=1.7), 19: dict(e2=(38, -66), h2=(48, -70), lor=2.3)}; LOOK.update({k: dict(e2=(37, -75), h2=(18, -92.6), lor=.10) for k in range(11, 17)})
def idle(i):                                                       # nothing about her moves that she has not given leave to
    t, b, l, l2, l3 = sway(i); g = 11 <= i <= 16; k = LOOK.get(i, {}); up = min(1, max(0, (i - 8) / 3)) if i <= 16 else max(0, (19 - i) / 3); pose = dict(e2=(37 + .3 * b, -66 - .5 * b), h2=(47, -66 - .2 * b), lor=2.5 + .06 * l2); pose.update(k)
    return figure(t=t, sq=1 + .009 * b, lean=.9 * l2, head=(.3 * l2 + 1. * up, -.5 * b - .6 * up, .012 * l2 + .05 * up), lids={2: .3, 3: .04, 4: .35}.get(i, .62 + .3 * g), brow=.5 * up, glare=float(g), lit=.75 + .07 * l2 + (.12 if i % 7 == 3 else 0), vw=1.3 * l3, veil=.92 + .08 * l2, e1=(-41 - .3 * b, -70 - .5 * b), h1=(-60, -80 - .3 * b), sunp=(1.1 * math.sin(tau * t * 2) + (-1.8 if g else 0), 1. * math.cos(tau * t * 2) + (1. if g else 0)), face=1 if g else 0, flakes=snow(t), **pose)
AT = steps(BASE, None, dict(tilt=.05, piv=57, x=2, socks=.15, lean=3, head=(1, 0, .05), lids=.4, brow=.6, e1=(-42, -76), h1=(-54, -94), sa=.12, gr=40, face=1, lit=.8),
    dict(tilt=.11, x=6, socks=.6, lean=7, head=(2, 0, .10), brow=1., e1=(-43, -86), h1=(-46, -107), sa=.42, gr=42, sunp=(2, 1), e2=(40, -64), h2=(52, -62), lor=2.2, vw=-1),
    dict(tilt=.17, x=10, y=1, socks=1., lean=10, head=(3, 0, .14), lids=.8, brow=1.2, lips=.3, e1=(-40, -92), h1=(-34, -112), sa=.75, gr=44, sunp=(3, 2), e2=(41, -66), h2=(55, -66), lor=1.9, vw=-3),
    dict(tilt=-.12, piv=-57, x=-32, y=2, socks=.8, lean=-12, head=(-4, 1, -.10), lids=1., lips=.7, e1=(-42, -92), h1=(-62, -98), sa=-.75, gr=50, sunp=(3, -1), e2=(40, -72), h2=(58, -80), lor=2., vw=5, lit=1.),
    dict(tilt=-.21, x=-46, y=0, socks=1., lean=-18, head=(-6, 2, -.12), lips=1., lids=1.1, brow=1.4, e1=(-40, -74), h1=(-62, -70), sa=-1.98, gr=54, sunp=(-3.4, 1), sun=1.2, e2=(39, -74), h2=(56, -88), lor=1.7, vw=2, glare=1., spikes=((-128, 30, 6, -.5), (-141, 44, 7, -.22), (-106, 22, 5, .3))),
    dict(tilt=-.18, x=-46, lips=.6, h1=(-62, -69), e1=(-40, -73), sunp=(-3, 2), sun=1., vw=-3, h2=(55, -84), spikes=((-129, 38, 6, -.5), (-143, 58, 8, -.2), (-105, 27, 5, .3), (-154, 32, 5, -.6))),
    dict(tilt=-.08, x=-32, socks=.4, lean=-8, head=(-3, 1, -.05), lips=.1, lids=.7, brow=.6, e1=(-42, -74), h1=(-62, -76), sa=-1.1, gr=48, sunp=(0, 1), e2=(39, -68), h2=(51, -74), lor=2.2, glare=0., vw=-1, lit=.8, spikes=((-130, 26, 5, -.5), (-144, 42, 6, -.2), (-105, 14, 4, .3), (-155, 18, 4, -.6))),
    dict(tilt=.03, piv=57, x=-15, socks=.1, lean=2, head=(0, 0, .03), lids=.62, brow=.2, e1=(-42, -72), h1=(-61, -80), sa=-.35, gr=40, sunp=(0, 0), e2=(37, -66), h2=(48, -67), lor=2.4, vw=1, spikes=((-131, 9, 3, -.5), (-145, 16, 4, -.2))),
    dict(tilt=0., x=-4, socks=0., lean=0, head=(0, 0, 0), sa=-.04, gr=36, h1=(-60, -80), e1=(-41, -70), h2=(47, -66), lor=2.5, vw=0, lit=.75, spikes=()))
def attack(i):
    if i == 0: return idle(0)
    f = go(AT[i], t=i / 10, flakes=snow(i / 24)); c = f.p_globe
    if i == 4: sweep(f, CX - 62, GROUND - 82, 78, 5.3, 3.35, 15, 1., FROST)
    if i in (5, 6): f.glow(blast(c[0] - 6, c[1] + 4, (27, 34)[i - 5], (1.15, .55)[i - 5], 4 + i, .9) * f.out, FROST); dust(f, CX - 128, GROUND + 1, 11, (20, 30)[i - 5], (1., .7)[i - 5], 3, SNOW, .6)
    return f
#  the whole palace leaves the floor, and then it comes back to it
HV = steps(BASE, None, dict(sq=.97, lids=.3, head=(0, 1, .03), h1=(-60, -76), e1=(-42, -66), gr=40, face=1, lit=.6), dict(sq=.92, lids=.12, head=(0, 1, .06), h1=(-59, -72), e1=(-42, -62), gr=43, sun=.7, lit=.4, h2=(46, -58), e2=(38, -58), tow=-.15),
    dict(sq=.86, lids=.05, head=(0, 2, .08), h1=(-58, -70), e1=(-41, -58), gr=44, sun=.45, lit=.2, h2=(47, -54), e2=(39, -54), tow=-.3, vw=-1), dict(sq=1.05, y=12, socks=.7, lids=.9, brow=1., lips=.5, head=(0, -1, -.02), tow=.45, e1=(-41, -82), h1=(-56, -102), gr=30, sun=.2, face=2, lit=.7, sky=.35, e2=(41, -78), h2=(56, -92), lor=1.9, vw=-4),
    dict(sq=1.09, y=28, socks=1., tilt=.03, lids=1.1, brow=1.3, lips=.9, tow=.9, e1=(-40, -92), h1=(-52, -114), gr=26, sun=.05, lit=1., sky=.7, e2=(41, -86), h2=(57, -106), lor=1.6, glare=1., vw=-5, cur=.3), dict(sq=1.07, y=35, tow=1., tilt=.0, sky=.85, cur=.6, vw=-2),
    dict(sq=1.10, y=17, x=-5, tilt=-.04, tow=.9, sky=.9, cur=.9, vw=5, head=(-1, 0, -.08), e1=(-42, -84), h1=(-58, -100), gr=30, e2=(41, -88), h2=(56, -110)), dict(sq=.80, y=0, x=-9, socks=0., tilt=0., tow=.1, sky=.8, lips=1., head=(-2, 2, -.10), e1=(-43, -64), h1=(-62, -78), gr=36, e2=(41, -64), h2=(58, -76), lor=2., vw=6, spikes=((-84, 34, 7, -.15), (-100, 20, 6, -.3))),
    dict(sq=.86, spikes=((-84, 40, 7, -.12), (-101, 66, 9, -.2), (-122, 104, 12, -.10), (-144, 62, 9, -.34), (-110, 30, 6, .25)), vw=3, tow=.3), dict(sq=.95, tow=.1, sky=.6, head=(-1, 1, -.05), lips=.5, vw=0, spikes=((-84, 38, 7, -.12), (-102, 70, 9, -.2), (-124, 116, 13, -.08), (-148, 76, 10, -.34), (-109, 36, 6, .25), (-162, 36, 6, -.6))),
    dict(sq=1.03, x=-7, tow=0., sky=.4, lips=.1, lids=.8, brow=.6, e1=(-42, -72), h1=(-61, -82), lit=.8, sun=.4, vw=-2, e2=(38, -67), h2=(50, -70), lor=2.4, glare=0., spikes=((-84, 30, 6, -.12), (-102, 58, 8, -.2), (-124, 98, 12, -.08), (-148, 60, 9, -.34), (-109, 26, 5, .25), (-162, 26, 5, -.6))), dict(sq=1.01, x=-5, sky=.2, sun=.8, face=1, cur=1., lids=.6, spikes=((-84, 14, 4, -.12), (-102, 32, 6, -.2), (-124, 60, 9, -.08), (-148, 32, 6, -.34), (-162, 10, 3, -.6))),
    dict(sq=.995, x=-3, sky=0., sun=1., face=0, spikes=((-102, 10, 4, -.2), (-124, 24, 5, -.08), (-148, 9, 3, -.34))), dict(sq=1., x=-1, e1=(-41, -70), h1=(-60, -80), e2=(37, -66), h2=(47, -66), lor=2.5, spikes=(), head=(0, 0, 0), lids=.62, brow=0., vw=0, lit=.75, cur=0.))
def heavy(i):
    if i == 0: return idle(0)
    f = go(HV[i], t=i / 14, flakes=snow(i / 20, 12, 1.5 if i > 7 else 0))
    if i in (8, 9, 10): k = i - 8; dust(f, CX - 8, GROUND + 1, 14, (74, 84, 90)[k], (.9, .7, .4)[k], 3, SNOW, .16); dust(f, CX - 122, GROUND + 1, 11, (12, 30, 40)[k], (.4, 1.1, .7)[k], 5, SNOW, .5)
    if i in (9, 10): f.glow(blast(CX - 124, GROUND - 58, (44, 52)[i - 9], (.9, .4)[i - 9], 7 + i, 1.3) * f.out, FROST)
    return f
RAMP = (-90, 40), (-68, 28), (-46, 17), (-23, 12), (0, 11), (23, 12), (46, 17), (69, 27)
def rampart(*u): return tuple((x, h * k, n) for n, ((x, h), k) in enumerate(zip(RAMP, u)))
CT = steps(BASE, None, dict(sq=.985, lids=.4, head=(-1, 0, -.03), h1=(-58, -76), e1=(-41, -67), gr=40, face=1, lit=.6), dict(sq=.97, lids=.2, sun=.55, lit=.35, h2=(46, -60), e2=(38, -60), h1=(-58, -74), gr=42), dict(sq=.96, lids=.06, sun=.12, face=2, lit=.12, veil=.6, wall=rampart(.1, 0, 0, 0, 0, 0, 0, .1)),
    dict(sq=1.02, lids=.9, brow=.7, sun=.05, lit=.6, veil=1., sky=.55, cur=.2, tow=.3, head=(0, -1, .04), e1=(-43, -78), h1=(-63, -94), gr=28, sa=-.05, e2=(42, -78), h2=(58, -90), lor=1.9, glare=.6, vw=2, wall=rampart(.7, .5, .3, .1, .1, .3, .5, .6)), dict(sq=1.04, lids=1.05, brow=.9, sky=.95, lit=1., cur=.4, tow=.55, glare=1., e1=(-44, -82), h1=(-65, -102), gr=25, sa=-.12, e2=(43, -82), h2=(61, -98), lor=1.7, vw=4, wall=rampart(1.12, 1., .9, .7, .7, .9, 1., 1.1)),
    dict(sky=1., cur=.6, vw=2, wall=rampart(1., 1.12, 1.15, 1.2, 1.2, 1.15, 1.1, 1.)), dict(sq=1.03, sky=.95, cur=.8, vw=-2, wall=rampart(1., 1., 1., 1., 1., 1., 1., 1.)), dict(sq=1.02, sky=.75, cur=1., tow=.4, vw=1, lids=.85, e1=(-43, -78), h1=(-63, -94), gr=29, sa=-.04, e2=(42, -76), h2=(58, -86), lor=2.), dict(sq=1.01, sky=.4, tow=.15, lit=.8, sun=.4, lids=.7, brow=.3, glare=0., e1=(-42, -73), h1=(-61, -86), gr=33, sa=0., e2=(39, -70), h2=(52, -76), lor=2.3, vw=-1, wall=rampart(.7, .65, .6, .5, .5, .6, .65, .7)),
    dict(sq=1., sky=.1, tow=0., lit=.75, sun=.85, face=1, lids=.62, head=(0, 0, 0), h1=(-60, -81), e1=(-41, -70), gr=36, h2=(48, -68), e2=(37, -66), lor=2.45, cur=0., vw=0, wall=rampart(.25, .2, .15, 0, 0, .1, .2, .25)), None)
def cast(i): return idle(0) if i in (0, 11) else go(CT[i], t=i / 12, flakes=snow(i / 14, 9 + 2 * min(i, 11 - i)))
HT = steps(BASE, dict(tilt=.13, piv=57, x=7, socks=.7, lean=8, head=(3, 0, .16), lids=.1, brow=-1., lips=.9, crown=(3, -2, .16), e1=(-42, -80), h1=(-55, -98), sa=.34, gr=38, face=1, sunp=(3.4, 0), e2=(41, -74), h2=(57, -86), lor=1.6, vw=-5, lit=1.), dict(tilt=.20, x=14, y=1, socks=1., lean=13, head=(5, 0, .24), lids=.04, lips=1.1, crown=(5, -4, .28), e1=(-41, -86), h1=(-48, -108), sa=.55, sunp=(3.4, 2.6), e2=(41, -80), h2=(56, -98), lor=1.2, vw=-6),
    dict(tilt=.10, x=12, y=0, socks=.6, lean=5, head=(2, 0, .10), lids=.5, brow=.4, lips=.4, crown=(3, -1, .16), e1=(-42, -76), h1=(-57, -92), sa=.18, sunp=(-2, 3), e2=(39, -70), h2=(54, -78), lor=1.9, vw=1, lit=.4), dict(tilt=-.05, piv=-57, x=8, socks=.2, lean=-4, head=(-1, 1, -.05), lids=.9, brow=1.2, lips=.1, crown=(0, 0, -.06), e1=(-41, -68), h1=(-60, -76), sa=-.06, gr=39, sunp=(-1, 1), e2=(37, -64), h2=(49, -64), lor=2.6, vw=3, lit=.9),
    dict(tilt=.02, piv=57, x=4, socks=0., lean=1, head=(0, 0, .02), brow=.9, crown=(0, 0, .03), sa=.02, gr=36, h1=(-60, -80), vw=-1), dict(tilt=0., x=1, lean=0, head=(0, 0, 0), brow=.4, lids=.7, crown=(0, 0, 0), lor=2.5, h2=(47, -66), sa=0., vw=0, lit=.75, sunp=(0, 0), face=0), None)
def hurt(i): return idle(0) if i == 6 else go(HT[i], t=i / 12, flakes=snow(i / 24))
#  somebody goes home
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(tilt=.05, x=11, y=0, socks=.3, lean=2, head=(-1, 0, -.06), lids=1.1, brow=-1.2, lips=.3, crown=(3, -1, .14), e1=(-42, -74), h1=(-59, -86), sa=.02, gr=34, crack=.6, sunp=(0, 0), sun=1.1, e2=(39, -68), h2=(52, -72), lor=2., vw=2, lit=.6), dict(tilt=0., x=10, socks=0., head=(-2, 0, -.10), lids=1.25, lips=.7, crack=1., face=3, sun=1.3, sunp=(0, -2), lit=.45, vw=0),
    dict(head=(-3, 0, -.10), lips=1.1, sun=0., face=3, free=(-49, -132, 7.5), lit=.25, melt=.04, h1=(-60, -84), h2=(50, -80), e2=(41, -72), lor=1.7, veil=.7), dict(free=(-54, -146, 9.), melt=.14, lit=.1, h1=(-61, -92), e1=(-43, -80), gr=28, sa=-.10, head=(-3, 0, -.14), veil=.45, crown=(3, -1, .18)), dict(free=(-56, -154, 10.), melt=.30, lit=0., h1=(-62, -98), e1=(-44, -84), gr=26, sa=-.25, lips=.9, brow=-.6, veil=.25, h2=(54, -74), e2=(42, -70), lor=2.2),
    dict(free=(-57, -158, 11.), melt=.48, h1=(-64, -92), e1=(-44, -80), sa=-.5, brow=.4, lips=.6, lids=1., veil=.1, h2=(56, -66), e2=(42, -66), lor=2.7, crown=(4, 0, .24)), dict(free=(-57, -160, 11.5), melt=.66, h1=(-66, -80), e1=(-45, -72), sa=-.85, brow=1.2, lips=.2, lids=.8, veil=0., h2=(58, -60), crown=(5, 1, .32)), dict(free=(-57, -161, 12.), melt=.82, h1=(-67, -70), e1=(-45, -66), sa=-1.2, brow=1.4, lids=.6, crown=(6, 2, .4)),
    dict(melt=.93, h1=(-67, -62), e1=(-44, -62), sa=-1.45, h2=(58, -56), e2=(41, -58), crown=(6, 3, .46), lids=.5), dict(melt=.97, lids=.35), dict(lids=.2), dict(lids=.1), dict(lids=.05), dict(lids=.03), dict(lids=.03))
def death(i):
    f = go(DT[i], t=i / 12, flakes=snow(i / 24) if i < 5 else ()); c = f.p_globe
    if i == 4: f.glow(blast(c[0], c[1] - 6, 26, .9, 5) * f.out * (np.hypot(X - CX + 49, Y - GROUND + 132) > 11), SUN)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 15), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[9]); VOICE, LIGHT, BITS = 'mirrorqueen', AURORA, ICE; HEAVY_VOICE = 'lichking_blizzard'
