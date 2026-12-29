"""Pez Globo: somebody tied a string to him so that he would not get away. He has been swollen with indignation ever since."""
import kit; CANVAS = (272, 164, 164, 142); kit.canvas(*CANVAS)
from kit import *
GOLD = ramp('2c1410', '7a3c18', 'c87420', 'f0a830', 'ffd45c', 'fff2a8'); SPOT = ramp('1e0c14', '45202a', '74402c', 'a0683a'); BELLY = ramp('5c4a5e', 'a4909a', 'dcccc0', 'fbf4e0'); FIN = ramp('0c2e40', '17687c', '32aeb0', '9ceadc'); LIP = ramp('5a1c30', 'b4485a', 'f08c84', 'ffc8b0'); IRON = ramp('10121e', '2e3246', '5c6480', '9aa8bc', 'd8e4e8'); RED = ramp('5a1020', 'c02c3c', 'f07060'); LEAF = ramp('1c4424', '5a9a38'); AQUA = ramp('0c4a5c', '1f9cae', '6ce8dc', 'f0fffa')
PALETTE = GOLD + SPOT + BELLY + FIN + LIP + IRON + RED + LEAF
def _thorns(n=50):
    out = []
    for i in range(n):
        y = 1 - 2 * (i + .5) / n; r = math.sqrt(1 - y * y); a = i * 2.399963 + .4; v = (r * math.cos(a), y, r * math.sin(a))
        if v[2] > .55 and abs(v[0]) < .74 and -.62 < v[1] < .42: continue     # not in the face
        out.append(v)
    return out
THORN = _thorns()
#  c: middle of the ball; R: how swollen (rx, ry); yaw, pitch, roll: where the face looks; th: how much the thorns stand; lid: how far the lids fall; look: the pupils; mouth: 0 pout, 1 round and open; fl: the little fins; kn: where the weight is; slack: how the string hangs
BASE = dict(c=(0., -58.), R=(30., 29.), yaw=.50, pitch=.05, roll=0., th=.27, lid=.34, slant=.5, look=(-.35, .1), mouth=0., fl=0., tail=0., kn=(6., -1.), slack=5., flat=0., red=0., stuck=1., cross=0., puff=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); cx, cy = CX + p['c'][0], GROUND + p['c'][1]; rx, ry = p['R']; S = min(rx, ry) / 30 if p['flat'] < .5 else .62
    a, b, g = p['yaw'], p['pitch'], p['roll']; ca, sa, cb, sb, cg, sg = math.cos(a), math.sin(a), math.cos(b), math.sin(b), math.cos(g), math.sin(g)
    M = np.array([[cg, -sg, 0], [sg, cg, 0], [0, 0, 1]]) @ np.array([[ca, 0, -sa], [0, 1, 0], [sa, 0, ca]]) @ np.array([[1, 0, 0], [0, cb, sb], [0, -sb, cb]])       # local (right, down, towards us) to the screen
    def at(v, k=1.): q = M @ np.array(v, float); return cx + q[0] * rx * k, cy + q[1] * ry * k, q[2]
    Z = lambda *L: [(cx + (q[0] * cg - q[1] * sg) * rx, cy + (q[0] * sg + q[1] * cg) * ry) + tuple(q[2:]) for q in L]
    # the weight and the string
    kx, ky = CX + p['kn'][0], GROUND + p['kn'][1]; nub = Z((.06, 1.0), (.10, 1.17)); s0 = nub[1]; md = ((s0[0] + kx) / 2 + p['slack'], (s0[1] + ky - 13) / 2 + abs(p['slack']) * .3)
    def weight():
        f.form([(kx - 8, ky + .6, 1), (kx - 6, ky - 8), (kx - 3, ky - 10), (kx + 3, ky - 10), (kx + 6, ky - 8), (kx + 8, ky + .6, 1)], IRON, 4, .06); f.flat((np.abs(np.hypot(X - kx, Y - ky + 12) - 2.4) < .9) & (Y < ky - 9.4), IRON[3]); f.stroke([(kx - 5.6, ky - 5), (kx + 5.6, ky - 5)], IRON[1], .5); f.stroke([(kx - 4.4, ky - 8), (kx - 6, ky - 1)], IRON[4], .5)
    m = tube([s0, md, (kx, ky - 13)], (.75, .75), 60)[0]; f.flat(m, BELLY[2]); f.flat(m & ((X + Y).astype(int) % 4 == 0), BELLY[1]); weight()
    def thorn(v, near):
        x0, y0, z = at(v, .97)
        if (z > 0) != near: return
        L = 1 + p['th'] * (1.25 if v[1] < .3 else .9); x1, y1, _ = at(v, L); x1 += 0; w = 2.5 * min(1.1, S); d = math.hypot(x1 - x0, y1 - y0)
        if z > .35: y1 -= 2.4 * p['th'] * 4 * z * S                 # those that point at us: seen from a bit above
        d = math.hypot(x1 - x0, y1 - y0) or 1; ux, uy = (x1 - x0) / d, (y1 - y0) / d; f.slab([(x0 - uy * w, y0 + ux * w), (x1, y1), (x0 + uy * w, y0 - ux * w)], BELLY, .9 if near else .62, line=GOLD[0]); q = poly([(x0, y0), (x1, y1), (x0 + uy * w * (1 if ux * .5 - uy * .5 > 0 else -1), y0 - ux * w * (1 if ux * .5 - uy * .5 > 0 else -1))]); f.ink(q, BELLY, np.full((H, W), .35), 0)
        if d > 5: f.flat(np.hypot(X - x1, Y - y1) < .8, BELLY[3])
    # tail and back fin
    fl, tl = p['fl'], p['tail']
    m = f.form(Z((.84, -.06), (1.16, -.26 + .1 * tl), (1.54, -.52 + .34 * tl), (1.62, -.30 + .36 * tl, 1), (1.46, -.02 + .36 * tl), (1.60, .30 + .3 * tl, 1), (1.42, .40 + .3 * tl), (1.14, .24 + .1 * tl), (.86, .16)), FIN, 4, .02)
    for k in (-.3, -.08, .12): f.stroke(Z((.98, .02 + k * .3), (1.26, k + .14 * tl), (1.52, k * 1.5 + .33 * tl)), FIN[0], .5, m)
    m = f.form(Z((.0, -.94), (.10, -1.32), (.36, -1.52 + .05 * tl), (.52, -1.40, 1), (.46, -1.16), (.60, -1.02, 1), (.46, -.80)), FIN, 4, .05); [f.stroke(Z((.2 + k * .1, -.95), (.24 + k * .13, -1.2), (.32 + k * .13, -1.42 + k * .14)), FIN[0], .5, m) for k in range(3)]
    for v in THORN: thorn(v, False)
    f.form([nub[0], (nub[1][0] - 3.4, nub[1][1] + 1.5), (nub[1][0] + 3.4, nub[1][1] + 1.5)] if p['flat'] < .5 else [(cx, cy), (cx - 3, cy + 1), (cx + 3, cy + 1)], BELLY, 2, -.15)
    # the ball: the spots turn with it
    B, v, nx, ny = ball(cx, cy, rx, ry); nx, ny = np.clip((X - cx) / rx, -1, 1), np.clip((Y - cy) / ry, -1, 1); nz = np.sqrt(np.clip(1 - nx * nx - ny * ny, 0, 1)); L = [M[0, i] * nx + M[1, i] * ny + M[2, i] * nz for i in range(3)]
    hot = p['red']; f.part(B, GOLD, v * .98 - .02 + .10 * (noise(X * .3, Y * .3, 8) - .5)); lon = np.arctan2(L[0], L[2]); belly = B & (L[1] > .30 + .05 * np.sin(lon * 9)); rim = B & (np.abs(L[1] - .30 - .05 * np.sin(lon * 9)) < .035); f.ink(belly, BELLY, v * .86 + .16, .5); f.flat(rim, GOLD[1])
    n = noise(L[0] * 3.4 + 7, L[1] * 3.4 + L[2] * 2.2 + 11, 5); sp = B & (n > .63) & (L[1] < .20) & ~((L[2] > .62) & (np.abs(L[0]) < .60) & (L[1] > -.5)); f.ink(sp, SPOT, v * .9, .4)
    if hot > .05: up = (.5 - .5 * L[1]) + .03 * np.sin(lon * 7); g_ = B & (up < hot) & ~sp; f.ink(g_, LIP, v * .86 + .06, .5); f.flat(B & (np.abs(up - hot) < .018) & ~sp, LIP[1])      # the anger goes up like in a thermometer
    if p['flat'] > .5:
        for k in range(-3, 4): f.stroke([(cx + k * rx * .26 - 3, cy - ry * .7), (cx + k * rx * .26 + 1.5, cy), (cx + k * rx * .28 - 1, cy + ry * .8)], GOLD[1], .6, B)
    for v_ in THORN: thorn(v_, True)
    # what has stayed on him: a cork, an apple and one of her cards
    if p['stuck'] > .5:
        def spit(v, k): x0, y0, _ = at(v, .98); x1, y1, _ = at(v, k); return x0, y0, x1, y1, math.atan2(y1 - y0, x1 - x0)
        x0, y0, x1, y1, an = spit((.50, -.74, .45), 1.42); f.limb([(x0, y0), (x1, y1)], (2.2, .8), BELLY, .1, n=14); mx, my = x0 * .45 + x1 * .55, y0 * .45 + y1 * .55; c, s = math.cos(an - .5), math.sin(an - .5); Q = lambda *L: [(mx + u * c - w * s, my + u * s + w * c) for u, w in L]
        f.slab(Q((-5.4, -7.4), (5.4, -7.4), (5.4, 7.4), (-5.4, 7.4)), BELLY, .97, 0, .1); f.slab(Q((-.2, -3.6), (2.8, 0), (-.2, 3.6), (-3.2, 0)), RED, .5, line=BELLY[3]); [f.flat(np.hypot(X - q[0], Y - q[1]) < .9, RED[1]) for q in Q((-3.6, -5.4), (3.6, 5.4))]; f.limb([(mx, my), (x1, y1)], (1.3, .5), BELLY, .0, n=10, line=BELLY[1])
        x0, y0, x1, y1, an = spit((-.38, -.90, -.05), 1.46); f.limb([(x0, y0), (x1, y1)], (2.2, .8), BELLY, .1, n=14); mx, my = x0 * .34 + x1 * .66, y0 * .34 + y1 * .66; f.orb(mx, my, 5.2, 4.9, RED, .12); f.orb(mx - 4.4, my + .6, 2., 2.3, BELLY, .1, line=RED[0]); f.stroke([(mx + .6, my - 4), (mx + 1.6, my - 7)], SPOT[1], .7, np.ones((H, W), bool), 10); f.form([(mx + 1.4, my - 6), (mx + 4, my - 8.4), (mx + 6.6, my - 7), (mx + 4, my - 5.4)], LEAF, 1, .3)
        x0, y0, x1, y1, an = spit((-.62, .74, .30), 1.36); ux, uy = math.cos(an), math.sin(an); f.slab([(x0 + ux * 3 - uy * 2.8, y0 + uy * 3 + ux * 2.8), (x1 + ux * 1 - uy * 3.3, y1 + uy * 1 + ux * 3.3), (x1 + ux * 1 + uy * 3.3, y1 + uy * 1 - ux * 3.3), (x0 + ux * 3 + uy * 2.8, y0 + uy * 3 - ux * 2.8)], SPOT, .82, 0, .4, line=GOLD[0]); f.orb(x1 + ux, y1 + uy, 1.8, 3.4, SPOT, .5, rot=an, line=SPOT[0]); f.flat(np.hypot(X - x1 + 3, Y - y1 + 2) < .8, SPOT[1])
    # face
    k = max(.45, min(1.25, S)); e = [at((.36, -.24, .90)), at((-.44, -.24, .87))]
    mo = p['mouth']; q = at((-.03, .20, .98)); w_, h_ = (8.4 - 2.4 * mo) * k, (4.6 + 4. * mo) * k
    if q[2] > .1:
        for s in (-1, 1): c_ = at((-.03 + s * .34, .16, .93)); f.stroke([(c_[0] - s * .6, c_[1] - 4.4 * k), (c_[0] + s * 1.8 * k, c_[1]), (c_[0] - s * .4, c_[1] + 4 * k)], GOLD[1], .7)
        Q = lambda *L: [(q[0] + (u * cg - w * sg), q[1] + (u * sg + w * cg)) for u, w in L]
        f.form(Q((-w_, 1.4), (-w_ * .7, -h_ * .7), (-w_ * .1, -h_ * (.6 + .4 * mo)), (w_ * .6, -h_ * .75), (w_, 1), (w_ * .62, h_ * .8), (0, h_ * .95), (-w_ * .66, h_ * .85)), LIP, 3, .12)
        f.flat(ring(Q((-w_ * .70, .8), (-w_ * .4, -h_ * .42), (w_ * .4, -h_ * .42), (w_ * .70, .7), (w_ * .4, h_ * .5), (-w_ * .4, h_ * .5))), GOLD[0])
        for u in (-2.5, .2): f.slab(Q((u * k, -h_ * .46), ((u + 2.4) * k, -h_ * .46), ((u + 2.2) * k, -h_ * .46 + (3.7 + .6 * mo) * k), ((u + .2) * k, -h_ * .46 + (3.7 + .6 * mo) * k)), BELLY, .96, line=GOLD[0])
        if mo < .3: f.stroke(Q((-w_ * .8, h_ * 1.1 + 1.4), (0, h_ * 1.1 + 2.4), (w_ * .8, h_ * 1.1 + 1.2)), BELLY[1], .6)
    for (x, y, z), er, sd in ((e[0], 8.6 * k, 1), (e[1], 7.2 * k, -1)):
        if z < .12: continue
        wd = er * (.62 + .38 * min(1, z * 1.1)); f.orb(x, y, wd + 1.3, er + 1.1, GOLD, -.12); f.orb(x, y, wd, er, BELLY, .22, line=GOLD[0]); E = np.hypot((X - x) / wd, (Y - y) / er) < 1
        if p['cross']: [f.stroke([(x - wd * .5, y - u * er * .5), (x + wd * .5, y + u * er * .5)], GOLD[0], .9) for u in (1, -1)]; continue
        lx, ly = p['look'] if sd > 0 else (p['look'][0] + p['puff'] * .9, p['look'][1]); lx -= p['puff'] * .35 * (sd > 0); px, py = x + lx * wd, y + ly * er; ir = er * .50; f.flat((np.hypot((X - px) / (ir * .92), (Y - py) / ir) < 1.18) & E, FIN[0]); f.glow(np.where((np.hypot((X - px) / (ir * .92), (Y - py) / ir) < 1) & E, 1.0 - .55 * np.hypot(X - px + .5, Y - py + 1.) / ir, 0), AQUA); f.flat((np.hypot(X - px, Y - py) < ir * .52) & E, GOLD[0]); f.flat((np.abs(X - px + ir * .4) < .7) & (np.abs(Y - py + ir * .45) < .7) & E, BELLY[3])
        dx, dy = X - x, Y - y; u, w = dx * cg + dy * sg, -dx * sg + dy * cg; lid = E & (w < -er + 2 * er * p['lid'] - sd * u * p['slant'] * .8); f.ink(lid, GOLD, v * .9 + .08, .5); f.flat(grow(lid) & ~lid & E, GOLD[0]); f.lit &= ~lid
    # the two little fins, that never stop
    for v_, sd in (((.97, .22, .18), 1), ((-.86, .34, .40), -1)):
        x, y, z = at(v_, .96)
        if z < -.35: continue
        w = 1. if sd > 0 else -.8; u = fl * sd; Q = lambda *L: [(x + (q[0] * w * cg - q[1] * sg) * S, y + (q[0] * w * sg + q[1] * cg) * S) + tuple(q[2:]) for q in L]
        m = f.form(Q((-3, -2.6), (4, -6 - 5 * u), (11, -7 - 9 * u), (12.6, -3 - 8 * u, 1), (10, 0 - 5 * u), (11.6, 4 - 6 * u, 1), (6, 4.6 - 2 * u), (-2, 3)), FIN, 3, .16); [f.stroke(Q((0, 0), (6, -2 + 2.4 * j - 4 * u), (10.4, -3.6 + 3.4 * j - 7 * u)), FIN[0], .45, m) for j in (0, 1)]
    low = Y > GROUND + 1; f.solid &= ~low; f.lit &= ~low; f.mouth_ = at((-.03, .2, 1.1))[:2]; f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); hic = {15: .5, 16: 1., 17: .55, 18: -.25}.get(i, 0)                # a hiccup, and the shame of it
    return figure(c=(1.2 * l2, -58 - 2. * b - 3.5 * hic), R=(30 + .7 * b + 2.4 * hic, 29 + .7 * b + 2. * hic), yaw=.50 + .07 * l2, pitch=.05 - .05 * l - .06 * hic, roll=.05 * l3, th=.27 + .02 * b + .12 * hic, lid={5: .7, 6: 1.02, 7: .7}.get(i, .34 - .34 * max(0, hic) + .05 * (i in (18, 19, 20))), fl=.55 * math.sin(tau * 4 * t), tail=.7 * math.sin(tau * (2 * t - .1)), slack=5 + 1.6 * l3 - 2.4 * max(0, hic), mouth=.9 * max(0, hic), look=(-.35, .1) if not 19 <= i <= 22 else (.35, -.2), puff=0.)
AT = steps(BASE, None, dict(c=(3, -52), R=(31, 27), yaw=.45, roll=.10, th=.20, lid=.4, slant=.8, slack=9, fl=.6, mouth=.4), dict(c=(12, -44), R=(33, 24), yaw=.42, roll=.26, th=.16, lid=.42, slant=1., slack=14, fl=-.4, tail=.6, mouth=.8), dict(c=(26, -46), R=(26, 32), yaw=.40, roll=.42, th=.14, lid=.36, slant=1.1, slack=2, fl=.9, tail=-1., mouth=1., kn=(8, -1)), dict(c=(-28, -62), R=(37, 24), yaw=.5, roll=-.55, th=.40, lid=.1, slant=.9, slack=-2, fl=-1.2, tail=1.2, mouth=.7, look=(-.45, .1), kn=(4, -8)),
    dict(c=(-68, -50), R=(21, 37), yaw=.55, roll=-.25, th=.52, lid=.55, slant=.7, slack=-6, fl=1.3, tail=-1., mouth=0., kn=(-10, -22)), dict(c=(-62, -55), R=(26, 33), roll=.4, th=.46, lid=.3, slack=8, fl=-1., tail=1., mouth=.6, kn=(-26, -14)), dict(c=(-34, -74), R=(29, 30), yaw=.5, roll=2.6, th=.36, lid=.3, slack=9, fl=1., tail=-.8, kn=(-22, -2)), dict(c=(-10, -48), R=(33, 25), roll=5.6, th=.30, lid=.4, slack=12, fl=-.6, tail=.6, kn=(-6, -1), mouth=.3), dict(c=(-1, -61), R=(29, 30.5), roll=6.32, th=.27, slack=4, lid=.34, slant=.5, fl=.6, tail=0, kn=(4, -1), mouth=0.))
def loose(f, x, y, pts, ln=7.):                                    # thorns that fly
    for a, d in pts: u, v = math.cos(a), math.sin(a); q = (x + u * d, y + v * d); f.slab([(q[0] - v * 1.9, q[1] + u * 1.9), (q[0] + u * ln, q[1] + v * ln), (q[0] + v * 1.9, q[1] - u * 1.9)], BELLY, .92, line=GOLD[0])
def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i]); x, y = CX + AT[i]['c'][0], GROUND + AT[i]['c'][1]
    if i == 4:
        for k, h in enumerate((-20, -9, 3, 13)): f.glow(np.where((np.abs(Y - y - h) < 1.1 - .2 * (k % 2)) & (X > x + 34 + 3 * (k % 2)) & (X < x + 62 + 9 * ((k * 2) % 3)), .75 - (X - x - 34) / 62, 0) * (~f.solid), AQUA)
    if i in (5, 6):
        k = i - 5; f.glow(blast(x - 25 - 3 * k, y, 24 - 3 * k, 1.1 - .6 * k, 3 + k, 1.25) * (~f.solid) * (X < x - 6), FIRE)
        loose(f, x - 20, y, [(math.pi + a, 15 + 13 * k + 3 * (j % 2)) for j, a in enumerate((-1.25, -.75, -.25, .25, .75, 1.2))])
    if i == 7: loose(f, CX - 88, y + 22, [(math.pi + a, 24 + 5 * (j % 2)) for j, a in enumerate((-.9, -.3, .35))])
    if i == 8: dust(f, CX - 10, GROUND - 1, 5, 18, .6, 2)
    return f
CT = steps(BASE, None, dict(c=(0, -54), R=(26, 25), th=.18, lid=.5, slack=8, mouth=.3, fl=.5, yaw=.46), dict(c=(1, -56), R=(24.5, 26), th=.12, lid=.62, slack=9, mouth=1., fl=-.6, pitch=-.1), dict(c=(1, -60), R=(29, 30), th=.2, lid=.2, slack=5, mouth=1.1, fl=.6, pitch=-.15, red=.15), dict(c=(0, -64), R=(35, 34), th=.32, lid=.06, slant=.2, slack=2, mouth=.5, fl=-.9, yaw=.42, red=.42), dict(c=(-1, -67), R=(40, 39), th=.40, lid=-.1, slant=0., slack=0, mouth=0., fl=1.2, yaw=.38, pitch=0., red=.62, puff=.5, look=(-.1, .1)), dict(c=(-1, -68), R=(41.5, 40), th=.43, fl=-1.2, red=.8, puff=.65), dict(c=(0, -68), R=(41, 40.5), fl=1.2, red=.92), dict(c=(-1, -68), R=(41.5, 40), fl=-1.2, red=.9, puff=.6), dict(c=(0, -63), R=(35, 33), th=.34, lid=.2, slant=.3, mouth=1., red=.5, fl=.8, puff=.2, look=(-.3, .1), slack=3), dict(c=(0, -59), R=(31, 30), th=.29, lid=.3, slant=.5, mouth=.5, red=.2, fl=-.4, puff=0., yaw=.48, slack=6), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); x, y = CX + CT[i]['c'][0], GROUND + CT[i]['c'][1]; m = f.mouth_
    if i in (2, 3):                                                # all the air of the room goes in
        for k in range(5): a = math.pi + (k - 2) * .32; f.glow(np.where(tube([(m[0] + math.cos(a) * 10, m[1] + math.sin(a) * 9), (m[0] + math.cos(a) * 22, m[1] + math.sin(a) * 19 - 2), (m[0] + math.cos(a) * (30 + 4 * (k % 2)), m[1] + math.sin(a) * 30)], (.5, 1., .4), 20)[0], .55 + .1 * (k % 2), 0) * (~f.solid), AQUA)
    if 4 <= i <= 8:                                                # and it stays round him like a bubble
        k = {4: .5, 5: .85, 6: 1., 7: .9, 8: .7}[i]; d = np.hypot(X - x, (Y - y)); R = CT[i]['R'][0] * 1.40 + 3; a = np.arctan2(Y - y, X - x); f.glow(np.where((np.abs(d - R) < 1.5 + 1.2 * np.sin(a * 3 + i * 1.7)), k * (.42 + .4 * np.sin(a * 2 - i * 1.3) ** 2), 0) * (~f.solid) * (Y < GROUND - 1), AQUA); f.glow(np.where(np.hypot((X - x + R * .55) / 1.3, (Y - y + R * .62)) < 3.4, .9 * k, 0) * (~f.solid), AQUA)
    if i == 9: f.smoke([(m[0] - 8 - 9 * k, m[1] + (k % 2) * 3, 3.4 + 1.4 * k, 1.) for k in range(3)], BELLY, seed=3)
    return f
HT = steps(BASE, dict(c=(10, -60), R=(24, 33), yaw=.42, roll=.35, th=.44, lid=.8, slant=-.2, mouth=1., fl=1.2, tail=1., slack=-3), dict(c=(20, -66), R=(25, 33), roll=.62, th=.46, lid=.95, mouth=1.1, fl=-1.2, slack=-5), dict(c=(17, -64), R=(32, 28), roll=.30, th=.36, lid=.3, slant=0., mouth=.6, fl=1., puff=.6, slack=-1, tail=-.6), dict(c=(9, -58), R=(29, 30), roll=-.12, th=.38, lid=.38, slant=.9, mouth=.1, fl=-.8, puff=0., slack=5, tail=.4), dict(c=(4, -57), R=(30.6, 28.6), roll=-.06, th=.33, slant=1., mouth=0., fl=.6, slack=7), dict(c=(1, -58), R=(30, 29), roll=0., th=.29, slant=.7, fl=0., tail=0., slack=5), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(c=(14, -64), R=(33, 32), roll=.1, th=.4, lid=-.1, slant=-.3, mouth=.1, fl=1., puff=.5, look=(0, 0), slack=0), dict(c=(4, -74), R=(29, 27), roll=-.7, th=.3, lid=-.1, mouth=1.2, fl=-1.2, slack=-3, kn=(5, -6)), dict(c=(-20, -96), R=(27, 22), roll=-1.9, th=.26, fl=1.2, slack=8, kn=(-3, -30), stuck=0), dict(c=(-46, -70), R=(23, 19), roll=-3.4, th=.22, fl=-1.2, slack=-9, kn=(-20, -26)), dict(c=(-22, -40), R=(20, 16), roll=-4.9, th=.18, fl=1., slack=9, kn=(-26, -8)), dict(c=(12, -58), R=(16, 14), roll=-6.8, th=.14, fl=-1., slack=6, kn=(-8, -1)), dict(c=(4, -26), R=(19, 10), roll=-6.2, th=.10, fl=.4, lid=.3, slant=0., mouth=.6, slack=3, flat=1., kn=(27, -1)),
    dict(c=(-2, -9), R=(27, 8), roll=-6.2832, yaw=.34, th=.10, fl=.2, cross=1, mouth=.2, slack=-3, flat=1., kn=(28, -1), pitch=.1), dict(c=(-2, -7), R=(30, 6.4), th=.08, fl=0., mouth=0.))
FALL = {4: ((-14, -72, .4), (22, -64, 1.)), 5: ((-6, -46, 1.4), (32, -34, 2.2)), 6: ((-2, -20, 2.4), (38, -12, 3.)), 7: ((0, -5, 3.1), (42, -5, 3.14))}
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)]); m = f.mouth_; x, y = CX + DT[min(i, 10)]['c'][0], GROUND + DT[min(i, 10)]['c'][1]
    if i >= 4:                                                     # what was stuck on him falls off at last
        (ax, ay, _), (bx, by, r) = FALL.get(i, ((0, -4.6, 0), (43, -1.8, 3.0))); f.orb(CX + ax - 48, GROUND + ay, 5.2, 4.9, RED, .12); f.orb(CX + ax - 52.4, GROUND + ay + .6, 2., 2.3, BELLY, .1, line=RED[0]); f.stroke([(CX + ax - 47.4, GROUND + ay - 4), (CX + ax - 46.4, GROUND + ay - 7)], SPOT[1], .7, np.ones((H, W), bool), 10)
        c, s = math.cos(r), math.sin(r) * (1 if i < 7 else .25); Q = lambda *L: [(CX + bx + 4 + u * c - w * s, min(GROUND, GROUND + by + u * s + w * c * (1 if i < 7 else .3))) for u, w in L]; f.slab(Q((-5.4, -7.4), (5.4, -7.4), (5.4, 7.4), (-5.4, 7.4)), BELLY, .97); f.slab(Q((0, -3.6), (3, 0), (0, 3.6), (-3, 0)), RED, .5, line=BELLY[3])
    if 3 <= i <= 7:                                                # he lets it all out
        d = math.atan2(m[1] - y, m[0] - x); f.smoke([(m[0] + math.cos(d + .25 * math.sin(k * 2)) * (5 + 8 * k), m[1] + math.sin(d + .25 * math.sin(k * 2)) * (5 + 8 * k), 2.6 + 1.3 * k, 1.) for k in range(5)], BELLY, seed=i)
    if i == 9: dust(f, CX - 2, GROUND - 1, 7, 26, .7, 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'toad', AQUA, GOLD
