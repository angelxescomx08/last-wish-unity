"""Mamut Esquelético: it froze in the middle of a charge. It has only now got up again, and it means to finish."""
import kit; CANVAS = kit.BIG; kit.canvas(*CANVAS)
from kit import *
BONE = ramp('2c2636', '5c5260', '978a82', 'cdbf9f', 'f0e8cc', 'fffdf2'); IVORY = ramp('4a3a4a', '8f7a70', 'd6bf98', 'fbf0cc', 'ffffff'); FUR = ramp('170f1c', '30202e', '553a40', '7d5a52', 'a8806a'); SNOW = ramp('5a74a6', 'a4c4e0', 'e2f2fa', 'ffffff')
PALETTE = BONE + IVORY + FUR + SNOW
#  the four feet: where each stands (x, lift). head: x, y, turn. tr: the trunk, a row of small bones
BASE = dict(x=0, y=0, r=0., bob=0., f1=(-22, 0), f2=(-6, 0), f3=(30, 0), f4=(43, 0), head=(-46, -58, 0.), tr=[(-12, 8), (-18, 22), (-14, 36), (-22, 45)], jaw=.1, eye=1., core=.8, fur=0., t=0., gap=0., bits=())
def bone(f, a, b, w, lo, ends=1.45):
    m, _, _ = f.limb([a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), b], (w, w * .72, w), BONE, lo, n=22); L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; nx, ny = -(b[1] - a[1]) / L, (b[0] - a[0]) / L
    for e in (a, b):
        for sd in (-1, 1): f.orb(e[0] + nx * w * .6 * sd, e[1] + ny * w * .6 * sd, w * ends * .72, w * ends * .72, BONE, lo + .05)
def figure(q=None, **kw):
    p = {**BASE, **(q or {}), **kw}; f = Fig(); ox, oy = CX + 2 + p['x'], GROUND - p['y']; r = p['r']; c, s = math.cos(r), math.sin(r); bo = p['bob']; R = lambda a, b: (ox + a * c - (b + 40) * s, oy - 40 + a * s + (b + 40) * c + bo)
    def leg(hip, d, lo, hind):
        h = R(*hip); e = (ox + d[0], min(GROUND, oy + d[1])); k = ((h[0] + e[0]) / 2 + (7 if hind else -6), (h[1] + e[1]) / 2 - (1 if hind else 0)); bone(f, h, k, 4.2, lo); bone(f, k, (e[0], e[1] - 6), 3.8, lo); f.form([(e[0] - 9, e[1] + 1), (e[0] - 7, e[1] - 6), (e[0] + 5, e[1] - 7), (e[0] + 7, e[1] + 1)], BONE, 4, lo)
        for j in range(3): f.orb(e[0] - 6 + j * 4.6, e[1], 2.3, 2., IVORY, lo + .1)
    leg((-12, -46), p['f2'], -.20, False); leg((38, -44), p['f4'], -.20, True)
    # ribs of the far side, the cold inside, ribs of the near side
    def rib(k, lo, far):
        a = -20 + k * 8.4; L = (30, 36, 39, 38, 34, 28, 20)[k]; f.limb([R(a, -68 + abs(k - 2.4) * 1.0), R(a - 6 + (5 if far else 0), -68 + L * .42), R(a - 3 + (6 if far else 0), -68 + L * .8), R(a + 4 + (5 if far else 0), -68 + L)], (2.6, 2.9, 2.5, 1.2), BONE, lo, n=30)
    for k in range(7): rib(k, -.26, True)
    z = R(2, -49); g = p['core']; d = np.hypot((X - z[0]) / 1.5, Y - z[1]); f.glow(np.where(d < 14, g * (1.12 - d / 13) * (.72 + .5 * noise(X * .16 + p['t'] * 3, Y * .16 - p['t'] * 5, 7)), 0), FROST)
    for k in range(5): a = k * tau / 5 + .6; f.part(poly([(z[0] + math.cos(a + .5) * 3, z[1] + math.sin(a + .5) * 3), (z[0] + math.cos(a) * 11, z[1] + math.sin(a) * 8), (z[0] + math.cos(a - .5) * 3, z[1] + math.sin(a - .5) * 3)]), SNOW, np.full((H, W), .5 + .1 * k), 0)
    # the tail, the spine and its spikes
    f.limb([R(44, -58), R(54, -52), R(58, -40 + p['fur'] * 2), R(55, -30 + p['fur'] * 3)], (2.8, 2.2, 1.8, .8), BONE, -.05, lambda q, d: .16 * (np.sin(q * 44) > .2), n=24)
    S = [R(-36, -62), R(-22, -73), R(0, -76), R(24, -70), R(45, -57)]
    for k in range(12): a = curve(S, k / 11.5); h = (6, 9, 12, 14, 15, 14, 12, 10, 8, 7, 6, 4)[k]; f.form([(a[0] - 2.6, a[1]), (a[0] + 2.4, a[1] - h, 1), (a[0] + 3.4, a[1])], BONE, 2, -.04)
    f.limb(S, (4.4, 5., 5., 4.6, 4.), BONE, .02, lambda q, d: .20 * (np.sin(q * 64) > .1) - .08, n=70)
    for k in range(7): rib(k, .03, False)
    f.form([R(32, -62), R(42, -64), R(50, -54), R(48, -42), R(40, -38), R(33, -46)], BONE, 6, .02, .15); z = R(41, -51); f.flat(((X - z[0]) / 3.4) ** 2 + ((Y - z[1]) / 4.4) ** 2 < 1, BONE[0])
    f.form([R(-22, -66), R(-12, -68), R(-6, -52), R(-10, -38), R(-18, -44)], BONE, 5, .04, .15)
    leg((-16, -42), p['f1'], .04, False); leg((42, -44), p['f3'], .02, True)
    # what is left of the coat, with snow on it
    fu = p['fur']; P = [R(-30, -70), R(-20, -84), R(-2, -91), R(16, -86), R(28, -74)]; n = 13; low = [curve([R(-34, -58), R(-20, -60), R(0, -62), R(18, -62), R(32, -66)], j / (n - 1)) for j in range(n)]; tips = []
    for j, (a, b) in enumerate(low): tips += [(a, b), (a + 2.4 + fu * 2.4, b + (9 if j % 2 else 15) + 3 * math.sin(j * 1.7))]
    m = poly([tuple(curve(P, j / 14)) for j in range(15)] + [(a, b) for a, b in tips[::-1]]); f.part(m, FUR, relief(m, 8) - .02 + .16 * np.sin((X - fu * (Y - oy + 60) * .1) * 1.1 + 2 * noise(X * .1, Y * .05, 3))); f.form([R(-22, -82), R(-3, -91.5), R(16, -86.4), R(24, -78), R(12, -80), R(-2, -84), R(-14, -79)], SNOW, 3, .15)
    # head
    hx_, hy_ = R(*p['head'][:2]); h = p['head'][2] + r * .5; hc, hs = math.cos(h), math.sin(h); Q = lambda a, b: (hx_ + a * hc - b * hs, hy_ + a * hs + b * hc); j = p['jaw']
    f.limb([R(-34, -62), ((R(-34, -62)[0] + hx_) / 2 + 3, (R(-34, -62)[1] + hy_) / 2 - 1), Q(8, 0)], (5, 4.6, 5), BONE, -.08, lambda q, d: .2 * (np.sin(q * 26) > 0) - .08, n=20)
    tusk = lambda a, b, lo, z: f.limb([Q(a, b), Q(a - 10, b + 14 + z), Q(a - 28, b + 20 + z), Q(a - 46, b + 12 + z), Q(a - 54, b - 4 + z)], (4.8, 4.8, 4., 2.9, .7), IVORY, lo, lambda q, d: .05 * np.sin(q * 60), n=60)
    tusk(-4, 8, -.18, -4)
    f.form([Q(8, 6), Q(-2, 10 + j * 4), Q(-10, 14 + j * 9), Q(-6, 19 + j * 10), Q(4, 17 + j * 6), Q(12, 11)], BONE, 4, -.10)
    T = [Q(-13, 6)] + [Q(-8 + a, b) for a, b in p['tr']]; f.limb(T, (4.6, 4., 3.4, 2.8, 1.6), BONE, .0, lambda q, d: .24 * (np.sin(q * 62) > .1) - .10, n=56)
    m = f.form([Q(14, -6), Q(9, -18), Q(-3, -24), Q(-13, -19), Q(-17, -7), Q(-17, 5), Q(-12, 14), Q(-4, 14), Q(4, 9), Q(13, 7)], BONE, 11, .05, .14, 4); f.stroke([Q(-4, -23), Q(-1, -14), Q(3, -9)], BONE[1], .6, m); z = Q(-14, 1); f.flat(((X - z[0]) / 3.2) ** 2 + ((Y - z[1]) / 5) ** 2 < 1, BONE[0])
    f.eye(*Q(-5, -3), 5., 5., FROST, p['eye'], .28, (14, 10, 26), look=(-.8, .5), cut=m); f.form([Q(-13, -9), Q(-5, -11.6), Q(3, -5), Q(-4, -7.4)], BONE, 2, .16)
    f.form([Q(8, -8), Q(18, -16), Q(25, -8), Q(24, 6), Q(17, 10), Q(11, 3)], FUR, 4, .04, .2, 2); f.form([Q(-9, -22), Q(-2, -31) , Q(7, -27), Q(12, -17), Q(3, -21)], FUR, 3, .1, .2, 6); f.form([Q(-7, -25), Q(-1, -30.6), Q(6, -27), Q(0, -25.6)], SNOW, 2, .15)
    tusk(-10, 9, .05, 0); f.limb([Q(-10, 8), Q(-12.4, 13)], (6., 5.6), BONE, .06, n=10)
    for x, y, z in p['bits']: f.orb(CX + x, min(GROUND, GROUND + y), z, z * .85, SNOW, .0)
    f.p = p; f.Q = Q; return f
def idle(i):
    t, b, l, l2, l3 = sway(i)
    return figure(t=t, bob=-.8 * b, head=(-46 - .6 * l, -58 - .8 * l, .03 * l2), tr=[(-12, 8), (-18 - .8 * l, 22), (-14 - 2 * l2, 36), (-22 - 4 * l3, 45 - 1.5 * l3)], fur=.7 * l2, core=.78 + .14 * math.sin(tau * t * 2), jaw=.1 + .08 * l3, eye={15: .5, 16: .1, 17: .5}.get(i, 1.))
AT = steps(BASE, None, dict(x=3, head=(-42, -55, .14), tr=[(-12, 8), (-14, 22), (-6, 32), (2, 38)], bob=1), dict(x=7, r=.03, head=(-38, -44, .34), bob=3, tr=[(-12, 8), (-12, 20), (-2, 28), (8, 30)], jaw=.3, f1=(-26, 0)), dict(x=8, head=(-37, -39, .42), bob=4, eye=1.2), dict(x=-14, r=.07, head=(-54, -76, -.52), bob=-3, tr=[(-12, 6), (-24, 14), (-36, 10), (-44, -4)], jaw=1., eye=1.3, f1=(-34, -6), f2=(-14, 0), fur=-2, core=1.1), dict(x=-16, r=.08, head=(-53, -80, -.64), tr=[(-12, 6), (-26, 8), (-36, -4), (-38, -18)], fur=-1), dict(x=-13, r=.04, head=(-51, -70, -.34), bob=-1, tr=[(-12, 8), (-24, 18), (-30, 28), (-42, 28)], jaw=.6, f1=(-30, 0), fur=1), dict(x=-7, r=0., head=(-48, -61, -.08), bob=1, tr=[(-12, 8), (-20, 22), (-20, 36), (-30, 42)], jaw=.2, fur=1.5, eye=1., core=.9), dict(x=-3, head=(-46, -57, .04), bob=0, tr=[(-12, 8), (-17, 22), (-10, 36), (-15, 46)], f1=(-22, 0), f2=(-6, 0), fur=.4, jaw=.1), None)
def attack(i):
    if i in (0, 9): return idle(0)
    f = figure(AT[i], t=i / 12)
    if i in (4, 5): sweep(f, CX - 66, GROUND - 66, 52, (1.9, 2.8)[i - 4], (3.7, 4.3)[i - 4], 11, (1., .6)[i - 4], FROST)
    return f
#  the charge it never finished
HV = steps(BASE, None, dict(x=6, bob=2, head=(-42, -48, .22), f1=(-18, 0), f3=(24, 0)), dict(x=14, bob=4, r=-.03, head=(-38, -40, .36), f1=(-28, -10), tr=[(-12, 8), (-10, 20), (2, 26), (12, 24)], eye=1.3, jaw=.4, core=1.1), dict(x=17, f1=(-14, 0), bob=5), dict(x=6, y=6, bob=-2, r=.05, head=(-46, -48, .2), f1=(-40, -14), f2=(-26, -8), f3=(20, 0), f4=(32, -2), fur=3, core=1.3), dict(x=-22, y=9, r=-.02, head=(-52, -46, .24), f1=(-44, -2), f2=(-30, -10), f3=(44, -16), f4=(56, -8), fur=5, jaw=.8), dict(x=-50, y=2, r=-.08, bob=3, head=(-54, -42, .30), f1=(-30, 0), f2=(-14, 0), f3=(26, -10), f4=(38, -4), fur=6, jaw=1.1, tr=[(-12, 6), (-24, 12), (-34, 6), (-40, -8)]), dict(x=-54, y=0, r=-.05, head=(-52, -44, .2), f3=(24, 0), f4=(36, 0), fur=1, bob=5), dict(x=-44, r=0., head=(-47, -53, .1), bob=2, f1=(-24, 0), f2=(-8, 0), f3=(28, 0), f4=(41, 0), fur=-2, jaw=.4, tr=[(-12, 8), (-14, 22), (-6, 34), (2, 40)], core=1.), dict(x=-26, head=(-46, -58, -.04), bob=0, f1=(-20, -5), f4=(46, -4), fur=-1, jaw=.2, tr=BASE['tr']), dict(x=-9, f1=(-24, 0), f2=(-3, -4), f3=(33, -4), f4=(43, 0), fur=0, jaw=.1, eye=1., head=BASE['head'], core=.85), None)
def heavy(i):
    if i in (0, 11): return idle(0)
    f = figure(HV[i], t=i / 12, bits=[(-108 - (k * 9) % 26, -20 - (k * 17) % 50 - 9 * (i - 6) + 7 * (i - 6) ** 2, 2.8 - .4 * (k % 3)) for k in range(7)] if 6 <= i <= 8 else ())
    if 3 <= i <= 8: dust(f, CX + 44 + p_(i), GROUND + 1, 9, (10, 18, 24, 26, 26, 24)[i - 3], (.8, 1.1, 1.1, .9, .6, .3)[i - 3], i, SNOW, .6)
    if i in (6, 7): dust(f, CX - 116, GROUND - 2, 10, (18, 28)[i - 6], (1.1, .6)[i - 6], 2, SNOW, 1.6); sweep(f, CX - 80, GROUND - 40, 44, 1.2, 3.6, 10, (1., .5)[i - 6], FROST)
    return f
def p_(i): return (10, 4, -16, -36, -36, -30)[i - 3]
CT = steps(BASE, None, dict(bob=1, head=(-44, -55, .1), jaw=.2, eye=.6), dict(bob=2, r=.02, head=(-43, -56, .04), tr=[(-12, 6), (-20, 16), (-18, 28), (-8, 32)]), dict(bob=0, r=.05, head=(-46, -68, -.22), tr=[(-14, 0), (-24, -4), (-28, -18), (-18, -26)], jaw=.7, eye=1.1, core=1.), dict(r=.08, head=(-46, -76, -.42), tr=[(-15, -2), (-24, -12), (-22, -30), (-32, -42)], jaw=1.2, core=1.3, f1=(-30, -12), eye=1.4, fur=-2), dict(r=.10, head=(-46, -79, -.5), tr=[(-15, -3), (-23, -16), (-18, -34), (-28, -48)], f1=(-32, -20), core=1.5), dict(r=.02, bob=3, head=(-48, -70, -.36), f1=(-28, 0), core=1.6, fur=2, tr=[(-15, -2), (-25, -12), (-24, -30), (-36, -40)]), dict(r=.04, bob=0, head=(-47, -74, -.42), core=1.5), dict(head=(-47, -70, -.3), jaw=.9, core=1.25, fur=-1, tr=[(-14, 0), (-25, -6), (-30, -20), (-42, -22)]), dict(r=.01, head=(-47, -63, -.12), jaw=.4, core=1.05, tr=[(-12, 6), (-22, 14), (-28, 24), (-40, 24)], fur=1), dict(r=0., head=(-46, -59, -.02), jaw=.2, core=.9, tr=[(-12, 8), (-19, 22), (-17, 36), (-26, 43)], eye=1., fur=0), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(CT[i], t=i / 12)
    if 6 <= i <= 9: k = i - 6; dust(f, CX - 28, GROUND + 1, 10, (14, 24, 30, 34)[k], (1.1, .9, .6, .3)[k], 3, SNOW, .4); f.glow(np.where((np.abs(np.hypot(X - CX + 26, (Y - GROUND) * 3.6) - 24 - 22 * k) < 2.4) & (Y <= GROUND + 2) & ~f.solid, .95 - .2 * k, 0), FROST)
    return f
HT = steps(BASE, dict(x=5, r=.05, head=(-38, -62, -.34), jaw=.8, eye=.25, tr=[(-12, 8), (-24, 16), (-34, 12), (-40, 0)], fur=-3, f1=(-20, -5), core=1.2), dict(x=11, r=.09, head=(-32, -66, -.56), jaw=1.1, eye=.1, tr=[(-12, 8), (-25, 12), (-34, 0), (-32, -14)], fur=-5, f1=(-18, -11)), dict(x=9, r=.05, head=(-38, -62, -.3), jaw=.6, eye=.5, tr=[(-12, 8), (-23, 18), (-30, 24), (-40, 20)], fur=1, f1=(-20, -4), core=1.), dict(x=6, r=0., head=(-45, -57, .04), jaw=.3, eye=.8, tr=[(-12, 8), (-15, 22), (-6, 32), (-6, 42)], fur=3, f1=(-22, 0), bob=2), dict(x=3, head=(-47, -57, .06), jaw=.15, eye=1., tr=[(-12, 8), (-16, 22), (-9, 35), (-13, 46)], fur=1, bob=1, core=.85), dict(x=1, head=(-46, -58, .01), bob=0, fur=0, tr=[(-12, 8), (-18, 22), (-13, 36), (-20, 45)]), None)
def hurt(i): return idle(0) if i == 6 else figure(HT[i], t=i / 12, bits=[(-40 + k * 15 + i * (k - 2) * 2, -84 + (k * 11) % 24 + i * i * 5 - i * 6, 2.4) for k in range(6)] if i < 5 else ())
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=9, r=.10, head=(-42, -76, -.5), jaw=1.3, eye=1.4, core=1.6, tr=[(-14, 0), (-24, -10), (-24, -28), (-34, -38)], f1=(-26, -14), fur=-2), dict(r=.0, head=(-47, -56, .05), jaw=.8, eye=1., core=1.2, f1=(-28, 0), tr=[(-12, 8), (-20, 20), (-22, 34), (-34, 38)], bob=4), dict(r=-.06, bob=13, head=(-50, -44, .2), jaw=.6, eye=.8, core=.9, f1=(-36, 0), f2=(-20, 0), f3=(38, 0), f4=(52, 0), tr=[(-12, 8), (-22, 14), (-32, 18), (-44, 16)]), dict(r=-.10, bob=24, head=(-52, -34, .3), eye=.5, core=.6, f1=(-46, 0), f2=(-30, 0), f3=(46, 0), f4=(60, 0), tr=[(-12, 4), (-24, 6), (-36, 6), (-48, 6)]), dict(r=-.08, bob=33, head=(-52, -28, .28), eye=.35, core=.4, jaw=.3, f1=(-52, 0), f3=(52, 0)), dict(r=-.06, bob=37, head=(-53, -25, .24), eye=.2, core=.25, tr=[(-12, 2), (-24, 2), (-37, 3), (-50, 3)]), dict(bob=38, eye=.12, core=.15), dict(eye=.05, core=.08))
def death(i):
    f = figure(DT[min(i, 9)], t=i / 12, bits=[(-50 + k * 17, -60 + (k * 11) % 24 + (i - 4) ** 2 * 4, 2.4) for k in range(7)] if 3 <= i <= 8 else ()); f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0)
    if i in (5, 6, 7, 8): dust(f, CX, GROUND + 1, 15, (44, 58, 66, 72)[i - 5], (.9, 1., .7, .3)[i - 5], 5, SNOW, .25)
    return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 12), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[4], heavy=[6])
