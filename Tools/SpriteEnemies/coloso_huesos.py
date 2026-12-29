"""El Osario: everybody who ever fell in this crypt, in one. They have agreed on a face; on nothing else. It hurts him, one by one."""
import kit; CANVAS = (444, 236, 266, 212); kit.canvas(*CANVAS)
from kit import *
BONE = ramp('27121c', '5b3430', '95643f', 'c89a5c', 'ecce93', 'fff4d2'); PIT = ramp('10060f', '231020', '3f2032', '603844'); STEEL = ramp('1a2032', '46546c', '8898ac', 'd6e0e6'); RAG = ramp('360a18', '861c2a', 'cf4438', 'f79a68'); WOOD = ramp('2a130f', '5c301c', '98602c', 'd2a052'); HAT = ramp('17123a', '342c78', '6458b4', 'a498e4')
SOUL = ramp('2c0e4c', '6d29a4', 'b95ae2', 'f3aeff', 'ffffff')
PALETTE = BONE + PIT + STEEL + RAG + WOOD + HAT
#  where each of the dead has found a place: x, y, size, turn, what he wears
CROWD = [(-6, -112, 7.6, -.35, 0), (7, -124, 8., -.15, 'witch'), (22, -132, 8.2, .1, 0), (38, -130, 8.2, .25, 'helm'), (52, -118, 8., .5, 0), (61, -103, 7.8, .7, 0), (66, -86, 7.8, .4, 'specs'), (67, -69, 7.6, .2, 0), (66, -52, 7.8, -.2, 0),
         (10, -108, 7.4, -.1, 0), (25, -116, 7.8, .2, 0), (41, -113, 7.8, .1, 0), (51, -99, 7.6, -.2, 0), (54, -82, 7.6, .3, 0), (55, -65, 7.6, 0., 'bow'), (53, -48, 7.6, .25, 0), (24, -99, 7.4, -.1, 0), (38, -96, 7.4, .2, 0), (11, -92, 7.6, .1, 0), (28, -82, 7.4, -.1, 0), (43, -79, 7.2, -.15, 0), (44, -62, 7.2, .15, 0), (42, -45, 7.2, -.1, 0)]
#  and those who are still on the floor, waiting for their turn (some of them have lost the rest)
FLOOR = [(-46, -8, 7.2, -.5, 0), (76, -9, 7.6, .4, 0), (60, -30, 7.6, -.3, 0), (-24, -11, 7.4, .3, 0), (44, -28, 7.4, .1, 0), (26, -24, 7.4, -.3, 0), (8, -20, 7.6, .2, 0), (-8, -9, 7.8, -.2, 'crown'), (62, -13, 8., .1, 0), (45, -11, 7.8, -.4, 0), (27, -8, 8., .3, 0), (10, -7, 7.2, -.1, 0)]
STICKS = [((-62, -3), (-34, -9), 2.6), ((70, -22), (92, -4), 2.6), ((-20, -20), (2, -27), 2.4), ((32, -34), (58, -38), 2.6), ((-36, -2), (-14, -3), 2.4), ((50, -3), (78, -2), 2.5), ((14, -30), (22, -12), 2.2)]
#  sq, lean: the whole heap; head: middle of the face, its turn; e1, w1: the great arm on the left and where its fist of skulls is, fist: how big; e2, w2, club: the other arm, and the angle of the thigh bone it swings
#  flow: how much of him has come loose (0..1), goal: into what shape ('wave' that breaks at fx, or 'heap'); core: the light they have in the middle; ay: which one is complaining (0..1 runs through the crowd); all_: how many of them shout
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., head=(-24., -92., 0.), jaw=.2, eyes=.9, brow=.2, look=0., e1=(-68., -76.), w1=(-74., -13.), fist=1.22, e2=(80., -88.), w2=(81., -106.), club=-1.05, hold=1, rag=0., flow=0., goal='wave', fx=-150., core=.75, ay=-1., all_=0., hop=0., ring=0., spin=0., t=0., rest=0., bits=())
def skull(f, x, y, r, rot=0., mouth=0., lo=0., turn=-.3, lit=0., shut=0.):   # one of them. mouth: 0 shut .. 1 it shouts
    R = int(r * 2.3) + 2; q = (slice(max(0, int(y) - R), max(0, min(H, int(y) + R))), slice(max(0, int(x) - R), max(0, min(W, int(x) + R)))); dx, dy = X[q] - x, Y[q] - y
    if not dx.size: return
    c, s = math.cos(rot), math.sin(rot); u, v = (dx * c + dy * s) / r, (-dx * s + dy * c) / r; lj = 1.22 + .42 * mouth; m = (u * u + ((v + .10) / 1.) ** 2 < 1) | (np.abs(u - turn * .3) < .66 - .16 * np.clip(v - .5, 0, 1)) & (v > .3) & (v < lj)
    k = np.zeros_like(m); k[1:] |= m[:-1]; k[:-1] |= m[1:]; k[:, 1:] |= m[:, :-1]; k[:, :-1] |= m[:, 1:]; k &= ~m & f.solid[q]; rgb, sol, li, lt = f.rgb[q], f.solid[q], f.lit[q], f.light[q]; rgb[k] = BONE[0]; li[k | m] = False
    nz = np.sqrt(np.clip(1 - u * u - (v * .72) ** 2, 0, 1)); val = np.clip(.26 + .60 * (dx / r * LX + np.clip(dy / r, -1, 1) * LY + nz * LZ) + lo - .10 * (v > .55), 0, .999); n = len(BONE); i = np.clip(np.floor(val * n + (BAYER[q] - .5) * .5), 0, n - 1).astype(int); rgb[m] = np.array(BONE, np.uint8)[i[m]]; sol |= m
    a = turn * .42; e = np.zeros_like(m); dark = PIT[0]
    for sd in (-1, 1): g = ((u - a - sd * .40) / (.27 + .03 * sd * (a < 0))) ** 2 + ((v - .12) / .31) ** 2 < 1; g &= m; e |= g if shut < .5 else g & (np.abs(v - .22) < .10)
    rgb[e] = dark; rgb[m & (np.abs(u - a - turn * .1) < .13) & (v > .46) & (v < .68)] = BONE[0]
    if mouth > .25: rgb[m & (((u - a * .8) / .36) ** 2 + ((v - 1.04 - .10 * mouth) / (.13 + .22 * mouth)) ** 2 < 1)] = dark
    else: g = m & (v > .86) & (v < 1.12); rgb[g & (np.abs(v - .98) < .07)] = BONE[0]; rgb[g & (np.floor((u - a) * r / 1.0) % 2 == 0)] = BONE[1]
    if lit > .05: h = np.zeros_like(u); [np.maximum(h, 1.1 - np.hypot(u - a - sd * .40, v - .16) / .34, out=h) for sd in (-1, 1)]; g = e & (h > .15); z = np.clip((h * 5 * lit).astype(int), 1, 4); lt[g] = np.array(SOUL, np.uint8)[z[g]]; li |= g
def bone(f, a, b, w, lo=0., tone=BONE):                              # a long one: shaft and the two knobs of each end
    x0, x1, y0, y1 = min(a[0], b[0]) - 3 * w, max(a[0], b[0]) + 3 * w, min(a[1], b[1]) - 3 * w, max(a[1], b[1]) + 3 * w; q = (slice(max(0, int(y0)), max(0, min(H, int(y1) + 1))), slice(max(0, int(x0)), max(0, min(W, int(x1) + 1)))); x, y = X[q], Y[q]
    if not x.size: return
    L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; ux, uy = (b[0] - a[0]) / L, (b[1] - a[1]) / L; t, s = (x - a[0]) * ux + (y - a[1]) * uy, -(x - a[0]) * uy + (y - a[1]) * ux; wd = w * (.72 + .5 * np.clip(np.abs(t / L - .5) * 2, 0, 1) ** 3); m = (t > 0) & (t < L) & (np.abs(s) < wd); d = s / wd; ax = np.zeros_like(d)
    for e, sg in ((0, -1), (L, 1)):
        for z in (-.78, .78): g = np.hypot(t - e - sg * w * .1, s - z * w) < w * 1.02; d = np.where(g, (s - z * w) / w * .8 + z * .2, d); ax = np.where(g, (t - e) / w * .7, ax); m |= g
    nx, ny = d * -uy + ax * ux, d * ux + ax * uy; k = np.zeros_like(m); k[1:] |= m[:-1]; k[:-1] |= m[1:]; k[:, 1:] |= m[:, :-1]; k[:, :-1] |= m[:, 1:]; k &= ~m & f.solid[q]; rgb = f.rgb[q]; rgb[k] = tone[0]; f.lit[q][k | m] = False
    val = np.clip(.30 + .62 * (nx * LX + ny * LY + np.sqrt(np.clip(1 - nx * nx - ny * ny, 0, 1)) * LZ) + lo, 0, .999); n = len(tone); i = np.clip(np.floor(val * n + (BAYER[q] - .5) * .5), 0, n - 1).astype(int); rgb[m] = np.array(tone, np.uint8)[i[m]]; f.solid[q][m] = True
def crest(u): return float(np.interp(u, (0, .04, .10, .18, .30, .50, .78, 1), (6, 56, 104, 122, 108, 64, 28, 6)))
def mound(x): return max(4., 46 * (1 - min(1, abs(x - 6) / 98) ** 1.7))
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at0 = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], 130., .05); at = lambda q: at0(q); P = lambda *L: [at(q) for q in L]; fl, t, core = p['flow'], p['t'], p['core']; N = [0]; wave = p['goal'] == 'wave'
    def adrift(c, dl=0.):                                         # where a piece is when he comes apart, and how much it has turned
        N[0] += 1; n = N[0]; h1, h2, h3 = (n * .618034) % 1, (n * .7548 + .2) % 1, (n * .5698 + .4) % 1; k = ease((fl * 1.5 - .5 * h3))
        if fl <= 0: return c, 0.
        if wave: u = h1; v = h2 ** .75; g = (CX + p['fx'] + 150 * u - 20 * max(0, 1 - u * 3.4) * v ** 2, GROUND - 7 - max(0, crest(u) - 10) * v)
        else: u = -84 + 176 * h1; g = (CX + p['x'] + u, GROUND - 6 - max(0, mound(u) - 9) * h2 ** .7)
        a = math.sin(k * math.pi) * 14 * (1 if wave else .6); return (c[0] + (g[0] - c[0]) * k, c[1] + (g[1] - c[1]) * k - a), k * (h2 - .5) * (7 if wave else 5.4) + (p['spin'] * (h3 - .3) if wave else 0)
    def mate(q, i, base=0., floor=False):                          # one of the crowd, with what he was wearing
        x, y, r, a, hat = q; c, tw = adrift(at((x, y)) if not floor else (CX + p['x'] * .8 + x, GROUND + y)); n = len(CROWD); w = max(0., 1 - abs(((p['ay'] * 1.3 - .15) - i / n)) * 7) if p['ay'] >= 0 else 0.; w = max(w, p['all_'] * (.6 + .4 * math.sin(i * 2.1 + t * tau * 3)))
        z = base + .17 * ((-x * .5 - y) / 130 - .42) * (0 if fl > .5 else 1); rot = a + tw + .10 * w * math.sin(i); u = (c[0], c[1] - 1.5 * w); skull(f, u[0], u[1], r, rot, w * (1 - p['rest']), z, -.5 if x < 30 else -.25, w if not p['rest'] else 0, 1. if p['rest'] > .5 and i % 3 else 0.); co, s = math.cos(rot), math.sin(rot); K = lambda *L: [(u[0] + (g[0] * co - g[1] * s) * r, u[1] + (g[0] * s + g[1] * co) * r) + tuple(g[2:]) for g in L]
        if hat == 'helm': f.form(K((-1.12, .0), (-1.02, -.7), (-.4, -1.24), (.4, -1.24), (1.02, -.7), (1.12, .0), (0, -.24)), STEEL, 4, .10); f.limb(K((-1.2, .02), (0, -.24), (1.2, .02)), (1.2, 1.3, 1.2), STEEL, .2, n=20); f.slab(K((-.36, -.2), (-.08, -.2), (-.12, .5), (-.32, .5)), STEEL, .8); g = .25 * p['rag']; f.form(K((-.1, -1.2), (.1, -2.1), (1., -2.5), (1.9 + g, -1.9), (2.2 + g, -1.), (1.5, -1.5), (.7, -1.5), (.3, -1.15)), RAG, 3, .06)
        elif hat == 'witch': g = .3 * p['rag']; f.form(K((-1.9, -.42), (-.9, -.85), (.7, -.85), (1.8, -.5), (.6, -.36), (-.7, -.3)), HAT, 2, .10); f.form(K((-.95, -.72), (-.5, -1.8), (.2, -2.5), (1.3 + g, -2.7, 1), (.7, -2.1), (.72, -1.4), (.85, -.76)), HAT, 4, .02); f.limb(K((-.9, -.86), (0, -.72), (.8, -.88)), (1.1, 1.2, 1.1), RAG, .1, n=20)
        elif hat == 'crown': f.form(K((-.95, -.62), (-1.15, -1.55, 1), (-.52, -1.12), (-.05, -1.75, 1), (.45, -1.14), (1.1, -1.6, 1), (.92, -.6), (0, -.44)), WOOD, 2, .34); [f.flat(np.hypot(X - K((g, -.78))[0][0], Y - K((g, -.78))[0][1]) < 1., RAG[2]) for g in (-.5, .4)]
        elif hat == 'specs': [f.flat(np.abs(np.hypot(X - K((g, .12))[0][0], Y - K((g, .12))[0][1]) - 3.1) < .62, STEEL[3]) for g in (-.52, .30)]
        elif hat == 'bow': f.form(K((-.1, -.95), (-1., -1.5, 1), (-.95, -.5, 1), (-.1, -.85), (.8, -.5, 1), (.85, -1.5, 1)), RAG, 2, .16)
    def stick(a, b, w, lo=0.):
        c = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); d, tw = adrift(c); co, s = math.cos(tw), math.sin(tw); T = lambda q: (d[0] + (q[0] - c[0]) * co - (q[1] - c[1]) * s, d[1] + (q[0] - c[0]) * s + (q[1] - c[1]) * co); bone(f, T(a), T(b), w, lo)
    # ---- the arm that swings a thigh, behind him
    s2, e2, w2 = at((50, -100)), at(p['e2']), at(p['w2']); a = p['club']
    def club():
        if p['hold']: c, s = math.cos(a), math.sin(a); stick((w2[0] - c * 20, w2[1] - s * 20), (w2[0] + c * 40, w2[1] + s * 40), 5., .02)
    def armb(u, v, w, n, lo):                                      # arms are tied bundles: nobody had one of that size
        L = math.hypot(v[0] - u[0], v[1] - u[1]) or 1; nx, ny = -(v[1] - u[1]) / L, (v[0] - u[0]) / L
        if fl < .15: f.limb([u, ((u[0] + v[0]) / 2, (u[1] + v[1]) / 2), v], (n * w * .7, n * w * .8, n * w * .7), PIT, -.1, n=16)
        [stick((u[0] + nx * k, u[1] + ny * k), (v[0] + nx * k, v[1] + ny * k), w, lo - .05 * j) for j, k in enumerate([(i - (n - 1) / 2) * w * 2. for i in range(n)][::-1])]
        if fl < .3: m = ((u[0] + v[0]) / 2, (u[1] + v[1]) / 2); g = n * w * .93; f.limb([(m[0] - nx * g, m[1] - ny * g), (m[0] + (v[0] - u[0]) * .07, m[1] + (v[1] - u[1]) * .07), (m[0] + nx * g, m[1] + ny * g)], (2.2, 2.8, 2.2), RAG, .04, lambda q, d: .2 * (np.sin(q * 26) > .2), n=24)
    armb(s2, e2, 3.2, 3, -.10); club(); armb(e2, w2, 3., 2, -.06); mate((0, 0, 0, 0, 0), 0) if False else None
    c, tw = adrift(e2); skull(f, c[0], c[1], 7.4, .5 + tw, 0, -.06, -.2)
    c, tw = adrift(w2); skull(f, c[0], c[1], 7.6, -.2 + tw, .5 * p['all_'], .0, -.4)
    if p['hold'] and fl < .3:
        for k in range(4): b = a + 1.57; q0 = (w2[0] + math.cos(a) * (k * 4 - 6) - math.cos(b) * 7, w2[1] + math.sin(a) * (k * 4 - 6) - math.sin(b) * 7); f.limb([q0, (q0[0] + math.cos(b) * 7 - math.cos(a) * .5, q0[1] + math.sin(b) * 7), (q0[0] + math.cos(b) * 13, q0[1] + math.sin(b) * 13)], (1.7, 1.9, 1.1), BONE, .06, n=16)
    # ---- the dark between them
    tr = P((-22, -14), (-30, -46), (-24, -78), (-12, -106), (6, -122), (26, -130), (46, -122), (61, -102), (67, -74), (66, -44), (72, -14), (30, 2)); hp = [(CX + p['x'] * .8 + u, GROUND + v) for u, v in ((-66, 2), (-54, -8), (-38, -11), (-14, -22), (10, -27), (36, -34), (62, -30), (78, -13), (92, 2), (10, 2))]
    if fl > 0:
        k = ease(fl); U = [CX + p['fx'] + 150 * u for u in (1, .84, .66, .5, .38, .28, .2, .13, .06, .0, .3, .8)] if wave else [CX + p['x'] + v for v in (92, 78, 60, 42, 26, 8, -10, -28, -46, -64, -30, 60)]; V = [(GROUND + 2 if j > 9 else GROUND - (crest((x - CX - p['fx']) / 150) - 6 if wave else mound(x - CX - p['x']) - 5)) for j, x in enumerate(U)]; tg = list(zip(U, V))[::-1]; tg = tg[2:] + tg[:2]; tr = [(q[0] + (g[0] - q[0]) * k, q[1] + (g[1] - q[1]) * k) for q, g in zip(tr, tg)]; hp = [(q[0] + ((CX + p['fx'] + 75 if wave else CX + p['x']) + (q[0] - CX - p['x'] * .8) * .85 - q[0]) * k, q[1]) for q in hp]
    f.form(hp, PIT, 8, .0, .3, 4); f.form(tr, PIT, 12, -.06, .3, 2)
    # what somebody left in his back
    if fl < .3: q0, q1 = P((44, -118), (70, -146)); L = math.hypot(q1[0] - q0[0], q1[1] - q0[1]); ux, uy = (q1[0] - q0[0]) / L, (q1[1] - q0[1]) / L; S = lambda i, j: (q0[0] + ux * i - uy * j, q0[1] + uy * i + ux * j); f.slab([S(0, -2.6), S(22, -2.6), S(22, 2.6), S(0, 2.6)], STEEL, .72); f.stroke([S(0, 0), S(21, 0)], STEEL[1], .5); f.limb([S(21, -8), S(22, 0), S(21, 8)], (1.7, 2., 1.7), WOOD, .16, n=20); f.limb([S(23, 0), S(31, 0)], (1.7, 1.7), RAG, .0, lambda q, d: .2 * (np.sin(q * 20) > 0), n=14); q = S(33, 0); f.orb(q[0], q[1], 2.4, 2.4, WOOD, .2)
    for i in list(range(9)) + list(range(9, len(CROWD))): mate(CROWD[i], i, .02)
    # ---- the chest of one of the big ones: a cage, and the light all of them share
    if fl < .35:
        cv = ring(P((-20, -70), (-6, -78), (16, -78), (32, -66), (36, -46), (30, -28), (8, -22), (-14, -26), (-24, -44))); f.part(cv, PIT, .05); z = at((4, -48)); d = np.hypot((X - z[0]) / 25, (Y - z[1]) / 24); f.glow(np.where(cv, np.clip((min(core, 1.) * .86 - d * .60 + .20 * (noise(X * .14, Y * .14 + t * 0, 6 + int(t * 8) % 8) - .5)), 0, 1), 0), SOUL)
        for k, a0 in enumerate((0., 2.1, 4.2)): b = a0 + tau * t; y = z[1] + 7 * math.sin(b); x = z[0] + 13 * math.cos(b); f.glow(np.where(cv, tongue(x, y + 5, 12 + 7 * core, 3.8, 3 * math.cos(b), t * 3 + k * .3) * min(1, .5 + core), 0) * (~(f.lit & (f.light[..., 1] > 200))), SOUL)
        for k in range(5):                                          # ribs, from the spine round to the front, open in the middle
            v = -72 + k * 10.4; wx = (24, 29, 31, 29, 24)[k]; f.limb(P((9, v - 4), (9 - wx * .72, v - 3.4), (9 - wx * 1.05, v + 4), (9 - wx * .86, v + 11), (9 - wx * .36, v + 13.4)), (2.6, 2.7, 2.6, 2.2, 1.5), BONE, .10, n=30); f.limb(P((9, v - 4), (9 + wx * .62, v - 3.4), (9 + wx * .94, v + 4), (9 + wx * .78, v + 11), (9 + wx * .40, v + 13.4)), (2.6, 2.6, 2.5, 2.1, 1.4), BONE, -.10, n=30)
        for k in range(6): q = at((9, -76 + k * 9.6)); f.form([(q[0] - 5, q[1] - 2.6), (q[0], q[1] - 4), (q[0] + 5, q[1] - 2.6), (q[0] + 3.6, q[1] + 3.4), (q[0] - 3.6, q[1] + 3.4)], BONE, 3, .06)
    # ---- the ones on the floor
    for q0, q1, w in STICKS[:3]: stick((CX + p['x'] * .8 + q0[0], GROUND + q0[1]), (CX + p['x'] * .8 + q1[0], GROUND + q1[1]), w, -.06)
    for i, q in enumerate(FLOOR):
        q = (q[0], q[1] - (p['hop'] * 9 if i == 7 else 0), q[2], q[3] + (p['hop'] * .4 if i == 7 else 0), q[4]); mate(q, len(CROWD) + i * .6, .0, True)
    for q0, q1, w in STICKS[3:]: stick((CX + p['x'] * .8 + q0[0], GROUND + q0[1]), (CX + p['x'] * .8 + q1[0], GROUND + q1[1]), w, -.02)
    if fl > .3:                                                    # and the ones that were under the floor come too
        for n in range(34):
            h1, h2, h3 = (n * .618034 + .11) % 1, (n * .7548 + .37) % 1, (n * .5698) % 1; k = ease((fl - .3) * 2.2 - .5 * h3)
            if k < .1: N[0] += 1; continue
            c, tw = adrift((CX + (p['fx'] if wave else p['x'] - 80) + 150 * h1, GROUND + 12)); (skull(f, c[0], c[1], 6.4 + 1.6 * h3, tw + h2 * 4, p['all_'] * h3, -.04 + .08 * h2, -.4, p['all_'] * .9, 1. if p['rest'] > .5 else 0) if n % 3 else bone(f, (c[0] - 9 * math.cos(tw + n), c[1] - 9 * math.sin(tw + n)), (c[0] + 9 * math.cos(tw + n), c[1] + 9 * math.sin(tw + n)), 2.5, .0))
    # ---- the great arm
    s1, e1, w1 = at((-18, -100)), at(p['e1']), at(p['w1'])
    def shield():                                                  # somebody's shield, for an elbow
        c, tw = adrift(e1); q = c; R, R2 = 14.6, 13.8; f.orb(q[0], q[1], R, R2, RAG, .04, 0, .1); d = np.hypot((X - q[0]) / R, (Y - q[1]) / R2); u, v = X - q[0], Y - q[1]; c_, s_ = math.cos(.5 + tw), math.sin(.5 + tw); u, v = u * c_ + v * s_, -u * s_ + v * c_; lit = np.clip(.66 - .5 * ((X - q[0]) + (Y - q[1])) / 28, 0, 1)
        f.ink((d < .80) & ((u > 0) ^ (v > 0)), WOOD, lit); f.ink((d < 1) & (d > .78), STEEL, lit); f.flat((d < .78) & (d > .70), PIT[0]); f.orb(q[0] - .6, q[1] - .6, 4.6, 4.6, STEEL, .16); [f.flat(np.hypot(X - q[0] - 12.8 * math.cos(b), Y - q[1] - 12.1 * math.sin(b)) < .8, STEEL[0]) for b in np.arange(0, tau, .9)]; f.stroke([(q[0] + 3, q[1] - 9), (q[0] + 6, q[1] - 4), (q[0] + 5, q[1] + 1)], PIT[0], .6)
    def cape():
        g = p['rag']; f.form(P((-6, -112), (-20, -112), (-34, -100), (-44 - 2 * g, -80), (-50 - 5 * g, -58) , (-44 - 6 * g, -50, 1), (-40 - 5 * g, -58), (-36 - 5 * g, -44, 1), (-31 - 4 * g, -56), (-27 - 3 * g, -47, 1), (-22, -62), (-10, -84)), RAG, 5, -.06, add=.12 * np.sin((X - CX) * .5 + (Y - GROUND) * .12)) if fl < .2 else None
    cape(); armb(s1, e1, 4.4, 4, .02); armb(e1, w1, 4.5, 4, .05); shield()
    a = math.atan2(w1[1] - e1[1], w1[0] - e1[0]); k = p['fist']; co, s = math.cos(a - 1.571), math.sin(a - 1.571); K = lambda u, v: (w1[0] + (u * co - v * s) * k, w1[1] + (u * s + v * co) * k); lowest = min(0, GROUND - 5 - max(K(u, v)[1] for u, v in ((-12, 8), (0, 12), (12, 8))) - 6 * k * .8)
    for n, (u, v, r, b) in enumerate(((-11, -5, 7.4, .3), (11, -5, 7.4, -.3), (0, -8, 7.4, 0), (-12, 7, 7.6, .5), (12, 7, 7.6, -.4), (0, 9, 8.4, .1), (0, 0, 7.4, -.2))): q = K(u, v); c, tw = adrift((q[0], q[1] + lowest)); skull(f, c[0], c[1], r * k, b + tw, p['all_'] * (.5 + .5 * math.sin(n * 2)), .06, -.35, p['all_'] * .8)
    # ---- the face they all agreed on: a skull made out of skulls
    hx_, hy_, hr = p['head']; o = at((hx_, hy_)); co, s = math.cos(hr), math.sin(hr); Q = lambda *L: [(o[0] + q[0] * co - q[1] * s, min(GROUND + .8, o[1] + q[0] * s + q[1] * co)) + tuple(q[2:]) for q in L]; j = p['jaw'] * 13; b = p['brow'] * 3.4
    if fl < .2: [f.orb(*P((-8 + 7 * k, -84 + 3 * k))[0], 6, 5.4, BONE, -.16) for k in range(3)]
    f.form(Q((-21, 7), (-20, 18 + j), (-12, 28 + j), (0, 31 + j), (12, 28 + j), (21, 18 + j), (22, 6), (0, 10)), PIT, 5, -.04)
    if j > 2: m = ring(Q((-16, 14), (-14, 20 + j * .8), (-6, 24 + j), (6, 24 + j), (14, 20 + j * .8), (17, 14))); f.flat(m, PIT[0]); z = Q((0, 18 + j * .5))[0]; f.glow(np.where(m, np.clip(min(core, 1.1) * .74 + .16 - np.hypot((X - z[0]) / 14, (Y - z[1] - 2) / (3 + j * .62)) * .62 + .16 * (noise(X * .2, Y * .2 - t * 9, 3) - .5), 0, 1) * min(1, j / 5), 0), SOUL)
    for sd in (1, -1): f.limb(Q((sd * 20, 6), (sd * 20.4, 15 + j * .8), (sd * 14, 24 + j), (0, 28.6 + j)), (3.6, 3.8, 4., 4.4), BONE, .06 if sd < 0 else -.08, n=30)
    for k in range(7): u = -11 + 3.7 * k; v = 24 + j - .10 * u * u * .22; f.slab(Q((u - 1.5, v + 2), (u + 1.5, v + 2), (u + 1.1, v - 4.6 - .8 * (k % 2)), (u - 1.1, v - 4.6 - .8 * (k % 2))), BONE, .86 - .05 * k, line=BONE[0])
    f.form(Q((-23, 0), (-22, -14), (-11, -25), (3, -27), (16, -22), (24, -10), (23, 3), (17, 11), (12, 17), (-13, 17), (-18, 10)), PIT, 7, .02)
    f.form(Q((-15, 8), (-8, 6), (0, 9), (8, 6), (16, 8), (13, 18), (-13, 18)), BONE, 4, .0, .1)
    for i, (u, v, r, a_) in enumerate(((-19, -11, 6., -.7), (20, -11, 6., .7), (-11, -20, 6.4, -.35), (12, -20, 6.4, .35), (0, -23, 6.8, 0.), (.6, -10, 6.2, 0.))): q = Q((u, v))[0]; w = p['all_']; skull(f, q[0], q[1], r, a_ + hr, w * .8, .12 - .10 * (u > 5), -.4, w)
    for u, w, sl in ((-10.4, 7.2, .4), (10., 7.6, -.35)):
        q = Q((u, 2.6))[0]; m = ((X - q[0]) / w) ** 2 + ((Y - q[1]) / 7.) ** 2 < 1; f.part(m, PIT, .0); f.eye(q[0], q[1] + .5, w - 1.6, 5.4, SOUL, p['eyes'], sl * (.6 + p['brow']) + hr * .6, PIT[0], look=(-1.4 + p['look'], .4), cut=m, k=1.); g = (np.abs(X - q[0] + 1.6 - p['look']) < 1.) & (np.abs(Y - q[1] - .8) < 2.2); f.flat(g & m & (p['eyes'] > .3), PIT[0])
    m = ring(Q((-4, 13.6), (-1.4, 7), (0, 9), (1.4, 7), (4, 13.6), (0, 12.6))); f.flat(m, PIT[0])
    q = Q((-22, 7.6), (-9, 12), (21, 7.6), (9, 12)); bone(f, q[0], q[1], 2.4, .06); bone(f, q[2], q[3], 2.4, -.04)
    q = Q((-24, -6 - b), (-2, -2.4 + b), (2, -2.4 + b), (24, -7 - b)); bone(f, q[2], q[3], 3., .02); bone(f, q[0], q[1], 3., .14)
    for k in range(8): u = -11.6 + 3.4 * k; f.slab(Q((u - 1.6, 15), (u + 1.6, 15), (u + 1.3, 20.6 + .8 * (k % 2)), (u - 1.3, 20.6 + .8 * (k % 2))), BONE, .95 - .06 * k, line=BONE[0])
    # what flies around him when they put themselves together
    if p['ring'] > 0:
        for k in range(9): b_ = p['spin'] + k * tau / 9; r_ = 96 * p['ring'] + 5 * (k % 3); q = (CX + p['x'] + 6 + math.cos(b_) * r_, GROUND - 74 + math.sin(b_) * r_ * .78); (skull(f, q[0], min(GROUND - 7, q[1]), 6.4, b_ * 2, .8, .06, -.3, 1.) if k % 3 == 0 else bone(f, (q[0] - math.cos(b_ * 2) * 9, min(GROUND - 3, q[1] - math.sin(b_ * 2) * 9)), (q[0] + math.cos(b_ * 2) * 9, min(GROUND - 3, q[1] + math.sin(b_ * 2) * 9)), 2.4, .04))
    for x, y, r, a in p['bits']:
        if r > 4: skull(f, CX + x, min(GROUND - r * 1.05, GROUND + y), r, a, .9, .04, -.3, .7)
        else: x, y = CX + x, min(GROUND - r, GROUND + y); bone(f, (x - math.cos(a) * 8, y - math.sin(a) * 8), (x + math.cos(a) * 8, y + math.sin(a) * 8), r, .04)
    f.p = p; return f
def fig(d, **kw): return figure(**{**d, **kw})
def idle(i):
    t, b, l, l2, l3 = sway(i); return figure(t=t, sq=1 + .013 * b, wide=1 - .006 * b, lean=1.4 * l, head=(-24 - .8 * l2, -92 + 1.2 * l2, .03 * l2), e1=(-68 - .5 * l, -76 - 1. * b), e2=(80 + .6 * l, -88 - .8 * l), w2=(81 + .8 * l2, -106 - 1.4 * l2), club=-1.05 + .05 * l3, jaw=.2 + .10 * max(0, l), eyes={10: .5, 11: .1, 12: .6}.get(i, .9), rag=l3, core=.75 + .14 * b, ay=t, hop=max(0, math.sin(tau * 2 * t)) * (.5 < t < 1.), look=.4 * l3)
AT = steps(BASE, None, dict(lean=6, sq=.97, head=(-22, -90, .06), brow=.6, e1=(-60, -84), w1=(-68, -38), club=-1.25, w2=(83, -100), rag=-.6, all_=.0), dict(lean=13, sq=.96, wide=1.02, head=(-20, -88, .12), brow=.9, jaw=.4, e1=(-58, -110), w1=(-68, -136), e2=(78, -78), w2=(88, -88), club=-.7, rag=-1.4), dict(x=3, lean=19, sq=.95, wide=1.03, head=(-18, -87, .16), jaw=.7, eyes=1.1, e1=(-46, -126), w1=(-34, -160), e2=(80, -72), w2=(92, -78), club=-.4, rag=-1.8, all_=.5),
    dict(x=-14, lean=-12, sq=1.04, wide=.98, head=(-29, -91, -.08), jaw=1., eyes=1.2, brow=1.2, e1=(-78, -108), w1=(-112, -112), fist=1.32, e2=(78, -96), w2=(88, -114), club=-.9, rag=2., all_=.8), dict(x=-26, lean=-25, sq=.92, wide=1.04, head=(-32, -84, -.14), jaw=1.25, e1=(-76, -64), w1=(-116, -20), fist=1.5, e2=(74, -104), w2=(86, -128), club=-1.4, rag=2.4, all_=1., core=1.1, bits=((-168, -44, 6.4, .8), (-150, -70, 6.4, -1.), (-122, -76, 2.6, .5), (-186, -22, 2.6, 1.2))), dict(x=-25, lean=-22, sq=.93, head=(-31, -85, -.10), jaw=.9, w1=(-115, -18), club=-1.2, all_=.6, rag=.6, bits=((-190, -20, 6.4, 1.8), (-166, -40, 6.4, -2.), (-118, -44, 2.6, 1.8), (-202, -4, 2.6, 2.))),
    dict(x=-17, lean=-12, sq=.97, wide=1.02, head=(-28, -88, -.05), jaw=.5, eyes=1., brow=.7, e1=(-74, -78), w1=(-104, -30), fist=1.36, e2=(79, -92), w2=(84, -110), club=-1.05, all_=.2, core=.8, rag=-1., bits=((-204, -4, 6.4, 2.6), (-182, -4, 6.4, -2.6))), dict(x=-8, lean=-4, sq=1., wide=1., head=(-25, -91, 0.), jaw=.3, e1=(-70, -80), w1=(-88, -34), fist=1.26, all_=0., rag=-.6, bits=((-210, -4, 6.4, 3.),)), dict(x=-2, lean=1, brow=.3, eyes=.9, jaw=.2, e1=(-68, -77), w1=(-77, -21), fist=1.22, head=(-24, -92, .01), rag=.2, bits=()))
def attack(i):                                                      # a handful of skulls; the hand too
    f = idle(0) if i == 0 else fig(AT[i], t=i / 10)
    if i == 4: sweep(f, CX - 34, GROUND - 86, 112, 5.2, 3.3, 24, .9, SOUL)
    if i == 5: sweep(f, CX - 34, GROUND - 86, 112, 4.0, 2.7, 14, .5, SOUL); f.glow(blast(CX - 142, GROUND - 14, 34, 1., 3, .8) * (~f.solid), SOUL); dust(f, CX - 142, GROUND - 1, 11, 34, 1.3, 2)
    if i == 6: dust(f, CX - 142, GROUND - 2, 10, 42, .9, 2)
    return f
HV = steps(BASE, None, dict(lean=3, sq=.95, wide=1.03, all_=.4, brow=.7, eyes=1., head=(-23, -90, -.04), jaw=.3), dict(lean=9, sq=.88, wide=1.07, all_=.6, brow=1., head=(-20, -88, .10), e1=(-66, -70), w1=(-68, -14), e2=(82, -78), w2=(88, -92), club=-.7, rag=-1.), dict(lean=11, sq=1.04, wide=.99, all_=.8, jaw=.8, eyes=1.2, head=(-19, -93, .12), e1=(-62, -118), w1=(-74, -146), e2=(80, -112), w2=(92, -130), club=-1.3, core=1., rag=1.), dict(lean=14, sq=1.10, wide=.97, all_=1., jaw=1.3, eyes=1.4, brow=1.3, head=(-17, -96, .18), w1=(-70, -156), club=-1.6, core=1.3, rag=1.6),
    dict(x=-14, lean=-16, sq=1.02, wide=1.02, head=(-34, -96, -.12), flow=.22, fx=-96., e1=(-86, -110), w1=(-112, -120), e2=(74, -118), w2=(80, -140), club=-1.7), dict(x=-10, lean=-10, flow=.62, fx=-120., head=(-74, -116, -.28), jaw=1.4, spin=1.), dict(x=0, lean=0, sq=1., wide=1., flow=1., fx=-150., head=(-122, -112, -.36), spin=2.), dict(fx=-186., head=(-160, -74, -.6), spin=3.4, bits=((-196, -96, 6.4, 1.), (-172, -128, 6.4, 2.), (-140, -136, 2.8, .6), (-112, -122, 6.4, 3.), (-84, -104, 2.8, 2.), (-206, -60, 2.8, 1.4), (-60, -80, 6.4, 1.6))),
    dict(goal='heap', x=-104, flow=1., head=(-16, -40, -.18), jaw=1., spin=0., all_=.8, bits=((-206, -40, 6.4, 1.6), (-186, -70, 6.4, 2.6), (-138, -90, 2.8, 1.2), (-96, -78, 6.4, 3.6), (-66, -58, 2.8, 2.6), (-40, -30, 6.4, 2.2))), dict(x=-100, head=(-14, -42, 0.), jaw=.3, all_=.3, core=.8, bits=((-212, -4, 6.4, 2.), (-196, -4, 6.4, 3.), (-30, -4, 6.4, 2.6))), dict(x=-76, head=(-18, -50, .08), jaw=.4, flow=.96, all_=.6, bits=()), dict(x=-46, head=(-22, -64, .05), flow=.78, sq=.92, e1=BASE['e1'], w1=BASE['w1'], e2=BASE['e2'], w2=BASE['w2'], club=-1.05), dict(x=-20, head=(-24, -82, 0.), flow=.45, sq=.94, brow=.6, eyes=1.1), dict(x=-6, head=(-24, -92, -.03), flow=.18, sq=1.03, jaw=.5, all_=.3), dict(x=-1, head=(-24, -92, .02), flow=0., sq=1.02, jaw=.25, all_=0., brow=.3, eyes=.9, core=.75))
def heavy(i):                                                       # all of them at once
    if i == 0: return idle(0)
    f = fig(HV[i], t=i / 16)
    if 5 <= i <= 7: x = CX + HV[i]['fx']; dust(f, x + 20, GROUND, 8, 26, .9, i)
    if i == 8: f.glow(blast(CX - 172, GROUND - 24, 62, 1., 5, .8) * (~f.solid) * (Y < GROUND), SOUL); dust(f, CX - 160, GROUND, 14, 60, 1.4, 3)
    if i in (9, 10): dust(f, CX - 120, GROUND - 2, 14, 84 + 8 * (i - 9), 1.2 - .6 * (i - 9), 3)
    if 6 <= i <= 9:                                                # the light they had inside runs out between them
        x = CX + (HV[i]['fx'] if i < 9 else -170); hot = np.zeros((H, W))
        for k in range(7): hot = np.maximum(hot, tongue(x + 34 + k * 17 + 4 * math.sin(i + k), GROUND - (126, 122, 108, 88, 66, 48, 34)[k] * (1 if i < 9 else .4) - 5 * (k % 2), 17, 4.6, 5 * math.sin(i + k), i * .3 + k * .2, 5) * .95)
        f.glow(np.where(f.solid, 0, hot), SOUL)
    return f
CT = steps(BASE, None, dict(sq=.96, wide=1.02, head=(-23, -88, -.06), eyes=.4, brow=-.4, all_=.0, core=.6, ay=.3), dict(sq=.90, wide=1.05, head=(-22, -86, -.10), eyes=.2, jaw=.1, e1=(-64, -70), w1=(-66, -17), e2=(78, -80), w2=(82, -96), club=-.9, ring=1.34, spin=.2, core=.8), dict(sq=.92, eyes=.7, ring=1.22, spin=.9, core=1., all_=.3, brow=.4), dict(sq=.97, wide=1.03, ring=1.04, spin=1.8, eyes=1., core=1.1, all_=.5, jaw=.4, head=(-23, -90, 0)), dict(sq=1.03, wide=1.03, ring=.84, spin=2.9, eyes=1.2, all_=.8, jaw=.7, core=1.2, e1=(-72, -84), w1=(-84, -44)), dict(sq=1.09, wide=1.04, ring=.62, spin=4.2, all_=1., jaw=1., core=1.35, eyes=1.4, brow=1., e1=(-78, -92), w1=(-100, -66), fist=1.32, e2=(88, -98), w2=(98, -116), club=-1.1), dict(sq=1.14, wide=1.06, ring=0., jaw=1.3, core=1.5, w1=(-108, -72), e1=(-82, -96), w2=(102, -120), rag=2.), dict(sq=1.12, jaw=1.1, rag=-1.), dict(sq=1.06, wide=1.03, jaw=.6, all_=.4, core=1.1, eyes=1.1, brow=.6, e1=(-74, -86), w1=(-88, -40), fist=1.26, e2=(83, -92), w2=(88, -110), rag=.6), dict(sq=1.02, wide=1.01, jaw=.3, all_=0., core=.85, eyes=.9, brow=.3, e1=BASE['e1'], w1=(-76, -20), fist=1.22, e2=BASE['e2'], w2=BASE['w2'], club=-1.05, rag=0.), None)
def cast(i): return idle(0) if i in (0, 11) else fig(CT[i], t=i / 12)
HT = steps(BASE, dict(x=5, lean=12, head=(-19, -92, .16), jaw=.9, eyes=.3, brow=-1., all_=1., e1=(-62, -84), w1=(-80, -46), w2=(86, -102), club=-.8, rag=-2., bits=((-60, -96, 6., .6), (-44, -132, 2.6, .8))), dict(x=11, lean=22, head=(-15, -91, .28), jaw=1.2, eyes=.15, e1=(-58, -90), w1=(-86, -66), e2=(82, -84), w2=(90, -96), club=-.5, rag=-3., bits=((-84, -112, 6., 1.6), (-54, -156, 2.6, 2.), (30, -168, 2.6, .6))), dict(x=9, lean=13, head=(-19, -91, .14), jaw=.6, eyes=.5, all_=.7, e1=(-64, -82), w1=(-80, -40), club=-.8, rag=1., bits=((-104, -86, 6., 2.6), (-66, -120, 2.6, 3.), (52, -140, 2.6, 1.6))), dict(x=5, lean=-6, sq=.97, head=(-27, -91, -.08), jaw=.3, eyes=.8, brow=1., all_=.3, e1=(-68, -76), w1=(-74, -17), e2=BASE['e2'], w2=(80, -104), club=-1.15, rag=2., bits=((-116, -40, 6., 3.4), (-74, -50, 2.6, 4.), (66, -70, 2.6, 2.6))), dict(x=2, lean=4, sq=1.01, head=(-23, -92, .04), all_=.1, club=-1., rag=-1., bits=((-122, -4, 6., 4.), (-78, -4, 2.6, 4.7), (72, -4, 2.6, 3.14))), dict(x=1, lean=-1, sq=1., head=(-24, -92, 0.), all_=0., brow=.4, rag=.4, club=-1.06, bits=()), None)
def hurt(i): return idle(0) if i == 6 else fig(HT[i], t=i / 12)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=9, lean=15, head=(-18, -91, .18), jaw=1.1, eyes=.7, all_=1., rag=1., bits=((-104, -86, 6., 2.6), (-66, -120, 2.6, 3.))), dict(x=6, lean=2, head=(-23, -91, .02), jaw=.5, eyes=.8, brow=-.8, all_=.6, e1=(-66, -78), w1=(-76, -20), rag=-1., bits=((-116, -40, 6., 3.4), (-74, -50, 2.6, 4.))), dict(x=4, lean=-5, sq=.96, head=(-27, -88, -.12), jaw=.3, eyes=.6, all_=.3, core=.6, e2=(78, -80), w2=(86, -88), club=-.5, bits=()), dict(goal='heap', x=2, lean=-3, sq=.90, flow=.16, head=(-28, -86, -.18), eyes=.5, core=.4), dict(sq=.84, flow=.42, head=(-28, -76, -.26), jaw=.6, all_=.0), dict(lean=0, sq=.8, flow=.72, head=(-26, -62, -.34), eyes=.35), dict(sq=.9, flow=1., head=(-22, -36, -.22), eyes=.22, jaw=.7, rest=1.), dict(head=(-22, -38, -.12), jaw=.35, eyes=.12), dict(head=(-22, -37, -.14), jaw=.2, eyes=.05), dict(eyes=0., jaw=.12))
def death(i):                                                       # they let go of each other; and at last nobody hurts
    f = fig(DT[min(i, len(DT) - 1)], t=i / 12)
    if i in (7, 8, 9): dust(f, CX, GROUND - 1, 13, 84, 1.3 - .3 * (i - 7), 3)
    if 7 <= i <= 14:
        hot = np.zeros((H, W))
        for k in range(8):
            q = (i - 7) * 17 + (k * 13) % 26 - 8
            if q > 0: hot = np.maximum(hot, tongue(CX - 66 + k * 19 + 6 * math.sin(i * .7 + k), GROUND - 34 - q, 15, 4.2, 3 * math.sin(i + k), i * .3 + k * .2) * min(1, 1.25 - q / 140))
        f.glow(np.where(f.solid, 0, hot), SOUL)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 16), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, HEAVY_VOICE, LIGHT, BITS = 'skeleton', 'bonemammoth_heavy', SOUL, BONE
