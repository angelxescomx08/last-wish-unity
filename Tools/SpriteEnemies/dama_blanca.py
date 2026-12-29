"""La Dama del Pasillo: she appears so that you look at her. If you do not, she comes closer."""
import kit; CANVAS = (248, 172, 156, 154); kit.canvas(*CANVAS)
from kit import *
SILK = ramp('1c2140', '3f4a78', '7684ae', 'b2c0d8', 'e2ecf2', 'ffffff'); SKIN = ramp('2c3454', '66789c', 'a4b8cc', 'dce8ea'); HAIR = ramp('07060f', '14132a', '272646', '474672', '7472a4'); SASH = ramp('2a1238', '5a2460', '94407e', 'd878a4'); MAW = ramp('08060e', '1e0f24'); COLD = ramp('14406a', '2a86b8', '6ad8ee', 'd0fbff'); MIST = ramp('2a3458', '45557e', '6a7ea6', '9cb0cc')
PALETTE = SILK + SKIN + HAIR + SASH + MAW + MIST
#  y: how high she floats; lean; head: where it is and how it hangs; e, h: elbow and hand of the arm in front; e2, h2: the other one; spread: how open the fingers are; hem: how the skirt trails; hair: how it flies (0 falls, 1 up); veil: how covered she is
BASE = dict(x=0., y=8., lean=0., sq=1., head=(-4., -70., -.12), e=(-13., -45.), h=(-12., -30.), e2=(4., -44.), h2=(-6., -30.), spread=.2, hem=0., t=0., hair=0., jaw=0., eyes=.85, veil=0., reach=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], tall=80); P = lambda *L: [at(q) for q in L]; hm, t = p['hem'], p['t']; w = lambda k, a=2.: a * math.sin(tau * (t + k)); hr = p['hair']; hx_, hy_, r = p['head']; hd = about((hx_, hy_), r); K = lambda *L: P(*[hd((hx_ + q[0], hy_ + q[1]) + tuple(q[2:])) for q in L])
    D = lambda x, y: (x + hm * max(0, (y + 40) / 40) ** 1.5, y)
    # the hair that falls behind her, down to the waist
    f.form(K((-6, -9), (4, -11), (12, -5), (15 + 6 * hr, 6 - 6 * hr), (19 + 16 * hr + w(.1), 20 - 16 * hr), (21 + 26 * hr + w(.2, 3), 36 - 32 * hr, 1), (14 + 18 * hr + w(.3), 28 - 18 * hr), (12 + 16 * hr + w(.35, 3), 42 - 26 * hr, 1), (6 + 8 * hr, 28 - 8 * hr), (2, 12)), HAIR, 6, -.05)
    def arm(e, h, lo, sh, near):                                  # the sleeve is long and open: the wrist is lost in it
        s0, a, b = at(sh), at(e), at(h); u = math.atan2(b[1] - a[1], b[0] - a[0]); dr = 9 + 5 * abs(math.cos(u)); hang = (b[0] - math.cos(u) * 3 + w(.4, 1.4) + 5 * p['reach'], b[1] + dr); n = (math.sin(u), -math.cos(u)); n = n if n[1] <= 0 else (-n[0], -n[1])
        fl = lambda k: (b[0] + math.cos(u + k[0]) * k[1], b[1] + math.sin(u + k[0]) * k[1])
        for k, l in ((-.55, 11), (-.18, 14.5), (.16, 14.5), (.5, 12), (1.15, 8)): z = k * (.45 + p['spread']); f.limb([fl((z * .3, 2)), fl((z, l * .55)), fl((z * (1.1 - .7 * p['spread']), l * (.86 + .2 * p['spread'])))], (1.7, 1.2, .5), SKIN, lo + .08, n=20, line=SKIN[0])
        f.form([fl((-1.4, 3.4)), fl((-.6, 6)), fl((.6, 6)), fl((1.4, 3.4)), fl((3.1, 2))], SKIN, 2, lo + .05)
        f.form([(s0[0] - 1, s0[1] - 4), ((s0[0] + a[0]) / 2 + n[0] * 4, (s0[1] + a[1]) / 2 + n[1] * 4 - 1), (a[0] + n[0] * 4, a[1] + n[1] * 4), (b[0] + n[0] * 3.4, b[1] + n[1] * 3.4), (b[0] - n[0] * 3, b[1] - n[1] * 3), hang + (1,), (hang[0] + (a[0] - b[0]) * .35 + 1, hang[1] - 3), (a[0] - n[0] * 6, a[1] - n[1] * 6), (s0[0] + 3, s0[1] + 7)], SILK, 5, lo); f.stroke([(s0[0], s0[1] + 1), a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 2)], SILK[1], .8); f.stroke([(b[0] + n[0] * 3, b[1] + n[1] * 3), (b[0] - n[0] * 2, b[1] - n[1] * 2 + 1), hang], SILK[5], .7)
    arm(p['e2'], p['h2'], -.16, (3, -57), False)
    # the dress: one single fall from the shoulders to where it stops being cloth
    hem = [(-20, -3), (-17, 5), (-12, -2), (-8, 7), (-2, 0), (3, 8), (9, 1), (15, 7), (20, -1), (27, 5), (30, -5)]; H_ = [D(x + w(k * .13, 1.6), y + w(k * .21 + .3, 1.6)) + ((1,) if k % 2 else ()) for k, (x, y) in enumerate(hem)]
    m = f.form(P((-3, -63), (-9, -57), (-9, -47), (-7, -39), D(-11, -26), D(-16, -13), *H_, D(23, -16), D(16, -28), (10, -39), (12, -49), (11, -57), (5, -63)), SILK, 11, -.10)
    for a, b, c, col in ((-4, -9, -13, 1), (1, -1, -3, 1), (5, 7, 9, 0), (8, 14, 20, 1)): L = P((a, -38), D(b, -20), D(c, 0)); f.stroke(L, SILK[col], 1.); f.stroke([(q[0] + 1.8, q[1]) for q in L], SILK[4 if a < 3 else 3], .6)
    f.form(P((-8.4, -42), (0, -40), (10.6, -42), (10.4, -37), (0, -35), (-8, -37)), SASH, 2, .06); f.form(P((7, -39), (12, -30), D(14 + w(.2), -14), D(19 + w(.25), -12), (15, -32), (10.4, -40)), SASH, 2, -.02); f.stroke(P((-6, -40), (0, -38.4), (8, -40)), SASH[3], .6)
    f.stroke(P((-6, -56), (-2, -50), (2, -56)), SILK[1], .7); f.stroke(P((-7, -46), (-1, -44), (7, -46)), SILK[1], .6)
    # mist where the feet should be
    f.smoke([(at(D(x, 4))[0] + w(k * .2, 3), GROUND - 5 - 2.4 * (k % 2) + w(k * .3, 1), 5.4 + 1.2 * (k % 3), .9) for k, x in enumerate((-20, -10, 0, 10, 20, 29))], MIST, over=True, seed=6)
    # head: skin, and the hair that hides it
    f.limb([at((1, -58)), at((hx_ * .4, (hy_ - 58) / 2)), K((1, 5))[0]], (3.4, 3., 3.4), SKIN, -.2, n=16)
    j = p['jaw']; h = f.form(K((-9, -4), (-6, -10), (2, -11), (8, -5), (8, 3), (4, 9 + 5 * j), (-3, 11 + 8 * j), (-8, 6 + 5 * j)), SKIN, 6, .06)
    if j > .1: f.flat(ring(K((-6.4, 4), (-2, 2.6), (3, 4), (2.4, 8 + 5 * j), (-2, 9 + 7 * j), (-5.6, 7 + 5 * j))), MAW[0]); f.teeth(K((-5.4, 4.4))[0], K((2.4, 4.4))[0], 4, 2 + j, SKIN, .95)
    else: f.stroke(K((-5.4, 6), (-2.4, 5.4), (.6, 6.4)), SKIN[1], .7)
    for e, wd, sh_ in ((-5.4, 2.6, 1.), (2.6, 2.8, .5)): q = K((e, -1))[0]; f.flat((np.hypot((X - q[0]) / (wd + 1.1), (Y - q[1]) / 3.9) < 1) & h, MAW[1]); f.eye(q[0], q[1], wd, 2.9, COLD, p['eyes'] * (1 if e < 0 else .8), -.1, MAW[0], look=(-.5, .2), cut=h)
    f.stroke(K((-5.8, 2.6), (-6, 6)), COLD[1], .5) if j < .1 else None
    # what falls over her face: three locks with the wet still in them
    f.form(K((-10, -2), (-8, -11), (0, -14.6), (9, -11), (13, -2), (13 + 3 * hr, 10 - 4 * hr), (11 + 8 * hr, 22 - 14 * hr, 1), (8 + 2 * hr, 10), (6, 0), (2, -5), (-1, -7), (-5, -6)), HAIR, 5, .06)
    f.form(K((3, -8), (6.4, -2), (6 + w(.1, .7) + 5 * hr, 9 - 4 * hr), (3 + w(.15) + 10 * hr, 22 - 16 * hr, 1), (1.6 + 2 * hr, 8), (.6, -1), (-1, -7)), HAIR, 3, .12); f.form(K((-6, -9), (-9.4, -5), (-11.4 - 2 * hr, 5 - 3 * hr), (-10.4 + w(.2, .8) - 6 * hr, 19 - 13 * hr, 1), (-8.8, 6), (-7.6, -2), (-3, -8)), HAIR, 3, .16)
    for L in (((-6, -10), (0, -12.6), (6, -9), (9.6, -1)), ((-3, -9), (3, -9.6), (8, -4))): f.stroke(K(*L), HAIR[4], .6)
    for x, y in ((-6, -11.6), (-1, -14), (4.6, -13.4)): q = K((x, y))[0]; f.orb(q[0], q[1], 2., 1.8, SASH, .2); f.flat((np.abs(X - q[0]) < .6) & (np.abs(Y - q[1]) < .6), SILK[5])          # dead flowers
    arm(p['e'], p['h'], -.03, (-5, -57), True)
    v = p['veil']
    if v > .05:                                                    # she draws the dark of the corridor over herself
        g = f.solid & (((X - CX - p['x'] + 30) / 66) < v * 1.25 + .12 * np.sin(Y * .22 + t * 20) - .15); lum = f.rgb.sum(-1) / 765.; k = np.clip((lum * 3.4 + (BAYER - .5) * .7), 0, 2.99).astype(int); f.rgb[g] = np.array([HAIR[0], MAW[1], HAIR[2]], np.uint8)[k[g]]; f.lit &= ~g
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i)
    return figure(t=t, y=8 + 2.2 * b, lean=1.4 * l2, head=(-4 + .5 * l3, -70 + .4 * l, -.12 - .05 * l2 + (.22 if i in (15, 16) else 0)), hem=1.6 * l3, e=(-13 + .5 * l2, -45 + .6 * l3), h=(-12 + .8 * l3, -30 + 1.2 * l3), h2=(-6 + .8 * l3, -30 + l3), hair=.05 + .05 * l3, eyes={6: .4, 7: .08, 8: .5}.get(i, .85))
AT = steps(BASE, None, dict(y=10, lean=5, head=(-2, -71, .02), e=(-12, -43), h=(-6, -34), hem=-3, hair=.05, t=.1), dict(y=13, lean=10, head=(1, -72, .16), e=(-6, -42), h=(4, -44), e2=(10, -44), h2=(8, -34), hem=-7, hair=.0, eyes=1., t=.2, spread=.6), dict(y=16, lean=13, head=(2, -73, .22), e=(-4, -46), h=(9, -55), jaw=.5, hem=-9, eyes=1.15, spread=1., t=.3), dict(x=-26, y=11, lean=-17, head=(-12, -69, -.10), e=(-27, -44), h=(-50, -42), e2=(-18, -45), h2=(-38, -33), hem=16, hair=.9, jaw=1.2, eyes=1.2, reach=1., spread=.9, t=.4), dict(x=-36, y=8, lean=-20, head=(-13, -68, -.02), e=(-28, -43), h=(-45, -28), e2=(-19, -43), h2=(-35, -24), hem=20, hair=1.1, jaw=1.3, reach=1.2, spread=.4, t=.5), dict(x=-35, lean=-17, head=(-12, -68, -.05), h=(-42, -26), hem=15, hair=.8, reach=.6, jaw=.9, t=.6), dict(x=-24, y=10, lean=-7, head=(-7, -69, -.1), e=(-21, -48), h=(-24, -34), e2=(-4, -45), h2=(-14, -32), hem=3, hair=.35, jaw=.2, reach=0., spread=.2, eyes=.9, t=.7), dict(x=-10, y=11, lean=1, head=(-4, -71, -.1), e=(-14, -45), h=(-13, -31), e2=BASE['e2'], h2=BASE['h2'], hem=-4, hair=.1, jaw=0., t=.85), dict(x=-2, y=9, lean=1, hem=-1.5, head=BASE['head'], h=BASE['h'], hair=.05, t=.95))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i in (4, 5):
        for k in range(4): sweep(f, CX - 74, GROUND - 38 + 5 * k, 30, 5.0 if i == 4 else 4.2, 3.5 if i == 4 else 2.6, 2.6, 1. if i == 4 else .7, COLD)
    if i == 5: f.glow(blast(CX - 100, GROUND - 26, 12, .9, 3), COLD)
    if i == 6: f.glow(blast(CX - 102, GROUND - 28, 14, .4, 4), COLD)
    return f
CT = steps(BASE, None, dict(y=9, head=(-4, -69, -.25), e=(-14, -44), h=(-9, -46), e2=(5, -44), h2=(-2, -46), t=.1), dict(y=10, head=(-4, -67, -.35), e=(-15, -48), h=(-9, -58), e2=(8, -48), h2=(2, -58), eyes=.3, t=.2, spread=.5), dict(e=(-15, -50), h=(-8, -63), e2=(8, -50), h2=(3, -63), eyes=0., t=.3, x=2), dict(x=5, y=12, veil=.45, t=.4, hem=-4), dict(x=9, y=13, veil=.95, t=.5, hem=-7), dict(x=13, veil=1.1, t=.6), dict(x=14, veil=.95, t=.7, head=(-4, -70, -.1), e=(-13, -45), h=(-12, -32), e2=(4, -44), h2=(-6, -32), eyes=1.2, hem=-3), dict(x=12, veil=.5, t=.8, eyes=1.1, spread=.2, hem=2), dict(x=8, veil=.12, t=.88, eyes=1., y=10, hem=3), dict(x=3, veil=0., t=.95, eyes=.9, y=9, hem=1.5), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8:
        for e in (-5.4, 2.6): f.glow(np.where(np.hypot((X - CX - CT[i]['x'] - e + 5), (Y - GROUND + CT[i]['y'] + 70) * 1.2) < 1.8, .9, 0), COLD)          # her eyes are the last thing to go
        sparks(f, [(CX + 8 + 30 * math.cos(k * 1.7 + i * .4), GROUND - 48 + 38 * math.sin(k * 2.3 + i * .3), 1.1 if k % 2 else .8) for k in range(9)], COLD)
    return f
HT = steps(BASE, dict(x=6, y=11, lean=14, head=(4, -70, .55), jaw=1., eyes=.2, e=(-20, -56), h=(-30, -60), e2=(6, -52), h2=(-6, -58), spread=1., hem=-10, hair=.5, t=.1), dict(x=13, y=14, lean=19, head=(8, -69, .8), jaw=1.1, eyes=.1, h=(-28, -66), h2=(-4, -64), hem=-15, hair=.8, t=.2), dict(x=13, y=10, lean=7, head=(1, -70, .25), jaw=.5, eyes=.6, e=(-19, -48), h=(-22, -40), e2=(5, -45), h2=(-4, -38), hem=6, hair=.4, spread=.5, t=.35), dict(x=9, y=8, lean=-3, head=(-5, -69, -.15), jaw=.1, eyes=1., h=(-17, -32), hem=6, hair=.15, t=.5), dict(x=5, y=9, lean=1, head=(-4, -70, -.1), jaw=0., e=BASE['e'], h=BASE['h'], e2=BASE['e2'], h2=BASE['h2'], spread=.2, hem=1, hair=.05, t=.7), dict(x=1, y=8, lean=0, hem=0, eyes=.85, t=.85), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=12, y=14, lean=4, head=(0, -72, .1), jaw=1.4, eyes=1.2, e=(-20, -58), h=(-26, -72), e2=(10, -56), h2=(14, -70), spread=1.1, hem=0, hair=1.1, t=.3), dict(y=16, lean=0, head=(0, -73, .0), hair=1.4, h=(-28, -76), h2=(18, -74), t=.38), dict(y=17, jaw=1.5, hair=1.5, t=.46, eyes=1.25), dict(y=15, jaw=.9, hair=1., t=.54, e=(-20, -52), h=(-28, -58), e2=(9, -50), h2=(14, -56), eyes=1.), dict(y=12, sq=.95, head=(-2, -69, -.2), jaw=.4, hair=.5, t=.62, e=(-18, -44), h=(-22, -36), e2=(6, -43), h2=(4, -34), eyes=.7, spread=.3), dict(y=8, sq=.84, head=(-4, -66, -.4), jaw=.1, hair=.2, t=.7, eyes=.5), dict(y=5, sq=.70, head=(-6, -62, -.6), eyes=.35, t=.78), dict(y=3, sq=.56, head=(-8, -58, -.8), eyes=.2, t=.86), dict(y=2, sq=.44, head=(-9, -54, -.95), eyes=.1, t=.94), dict(sq=.36, eyes=.05, t=1.), dict(t=1.06), dict(t=1.12))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if 2 <= i <= 5:                                                # the scream that was waiting for a hundred years
        for n in range(3): d = 20 + 15 * n + 7 * (i - 2); e = np.hypot(X - CX - 12, (Y - GROUND + 86) * 1.1); f.glow(np.where((np.abs(e - d) < 1.2) & (np.sin(np.arctan2(Y - GROUND + 86, X - CX - 12) * 7 + n + i) > -.2), .8 - .2 * n - .1 * (i - 2), 0) * (~f.solid), COLD)
    if i >= 7: f.smoke([(CX + 8 + (k - 2.5) * 13 + 3 * math.sin(i + k), GROUND - 7 - 5 * (k % 2) - 1.4 * (i - 7), (8 + (k % 3)) * max(0, 1 - max(0, i - 11) * .22), .9) for k in range(6)], MIST, over=i > 9, seed=8)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'wraith', COLD, SILK
