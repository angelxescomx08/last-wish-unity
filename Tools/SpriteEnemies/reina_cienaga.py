"""La Reina de la Ciénaga: everything that sinks is hers. The last king sank too; she keeps him under her skirt, for company."""
import kit; CANVAS = (440, 316, 274, 288); kit.canvas(*CANVAS)
from kit import *
ROOT = ramp('140d14', '32222a', '5a4038', '88674c', 'b8986a'); PAD = ramp('0d2219', '20502e', '478a3a', '8cc24c', 'd6ec8e'); WINE = ramp('240a1c', '5c1838', 'a23652', 'dc7a80'); SKIN = ramp('2e2838', '5e6466', '96a890', 'cadab0', 'f4fadc'); HAIR = ramp('0a1218', '162a30', '2a4c4e', '4e7e72')
REED = ramp('2a120e', '6c2f18', 'aa5a2a', 'dc9c5c'); BONE = ramp('3c3440', '8c8074', 'd0c5a5', 'f5efd6'); GOLD = ramp('4c2c0c', 'b07c24', 'f4cc58'); WISP = ramp('2c5a10', '80c42c', 'def45c', 'fcffdc')
PALETTE = ROOT + PAD + WINE + SKIN + HAIR + REED + BONE + GOLD
#  x: all of her; hip: how high her waist; hx: how far her waist goes from her feet; y: her feet off the mud; spread: the skirt; feet: a step of each root (dx, up); lean: her body on the waist; head: turn; aF, aN: elbow and hand (from
#  the waist) of the arm with the sceptre and of the one with the toad; sc: angle of the sceptre, how much above and below the hand
BASE = dict(x=0., y=0., hip=52., hx=4., spread=1., feet=((0., 0.),) * 9, lean=-.05, head=(-4., -59., 0.), eye=.8, brow=0., mouth=0., aF=((-31., -17.), (-47., -25.)), aN=((33., -17.), (47., -33.)), sc=(-1.60, 43., 70.), toad=(0., 0., 0.), col=(1., 0.), pep=0., bud=0., hair=0., king=(0., 0., 0., .2), wisps=(0., 1., .8), t=0., mud=1., swarm=(), sink=0., cat=0., glow=0., cv=-7., px=None, croak=0., gobs=(), flat=0., free=None, tf=None)
FEET = ((-46, 1), (-17, 1), (1, 1), (17, 1), (45, 1), (-62, 0), (-32, 0), (31, 0), (61, 0))           # foot, and whether it is one of those behind
def wisp(f, x, y, k, t, mask=None):
    hot = np.maximum(tongue(x, y + 4 * k, 15 * k, 4.4 * k, 3 * math.sin(tau * t), t), np.clip(1.1 - np.hypot(X - x, Y - y) / (4.2 * k), 0, 1)); hot = hot * .66; f.glow(hot if mask is None else np.where(mask, hot, 0), WISP)
    for e in (-1.5, 1.2): m = (np.abs(X - x - e * k) < .7) & (np.abs(Y - y) < 1.1); f.light[m & f.lit] = WISP[0]
def toad(f, x, y, r, puff=0., k=1., gape=0.):                        # he was promised something
    Q = about((x, y), r); P = lambda u, v: Q((x + u * k, y + v * k)); f.form([P(-9, 2), P(-9.4, -3), P(-5, -8), P(2, -9), P(8, -5), P(9.4, 1), P(6, 4), P(-5, 4)], REED, 5, .16, .3, 2)
    f.form([P(-9 - puff, 1), P(-6, -2), P(0, -1.6), P(2, 2), P(-2, 4.6 + puff * 1.6), P(-7 - puff, 4 + puff * 1.4)], SKIN, 4, .1); f.stroke([P(-9.6, -1.8), P(-4, -1), P(2, -2.4)], REED[0], .6)
    for e in (-5.4, .4): z = P(e, -8.6); f.orb(z[0], z[1], 2.9 * k, 2.8 * k, REED, .3); f.flat(np.hypot(X - z[0] + .5, Y - z[1]) < 1.8 * k, PAD[4]); f.flat((np.abs(X - z[0] + .5) < 1.3) & (np.abs(Y - z[1]) < .6), REED[0])
    f.form([P(3, -1), P(9, -2), P(11, 3), P(5, 5)], REED, 3, .04); f.limb([P(-4, 2), P(-6, 5)], (1.6, 1.2), REED, .1, n=8); z = P(-2.6, -11.6); f.slab([P(-5, -11), P(-5.4, -15), P(-3.6, -13), P(-2.4, -16), P(-1, -13), P(.8, -15), P(.4, -11)], GOLD, .8)
def leaf(f, base, tip, w, v, ramp_, c=0.):                           # a great sepal: midrib, veins, its edge turned
    dx, dy = tip[0] - base[0], tip[1] - base[1]; L = math.hypot(dx, dy) or 1; ux, uy = dx / L, dy / L; nx, ny = -uy, ux; P = lambda a, b: (base[0] + ux * L * a + nx * (b + c * math.sin(math.pi * a)), base[1] + uy * L * a + ny * (b + c * math.sin(math.pi * a)))
    m = f.form([P(0, w * .35), P(.25, w * .85), P(.55, w), P(.82, w * .55), P(1, 0) + (1,), P(.82, -w * .55), P(.55, -w), P(.25, -w * .85), P(0, -w * .35)], ramp_, min(9, w), v, .16, int(base[0]) % 7); f.stroke([P(.04, 0), P(.5, 0), P(.94, 0)], ramp_[3], .55, m)
    for a in (.22, .40, .58): [f.stroke([P(a, 0), P(a + .16, s * w * .75)], ramp_[1], .5, m) for s in (-1, 1)]
def gob(f, x, h, w, k, seed=0):                                      # mud does not splash: it comes up in thick folds that hang, stretch and let go
    rng = np.random.default_rng(seed + 3); by = GROUND - 3; u = (X - CX - x) / w; up = (by - Y) / h; q = u / (1 + .30 * np.clip(up, 0, 1.3) * (1 + .6 * k)); a = np.clip(1 - q * q, 0, 1)
    top = a ** .6 * (.26 + .30 * noise(q * 2.6 + seed * 2.3, q * 0, 5)) + .78 * a ** .5 * np.clip((noise(q * 4.6 + seed * 3.7, q * 0 + 2, 6) - .44) * 2.4, 0, 1) ** .8; top *= 1 - .55 * k; m = (np.abs(q) < 1) & (up < top) & (up > -.1); m &= ~((noise(X * .16 + seed, Y * .16 - k * 3, 9) < .52 * k) & (up > .16)); e = grow(m) & ~m & f.solid; f.rgb[e] = ROOT[0]; f.lit &= ~e
    f.ink(m, ROOT, np.clip(.62 * relief(m, 6) + .16 * (noise(X * .22, Y * .10 + k * 2, 7) - .5) + .10 * (top - up < .16), .02, .86), .4)
    for j in range(9):                                               # and lumps, with a tail
        b = -2.62 + j * .26 + rng.uniform(-.07, .07); L = h * rng.uniform(.80, 1.22) * (1 + .15 * k); z = rng.uniform(1.8, 4.2) * (1 - .3 * k); c = (CX + x + math.cos(b) * L * .95 * w / h * 1.1, min(GROUND - 2, by + math.sin(b) * L + 34 * k * k)); f.limb([(c[0] - math.cos(b) * z * 2.6, c[1] - math.sin(b) * z * 2.6 * (1 - 1.6 * k)), c], (.5, z), ROOT, .04, n=12)
def figure(q=None, **kw):
    p = {**BASE, **(q or {}), **kw}; f = Fig(); t = p['t']; gx = CX + p['x']; H_ = (gx + p['hx'], GROUND - p['hip'] - p['y'] + p['sink']); la = p['lean']; c, s = math.cos(la), math.sin(la); U = lambda u, v: (H_[0] + u * c - v * s + p['cv'] * (v / 60.) ** 2, H_[1] + u * s + v * c); pl = gx if p['px'] is None else CX + p['px']; sp = p['spread']; mud = GROUND - 7.
    def pool(front):
        e = ((X - pl) / (84 * p['mud'])) ** 2 + ((Y - GROUND + 6.4) / 7.4) ** 2 < 1; wl = mud + .7 * np.sin(X * .13 + t * tau); m = e & (Y > wl) if front else e; f.ink(m, ROOT, .30 + .13 * np.sin((Y - GROUND) * 1.3 + X * .05 + 1.5 * np.sin(X * .06 + tau * t)) + .10 * (noise(X * .1 + t, Y * .5, 5) - .5) + (0 if front else -.12), .3)
        if front:
            g = e & (np.abs(Y - wl - .4) < .7) & (noise(X * .15 + t * 2, X * 0, 3) > .42); f.flat(g, ROOT[3])
            for x, y, w in ((-60, -4, 9), (50, -3, 11), (4, -1.6, 7)): f.orb(pl + x * p['mud'], GROUND + y, w, 2.6, PAD, .14); f.flat(poly([(pl + x * p['mud'], GROUND + y), (pl + x * p['mud'] + 3, GROUND + y - 3), (pl + x * p['mud'] + 6, GROUND + y - 3)]), ROOT[1])
            for j in range(4):
                q = (t * 1. + j * .27) % 1; x = pl + (-38, 26, -8, 66)[j] * p['mud']; r_ = 3.4 * min(1, q * 1.5)
                if q < .8 and r_ > .5: f.orb(x, GROUND - 6 - r_ * .4, r_ + .2, r_, ROOT, .22)
    def path(k):
        fx, back = FEET[k]; dx, up = p['feet'][k]; F_ = (gx + fx * sp + dx, GROUND - 4 - up - p['y'] + (-3 if back else 0)); D = F_[0] - H_[0]; h = F_[1] - H_[1]; sg = 1 if D > 0 else -1; return [(H_[0] + D * .10, H_[1] + 3), (H_[0] + D * .62, H_[1] + h * .10 - 2), (H_[0] + D * .98 + sg * 2, H_[1] + h * .42), (H_[0] + D * 1.04, H_[1] + h * .74), F_]
    def root(k, lo):
        fx, back = FEET[k]; dx, up = p['feet'][k]; F_ = (gx + fx * sp + dx, GROUND - 4 - up - p['y'] + (-3 if back else 0)); D = F_[0] - H_[0]; h = F_[1] - H_[1]; w = .74 if back else 1.; sg = 1 if D > 0 else -1
        P = path(k); f.limb(P, (5.4 * w, 5. * w, 4.4 * w, 3.6 * w, 2.4 * w), ROOT, lo, lambda u, d: .14 * np.sin(u * 40 + d * 5) * (d < .9) - .22 * np.clip(u - .72, 0, 1), n=54)
        z = curve(P, .60); e = (z[0] - sg * 9 * sp, z[1] + h * .32 + 6); f.limb([tuple(z), ((z[0] * .4 + e[0] * .6), z[1] + (e[1] - z[1]) * .3), e], (2.7 * w, 2.3 * w, 1.2), ROOT, lo - .04, n=20)      # it forks: that is how they walk
        for b in (-5, 5): f.limb([(F_[0], F_[1] - 4), (F_[0] + b * .7, F_[1] - 1), (F_[0] + b * 1.3, F_[1] + 2.4)], (1.9, 1.5, .7), ROOT, lo - .1, n=10)
        return P
    def hoop(v, lo, front):                                          # the rings of the crinoline, of green withes
        A = [curve(P_, v) for P_ in RP]; xs = [a[0] for a in A]; x0, x1 = min(xs), max(xs); y = sum(a[1] for a in A) / len(A); b = 5.4 if front else -5.4; L = [(x0 - 1, y - 1), (x0 + (x1 - x0) * .25, y + b * .8), ((x0 + x1) / 2, y + b * 1.1), (x0 + (x1 - x0) * .75, y + b * .8), (x1 + 1, y - 1)]; f.limb(L, (1.9,) * 5, PAD, lo, lambda u, d: .24 * np.sin(u * 90 + d * 3), n=80)
        if front:
            for u in (.12, .38, .63, .88): z = curve(L, u); leaf(f, tuple(z), (z[0] + 5 * (1 if u > .5 else -1), z[1] + 8 + 1.5 * p['hair']), 2.7, .1, PAD)
    def upper_back():
        fl = p['flat']; cw, ct = p['col']; cx, cy = U(5, -51); cy = cy + (GROUND - 8 - cy) * fl; cx = cx + (gx - cx) * fl; rx, ry = 37 * (.35 + .65 * cw) + 6 * fl, 34. - 28 * fl; a = (la + ct) * (1 - fl); ca, sa = math.cos(a), math.sin(a); dx, dy = X - cx, Y - cy; u, v = (dx * ca + dy * sa) / rx, (-dx * sa + dy * ca) / ry; an = np.arctan2(v, u); d = np.hypot(u, v) * (1 + .018 * np.sin(an * 9)); m = d < 1
        rib = np.abs(((an / tau * 18) % 1) - .5) * 2; cell = np.minimum.reduce([np.abs(d - r_ - .025 * np.cos(an * 18)) for r_ in (.36, .56, .74)]); val = .24 + .30 * (1 - d) - .10 * (u * LX * -1) + .16 * (-v) * .6; val = np.where(rib > 1 - .16 / np.maximum(d, .2), .84 - .2 * d, val); val = np.where(cell < .022, .62, val); f.part(m, WINE, val, .5)      # the back of a pad: all ribs, like a church
        rim = m & (d > .84); f.part(rim, PAD, np.where(d > .93, .72, .40) + .20 * (u * LX + v * LY) + .06 * np.sin(an * 36), .4)
        for k in range(18): b = k / 18 * tau; z = (cx + (math.cos(b) * rx * ca - math.sin(b) * ry * sa) * 1.0, cy + (math.cos(b) * rx * sa + math.sin(b) * ry * ca) * 1.0); w = (z[0] - cx, z[1] - cy); L = math.hypot(*w) or 1; f.slab([(z[0] - w[1] / L * 1.4, z[1] + w[0] / L * 1.4), (z[0] + w[1] / L * 1.4, z[1] - w[0] / L * 1.4), (z[0] + w[0] / L * 4.4, z[1] + w[1] / L * 4.4)], PAD, .8)
    def sceptre(h, a, up, dn):
        ux, uy = math.cos(a), math.sin(a); nx, ny = -uy, ux; Tp, B = (h[0] + ux * up, h[1] + uy * up), (h[0] - ux * dn, h[1] - uy * dn)
        for o, v in ((-1.5, -.08), (1.5, .02), (0, .10)): f.limb([(B[0] + nx * o, B[1] + ny * o), (h[0] + nx * o * .8, h[1] + ny * o * .8), (Tp[0] + nx * o, Tp[1] + ny * o)], (1.4, 1.3, 1.2), PAD, v, lambda u, d: .10 * (np.sin(u * 50 + o) > .7), n=70)
        for v in (.30, .62, .90): z = (B[0] + (Tp[0] - B[0]) * v, B[1] + (Tp[1] - B[1]) * v); f.limb([(z[0] - nx * 3.2, z[1] - ny * 3.2), (z[0] + nx * 3.2, z[1] + ny * 3.2)], (1.7, 1.7), GOLD, .1, n=10)
        for b, L in ((-.70, 20), (.70, 19), (0, 27)):
            e = (Tp[0] + math.cos(a + b * .75) * L, Tp[1] + math.sin(a + b * .75) * L); m_ = (Tp[0] + math.cos(a + b * .4) * L * .5, Tp[1] + math.sin(a + b * .4) * L * .5); f.limb([Tp, m_], (1.1, 1.1), PAD, .2, n=12); f.limb([m_, e], (2.9, 2.7), REED, .06, lambda u, d: .10 * (noise(X * .8, Y * .8, 3) - .5), n=20); g = math.atan2(e[1] - m_[1], e[0] - m_[0]); f.limb([(e[0] + math.cos(g) * 2, e[1] + math.sin(g) * 2), (e[0] + math.cos(g) * 7, e[1] + math.sin(g) * 7)], (1., .5), REED, .4, n=8)
        for b in (-1.05, 1.0): e = (Tp[0] + math.cos(a + b) * 15, Tp[1] + math.sin(a + b) * 15); leaf(f, Tp, e, 2.6, .12, PAD, 3 * (1 if b < 0 else -1))
        if p['glow'] > 0: wisp(f, Tp[0] + ux * 4, Tp[1] + uy * 4, .7 + .5 * p['glow'], t)
    def arm(side, E, Hn, lo, hand):
        S = U(13 * side, -33.5); e, h = U(*E), U(*Hn); f.limb([S, ((S[0] + e[0]) / 2, (S[1] + e[1]) / 2 - .6), e, ((e[0] + h[0]) / 2, (e[1] + h[1]) / 2 + .4), h], (4.5, 3.8, 3.4, 3.1, 2.3), SKIN, lo, n=44); w = p['hair']
        a = math.atan2(h[1] - e[1], h[0] - e[0]); m_ = ((e[0] * .35 + h[0] * .65), (e[1] * .35 + h[1] * .65)); f.form([(m_[0], m_[1] - 3.4), (m_[0] + 1.6 * side, m_[1] + 3), ((m_[0] + e[0]) / 2 + 2 * w, (m_[1] + e[1]) / 2 + 14), ((m_[0] + e[0]) / 2 + 3 * w - 2, e[1] + 27) + (1,), (e[0] + 2 * w, e[1] + 18), (e[0] - side * 1 + 3 * w, e[1] + 31) + (1,), (e[0] - side * 4 + w, e[1] + 14), (e[0] - side * 3, e[1] - 1), (e[0], e[1] - 5)], HAIR, 5, .04 + lo, add=.13 * np.sin(X * .9 + Y * .1)); f.limb([(m_[0] - math.sin(a) * 4.2, m_[1] + math.cos(a) * 4.2), (m_[0] + math.sin(a) * 4.2, m_[1] - math.cos(a) * 4.2)], (1.7, 1.7), WINE, .2, n=10)
        return e, h, a
    def king(ox, oy, kr, kj, hands, up=0., wave=0.):
        Q = lambda u, v: about((ox, oy - 14), kr)((ox + u, oy + v - 13 * up))
        for e in (-1, 1): f.limb([Q(3 * e, 1), Q(3 * e + (7 * e) * (1 - up), -13 + 19 * up), Q(3 * e + 2 * e * up + 1.4 * e * (1 - up), -1 + 14 * up)], (2.1, 1.9, 1.6), BONE, -.14, n=20)
        f.limb([Q(1, 0), Q(2, -9), Q(0, -18)], (2., 1.7, 1.7), BONE, -.1, lambda u, d: .16 * np.sin(u * 40), n=20)
        for k in range(3): f.limb([Q(-6 + k * .6, -9 - 3.2 * k), Q(0, -11.4 - 3.2 * k), Q(7 - k * .6, -9 - 3.2 * k)], (1.1, 1.3, 1.1), BONE, -.02, n=16)
        for e, z in zip((-1, 1), hands or ((Q(-10, -4)), (Q(12, -30 - 3 * wave)))): a_ = Q(6 * e, -17); f.limb([a_, ((a_[0] + z[0]) / 2 + 2 * e, (a_[1] + z[1]) / 2 + 4), tuple(z)], (1.7, 1.5, 1.3), BONE, -.06, n=16); [f.limb([tuple(z), (z[0] + (g + .4 * wave) * 1.6, z[1] - 4)], (1.1, .7), BONE, .2, n=8) for g in (-1, 0, 1)] if not hands and e > 0 else None
        z = Q(-1, -27); f.orb(z[0], z[1], 7.2, 6.8, BONE, .10); f.form([Q(-6, -23), Q(3, -23), Q(2, -18.6 + 2.4 * kj), Q(-5, -18.6 + 2.4 * kj)], BONE, 2, .1); [f.flat(np.hypot(X - Q(e, -27)[0], (Y - Q(e, -27)[1]) * .9) < 2.3, ROOT[0]) for e in (-4.2, 1.8)]; f.flat(poly([Q(-2, -23.4), Q(0, -23.4), Q(-1, -25.6)]), ROOT[0]); f.stroke([Q(-6, -21.6), Q(-1, -21 + kj), Q(3, -21.6)], ROOT[0], .6 + .5 * kj)
        f.slab([Q(-7.4, -31.4), Q(-9, -39), Q(-4.6, -35.4), Q(-1, -40.4), Q(2.6, -35.4), Q(7, -39), Q(5.6, -31.4)], GOLD, .74, .3); f.flat(np.hypot(X - Q(-1, -33.4)[0], Y - Q(-1, -33.4)[1]) < 1.2, WINE[2])
    a0, n_, br = p['wisps']; W3 = [(tau * (a0 + k / 3.), k) for k in range(3)] if br > .1 else []; WP = lambda b, k: (gx + math.cos(b) * 78 * n_ + 4, GROUND - 58 - 6 * math.sin(2 * b + k) + 14 * math.sin(b) - .5 * p['y'], (.86 + .16 * math.sin(b)) * br)
    for q_ in p['gobs']: gob(f, *q_)
    pool(False); RP = []
    for b, k in W3:
        if math.sin(b) < 0: wisp(f, *WP(b, k), t * 3 + k * .4)
    if 1:
        # a cart wheel that sank with its cart
        wx, wy, wr = pl + 71 * p['mud'], GROUND - 12, 16.; g = np.hypot(X - wx, (Y - wy) * 1.04); an = np.arctan2(Y - wy, X - wx); f.part((g < wr) & (g > wr - 4), REED, .34 + .2 * ((X - wx) * LX + (Y - wy) * LY) / wr); [f.limb([(wx, wy), (wx + math.cos(b) * (wr - 3), wy + math.sin(b) * (wr - 3))], (1.8, 1.4), REED, -.12, n=14) for b in (.3, 1.35, 2.4, 3.44, 4.5, 5.55)]; f.orb(wx, wy, 3.8, 3.8, REED, .06)
    if p['hip'] - p['sink'] > 8:
        for k in range(5): RP.append(root(k, -.16))
        hoop(.36, -.3, False); hoop(.74, -.3, False)
        # inside: a light, and the king
        kx, ky, kr, kj = p['king']; KH = [tuple(curve(path(k), .60)) for k in (6, 7)]
        if not p['free']: king(gx + 1 + kx, GROUND - p['y'] + 4 + ky, kr, kj, KH)
        G = []
        for k in range(5, 9): G.append(root(k, .02)); RP.append(G[-1])
        if not p['free']:
            for z in KH: [f.limb([(z[0] - 3.4, z[1] - 2.4 + 2.4 * j), (z[0] + 3., z[1] - 2.8 + 2.4 * j)], (1.2, 1.1), BONE, .02, n=8) for j in range(3)]
        for k_, u, L in ((0, .30, 15), (0, .44, 10), (1, .22, 12), (2, .24, 11), (3, .30, 13), (3, .46, 17)): z = curve(G[k_], u); f.limb([(z[0], z[1] + 2), (z[0] + 1.5 * p['hair'], z[1] + L * .6), (z[0] + 4 * p['hair'], z[1] + L)], (1.7, 1.3, .5), HAIR, .1, n=14)      # what hangs in a swamp
        hoop(.36, -.10, True); hoop(.76, -.12, True)
    # what is behind her head, the arm of the sceptre
    if p['flat'] < .5: upper_back()
    bd = p['bud']
    def sepals(L_, lo):
        for u, dn_, w, v in L_:
            b = U(u * .22, -2); lo_ = (H_[0] + u * 1.0 + 2 * p['hair'] * .4, H_[1] + dn_ + 3 * p['pep']); hi = (H_[0] + u * (.62 - .16 * max(0, bd - .4)), H_[1] - 40 - 64 * bd + abs(u) * .5 * bd); k = ease(bd); mid = (H_[0] + u * 2.1, H_[1] - 4); tip = ((1 - k) ** 2 * lo_[0] + 2 * k * (1 - k) * mid[0] + k * k * hi[0], (1 - k) ** 2 * lo_[1] + 2 * k * (1 - k) * mid[1] + k * k * hi[1]); leaf(f, b, tip, w * (1 + 1.5 * k), v + lo, PAD, (6 + 12 * k) * (1 if u > 0 else -1) * (1 if k < .5 else -1) * (.6 if abs(u) > 8 else 0))
    if bd > .05: sepals(((-30, 8, 8, .0), (30, 8, 8, -.04), (0, 10, 8, -.1)), -.16)
    eF, hF, aF = arm(-1, *p['aF'], -.02, 0); sceptre(hF, *p['sc'])
    for k in range(4): b = p['sc'][0] - 1.571; z = (hF[0] - math.cos(p['sc'][0]) * (k * 2.5 - 4), hF[1] - math.sin(p['sc'][0]) * (k * 2.5 - 4)); f.limb([(z[0] - math.cos(b) * 3.4, z[1] - math.sin(b) * 3.4), (z[0] + math.cos(b) * 3.2, z[1] + math.sin(b) * 3.2)], (1.5, 1.2), SKIN, .16, n=8)
    # body: skin, corset of reeds, a rope of snails
    f.limb([U(0, -32), U(-1, -40), U(p['head'][0] + 1, p['head'][1] + 9)], (5.4, 3.9, 3.8), SKIN, -.06, n=24); f.form([U(-15.6, -33), U(-9, -37), U(0, -37.6), U(9, -37), U(15.6, -33), U(12, -26), U(0, -22), U(-12, -26)], SKIN, 6, .08); f.stroke([U(-9, -34), U(-3, -32.6)], SKIN[1], .5); f.stroke([U(3, -32.6), U(9, -34)], SKIN[1], .5)
    m = f.form([U(-12, -28) + (1,), U(-6, -31), U(0, -26.6), U(6, -31), U(12, -28) + (1,), U(11, -18), U(7, -7), U(8.4, 2), U(0, 6), U(-8.4, 2), U(-7, -7), U(-11, -18)], HAIR, 7, .10, add=.16 * np.sin(((X - H_[0]) * c + (Y - H_[1]) * s) * 1.25))
    for k in range(5): f.stroke([U(-2.6, -20 + 4.6 * k), U(2.6, -17.6 + 4.6 * k)], GOLD[2], .5, m); f.stroke([U(2.6, -20 + 4.6 * k), U(-2.6, -17.6 + 4.6 * k)], GOLD[1], .5, m)
    f.limb([U(-12, -28.4), U(-6, -31), U(0, -27), U(6, -31), U(12, -28.4)], (1.6, 1.9, 1.6, 1.9, 1.6), WINE, .2, n=34)
    if bd < .5: sepals(((-30, 8, 6.6, .0), (31, 9, 6.6, -.08), (-19, 15, 7.4, .08), (20, 16, 7.4, .0)), 0)
    f.limb([U(-8, -1), U(0, 2.4), U(8, -1)], (2.4, 2.8, 2.4), GOLD, .02, lambda u, d: .2 * (np.sin(u * 40) > 0), n=24)
    # head and crown
    hx_, hy_ = U(*p['head'][:2]); hr = la + p['head'][2]; hc, hs = math.cos(hr), math.sin(hr); hk = 1.26; K = lambda *q: (hx_ + (q[0] * hc - q[1] * hs) * hk, hy_ + (q[0] * hs + q[1] * hc) * hk) + tuple(q[2:])
    f.form([K(-9, -8), K(-6, -15), K(3, -17), K(11, -12), K(13.6, -2), K(12, 8), K(8, 12), K(2, 4)], HAIR, 5, .0, add=.12 * np.sin(X * .8 + Y * .5))
    for b, L, w in ((-1.0, 15, 2.3), (-.62, 19, 2.6), (-.20, 23, 2.9), (.22, 22, 2.9), (.64, 18, 2.6), (1.02, 14, 2.3)):
        a = b + .05 * p['cat'] * (1 + abs(b)); z0, z1, z2 = K(2 + 9 * math.sin(b), -12 + 3 * abs(b)), K(2 + math.sin(a) * (9 + L * .36), -9 - math.cos(a) * (4 + L * .42)), K(2 + math.sin(a) * (9 + L * .86), -9 - math.cos(a) * (4 + L * .86)); f.limb([z0, z1], (1.2, 1.1), PAD, .2, n=10); f.limb([z1, z2], (w, w * .92), REED, .06, n=18); g = math.atan2(z2[1] - z1[1], z2[0] - z1[0]); f.limb([(z2[0] + math.cos(g) * 2, z2[1] + math.sin(g) * 2), (z2[0] + math.cos(g) * 6, z2[1] + math.sin(g) * 6)], (.9, .5), REED, .4, n=8)
    w = p['hair']; fc = f.form([K(-9, -4), K(-7.4, -11), K(1, -13.6), K(8.4, -10), K(9.8, -2), K(7.4, 6), K(2, 12.4), K(-2.4, 13.4), K(-6.4, 9.4), K(-9.2, 3)], SKIN, 7, .10); f.form([K(3.6, 4), K(8.8, .5), K(7, 6.4), K(2.6, 11.6)], SKIN, 3, -.16, cut=fc, line=SKIN[2])
    ey = p['eye']
    for e, wd, k in ((-5.6, 2.5, -1), (2.8, 3.4, 1)):               # lids like curtains: you are not worth opening them all the way
        z = K(e, -.6); w_ = wd * hk; dx, dy = (X - z[0]) * hc + (Y - z[1]) * hs, -(X - z[0]) * hs + (Y - z[1]) * hc; o = max(.0, ey); up = -(dx * k) * .18; f.flat((np.hypot(dx / (w_ + .8), (dy + 1.6) / 3.8) < 1) & (dy < 1) & fc, WINE[2]); f.flat((np.hypot(dx / (w_ + .6), (dy + 1.2) / 2.4) < 1) & (dy < .4) & fc, WINE[1])
        ln = 1.7 - 4.2 * o; al = (np.hypot(dx / w_, dy / 2.7) < 1) & fc; lid = al & (dy < ln + up); op = al & ~lid; f.flat(op, HAIR[1]); f.glow(np.where(op & (np.hypot(dx + .8, dy) < 2.5), .36, 0), WISP); f.flat((np.abs(dx + .9) < .7) & op, HAIR[0]); f.flat((np.abs(dy - max(-2.2, ln) - up) < .62) & (np.abs(dx) < w_ + .5) & fc, HAIR[0])
        f.flat((np.hypot(dx - k * (w_ + 1.), dy + 1.4 - max(0, ln) * .5) < .9) & fc, HAIR[0]); b = p['brow']; f.stroke([K(e - wd * k * .9, -6.4 + 2.6 * b), K(e + .5 * k, -8.2 + .6 * b), K(e + wd * k * 1.3, -6.6 - .8 * b)], HAIR[1], .6, fc)
    f.stroke([K(-2.2, .4), K(-3.8, 4), K(-2.4, 4.8)], SKIN[1], .5, fc); mo = p['mouth']; f.form([K(-6, 8), K(-3.6, 6.8), K(-2.4, 7.4), K(-1, 6.7), K(1.8, 7.8), K(-1, 9.6 + mo * 2.4), K(-3.6, 9.8 + mo * 2.4)], WINE, 2, .22, cut=fc, line=SKIN[1]); f.stroke([K(-5.4, 8), K(-2, 8.1), K(1.2, 7.8)], WINE[0], .4 + .9 * mo, fc); f.flat(np.hypot(X - K(3.8, 6)[0], Y - K(3.8, 6)[1]) < .8, HAIR[0])
    f.limb([K(-9.6, -7.4), K(-5, -11.6), K(1.4, -12.6), K(7, -11), K(10.6, -6)], (1.6, 1.9, 2.1, 1.9, 1.6), GOLD, .06, n=30); z = K(-2.6, -12.4); [f.form([(z[0], z[1]), (z[0] + u, z[1] + v), (z[0] + u * .8, z[1] + v + 2.4)], SKIN, 2, .3) for u, v in ((-7, -3.6), (7, -4.4))]; f.orb(z[0], z[1], 1.9, 2.4, WINE, .3); f.glow(np.where(np.hypot(X - z[0] + .4, Y - z[1] + .6) < 1., .9, 0), WISP)
    for sd, L in ((-1, ((-9.4, -4), (-12.4, 6), (-11 + w, 20), (-13 + 2.4 * w, 34), (-10 + 4 * w, 45))), (1, ((9.6, -4), (13.4, 7), (12 + w, 22), (15 + 2.4 * w, 37), (12 + 4 * w, 50)))): f.limb([K(*q_) for q_ in L], (2.2, 3.2, 3., 2.3, .7), HAIR, .06, lambda u, d: .18 * np.sin(u * 20 + d * 7), n=40)
    for e, y in ((-10.4, 7), (11, 7)): z = K(e, y); f.orb(z[0], z[1], 2.3, 2.3, REED, .3); f.flat(np.hypot(X - z[0], Y - z[1]) < .8, REED[0])
    eN, hN, aN = arm(1, *p['aN'], .04, 0); tx, ty, tr = p['toad']
    for k in range(4): b = -.5 + .34 * k + la; f.limb([hN, (hN[0] + math.cos(b) * 4, hN[1] + math.sin(b) * 2 - 1), (hN[0] + math.cos(b) * (8.6 - k), hN[1] - 2.6 + math.sin(b) * 3)], (1.8, 1.4, .9), SKIN, .12, n=10)
    f.limb([(hN[0] - 1, hN[1]), (hN[0] - 5, hN[1] - 1), (hN[0] - 7.6, hN[1] - 4)], (1.8, 1.5, 1.), SKIN, .14, n=10); toad(f, hN[0] + 1 + tx, hN[1] - 6 + ty, tr, .6 + .5 * w + p['croak'] * 2.4) if not p['tf'] else None
    if bd >= .5:
        hot = np.clip(1.05 - np.hypot((X - H_[0]) / 40, (Y - H_[1] + 48) / 58), 0, 1); f.glow(np.where((hot > 0) & (~f.solid | (bd > .85)), hot * ((.55 + .5 * p['glow']) if bd > .85 else .34), 0), WISP)
        sepals(((-30, 8, 8.4, .02), (31, 9, 8.4, -.06), (-15, 17, 8.8, .10), (16, 18, 8.8, .02), (0, 21, 6.4, .14)), 0)
    if p['sink'] > 0 or p['y'] <= 0: g = Y > mud + 2; f.solid &= ~g; f.lit &= ~g
    pool(True)
    if p['flat'] >= .5: upper_back()
    if p['tf']: toad(f, gx + p['tf'][0], GROUND + p['tf'][1], p['tf'][2], .6 + p['croak'] * 2.4)
    if p['free']: x, y, u, w_ = p['free']; king(gx + x, GROUND + y, 0, .3 + .5 * abs(w_), None, u, w_)
    for b, k in W3:
        if math.sin(b) >= 0: wisp(f, *WP(b, k), t * 3 + k * .4)
    for x, y in p['swarm']: x += gx; y += GROUND; f.flat((np.abs(X - x) < 1.8) & (np.abs(Y - y) < .8), HAIR[3]); f.flat((np.abs(X - x - .4) < .9) & (np.abs(Y - y + 1.8) < 1.), SKIN[4]); f.flat((np.abs(X - x + 2.4) < .7) & (np.abs(Y - y - .6) < .7), WINE[3])
    f.p = p; return f
ft = lambda d: tuple(d.get(k, (0., 0.)) for k in range(9))
def idle(i):
    t, b, l, l2, l3 = sway(i); g = {10: .3, 11: .75, 12: 1., 13: 1., 14: 1., 15: .7, 16: .25}.get(i, 0); r = {18: 2.2, 19: -2.2, 20: 2.2, 21: -2., 22: 1.}.get(i, 0); st = {2: (-1, 3), 3: (-3, 7), 4: (-5, 5), 5: (-4, 0), 6: (-3, 0), 7: (-1.5, 0)}.get(i, (0, 0))
    return figure(t=t, hip=52 + 1.3 * b, hx=4 + 1.8 * l, lean=-.05 - .025 * l2 + .05 * g, cv=-7 - 1.4 * l, head=(-4 + 2.5 * g, -59 - .4 * b, .02 * l3 + .15 * g), eye={6: .4, 7: .05, 8: .5}.get(i, .8 - .12 * g), brow=-.4 * g, aF=((-31, -17 - .6 * b), (-47 - .8 * l2, -25 - 1.2 * l)), sc=(-1.60 + .025 * l2, 43, 70), aN=((33 - 1.5 * g, -17 - .7 * l - 3 * g), (47 - 6 * g, -33 - 1.4 * l2 - 9 * g)),
        toad=(0, 0, .04 * l2 - .14 * g), croak={1: .5, 2: 1., 3: .4, 12: .6, 13: 1., 14: .5}.get(i, 0), hair=.5 * l3, cat=.7 * l3, feet=ft({5: st, 8: (-st[0] * .6, 0)}), king=(r, 0, .04 * r, .2 + (.8 if r else 0)), wisps=(t / 3, 1., 1.))
AT = steps(BASE, None, dict(hx=9, lean=.03, cv=-3, head=(-3, -59, .06), brow=.6, aF=((-32, -24), (-42, -38)), sc=(-1.36, 43, 66), hair=-.8), dict(hx=14, hip=47, lean=.10, cv=2, head=(-3, -58, .10), brow=1., aF=((-31, -38), (-28, -56)), sc=(-.92, 45, 54), aN=((33, -10), (50, -18)), hair=-1.4, cat=1.5), dict(hx=16, hip=45, lean=.15, cv=4, aF=((-29, -42), (-20, -62)), sc=(-.50, 47, 48), eye=1., king=(4, 0, .1, 1.), feet=ft({5: (6, 0), 6: (4, 0)})),
    dict(x=-24, hx=-4, hip=60, lean=-.18, cv=-12, head=(-7, -58, -.08), mouth=.8, aF=((-33, -42), (-54, -52)), sc=(-2.35, 52, 42), aN=((32, -26), (44, -42)), hair=2.2, cat=-3, feet=ft({5: (-16, 14), 6: (-8, 9), 0: (-8, 6)}), king=(-3, -3, -.1, 1.), toad=(3, -3, .2)), dict(x=-36, hx=-14, hip=42, lean=-.36, cv=-16, head=(-9, -56, -.02), eye=1.1, mouth=1., aF=((-36, -26), (-60, -20)), sc=(-3.40, 58, 34), aN=((30, -28), (42, -46)), hair=2.8, cat=-4, spread=1.12, feet=ft({}), king=(-6, 1, -.15, 1.), toad=(5, -8, .4)), dict(hip=40, head=(-9, -55, .02), mouth=.4, hair=1., cat=2, toad=(1, 0, 0)),
    dict(x=-28, hx=-6, hip=46, lean=-.20, cv=-11, head=(-6, -58, .02), mouth=0., brow=.4, eye=.9, aF=((-34, -26), (-54, -32)), sc=(-2.75, 50, 48), aN=((32, -20), (45, -36)), spread=1.04, hair=-.6, king=(-2, 0, 0, .4)), dict(x=-13, hx=0, hip=50, lean=-.10, cv=-9, head=(-5, -59, .04), aF=((-32, -22), (-50, -32)), sc=(-2.05, 46, 60), feet=ft({5: (5, 5), 8: (4, 0)}), hair=-.8, brow=.1, eye=.8), dict(BASE, x=-3, hip=51, sc=(-1.70, 43, 68), hair=-.3))
def attack(i):
    if i == 0: return idle(0)
    f = figure(AT[i], t=i / 10, wisps=(i / 40, 1. + .06 * i * (i < 6), 1.), gobs=((-166, (78, 84, 58)[i - 5], (36, 44, 48)[i - 5], (.0, .42, .85)[i - 5], 2),) if i in (5, 6, 7) else ())
    if i == 4: sweep(f, CX - 38, GROUND - 74, 112, 5.6, 3.75, 13, 1., REEDARC)
    if i == 5: sweep(f, CX - 60, GROUND - 60, 110, 4.4, 2.75, 10, .8, REEDARC)
    if i in (5, 6, 7): gob(f, -158, (15, 20, 16)[i - 5], (44, 52, 56)[i - 5], (.0, .42, .85)[i - 5], 4)
    return f
REEDARC = ramp('6c2f18', 'aa5a2a', 'dc9c5c', 'fcffdc')
CT = steps(BASE, None, dict(hip=45, pep=1., lean=-.02, head=(-4, -58, .1), eye=.5, king=(0, 5, 0, .6), hair=.5), dict(hip=34, bud=.22, eye=.3, spread=1.06, aF=((-26, -14), (-36, -26)), aN=((26, -16), (32, -34)), sc=(-1.58, 43, 60), king=(0, 16, 0, 1.), glow=.2), dict(hip=26, bud=.55, eye=.1, spread=1.1, aF=((-20, -14), (-24, -28)), aN=((20, -16), (22, -34)), sc=(-1.57, 40, 50), king=(0, 27, 0, 1.), glow=.45), dict(hip=22, bud=.9, glow=.7, spread=1.12, mud=1.04), dict(hip=21, bud=1., glow=1., mud=1.08), dict(glow=1.15, mud=1.1), dict(glow=1.), dict(bud=.95, glow=.8, mud=1.06), dict(hip=32, bud=.52, glow=.5, eye=.6, mud=1.02, king=(0, 20, 0, .8)), dict(BASE, hip=46, bud=.12, pep=-1., glow=.15, king=(0, 6, 0, .4), hair=-.8, eye=.9), None)
def cast(i):                                                        # she sinks to the waist and shuts: there is nobody. There are only leaves, and a light
    if i in (0, 11): return idle(0)
    k = min(1, max(0, (i - 2) / 2)) * min(1, max(0, (10.5 - i) / 1.5)); S = tuple((math.cos(j * 2.4 + i * .55) * (50 + 5 * (j % 4)), -60 - 34 * math.sin(j * 1.7 + i * .4) - 5 * (j % 3)) for j in range(14)) if k > .4 else ()
    f = figure(CT[i], t=i / 12, wisps=(i / 9, 1. - .28 * k, 1. + .25 * k), swarm=S)
    if 4 <= i <= 9:                                                # it leaks between the leaves
        n = (.5, .8, 1., 1., .8, .45)[i - 4]; cx, cy = CX + 4, GROUND - 74; an = np.arctan2(Y - cy, X - cx); d = np.hypot((X - cx) / 58, (Y - cy) / 72); ray = noise(np.cos(an) * 7 + 9, np.sin(an) * 7 + i * .5, 4); f.glow(np.where(~f.solid & ~f.lit & (Y < GROUND - 14), np.clip((1.30 + .55 * ray * n - d) * 1.1, 0, 1) * (ray > .46) * .21 * n, 0), WISP)
    return f
HV = steps(BASE, None, dict(hip=44, spread=1.12, brow=.7, head=(-4, -58, .08), king=(0, 5, 0, .6), hair=.4), dict(hip=33, spread=1.32, brow=1., eye=1., king=(0, 14, .1, 1.), aF=((-33, -24), (-50, -36)), aN=((33, -22), (50, -38)), hair=.8), dict(hip=26, spread=1.45, lean=.04, head=(-3, -57, .16), king=(0, 20, -.1, 1.), aF=((-34, -28), (-52, -44)), sc=(-1.50, 43, 56)), dict(x=-18, px=0., hip=74, y=26, spread=.72, lean=-.08, head=(-5, -59, -.05), mouth=.8, aF=((-30, -34), (-44, -52)), aN=((31, -36), (44, -56)), sc=(-1.75, 43, 60), hair=-3., cat=-2, king=(0, -4, .2, 1.), mud=.92, feet=ft({6: (0, -6), 7: (0, -6)}), toad=(2, 2, .1)),
    dict(x=-46, hip=66, y=66, spread=.52, lean=-.10, king=(2, -14, .5, 1.), hair=-2.2, mud=.86), dict(x=-80, hip=46, y=92, spread=1.30, mouth=1., king=(6, -16, .9, 1.), hair=1., cat=2, mud=.8, toad=(4, -12, .4)), dict(x=-104, hip=52, y=44, spread=1.52, lean=-.04, aF=((-34, -36), (-54, -52)), aN=((34, -38), (52, -56)), hair=3.6, cat=4, king=(4, -20, .5, 1.), toad=(6, -20, .7), mud=.76), dict(x=-110, px=-110., hip=30, y=0, spread=1.42, lean=-.02, head=(-4, -55, .1), eye=1.1, mouth=.6, aF=((-36, -18), (-58, -20)), aN=((36, -18), (56, -26)), sc=(-1.50, 43, 40), hair=-1., cat=-4, king=(0, 14, 0, 1.), toad=(2, -14, .4), mud=1.02, pep=-3.), dict(hip=36, spread=1.08, king=(0, 8, 0, 1.), hair=.8, cat=2, toad=(0, 0, 0), aF=((-34, -20), (-52, -26)), aN=((34, -20), (50, -32)), mouth=0., pep=2.), dict(hip=54, spread=.80, king=(0, 1, .1, 1.), hair=-.5, brow=.5, eye=.6, aF=((-31, -20), (-46, -28)), sc=(-1.58, 43, 64)),
    dict(x=-74, px=-70., hip=58, y=4, spread=.94, lean=.02, cv=-3, feet=ft({5: (8, 10), 0: (6, 6), 8: (10, 0), 4: (8, 0), 6: (4, 5)}), king=(3, -1, .1, .8), hair=-1.4, mud=1., brow=.1), dict(x=-34, px=-32., hip=54, y=2, spread=1., feet=ft({5: (-6, 0), 6: (-3, 0), 8: (-4, 9), 7: (-2, 6), 4: (-4, 6)}), lean=-.02, cv=-5, hair=-1., king=(-2, 0, 0, .5)), dict(BASE, x=-5, hip=48, hair=.7, pep=1., king=(1, 2, 0, .3)))
def heavy(i):                                                       # there is room under the skirt for one more
    if i == 0: return idle(0)
    f = figure(HV[i], t=i / 14, wisps=(i / 30, 1., 1.), gobs=((-190, (92, 100, 62)[i - 8], (34, 42, 48)[i - 8], (.0, .45, .9)[i - 8], 1), (-30, (80, 88, 54)[i - 8], (34, 42, 48)[i - 8], (.0, .45, .9)[i - 8], 7)) if i in (8, 9, 10) else ())
    if i in (4, 5): gob(f, 0, (40, 30)[i - 4], (44, 50)[i - 4], (.15, .7)[i - 4], 5)
    if 4 <= i <= 7: [f.limb([(CX + HV[i]['x'] + u, GROUND - HV[i]['y'] + d_ - 5), (CX + HV[i]['x'] + u, GROUND - HV[i]['y'] + d_)], (.5, z), ROOT, .06, n=10) for u, d_, z in ((-50, 9, 2.6), (-22, 16, 2.), (6, 10, 3.), (30, 19, 2.2), (54, 12, 2.6)) if d_ < HV[i]['y'] - 4]
    if i in (8, 9, 10):
        z = i - 8; gob(f, -184, (30, 34, 20)[z], (36, 44, 50)[z], (.0, .45, .9)[z], 3); gob(f, -38, (28, 32, 20)[z], (36, 44, 50)[z], (.0, .45, .9)[z], 9)
    if i == 8: dust(f, CX - 110, GROUND, 10, 88, 1., 4, ROOT[:4])
    return f
HT = steps(BASE, dict(x=8, hx=13, lean=.20, cv=6, head=(0, -58, .24), eye=1.15, brow=-1., mouth=1., aF=((-34, -28), (-46, -46)), aN=((32, -26), (46, -46)), sc=(-1.30, 43, 62), hair=-2.6, cat=4, toad=(4, -16, .5), king=(5, 0, .2, 1.), spread=1.02), dict(x=13, hx=17, lean=.27, cv=9, eye=.1, toad=(6, -26, 1.), hair=-3.2), dict(x=9, hx=9, lean=.08, cv=0, head=(-3, -58, .06), eye=.7, brow=.3, mouth=.4, aF=((-32, -22), (-46, -34)), aN=((33, -16), (48, -28)), sc=(-1.50, 43, 66), hair=1.4, cat=-3, toad=(3, -18, .5), king=(-3, 0, -.1, .8)), dict(x=5, hx=3, hip=49, lean=-.08, cv=-8, head=(-5, -58, -.05), eye=1., brow=1., mouth=0., aN=((33, -14), (47, -26)), hair=1., cat=2, toad=(0, 0, 0), king=(0, 1, 0, .4)), dict(x=2, hip=51, brow=.7, sc=(-1.58, 43, 69), hair=.3, cat=-1, aF=BASE['aF'], aN=BASE['aN']), dict(x=0, hx=4, hip=52, lean=-.05, cv=-7, brow=.3, eye=.8, head=BASE['head'], hair=0, cat=0), None)
def hurt(i): return idle(0) if i == 6 else figure(HT[i], t=i / 8, wisps=(.02 * i, 1. + .12 * max(0, 3 - i), 1.))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=6, hx=8, lean=.04, cv=0, hip=50, head=(-4, -59, -.04), eye=1.2, brow=-1., mouth=.8, hair=1.4, cat=-2, toad=(3, -10, .3), king=(0, 1, 0, 1.), spread=1.1, aF=((-32, -30), (-46, -46))), dict(x=4, hx=4, hip=40, spread=1.26, cv=-5, eye=.9, brow=-.4, mouth=0., king=(0, 4, 0, .8), toad=(0, 0, 0), hair=.6, sc=(-1.56, 43, 62)), dict(hip=30, spread=1.42, eye=.8, brow=0., aN=((32, -26), (44, -46)), king=(6, 6, .1, .5)), dict(hip=20, spread=1.55, eye=.7, brow=.2, head=(-4, -60, -.08), aN=((30, -34), (38, -58)), free=(34, 0, 0., 0.), hair=-.4), dict(hip=11, sink=0., free=(46, -2, .3, 0.), aN=((28, -38), (34, -66)), sc=(-1.52, 43, 50)), dict(hip=8, sink=14, free=(58, -3, .8, 0.), eye=.6, aN=((27, -40), (31, -72)), hair=-1.4), dict(sink=32, free=(66, -4, 1., .6), eye=.45, brow=.5, aN=((26, -42), (28, -76)), flat=.2, sc=(-1.48, 43, 40)), dict(sink=54, free=(70, -4, 1., -.6), flat=.55, tf=(26, -48, .1)), dict(sink=78, flat=.85, free=(72, -4, 1., .8), tf=(16, -30, .15)), dict(sink=106, flat=1., free=(74, -4, 1., -.8), tf=(6, -12, 0.)), dict(sink=130, free=(75, -4, 1., .8), croak=1.), dict(sink=150, free=(76, -4, 1., -.8), croak=.2), dict(croak=1., free=(76, -4, 1., .8)), dict(croak=.3))
def death(i):                                                       # with her chin up, all the way down. He could go now; he waits to see it
    f = figure(DT[min(i, len(DT) - 1)], t=i / 17, wisps=(.02 * i, 1. + .05 * i, max(0., 1. - .13 * max(0, i - 2))))
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), heavy=(heavy, 14), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, HEAVY_VOICE, LIGHT, BITS = 'hag', 'ironcentipede_rise', WISP, ROOT
