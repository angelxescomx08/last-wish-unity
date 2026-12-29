"""Charco de Lava: it is a puddle until something falls in. Then it is a wave with an appetite."""
import kit; CANVAS = (330, 170, 194, 150); kit.canvas(*CANVAS)
from kit import *
LAVA = ramp('4c0a1c', 'a81c1c', 'e4501a', 'fb9424', 'ffcc48', 'fff2a0'); ROCK = ramp('0a141c', '182a34', '2c4850', '4e7074', '84a29c', 'c4d8c8'); MAW = ramp('22060f', '3e0a18', '6a1220', '9c1e20'); EYEB = ramp('9a7a5c', 'e8d8a8', 'fffce8'); VAPOR = ramp('2c3c4c', '4a6070', '7a949c', 'b4c8c4'); HEAT = ramp('6a1018', 'd4381a', 'ff8a24', 'ffc84c', 'fff0a0', 'ffffee')
PALETTE = LAVA + ROCK + MAW + EYEB + VAPOR
#  sp: the back of the wave, from the floor to the tip that curls; wd: how thick it is at each point; pud: left and right end of the puddle and its depth; maw: the hollow under the crest; drip: how long its fangs of lava hang; crust: how much of it is stone (0 the plates it always wears, 1 all of it); lids; bub: bubbles (x, radius, how much of its life)
BASE = dict(sp=((23., -6.), (31., -34.), (20., -58.), (-4., -70.), (-29., -63.), (-41., -46.)), wd=(27., 18., 15., 14., 11., 3.5), pud=(-47., 49., 9.), maw=1., drip=(1., 1., 1., 1.), crust=0., lids=(.18, .24), look=(-1., .5), jaw=1., t=0., bub=(), cold=0., eyes=1., eye1=1.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); G = lambda q: (CX + q[0], min(GROUND + .5, GROUND + q[1])) + tuple(q[2:]); P = lambda *L: [G(q) for q in L]; S = [G(q) for q in p['sp']]; W_ = p['wd']; t = p['t']; cr = p['crust']; th = np.linspace(0, 1, 6)
    def at(u, o=0., s=0.):                                         # a point of the wave: u along its back, o outwards (in thicknesses), s along
        a, b = curve(S, max(0, u - .02)), curve(S, min(1, u + .02)); d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; tx, ty = (b[0] - a[0]) / d, (b[1] - a[1]) / d; c = curve(S, u); w = np.interp(u, th, W_); return c[0] - ty * o * w + tx * s, c[1] + tx * o * w + ty * s, tx, ty, w
    def rock(q, lo=0., seam=.62):                                  # a plate of crust: the fire shows all round it
        x, y = np.mean([a[0] for a in q]), np.mean([a[1] for a in q]); big = poly([(x + (a - x) * 1.22, y + (b - y) * 1.26) for a, b in q]) & f.solid
        if seam * (1 - p['cold']) > .1: f.glow(np.where(big, seam * (1 - p['cold']) * (.75 + .4 * noise(X * .2, Y * .2 - t * 4, 6)), 0), HEAT)
        m = poly(q); f.part(m, ROCK, .36 + lo + np.where((X - x) * .5 + (Y - y) < -1.6, .26, 0) - np.where((X - x) * .7 + (Y - y) > 3.4, .16, 0) + .22 * (noise(X * .4, Y * .4, 3) - .5), .35, line=ROCK[0] if p['cold'] > .5 else LAVA[1]); return m
    def flow(m, v, lo=0.):                                         # what runs down it: streaks that follow the curl
        c = G((p['sp'][4][0] + 10, p['sp'][4][1] + 20)); d = np.hypot(X - c[0], Y - c[1]); a = np.arctan2(Y - c[1], X - c[0]); st = np.sin(d * .62 + 2.6 * noise(a * 2.2 - t * 2 * 0, d * .06, 4) + 1.2 * np.sin(a * 2 - tau * t)); f.part(m, LAVA, v + lo + .15 * st, .4); return st
    x0, x1, dp = p['pud']
    # the puddle, behind
    f.form(P((x0 + 6, -1), (x0 + 12, -dp * .8), (x0 + 34, -dp * 1.2), ((x0 + x1) / 2, -dp * 1.3), (x1 - 30, -dp * 1.2), (x1 - 10, -dp * .8), (x1 - 4, -1)), LAVA, 4, -.18)
    # the hollow of the wave: its mouth
    k = p['maw']
    if k > .05:
        I = [at(u, -.55)[:2] for u in (.18, .32, .46, .6, .74, .88)]; b = G((p['sp'][0][0] - 30 - 22 * k, -4)); m = ring(I + [(I[-1][0] + 3, I[-1][1] + 8), ((I[-1][0] + b[0]) / 2 + 9 * k, (I[-1][1] + b[1]) / 2 + 4), b, (b[0] + 30, GROUND - 2)]); c = I[3]
        q = np.clip((Y - c[1]) / max(8, GROUND - c[1]), 0, 1); f.part(m, MAW, .12 + .72 * q ** 1.4 + .16 * np.sin((X - c[0]) * .35 + 5 * noise(X * .08, Y * .08, 2) + (Y - c[1]) * .12)); hot = np.where(m, np.clip(q * 1.2 - .62, 0, 1) * (.8 + .5 * noise(X * .2, Y * .16 - t * 6, 8)), 0); f.glow(np.where(hot > .16, hot * (1 - p['cold']), 0), HEAT)
    # the wave
    m, v, u_, d_ = tube(S, W_, 60); base = ring(P((p['sp'][0][0] - 34, 0), (p['sp'][0][0] - 27, -7), (p['sp'][0][0] - 21, -15), (p['sp'][0][0] + 4, -20), (p['sp'][0][0] + 23, -15), (p['sp'][0][0] + 29, -6), (p['sp'][0][0] + 34, 0))); vb = relief(base, 9); al = m | base; v = np.where(m, np.where(base, np.maximum(v, vb), v), vb); flow(al & (Y < GROUND + .5), v, -.15)
    for u, o, w, k in ((.30, .15, 1.7, .8), (.46, .2, 1.5, .8), (.62, .1, 1.3, .7)):          # the brightest currents
        L = [at(u + z * .055, o + .25 * math.sin(tau * (t + u) + z))[:2] for z in range(4)]; f.glow(np.where(al, tube(L, (.5, w, w, .4), 24)[0] * k * (1 - p['cold']) * (1 - cr), 0), HEAT)
    # fangs: what hangs from the crest
    for n, (u, z, w) in enumerate(((.97, 10, 3.2), (.86, 13, 2.8), (.745, 8, 2.4), (.62, 11, 2.8))):
        z *= p['drip'][n]; x, y, _, _, tw = at(u, -.72)
        if z > 1: f.limb([(x, y - 3), (x - .4, y + z * .5), (x, y + z)], (w, w * .62, w * .8), LAVA, .16, n=18); f.orb(x, y + z, w * .82, w, LAVA, .22); f.flat((np.abs(X - x + .9) < .6) & (np.abs(Y - y - z + .6) < .9), LAVA[5])
    # plates of crust on its back, like the shell of something
    for n, (u, o, L, w, z) in enumerate(((.13, .62, 9., 8., .06), (.25, .74, 8.6, 6.8, 0.), (.375, .72, 8.4, 6.6, .06), (.50, .74, 8., 6., .1), (.19, .02, 6.6, 5.6, -.06), (.31, .08, 5.4, 4.6, 0.), (.86, .60, 5.4, 4., .1))):
        x, y, tx, ty, _ = at(u, o); r = .25 * math.sin(n * 2.3); c, s = tx * math.cos(r) - ty * math.sin(r), ty * math.cos(r) + tx * math.sin(r); rock([(x + a * L * c - b * w * s, y + a * L * s + b * w * c) for a, b in ((-1, -.3), (-.55, -1), (.45, -.9), (1, -.15), (.7, .85), (-.4, 1))], z)
    if cr > .03:                                                   # it hides under its own crust, plate by plate
        for n, (u, o) in enumerate(((.03, -.55), (.02, .1), (.10, .7), (.16, -.45), (.17, .12), (.26, .66), (.29, -.5), (.32, .1), (.42, .62), (.45, -.45), (.48, .08), (.60, -.5), (.63, .2), (.80, .62), (.78, -.35), (.80, .12), (.92, .5), (.92, -.3), (.99, 0.))):
            k = min(1, max(0, cr * 2.1 - .055 * ((n * 7) % 19)))
            if k > .1: x, y, tx, ty, w = at(u, o); r = .5 * math.sin(n * 2.3); c, s = tx * math.cos(r) - ty * math.sin(r), ty * math.cos(r) + tx * math.sin(r); L, w = (8.4 + (n * 5 % 4) * .7) * k, (7.2 + (n * 3 % 4) * .7) * k; rock([(x + a * L * c - b * w * s, min(GROUND, y + a * L * s + b * w * c)) for a, b in ((-1, -.4), (-.4, -1), (.55, -.9), (1, 0), (.6, .95), (-.5, .9))], .16 * (o > .5) - .10 * (o < -.2), .62)
    if p['eyes'] > .05:                                            # two bubbles that did not burst: they are its eyes
        for n, (u, R, s) in enumerate(((.70, 8.4, 1), (.555, 9.6, -1))):
            x, y, tx, ty, w = at(u, .5); g = p['eyes'] if n else p['eye1']; R *= g
            if g < .1: continue
            f.orb(x, y, R + 1.6, R + 1.2, LAVA, .02); mm, nx, ny = f.orb(x, y - .4, R - .6, R - .8, EYEB, .30); lx, ly = p['look']; q = (x + lx * R * .36, y - .4 + ly * R * .34)
            f.flat(mm & (np.hypot(X - q[0], Y - q[1]) < R * .47), LAVA[2]); f.flat(mm & (np.hypot(X - q[0], Y - q[1]) < R * .30), MAW[0]); f.flat((np.abs(X - q[0] + 1.6) < .8) & (np.abs(Y - q[1] + 1.8) < .8), EYEB[2])
            o = p['lids'][n]; c = (Y - y) * 1. - (X - x) * .30 * s; lid = (np.hypot(X - x, Y - y) < R + 1.4) & (c < -R + 2.4 * R * o); f.part(lid, ROCK, .55 + .3 * (ny * LY + nx * LX) + .16 * (noise(X * .5, Y * .5, 3) - .5), .35, line=ROCK[0]); e = lid & (c > -R + 2.4 * R * o - 1.5); f.flat(e, ROCK[4])
    # the puddle, in front: the lower jaw, with its broken crust for teeth
    if p['jaw'] > .05:
        for n, (x, h, w) in enumerate(((-46, 8, 4.4), (-37, 13, 5), (-27.6, 9, 4.4), (-18.6, 14, 5), (-9, 9, 4.2))): x = x0 + 56 + x; h *= p['jaw']; q = P((x - w, -dp * .55), (x - w * .5, -dp * .6 - h * .55), (x + .6, -dp * .6 - h), (x + w * .7, -dp * .6 - h * .4), (x + w, -dp * .55)); m = poly(q); f.part(m, ROCK, .5 - .028 * (X - q[2][0]) * 3 + .1 * (noise(X * .5, Y * .5, 2) - .5), .3)
    m = f.form(P((x0, .5), (x0 + 2, -dp * .42), (x0 + 13, -dp * .74), (x0 + 30, -dp * .60), (x0 + 48, -dp * .78), (x0 + 68, -dp * .56), (x1 - 26, -dp * .74), (x1 - 10, -dp * .52), (x1 - 1, -dp * .3), (x1, .5)), LAVA, 4, .06, 0.); w = np.sin(X * .19 + 1.3 * np.sin(Y * .5) + tau * t) * .5 + noise(X * .11 + t * 0, Y * .4, 5); f.flat(m & (w > .98) & (Y < GROUND - 1), LAVA[4]); f.flat(m & (w > 1.16) & (Y < GROUND - 1.6), LAVA[5])
    for x, w, h, z in ((x0 + 10, 7, 2.6, .05), (x0 + 60, 9, 3., 0.), (x1 - 14, 8, 2.6, .05), (x1 - 34, 5, 2., .1)): x += 1.6 * math.sin(tau * t + x); rock(P((x - w, -2.4), (x - w * .5, -2.4 - h), (x + w * .5, -2.2 - h), (x + w, -2.6), (x + w * .4, -.6), (x - w * .5, -.6)), z, .5)
    for x, R, k in p['bub']:                                       # bubbles: they swell, they shine, they go
        if k < .82:
            r = R * (k / .82) ** .6; q = G((x, -dp * .5 - r * .35)); f.orb(q[0], q[1], r, r, LAVA, .12); f.flat((np.hypot((X - q[0] + r * .4), (Y - q[1] + r * .42)) < max(.8, r * .22)), LAVA[5]); r > 3 and f.stroke([(q[0] + r * .2, q[1] + r * .6), (q[0] + r * .62, q[1] + r * .2), (q[0] + r * .66, q[1] - r * .2)], LAVA[4], .5)
        else: q = G((x, -dp * .6 - R * .5)); sparks(f, [(q[0] + math.cos(a) * R * 1.3, q[1] - 1 - abs(math.sin(a)) * R * 1.4, 1.) for a in (.3, 1.1, 2., 2.8)], HEAT)
    f.p = p; return f
def chill(f, k, r=None):                                           # it goes cold from the tip to the root
    x0, y0 = CX + 34, GROUND; d = np.hypot(X - x0, (Y - y0) * 1.1) + 10 * noise(X * .16, Y * .16, 4); far = f.solid & (d > 124 * (1 - k)); f.lit &= ~far
    for a, c in list(zip(LAVA, [ROCK[0], ROCK[1], ROCK[1], ROCK[2], ROCK[3], ROCK[4]])) + list(zip(MAW, [INK, ROCK[0], ROCK[0], ROCK[1]])): f.rgb[far & (f.rgb == np.array(a, np.uint8)).all(-1)] = c
    e = grow(far) & f.solid & ~far; f.glow(np.where(e, .55, 0), HEAT)
def idle(i):
    t, b, l, l2, l3 = sway(i); B = BASE['sp']; q = [(0, 0), (.6 * l, -.6 * b), (1.2 * l, -1.4 * b), (1.6 * l2, -1.8 * b), (2.2 * l2, -1.6 * b + .5 * l2), (2.8 * l3, -1.4 * b + 1.4 * l3)]; d = lambda k: .75 + .5 * (((t * 2 + k) % 1) ** 1.4)
    look = (-1., .5) if not 8 <= i <= 14 else (-.7, 1.1) if i < 14 else (-.9, .8); bub = [(x, r, ((t * v + z) % 1)) for x, r, v, z in ((-34, 5.4, 1, .1), (44, 4.6, 1, .55), (-14, 3.6, 2, .3), (30, 3, 2, .8))]                  # it looks at its own bubbles
    return figure(sp=tuple((x + u, y + v) for (x, y), (u, v) in zip(B, q)), wd=tuple(w * (1 + .02 * b) for w in BASE['wd']), drip=(d(0), d(.35), d(.6), d(.85)), pud=(-47 - 1.4 * l2, 49 + 1.4 * l3, 9 + .5 * l), t=t, lids={19: (.55, .6), 20: (1.05, 1.05), 21: (.6, .65)}.get(i, (.18 + .05 * l, .24 + .05 * l)), look=look, bub=bub, jaw=1 + .06 * b)
AT = steps(BASE, None, dict(sp=((22, -6), (34, -34), (28, -60), (6, -75), (-19, -72), (-33, -57)), drip=(.7, .8, .7, .8), lids=(.32, .38), jaw=.9, t=.1), dict(sp=((20, -6), (39, -32), (40, -61), (21, -82), (-4, -85), (-20, -73)), wd=(27, 17.4, 14.6, 13.6, 10.8, 3.6), pud=(-44, 56, 9), drip=(.5, .6, .5, .6), lids=(.12, .16), jaw=.8, maw=.8, look=(-1, .7), t=.2, bub=((-30, 6, .6), (40, 5, .5))), dict(sp=((18, -6), (42, -29), (50, -59), (38, -85), (14, -97), (-5, -91)), wd=(28, 17, 14, 13, 10.6, 4), pud=(-38, 58, 10), drip=(.4, .4, .4, .4), lids=(0, .04), jaw=.7, maw=.7, t=.3, bub=((-24, 7, .7), (46, 6, .7))),
    dict(sp=((14, -6), (22, -38), (-2, -68), (-37, -75), (-66, -60), (-81, -38)), wd=(31, 18.6, 15, 14, 12, 5), pud=(-72, 52, 10), drip=(1.2, 1.5, 1.2, 1.4), lids=(.3, .36), look=(-1.1, .9), jaw=1.3, maw=1.2, t=.4, bub=()), dict(sp=((-4, -6), (-9, -30), (-35, -44), (-65, -39), (-90, -22), (-103, -5)), wd=(33, 19, 15, 14, 13, 9), pud=(-116, 44, 11), drip=(0, .6, .8, 1.), jaw=0., maw=.45, lids=(.6, .64), t=.5), dict(sp=((-12, -5), (-22, -20), (-46, -28), (-72, -24), (-96, -13), (-110, -4)), wd=(31, 17, 13.6, 12.6, 11.6, 8), pud=(-124, 38, 11), maw=0., drip=(0, 0, 0, 0), lids=(.9, .95), t=.6, bub=((-84, 6, .5), (20, 5, .5), (-30, 4, .7))),
    dict(sp=((4, -6), (6, -26), (-10, -40), (-32, -40), (-51, -28), (-60, -12)), wd=(30, 18, 15, 13.6, 11, 5), pud=(-88, 48, 10), jaw=.4, maw=.5, drip=(.2, .4, .5, .6), lids=(.5, .55), look=(-1, .5), t=.7, bub=((-70, 6, .9), (26, 5, .9), (-24, 4, .4))), dict(sp=((17, -6), (24, -32), (10, -52), (-13, -62), (-36, -54), (-47, -37)), wd=(28, 18, 15, 14, 11, 4), pud=(-62, 52, 9.4), jaw=.8, maw=.85, drip=(1.2, 1.3, 1., 1.), lids=(.3, .36), t=.8, bub=((-40, 5, .5),)), dict(sp=((22.6, -6), (31, -35), (20, -60), (-4, -72), (-29, -65), (-41, -48)), wd=BASE['wd'], pud=BASE['pud'], jaw=1., maw=1., drip=(1., 1., 1., 1.), lids=BASE['lids'], t=.92, bub=()))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: [f.limb([(CX - 84 + a, GROUND - 50 + b), (CX - 86 + a, GROUND - 44 + b)], (2.4, 1.2), LAVA, .2, n=8) for a, b in ((-8, 4), (-2, -14), (6, 18), (-16, 22))]
    if i == 5:
        f.glow(blast(CX - 116, GROUND - 22, 38, 1.05, 4, 1.1) * (~f.solid), HEAT); dust(f, CX - 96, GROUND - 1, 8, 56, .9, 4, VAPOR)
        f.form([(CX - 112 + a[0], GROUND + a[1]) + a[2:] for a in ((-22, 0), (-35, -15), (-54, -28, 1), (-30, -27), (-34, -52, 1), (-15, -36), (-7, -74, 1), (4, -38), (21, -60, 1), (15, -31), (37, -42, 1), (23, -14), (18, 0))], LAVA, 6, .02, .25)
        for a, b, r in ((-60, -36, 2.2), (-38, -61, 2.6), (-8, -84, 3.), (26, -69, 2.4), (44, -49, 1.9)): f.orb(CX - 112 + a, GROUND + b, r, r * 1.2, LAVA, .15)
    if i == 6: f.glow(blast(CX - 124, GROUND - 20, 36, .4, 6, 1.) * (~f.solid), HEAT); dust(f, CX - 90, GROUND - 3, 9, 60, .8, 6, VAPOR); [f.orb(CX - 124 + a, GROUND + b, r, r * 1.2, LAVA, .12) for a, b, r in ((-32, -40, 2.4), (-14, -56, 2.8), (12, -50, 2.2), (26, -34, 1.8))]
    return f
CT = steps(BASE, None, dict(sp=((22, -6), (28, -30), (16, -50), (-6, -60), (-29, -52), (-39, -35)), lids=(.4, .45), crust=.10, t=.1), dict(sp=((18, -6), (25, -25), (13, -42), (-7, -48), (-26, -39), (-34, -23)), wd=(29, 21, 18, 16, 13, 6), maw=.6, jaw=.7, drip=(.5, .5, .5, .5), lids=(.6, .62), crust=.28, look=(-1, .9), t=.2), dict(sp=((13, -6), (20, -21), (10, -35), (-7, -39), (-23, -30), (-30, -13)), wd=(31, 24, 21, 19, 16, 11), maw=0., jaw=.4, drip=(0, 0, 0, 0), lids=(.85, .85), crust=.55, t=.3), dict(crust=.8, lids=(1.05, 1.05), t=.4, sp=((12, -6), (18, -20), (9, -33), (-7, -37), (-22, -28), (-29, -12))), dict(crust=1., jaw=.2, eyes=.6, eye1=.6, t=.5), dict(sp=((12, -6), (18, -21), (9, -34), (-7, -38), (-22, -29), (-29, -12)), eyes=.75, eye1=.7, lids=(.5, .55), look=(-1, 0), t=.6), dict(look=(.9, 0), t=.68), dict(lids=(.35, .4), look=(-1, .3), crust=.92, t=.75), dict(sp=((17, -6), (24, -27), (13, -44), (-7, -52), (-27, -43), (-36, -27)), wd=(29, 20, 17, 15, 12, 5), crust=.5, eyes=.95, eye1=.95, maw=.7, jaw=.6, drip=(.4, .4, .4, .4), lids=(.3, .35), t=.84), dict(sp=((22, -6), (30, -33), (19, -56), (-4, -67), (-29, -60), (-40, -43)), wd=(27.4, 18.4, 15.4, 14.2, 11, 3.8), crust=.15, eyes=1., eye1=1., maw=1., jaw=.95, drip=(.8, .8, .8, .8), look=(-1, .5), lids=(.2, .26), t=.93), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 3 <= i <= 9:                                                # it hisses as it cools
        k = i - 3; f.smoke([(CX - 34 + 15 * a + 5 * math.sin(a * 2 + k), GROUND - 42 - 16 * (a % 3 > 0) - 5 * k - 6 * (a * 5 % 4), max(0, (6.4 - abs(k - 2.5) * 1.3) * (.7 + .3 * (a % 2))), .95) for a in range(6)], VAPOR, seed=4)
    if 4 <= i <= 8: q = (Y - GROUND + 60) * .5 + (X - CX) * .9; g = -46 + 24 * (i - 4); m = f.solid & (np.abs(q - g) < 2.2) & (Y < GROUND - 9) & (f.rgb == np.array(ROCK, np.uint8)[:, None, None]).all(-1).any(0); f.flat(m, ROCK[5])
    return f
HT = steps(BASE, dict(sp=((28, -6), (44, -32), (40, -58), (18, -74), (-8, -74), (-26, -64)), lids=(0, 0), look=(-.4, -.4), drip=(1.6, 1.8, 1.4, 1.6), jaw=.6, maw=.9, pud=(-46, 62, 9), t=.1), dict(sp=((30, -6), (50, -28), (51, -55), (31, -74), (5, -78), (-15, -72)), drip=(2., 1.8, 1.6, 1.6), jaw=.4, pud=(-42, 66, 8), lids=(.9, .1), t=.2, crust=.12), dict(sp=((27, -6), (36, -26), (26, -46), (2, -57), (-24, -50), (-38, -33)), drip=(.6, .7, .6, .7), jaw=.8, pud=(-52, 60, 10), lids=(.6, .5), look=(-1, .6), crust=.34, t=.35), dict(sp=((22, -6), (29, -33), (16, -59), (-9, -72), (-34, -63), (-46, -44)), crust=.30, lids=(.42, .5), look=(-1.1, .5), jaw=1.1, maw=1., drip=(1.1, 1.1, 1., 1.), pud=(-55, 54, 9), t=.5), dict(sp=((23, -6), (32, -34), (21, -57), (-3, -69), (-28, -62), (-40, -45)), crust=.2, lids=(.3, .36), jaw=1., pud=(-52, 54, 9), t=.7), dict(sp=BASE['sp'], crust=.1, lids=(.2, .26), look=(-1, .5), t=.9), None)
def hurt(i):
    f = idle(0) if i == 6 else figure(**HT[i])
    if i in (1, 2, 3): [f.orb(CX - 34 - 9 * a - 5 * i, GROUND - 66 - 6 * a + (i - 1) * (12 + 3 * a), 2.6 - .3 * a, 2.8 - .3 * a, LAVA if a % 2 else ROCK, .12) for a in range(4)]
    return f
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(sp=((26, -6), (36, -34), (28, -60), (5, -74), (-20, -70), (-34, -56)), lids=(0, 0), look=(-.6, .6), drip=(1., 1., 1., 1.), jaw=.8, maw=1., crust=0., pud=(-50, 58, 9), t=.3, cold=.12), dict(sp=((25, -6), (34, -34), (24, -60), (0, -73), (-26, -67), (-39, -51)), look=(-1.1, .9), cold=.36, t=.4), dict(cold=.6, look=(.2, 1.1), t=.45), dict(cold=.84, look=(1.1, .5), lids=(0, .1), t=.5), dict(cold=1., look=(-1., .3), lids=(.1, .1)), dict(eye1=0., look=(-1.1, .2), lids=(0, 0)), dict(eyes=0.), dict(sp=((18, -4), (22, -18), (12, -30), (-8, -34), (-28, -26), (-40, -12)), wd=(27, 18, 14, 12, 10, 6), crust=.62, maw=0., drip=(0, 0, 0, 0), jaw=.5), dict(sp=((14, -3), (18, -9), (8, -15), (-10, -16), (-26, -12), (-40, -6)), wd=(24, 13, 11, 10, 8, 5), crust=1., jaw=.3), dict(wd=(24, 12, 10, 9, 8, 5), sp=((14, -3), (18, -8), (8, -13), (-10, -14), (-26, -10), (-40, -5))))
def death(i):
    p = DT[min(i, len(DT) - 1)]; f = figure(**p)
    if p['cold'] > .05: chill(f, p['cold'])
    if 3 <= i <= 6: f.smoke([(CX - 34 + 16 * a + 5 * math.sin(a * 2.3 + i), GROUND - 80 - 13 * (a * 3 % 4) * .6 - 6 * (i - 3), 6.8 - .8 * abs(i - 4.5) - a * 5 % 4, .95) for a in range(6)], VAPOR, seed=5)
    if i in (7, 8): x, y = ((-26, -78), (-4, -84))[i - 7]; f.glow(np.where(np.abs(np.hypot(X - CX - x, Y - GROUND - y) - 11) < 1, .7, 0) * (noise(X * .4, Y * .4, 3) > .45), HEAT); sparks(f, [(CX + x + 15 * math.cos(a), GROUND + y + 13 * math.sin(a), 1.3) for a in (0, 1.1, 2., 3.1, 4.2, 5.3)], HEAT)       # pop. And pop
    if i in (9, 10, 11): dust(f, CX - 6, GROUND - 2, 11, 56, 1.4 - .35 * (i - 9), 5, VAPOR)
    if i in (9, 10): [f.orb(CX + x, min(GROUND - 3, GROUND + y + 22 * (i - 9)), 3.4, 3., ROCK, .1, tex=.3) for x, y in ((-56, -34), (-20, -48), (34, -44), (52, -26))]
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'salamander', HEAT, LAVA
