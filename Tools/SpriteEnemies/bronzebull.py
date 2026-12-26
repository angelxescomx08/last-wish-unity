"""El Toro de Bronce: hollow, and not empty. Every blow rings, and every time it rings it is a little hotter."""
import kit; CANVAS = (304, 164, 190, 146); kit.canvas(*CANVAS)
from kit import *
BRONZE = ramp('24101a', '52241f', '8f4a26', 'c97f35', 'f0b95a', 'ffeeb0'); PATINA = ramp('0f2a2c', '1f5650', '48917a', '96cfa8'); IRON = ramp('14121e', '302e40', '585a70', '9296a8'); HORN = ramp('3a2f30', '7d6a58', 'cdb98e', 'fff2c8', 'ffffff'); STEAM = ramp('7a7a9a', 'b8bccc', 'e8ecf2', 'ffffff')
PALETTE = BRONZE + PATINA + IRON + HORN
#  heat: what it has inside, 0 cold .. 2 white. feet as in the mammoth. head: x, y, turn
BASE = dict(x=0, y=0, r=0., bob=0., f1=(-27, 0), f2=(-12, 0), f3=(32, 0), f4=(46, 0), head=(-46, -66, 0.), jaw=.1, eye=1., heat=.7, tail=0., steam=0., t=0., bits=(), breath=0.)
def figure(q=None, **kw):
    p = {**BASE, **(q or {}), **kw}; f = Fig(); ox, oy = CX + p['x'], GROUND - p['y']; r = p['r']; c, s = math.cos(r), math.sin(r); R = lambda a, b: (ox + a * c - (b + 44) * s, oy - 44 + a * s + (b + 44) * c + p['bob']); g = p['heat']; t = p['t']
    def leg(hip, d, lo, hind):
        h = R(*hip); e = (ox + d[0], min(GROUND, oy + d[1])); k = ((h[0] + e[0]) / 2 + (7 if hind else -5), (h[1] + e[1]) / 2); f.limb([h, k], (13 if hind else 11, 7.4), BRONZE, lo, n=20); f.orb(*k, 6.4, 6., PATINA, lo + .05); f.limb([k, (e[0], e[1] - 8)], (6.2, 5.4), BRONZE, lo, n=16); f.limb([(e[0], e[1] - 12), (e[0], e[1] - 8)], (6.8, 6.8), BRONZE, lo + .1, n=6); f.form([(e[0] - 9, e[1] + 1, 1), (e[0] - 6, e[1] - 8), (e[0] + 6, e[1] - 8), (e[0] + 8, e[1] + 1, 1)], IRON, 4, lo + .1); f.stroke([(e[0] - 2, e[1] + 1), (e[0] - 1, e[1] - 6)], IRON[0], .8)
    leg((-8, -48), p['f2'], -.20, False); leg((40, -48), p['f4'], -.20, True)
    T = [R(54, -66), R(66, -62), R(70, -44 + 3 * p['tail']), R(66 + 5 * p['tail'], -28)]; f.limb(T, (3, 2.4, 2.2, 2.), BRONZE, -.05, lambda q, d: .18 * (np.sin(q * 40) > .2), n=36); f.glow(tongue(T[-1][0], T[-1][1] + 5, 15, 5, 5 + 4 * p['tail'], t * 3) * min(1.2, .5 + g * .5), FIRE)
    # the barrel of the body, riveted plates over the furnace
    m = f.form([R(-32, -58), R(-28, -74), R(-14, -84), R(6, -80), R(28, -78), R(50, -74), R(58, -58), R(53, -40), R(34, -33), R(6, -30), R(-18, -32), R(-31, -42)], BRONZE, 19, .02, .10, 2)
    for a, b in ((-10, .5), (12, 0.), (33, -.3)): L = [R(a, -84), R(a + 4, -58), R(a + 1, -30)]; f.stroke(L, BRONZE[0], .9, m); tm, _, _, _ = tube(L, (1.4, 1.4, 1.4), 30); f.glow(np.where(tm & m, max(0, g - .5) * .95 * (.7 + .4 * np.sin(Y * .4 + t * 20)), 0), FIRE)
    for a in (-10, 12, 33):
        for k in range(5): f.orb(*R(a - 4 + 3 * math.sin(math.pi * k / 4) , -76 + k * 10), 1.3, 1.3, BRONZE, .28); f.orb(*R(a + 7 + 3 * math.sin(math.pi * k / 4), -75 + k * 10), 1.3, 1.3, BRONZE, .28)
    d = ring([R(-4, -66) + (1,), R(7, -66) + (1,), R(9, -48) + (1,), R(-2, -48) + (1,)]); d2 = ring([R(18, -65) + (1,), R(28, -64) + (1,), R(30, -48) + (1,), R(20, -48) + (1,)])
    for z in (d, d2): z = z & m; f.part(z, IRON, .1); f.glow(np.where(z & (np.abs((X * c + Y * s) % 4 - 2) > .8), np.clip(g * (.55 + .5 * noise(X * .2, Y * .2 - t * 8, 5)), 0, 1.2), 0), FIRE)
    for a, b, w in ((-22, -44, 6), (44, -44, 7), (22, -76, 6), (2, -36, 5)): f.ink((((X - R(a, b)[0]) / w) ** 2 + ((Y - R(a, b)[1]) / w / .6) ** 2 + .6 * (noise(X * .3, Y * .3, 4) - .5) < 1) & m, PATINA, relief(m, 14) + .05)
    f.form([R(-33, -66), R(-26, -82), R(-12, -92), R(2, -90), R(8, -80), R(-6, -78), R(-20, -66)], BRONZE, 8, .09, .1, 5)
    for k in range(3): z = R(-16 + k * 8, -90 + k * 1.6); f.limb([z, (z[0] + 2, z[1] - 7)], (2.6, 2.), IRON, .05, n=8); f.glow(np.where((np.hypot(X - z[0] - 2, Y - z[1] + 8) < 2.2), g * .9, 0), FIRE)
    if p['steam'] > 0:
        for k in range(3): z = R(-14 + k * 8, -98 + k * 1.6); f.smoke([(z[0] + j * 3 + 2 * math.sin(j + k + t * 9), z[1] - j * 7 * p['steam'], (2.4 + j * 1.5) * min(1.3, p['steam']), 1.2) for j in range(4)], STEAM, seed=k + 2)
    leg((-18, -44), p['f1'], .04, False); leg((44, -48), p['f3'], .02, True)
    # neck, collar, head
    hx_, hy_ = R(*p['head'][:2]); h = p['head'][2] + r * .5; hc, hs = math.cos(h), math.sin(h); Q = lambda a, b: (hx_ + a * hc - b * hs, hy_ + a * hs + b * hc); j = p['jaw']
    f.limb([R(-18, -64), ((R(-22, -66)[0] + hx_) / 2, (R(-22, -66)[1] + hy_) / 2 + 1), Q(6, 1)], (17, 15, 12), BRONZE, .0, lambda q, d: .16 * (np.sin(q * 26) > .3) - .06, n=30)
    def horn(sd, lo): f.limb([Q(2 + sd * 6, -12), Q(-2 + sd * 17, -18), Q(-14 + sd * 20, -30), Q(-27 + sd * 14, -36)], (5.6, 5., 3.4, .7), HORN, lo, lambda q, d: .07 * np.sin(q * 40), n=44); f.limb([Q(2 + sd * 6, -12), Q(1 + sd * 9, -14)], (6.6, 6.2), BRONZE, lo + .05, n=8)
    horn(1, -.14); f.form([Q(10, -8), Q(22, -14), Q(26, -6), Q(13, -1)], BRONZE, 3, -.05)
    f.form([Q(6, 7), Q(-8, 10 + j * 5), Q(-21, 13 + j * 10), Q(-19, 18 + j * 11), Q(-6, 18 + j * 6), Q(8, 14)], BRONZE, 5, -.1); f.flat(ring([Q(4, 6), Q(-8, 7), Q(-21, 9), Q(-20, 13 + j * 9), Q(-7, 13 + j * 5)]), IRON[0]); f.glow(np.where(ring([Q(2, 7), Q(-8, 8), Q(-20, 10), Q(-19, 12 + j * 9), Q(-7, 12 + j * 5)]), g * (.4 + j * .7) * (.7 + .5 * noise(X * .25, Y * .25 - t * 8, 5)), 0), FIRE)
    m = f.form([Q(12, -8), Q(4, -16), Q(-6, -15), Q(-13, -6), Q(-22, 0), Q(-25, 7), Q(-20, 11), Q(-8, 9), Q(6, 10), Q(13, 3)], BRONZE, 10, .06, .10, 6); f.form([Q(-1, -15), Q(-9, -11), Q(-15, -2), Q(-11, 1), Q(-5, -6), Q(3, -10)], PATINA, 3, .08); f.eye(*Q(-3.6, -3.4), 3.8, 3.4, FIRE, p['eye'], .34, IRON[0], cut=m)
    z = Q(-20.6, 4.6); f.flat(np.hypot((X - z[0]) / 2.4, (Y - z[1]) / 1.7) < 1, IRON[0]); f.glow(np.where(np.hypot((X - z[0]) / 2, (Y - z[1]) / 1.3) < 1, g * .9, 0), FIRE); dd = np.hypot(X - z[0] + 1, Y - z[1] - 5); f.part((dd < 5) & (dd > 3), IRON, .85 - (Y - z[1]) * .04)
    horn(-1, .08)
    if p['breath'] > 0: f.smoke([(z[0] - 4 - k * 6 * p['breath'], z[1] + 2 + k * 2, (2 + k) * (1.3 - p['breath'] * .7), 1.2) for k in range(4)], STEAM, seed=4)
    for x, y, k in p['bits']: sparks(f, [(CX + x, min(GROUND - 1, GROUND + y), k)], FIRE)
    f.p = p; f.Q = Q; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); q = (t * 2) % 1
    return figure(t=t, bob=-.9 * b, head=(-46 - .7 * l, -66 - 1.1 * l, .035 * l2), heat=.68 + .16 * math.sin(tau * t * 2), tail=l3, breath=q if q < .75 else 0, jaw=.08 + .06 * l3, eye={19: .5, 20: .1, 21: .5}.get(i, 1.))
AT = steps(BASE, None, dict(x=4, head=(-42, -60, .18), bob=1, heat=.9), dict(x=9, r=.03, head=(-38, -48, .44), bob=3, f1=(-30, 0), jaw=.2, heat=1., tail=1.5), dict(x=11, head=(-37, -43, .54), bob=4, eye=1.3), dict(x=-16, r=.05, head=(-58, -78, -.50), bob=-2, f1=(-42, -7), f2=(-20, 0), jaw=.8, heat=1.3, eye=1.4, tail=-2), dict(x=-18, r=.06, head=(-57, -83, -.62), heat=1.2), dict(x=-14, r=.03, head=(-53, -74, -.32), bob=0, f1=(-36, 0), jaw=.4, heat=1., tail=1), dict(x=-8, r=0., head=(-48, -67, -.06), bob=1, jaw=.15, eye=1., heat=.85), dict(x=-3, head=(-46, -64, .05), f1=(-27, 0), f2=(-12, 0), bob=0, tail=0., heat=.75), None)
def attack(i):
    if i in (0, 9): return idle(0)
    f = figure(AT[i], t=i / 12)
    if i in (4, 5): sweep(f, CX - 62, GROUND - 74, 50, (1.9, 2.9)[i - 4], (3.7, 4.3)[i - 4], 11, (1., .6)[i - 4], FIRE)
    return f
#  it opens its mouth, and there is the furnace
HV = steps(BASE, None, dict(head=(-43, -70, -.08), heat=1., steam=.4, bob=1), dict(x=5, r=.03, head=(-39, -76, -.24), heat=1.3, steam=.9, bob=-1), dict(x=8, r=.05, head=(-36, -79, -.32), heat=1.6, steam=1.2, jaw=0., eye=1.3), dict(x=9, heat=1.8, steam=1.4), dict(x=-4, r=-.02, head=(-50, -60, .04), jaw=1.3, heat=2., steam=.6, f1=(-34, 0), tail=-2), dict(x=-6, r=-.03, head=(-52, -57, .08), heat=1.9), dict(jaw=1.4, heat=1.8), dict(jaw=1.2, heat=1.5, steam=.3), dict(x=-3, r=0., head=(-48, -63, .02), jaw=.6, heat=1.1, steam=.6, tail=0), dict(x=-1, head=(-46, -65, 0.), jaw=.2, heat=.85, f1=(-27, 0), steam=.2, eye=1.), None)
def heavy(i):
    if i in (0, 11): return idle(0)
    f = figure(HV[i], t=i / 12)
    if 5 <= i <= 9: k = i - 5; z = f.Q(-20, 13); f.glow(jet(z[0], z[1], math.pi - .10, (76, 100, 104, 96, 74)[k], (18, 25, 27, 24, 16)[k], i / 12, (0, 0, .04, .28, .58)[k], (1.2, 1.2, 1.15, 1., .6)[k], .2), FIRE)
    return f
CT = steps(BASE, None, dict(bob=1, f1=(-24, -6), head=(-44, -62, .10), heat=.8), dict(f1=(-30, -14), head=(-44, -68, -.06), r=.03, heat=1.), dict(f1=(-34, 0), head=(-46, -58, .20), r=-.01, bob=2, heat=1.2, steam=.6), dict(f1=(-26, -16), head=(-45, -70, -.12), r=.04, bob=0, heat=1.4, steam=1.), dict(f1=(-34, 0), head=(-46, -57, .22), r=-.01, bob=2, heat=1.7, steam=1.5, jaw=.5, eye=1.3), dict(head=(-46, -72, -.24), jaw=.9, bob=-1, heat=1.9, steam=1.8), dict(head=(-46, -74, -.28), heat=1.8, steam=1.7), dict(head=(-46, -72, -.2), jaw=.6, heat=1.5, steam=1.4, bob=0), dict(head=(-46, -69, -.08), jaw=.3, heat=1.2, steam=.9, f1=(-30, 0)), dict(head=(-46, -66, 0.), jaw=.1, heat=.9, steam=.4, eye=1., f1=(-27, 0)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(CT[i], t=i / 12, bits=[(-34 + (k * 9) % 20 - 10, -3 - (k * 7) % 12, 1.2) for k in range(6)] if i in (3, 5) else ())
    if i in (3, 4, 5, 6): dust(f, CX - 34, GROUND + 1, 6, (10, 15, 14, 20)[i - 3], (1., .5, 1., .5)[i - 3], i)
    return f
HT = steps(BASE, dict(x=5, r=.05, head=(-38, -72, -.30), jaw=.8, eye=.25, heat=1.4, f1=(-24, -6), tail=2, steam=.8), dict(x=11, r=.09, head=(-31, -76, -.52), jaw=1.1, eye=.12, heat=1.6, f1=(-22, -13), tail=-2, steam=1.1), dict(x=9, r=.05, head=(-38, -71, -.26), jaw=.6, eye=.5, heat=1.3, f1=(-24, -4), steam=.7, tail=1), dict(x=6, r=0., head=(-46, -64, .04), jaw=.3, eye=.8, heat=1.1, f1=(-27, 0), bob=2, steam=.4), dict(x=3, head=(-47, -64, .05), jaw=.15, eye=1., heat=.9, bob=1, steam=.15, tail=0), dict(x=1, head=(-46, -66, .01), bob=0, heat=.75, steam=0.), None)
def hurt(i): return idle(0) if i == 6 else figure(HT[i], t=i / 12, bits=[(-46 + k * 14 + i * (k - 3) * 3, -84 + (k * 11) % 30 + i * i * 5 - i * 7, 1.3) for k in range(7)] if i < 5 else ())
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=9, r=.07, head=(-40, -84, -.5), jaw=1.3, eye=1.5, heat=1.9, steam=1.4, f1=(-28, -14)), dict(r=0., head=(-46, -64, .1), jaw=.9, heat=2.1, steam=1.8, f1=(-31, 0), eye=1.2, bob=3), dict(r=-.05, bob=10, head=(-49, -56, .22), jaw=.7, heat=1.8, eye=.9, steam=1.5, f1=(-40, 0), f2=(-24, 0), f3=(42, 0), f4=(56, 0)), dict(r=-.08, bob=21, head=(-52, -48, .34), jaw=.5, heat=1.3, eye=.6, steam=1.1, f1=(-48, 0), f2=(-32, 0), f3=(50, 0), f4=(62, 0)), dict(r=-.06, bob=29, head=(-53, -42, .36), heat=.9, eye=.4, steam=.8), dict(bob=32, head=(-54, -39, .34), heat=.55, eye=.25, steam=.5), dict(bob=33, heat=.3, eye=.12, steam=.25), dict(heat=.12, eye=.05, steam=0.))
def death(i):
    f = figure(DT[min(i, 9)], t=i / 12); f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0)
    if i in (5, 6, 7, 8): dust(f, CX, GROUND + 1, 14, (46, 58, 66, 72)[i - 5], (.9, 1., .7, .3)[i - 5], 5, None, .25)
    return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 12), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[4], heavy=[5])
