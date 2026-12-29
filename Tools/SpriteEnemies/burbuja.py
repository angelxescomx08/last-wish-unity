"""Burbuja Rencorosa: a soap bubble that will not burst on its own. Inside there is somebody who was forgotten in a bath, and who remembers it every day."""
import kit; CANVAS = (272, 158, 170, 138); kit.canvas(*CANVAS)
from kit import *
NIGHT = ramp('120e30', '1e1a4c', '2e2c6e', '464a94'); BATH = ramp('1a3a6a', '2c6a94', '56a8b8', 'a8e4d8'); DUCK = ramp('6a2c10', 'b8641a', 'f0a828', 'ffd84a', 'fff4a0'); RAGE = ramp('4a0a1c', '94182a', 'd83c2c', 'ff7c3c', 'ffc86a'); BILL = ramp('5a1410', 'b03a18', 'f07424', 'ffb050'); SUDS = ramp('4a4488', '8a86c8', 'c4c4ee', 'f0f0ff', 'ffffff'); PIT = ramp('0c0610', '2a0c18'); SOAP = ramp('a03a94', 'ee7cc0', 'ffd0ea', 'ffffff')
RAINBOW = ramp('e060ae', '9a68ea', '52c0f0', '92ecc4', 'ffdc8c'); ANGRY = ramp('c02850', 'e84a3c', 'ff8a3c', 'ffc45a', 'fff0a0')
PALETTE = NIGHT + BATH + DUCK + RAGE + BILL + SUDS + PIT + RAINBOW + ANGRY
R_ = 31.
#  rx, ry: how it is squashed; two, three: its wobble (how much, where); push: how far the wall gives, and to which side; duck: moves, turn, size; red: how far the anger has climbed; film: 0 when there is no bubble left
BASE = dict(x=0., y=0., rx=1., ry=1., two=(.0, 0.), three=(.012, 0.), push=(0., math.pi), duck=(0., 0., 0.), size=1.08, red=0., eyes=.9, brow=.6, bill=.15, tide=0., wave=0., film=1., hot=0., t=0., suds=1., late=0., steam=(), loose=(), drops=(), cheek=0.)
def sud(f, x, y, r):                                               # one bubble of the foam: small, all edge and glint
    d = np.hypot(X - x, Y - y) / r; m = d < 1; f.part(m, SUDS, np.where(d > .62, .74 - .22 * ((X - x) + (Y - y)) / r, .34 + .2 * (Y - y) / r), .3, line=NIGHT[1]); f.flat(m & (np.hypot(X - x + r * .36, Y - y + r * .38) < max(.8, r * .24)), SUDS[4])
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); bx, by = CX + p['x'], GROUND - 5 - p['y'] - R_ * p['ry']; rx, ry = R_ * p['rx'], R_ * p['ry']; w = p['suds']; la = p['late']
    # the foam it was born from, what is behind
    for x, y, r in ((-29, -3, 4.6), (-21, -7, 5.4), (22, -7, 5.8), (31, -4, 5.), (39, -2.4, 3.6), (-37, -2, 3.2)): sud(f, CX + x * w, GROUND + y, r)
    dx, dy = X - bx, Y - by; an = np.arctan2(dy / ry, dx / rx); da = lambda a0: np.angle(np.exp(1j * (an - a0))); rr = 1 + p['two'][0] * np.cos(2 * (an - p['two'][1])) + p['three'][0] * np.cos(3 * (an - p['three'][1])) + p['push'][0] * np.exp(-(da(p['push'][1]) / .52) ** 2); d = np.hypot(dx / rx, dy / ry) / rr; m = d < 1; film = p['film'] > .5
    ys = by + ry * (.40 - .16 * p['tide'] * 0) + p['tide'] * dx / rx * 6 + 1.1 * np.sin(dx * .22 + p['wave'])       # the level of the bath water
    if film:
        f.ink(m, NIGHT, .30 + .34 * dy / ry + .30 * d ** 3 + .16 * (noise(X * .08, Y * .08, 3) - .5), .7); q = m & (Y > ys); f.ink(q, BATH, .62 - .7 * np.clip((Y - ys) / (ry * .7), 0, 1), .8); f.flat(q & (Y < ys + 1.2), BATH[3])
    # the one that lives in it: a duck that somebody forgot
    was = f.rgb.copy(), f.solid.copy(), f.lit.copy(); ox, oy, tn = p['duck']; k = p['size']; c, s = math.cos(tn), math.sin(tn); D = lambda *L: [(bx + 1 + ox + (u * c - v * s) * k, by + ry * .40 * (1 if film else 1) + oy + (u * s + v * c) * k) + tuple(z) for u, v, *z in L]; top = by + ry * .40 + oy - 32 * k * p['red']
    def rub(pts, R, lo=0.): u = ring(D(*pts)); v = relief(u, R * k) + lo; f.part(u, DUCK, v); f.ink(u & (Y > top + 16 * (1 - p['red'])) if p['red'] > .02 else u & False, RAGE, v); return u
    b = rub(((-13, -4), (-16, 1), (-12, 6), (-3, 8), (8, 7), (15, 2), (19, -6), (22, -13, 1), (15, -11), (9, -9), (2, -8), (-6, -7)), 6, .03)
    u = rub(((-1, -5), (6, -7), (13, -6), (16, -8, 1), (13, 0), (6, 3), (0, 1)), 3, .10); f.stroke(D((5, 0), (11, -2)), RAGE[1] if p['red'] > .6 else DUCK[1], .6, u)
    h = rub(((-14, -13), (-13, -21), (-6, -26), (2, -24), (6, -17), (4, -9), (-2, -5), (-10, -6)), 7, .07); f.form(D((-5, -25), (-4, -30), (0, -31.4, 1), (-1, -28), (3, -29, 1), (1, -24)), RAGE if p['red'] > .8 else DUCK, 2, .12)
    if p['cheek'] > 0: q = D((-3, -11.6))[0]; f.flat((np.hypot((X - q[0]) / 3.4, (Y - q[1]) / 2.4) < 1) & h & (BAYER < .8), RAGE[3])
    j = p['bill'] * 6; f.flat(ring(D((-9, -14), (-18, -13), (-20, -9 + j * .5), (-15, -7 + j), (-8, -8 + j * .6))), PIT[1]); f.form(D((-8, -9 + j * .5), (-15, -9.6 + j), (-20, -8.6 + j), (-16, -5.8 + j), (-8, -5.4 + j * .7)), BILL, 2, .04)
    if j > 1.4: f.teeth(D((-18, -9 + j))[0], D((-10, -9 + j * .7))[0], 3, 2.2, SUDS, .9)
    f.form(D((-7, -17), (-14, -16.6), (-21.4, -15), (-22.6, -12), (-17, -11.4), (-8, -10.6)), BILL, 3, .14)
    f.teeth(D((-20.6, -12))[0], D((-10, -11.2))[0], 4, 2. + j * .25, SUDS, .95); q = D((-14, -15))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < .8, BILL[0])
    for u, v, rw, sl in ((-11.6, -19.4, 3.2, .55), (-3.4, -19., 4.4, -.50)):
        q = D((u, v))[0]; f.flat((np.hypot((X - q[0]) / (rw + 1), (Y - q[1]) / 4.6) < 1) & h, PIT[0]); f.eye(q[0], q[1], rw, 4., SOAP, p['eyes'], sl * (.6 + .8 * p['brow']) + tn, PIT[0], look=(-.8, .8), cut=h, k=1.2); z = np.hypot(X - q[0] + 1.2, Y - q[1] - 1.) < 1.2; f.flat(z & h, PIT[0]) if p['eyes'] > .3 else None
        if p['eyes'] <= .3: z = (np.hypot((X - q[0]) / (rw + .4), (Y - q[1]) / 4.) < 1) & h; f.ink(z, RAGE if p['red'] > .8 else DUCK, .66 - .05 * (Y - q[1]), .2); f.flat(z & (np.abs(Y - q[1] - 1.6) < .7), PIT[0])
        e = 1 if u < -8 else -1; b_ = 2.1 * p['brow']; f.form(D((u - (rw + 2) * e, v - 4.4 - b_ * .8), (u, v - 4.6 + b_ * .2), (u + (rw + 1.4) * e, v - 2.4 + b_), (u + (rw + .6) * e, v - .4 + b_), (u, v - 2.6 + b_ * .2), (u - (rw + 1.6) * e, v - 2.2 - b_ * .7)), PIT, 2, .2, line=PIT[0])
    if film:
        o = ~m; f.rgb[o], f.solid[o], f.lit[o] = was[0][o], was[1][o], was[2][o]          # nobody gets out of there
        q = m & (Y > ys + 3.2) & (BAYER < .66); f.ink(q, BATH, .52 - .7 * np.clip((Y - ys) / (ry * .7), 0, 1), .8); f.lit &= ~q; f.flat(m & (np.abs(Y - ys - 3.2) < .7) & (np.abs(dx) < rx * .8) & (noise(X * .3, X * 0, 5) > .35), BATH[3])
        # the skin of soap: colours that run round the edge, and all that shines on it
        W_ = ANGRY if p['hot'] > .5 else RAINBOW; run = an / tau * 5 + d * 4.4 + .9 * np.sin(tau * p['t'] + 2 * an) + .5 * np.sin(dx * .10 - dy * .07 + tau * p['t']); idx = np.floor(run).astype(int) % 5; z = m & ((d > .91) | (d > .75) & (BAYER < (d - .75) / .17)); f.rgb[z] = np.array(W_, np.uint8)[idx[z]]; f.lit &= ~z
        sw = m & (d > .50) & (d < .78) & (np.sin(an * 2 + d * 9 + tau * p['t']) > .55) & (BAYER < .30) & (dy < 0) & ~h; f.rgb[sw] = np.array(W_, np.uint8)[idx[sw]]
        g = (d > .64) & (d < .82) & (((an > -2.72) & (an < -2.18)) | ((an > -2.08) & (an < -1.86))); f.glow(np.where(g & ~h, 1.05 - 1.6 * np.abs(d - .73), 0), SOAP); g = (d > .78) & (d < .86) & (an > .35) & (an < 1.0); f.glow(np.where(g, .55, 0), SOAP); q = (bx + rx * .52, by - ry * .56); f.glow((np.hypot(X - q[0], Y - q[1]) < 1.7) * .95, SOAP)
        for a, z_, r in ((-.75, 1.12, 6.6), (-1.02, 1.30, 4.2), (-.52, 1.30, 3.2)): sud(f, bx + rx * z_ * math.cos(a) + 1.5 * la, by + ry * z_ * math.sin(a) + .8 * la, r)
    # foam in front, and what is in the air
    for x, y, r in ((-33, -2, 4.), (-14, -5, 6.), (-25, -3.4, 5.), (3, -4.6, 5.6), (14, -5.4, 6.4), (-5, -2.6, 4.4), (26, -3.4, 5.2), (34, -1.8, 3.4), (8, -1.6, 3.)): sud(f, CX + x * w + la * .3, GROUND + y, r)
    for x, y, r in p['loose']: sud(f, CX + x, GROUND + y, r)
    if p['steam']: f.smoke([(CX + a, GROUND + b, r, 1.) for a, b, r in p['steam']], SUDS[1:], seed=3)
    for x, y, r in p['drops']: d_ = np.hypot(X - CX - x, Y - GROUND - y); f.glow(np.where(d_ < r, 1.05 - .6 * np.hypot(X - CX - x + r * .3, Y - GROUND - y + r * .3) / r, 0), SOAP)
    low = Y > GROUND + 1; f.solid &= ~low; f.lit &= ~low; f.p = p; return f
def wall(f, k, x, y, R=34.):                                       # the bubble, a moment after: pieces of film that still remember its shape
    d = np.hypot(X - CX - x, (Y - GROUND - y)); a = np.arctan2(Y - GROUND - y, X - CX - x); r = R * (1 + .42 * k); g = (np.abs(d - r - 2.4 * np.sin(a * 5 + k)) < 2.7 - 1.0 * k) & (np.sin(a * 7 + 1.3) > -.25 + .55 * k) & (Y < GROUND); f.flat(g & ~f.solid, RAINBOW[0]); idx = np.floor(a / tau * 11 + 40).astype(int) % 5; f.rgb[g] = np.array(RAINBOW, np.uint8)[idx[g]]
def spray(k, x, y, n=16, v=62.): return tuple((x + v * k * math.cos(j * 2.4) * (.6 + .1 * (j % 5)), min(-1.5, y + v * k * math.sin(j * 2.4) * (.55 + .1 * (j % 4)) + 46 * k * k), (1.2 + .8 * (j % 3)) * (1.15 - .35 * k)) for j in range(n))
def idle(i):
    t, b, l, l2, l3 = sway(i); g = {9: .25, 10: .7, 11: 1., 12: .8, 13: 1., 14: .5, 15: .15}.get(i, 0)          # it swims up to the glass and pecks at it, to see whether today is the day
    return figure(y=1.6 + 1.6 * b, rx=1 + .018 * l, ry=1 - .018 * l + .008 * b, two=(.014 * l2, .7), three=(.014, tau * t / 3), duck=(1.2 * l2 - 6. * g, -1.2 * b + .8 * l3, .05 * l3 - .10 * g), push=(.10 * g, math.pi + .1), tide=.8 * l2 + 1.2 * g, wave=tau * t, t=t, late=l3, eyes={18: .5, 19: .08, 20: .6}.get(i, .9), brow=.6 + .4 * g, bill=.15 + .22 * (i in (11, 13)), loose=((-40 + 1.4 * math.sin(t * 9), -7 - 30 * ((t + .3) % 1), 2.4 * (1 - .5 * ((t + .3) % 1))),))
AT = steps(BASE, None, dict(rx=1.08, ry=.90, y=0, duck=(2, 1, .04), tide=-.6, brow=.8, t=.08), dict(rx=1.20, ry=.76, x=5, y=-1, duck=(6, 3, .12), tide=-1.4, brow=1., eyes=.7, bill=.05, t=.16, late=-2, wave=1), dict(rx=.90, ry=1.13, x=0, y=20, duck=(2, 2, .16), tide=-1.8, eyes=1., bill=.6, t=.24, late=2.5, wave=2, two=(.04, 2.2)), dict(rx=1.10, ry=.98, x=-40, y=36, duck=(-3, 0, -.10), tide=1.6, bill=.9, brow=1.1, two=(.07, .5), t=.32, late=5, wave=3), dict(rx=.80, ry=1.17, x=-79, y=10, two=(0, 0), push=(.26, math.pi - .05), duck=(-9, -4, -.06), size=1.18, tide=3., brow=1.3, eyes=1.05, bill=.35, t=.40, late=-4, wave=4), dict(rx=.90, ry=1.07, x=-74, y=13, push=(.08, math.pi), duck=(-4, -2, .06), tide=1.6, size=1.16, bill=.8, t=.48, late=2, wave=5),
    dict(rx=1.17, ry=.80, x=-46, y=-3, push=(0., math.pi), duck=(3, 2, .16), size=1.08, tide=-1.6, bill=.2, brow=.9, eyes=.8, t=.58, late=-3, wave=6), dict(rx=.93, ry=1.08, x=-20, y=19, duck=(4, -2, .06), tide=-1., t=.70, late=2, wave=7), dict(rx=1.09, ry=.91, x=-3, y=-1, duck=(1, 2, -.02), tide=.6, t=.86, late=-1, wave=8, brow=.7, eyes=.9))
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], **(dict(drops=spray((.28, .55, .85)[i - 5], -112, -42, 14)) if i in (5, 6, 7) else {})})
    if i == 5: f.glow(blast(CX - 109, GROUND - 46, 21, 1.05, 5, 1.15) * (~f.solid), SOAP)
    if i == 6: f.glow(blast(CX - 113, GROUND - 46, 24, .42, 8, 1.15) * (~f.solid), SOAP)
    if i == 7: f.glow(np.where((np.abs(np.hypot((X - CX + 46) / 3.2, Y - GROUND + 1) - 11) < 1.) & (~f.solid) & (Y < GROUND), .5, 0), SOAP)
    return f
def puff(k): return tuple((s * (9 + 13 * k + 3 * n) - 6, -78 - 16 * k - 6 * n, (4.4 - 1.1 * n) * (1.2 - .5 * k)) for s in (-1, 1) for n in range(3))
CT = steps(BASE, None, dict(rx=.97, ry=.97, y=1, red=.14, brow=.9, eyes=.7, t=.08), dict(rx=.93, ry=.93, y=2, red=.32, brow=1.1, eyes=.5, bill=.0, duck=(0, 1, .06), t=.16, tide=-.4), dict(rx=1.04, ry=1.02, y=4, red=.55, size=1.14, eyes=.8, duck=(0, 0, -.05), three=(.03, 1.), t=.24, cheek=1.), dict(rx=1.16, ry=1.14, y=6, red=.80, size=1.24, brow=1.3, eyes=1.05, bill=.5, three=(.04, 2.), t=.32, wave=1, hot=1.), dict(rx=1.27, ry=1.24, y=8, red=1.05, size=1.36, bill=.95, duck=(1, 1, -.08), three=(.03, 3.), t=.40, wave=2, late=2, suds=1.08), dict(rx=1.31, ry=1.27, y=8, duck=(-1, 0, .04), three=(.045, 4.), t=.48, wave=3, bill=1.05), dict(rx=1.28, ry=1.26, duck=(1, 1, -.05), three=(.03, 5.), t=.56, wave=4, bill=.8), dict(rx=1.19, ry=1.17, y=6, red=.85, size=1.24, bill=.5, duck=(0, 0, 0), t=.66, late=-2, wave=5), dict(rx=1.06, ry=1.09, y=4, red=.5, size=1.15, hot=0., bill=.25, brow=.9, t=.78, cheek=0., wave=5.5), dict(rx=1.0, ry=1.02, y=2, red=.18, size=1.09, three=(.012, 0), t=.9, bill=.15, brow=.7, suds=1., late=0., wave=6), None)
def cast(i):
    if i in (0, 11): return idle(0)
    return figure(**{**CT[i], 'steam': puff(.25 * (i - 5)) if 5 <= i <= 8 else ()})
HT = steps(BASE, dict(x=6, y=8, rx=.96, ry=1.04, push=(-.36, math.pi), duck=(5, -8, .8), tide=-2.6, eyes=.2, brow=-.5, bill=.9, late=4, drops=spray(.2, -26, -44, 8, 40)), dict(x=13, y=12, rx=.92, ry=1.05, push=(-.26, math.pi), duck=(7, -13, 1.6), tide=-3.2, eyes=.12, late=5, drops=spray(.45, -26, -44, 8, 40), wave=1), dict(x=14, y=5, rx=1.12, ry=.90, push=(.12, math.pi), duck=(3, -2, .5), tide=2.2, eyes=.6, bill=.4, late=-3, drops=(), wave=2), dict(x=9, y=2, rx=.92, ry=1.07, push=(0., math.pi), duck=(-4, 1, -.24), tide=-1.4, eyes=.9, brow=1.1, bill=.1, late=2, wave=3), dict(x=4, y=4, rx=1.05, ry=.96, duck=(2, 0, .12), tide=.8, brow=1., late=-1, wave=4), dict(x=1, y=2, rx=.98, ry=1.02, duck=(0, 0, -.04), tide=-.3, brow=.8, late=.5, wave=5), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
GONE = dict(film=0., tide=0., push=(0., 0.), rx=1., ry=1., y=0.)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=11, y=6, rx=1.10, ry=1.06, push=(0., 0.), duck=(0, 0, .1), tide=1., red=.35, eyes=1.1, brow=.2, bill=.4, size=1.14, late=0., drops=(), three=(.05, 1), hot=0.), dict(x=9, y=6, rx=1.24, ry=1.20, red=.8, size=1.26, brow=1.3, bill=.8, hot=1., three=(.06, 2.2), t=.3, duck=(0, 1, -.06)), dict(x=8, y=6, rx=1.36, ry=1.30, red=1.1, size=1.38, bill=1.1, three=(.07, 3.6), t=.6, duck=(-1, 0, .05)),
    dict(GONE, x=8, y=16, size=1.30, duck=(0, 0, -.12), eyes=1.1, brow=-.6, bill=.8, red=.7, cheek=0.), dict(y=11, size=1.16, duck=(0, 0, .30), red=.3, brow=-.9, bill=.5), dict(y=-14, size=1.08, duck=(0, 0, .16), red=0., eyes=.2, brow=0., suds=1.12), dict(y=-6, duck=(0, 0, -.10), eyes=.7, brow=.4, bill=.1, suds=1.05), dict(y=-14, duck=(0, 0, .02), eyes=.9, brow=.9, bill=0., suds=1.08), dict(eyes=.9, brow=1.2, duck=(0, 0, 0.)), dict(eyes=.9), dict(eyes=.9, bill=.3))
def death(i):
    k = {5: .22, 6: .50, 7: .78, 8: 1.05}.get(i); f = figure(**{**DT[min(i, len(DT) - 1)], **(dict(drops=spray(k, 8, -46, 22, 74)) if k else {})})
    if i == 5: f.glow(blast(CX + 8, GROUND - 46, 38, .8, 4) * (~f.solid) * (Y < GROUND), SOAP)
    if i in (5, 6): wall(f, i - 5 + .12, 8, -46, 40)
    if i >= 11: r = (1.6, 2.8, 4., 5., 0, 0)[min(5, i - 11)]; d = np.hypot(X - CX + 17 + r, Y - GROUND + 26 + 2 * (i - 11)); f.glow(np.where(np.abs(d - r) < .7, .62, 0) * (r > 0) + np.where(np.hypot(X - CX + 17 + r * 1.3, Y - GROUND + 26 + 2 * (i - 11) + r * .4) < .8, .9, 0) * (r > 0), SOAP)          # and it begins again, very small
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'ooze', SOAP, SUDS
