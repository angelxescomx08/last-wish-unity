"""Barca Fantasma: nobody rows it, nobody steers it and nobody dares to look under the tarpaulin."""
import kit; CANVAS = (404, 222, 246, 198); kit.canvas(*CANVAS)
from kit import *
WOOD = ramp('130f20', '30284a', '564a70', '87799a', 'b9adbe', 'ebe3e2'); PAINT = ramp('380e22', '7c2434', 'b84a48', 'e08a70'); CANV = ramp('2a2030', '5a4a4c', '917c68', 'c4b08a', 'ece0ba'); ROPE = ramp('3a2a26', '7e6442', 'bc9c64', 'e8d2a0'); IRON = ramp('0e1220', '2a3246', '566278', '94a2b0'); BONE = ramp('564a5a', 'a89a98', 'e4dac6', 'fffcf0'); MIST = ramp('1c2a46', '30506a', '57848e', '96bfb4', 'd4ecd2'); GHOST = ramp('0a4a44', '1eaa74', '78f09a', 'e0ffc4', 'fdfff2')
PALETTE = WOOD + PAINT + CANV + ROPE + IRON + BONE + MIST
UU = (-64, -56, -42, -20, 4, 28, 50); SHEER = (42, 35, 25, 16, 12, 15, 25); KEEL = (18, -2, -14, -21, -22, -17, -4)
#  c: the middle of the boat; r: how much the prow rises; flex: how the hull bends; jaw; eye; brow; oars: near fore, near aft, far fore, far aft: where each blade treads; arm: how the pole of the lantern bends, and reach: how far before the prow it holds it; lamp: how the lantern swings, and its light; peek: what looks from under the tarpaulin; heave: how that breathes; fog: how high the mist; bits: splinters
BASE = dict(c=(6., -47.), r=.30, flex=0., jaw=.42, eye=.85, brow=.6, oars=((-30., -1.), (62., -1.), (-66., -2.), (24., -3.)), arm=0., reach=0., lamp=0., light=1., peek=0., heave=0., net=0., fog=1., fx=0., t=0., bits=(), sea=0., free=None, split=0., look=(-1.6, .4), loose=(), front=True)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); cx, cy = CX + p['c'][0], GROUND + p['c'][1]; r = p['r']; co, si = math.cos(r), math.sin(r); fx = lambda u: p['flex'] * (u / 50.) ** 2
    L = lambda u, v: (cx + u * co + (v + fx(u)) * si, cy + u * si - (v + fx(u)) * co); Q = lambda *A: [L(*q[:2]) + tuple(q[2:]) for q in A]; lu = (X - cx) * co + (Y - cy) * si; lv = (X - cx) * si - (Y - cy) * co - fx(lu); sheer, keel = np.interp(lu, UU, SHEER), np.interp(lu, UU, KEEL)
    grain = .16 * (noise(lu * .10, lv * .8, 5) - .5) + .12 * (noise(lu * .35, lv * .5, 8) - .5)
    def oar(u, blade, lo, k=1.):                                   # stiff wood: it turns in its lock
        a = L(u, np.interp(u, UU, SHEER) + 1); b = (CX + blade[0], GROUND + blade[1]); d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; n = ((b[0] - a[0]) / d, (b[1] - a[1]) / d); z = lambda s, w: (a[0] + n[0] * s - n[1] * w, a[1] + n[1] * s + n[0] * w)
        f.limb([z(-19 * k, 0), z(d * .4, 0), z(d - 18, 0)], (1.9, 2.3, 2.5), WOOD, lo + .08, n=30); f.limb([z(-20 * k, 0), z(-13 * k, 0)], (2.7, 2.7), WOOD, lo + .2, n=8)
        m = f.form([z(d - 22, -2), z(d - 15, -5.4), z(d - 2, -6), z(d + 2, 0), z(d - 2, 6), z(d - 15, 5.4), z(d - 22, 2)], WOOD, 4, lo + .12, .3); f.stroke([z(d - 21, 0), z(d - 3, 0)], WOOD[1], .55, m); f.stroke([z(d - 13, -5.6), z(d - 13, 5.6)], PAINT[2 if lo > -.1 else 1], 1.6, m)
        f.limb([(a[0] - 3.4, a[1] + 2), (a[0], a[1] - 2.6), (a[0] + 3.4, a[1] + 2)], (1.3, 1.3, 1.3), IRON, .1 + lo, n=12)
    fogs = lambda s, y, q, n, z: [(CX + p['fx'] + s * (-78 + 156 * ((k + .5) / n) + 5 * math.sin(tau * (p['t'] + k * .37))), GROUND + y - (3 + 2 * math.sin(tau * (p['t'] * 1 + k * .29))) * (k % 2), q * (.8 + .35 * ((k * 5 + z) % 4) / 3) * min(1.2, .35 + .65 * p['fog']) * (1.15 - .5 * abs((k + .5) / n - .5) * 2), 1.) for k in range(n)]
    oar(-24, p['oars'][2], -.24); oar(20, p['oars'][3], -.24)
    # the pole at the stern that carries the lantern before it, like the lure of a deep fish
    ar = p['arm']; A = [(49, 14), (58, 40), (60 - 3 * ar, 66), (45 - 9 * ar, 86 - 2 * ar), (18 - 14 * ar, 90 - 8 * ar), (2 - 17 * ar, 80 - 15 * ar)]; A = mix(A, [(49, 14), (61, 46), (52, 80), (16, 100), (-36, 102), (-80, 84)], p['reach']) if p['reach'] else A; f.limb(Q(*A), (4.4, 3.8, 3.2, 2.7, 2.2, 1.7), WOOD, .02, lambda q, d: grain, n=70)
    for k in (.18, .24, .30, .62, .67): z, z2 = curve(Q(*A), k), curve(Q(*A), k + .015); n = math.atan2(z2[1] - z[1], z2[0] - z[0]) + 1.4; f.limb([(z[0] - 3.8 * math.cos(n), z[1] - 3.8 * math.sin(n)), (z[0] + 3.8 * math.cos(n), z[1] + 3.8 * math.sin(n))], (1.2, 1.2), ROPE, .1, n=8)
    # the tarpaulin, tied over something that is alive
    hv = p['heave']; C_ = [(-20, 14), (-17, 22 + hv), (-8, 31 + 2 * hv), (4, 34 + 2 * hv), (13, 31 + hv), (22, 37 + 2.4 * hv), (32, 34 + hv), (39, 25), (42, 18), (20, 10), (0, 8)]; m = f.form(Q(*C_), CANV, 7, .02, .16)
    for a, b, c in (((-12, 28), (-9, 20), (-12, 12)), ((3, 33), (6, 24), (3, 12)), ((13, 31), (13, 22), (16, 12)), ((25, 36), (29, 26), (27, 14))): f.stroke(Q(a, b, c), CANV[1], .9, m); f.stroke([(x - 1.4, y) for x, y in Q(a, b, c)], CANV[4], .5, m)
    q = ring(Q((-8, 20), (-3, 26), (4, 25), (5, 18), (-2, 16))) & m; f.ink(q, CANV, .36 + grain, .4); [f.stroke(Q(a, b), CANV[4], .5, m) for a, b in (((-6, 24), (-9, 25)), ((0, 26), (0, 28)), ((5, 22), (8, 23)))]             # its patch
    if p['peek'] > .05:                                            # two eyes that are not of the boat
        o = min(1, p['peek'] * 1.4); g = ring(Q((3, 13), (4, 14 + 9 * o), (13, 15 + 12 * o), (22, 14 + 9 * o), (23, 13), (13, 11))) & m; f.flat(grow(g) & m, CANV[4]); f.flat(g, WOOD[0]); [f.eye(z[0], z[1], 3., 2.7, GHOST, p['peek'], s, WOOD[0], look=(-.5, 0), cut=g) for z, s in zip(Q((9, 20.4), (16.6, 20.6)), (.3, -.3))]
    for u in (-5, 26): f.stroke(Q((u - 4, 12), (u - 2, 30 + 2 * hv), (u + 3, 35 + 2 * hv), (u + 7, 28), (u + 9, 12)), ROPE[2], .8, m)
    # the hull. The lower jaw first: the first four planks came away from the stem and learnt to bite
    j = p['jaw']; J = about((-12, -8), .72 * j - .04); KJ = lambda *A: Q(*[J(q) for q in A]); jl = ring(KJ((-8, -4), (-24, -3), (-42, 0), (-57, 5), (-60, 1), (-54, -8), (-42, -15), (-24, -21), (-6, -22)))
    if j > .05: f.form(Q((-10, -4), (-30, 3), (-52, 11), (-56, 8)) + KJ((-54, 3), (-36, -4), (-12, -8)), WOOD, 4, -.36)
    if j > .12: f.form(KJ((-16, -4), (-24, 1), (-36, 3), (-46, 4), (-50, 2), (-40, -4), (-20, -9)), PAINT, 3, .02)             # a tongue: the oldest rag of its bilge
    cj, sj = math.cos(-(.72 * j - .04)), math.sin(-(.72 * j - .04)); ju = -12 + (lu + 12) * cj - (lv + 8) * sj; jv = -8 + (lu + 12) * sj + (lv + 8) * cj; t_ = (np.interp(ju, UU, (24, 6, 0, -3, -4, -4, -4)) - jv) / np.maximum(4, np.interp(ju, UU, (24, 6, 0, -3, -4, -4, -4)) - np.interp(ju, UU, (16, -3, -14, -21, -22, -17, -4)))
    f.part(jl, WOOD, .60 - .30 * ((t_ * 2.99) % 1) - .13 * np.clip(t_, 0, 1) + grain); f.flat(jl & (((t_ * 2.99) % 1) > .86) & (t_ < .9), WOOD[0])
    for u, h in ((-54, 8), (-47, 5), (-40, 8.6), (-33, 4.6), (-26, 7), (-19, 4)): f.form(KJ((u - 3, -1 - .12 * (u + 40)), (u - .6, h * .6 - .16 * (u + 40)), (u - 1.4, h - .16 * (u + 40), 1), (u + 1.6, h * .5 - .16 * (u + 40)), (u + 3, -1.4 - .12 * (u + 40))), BONE, 2, .06, line=WOOD[0])
    sp = p['split']; H_ = [(50, 25), (40, 19.5), (28, 15), (4, 12), (-20, 16), (-42, 25), (-55, 34), (-60, 44), (-68, 45, 1), (-69, 32), (-66, 20), (-60, 13), (-46, 7), (-30, 1), (-14, -5), (-8, -14), (-2, -22), (14, -21), (28, -17), (42, -9), (50, -2)]; h = ring(Q(*H_))
    tt_ = np.clip((sheer - lv) / np.maximum(6, sheer - keel), 0, 1.2); k = tt_ * 5.4; s = k % 1; f.part(h, WOOD, .70 - .34 * s - .055 * k + grain + .10 * (relief(h, 7) - .5)); f.ink(h & (k < 1.), PAINT, .72 - .40 * s + 1.4 * grain, .5); f.flat(h & (s > .84) & (k < 5.2), WOOD[0]); f.flat(h & (s < .13) & (k > 1), WOOD[4])
    f.ink(h & (k < 1) & (noise(lu * .22, lv * .5, 17) > .62), WOOD, .55 + grain, .4)                                                       # where the paint has gone
    for a, kk in ((-6, 1), (30, 1), (12, 2), (-24, 2), (38, 2), (-2, 3), (26, 3), (12, 4)):                                # where one plank ends and the next begins
        g = h & (np.abs(lu - a) < .6) & (np.floor(k) == kk); f.flat(g, WOOD[0]); [f.flat(h & (np.hypot(lu - a - b, (s - .45) * 6) < 1.) & (np.floor(k) == kk), IRON[0]) for b in (-3.4, 3.4)]
    if sp > .05: f.stroke(Q((10, 14), (6, 6), (13, 0), (8, -8), (12, -20)), WOOD[0], .6 + 1.8 * sp, h)
    g = h & (lv < keel + 5) & (lu > -8) & (noise(lu * .4, lv * .4, 9) > .40); f.ink(g, MIST, .22 + .5 * noise(lu * .5, lv * .5, 3), .5)      # what grows under a boat
    for u, v, z in ((4, -15, 2.4), (8.6, -17, 1.9), (22, -13, 2.2), (0, -11, 1.7), (36, -8, 2.)): q = L(u, v); f.orb(q[0], q[1], z, z * .9, BONE, -.04); f.flat(np.hypot(X - q[0], Y - q[1]) < .7, WOOD[0])
    for u, l in ((-62, 11), (-55, 6), (-48.6, 9), (-42, 5), (-35, 8), (-28, 5), (-21, 6)): v = np.interp(u, (-66, -60, -46, -30, -14), (17, 13, 7, 1, -5)); f.form(Q((u - 3.2, v + 2.4), (u - 1.4, v - l * .5), (u - .4, v - l, 1), (u + 1.6, v - l * .45), (u + 3.2, v + 1)), BONE, 2, .16, line=WOOD[0])          # splinters
    f.stroke(Q((-66, 16), (-46, 8.6), (-30, 2.6), (-14, -3.4)), WOOD[4], .9, h)
    # its stem, that ends in a curl, and its rail
    f.limb(Q((-61, 12), (-66, 26), (-67, 40), (-72, 52), (-66, 60), (-59, 56), (-61, 50)), (3.8, 4., 3.8, 3.4, 2.9, 2.4, 1.6), WOOD, .10, lambda q, d: grain, n=70); f.limb(Q((51, 27), (40, 21), (28, 16.4), (4, 13.4), (-20, 17.4), (-42, 26.4), (-58, 38)), (2.5, 2.4, 2.4, 2.4, 2.6), WOOD, .20, lambda q, d: grain, n=80); f.limb(Q((50, 27), (52, 10), (49, -5)), (3., 3., 2.6), WOOD, .0, n=20)
    # the net over its side, with what it caught last
    nt = p['net']; N = ring(Q((8, 15), (24, 16), (45, 24), (47 + nt, 6), (41 + 2 * nt, -10), (32 + 2 * nt, -4), (24 + 2 * nt, -16), (15 + nt, -6), (10, 0)))
    a1, a2 = (lu + lv * .9 + 100) % 6.4, (lu - lv * .9 + 100) % 6.4; f.flat(N & h & ((a1 < 1.1) | (a2 < 1.1)), ROPE[2]); f.flat(N & h & (a1 < 1.1) & (a2 < 1.1), ROPE[3]); f.stroke(Q((8, 15), (10, 0), (15 + nt, -6), (24 + 2 * nt, -16), (32 + 2 * nt, -4), (41 + 2 * nt, -10), (47 + nt, 6)), ROPE[3], .9, np.ones((H, W), bool))
    for u, v in ((10, 0), (24 + 2 * nt, -16), (41 + 2 * nt, -10)): q = L(u, v); f.orb(q[0], q[1], 3., 2.7, PAINT, .1)
    B = about((28, 3), .5 + .05 * nt); K = lambda *A: Q(*[B(q) for q in A]); f.stroke(K((20, 3), (36, 3)), BONE[3], .7); [f.stroke(K((u, 3 - w), (u + 1, 3 + w)), BONE[2], .6) for u, w in ((24, 3.4), (27, 4), (30, 3.4), (33, 2.4))]; f.form(K((14, 3), (18, 6.4), (22, 5), (22, 1), (18, -.4)), BONE, 2, .1); q = K((17.6, 3.6))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1.1, WOOD[0]); f.form(K((35, 3), (40, 7, 1), (39, 3), (40, -1, 1)), BONE, 2, .0)
    # the painted eye that every boat of its village had. This one learnt to see
    q = L(-41, 16.5); er = -r; e = p['eye']; E = lambda *A: [(q[0] + a * co + b * si, q[1] + a * si - b * co) for a, b in A]; m = ring(E((-13, 0), (-7, 6.4), (1, 8.4), (9, 5.4), (13, -1), (7, -6.4), (-1, -7.6), (-8, -5))) & (h | f.solid); f.part(m, BONE, .72 + grain); m2 = ring(E((-10.4, 0), (-5, 5), (1, 6.6), (7, 4), (10, -1), (5, -5), (-1, -6), (-7, -4))) & m; f.flat(m2, WOOD[0])
    if e > .08: z = E((p['look'][0], -p['look'][1]))[0]; c = m2 & (np.abs(lv - 16.5) < 6.8 * min(1.1, e)); d = np.hypot(X - z[0], Y - z[1]); f.glow(np.where(c & (d < 7.4), 1.12 - d / 8.6, 0), GHOST); f.flat(c & (np.hypot((X - z[0]) / .62, Y - z[1]) < 2.5), WOOD[0])
    else: f.stroke(E((-9, 0), (0, -2), (8, -1)), BONE[2], 1., m2)
    b = p['brow']; f.form(E((-15, 6.6 - 3.4 * b), (-14, 11 - 3 * b), (13, 11 + 3 * b), (14, 6 + 3 * b)), WOOD, 3, .22, .3, soft=False); [f.flat(np.hypot(X - z[0], Y - z[1]) < 1.1, IRON[0]) for z in E((-11, 8.8 - 2.8 * b), (10, 8.4 + 2.4 * b))]
    oar(-3, p['oars'][0], .02); oar(33, p['oars'][1], .02)
    # the lantern
    tip = L(*A[-1]); sw = p['lamp']; fr = p['free']
    if fr is None: a = (tip[0] + 12 * math.sin(sw), tip[1] + 12 * math.cos(sw)); f.lamp_at = (a[0], a[1] + 12); f.stroke([tip, a], IRON[3], .8, np.ones((H, W), bool)); lantern(f, a, -sw, p['light'], p['t'])
    if p['sea'] > .01: low = Y > GROUND - 1; f.solid &= ~low; f.lit &= ~low
    for x, y, a, l in p['loose']: d = (math.cos(a) * l, math.sin(a) * l); z = (CX + x, GROUND + y); f.limb([(z[0] - d[0], z[1] - d[1]), (z[0] + d[0], z[1] + d[1])], (2.8, 2.4), WOOD, .14, n=14)
    if fr is not None: lantern(f, (CX + fr[0], GROUND + fr[1]), fr[2], p['light'], p['t'])
    for x, y, a, l in p['bits']: z = (CX + x, min(GROUND - 2, GROUND + y)); f.slab([(z[0] - l * math.cos(a), z[1] - l * math.sin(a)), (z[0] - math.sin(a) * 1.6, z[1] + math.cos(a) * 1.6), (z[0] + l * math.cos(a), z[1] + l * math.sin(a)), (z[0] + math.sin(a) * 1.6, z[1] - math.cos(a) * 1.6)], WOOD, .8)
    g = p['fog']
    if g > .02: f.smoke(fogs(1, -5, 13, 11, 0), MIST[:4], seed=3); f.smoke(fogs(.94, -1, 8.4, 10, 2), MIST[1:], over=True, seed=5)
    if g > 1.15: f.smoke([(CX + p['fx'] + 62 * math.cos(k * 2.4) * (.5 + .5 * ((k * 3) % 5) / 4), GROUND - 10 - (g - 1) * 34 * ((k * 7) % 6) / 5, 12 * min(1.3, g - .7), 1.) for k in range(11)], MIST[1:], over=True, seed=8)
    f.mouth = L(-60, 4); f.p = p; return f
def lantern(f, a, r, k, t):
    c, s = math.cos(r), math.sin(r); K = lambda *A: [(a[0] + q[0] * c - q[1] * s, a[1] + q[0] * s + q[1] * c) + tuple(q[2:]) for q in A]
    z = K((0, 12))[0]
    if k > .05: d = np.hypot(X - z[0], Y - z[1]); g = np.arctan2(Y - z[1], X - z[0]); q = np.clip(1.05 - d / (17 + 15 * k), 0, 1) * (.22 + .13 * k) * (.72 + .5 * np.cos(g * 8 + 1.2 * math.sin(tau * t) + .4) ** 2); f.glow(np.where(~f.solid & (Y < GROUND - 1) & (BAYER < q * 2.1), np.maximum(q, .1), 0), GHOST)
    f.form(K((-6, 3), (-3, -2), (3, -2), (6, 3)), IRON, 3, .12); f.form(K((-7.4, 3), (7.4, 3), (8, 6), (-8, 6)), IRON, 2, .1, soft=False); m = f.slab(K((-6, 6), (6, 6), (7, 18), (-7, 18)), IRON, .05)
    if k > .05: q = K((0, 12))[0]; f.glow(np.where(m, (1.15 - np.hypot((X - q[0]) / 8.4, (Y - q[1]) / 9)) * min(1.1, .35 + .7 * k), 0), GHOST); f.glow(np.where(m, tongue(q[0], q[1] + 4.6, 11 * min(1.1, k), 3.6, 1.2 * math.sin(tau * t * 3), t * 3) * 1.2, 0), GHOST)
    for x in (-6.6, 0, 6.6): f.limb(K((x * .92, 6), (x * 1.06, 18)), (.95, .95), IRON, .28, n=10)
    f.form(K((-8.6, 18), (8.6, 18), (7.4, 22), (-7.4, 22)), IRON, 2, .1, soft=False); f.stroke(K((-7, 3.6), (7, 3.6)), IRON[3], .5)
OA = ((-30., -1.), (62., -1.), (-66., -2.), (24., -3.))
def row(*d): return tuple((x + a, y - b) for (x, y), (a, b) in zip(OA, d))
def idle(i):
    t, b, l, l2, l3 = sway(i); S = [(t * 2 - k) % 1 for k in (0, .5, .5, 0)]; tread = [(5 * math.cos(tau * u), 7 * max(0, math.sin(tau * u))) for u in S]          # it rows, slowly, two by two, and goes nowhere
    pk = {9: .3, 10: .8, 11: 1., 12: .95, 13: 1., 14: .15, 15: .9, 16: .5}.get(i, 0)
    return figure(t=t, c=(6 + .8 * l, -47 - 1.8 * b), r=.30 + .035 * l2, flex=.7 * b, jaw=.42 + .09 * l2, eye={18: .45, 19: .08, 20: .5}.get(i, .85), look=(-1.6 + (4.6 if 10 <= i <= 16 else {9: 2.4, 17: 2}.get(i, 0)), .4), oars=row(*tread), arm=.06 * l3, lamp=.26 * l3, light=.92 + .14 * math.sin(tau * t * 3), heave=.9 * l + (1.4 if 9 <= i <= 15 else 0), peek=pk, net=.9 * l3, fog=1 + .06 * b)
AT = steps(BASE, None, dict(c=(12, -45), r=.22, jaw=.12, brow=.9, oars=row((-4, 0), (4, 0), (-2, 3), (4, 0)), lamp=-.3, flex=-1), dict(c=(24, -46), r=.42, jaw=.10, brow=1.1, flex=-2.5, oars=row((6, 0), (12, 0), (16, 8), (14, 0)), lamp=-.5, arm=-.15, net=-2), dict(c=(32, -54), r=.80, jaw=.55, brow=1.2, eye=1., flex=-3, oars=row((14, 16), (10, 0), (40, 34), (18, 0)), lamp=-.7, arm=-.3, net=-3, heave=2),
    dict(c=(-18, -64), r=.36, jaw=1.05, eye=1.1, flex=2, oars=row((-34, 40), (20, 14), (-36, 48), (8, 20)), lamp=.9, arm=.3, net=4, heave=-1, fx=-8), dict(c=(-56, -44), r=-.10, jaw=.5, flex=3, oars=row((-52, 14), (-14, 22), (-24, 10), (-22, 18)), lamp=1.1, arm=.5, net=5, heave=3, bits=((-128, -60, .5, 5), (-110, -78, 1.6, 4), (-142, -36, 2.4, 4)), light=1.2, fx=-34), dict(c=(-53, -43), fx=-40, r=-.06, jaw=.12, lamp=.4, arm=.3, net=-1, oars=row((-50, 2), (-26, 0), (-30, 4), (-26, 0)), bits=((-142, -42, 1.1, 5), (-116, -92, 2.6, 4), (-158, -12, 3.2, 4)), flex=1, heave=0),
    dict(c=(-34, -48), fx=-28, r=.14, jaw=.15, flex=0, lamp=-.5, arm=0, net=-2, oars=row((-40, 9), (-12, 0), (-18, 0), (-18, 8)), bits=(), eye=.85, brow=.9, light=1.), dict(c=(-14, -47), fx=-12, r=.26, lamp=-.3, net=1, oars=row((-12, 0), (-8, 8), (-10, 7), (-6, 0)), jaw=.3), dict(c=(2, -46), fx=-2, r=.29, lamp=.2, net=.4, oars=row((2, 3), (0, 0), (0, 0), (2, 3)), brow=.7, jaw=.38))
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 't': i / 10})
    if i == 4: [f.glow(tube([(CX + 62 - 8 * k, GROUND - 34 - 13 * k), (CX + 96 - 8 * k, GROUND - 30 - 14 * k)], (1.5, .3), 20)[0] * .7 * (~f.solid), GHOST) for k in range(4)]
    if i == 5: x, y = f.mouth; f.glow(blast(x - 6, y + 4, 24, 1.1, 4) * (~f.solid), GHOST); dust(f, x + 10, GROUND - 2, 8, 34, 1.1, 3, MIST[1:]); sparks(f, [(x - 6 + math.cos(k * .9) * (28 + 6 * (k % 3)), y + math.sin(k * .9) * (24 + 4 * (k % 2)), 1.2) for k in range(8)], GHOST)
    if i == 6: dust(f, CX - 112, GROUND - 2, 9, 42, .8, 3, MIST[1:])
    return f
SEA_ = dict(sea=1., fog=1.12)
HV = steps(BASE, None, dict(SEA_, c=(10, -42), r=.10, jaw=.1, brow=1., lamp=.3, oars=row((-6, 0), (6, 0), (-6, 0), (4, 0))), dict(c=(4, -26), r=-.34, jaw=.05, eye=.7, lamp=.5, flex=1.5, oars=row((-20, 30), (20, 22), (-14, 34), (30, 24)), net=3, heave=2, fog=1.25), dict(c=(-8, 2), r=-.50, eye=.4, lamp=.7, fx=-16, oars=row((-30, 60), (34, 44), (-20, 64), (44, 50)), net=5), dict(c=(-26, 21), r=-.30, lamp=.5, arm=.2, eye=0., fog=1.12, oars=row((-30, -30), (34, -30), (-20, -30), (44, -30)), light=1.1, fx=-34), dict(c=(-54, 30), r=-.20, lamp=-.5, arm=.35, light=1.25, fx=-56), dict(c=(-84, 104), r=-.10, lamp=-.3, fx=-62, light=1.35),
    dict(c=(-94, -8), r=1.24, flex=-3, jaw=.75, eye=1.1, brow=1.3, lamp=.6, arm=0., fx=-58, oars=row((-60, 44), (-100, 40), (-40, 64), (-90, 50)), light=1.2, fog=1.2, net=-4), dict(c=(-94, -58), r=1.10, jaw=1.5, eye=1.25, oars=row((-92, 58), (-94, 20), (-78, 92), (-84, 30)), lamp=1.2, arm=-.4, heave=4, net=-6, fx=-50, fog=1.35, bits=((-150, -90, .5, 5), (-60, -120, 1.6, 4), (-164, -56, 2.4, 4), (-44, -84, .8, 4))), dict(c=(-92, -60), r=1.0, jaw=.35, lamp=.2, bits=((-166, -84, 1.5, 5), (-48, -128, 2.6, 4), (-178, -34, 3.4, 4), (-28, -70, 1.8, 4))), dict(c=(-82, -56), r=.62, jaw=.2, eye=.9, flex=0, lamp=-.7, arm=.1, heave=0, net=4, fx=-40, oars=row((-80, 34), (-70, 16), (-70, 40), (-70, 20)), bits=(), fog=1.15),
    dict(c=(-62, -40), r=.18, jaw=.3, flex=3, lamp=.8, arm=.3, net=-3, fx=-30, fog=1.3, heave=3, oars=row((-64, 0), (-54, 0), (-52, 0), (-54, 0)), sea=0.), dict(c=(-34, -48), r=.28, flex=0, lamp=-.4, arm=0, net=1, fx=-16, fog=1.1, heave=0, oars=row((-34, 8), (-24, 0), (-28, 0), (-26, 8)), brow=.8, light=1.), dict(c=(-10, -47), r=.29, lamp=.3, net=.6, fx=-4, fog=1., oars=row((-6, 0), (-10, 7), (-8, 6), (-6, 0)), eye=.85))
def heavy(i):
    f = idle(0) if i == 0 else figure(**{**HV[i], 't': i / 14})
    if i in (3, 4, 5, 6): x = (0, 0, 0, -20, -44, -70, -92)[i]; [f.glow(np.where(np.abs(np.hypot((X - CX - x) / (16 + 13 * n), (Y - GROUND + 3) / (3 + 2.2 * n)) - 1) < .10, .8 - .2 * n, 0) * (Y < GROUND), GHOST) for n in range(3)]
    if i == 6: d = np.hypot((X - CX + 92) / 34, (Y - GROUND) / 26) + .3 * (noise(X * .16, Y * .16, 5) - .5); f.glow(np.where((d < 1) & (Y < GROUND) & (BAYER < 2.6 * (1 - d)), .22 + .75 * (1 - d), 0), GHOST)                          # she looks down: something shines there
    if i == 7: dust(f, CX - 96, GROUND - 3, 12, 48, 1.3, 4, MIST[1:]); f.air &= Y < GROUND + 1
    if i == 8: x, y = f.mouth; f.glow(blast(x + 4, y + 2, 34, 1.15, 5) * (~f.solid), GHOST); dust(f, CX - 98, GROUND - 4, 14, 64, 1.5, 5, MIST[1:], .9); sparks(f, [(x + math.cos(k * .8) * (40 + 7 * (k % 3)), y + math.sin(k * .8) * (34 + 6 * (k % 2)), 1.3) for k in range(9)], GHOST)
    if i == 9: dust(f, CX - 98, GROUND - 6, 13, 76, 1.1, 5, MIST[1:], .7)
    if i == 11: dust(f, CX - 66, GROUND - 2, 13, 92, 1.3, 7, MIST[1:], .3)
    return f
CT = steps(BASE, None, dict(c=(8, -45), r=.24, jaw=.15, lamp=-.3, eye=.7, fog=1.05), dict(c=(8, -40), r=.14, jaw=.05, lamp=-.5, reach=.2, eye=.5, fog=1.2, oars=row((-6, 0), (6, 0), (-6, 0), (6, 0))), dict(c=(6, -36), r=.08, reach=.65, lamp=.5, eye=.3, light=.5, fog=1.45, peek=.6, heave=-1), dict(c=(8, -34), r=.04, reach=1., lamp=.2, eye=.15, light=2.1, fog=1.8, peek=1., flex=1), dict(light=2.4, lamp=-.15, fog=2., eye=.05), dict(light=2.2, lamp=.1, fog=2.05), dict(light=2.4, lamp=-.05, fog=2.), dict(light=1.9, fog=1.75, eye=.4), dict(c=(6, -40), r=.16, reach=.6, light=1.4, fog=1.45, eye=.7, lamp=-.3, flex=0, peek=.3), dict(c=(6, -46), r=.27, reach=.15, light=1.05, fog=1.12, eye=.85, lamp=.25, jaw=.2, peek=0., heave=0), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12})
    if 4 <= i <= 8:                                                # the lantern looks for her: one beam, and it finds her
        a = f.lamp_at; k = (0, 0, 0, 0, .7, 1., .9, 1., .6)[i]; g = 2.62 + .05 * math.sin(i * 1.7); u = (X - a[0]) * math.cos(g) + (Y - a[1]) * math.sin(g); v = -(X - a[0]) * math.sin(g) + (Y - a[1]) * math.cos(g); e = np.abs(v) / np.maximum(4 + .42 * u, 1); q = np.where((u > 4) & (e < 1), (1 - e ** 2.4) * np.clip(1.02 - u / 132, 0, 1) * k, 0); f.glow(np.where(~f.solid & (Y < GROUND - 1) & (BAYER < q * 1.5), np.maximum(q * .74, .14), 0), GHOST)
        sparks(f, [(a[0] - 18 - 8 * j, a[1] + 8 + 6. * j + 10 * math.sin(j * 2.1 + i), 1.1 if (i + j) % 2 else .8) for j in range(8)], GHOST)
    return f
HT = steps(BASE, dict(c=(16, -50), r=.56, jaw=.9, eye=.15, brow=-.6, flex=-3, oars=row((-8, 14), (10, 0), (-12, 22), (12, 0)), lamp=-1., arm=-.35, net=-4, heave=3, light=1.3, bits=((-56, -60, .5, 5), (-40, -84, 1.7, 4), (-66, -40, 2.6, 4))), dict(c=(22, -52), r=.68, jaw=1.1, eye=.1, lamp=-1.3, arm=-.5, net=-6, light=.4, oars=row((-4, 24), (14, 0), (-6, 36), (16, 0)), bits=((-72, -58, 1.5, 5), (-52, -98, 2.7, 4), (-88, -28, 3.6, 4))), dict(c=(19, -47), r=.36, jaw=.5, eye=.6, flex=1, lamp=.9, arm=.2, net=4, light=.8, heave=0, oars=row((4, 0), (12, 0), (4, 6), (12, 0)), bits=((-84, -36, 2.4, 5), (-60, -70, 3.7, 4), (-98, -4, 0, 4))), dict(c=(14, -45), r=.24, jaw=.25, eye=1., brow=1.1, lamp=-.6, arm=0, net=-2, light=1.1, bits=((-90, -3, .2, 5), (-68, -20, 5, 4), (-100, -2, 0, 4))), dict(c=(10, -47), r=.29, lamp=.4, net=1, brow=.9, eye=.9, oars=row((2, 4), (6, 0), (2, 0), (6, 3)), light=1., bits=()), dict(c=(7, -47), r=.30, lamp=-.15, net=-.4, brow=.7, jaw=.3, oars=OA), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 7})
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(c=(14, -50), r=.40, jaw=.8, eye=1.15, brow=-.8, flex=-5, split=.6, lamp=.6, arm=0, net=2, light=1.2, peek=1.1, heave=2, oars=row((4, 0), (10, 0), (4, 0), (10, 0)), bits=()), dict(c=(14, -44), r=.30, jaw=.5, flex=-9, split=1.2, lamp=-.5, eye=1., oars=row((-14, 0), (22, 0), (-14, 0), (22, 0)), bits=((0, -30, .5, 5), (30, -34, 1.7, 4))), dict(sea=1., c=(16, -36), r=.52, jaw=.7, flex=-6, split=1.6, lamp=.7, oars=row((-26, 6), (30, 0), (-22, 0), (30, 0)), light=1., fog=1.2, bits=((-10, -12, 1.5, 5), (44, -14, 2.7, 4))), dict(c=(18, -22), r=.84, jaw=.9, lamp=.4, eye=.85, brow=-1., oars=row((-30, 20), (40, -20), (-26, 26), (40, -20)), peek=0., loose=((58, -5, .12, 26),), free=(54, -112, .2), light=.9, bits=()), dict(c=(14, -10), r=1.10, jaw=.7, eye=.7, free=(57, -90, -.2), light=.8, loose=((66, -4, .05, 26), (-56, -5, -.1, 24)), oars=row((-28, 34), (50, -30), (-22, 40), (50, -30))), dict(c=(8, 6), r=1.26, jaw=.45, eye=.45, free=(55, -66, .15), light=.7, loose=((69, -5, .0, 26), (-60, -4, .06, 24))),
    dict(c=(4, 22), r=1.32, jaw=.25, eye=.25, free=(56, -44, -.1), light=.55, fog=1.1, loose=((70, -4, .05, 26), (-62, -5, -.04, 24))), dict(c=(2, 31), r=1.34, jaw=.12, eye=.08, free=(55, -27, .3), light=.3, fog=1.), dict(c=(2, 34), r=1.35, eye=0., free=(56, -25, .5), light=.08, loose=((71, -4, .0, 26), (-63, -4, .02, 24))), dict(c=(2, 35), light=0., fog=.9))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': i / 17})
    if 5 <= i <= 10:                                               # the air that she had inside
        for k in range(6): y = ((i - 5) * 8 + k * 11) % 44; x = 10 + 13 * math.cos(k * 2.4); q = 2 + (k % 3); d = np.hypot(X - CX - x - 24, Y - GROUND + 8 + y); f.glow(np.where(np.abs(d - q) < .7, .5, 0) * (~f.solid), GHOST)
    if i in (4, 5): dust(f, CX + 30, GROUND - 2, 9, 50, .9, 4, MIST[1:], .4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 14), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, LIGHT, BITS = 'mimic', GHOST, WOOD; HEAVY_VOICE = 'kraken_heavy'
