"""Tortuga Sepulcro: so old that they buried a village on its back."""
import kit; CANVAS = kit.BIG; kit.canvas(*CANVAS)
from kit import *
SKIN = ramp('131a16', '26392c', '426046', '6b8f60', 'a5bf84'); SHELL = ramp('1a1118', '3a2428', '66432f', '99703f', 'cda660'); STONE = ramp('1c1c2a', '3a3d4e', '656a7a', '9a9fa8', 'd0d2cc'); MOSS = ramp('142a1c', '2b5430', '5b8b3c', 'a3c65a'); HORN = ramp('3a2f30', '7d6a58', 'bfae88', 'efe6c0'); WAX = ramp('8a6a4a', 'd9c090', 'fff4d0'); EYE = ramp('4a2a10', 'b06a14', 'ffc23a', 'fff0a0', 'ffffff')
PALETTE = SKIN + SHELL + STONE + MOSS + HORN + WAX
#  r: the shell tilts; neck: from the shell to the head; inn: how far everything is drawn in (0..1); legs: how each paw stands
BASE = dict(x=0, y=0, r=0., neck=[(-36, -26), (-48, -30), (-56, -38), (-66, -40)], hr=0., jaw=.1, eye=1., inn=0., l1=(0, 0), l2=(0, 0), l3=(0, 0), l4=(0, 0), fire=1., t=0., glow=0., debris=(), sq=1.)
TOMBS = ((-17, 45, 7, 14, -.16, 0), (1, 52, 8, 17, .04, 1), (19, 46, 6.4, 13, .20, 0), (31, 35, 5, 10, .42, 2), (-30, 33, 5, 10, -.40, 2))
def figure(q=None, **kw):
    p = {**BASE, **(q or {}), **kw}; f = Fig(); ox, oy = CX + 6 + p['x'], GROUND - p['y']; r = p['r']; c, s = math.cos(r), math.sin(r); R = lambda a, b: (ox + a * c - (b + 14) * s, oy - 14 + a * s * 1. + (b + 14) * c); u = p['inn']; sq = p['sq']
    def leg(a, d, lo, k):
        if u > .9: return
        b = R(a, -16); e = (ox + a * (1 - .3 * u) + d[0] + (4 if a > 0 else -4), min(GROUND, oy - 1 + d[1] - 6 * u)); f.limb([b, ((b[0] + e[0]) / 2 + (3 if a > 0 else -4), (b[1] + e[1]) / 2), e], (11, 9.4, 9.), SKIN, lo, lambda q, dd: .13 * (noise(X * .4, Y * .4, 6) - .5) * 2, n=26); f.orb(e[0] - 2, e[1] - 1.6, 10., 5., SKIN, lo + .03)
        for j in range(3): f.orb(e[0] - 8 + j * 5.4, min(GROUND, e[1] + 1), 2.7, 2.3, HORN, lo + .08)
    leg(-22, p['l2'], -.18, 0); leg(30, p['l4'], -.18, 1); f.limb([R(38, -14), R(50 - 8 * u, -10), R(60 - 18 * u, -5 + 2 * math.sin(p['t'] * tau))], (6, 4.4, .8), SKIN, -.04, n=20)
    # neck and head
    N = [R(-28, -24)] + [((1 - u) * (ox + a) + u * (ox - 26), (1 - u) * (oy + b) + u * (oy - 25)) for a, b in p['neck'][1:]]; f.limb(N, (10, 9., 8.6, 8.), SKIN, -.02, lambda q, d: .13 * (np.sin(q * 46) > .3) - .06, n=40)
    hx_, hy_ = N[-1]; h = p['hr']; hc, hs = math.cos(h), math.sin(h); Q = lambda a, b: (hx_ + a * hc - b * hs, hy_ + a * hs + b * hc); j = p['jaw']
    if u < .95:
        f.form([Q(6, 3), Q(-6, 4 + j * 4), Q(-17, 4 + j * 9), Q(-15, 8 + j * 10), Q(-4, 10 + j * 5), Q(7, 8)], SKIN, 4, -.05); f.flat(ring([Q(4, 2), Q(-6, 1), Q(-17, 2), Q(-15, 4.6 + j * 8), Q(-4, 5 + j * 3.4)]), (24, 8, 18))
        m = f.form([Q(9, -8), Q(0, -11), Q(-9, -10), Q(-16, -5.4), Q(-20.5, 1), Q(-20, 6.6) + (1,), Q(-15.6, 3.4), Q(-5, 3.4), Q(7, 5.6), Q(11, 0)], SKIN, 7, .05, .22, 1); f.form([Q(-14, -5), Q(-19, -.4), Q(-20.4, 7) + (1,), Q(-15.4, 3.6), Q(-11, 1)], HORN, 4, .02); f.eye(*Q(-7.6, -3.6), 3., 2.9, EYE, p['eye'], .22, SKIN[0], cut=m); f.form([Q(-14, -7.4), Q(-7, -9.6), Q(-1.6, -5.6), Q(-7, -6)], SKIN, 2, .16)
        for a, b in ((2, -10.4), (7, -9)): z = Q(a, b); f.form([(z[0] - 2.4, z[1] + 2), Q(a + 5, b - 7) + (1,), (z[0] + 2.6, z[1] + 2.6)], HORN, 2, .05)
        for k in range(3): z = Q(-3 + k * 4, 8 + j * 4 - k); f.limb([z, (z[0] + 1, z[1] + 4), (z[0] - .6, z[1] + 8 + 1.2 * math.sin(p['t'] * tau + k))], (1.8, 1.5, .5), MOSS, .1, n=12)
    leg(-32, p['l1'], .03, 2); leg(24, p['l3'], .03, 3)
    # the shell
    G = lambda a, b: R(a, b * sq); under = f.form([G(-42, -18), G(-30, -10), G(0, -7), G(32, -9), G(46, -17), G(30, -26), G(-28, -27)], SHELL, 5, -.16); m = f.form([G(-46, -17), G(-44, -28), G(-31, -43), G(-10, -52), G(12, -53), G(33, -43), G(47, -28), G(50, -16), G(30, -17), G(4, -14), G(-24, -15)], SHELL, 15, .02, .12, 2)
    for k in range(-3, 4): f.stroke([G(k * 14.5, -16), G(k * 13 + 1, -30), G(k * 9 + 1, -53)], SHELL[0], .8, m)
    for b, w in ((-29, 46), (-41, 34)): f.stroke([G(-w, b + 6), G(-w * .5, b - 1), G(1, b - 3), G(w * .5, b - 1), G(w + 1, b + 6)], SHELL[0], .8, m)
    for k in range(-3, 4): z = G(k * 13.6 + (7 if k < 3 else 2), -25); f.orb(z[0], z[1], 2.4, 1.6, SHELL, .26)
    for k in range(-4, 5): z = G(k * 11.4 + 1, -16.4 + abs(k) * .2); f.orb(z[0], z[1], 6., 3.7, SHELL, .10)
    if p['glow'] > 0:
        for k in range(-3, 4): tm, _, tq, _ = tube([G(k * 14.5, -16), G(k * 13 + 1, -30), G(k * 9 + 1, -53)], (.9, .9, .9), 30); f.glow(np.where(tm & m, np.clip(p['glow'] * (.7 + .4 * np.sin(tq * 6 + k - p['t'] * 14)), 0, 1), 0), EYE)
    # the graves
    for k, (a, b, w, H_, an, kind) in enumerate(sorted(TOMBS, key=lambda z: z[1])):
        z = G(a, -b + 3); g = an + r; tc, ts = math.cos(g), math.sin(g); P = lambda i, l: (z[0] + i * tc - l * ts, z[1] + i * ts + l * tc)
        if kind == 2: f.slab([P(-1.5, 2), P(1.5, 2), P(1.5, -H_), P(-1.5, -H_)], STONE, .66, .3); f.slab([P(-4.4, -H_ * .72), P(4.4, -H_ * .72), P(4.4, -H_ * .72 + 2.6), P(-4.4, -H_ * .72 + 2.6)], STONE, .7, .3)
        else:
            tm = f.form([P(-w, 3) + (1,), P(-w, -H_ * .6), P(-w * .6, -H_ * .95), P(0, -H_ - 1), P(w * .6, -H_ * .95), P(w, -H_ * .6), P(w, 3) + (1,)], STONE, 3, .02, .18, k); f.stroke([P(0, -H_ * .8), P(0, -H_ * .28)], STONE[0], .7, tm); f.stroke([P(-2.6, -H_ * .62), P(2.6, -H_ * .62)], STONE[0], .7, tm)
        q0 = P(-w * .7, 3); f.orb(q0[0], q0[1], 3.6, 2., MOSS, .05); q0 = P(w * .8, 3.4); f.orb(q0[0], q0[1], 3., 1.8, MOSS, -.02)
    for k, (a, b) in enumerate(((-8, 51), (11, 52), (26, 40), (-25, 39))):
        z = G(a, -b); f.slab([(z[0] - 1.5, z[1] - 3.6), (z[0] + 1.5, z[1] - 3.6), (z[0] + 1.8, z[1] + 1.5), (z[0] - 1.8, z[1] + 1.5)], WAX, .8, .3); 
        if p['fire'] > 0: f.glow(tongue(z[0], z[1] - 4, 6.4 * p['fire'], 1.7 * min(1.4, p['fire']), -1. * p.get('wind', 0), p['t'] * 3 + k * .3) * 1.05)
    for a, b, z_ in ((-38, 24, 5), (40, 22, 5), (8, 36, 4)): f.orb(*G(a, -b), z_, 2.2, MOSS, .04)
    for x, y, z_ in p['debris']: f.orb(CX + x, min(GROUND, GROUND + y), z_, z_ * .85, STONE, .1)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i)
    return figure(t=t, y=0, sq=1 + .012 * b, r=.008 * l, neck=[(-36, -26), (-48, -30 - .5 * b), (-56 - .8 * l, -38 - 1. * l), (-66 - 1.4 * l2, -40 - 1.6 * l2)], hr=.05 * l3, jaw=.08 + .10 * max(0, l3), eye={4: .4, 5: .1, 6: .1, 7: .5}.get(i, 1.))
AT = steps(BASE, None, dict(x=3, neck=[(-36, -26), (-44, -32), (-44, -42), (-52, -46)], hr=-.12, l1=(4, 0), sq=.98), dict(x=6, neck=[(-36, -26), (-38, -36), (-32, -46), (-40, -52)], hr=-.25, jaw=.5, r=.03, wind=1), dict(x=7, neck=[(-36, -26), (-36, -38), (-28, -48), (-35, -55)], hr=-.3, jaw=.9, eye=1.2), dict(x=-8, neck=[(-36, -26), (-54, -30), (-72, -32), (-92, -28)], hr=.12, jaw=1.1, r=-.05, l1=(-8, 0), l2=(-6, 0), eye=1.3, wind=-3), dict(x=-9, neck=[(-36, -26), (-54, -28), (-72, -29), (-91, -24)], hr=.2, jaw=0., r=-.06), dict(x=-7, neck=[(-36, -26), (-52, -29), (-66, -33), (-82, -32)], hr=.1, jaw=.05, r=-.03, wind=1), dict(x=-4, neck=[(-36, -26), (-49, -31), (-59, -38), (-72, -38)], hr=.02, l1=(-4, 0), l2=(-3, 0), r=0., eye=1.), dict(x=-1, neck=[(-36, -26), (-47, -31), (-54, -39), (-64, -42)], hr=-.05, l1=(0, 0), l2=(0, 0), wind=0), None)
def attack(i):
    if i in (0, 9): return idle(0)
    f = figure(AT[i], t=i / 12)
    if i == 5: sparks(f, [(CX - 116 + math.cos(a) * 12, GROUND - 22 + math.sin(a) * 14, 1.2) for a in (1.7, 2.5, 3.2, 4., 4.7)], STEELARC)
    return f
#  it rears, and everything that lies on it comes down with it
HV = steps(BASE, None, dict(sq=.96, l1=(2, 0), neck=[(-36, -26), (-46, -26), (-54, -30), (-64, -30)], x=2), dict(x=6, r=.18, l1=(-2, -14), l2=(-2, -12), neck=[(-36, -36), (-44, -46), (-48, -58), (-58, -64)], hr=-.2, jaw=.4, wind=1), dict(x=10, r=.36, l1=(-4, -30), l2=(-4, -28), neck=[(-36, -50), (-40, -62), (-40, -76), (-50, -84)], hr=-.35, jaw=.8, eye=1.2), dict(x=11, r=.42, l1=(-8, -36), l2=(-6, -34), neck=[(-36, -54), (-38, -68), (-37, -82), (-46, -91)], hr=-.4), dict(x=-2, r=.10, l1=(-8, -8), l2=(-8, -8), neck=[(-36, -34), (-50, -44), (-60, -52), (-72, -54)], hr=0., wind=-3, jaw=.6), dict(x=-9, r=-.07, sq=.92, l1=(-10, 0), l2=(-10, 0), l3=(-4, 0), neck=[(-36, -20), (-52, -20), (-64, -22), (-78, -20)], hr=.16, jaw=1.1, eye=1.3), dict(sq=1.04, r=-.04, neck=[(-36, -22), (-51, -24), (-62, -28), (-75, -28)], jaw=.7), dict(x=-7, sq=.98, r=-.02, hr=.06, jaw=.4, wind=1), dict(x=-4, sq=1., r=0., l1=(-5, 0), l2=(-5, 0), l3=(0, 0), neck=[(-36, -26), (-49, -30), (-58, -36), (-70, -37)], jaw=.2, eye=1.), dict(x=-1, l1=(0, 0), l2=(0, 0), neck=[(-36, -26), (-48, -30), (-56, -38), (-66, -41)], jaw=.1, wind=0), None)
def heavy(i):
    if i in (0, 11): return idle(0)
    f = figure(HV[i], t=i / 12, debris=[(-40 - j * 13 - (i - 6) * 5, -8 - ((j * 13) % 26) - 14 * (i - 5) + 7 * (i - 6) ** 2, 2.6 - .4 * (j % 3)) for j in range(6)] if 6 <= i <= 9 else ())
    if 6 <= i <= 9:
        k = i - 6; dust(f, CX - 62, GROUND + 1, 14, (18, 32, 42, 48)[k], (1.2, 1.1, .75, .35)[k], 3, None, .6); x = CX - 40 - 30 * k
        if k < 3: f.glow(np.where((np.abs(np.hypot((X - CX + 30), (Y - GROUND) * 4) - 46 - 26 * k) < 3 - .6 * k) & (Y <= GROUND) & (X < CX - 20) & ~f.solid, .8 - .2 * k, 0), EYE)
    return f
CT = steps(BASE, None, dict(inn=.2, sq=.98, eye=.7), dict(inn=.55, sq=.95, eye=.4, y=-1), dict(inn=.9, sq=.93, y=-4), dict(inn=1., sq=.92, y=-6, glow=.5, fire=1.3), dict(glow=1., sq=.96, fire=1.9), dict(glow=1.25, sq=1., fire=2.2), dict(glow=1.1, sq=.97, fire=2.), dict(glow=.8, sq=.95, fire=1.6), dict(glow=.45, inn=.7, y=-3, sq=.96, fire=1.3, eye=.8), dict(glow=.15, inn=.3, y=0, sq=1., fire=1.1, eye=1.), None)
def cast(i): return idle(0) if i in (0, 11) else figure(CT[i], t=i / 12)
HT = steps(BASE, dict(x=4, r=.06, neck=[(-36, -26), (-44, -34), (-45, -46), (-52, -53)], hr=-.45, jaw=.9, eye=.2, l1=(-2, -5), sq=.97, wind=3, fire=.6), dict(x=9, r=.12, neck=[(-36, -28), (-40, -40), (-36, -53), (-41, -62)], hr=-.7, jaw=1.2, eye=.1, l1=(-4, -10), l2=(-2, -6), fire=.4), dict(x=8, r=.06, neck=[(-36, -27), (-43, -36), (-43, -48), (-51, -53)], hr=-.35, jaw=.6, eye=.4, l1=(-2, -3), l2=(0, 0)), dict(x=5, r=0., neck=[(-36, -26), (-47, -31), (-53, -40), (-62, -42)], hr=-.05, jaw=.3, eye=.8, l1=(0, 0), wind=-1, fire=.8), dict(x=3, r=-.01, neck=[(-36, -26), (-49, -29), (-58, -36), (-69, -37)], hr=.08, jaw=.15, eye=1., wind=0, fire=1.), dict(x=1, r=0., neck=[(-36, -26), (-48, -30), (-56, -38), (-67, -39)], hr=.02), None)
def hurt(i): return idle(0) if i == 6 else figure(HT[i], t=i / 12, debris=[(-34 - k * 9 - i * 3, -46 - (k * 11) % 20 + i * i * 3 - i * 4, 2.4 - .3 * k) for k in range(4)] if i < 5 else ())
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=8, r=.08, neck=[(-36, -28), (-42, -42), (-44, -58), (-54, -68)], hr=-.5, jaw=1.3, eye=1.4, fire=1.2, wind=0, l1=(-2, -6)), dict(r=.02, neck=[(-36, -26), (-48, -36), (-58, -46), (-70, -46)], hr=.0, jaw=.9, eye=1., l1=(-4, 0), l2=(-4, 0), sq=.97, fire=.8), dict(y=-4, r=-.02, neck=[(-36, -22), (-50, -28), (-62, -32), (-75, -28)], hr=.3, jaw=.7, eye=.7, l1=(-9, 0), l2=(-9, 0), l3=(5, 0), l4=(6, 0), fire=.5), dict(y=-9, neck=[(-36, -16), (-52, -18), (-64, -18), (-77, -10)], hr=.45, jaw=.5, eye=.45, l1=(-14, 4), l2=(-12, 4), l3=(9, 4), l4=(9, 4), fire=.3), dict(y=-13, r=0., neck=[(-36, -10), (-52, -10), (-65, -6), (-78, -1)], hr=.2, jaw=.3, eye=.25, l1=(-17, 6), l3=(12, 6), fire=.12), dict(y=-14, neck=[(-36, -9), (-52, -8), (-65, -3), (-79, 5)], hr=.05, eye=.12, fire=0.), dict(eye=.06, jaw=.2), dict(eye=.02))
def death(i):
    f = figure(DT[min(i, 9)], t=i / 12, wind=0); f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0)
    if i in (6, 7, 8): dust(f, CX, GROUND + 1, 14, (40, 50, 58)[i - 6], (1., .8, .4)[i - 6], 5, None, .25)
    if 5 <= i <= 11: f.smoke([(CX + a, GROUND - 46 - (i - 5) * 6 - k * 4, max(0, 3.4 - .4 * (i - 5)), .9) for k, a in enumerate((-2, 17, 31, -19))])
    return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 12), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[6])
