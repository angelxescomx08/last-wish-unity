"""La Luna Caída: every night a little lower. It has seen you now."""
import kit; CANVAS = (320, 176, 204, 158); kit.canvas(*CANVAS)
from kit import *
ROCK = ramp('17162a', '34344e', '5e5f78', '9294a4', 'c8c6c4', 'f2ecd8', 'fffdf0'); GLOWM = ramp('2a1a5c', '6a4ac0', 'b89af0', 'fff2d0', 'ffffff'); BLOOD = ramp('3a0a1c', '9a1f30', 'f0503a', 'ffc070', 'fff6d0')
PALETTE = ROCK
CR = ((-24, -26, 8), (-8, -36, 5), (22, -30, 7), (36, -8, 8), (30, 18, 6), (12, 37, 7), (-16, 38, 5), (-38, 8, 5), (4, -20, 3.4), (-34, -12, 3.4), (22, 34, 3), (40, 6, 3))
BASE = dict(x=0, y=20, r=0., R=46, eye=1., look=(-2.4, .6), mouth=.2, crack=.25, orb=0., oR=1., cor=.25, red=0., t=0., rocks=(), sq=1., brow=1.)
def figure(q=None, **kw):
    p = {**BASE, **(q or {}), **kw}; f = Fig(); R0 = p['R']; ox, oy = CX + p['x'], GROUND - R0 - p['y']; r = p['r']; c, s = math.cos(r), math.sin(r); sq = p['sq']; t = p['t']; U, V = ((X - ox) * c + (Y - oy) * s) * math.sqrt(sq), (-(X - ox) * s + (Y - oy) * c) / sq; Q = lambda a, b: (ox + a / math.sqrt(sq) * c - b * sq * s, oy + a / math.sqrt(sq) * s + b * sq * c); k0 = R0 / 46.; PAL = BLOOD if p['red'] > .5 else GLOWM
    d = np.hypot(U, V); an = np.arctan2(V, U); co = p['cor']
    if co > 0: ray = noise(np.cos(an) * 5 + 9, np.sin(an) * 5 + t * 5, 8); w = (5 + 20 * co) * (.55 + .8 * ray); f.glow(np.where((d > R0 - 2) & (d < R0 + w), np.clip((1 - (d - R0) / w), 0, 1) * (.30 + .5 * co) + (BAYER - .5) * .12, 0), PAL)
    def rock(k, back):
        a = p['orb'] * tau + k * tau / 6; z = math.sin(a)
        if (z < 0) != back: return
        x, y = ox + math.cos(a) * (R0 + 21) * p['oR'], oy + z * 16 * p['oR'] + math.cos(a) * 10; h = (4.6 + (k * 5) % 4) * (.8 + .22 * z); f.form([(x - h, y - h * .3), (x - h * .2, y - h), (x + h, y - h * .5), (x + h * .8, y + h * .6), (x - h * .1, y + h * .9), (x - h * .9, y + h * .5)], ROCK, h * .8, .0 if not back else -.18, .2, k)
    for k in range(6): rock(k, True)
    # the globe
    edge = R0 * (1 + .018 * np.sin(an * 9 + 1) + .014 * np.sin(an * 17 + 4)); m = d < edge; nz = np.sqrt(np.clip(1 - (d / edge) ** 2, 0, 1)); v = .24 + .66 * ((X - ox) / R0 * LX + (Y - oy) / R0 * LY + nz * LZ); v += .13 * (noise(U * .10 + 5, V * .10, 11) - .5) + .10 * (noise(U * .28, V * .28, 12) - .5) - .14 * (noise(U * .055 + 2, V * .055 + 7, 13) > .56); f.part(m, ROCK, np.clip(v, .02, .97), .6)
    for a, b, w in CR:
        a, b, w = a * k0, b * k0, w * k0; fw = max(.45, math.sqrt(max(.1, 1 - (a * a + b * b) / (R0 * R0)))); th = math.atan2(b, a); du, dv = U - a, V - b; e = ((du * math.cos(th) + dv * math.sin(th)) / (w * fw)) ** 2 + ((-du * math.sin(th) + dv * math.cos(th)) / w) ** 2; g = (e < 1) & m; f.ink(g, ROCK, np.clip(v - .20 + .26 * ((du * -LX + dv * -LY) / w), .02, .95), .5); rim = (e >= 1) & (e < 1.42) & m; f.ink(rim, ROCK, np.clip(v + .16 - .14 * ((du * -LX + dv * -LY) / w), .05, .99), .4)
    # what is breaking
    g = p['crack']
    if g > 0:
        for k, (a0, a1) in enumerate(((.5, .25), (2.5, 2.9), (4.5, 4.2), (5.6, 5.9), (1.5, 1.2), (3.5, 3.3))):
            if k >= 2 + 4 * g: continue
            P = [Q(math.cos(a0 + (a1 - a0) * j / 4 + .13 * (-1) ** j) * R0 * (1 - .20 * j * min(1.2, .5 + g * .6)), math.sin(a0 + (a1 - a0) * j / 4 + .13 * (-1) ** j) * R0 * (1 - .20 * j * min(1.2, .5 + g * .6))) for j in range(4)]; w = .5 + 1.6 * g; tm, _, tq, _ = tube(P, (w * 1.3, w, w * .7, .3), 34); f.flat(tm & m, ROCK[0]); f.glow(np.where(tm & m, np.clip(.35 + .5 * g + .2 * np.sin(tq * 8 - t * 9), 0, 1), 0), PAL)
    # the face: older than its craters
    e = p['eye']; lx, ly = p['look']; bw = p['brow']
    for ex, sl in ((-15.5, .26), (10, -.26)):
        ex *= k0; du, dv = U - ex, V + 5 * k0; w = 9.6 * k0; hole = (du / (w + 2.6)) ** 2 + (dv / (9.4 * k0)) ** 2 < 1; f.ink(hole & m, ROCK, np.clip(v - .34, .02, .5), .5); o = (du / w) ** 2 + (dv / (7.2 * k0 * max(.10, e))) ** 2 < 1; o &= dv > -6.4 * k0 * e + sl * du * bw; f.ink(o, ROCK, .97 - np.hypot(du + 2, dv + 2) * .018, .3); q = np.hypot(du - lx, dv - ly); f.flat(o & (q < 4.6 * k0), ROCK[0]); f.glow(np.where(o & (q < 3.7 * k0), 1.05 - q * .17, 0), PAL); f.light[o & (q < 1.3 * k0)] = ROCK[0]
        for j in range(2): f.stroke([Q(ex - w * .8, (6 + j * 3.4) * k0), Q(ex, (8.4 + j * 3.4) * k0), Q(ex + w * .8, (5.6 + j * 3.4) * k0)], ROCK[1], .6, m)
    f.form([Q(-29 * k0, -14 * k0), Q(-16 * k0, -19 * k0), Q(-4 * k0, -9 * k0 + 3 * bw), Q(9 * k0, -19 * k0), Q(23 * k0, -14 * k0), Q(9 * k0, -12.6 * k0), Q(-4 * k0, -3 * k0 + 3 * bw), Q(-16 * k0, -12.4 * k0)], ROCK, 4, .24, .16); f.form([Q(-5 * k0, -4 * k0), Q(0, -4 * k0), Q(3 * k0, 8 * k0), Q(-2 * k0, 12 * k0), Q(-10 * k0, 10 * k0), Q(-8 * k0, 4 * k0)], ROCK, 5, .24, .16, 3)
    mo = p['mouth']; uu = (U + 4 * k0) / ((19 + 3 * mo) * k0); a = np.sqrt(np.clip(1 - uu ** 2, 0, 1)); top = 19 * k0 + 3.4 * uu ** 2 * k0 - 2 * mo * a * k0; bot = top + (1.2 + 15 * mo * a) * k0; mm = m & (np.abs(uu) < 1) & (V > top) & (V < bot); f.flat(mm, ROCK[0]); f.glow(np.where(mm & (V > top + 4 * k0), mo * .75 * (.6 + .6 * noise(U * .2, V * .2 - t * 7, 5)), 0), PAL)
    if mo > .12: z = np.abs((uu * 4) % 1 - .5) * 2; f.ink(mm & ((V < top + (2 + 4.4 * mo) * k0 * (1 - z ** 2)) | (V > bot - (1.4 + 4 * mo) * k0 * (1 - (2 * np.abs((uu * 3.5) % 1 - .5)) ** 2))), ROCK, .93 - np.abs(uu) * .1, 0)
    for k in range(6): rock(k, False)
    h = max(0, 1 - p['y'] / 60); dd = ((X - ox) / (R0 * (.5 + .4 * h))) ** 2 + ((Y - GROUND) / 3.4) ** 2; f.glow(np.where((dd < 1) & ~f.solid & CHECK, .22 + .15 * h, 0), PAL)
    for x, y, z, a in p['rocks']:
        x0, y0 = CX + x, GROUND + y
        if a > 0: L = 34 * a; q0 = ((X - x0) * .55 - (Y - y0) * .83); q1 = np.abs((X - x0) * .83 + (Y - y0) * .55); f.glow(np.where((q0 > 0) & (q0 < L) & (q1 < z * (1 - q0 / L)), (1.05 - q0 / L) * a, 0), PAL)
        f.form([(x0 - z, y0 - z * .3), (x0 - z * .2, y0 - z), (x0 + z, y0 - z * .5), (x0 + z * .8, y0 + z * .6), (x0 - z * .1, y0 + z * .9), (x0 - z * .9, y0 + z * .5)], ROCK, z * .8, .05, .2, int(z))
    f.p = p; return f
def idle(i): t, b, l, l2, l3 = sway(i); return figure(t=t, y=20 + 3.4 * b, r=.03 * l, orb=t / 6, cor=.24 + .08 * l2, crack=.25 + .06 * l3, eye={17: .4, 18: .08, 19: .5}.get(i, 1.), look=(-2.4 + 1.6 * l3, .6 + .8 * l), mouth=.12 + .06 * b)
AT = steps(BASE, None, dict(x=5, y=26, r=.10, mouth=.1, orb=.02), dict(x=15, y=36, r=.26, mouth=.5, eye=1.1, look=(-3, 2), orb=.05, oR=.95), dict(x=20, y=41, r=.34, mouth=.8, orb=.08), dict(x=-26, y=8, r=-.26, mouth=1.3, eye=1.2, look=(-3.4, 1.4), sq=1.03, orb=.10, oR=1.15, cor=.5), dict(x=-38, y=-1, r=-.36, mouth=.15, sq=.90, orb=.12, oR=1.25, cor=.6), dict(x=-34, y=6, r=-.24, sq=1.03, mouth=.3, orb=.13, cor=.4), dict(x=-20, y=16, r=-.08, sq=1., oR=1.1, mouth=.2, eye=1., orb=.145, cor=.3), dict(x=-7, y=20, r=.02, oR=1., orb=.16, look=(-2.4, .6)), None)
def attack(i):
    if i in (0, 9): return idle(0)
    f = figure(AT[i], t=i / 12)
    if i in (5, 6): dust(f, CX - 44, GROUND + 1, 14, (44, 58)[i - 5], (1.2, .7)[i - 5], 3, None, .25); f.glow(np.where((np.abs(np.hypot(X - CX + 38, (Y - GROUND) * 4) - 58 - 24 * (i - 5)) < 2.6) & (Y < GROUND + 2) & ~f.solid, .8 - .3 * (i - 5), 0), GLOWM)
    return f
#  it lets go of a few pieces
MT = ((-152, 6, 5.4), (-128, 9, 4.6), (-104, 7, 6.), (-84, 5, 4.4), (-140, 8, 4.), (-114, 4, 5.))
HV = steps(BASE, None, dict(y=26, look=(-1, -3), eye=.7, mouth=.1, cor=.3), dict(y=33, look=(0, -5), eye=1.1, mouth=.4, r=.08, crack=.5, oR=.9), dict(y=38, mouth=.8, crack=.8, oR=.8, cor=.6, r=.12), dict(y=36, mouth=1.2, crack=1., oR=1.25, cor=.9, r=-.04, look=(-3, 1), eye=1.3), dict(y=33, oR=1.35), dict(y=30, mouth=1., r=-.08, oR=1.3), dict(y=28, cor=.7, crack=.8), dict(y=25, mouth=.6, cor=.5, crack=.6, oR=1.2, r=-.04, eye=1.1), dict(y=22, mouth=.3, cor=.35, crack=.4, oR=1.1, r=0.), dict(y=20, mouth=.18, cor=.28, crack=.3, oR=1., eye=1., look=(-2.4, .6)), None)
def heavy(i):
    if i in (0, 11): return idle(0)
    rk = []; hit = []
    for k, (x, sp, z) in enumerate(MT):
        q = i - 4 - k * .5
        if 0 <= q: y = -150 + q * 62; x0 = x + 58 - q * 24
        else: continue
        if y < -z: rk.append((x0, y, z, 1.))
        else: hit.append((x0 + (y + z) * .4, min(4, (y + z) / 40), z))
    f = figure(HV[i], t=i / 12, orb=i / 30, rocks=rk)
    for x, q, z in hit: 
        if q < 2.4: dust(f, CX + x, GROUND + 1, 6, 9 + 8 * q, 1.1 - .4 * q, int(z * 3), None, .8)
        if q < 1.2: f.glow(blast(CX + x, GROUND - 5, 14 + 6 * q, 1.2 - .7 * q, int(z * 7), .8) * ~f.solid, GLOWM)
    return f
CT = steps(BASE, None, dict(eye=.5, cor=.15, y=22), dict(eye=.1, cor=.05, y=24, oR=.9), dict(red=1., eye=.6, cor=.5, y=27, crack=.5, oR=.85), dict(eye=1.4, cor=1., y=29, crack=.9, mouth=.8, oR=1.1), dict(cor=1.25, crack=1.1, mouth=1.1, oR=1.25), dict(cor=1.3), dict(cor=1.2), dict(cor=.95, mouth=.8, crack=.9, oR=1.15), dict(cor=.6, mouth=.4, crack=.6, eye=1.2, y=25), dict(red=0., cor=.35, mouth=.2, crack=.35, eye=1., oR=1., y=21), None)
def cast(i): return idle(0) if i in (0, 11) else figure(CT[i], t=i / 12, orb=i / 24, r=.02 * math.sin(i * 1.7))
HT = steps(BASE, dict(x=7, y=22, r=.14, eye=.3, mouth=.6, crack=.7, oR=1.12, cor=.4), dict(x=15, y=24, r=.26, eye=.12, mouth=.9, crack=1., oR=1.25, cor=.5), dict(x=12, y=21, r=.14, eye=.5, mouth=.5, crack=.8, oR=1.15), dict(x=6, y=18, r=.0, eye=.8, mouth=.3, crack=.5, cor=.3), dict(x=3, y=18, r=-.03, eye=1., crack=.35, oR=1.04), dict(x=1, y=20, r=0., crack=.28, mouth=.15, oR=1., cor=.25), None)
def hurt(i): return idle(0) if i == 6 else figure(HT[i], t=i / 12, orb=i / 60, rocks=[(-34 + k * 17 + i * (k - 2) * 4, -112 - (k * 13) % 20 + i * i * 9 - i * 8, 4.2 - .5 * i, 0) for k in range(5)] if i < 5 else ())
def death(i):                                                   # it comes down in quarters
    if i < 2: return hurt(i)
    k = i - 2
    if k < 5: return figure(BASE, x=10 - k * 2 + (k % 2) * 3, y=(26, 27, 26, 23, 18)[k], r=(.1, -.05, .06, -.05, .04)[k], eye=(1.4, 1.4, 1., .6, .3)[k], mouth=(1.1, 1.3, 1.1, .7, .4)[k], crack=(1.1, 1.4, 1.7, 2., 2.4)[k], cor=(.5, .7, .9, 1.1, 1.3)[k], oR=(1.2, 1.3, 1.45, 1.6, 1.8)[k], look=(0, 0), t=i / 12, orb=i / 40, brow=.2)
    q = k - 5; g = figure(BASE, x=4, y=18, eye=.05, mouth=.3, crack=2.2, cor=0, oR=9, look=(0, 0), t=0); cx, cy = CX + 4, GROUND - 64; f = Fig()
    for sx, sy, vx, vy, w in ((-1, 1, -5, 1.2, -.10), (1, 1, 5.4, 1., .11), (-1, -1, -4, .2, -.17), (1, -1, 4.4, .4, .16)):       # four pieces, each one drawn where it is now
        ex, ey = sx * vx * sx * q * 1.5, min((GROUND - 3 - cy) - (22 if sy > 0 else 20) - (sy < 0) * 6 * (1 if q > 4 else 0), 2 + vy * q * 3 + 2.6 * q * q); a = w * min(q, 6) * 1.1; c, s = math.cos(a), math.sin(a); bx, by = cx + sx * 21, cy + sy * 21; u, v = X - bx - ex, Y - by - ey; xs, ys = bx + u * c + v * s, by - u * s + v * c; part = ((xs - cx + 3 * np.sin(ys * .5)) * sx > 0) & ((ys - cy + 3 * np.sin(xs * .45)) * sy > 0) & (np.hypot(xs - cx, ys - cy) < 50) & (Y < GROUND + 2); xi, yi = np.clip(xs.astype(int), 0, W - 1), np.clip(ys.astype(int), 0, H - 1); sm = part & g.solid[yi, xi]; e = grow(sm) & ~sm & f.solid; f.rgb[e] = ROCK[0]; f.rgb[sm] = g.rgb[yi, xi][sm]; f.solid |= sm; lt = part & g.lit[yi, xi]; f.lit &= ~sm; f.light[lt] = g.light[yi, xi][lt]; f.lit |= lt
    if q < 3: f.glow(blast(cx, cy, (46, 62, 60)[q], (1.3, .8, .4)[q], q + 4) * ~f.solid, GLOWM)
    if 3 <= q <= 7: dust(f, CX, GROUND + 1, 16, 50 + 9 * (q - 3), (1.2, 1.1, .8, .5, .2)[q - 3], 5, None, .3)
    f.gone = {13: .15, 14: .45, 15: .8, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 12), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[7])
