"""Monaguillo Apagado: the candle is twice his size and has been dripping on his shoes since matins. The one who is snuffed out is him."""
import kit; CANVAS = (268, 160, 160, 140); kit.canvas(*CANVAS)
from kit import *
RED = ramp('1c0716', '4c1028', '8c1c32', 'c8383a', 'f27c56'); LINEN = ramp('363452', '716c92', 'aea8c0', 'dedae0', 'fdfaf4'); SKIN = ramp('35202f', '7c4c58', 'c48e80', 'eec0a2', 'ffe6ce'); HAIR = ramp('170e18', '3a2026', '6c3a28', 'a86230', 'd8944a'); WAX = ramp('4a3040', '94704e', 'd0a45c', 'f2d68c', 'fff4c8'); GOLD = ramp('4a2410', 'a0621c', 'e0a030', 'ffe07a'); SHOE = ramp('0c0a16', '231d34', '4a4060')
PALETTE = RED + LINEN + SKIN + HAIR + WAX + GOLD + SHOE + SMOKE
#  cb, ca, cl: foot of the candle, how it leans (0 upright, 1.57 fallen to the left), how much of it is left; hu, hv: where along it the near and the far hand hold; el: near elbow; head: where, turned; pray: hands together, candle on its own; fl, fb: the flame and how it lags; pool: wax on the floor; wax: how much of him it covers
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., head=(0., 0., 0.), cb=(-27., -1.), ca=.03, cl=85., hu=27., hv=38., el=(-4., -17.), pray=0., eyes=.55, brow=0., jaw=0., fl=1., fb=0., f1=(-3., 0.), f2=(13., 0.), hem=0., pool=1., wax=0., smoke=1., t=0., back=0, puff=0., drops=())
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=60.); P = lambda *L: [at(q) for q in L]; hm, t = p['hem'], p['t']; D = lambda *L: [at((q[0] + hm * max(0, 1 + q[1] / 30),) + tuple(q[1:])) for q in L]; F = lambda x, y: (CX + x, min(GROUND + .5, GROUND + y))
    ca, cl, W2 = p['ca'], p['cl'], 7.6; bx, by = CX + p['x'] + p['cb'][0], GROUND - p['y'] + p['cb'][1]; du, dv = (-math.sin(ca), -math.cos(ca)), (math.cos(ca), -math.sin(ca)); C = lambda u, v: (bx + du[0] * u + dv[0] * v, min(GROUND + .5, by + du[1] * u + dv[1] * v)); Q = lambda *L: [C(q[0], q[1]) + tuple(q[2:]) for q in L]
    # the wax that has run down to the floor
    k = p['pool']; f.form([F(p['x'] + x * k - 5, y) for x, y in ((-27, -1), (-20, -4.4), (-8, -5), (4, -3.6), (16, -4), (25, -2.6), (29, .5), (10, .6), (-10, .6), (-29, .6))], WAX, 3, -.06)
    def shoe(q, lo):                                              # a shoe, and the lump that keeps it where it is
        x, y = CX + p['x'] + q[0], GROUND - p['y'] + q[1]; f.form([(x + 5, y - 9), (x + 6, y - 2), (x + 5, y + .5), (x - 8, y + .5), (x - 11.5, y - 2.4), (x - 8, y - 6.6), (x - 2, y - 9)], SHOE, 3, lo + .1); f.stroke([(x - 8, y - 5), (x - 5, y - 5.8)], SHOE[2], .7)
        f.form([(x + 6.6, y - 4), (x + 8, y + .5), (x - 11, y + .5), (x - 12, y - 1.6), (x - 7, y - 3), (x - 5, y - 7), (x - 2.6, y - 7.4), (x - 1, y - 3.4), (x + 2, y - 6), (x + 4, y - 6.4)], WAX, 3, lo + .02)
    shoe(p['f2'], -.10)
    # red cassock, that he has not grown into
    f.form(D((-6, -34), (-9, -22), (-13, -10), (-15, -4.5), (-8, -3), (0, -4.4), (8, -2.8), (18, -4.6), (17, -14), (14, -26), (11, -34), (3, -37)), RED, 9, .02)
    for a, b, c, d in (((-3, -20), (-5, -12), (-6, -4), 1), ((4, -20), (5, -12), (5, -5), 1), ((11, -20), (13, -12), (13, -5), 0)): f.stroke(D(a, b, c), RED[d], 1.); f.stroke([(x + 1.5, y) for x, y in D(a, b, c)], RED[4], .5)
    shoe(p['f1'], .06)
    # surplice: short, wide, with a hem of points
    hem = [(-12, -17), (-9, -14.4), (-6, -17), (-2.6, -14.2), (1, -16.6), (4.6, -14), (8, -16.4), (11.6, -14), (15, -16.2), (18.4, -17)]; f.form(D((-6, -35), (-9, -25), *hem, (15, -24), (11, -34), (3, -37)), LINEN, 7, .08)
    for a, b in (((-2, -32), (-5, -13)), ((5, -32), (7, -13)), ((10, -30), (13, -14))): f.stroke(D(a, ((a[0] + b[0]) / 2 + 1, (a[1] + b[1]) / 2), b), LINEN[1], .8); f.stroke(D((a[0] + 1.6, a[1]), ((a[0] + b[0]) / 2 + 2.6, (a[1] + b[1]) / 2), (b[0] + 1.6, b[1])), LINEN[4], .5)
    for q in hem[1::2]: x, y = D(q)[0]; f.flat((np.abs(X - x) < .8) & (np.abs(Y - y + 2.6) < .8), LINEN[1])
    def finger(q, n, lo=0., k=1.):                                 # four fingers that come round the candle from behind
        for j in range(4): a = C(q + 3.4 - j * 2.3, -W2 - 1.4); b = C(q + 3.2 - j * 2.3, -W2 + 4.4); f.limb([a, b], (1.7, 1.4), SKIN, lo, n=10, line=SKIN[0])
    # the candle, with its gold bands and everything that has run down it
    def candle():
        u1 = cl; f.form(Q((0, -W2 - .6), (0, W2 + .6), (u1 * .3, W2 + .3), (u1 * .7, W2 - .2), (u1 - 2, W2 - .4), (u1 + 1.4, W2 - 2), (u1 - .6, 0), (u1 + 2, -W2 + 2), (u1 - 2, -W2 + .2), (u1 * .7, -W2), (u1 * .3, -W2 - .2)), WAX, 7, .02, line=WAX[0])
        for u in (.40, .47):
            if cl > 40: f.stroke([C(cl * u, -W2 + .4), C(cl * u - 1.6, 0), C(cl * u, W2 - .4)], GOLD[2], 1.1); f.stroke([C(cl * u - 1.6, -W2 + .4), C(cl * u - 3.2, 0), C(cl * u - 1.6, W2 - .4)], GOLD[1], .5)
        if cl > 60: f.stroke([C(cl * .56, -1), C(cl * .72, -1)], RED[2], 1.2); f.stroke([C(cl * .66, -4.6), C(cl * .66, 2.8)], RED[2], 1.2)
        for v, l, w in ((-6.4, 20, 2.1), (-2.6, 9, 1.7), (1.8, 15, 1.9), (6.2, 31, 2.2)):                    # drips
            l = min(l, cl * .6); f.limb([C(u1 - .4, v), C(u1 - l * .6, v + .3), C(u1 - l, v)], (w, w * .75, w * 1.15), WAX, .16, n=20, line=WAX[1])
        f.stroke([C(u1, 0), C(u1 + 3.6, -.3)], SHOE[0], .9)
    def sleeve(s0, e, w, lo, lip):                                 # surplice sleeve: a white bell with the red cuff inside
        a, b, c = at(s0), at(e), w; an = math.atan2(c[1] - b[1], c[0] - b[0]); n = (-math.sin(an), math.cos(an)); n = n if n[1] > 0 else (-n[0], -n[1])
        f.limb([b, c], (3.4, 2.8), RED, lo, n=14)
        g = (b[0] + (c[0] - b[0]) * .62, b[1] + (c[1] - b[1]) * .62); f.form([(a[0] - 3, a[1] - 3), ((a[0] + b[0]) / 2 - 3.6, (a[1] + b[1]) / 2 - 3.4), (g[0] - n[0] * 5, g[1] - n[1] * 5), (g[0] + n[0] * lip, g[1] + n[1] * lip), (b[0] + n[0] * 6 + 1, b[1] + n[1] * 6), (b[0] + 5, b[1] + 1), (a[0] + 6, a[1] + 3), (a[0] + 3, a[1] - 3)], LINEN, 5, lo + .06)
        f.stroke([(a[0] + 1, a[1] + 1), (b[0] + 1, b[1] - 1), ((b[0] + g[0]) / 2, (b[1] + g[1]) / 2 + 2)], LINEN[1], .8)
    def near():
        if p['pray']: return
        w = C(p['hu'], W2 - 4); sleeve((3, -32), p['el'], w, .04, 7.5); h = p['hu']; f.form(Q((h + 4, W2 - 2), (h + 4.6, -2), (h + 3.4, -W2 - .6), (h - 3.6, -W2 - .6), (h - 4.4, -1), (h - 3.6, W2 - 2)), SKIN, 3, .06, line=SKIN[0])
        for j in range(3): f.stroke(Q((h + 2 - j * 2.3, -W2 + .4), (h + 1.8 - j * 2.3, -.6)), SKIN[1], .5)
    candle() if not p['back'] else None
    if not p['pray']: finger(p['hv'], 0, -.02)
    if p['back']: candle(); near()
    # head: round as a coin, a bowl of hair, and two hours of sleep
    hd = about((2, -36), p['head'][2], (p['head'][0], p['head'][1] - 1.6)); K = lambda *L: P(*[hd(q) for q in L]); j = p['jaw']
    f.form(K((-6, -36), (-4, -31.4), (4, -30.6), (11, -32), (12, -37)), LINEN, 2, .02); f.form(K((-3, -34), (-1, -31), (3, -31), (3, -35)), RED, 2, .1)
    h = f.form(K((-13, -46), (-12.6, -38.6), (-8, -34 + j), (0, -32.4 + j), (9, -35), (15, -43), (14.4, -53), (6, -60), (-5, -59.6), (-12, -54)), SKIN, 9, .08)
    f.form(K((13, -47), (17, -49), (19, -45), (17, -41), (13, -41)), SKIN, 2, .02); f.stroke(K((15, -46.6), (16.8, -45), (15, -42.8)), SKIN[1], .6)
    f.orb(*K((-8.4, -39.4))[0], 2.4, 1.6, RED, .5, line=SKIN[2]) if 0 else None
    for q in (K((-9.6, -39.6))[0], K((6.4, -38.8))[0]): m = np.hypot((X - q[0]) / 3.2, (Y - q[1]) / 1.8) < 1; f.flat(m & h & CHECK, RED[4])
    for e, w in ((-7.2, 3.3), (3.6, 3.8)):
        q = K((e, -44.4))[0]; o = p['eyes']; b_ = p['brow'] * (1 if e < 0 else -1); f.flat((np.hypot((X - q[0]) / (w + .9), (Y - q[1] - 1.6) / 3.8) < 1) & h, SKIN[2]); f.stroke(K((e - w * .7, -39.8), (e + .4, -39.2), (e + w * .8, -40.2)), SKIN[1], .6); f.flat((np.hypot((X - q[0]) / (w + .4), (Y - q[1]) / 3.6) < 1) & h, SKIN[0])
        lid = Y > q[1] - 3.2 + 5.6 * (1 - min(1.1, o)) + (2 if o < .04 else 0) + b_ * .35 * (X - q[0]); m = (np.hypot((X - q[0]) / (w - .2), (Y - q[1]) / 3.1) < 1) & h & lid; f.glow(np.where(m, .95 - .2 * np.hypot(X - q[0] + 1.4, Y - q[1]) / 3, 0), WAX); f.flat(m & (np.abs(X - q[0] + 1) < 1.) & (np.abs(Y - q[1] - .4) < 1.6), SKIN[0]); f.flat((np.hypot((X - q[0]) / w, (Y - q[1]) / 3.4) < 1) & h & ~lid, SKIN[2] if o < .95 else SKIN[0])
        y = -44.8 - 3.4 * max(0, o - .5); f.stroke(K((e - w - .4, y - 3 + b_ * -1.6), (e, y - 4), (e + w + .4, y - 3 + b_ * 1.6)), HAIR[1], .8)
    f.orb(*K((-3.2, -40.4))[0], 2.3, 1.9, SKIN, .22, line=SKIN[2])
    if j > .5: m = ring(K((-6, -37), (-3, -37.8), (0, -37), (-.6, -34.6 + j * .6), (-3, -34 + j), (-5.6, -34.6 + j * .6))); f.flat(m & h, SKIN[0])
    else: f.stroke(K((-6, -35.8), (-3, -36.8), (.4, -35.8)), SKIN[0], .7)
    f.form(K((-13.6, -46), (-15, -53), (-10, -60.6), (0, -63.4), (10, -61.6), (17, -54), (17, -45), (13.4, -43.6), (12, -49), (7, -50.6), (4.4, -48.6), (.6, -51), (-3, -48.8), (-6.4, -51), (-10, -48.6)), HAIR, 6, .04)
    for a, b, c in (((1, -62), (-6, -58), (-9.4, -50)), ((3, -62), (0, -57), (-1, -51.4)), ((5, -62), (8, -57), (8.6, -51.4)), ((7, -61), (13, -56), (14.6, -47))): f.stroke(K(a, b, c), HAIR[1], .7)
    f.stroke(K((-9, -58.4), (-3, -61), (3, -61.4)), HAIR[4], .8)
    f.limb(K((2, -61), (3, -66), (1, -69)), (1.5, 1.1, .6), SHOE, .0, n=14); q = K((1, -69.4))[0]                       # the wick
    if p['smoke'] > .05: f.smoke([(q[0] + 2.2 * math.sin(tau * (t * 1 - n * .17)) * (.4 + n * .25), q[1] - 3 - n * 4.2, (1.5 + .5 * n) * p['smoke'], 1.) for n in range(4)], SMOKE, seed=3)
    else: f.glow(np.where(np.hypot(X - q[0], Y - q[1]) < 1.6, .8, 0), FIRE)
    if p['pray']:                                                 # hands together, and the sleeves hanging from them
        w = at((-15 + p['head'][0], -23 + p['head'][1] * .5)); sleeve((3, -32), p['el'], (w[0] + 3, w[1] + 4), .04, 8); f.form([(w[0] + 4, w[1] + 5), (w[0] + 4, w[1] - 1), (w[0] - 1, w[1] - 8), (w[0] - 3.4, w[1] - 8), (w[0] - 3.6, w[1] - 1), (w[0] - 1, w[1] + 5)], SKIN, 3, .1); f.stroke([(w[0] + 1, w[1] + 3), (w[0] - .6, w[1] - 2), (w[0] - 2.2, w[1] - 7)], SKIN[1], .6)
    elif not p['back']: near()
    if p['wax'] > .02:                                             # it has reached him
        z = p['wax']; f.form([F(p['x'] + x, y) for x, y in ((-26 - 8 * z, .6), (-22, -7 * z), (-12, -15 * z), (0, -21 * z), (12, -17 * z), (21, -8 * z), (27 + 6 * z, .6))], WAX, 6, .04)
        for x, l in ((-14, 5), (-4, 9), (7, 7), (16, 4)): f.limb([F(p['x'] + x, -(20 - abs(x) * .6) * z), F(p['x'] + x - 1, -(20 - abs(x) * .6) * z + l * z)], (1.6, 2.), WAX, .2, n=12, line=WAX[1])
    # flame
    if p['fl'] > .05: q = C(cl + 2.4, -.2); fl = p['fl']; f.glow(tongue(q[0], q[1], 17 * fl, 5.2 * fl ** .6, p['fb'] + 1.4 * math.sin(tau * 2 * t), t * 3), FIRE)
    if p['puff'] > .05: q = C(cl + 2, 0); f.smoke([(q[0] + 3 * math.sin(n * 1.3 + t * 5), q[1] - 4 - 6 * n, (2.4 + .9 * n) * p['puff'], 1.) for n in range(4)], SMOKE, seed=5)
    for x, y, z in p['drops']: x, y = CX + x, min(GROUND - z * .6, GROUND + y); f.form([(x, y - z * 1.8), (x + z, y), (x, y + z), (x - z, y)], WAX, 2, .2)
    if p['wax'] > .02: low = Y > GROUND + .9; f.solid &= ~low; f.lit &= ~low
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); nod = ease((i - 6) / 8.) * (1 - ease((i - 15) / 2.)); k = i / 23.; d = (i - 5) % 24                # he nods off; the drop of wax wakes him
    drop = ((-18 + d * .3, -76 + 1.02 * d * d, 1.7),) if 2 <= d <= 8 else ()
    return figure(t=t, sq=1 + .014 * b - .02 * nod, lean=-.6 * l2, head=(-.7 * l2 - 1.2 * nod, .5 * l2 + 2.6 * nod, .03 * l2 - .15 * nod), ca=.03 + .012 * l3, el=(-4 - .5 * l2, -17 - .5 * l), hem=.5 * l3, fl=1 + .07 * math.sin(tau * 3 * t), fb=1.4 * l2, eyes=.55 - .5 * nod if i < 16 else {16: 1.05, 17: 1.}.get(i, .55 + .45 * max(0, (21 - i) / 4)), brow=-.6 if i in (16, 17, 18) else 0., drops=drop)
AT = steps(BASE, None, dict(x=2, lean=3, sq=.95, head=(0, 2, .06), cb=(-23, -2), ca=-.06, hu=22, hv=32, el=(-3, -15), eyes=.8, brow=.5, fb=3, t=.1), dict(back=1, x=5, lean=7, sq=.93, head=(3, 1, .10), cb=(-20, -10), ca=-.46, hu=20, hv=31, el=(-7, -20), eyes=.9, brow=.9, fb=7, hem=-1, t=.2), dict(x=9, lean=12, sq=.88, wide=1.04, head=(2, 2, .16), cb=(-13, -11), ca=-.74, hu=12, hv=24, el=(-8, -20), eyes=1., brow=1.1, jaw=2., fb=8, hem=-2, t=.3),
    dict(back=0, x=-10, y=9, lean=-10, sq=1.06, wide=.97, head=(-1, 1, -.10), cb=(-13, -13), ca=.62, hu=12, hv=24, el=(-6, -24), jaw=4., fb=17, hem=6, f1=(3, -2), f2=(19, -5), pool=.7, t=.4), dict(x=-27, y=5, lean=-19, sq=.95, wide=1.03, head=(-2, 1, -.16), cb=(-13, -9), ca=1.44, hu=9, hv=21, el=(-7, -21), jaw=5., fb=9, fl=1.3, hem=9, f1=(10, -6), f2=(25, -11), t=.5, drops=((-116, -40, 2.4), (-96, -52, 2.), (-138, -34, 2.))), dict(x=-26, y=0, lean=-14, sq=.90, wide=1.05, head=(-2, 3, -.10), ca=1.47, cb=(-14, -8), jaw=1.5, fb=3, fl=.9, hem=2, f1=(4, 0), f2=(19, 0), el=(-7, -18), pool=.8, t=.6, drops=((-126, -14, 2.4), (-88, -26, 2.), (-146, -10, 2.))),
    dict(x=-18, lean=2, sq=.94, head=(1, 2, .08), cb=(-19, -6), ca=1.02, hu=14, hv=26, jaw=.0, eyes=.8, fb=-6, hem=-2, f1=(-2, 0), f2=(14, 0), pool=.9, t=.7, drops=((-128, -1, 2.4), (-90, -1, 2.), (-148, -1, 2.))), dict(x=-9, lean=3, sq=.97, head=(1, 1, .06), cb=(-23, -2), ca=.46, hu=22, hv=33, eyes=.65, brow=.4, fb=-4, hem=-1, f1=BASE['f1'], f2=BASE['f2'], t=.8, drops=()), dict(x=-2, lean=1, sq=1., head=(0, 0, .02), cb=(-26, -1), ca=.10, hu=26, hv=37, el=BASE['el'], eyes=.5, brow=.1, fb=1.5, hem=0, pool=1., t=.92))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: sweep(f, CX - 22, GROUND - 28, 92, 5.4, 4.15, 15, .95, FIRE)
    if i == 5: sweep(f, CX - 38, GROUND - 24, 90, 4.7, 3.5, 10, .55, FIRE); f.glow(blast(CX - 126, GROUND - 23, 21, 1.05, 4, .95), FIRE); dust(f, CX - 118, GROUND - 1, 7, 18, .9, 3)
    if i == 6: f.glow(blast(CX - 128, GROUND - 26, 20, .42, 6), FIRE); dust(f, CX - 116, GROUND - 2, 7, 22, .7, 3)
    return f
CT = steps(BASE, None, dict(cb=(-32, -1), ca=.01, hu=24, el=(-6, -17), head=(-1, 1, -.05), eyes=.8, t=.08), dict(pray=1, cb=(-37, -1), ca=0., x=1, sq=.95, head=(-1, 2, -.12), el=(-5, -16), eyes=.5, t=.17), dict(sq=.90, wide=1.03, head=(-2, 4, -.24), eyes=.12, jaw=1.4, fl=1.15, t=.25), dict(head=(-2, 2, -.12), jaw=3.4, fl=1.4, t=.33), dict(head=(-2, 5, -.28), jaw=.9, fl=1.5, t=.42), dict(head=(-1, 2, -.10), jaw=3.8, t=.5), dict(head=(-2, 5, -.28), jaw=.9, t=.58), dict(head=(-1, 2, -.12), jaw=3.4, fl=1.4, t=.67), dict(sq=.94, wide=1.01, head=(-1, 2, -.14), jaw=0., eyes=.3, fl=1.2, t=.75), dict(pray=0, sq=.98, wide=1., x=0, cb=(-32, -1), hu=24, el=(-6, -17), head=(-1, 1, -.04), eyes=.75, fl=1.05, t=.85), None)
WORDS = (((0, -3), (0, 3)), ((-2, -1), (2, -1)))                         # what he says so fast: little crosses and scraps
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:
        d, an = np.hypot(X - CX - 2, Y - GROUND + 36), np.arctan2(Y - GROUND + 36, X - CX - 2)
        for R, l, c in ((36, 17 + 2 * (i % 2), 0.), (38, 9 - 2 * (i % 2), tau / 32)):                              # the glory of a cheap print
            u = (an + c + math.pi) % (tau / 16) - tau / 32; k = (d - R) / l; f.glow(np.where((k > 0) & (k < 1) & (Y < GROUND - 6) & (np.abs(u) * d < 1.5 * (1 - k) + .35), 1.05 - .75 * k - .06 * abs(i - 6), 0) * (~f.solid), FIRE)
        for n in range(7):
            q = ((i - 4) * .17 + n / 7.) % 1; x, y = CX - 16 - 18 * math.sin(q * 5 + n) - 8 * q, GROUND - 40 - 64 * q
            for a, b in WORDS if n % 2 else WORDS[1:]: f.glow(np.where((np.abs(X - .5 - round(x)) <= abs(b[0])) & (np.abs(Y - .5 - round(y) - (a[1] + b[1]) / 2) <= max(.4, abs(b[1]) if a[0] == b[0] else .4)), .95 - .5 * q, 0) * (~f.solid), GOLD)
    return f
HT = steps(BASE, dict(x=8, lean=12, sq=.97, head=(3, -1, .30), cb=(-28, -4), ca=.22, hu=30, hv=40, el=(-9, -23), eyes=0., jaw=4., brow=-1., fb=-11, fl=.8, hem=-4, f1=(0, -3), t=.1, drops=((-50, -88, 2.), (-58, -70, 1.6))), dict(x=14, lean=16, sq=.94, head=(5, 0, .42), cb=(-31, -5), ca=.30, el=(-11, -25), jaw=4.6, fb=-14, fl=.55, hem=-6, f1=(2, -6), t=.2, drops=((-62, -78, 2.), (-72, -52, 1.6))), dict(x=12, lean=7, sq=.96, head=(2, 1, .16), cb=(-29, -2), ca=.16, jaw=1.6, eyes=.3, fb=5, fl=.7, hem=2, f1=BASE['f1'], t=.35, drops=((-70, -40, 2.), (-80, -18, 1.6))), dict(x=8, lean=1, sq=.97, head=(0, 2, -.05), ca=.0, cb=(-27, -1), el=(-6, -18), jaw=0., eyes=1., brow=.8, fb=3, fl=.85, hem=1, t=.5, drops=((-74, -1, 2.), (-84, -1, 1.6))), dict(x=4, lean=-1, head=(0, 1, -.03), ca=.02, eyes=.8, brow=.6, fl=1., fb=1, hem=0, t=.65, drops=()), dict(x=1, lean=0, sq=1., head=(0, 0, 0), hu=27, hv=38, el=BASE['el'], eyes=.6, brow=.2, fb=0, t=.85), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=11, lean=5, sq=.98, head=(1, 0, .10), cb=(-28, -1), ca=.10, el=(-6, -19), jaw=3., eyes=.9, brow=-1., fb=6, fl=.5, hem=1, f1=BASE['f1'], drops=(), t=.3), dict(x=9, lean=1, head=(0, 0, -.04), ca=.04, fl=.18, fb=2, eyes=1., jaw=1., t=.38), dict(fl=0., puff=1., cl=80, eyes=.6, jaw=0., brow=-.5, head=(0, 1, -.10), smoke=1.3, t=.46), dict(cl=68, x=8, y=-3, head=(-1, 3, -.18), eyes=.35, puff=.8, pool=1.12, wax=.18, t=.54), dict(cl=53, y=-9, head=(-1, 4, -.24), eyes=.12, el=(-7, -20), puff=.5, pool=1.22, wax=.42, hu=24, hv=33, t=.62), dict(cl=38, y=-16, head=(-1, 4, -.22), eyes=0., pool=1.3, wax=.72, puff=.2, hu=20, hv=28, smoke=1.1, t=.7), dict(cl=25, y=-23, head=(-1, 3, -.16), pool=1.36, wax=.98, puff=0., pray=1, el=(0, -14), t=.78), dict(cl=15, y=-29, head=(-1, 2, -.10), wax=1.14, pool=1.42, t=.86), dict(cl=9, y=-32, wax=1.2, pool=1.45, smoke=.9, t=.94), dict(cl=7, y=-33, smoke=.7, t=1.02), dict(smoke=.5, t=1.1), dict(smoke=.3, t=1.18), dict(smoke=0.1, t=1.26))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'apprentice', FIRE, WAX
