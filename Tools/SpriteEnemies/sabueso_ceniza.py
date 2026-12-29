"""Sabueso de Ceniza: a bloodhound the fire finished with, and he went on sniffing. His tail has been burning down since the last century."""
import kit; CANVAS = (290, 160, 176, 138); kit.canvas(*CANVAS)
from kit import *
ASH = ramp('2e2236', '624c60', '9a7f88', 'cbb3ae', 'ebdccc', 'fffaea'); CHAR = ramp('0d0a16', '1f1a2a', '352c40', '53465c', '80707e'); GUM = ramp('30101e', '7c2c3c', 'c45c5c', 'f09a86'); TOOTH = ramp('6a6070', 'c8beb4', 'fffaea'); STRAP = ramp('0e1a34', '20406e', '3f78a4'); BRASS = ramp('4a2c14', 'a87428', 'f0c860'); GREY = ramp('343044', '504a62', '787088', 'a49cac', 'cdc6cc'); EMBER = ramp('4a1010', 'b8341a', 'f07c2a', 'ffd070', 'fff6da'); LOOK = ramp('8a3a18', 'f0a03c', 'ffe49a', 'fffdf0')
PALETTE = ASH + CHAR + GUM + TOOTH + STRAP + BRASS + GREY
#  ch, hn: middle and turn of the rib cage and of the haunches; hd: middle of the head and its turn; f1, f2: near and far front paw (x, y, how much the paw hangs); b1, b2: near and far hind paw; tail; ear: how far the tips swing; sniff: how open the nose is; flake: how much of him is coming off; sag: how much he has gone to powder
BASE = dict(ch=(-10., -42., .0), hn=(23., -43., .04), hd=(-33., -62., .10), f1=(-27., -23., 1.), f2=(-10., 0., 0.), b1=(24., 0.), b2=(36., 0.), tail=((31., -49.), (37., -60.), (39., -72.), (43., -84.)), ear=(0., 0.), jaw=0., eyes=.8, brow=0., sniff=0., tongue=0., flakes=(), clods=(), smoke=0., heat=1., puff=1.)
def joint(a, b, l1, l2, sd):                                      # where the middle of a leg goes when its two ends are known
    dx, dy = b[0] - a[0], b[1] - a[1]; d = math.hypot(dx, dy) or .01; e = min(d, (l1 + l2) * .995); u = (l1 * l1 - l2 * l2 + e * e) / (2 * e); h = math.sqrt(max(0, l1 * l1 - u * u)); return (a[0] + dx / d * u - dy / d * h * sd, a[1] + dy / d * u + dx / d * h * sd)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); fl = lambda y: min(GROUND + .4, y)
    def at(o, k=1.): c, s = math.cos(o[2]), math.sin(o[2]); return lambda *L: [(CX + o[0] + (q[0] * c - q[1] * s) * k, fl(GROUND + o[1] + (q[0] * s + q[1] * c) * k)) + tuple(q[2:]) for q in L]
    C, N = at(p['ch']), at(p['hn']); crust = lambda q, d: .20 * (noise(X * .5, Y * .28, 9) - .5) - .16 * (np.abs(noise(X * .16 + 3, Y * .2, 4) - .5) < .035)
    def paw(x, y, r, R, lo):                                      # charred up to the ankle
        c, s = math.cos(r), math.sin(r); K = lambda *L: [(x + u * c - v * s, fl(y + u * s + v * c)) for u, v in L]
        f.form(K((-7.4, -.2), (-6.4, -4), (-1, -5.6), (3.6, -4.6), (4, -.4), (-1, .6)), R, 3, lo + .06)
        for u in (-4.4, -1.6): f.stroke(K((u, -3), (u - .5, -.4)), R[0], .5)
    def fore(root, q, lo):
        a = C(root)[0]; x, y, h = CX + q[0], GROUND + q[1], q[2]; w = (x + 1.6 + 2.4 * h, y - 5 - 2 * h); e = joint(a, w, 17, 19, -1)
        f.limb([a, ((a[0] + e[0]) / 2 + 1, (a[1] + e[1]) / 2), e, ((e[0] + w[0]) / 2 - .4, (e[1] + w[1]) / 2), w, (x + 1, y - 3)], (7.4, 5.6, 3.7, 2.8, 2.7, 2.6), ASH, lo, crust, n=56)
        m = tube([((e[0] + w[0]) / 2, (e[1] + w[1]) / 2), w, (x + 1, y - 3)], (1.6, 2.9, 2.7), 24)[0] & f.solid; f.ink(m & (Y > min(w[1], (e[1] + w[1]) / 2) + 2 + 3 * noise(X * .5, Y * 0, 3)), CHAR, tube([e, w, (x, y - 2)], (3.7, 2.8, 2.7), 24)[1] + lo - .04); paw(x, y, -.9 * h, CHAR, lo - .04)
    def hind(root, q, lo):
        a = N(root)[0]; x, y = CX + q[0], fl(GROUND + q[1]); hk = (x + 7, y - 14); k = joint(a, hk, 17, 18, 1)
        f.limb([hk, (x + 5, y - 8), (x + 1, y - 3)], (3., 2.4, 2.7), ASH, lo - .02, crust, n=24); m = tube([(x + 6, y - 9), (x + 1, y - 3)], (2.6, 2.9), 16); f.ink(m[0] & f.solid & (Y > y - 9 + 3 * noise(X * .5, Y * 0, 5)), CHAR, m[1] + lo - .04); paw(x, y, 0, CHAR, lo - .04)
        f.limb([a, ((a[0] + k[0]) / 2 - .6, (a[1] + k[1]) / 2 + 1), k, ((k[0] + hk[0]) / 2 + .4, (k[1] + hk[1]) / 2 + 1), hk], (9.6, 8., 5.4, 3.6, 2.8), ASH, lo + .02, crust, n=56)
    hind((3, -1), p['b2'], -.24); fore((0, 6), p['f2'], -.24)
    # the tail: a cigar that nobody finishes
    T = [(CX + x, fl(GROUND + y)) for x, y in p['tail']]; f.limb(T, (3.6, 2.8, 2.5, 2.4), ASH, .0, lambda q, d: .1 * np.sin(q * 46), n=56); e, e0 = T[-1], curve(T, .8); d = math.atan2(e[1] - e0[1], e[0] - e0[0]); z = curve(T, .86); f.limb([curve(T, .72), z], (2.6, 2.6), CHAR, .1, n=14)
    tip = (e[0] + math.cos(d) * 1.4, e[1] + math.sin(d) * 1.4); hot = np.clip(1.25 - np.hypot(X - tip[0], Y - tip[1]) / 3.6, 0, 1) * p['heat']; q = p['smoke']
    if p['puff'] > .05: S = [(e[0] + math.sin(q * tau + k * .75) * (.6 + k * .5) + k * .4, e[1] - 3 - k * 3.1, (1.3 + .26 * k) * p['puff'], .95 - .05 * k) for k in range(8)]; f.smoke(S, GREY[1:4], seed=2)
    f.glow(hot, EMBER)
    # rib cage, waist and haunches: one long hide
    hide = f.form(C((-15, 1), (-14, -8), (-7, -14), (3, -14)) + N((-14, -11), (-4, -12.4), (5, -11), (10, -5), (10, 3), (3, 8), (-7, 5)) + C((14, 7), (8, 12.6), (0, 16), (-8, 15), (-13, 9)), ASH, 12, .04, 0., add=crust(0, 0)); lit = relief(hide, 12) + .06
    sad = ring(C((-6, -16), (2, -9), (11, -3)) + N((-15, -1), (-6, 1), (1, -4), (6, -14), (-4, -16)) + C((5, -18))) & hide; f.ink(sad & (noise(X * .55, Y * .55, 6) > .16), CHAR, lit - .10 + .16 * (noise(X * .5, Y * .3, 9) - .5)); e = sad & grow(hide & ~sad) & (noise(X * .3, Y * .3, 14) > .52); f.glow(e * (.24 + .5 * noise(X * .5 + p['smoke'] * 9, Y * .5, 15)) * min(1, p['heat']), EMBER)          # the saddle is still coal, and the line where it burns goes on
    for k in range(4): r = C((5 + 3.4 * k, -4 + .8 * k), (7 + 3.3 * k, 2 + .4 * k), (5 + 3.2 * k, 9 - 1. * k)); f.stroke(r, ASH[2], .8, hide & ~sad); f.stroke([(x - 1.3, y) for x, y in r], ASH[5], .5, hide & ~sad)
    for L in (C((-10, 3), (-6, 8), (-7, 13)), C((-3, 9), (1, 12), (6, 10.6)), N((4, -2), (7, 2), (4, 6))): f.stroke(L, ASH[1], .6, hide)
    hind((0, 0), p['b1'], .02); q = N((-3, -8), (4, -7), (7, -1)); f.stroke(q, ASH[1], .6, hide)
    # neck
    H_ = at(p['hd']); a = C((-8, -5))[0]; b = H_((9, 4))[0]; nk = [a, ((a[0] + b[0]) / 2 - 1.4, (a[1] + b[1]) / 2 + 1), b]; ex, ey = p['ear']; j = p['jaw'] * 7; sn = p['sniff']
    f.form(H_((2, -9), (-4 + ex * .5, -4), (-7 + ex, 8 + ey), (-3 + ex, 18 + ey), (3 + ex * .6, 12), (8, 0)), CHAR, 3, -.12)
    f.limb(nk, (11.4, 9.4, 8.6), ASH, .0, crust, n=26); f.form(H_((1, 8), (-3, 13), (-2, 19), (3, 22)) + C((-14, -1), (-8, -2)) + H_((9, 12)), ASH, 5, -.08, line=ASH[1])      # dewlap
    u, v = curve(nk, .22), curve(nk, .42); d = math.atan2(v[1] - u[1], v[0] - u[0]); A = [(u[0] - math.sin(d) * k + math.cos(d) * 1.6 * (k * k / 100 - 1) * -1, u[1] + math.cos(d) * k + math.sin(d) * 1.6 * (k * k / 100 - 1) * -1) for k in (-10.6, 0, 11)]; f.limb(A, (2.4, 2.5, 2.4), STRAP, .1, n=30)
    z = min(A, key=lambda q: q[0]); f.orb(z[0] - .4, z[1] + 5, 2.9, 3.2, BRASS, .16); f.flat((np.abs(X - z[0] + .4) < .6) & (np.abs(Y - z[1] - 5) < 1.6), BRASS[0])
    # lower jaw
    f.form(H_((-1, 5), (-9, 7 + .7 * j), (-19, 7.6 + 1.2 * j), (-23, 9 + 1.35 * j), (-20, 12 + 1.3 * j), (-9, 13 + .9 * j), (1, 11 + .2 * j)), ASH, 3, -.12)
    if j > .6:
        f.flat(ring(H_((-24, 4), (-22, 9.4 + 1.15 * j), (-11, 9.6 + .85 * j), (0, 8), (-4, 2))), GUM[0]); f.form(H_((-3, 8 + .2 * j), (-12, 7.4 + .7 * j), (-20 - 4 * p['tongue'], 8 + 1.1 * j - p['tongue']), (-19 - 5 * p['tongue'], 11 + 1.2 * j), (-9, 11 + .8 * j)), GUM, 2, .1)
        f.teeth(H_((-21, 10 + 1.2 * j))[0], H_((-8, 10.6 + .8 * j))[0], 5, -3.2, TOOTH, .9)
    # head: a skull like an egg, all the skin that was left over, and the nose
    if j > .6: f.teeth(H_((-26, 6))[0], H_((-10, 7))[0], 6, 5.6, TOOTH, .98)
    h = f.form(H_((12, 1), (11, -8), (5, -13.6), (-3, -13.4), (-8, -9.4), (-14, -7), (-22, -7), (-28, -5), (-30.6, 0), (-29, 6 - .3 * j), (-25, 11 - .5 * j), (-19, 11 - .3 * j), (-13.6, 14.6 - .5 * j), (-7.4, 11.6 - .1 * j), (2, 11), (9, 8)), ASH, 8, .06, 0., add=crust(0, 0))
    f.stroke(H_((-27, 1.6), (-20, 1), (-13, 4), (-9, 10)), ASH[1], .8, h); f.stroke(H_((-18, 1.4), (-19.6, 5), (-18.4, 8.6)), ASH[2], .7, h)              # the hanging lip
    for k in range(3): f.stroke(H_((-24 + 3.4 * k, -6.2), (-23.4 + 3.4 * k - 1.2 * sn, -4), (-24.4 + 3.4 * k, -1.8)), ASH[2], .6, h)
    for x, y in ((-23, 4), (-21.4, 6.6), (-25, 6)): z = H_((x, y))[0]; f.flat((np.abs(X - z[0]) < .6) & (np.abs(Y - z[1]) < .6) & h, CHAR[2])
    z = H_((-29.6, -4.4))[0]; f.orb(z[0], z[1], 6. + .7 * sn, 5. + .5 * sn, CHAR, .06, p['hd'][2]); q = H_((-31.6, -7))[0]; f.flat(np.hypot((X - q[0]) / 1.7, (Y - q[1]) / 1) < 1, ASH[5])
    q = H_((-32., -3))[0]; f.flat(np.hypot((X - q[0]) / (1.7 + sn), (Y - q[1]) / (1.3 + .8 * sn)) < 1, CHAR[0]); q2 = H_((-27.4, -2.4))[0]; f.flat(np.hypot((X - q2[0]) / (1.3 + .6 * sn), (Y - q2[1]) / (1.1 + .6 * sn)) < 1, CHAR[0])
    if sn > .1: f.glow(np.maximum(np.clip(1.1 - np.hypot(X - q[0], Y - q[1]) / (1.5 + 1.2 * sn), 0, 1), np.clip(1. - np.hypot(X - q2[0], Y - q2[1]) / (1. + sn), 0, 1)) * min(1, sn), EMBER)
    # eyes that have seen a lot of smoke
    for x, w in ((-11.4, 3.1), (-1., 3.9)):
        q = H_((x, -3.4))[0]; k = 1 if x < -5 else -1; f.flat((np.hypot((X - q[0]) / (w + 1.), (Y - q[1]) / 4.) < 1) & h, ASH[1]); f.flat((np.hypot((X - q[0]) / (w + .6), (Y - q[1] - 2) / 2.6) < 1) & h & (Y > q[1] + 1), GUM[1])
        f.eye(q[0], q[1], w, 3.3, LOOK, p['eyes'], (.5 * p['brow'] - .16) * k, ASH[0], look=(-1, .2), cut=h)
        if p['eyes'] > .3: f.flat((np.abs(X - q[0] + 1.) < 1.1) & (np.abs(Y - q[1] - .2) < 1.7 * p['eyes']) & h, CHAR[0])
        b = 2.2 * p['brow']; f.form(H_((x - 5 * k, -7.4 - b * .4), (x - k, -9.6), (x + 5.4 * k, -9 + b), (x + 5 * k, -6.2 + b), (x, -6.6 + b * .3), (x - 5 * k, -4.6 - b * .4)), ASH, 2, .12, line=ASH[1])
    for L in (((-9, -9.6), (-5, -11), (0, -10.4)), ((-7, -12), (-3, -13), (2, -12.4))): f.stroke(H_(*L), ASH[2], .7, h)
    # the near ear, long as a sock
    E_ = H_((3, -11), (9, -13), (15 + .3 * ex, -8 + .2 * ey), (18 + .7 * ex, 4 + .6 * ey), (19 + ex, 16 + ey), (15 + 1.1 * ex, 23 + ey), (9 + 1.1 * ex, 21 + ey), (8 + .8 * ex, 10 + .7 * ey), (6 + .3 * ex, 0)); m = f.form(E_, CHAR, 5, -.02, .2, 3); f.stroke(H_((8, -8), (13 + .5 * ex, 4 + .5 * ey), (13.6 + ex, 18 + ey)), CHAR[1], .8, m); f.stroke(H_((12, -8), (16.4 + .5 * ex, 4 + .5 * ey), (17 + ex, 14 + ey)), CHAR[4], .5, m)
    fore((-5, 5), p['f1'], .10)
    for x, y, r in p['flakes']: f.slab([(CX + x - r, fl(GROUND + y)), (CX + x + r * .3, fl(GROUND + y - r)), (CX + x + r, fl(GROUND + y + r * .2)), (CX + x - r * .1, fl(GROUND + y + r * .9))], ASH, .8)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); g = max(0., math.sin(tau * 3 * (t - .30))) if .30 < t < .80 else 0.; z = 1. if .30 < t < .80 else 0.; z = math.sin(math.pi * (t - .30) / .5) if z else 0.          # three sniffs, each a little nearer
    return figure(ch=(-10 - 1.4 * z, -42 - .8 * b, .01 * l - .02 * z), hn=(23, -43 - .5 * l, .04 + .01 * b), hd=(-33 - 3.4 * z - .8 * g, -62 - 1.2 * b + 1.6 * z - 1.6 * g, .10 - .06 * z - .07 * g), f1=(-27 - .6 * l2, -23 - .9 * l + .7 * g, 1.), sniff=g, brow=.25 * z, ear=(1.2 * l3 + 1.6 * g - 1.4 * z, -.6 * l3), tail=((31, -49 - .5 * l), (37 + .5 * l2, -60 - .5 * l), (39 + 1.5 * l3, -72), (43 + 3. * l3, -84 - .8 * l2)), smoke=t, heat=.85 + .15 * l2,
        eyes={3: .4, 4: .08, 5: .5}.get(i, .8 - .12 * z), flakes=tuple((x + 2 * math.sin(tau * (t + o) * 2), y + ((t + o) % 1) * (-y), 1.3) for x, y, o in ((6, -30, .1), (30, -26, .6)) if ((t + o) % 1) < .9))
AT = steps(BASE, None, dict(ch=(-4, -40, -.06), hn=(26, -40, .08), hd=(-24, -56, .14), f1=(-20, -8, .5), brow=.7, ear=(2, -1), tail=((34, -46), (44, -54), (52, -63), (61, -70))), dict(ch=(4, -36, -.10), hn=(30, -33, .16), hd=(-15, -47, .10), f1=(-14, 0, 0), f2=(-2, 0, 0), brow=1., jaw=.2, eyes=.85, ear=(4, 1), b1=(26, 0), b2=(38, 0), tail=((38, -38), (50, -42), (61, -42), (72, -46))), dict(ch=(9, -32, -.16), hn=(34, -28, .22), hd=(-9, -41, .02), f1=(-12, 0, 0), f2=(0, 0, 0), jaw=.45, ear=(5, 2), tail=((43, -33), (55, -33), (66, -28), (78, -28)), sniff=.6),
    dict(ch=(-38, -56, .20), hn=(-5, -45, .26), hd=(-64, -70, .12), f1=(-66, -40, .8), f2=(-56, -36, 1.), b1=(17, -12), b2=(28, -16), jaw=1.3, brow=1.1, eyes=1., tongue=.8, sniff=1., ear=(13, -14), tail=((3, -46), (15, -42), (27, -44), (38, -40)), flakes=((14, -24, 2.), (24, -34, 1.6), (4, -16, 1.4), (34, -26, 1.2))),
    dict(ch=(-54, -46, -.12), hn=(-21, -51, -.14), hd=(-84, -46, -.14), f1=(-66, 0, .0), f2=(-52, -2, 0.), b1=(6, -20), b2=(18, -26), jaw=.35, tongue=0., brow=1.3, ear=(7, -16), tail=((-12, -57), (-3, -68), (8, -74), (19, -83)), flakes=((26, -14, 2.), (34, -22, 1.6), (12, -6, 1.4), (-100, -60, 1.6), (-112, -46, 1.3))), dict(ch=(-53, -43, -.02), hn=(-21, -45, .0), hd=(-82, -52, .16), b1=(-16, 0), b2=(-4, 0), jaw=.55, ear=(-3, -4), sniff=.4, tail=((-12, -51), (-3, -63), (0, -75), (8, -86)), flakes=((30, -4, 2.), (38, -10, 1.6), (-112, -40, 1.4), (-118, -26, 1.2))),
    dict(ch=(-42, -45, -.04), hn=(-10, -46, .02), hd=(-68, -62, .02), f1=(-58, -14, .7), f2=(-46, -8, .5), b1=(-8, 0), b2=(4, 0), jaw=.2, brow=.7, sniff=0., eyes=.8, ear=(5, -4), flakes=((-108, -8, 1.4),), tail=((-1, -52), (10, -61), (18, -71), (28, -79))), dict(ch=(-24, -44, .02), hn=(8, -45, .04), hd=(-48, -63, .10), f1=(-40, -20, 1.), f2=(-24, 0, 0.), b1=(10, -5), b2=(20, 0), jaw=.05, brow=.4, ear=(-2, 1), flakes=(), tail=((16, -51), (25, -61), (30, -72), (38, -81))), dict(ch=(-13, -42.6, .01), hn=(20, -43.4, .04), hd=(-37, -62.6, .10), f1=(-30, -23, 1.), f2=(-12, 0, 0.), b1=(22, 0), b2=(34, 0), jaw=0., brow=.1, ear=(1, 0), tail=((28, -49), (35, -60), (38, -72), (43, -83))))
def attack(i):
    f = idle(0) if i == 0 else figure(**{**AT[i], 'smoke': i / 10})
    if i == 4: dust(f, CX + 24, GROUND - 1, 8, 18, 1., 3, GREY[1:])
    if i in (4, 5):                                               # the teeth leave their own light
        s, l = f.solid.copy(), f.lit.copy(); [sweep(f, CX - 66, GROUND - 50 + 7 * k, 46 - 2 * k, 5.2 if i == 4 else 4.5, 3.7 if i == 4 else 2.8, 3.6, .85, EMBER) for k in (-1, 1)]; f.lit = np.where(s, l, f.lit)
    if i == 5: f.glow(blast(CX - 114, GROUND - 42, 19, 1.1, 5, .95) * (~f.solid), EMBER); dust(f, CX - 62, GROUND - 1, 7, 18, .8, 2, GREY[1:])
    if i == 6: f.glow(blast(CX - 116, GROUND - 46, 17, .5, 6, 1.) * (~f.solid), EMBER); sparks(f, [(CX - 112 - 8 * math.cos(k * 1.3), GROUND - 48 - 15 * math.sin(k * 1.3), 1.1) for k in range(6)], EMBER)
    return f
DIG = dict(ch=(-14., -34., -.24), hn=(20., -45., -.14), hd=(-36., -30., -.42), f1=(-32., -2., .4), f2=(-10., -6., .9), b1=(25., 0.), b2=(38., 0.), brow=.6, eyes=.7, tail=((29., -52.), (38., -63.), (44., -74.), (52., -84.)))
CT = steps(BASE, None, dict(hd=(-33, -56, .0), f1=(-26, -12, .6), sniff=.8, brow=.2, ear=(-1, 2)), dict(DIG, ch=(-13, -37, -.14), hd=(-34, -38, -.34), f1=(-28, -1, 0), f2=(-14, 0, 0), sniff=1., ear=(-6, 4), brow=.1), dict(DIG, f1=(-38, -12, .3), f2=(-14, 0, 0), sniff=0., ear=(-4, 0)), dict(f1=(-16, 0, .9), f2=(-30, -12, .3), hd=(-37, -32, -.36), ear=(-9, 3)), dict(f1=(-40, -13, .3), f2=(-4, 0, .9), hd=(-36, -29, -.46), ear=(-3, -2)), dict(f1=(-16, 0, .9), f2=(-30, -12, .3), hd=(-38, -32, -.36), ear=(-9, 3)), dict(f1=(-40, -13, .3), f2=(-4, 0, .9), hd=(-36, -29, -.46), ear=(-3, -2)), dict(f1=(-18, 0, .8), f2=(-26, -9, .3), hd=(-37, -32, -.36), ear=(-8, 2)), dict(new=1, ch=(-12, -39, -.06), hd=(-34, -52, .3), f1=(-26, 0, 0), eyes=.15, ear=(9, -10), jaw=.2, brow=-.3), dict(ch=(-11, -41, .03), hd=(-33, -59, -.02), f1=(-26, -14, .7), eyes=.6, ear=(-6, -3), jaw=0., brow=.5), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 'smoke': i / 12})
    if 3 <= i <= 9:                                               # he throws the floor over himself: ash behind, ash in front, and what was still lit inside
        k = (i - 2) / 6; s = f.solid.copy(); B = [(CX + 34 + 26 * math.cos(j * 1.9) * min(1, .5 + k), GROUND - 10 - 34 * min(1, k * 1.2) * abs(math.sin(j * 1.3 + .4)) - 5 * k, (8 + 3 * (j % 3)) * min(1, .35 + k) * (1 if i < 9 else .6), .95) for j in range(9)] + [(CX - 56 + 15 * math.cos(j * 2.2), GROUND - 4 - 13 * k * abs(math.sin(j * 1.7)), (5 + 2 * (j % 3)) * min(1, .4 + k) * (1 if i < 9 else .6), .9) for j in range(6)]
        f.smoke(B, GREY[1:], seed=3 + i % 2); a = f.air & ~s & (Y > GROUND - 54); h = (noise(X * .3 + i * 2, Y * .3 - i * 1.4, 19) - .74) * 3.4; f.glow(np.where(a & (h > 0), .2 + h, 0), EMBER)
    return f
HT = steps(BASE, dict(ch=(2, -46, .26), hn=(33, -41, .16), hd=(-16, -70, .55), f1=(-22, -34, .4), f2=(-8, -16, .8), b1=(32, 0), b2=(44, 0), eyes=.2, brow=-1., jaw=.8, ear=(-6, -12), tail=((41, -45), (52, -42), (60, -34), (66, -24)), flakes=((-36, -52, 2.4), (-46, -64, 1.8), (-40, -78, 1.6), (-52, -46, 1.4)), heat=.5), dict(ch=(9, -45, .32), hn=(39, -38, .2), hd=(-6, -71, .75), f1=(-14, -38, .4), f2=(-2, -18, .8), b1=(37, 0), b2=(49, 0), jaw=1., ear=(-9, -14), tail=((47, -41), (58, -35), (64, -25), (66, -13)), flakes=((-46, -50, 2.4), (-60, -66, 1.8), (-50, -88, 1.6), (-66, -40, 1.4))), dict(ch=(4, -40, .06), hn=(35, -40, .06), hd=(-16, -58, .30), f1=(-14, -4, .3), f2=(2, 0, 0), jaw=.4, eyes=.3, ear=(5, 2), tail=((43, -45), (54, -48), (63, -44), (72, -40)), flakes=((-52, -26, 2.4), (-66, -36, 1.8), (-54, -52, 1.6), (-72, -14, 1.4)), heat=.7), dict(ch=(-2, -39, .06), hn=(30, -42, .06), hd=(-24, -52, -.06), f1=(-18, 0, 0), f2=(-4, 0, 0), b1=(31, 0), b2=(43, 0), jaw=0., eyes=.6, brow=.5, ear=(-5, 3), tail=((38, -48), (48, -56), (56, -62), (66, -66)), flakes=((-54, -4, 2.4), (-68, -8, 1.8), (-56, -20, 1.6))), dict(ch=(-7, -41, .03), hn=(26, -43, .04), hd=(-29, -58, .04), f1=(-23, -10, .6), f2=(-8, 0, 0), b1=(27, 0), b2=(39, 0), brow=.7, eyes=.75, ear=(-1, 1), flakes=(), heat=1., tail=((34, -49), (43, -59), (48, -70), (56, -79))), dict(ch=(-9, -42, .01), hn=(24, -43, .04), hd=(-32, -61, .08), f1=(-26, -20, .9), f2=(-10, 0, 0), b1=(24.6, 0), b2=(36.6, 0), brow=.3, ear=(.5, 0), tail=((32, -49), (40, -60), (44, -72), (50, -83))), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 'smoke': i / 7})
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2]), dict(ch=(-4, -36, -.04), hn=(30, -33, .14), hd=(-26, -47, -.06), f1=(-20, 0, 0), f2=(-6, 0, 0), b1=(26, 0), b2=(38, 0), jaw=0., eyes=.6, brow=-.8, ear=(-2, 1), tail=((38, -37), (48, -42), (56, -48), (65, -51)), flakes=((-40, -20, 1.6), (6, -14, 1.4)), heat=.8), dict(ch=(-6, -36, .24), hn=(27, -21, .36), hd=(-28, -51, .10), sniff=.5, b1=(18, 0), b2=(31, 0), f1=(-21, 0, 0), f2=(-8, 0, 0), tail=((36, -20), (47, -18), (57, -20), (66, -27)), ear=(0, 0), eyes=.75), dict(hd=(-30, -53, .16), sniff=1., eyes=.6, flakes=()), dict(hd=(-29, -50, .02), sniff=0., eyes=.35), dict(hd=(-28, -47, -.10), eyes=.12), dict(eyes=.05))
def powder(f, k):                                                 # he was only holding the shape out of habit: from the tail to the nose he lets go of it, grain by grain
    O = np.clip((CX + 66 - X) / 118, 0, 1) * .72 + .28 * noise(X * .2, Y * .2, 23); m = f.solid & (O < k); s, rgb = f.solid.copy(), f.rgb.copy(); f.solid &= ~m; f.lit &= ~(O < k); f.air &= ~(O < k)
    ys, xs = np.where(m & (O > k - .22)); g = ((xs * 7 + ys * 13) % 7) < 2; ys, xs = ys[g], xs[g]; dy = (((k - O[ys, xs]) * 210) + (xs * 5 + ys * 3) % 7).astype(int); y2 = np.minimum(ys + dy, H - (H - int(GROUND)) - 1); f.air[y2, xs] = True; f.airrgb[y2, xs] = rgb[ys, xs]          # grains in the air have no ink
    q = min(1, max(0, (k - .12) / .8)); a, b = 60, 60 - 104 * q ** .8; h = 21 * q ** .7; P = [(CX + a, GROUND), (CX + a - 10 * q, GROUND - .22 * h), (CX + a * .72 + b * .28, GROUND - .62 * h), (CX + a * .56 + b * .44, GROUND - .74 * h), (CX + a * .42 + b * .58, GROUND - h), (CX + a * .3 + b * .7, GROUND - .82 * h), (CX + a * .16 + b * .84, GROUND - .44 * h), (CX + b + 6 * q, GROUND - .16 * h), (CX + b - 2, GROUND)]
    if q > .02: z = f.form(P, ASH, 12, .02, .5, 5); f.ink(z & (noise(X * .4, Y * .5, 8) > .66), CHAR, relief(z, 12)); f.glow(z * (noise(X * .3, Y * .4, 27) > .80) * .4, EMBER)
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 'smoke': i / 9, 'puff': 1. if i < 9 else 0.}); k = {7: .16, 8: .42, 9: .74, 10: 1.02}.get(i, 1.5 if i > 10 else 0)
    if k: powder(f, k)
    if i in (8, 9, 10): dust(f, CX + (30, 6, -14)[i - 8], GROUND - 2, 9, 30, 1.2, 4, GREY[1:])
    if i >= 10:                                                   # what is left: the nose, the tag, and it sniffs once more
        x, y = CX - 6, GROUND - 20 + (-6 if i == 10 else 0); f.orb(x, y, 6. + (i == 12), 5., CHAR, .08); f.flat(np.hypot((X - x + 2.4), (Y - y + 2.6)) < 1.1, ASH[5]); f.flat(np.hypot((X - x + 2.6) / 1.6, (Y - y - 1.4) / 1.2) < 1, CHAR[0]); f.orb(CX - 27, GROUND - 6, 2.9, 3., BRASS, .16)
        if i == 12: f.glow(np.clip(1.1 - np.hypot(X - x + 2.6, Y - y - 1.4) / 2.2, 0, 1), EMBER)
        f.smoke([(CX + 20 + math.sin(j * .8 + i) * 2, GROUND - 24 - 4 * j, 1.6 + .3 * j, .9) for j in range(6)], GREY[1:4], seed=2)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'emberhound', EMBER, ASH
