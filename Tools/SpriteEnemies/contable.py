"""Contable del Rey: he carries the whole kingdom on his back, bound in leather. It balances. It has to."""
import kit; CANVAS = (300, 176, 178, 150); kit.canvas(*CANVAS)
from kit import *
COAT = ramp('081a18', '133a30', '27664a', '52986a', '9acca0'); SKIN = ramp('2c1c28', '74504a', 'b8885e', 'e2ba82', 'f8e4b6'); PAPER = ramp('564052', 'a48a7c', 'dcc8a0', 'faf0d2'); WINE = ramp('260818', '641a30', 'a8383e', 'e0785e'); NAVY = ramp('0e1530', '263c6c', '4470a4', '8ab8d2'); GOLD = ramp('4a2410', 'a0621c', 'e0a030', 'ffdc6a', 'fffbd0')
WOOD = ramp('1e1016', '4e2a1e', '8c5428', 'c88c46', 'ecc27c'); CUFF = ramp('0a0a14', '222236', '46465e', '787890'); SUMS = ramp('0c4a3c', '1c9a6c', '62e0a0', 'c8ffd4', 'ffffff')
PALETTE = COAT + SKIN + PAPER + WINE + NAVY + GOLD + WOOD + CUFF + SMOKE
TOMES = ((40, 10, 'WINE'), (35, 8, 'COAT'), (38, 9, 'WOOD'), (30, 8, 'NAVY'))
#  hp, sh: hips and shoulders; head (x, y, turn); load: where the pile sits (x, y, turn); wob: how it sways; bal, pans: beam of the scales, how they swing; ab: middle of the abacus and its turn; run: how far the counters of each wire have gone (0..1); h1, e1: near hand, elbow; h2: far hand; k, f: knees and feet; books: where each tome is once they are loose (x, y, turn); sc: the scales loose; coins: (x, y, turn)
BASE = dict(hp=(14., -25.), sh=(-10., -40.), head=(-23., -51., 0.), load=(9., -43., .05), wob=0., bal=0., pans=0., ab=(-41., -19., -.10), run=(.3, .7, .1, .9), h1=(-27., -20.), e1=(-13., -21.), h2=(-55., -27.), k1=(1., -13.), f1=(0., 0.), k2=(15., -13.), f2=(15., 0.), tail=0., eyes=1., brow=0., jaw=0., look=(-.8, .4), books=None, sc=None, coins=(), pile=0., quill=0., up=0, nobody=0, last=None, burst=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); G = lambda q: (CX + q[0], min(GROUND + .5, GROUND + q[1])) + tuple(q[2:]); P = lambda *L: [G(q) for q in L]; mid = lambda a, b, k=.5: (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)
    if p['pile'] > .02: heap(f, p['pile'])
    hp, sh = p['hp'], p['sh']
    def leg(k, ft, lo):
        a = (hp[0] + (0 if lo > -.05 else 4), hp[1] + 3); f.limb(P(a, mid(a, k), k, mid(k, ft), (ft[0], ft[1] - 4)), (5.4, 4.4, 3.4, 2.8, 2.4), CUFF, .16 + lo, n=34); x, y = G(ft); f.form([(x + 3.4, y - 7), (x + 4, y), (x - 4, y), (x - 11, y), (x - 10, y - 3), (x - 4, y - 4.6), (x - 2.4, y - 7)], CUFF, 3, .1 + lo); f.form([(x + 3.6, y - 8), (x + 4, y - 3), (x - 2.6, y - 3), (x - 3, y - 8)], PAPER, 2, .06 + lo); f.stroke([(x - 9, y - 2.4), (x - 5, y - 3.6)], CUFF[3], .5)
    if not p['nobody']:
        leg(p['k2'], p['f2'], -.12); tl = p['tail']
        f.form(P((hp[0] - 2, hp[1] - 8), (hp[0] + 9, hp[1] - 4), (hp[0] + 13 + 3 * tl, hp[1] + 7), (hp[0] + 16 + 6 * tl, hp[1] + 18 - 3 * abs(tl), 1), (hp[0] + 9 + 4 * tl, hp[1] + 13), (hp[0] + 6, hp[1] + 6)), COAT, 4, -.08)
        # far arm, that holds the far corner of the abacus
        a = (sh[0] - 1, sh[1] + 5); e = mid(a, p['h2'], .5); f.limb(P(a, (e[0] + 2, e[1] + 4), p['h2']), (4.4, 3.8, 3.), COAT, -.16, n=26); f.limb(P(mid(a, p['h2'], .62), mid(a, p['h2'], .92)), (3.8, 3.4), CUFF, .06, n=14)
    if not p['nobody']: leg(p['k1'], p['f1'], .02)
    tower(f, p, G)
    if p['up']: abacus(f, p, G)
    if not p['nobody']:
        # a back that was straight once: hips and shoulders at the same height
        f.form(P((sh[0] - 4, sh[1] - 4), (sh[0] - 6, sh[1] + 5), (sh[0] - 1, sh[1] + 12), (mid(sh, hp)[0] - 2, mid(sh, hp)[1] + 11), (hp[0] - 8, hp[1] + 7), (hp[0] + 3, hp[1] + 8), (hp[0] + 9, hp[1] + 1), (hp[0] + 7, hp[1] - 9), (mid(sh, hp)[0] + 5, mid(sh, hp)[1] - 11), (sh[0] + 6, sh[1] - 8)), COAT, 8, .05)
        m = mid(sh, hp); f.stroke(P((sh[0] + 3, sh[1] - 4), (m[0] + 2, m[1] - 4), (hp[0] + 3, hp[1] - 3)), COAT[1], .8); f.stroke(P((sh[0] + 1, sh[1] + 9), (m[0] - 2, m[1] + 8), (hp[0] - 6, hp[1] + 5)), COAT[1], .7); q = G((m[0] - 1, m[1] + 4))[:2]; f.form([(q[0] - 5, q[1] - 3), (q[0] + 4, q[1] + 1), (q[0] + 2, q[1] + 6), (q[0] - 6, q[1] + 2)], COAT, 2, .12)
        for u in (.2, .45, .7): q = G((sh[0] - 3 + (hp[0] - 6 - sh[0]) * u, sh[1] + 9 + (hp[1] - 3 - sh[1]) * u)); f.orb(q[0], q[1], 1.2, 1.2, GOLD, .14, line=COAT[0])
        # strap of the load, over the shoulder
        L = G((p['load'][0] - 14, p['load'][1] + 1)); f.limb([L, G((sh[0] + 1, sh[1] - 1)), G((sh[0] - 1, sh[1] + 8)), G((sh[0] + 9, sh[1] + 9))], (1.7, 1.7, 1.7, 1.5), WOOD, .12, n=34)
        head(f, p, G)
    if not p['up']: abacus(f, p, G)
    if not p['nobody']:
        if p['ab']: q = G(p['h2']); f.form([(q[0] - 3, q[1] - 3), (q[0] + 2, q[1] - 3.6), (q[0] + 3.6, q[1]), (q[0] + 1, q[1] + 3), (q[0] - 3, q[1] + 2.6)], SKIN, 2, .06); [f.stroke([(q[0] - 2.4, q[1] - 1 + 1.9 * v), (q[0] + 1.4, q[1] - 1.4 + 1.9 * v)], SKIN[1], .45) for v in (0, 1)]
        a = (sh[0] + 1, sh[1] + 4); f.limb(P(a, mid(a, p['e1']), p['e1'], mid(p['e1'], p['h1']), p['h1']), (5.6, 5.4, 4.8, 3.8, 2.8), COAT, .12, n=40); u, w = mid(p['e1'], p['h1'], .30), mid(p['e1'], p['h1'], .94); f.limb(P(u, w), (4.9, 3.6), CUFF, .12, n=18); f.stroke(P(mid(p['e1'], p['h1'], .32), mid(p['e1'], p['h1'], .4)), CUFF[3], .6); q = G(p['h1']); a = math.atan2(p['h1'][1] - p['e1'][1], p['h1'][0] - p['e1'][0]); c, s = math.cos(a), math.sin(a); K = lambda *L: [(q[0] + u * c - v * s, q[1] + u * s + v * c) for u, v in L]
        f.form(K((-1, -3), (4, -3.4), (6.4, 0), (4, 3), (-1, 3)), SKIN, 2, .12)
        for v in (-2.2, 0, 2.2): f.limb(K((4, v), (8, v * 1.1), (10.4, v * 1.1 + 1.4)), (1.4, 1.2, .8), SKIN, .14, n=12, line=SKIN[0])
        if p['quill'] > .05: z = p['quill']; b = K((8, 0))[0]; f.form([b, (b[0] + 2, b[1] - 8 * z), (b[0] + 8 * z, b[1] - 20 * z), (b[0] + 13 * z, b[1] - 23 * z, 1), (b[0] + 12 * z, b[1] - 14 * z), (b[0] + 5, b[1] - 6 * z)], PAPER, 2, .16); f.stroke([(b[0] - 1, b[1] + 2), (b[0] + 4 * z, b[1] - 9 * z), (b[0] + 11 * z, b[1] - 21 * z)], PAPER[1], .5)
    if p['last']: x, y = G(p['last']); f.limb([(x + 4, min(GROUND - 3, y + 15)), (x + 3, y + 8), (x, y + 2)], (3.6, 3.4, 2.6), CUFF, .12, n=20); f.form([(x + 3, y + 3), (x - 3, y + 3), (x - 4, y - 1), (x, y - 3), (x + 3, y - 1)], SKIN, 2, .12); f.limb([(x - 2, y - 1), (x - 4, y - 5)], (1.3, 1.), SKIN, .14, n=8); f.limb([(x + 2, y - 1), (x, y - 5.4)], (1.3, 1.), SKIN, .14, n=8); f.orb(x - 2.4, y - 7.4, 3., 3., GOLD, .2)
    for x, y, t in p['coins']: coin(f, CX + x, min(GROUND - 1.4, GROUND + y), t, GROUND + y >= GROUND - 1.5)
    f.p = p; return f
def coin(f, x, y, t, flat=False): f.orb(x, y, (.8 + 2. * abs(math.cos(t))) if not flat else 2.8, 2.6 if not flat else 1.3, GOLD, .0)
def heap(f, k):                                                    # every coin he ever charged
    H_ = [(-52, .5), (-40, -5 * k), (-22, -12 * k), (-4, -19 * k), (12, -20 * k), (28, -13 * k), (44, -6 * k), (56, .5)]; f.form([(CX + x, GROUND + y) for x, y in H_], GOLD, 6, -.10)
    rng = np.random.default_rng(7)
    for _ in range(int(64 * k)):
        x = rng.uniform(-48, 52); top = np.interp(x, [a for a, _ in H_], [b for _, b in H_]); y = rng.uniform(0, 1) ** .7 * top
        f.orb(CX + x, GROUND + min(-1, y), 2.8, 1.5, GOLD, rng.uniform(-.08, .22))
def tome(f, x, y, r, w, h, R, k):                                  # a ledger seen from its edge: two boards and all the pages between
    c, s = math.cos(r), math.sin(r); Q = lambda *L: [(CX + x + u * c - v * s, min(GROUND + .5, GROUND + y + u * s + v * c)) + tuple(z) for u, v, *z in L]; w /= 2
    f.form(Q((-w, 0), (-w, -h), (w, -h), (w, 0)), PAPER, 3, .06, soft=False)
    for v in np.arange(2.8, h - 2, 1.7): f.stroke(Q((-w + 4, -v), (w - 1, -v)), PAPER[1 if int(v) % 2 else 2], .4)
    for v in (0, -h + 1.8): f.slab(Q((-w - 1, v - 1.8), (w + 1.4, v - 1.8), (w + 1.4, v), (-w - 1, v)), R, .62 if v else .42, .3)
    f.form(Q((-w - 2, .4), (-w - 3.6, -h * .3), (-w - 3.6, -h * .7), (-w - 2, -h - .4), (-w + 4, -h - .4), (-w + 4, .4)), R, 3, .08, soft=False)
    for u in (.28, .72): f.stroke(Q((-w - 3.4, -h * u), (-w + 3.6, -h * u)), GOLD[2], .6)
    if k % 2: f.form(Q((w - 7, -.4), (w - 4, -.4), (w - 3.4, 6), (w - 5.6, 4.4, 1), (w - 7.6, 6.4)), WINE if R is not WINE else NAVY, 2, .1)      # a ribbon that has lost its page
    else: f.slab(Q((w * .2, -h), (w * .2 + 3.4, -h), (w * .2 + 3.4, 0), (w * .2, 0)), WOOD, .45, .2)
def tower(f, p, G):
    R = dict(WINE=WINE, COAT=COAT, WOOD=WOOD, NAVY=NAVY); x, y, r = p['load']; at = []
    if p['books'] is None:
        for k, (w, h, n) in enumerate(TOMES):
            z = r + p['wob'] * .10 * (k + .5); at.append((x + (0, 2, -2, 1)[k], y, z)); x += math.sin(z) * h; y -= math.cos(z) * h
        at.append((x, y, r + p['wob'] * .42))
    else: at = list(p['books']) + [p['sc'] or (0, 60, 0)]
    for (bx, by, br), (w, h, n) in zip(at, TOMES): tome(f, bx, by, br, w, h, R[n], TOMES.index((w, h, n)))
    if p['sc'] == 0: return
    # the scales on top, so that nobody can say that he does not weigh things
    bx, by, br = at[4]; c, s = math.cos(br), math.sin(br); Q = lambda *L: [(CX + bx + u * c - v * s, min(GROUND + .5, GROUND + by + u * s + v * c)) + tuple(z) for u, v, *z in L]
    f.form(Q((-6, 0), (-5, -2.6), (0, -3.6), (5, -2.6), (6, 0)), GOLD, 2, .04); f.limb(Q((0, -3), (0, -12), (0, -21)), (1.9, 1.4, 1.5), GOLD, .08, n=34); t = p['bal']; e = [(-14 * math.cos(t), -20 - 14 * math.sin(t)), (14 * math.cos(t), -20 + 14 * math.sin(t))]; f.limb(Q(e[0], (0, -21), e[1]), (1.2, 1.6, 1.2), GOLD, .14, n=40); q = Q((0, -23.4))[0]; f.orb(q[0], q[1], 1.9, 1.9, GOLD, .2)
    for k, u in enumerate(e):
        a = Q(u)[0]; sw = p['pans'] * 3.4; b = (a[0] + sw, a[1] + 11); f.stroke([a, (b[0] - 5.4, b[1])], GOLD[2], .5, True); f.stroke([a, (b[0] + 5.4, b[1])], GOLD[2], .5, True)
        if k == 0: [f.orb(b[0] + z, b[1] - .8 - (1.6 if z == 0 else 0), 2.4, 1.6, GOLD, .22) for z in (-2.6, 2.6, 0)]
        else: f.form([(b[0] - 2.6, b[1]), (b[0] - 2, b[1] - 5), (b[0] + 2, b[1] - 5), (b[0] + 2.6, b[1])], CUFF, 2, .2)
        f.form([(b[0] - 6.4, b[1]), (b[0] + 6.4, b[1]), (b[0] + 3.4, b[1] + 3), (b[0] - 3.4, b[1] + 3)], GOLD, 2, .06)
def abacus(f, p, G):
    if p['ab'] is None: return
    ax, ay, r = p['ab']; c, s = math.cos(r), math.sin(r); Q = lambda *L: [(CX + ax + u * c - v * s, min(GROUND + .5, GROUND + ay + u * s + v * c)) + tuple(z) for u, v, *z in L]; hw, hh = 17., 16.
    if not p['burst']: f.slab(Q((-hw, -hh), (hw, -hh), (hw, hh), (-hw, hh)), CUFF, .1)
    for k in range(4):
        y = -hh + 6 + k * 6.9; f.stroke(Q((-hw, y), (hw, y)), GOLD[1], .6, True)
        if p['burst'] > .5: continue
        n = 6; z = p['run'][k] * n
        for j in range(n): on = min(1, max(0, z - j)); u = -hw + 4.2 + (n - 1 - j) * 3.5 + (1 - on) * 0 + (1 - on) * (2 * hw - 8.4 - (n - 1) * 3.5) if 0 else (-hw + 4.4 + j * 3.6 + (1 - on) * (2 * hw - 8.8 - (n - 1) * 3.6)); q = Q((u, y))[0]; f.orb(q[0], q[1], 2.1, 2.7, (WINE, PAPER, GOLD, NAVY)[k], .14, rot=r)
    for a, b in (((-hw, -hh), (hw, -hh)), ((-hw, hh), (hw, hh)), ((-hw, -hh), (-hw, hh)), ((hw, -hh), (hw, hh))): f.limb(Q(a, b), (2.3, 2.3), WOOD, .10, n=40)
    for a in ((-hw, -hh), (hw, -hh), (-hw, hh), (hw, hh)): q = Q(a)[0]; f.orb(q[0], q[1], 3., 3., GOLD, .08)
def head(f, p, G):
    x0, y0, r = p['head']; c, s = math.cos(r), math.sin(r); K = lambda *L: [(CX + x0 + u * c - v * s, min(GROUND + .5, GROUND + y0 + u * s + v * c)) + tuple(z) for u, v, *z in L]; j = p['jaw']; a = G((p['sh'][0] + 1, p['sh'][1])); b = K((5, 6))[0]
    f.limb([a, ((a[0] + b[0]) / 2 + 1, (a[1] + b[1]) / 2 + 2), b], (5, 3.8, 3.6), SKIN, -.14, n=20); f.form([(a[0] - 6, a[1] - 4), (a[0] - 1, a[1] - 8), (a[0] + 4, a[1] - 3), (a[0], a[1] + 5), (a[0] - 5, a[1] + 4)], PAPER, 2, .06)
    if j > .2: f.form(K((-8, 6), (-8, 11 + 3 * j), (-3, 13 + 4 * j), (3, 11 + 2 * j), (5, 6)), SKIN, 3, 0.)
    h = f.form(K((-9, 2), (-9, -6), (-4, -13), (4, -14), (11, -9), (12, 0), (8, 7), (2, 11), (-5, 10.4), (-9, 7)), SKIN, 8, .06)
    for u, v, t in ((11, -3, .5), (12.4, 1, .1), (11, 5, -.4)): f.form(K((u - 3, v - 2), (u + 4, v - 2.6 - 4 * t), (u + 7, v - 4 * t, 1), (u + 3, v + 1.6), (u - 3, v + 2)), PAPER, 2, .02)                              # what hair he could not deduct
    f.form(K((6, -2), (10, -3.4), (11, 1), (8, 4)), SKIN, 2, .08); f.stroke(K((7.6, -1), (9.4, .4), (8, 2.4)), SKIN[1], .5)
    if j > .2: f.flat(ring(K((-7.4, 6.6), (-3, 6), (2, 7), (1, 9.6 + 3 * j), (-3, 11 + 3.6 * j), (-6.6, 9.4 + 3 * j))), SKIN[0]); f.teeth(K((-6, 6.8))[0], K((0, 6.8))[0], 3, 1.8, PAPER, .95)
    else: f.stroke(K((-7, 7.8), (-3.6, 7.2), (1, 8.2)), SKIN[0], .7)
    # two bottle ends on a nose that was made for them
    f.form(K((-6, -1), (-11, 1), (-14, 4.4), (-12.6, 7), (-8, 6.4), (-4.6, 3.4)), SKIN, 3, .16); o = p['eyes']
    for e, w in ((-7.4, 3.9), (2.2, 5.)):
        q = K((e, -2))[0]; d = np.hypot((X - q[0]) / w, (Y - q[1]) / (w * .98)); f.flat(d < 1.28, GOLD[2]); f.flat((d < 1.28) & (Y > q[1] + 1), GOLD[1]); f.flat(d < 1, SUMS[0]); f.glow(np.where(d < 1, .60 + .36 * ((X - q[0]) * -.5 + (Y - q[1]) * -.6 > w * .35), 0), SUMS)
        if o > .12: f.flat((np.hypot((X - q[0] - p['look'][0]) / 1.5, (Y - q[1] - p['look'][1]) / (1.7 * min(1, o))) < 1), CUFF[0])
        else: f.stroke([(q[0] - w * .6, q[1]), (q[0] + w * .6, q[1])], CUFF[0], .6)
    f.stroke(K((-3.8, -2.6), (-2.4, -3)), GOLD[2], .8); f.stroke(K((7.4, -2.6), (10, -2)), GOLD[2], .7)
    b = 2 * p['brow']; f.stroke(K((-11, -7.4 - b * .4), (-7.4, -8 + b * .3)), PAPER[1], .8); f.stroke(K((-1.6, -8 + b * .6), (6, -9 - b * .4)), PAPER[1], .8)
    # the green eyeshade, and a pencil behind the ear
    f.form(K((-9.6, -8), (-16, -8.6), (-21, -5.4), (-20, -3.6), (-14, -4.6), (-7, -6.4), (4, -8), (12, -6.4), (12.4, -8.8), (4, -11)), COAT, 3, .22); f.stroke(K((-19, -5.4), (-13, -7.2), (-7, -7.8)), COAT[4], .6); f.stroke(K((-8, -9), (3, -10.6), (12, -8.4)), GOLD[2], .7)
    f.limb(K((8, -5), (19, -12)), (1.3, 1.3), GOLD, .1, n=20) if not p['quill'] else None
def idle(i):
    t, b, l, l2, l3 = sway(i); z = lambda a, n: ease((i - a) / n) * (1 - ease((i - 20) / 3.)); r = (.3 + .4 * z(8, 1.5), .7 - .5 * z(13, 1.5), .1 + .6 * z(10.5, 1.5), .9 - .3 * z(16, 1.5)); w = max(0, math.sin(math.pi * (i - 8) / 10)) if 8 <= i <= 18 else 0; tk = (0, 2.4, -2.)[i % 3] * w        # click, click, click: four wires, and he starts again
    return figure(sh=(-10 + .3 * l, -40 - .9 * b), hp=(14, -25 - .4 * b), head=(-23 + .3 * l2 - .8 * w, -51 - .9 * l + 1.2 * w, .02 * l2 - .10 * w), load=(9 + .2 * l, -43 - .8 * b, .05 + .012 * l), wob=.9 * l2 + .3 * math.sin(tau * 2 * t), bal=.13 * l3, pans=.7 * l3, ab=(-41, -19, -.10 - .10 * (1 if i in (20, 21) else 0)), run=r, h1=(-27 + tk, -20 + 1.6 * w * (i % 2)), e1=(-13 + .3 * tk, -21), tail=.5 * l3, eyes={4: .3, 5: 0., 6: .4}.get(i, 1.), look=(-.8 + .5 * (i % 3 - 1) * w, .4 + .8 * w), brow=.5 * w)
AT = steps(BASE, None, dict(sh=(-7, -40), head=(-19, -50, .06), ab=(-33, -24, .05), h1=(-19, -26), e1=(-6, -22), h2=(-44, -34), load=(12, -43, .10), wob=-1.2, bal=-.2, pans=-.6, brow=-.4, tail=-.4), dict(up=1, hp=(17, -24), sh=(-4, -38), head=(-18, -46, .12), ab=(-9, -76, .55), h1=(-1, -64), e1=(3, -46), h2=(-20, -66), load=(16, -41, .16), wob=-2., bal=-.35, pans=-1., brow=-.9, jaw=.3, k1=(6, -12), k2=(20, -12)), dict(hp=(20, -22), sh=(-1, -35), head=(-15, -42, .16), ab=(2, -84, 1.05), h1=(4, -68), e1=(9, -47), h2=(-12, -70), load=(19, -39, .22), wob=-2.4, bal=-.45, jaw=.5),
    dict(up=0, hp=(-2, -28), sh=(-28, -43), head=(-43, -52, -.08), ab=(-64, -82, -.5), h1=(-52, -71), e1=(-32, -56), h2=(-76, -71), load=(-4, -46, .20), wob=2.6, bal=.45, pans=2, k1=(-16, -18), f1=(-24, -6), k2=(4, -14), f2=(14, 0), tail=1.4, jaw=.9, brow=-1.), dict(hp=(-10, -25), sh=(-37, -33), head=(-53, -40, -.16), ab=(-94, -24, -1.25), h1=(-78, -27), e1=(-56, -27), h2=(-88, -38), load=(-14, -41, -.12), wob=-2.2, bal=-.5, pans=-2.2, k1=(-28, -13), f1=(-34, 0), k2=(0, -12), f2=(12, 0), tail=1.8, jaw=1.1, run=(.9, .1, .8, .2)), dict(ab=(-92, -21, -1.38), h1=(-76, -24), load=(-13, -41, -.02), wob=1.8, bal=.4, pans=1.6, tail=.3, jaw=.5, run=(.5, .5, .4, .6)),
    dict(hp=(-2, -25), sh=(-27, -38), head=(-41, -48, .04), ab=(-62, -26, -.6), h1=(-47, -26), e1=(-32, -24), h2=(-72, -38), load=(-5, -43, .10), wob=-1.4, bal=-.25, pans=-1., k1=(-14, -13), f1=(-18, 0), k2=(4, -13), f2=(10, 0), tail=-.4, jaw=0., brow=.4, run=(.3, .6, .2, .8)), dict(hp=(8, -25), sh=(-16, -40), head=(-29, -50, .03), ab=(-47, -21, -.24), h1=(-33, -21), e1=(-19, -21), h2=(-60, -30), load=(4, -43, .05), wob=1., bal=.2, pans=.7, k1=(-4, -14), f1=(-6, -2), k2=(10, -13), f2=(12, 0), tail=.2, brow=.2), dict(hp=(13, -25), sh=(-11, -40), head=(-24, -51, 0.), ab=(-42, -19, -.12), h1=(-28, -20), e1=(-14, -21), h2=(-55, -27), load=(8, -43, .05), wob=-.5, bal=-.1, pans=-.4, k1=(1, -13), f1=(0, 0), k2=(15, -13), f2=(15, 0), tail=0., run=BASE['run'], brow=0.))
def behind(f, draw):
    lit, light = f.lit.copy(), f.light.copy(); draw(); f.lit[f.solid] = lit[f.solid]; f.light[f.solid] = light[f.solid]
def spill(i, n=8): return tuple((-98 - (4 + 3.4 * (k % 4)) * i + 11 * (k % 3), min(-1, -26 - 9 * (k % 4) - 9 * i + (4.2 + k % 3) * i * i), i * .9 + k * .8) for k in range(n))
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 'coins': spill(i - 4) if 5 <= i <= 8 else ()})
    if i == 4: behind(f, lambda: sweep(f, CX - 26, GROUND - 48, 64, 5.4, 3.7, 17, 1.))
    if i == 5: behind(f, lambda: [sweep(f, CX - 38, GROUND - 40, 74 - 7 * k, 4.4, 2.9, 4., .9) for k in range(3)]); f.glow(blast(CX - 112, GROUND - 17, 17, 1.05, 4, .9) * (~f.solid), SUMS); dust(f, CX - 104, GROUND - 1, 6, 16, .8, 2)
    if i == 6: f.glow(blast(CX - 112, GROUND - 18, 17, .4, 6, .9) * (~f.solid), SUMS); dust(f, CX - 104, GROUND - 2, 6, 20, .6, 2)
    return f
DIGITS = {'0': '75557', '1': '26227', '2': '71747', '3': '71717', '4': '55711', '5': '74717', '6': '74757', '7': '71122', '8': '75757', '9': '75717', '+': '02720', '=': '07070'}
def sums(f, text, x, y, k, z=1):                                   # figures in the air, in his own hand
    m = np.zeros((H, W), bool)
    for n, ch in enumerate(text):
        for v, row in enumerate(DIGITS[ch]):
            for u in range(3):
                if int(row) >> (2 - u) & 1: a, b = round(x) + (n * 4 + u) * z, round(y) + v * z; m[b:b + z, a:a + z] = True
    f.glow(np.where(m & ~grow(f.solid), k, 0), SUMS)
CT = steps(BASE, None, dict(ab=(-43, -18, -.03), h1=(-22, -34), e1=(-9, -23), head=(-21, -52, .05), brow=.5, wob=-.6), dict(ab=(-44, -17.4, 0.), h1=(-40, -52), e1=(-18, -28), quill=.8, sh=(-9, -42), head=(-19, -54, .10), brow=.8, wob=.5, run=(.6, .4, .5, .6)), dict(h1=(-47, -62), e1=(-22, -36), quill=1., head=(-19, -55, .06), sh=(-9, -43), hp=(14, -26), load=(9, -45, .02), wob=0., run=(1., 0., 1., 0.), jaw=.3, look=(-1.6, -.8)), dict(h1=(-53, -56), run=(0., 1., 0., 1.), head=(-20, -56, .02), wob=.2), dict(h1=(-46, -66), run=(1., 0., 1., 0.), wob=-.2, look=(-1.4, -1.4)), dict(h1=(-54, -62), run=(0., 1., 0., 1.), wob=.2), dict(h1=(-46, -58), run=(1., 1., 1., 1.), wob=0., look=(-1.4, -.2)), dict(h1=(-50, -48), e1=(-20, -30), jaw=0., brow=1.2, look=(-1, .4), head=(-20, -55, .10)), dict(h1=(-34, -34), e1=(-15, -23), quill=.5, head=(-22, -52, .04), sh=(-10, -41), load=(9, -44, .05), wob=.5, brow=.4, run=(.7, .8, .6, .95)), dict(h1=(-27, -21), e1=(-13, -21), quill=0., ab=(-42, -19, -.08), sh=(-10, -40), hp=(14, -25), load=(9, -43, .05), wob=-.3, run=(.4, .7, .2, .9), brow=0.), None)
SHEET = (('375+', -86, -122), ('218=', -86, -112), ('593', -100, -92), ('+2', -112, -76), ('1046', 40, -126), ('77+2', 62, -108), ('99', 80, -86))
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 3 <= i <= 9:
        for n, (tx, x, y) in enumerate(SHEET):
            u = i - 3 - .45 * n
            if u > 0: sums(f, tx, CX + x, GROUND + y - 2.4 * u, min(1., .45 + u * .3) * (1 if i < 8 else .6 if i == 8 else .3), 2 if n in (1, 5) else 1)
        k = {4: .5, 5: .8, 6: 1., 7: .9, 8: .5}.get(i, 0)
        if k:                                                      # tally marks, five by five, all round the account
            d, a = np.hypot(X - CX - 2, Y - GROUND + 44) - 64, ((np.arctan2(Y - GROUND + 44, X - CX - 2) + tau) % tau - math.pi * .90) % tau; q = a * 70 % 18; m = (np.abs((q - 3) % 3 - 1.5) < .62) & (q > 3) & (q < 15) & (d > 0) & (d < 10) | (np.abs(q - 1.6 - d * 1.5) < 1.) & (d > 0) & (d < 10); f.glow(np.where(m & (a < 3.77 * min(1, .25 + .28 * (i - 3))) & (Y < GROUND - 6), k * .85, 0) * (~grow(f.solid)), SUMS)
    return f
HT = steps(BASE, dict(hp=(21, -25), sh=(-2, -44), head=(-12, -59, .34), jaw=1., eyes=1., look=(0, 0), brow=1.2, load=(17, -45, .20), wob=2.6, bal=.5, pans=2., ab=(-37, -28, .24), h1=(-23, -29), e1=(-6, -30), h2=(-50, -38), k1=(6, -15), f1=(0, -5), k2=(21, -13), f2=(20, 0), tail=-1., coins=((14, -112, .4), (-2, -120, 1.4), (26, -118, 2.2))), dict(hp=(26, -24), sh=(4, -44), head=(-4, -61, .48), jaw=1.1, load=(23, -44, .28), wob=3.2, bal=.6, pans=2.8, ab=(-33, -34, .36), h1=(-19, -36), e1=(0, -34), h2=(-44, -45), k1=(10, -17), f1=(2, -9), k2=(27, -12), f2=(25, 0), coins=((26, -108, 1.2), (-12, -118, 2.4), (44, -106, 3.))), dict(hp=(24, -26), sh=(1, -41), head=(-11, -53, .10), jaw=.6, eyes=1., brow=.8, look=(1.2, -1.6), load=(20, -44, .02), wob=-3., bal=-.5, pans=-1.6, ab=(-32, -22, -.02), h1=(-18, -22), e1=(-3, -23), h2=(-45, -31), k1=(16, -14), f1=(20, -4), k2=(20, -13), f2=(10, 0), tail=.8, coins=((38, -76, 2.), (-20, -88, 3.), (60, -60, 4.))), dict(hp=(19, -25), sh=(-5, -40), head=(-17, -51, .02), jaw=.2, look=(1., -1.4), load=(14, -43, .04), wob=1.8, bal=.3, pans=1., ab=(-37, -19, -.12), h1=(-23, -20), e1=(-8, -21), h2=(-50, -27), k1=(4, -14), f1=(2, 0), k2=(22, -13), f2=(24, -3), tail=0., coins=((46, -20, 3.), (-26, -34, 4.), (72, -1, 0.))), dict(hp=(16, -25), sh=(-8, -40), head=(-21, -51, 0.), jaw=0., look=(-.4, -1.2), brow=.5, load=(11, -43, .05), wob=-.9, bal=-.2, pans=-.6, ab=(-40, -19, -.10), h1=(-26, -20), e1=(-12, -21), h2=(-53, -27), k1=(2, -13), f1=(0, 0), k2=(16, -13), f2=(16, 0), coins=((50, -1, 0), (-30, -1, 0), (74, -1, 0.))), dict(BASE, wob=.4, bal=.1, brow=.2, coins=((50, -1, 0),)), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
# the pile comes down, and out of it comes everything he ever took. He is honest: he looks for the last coin and hands it over
FALL = (((12, -44, .25), (24, -58, .5), (34, -76, .8), (40, -96, 1.1)), ((10, -34, .12), (34, -34, .9), (52, -48, 1.5), (58, -70, 2.2)), ((8, -24, .05), (42, -14, 1.3), (66, -18, 2.3), (70, -34, 3.)), ((6, -18, .06), (44, -6, 1.45), (74, -4, 2.9), (62, -16, 3.3)), ((6, -19, .10), (46, -5, 1.5), (78, -9, 3.14), (60, -20, 3.4)))
DROPS = np.random.default_rng(11).uniform(0, 1, (34, 3))
def rain(k, n=34): return tuple((-50 + 104 * a, y, 6 * c + k * 1.3) for a, b, c in DROPS[:n] for y in (min(-1., -130 - 95 * b + 27 * k + 3.4 * k * k),) if y > -144)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], hp=(20, -25), sh=(-3, -41), head=(-15, -54, .14), look=(1.4, -1.8), wob=3.6, load=(17, -44, .20), bal=.6, pans=2., coins=()), dict(HT[3], head=(-14, -50, .24), books=FALL[0], sc=(44, -106, 1.4), look=(1.6, -2.), eyes=1., jaw=1., ab=(-40, -17, -.3), h1=(-14, -56), e1=(-4, -36), h2=(-26, -60), pile=.0, coins=rain(0)), dict(sh=(-6, -26), hp=(16, -18), head=(-20, -34, -.10), books=FALL[1], sc=(66, -70, 2.2), eyes=0., k1=(-4, -12), k2=(20, -10), ab=(-46, -13, -.7), h1=(-22, -44), e1=(-10, -26), h2=(-30, -44), pile=.35, coins=rain(1)), dict(nobody=1, books=FALL[2], sc=(76, -34, 2.9), ab=(-54, -9, -1.2), pile=.7, coins=rain(2)), dict(books=FALL[3], sc=(80, -12, 3.6), ab=(-57, -8, -1.45), pile=1., coins=rain(3.2)), dict(books=FALL[4], sc=(80, -9, 3.9), coins=rain(4.6), last=(-4, -14)), dict(coins=rain(6.4, 12), last=(-4, -26)), dict(coins=(), last=(-4, -29)), dict(last=(-4, -29)), dict(last=(-4, -27)))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (5, 6): dust(f, CX + 16, GROUND - 1, 9, 52, 1.1 if i == 5 else .7, 4)
    if i in (9, 10, 11): x, y = CX - 6.4, GROUND + DT[i]['last'][1] - 7.4; k = 1. if i == 10 else .6; f.glow(np.where(((np.abs(X - x) < .7) | (np.abs(Y - y) < .7)) & (np.hypot(X - x, Y - y) < 9 * k) & (np.hypot(X - x, Y - y) > 3.4), k, 0), SUMS)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'taxdemon', SUMS, GOLD
