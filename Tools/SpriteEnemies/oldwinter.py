"""El Viejo Invierno: he only wanted the world to be quiet. He is nearly there."""
import kit; CANVAS = (304, 164, 188, 146); kit.canvas(*CANVAS)
from kit import *
SKIN = ramp('1a2348', '34508a', '5f8cc0', '96c4e4', 'd2eef8'); BEARD = ramp('3a4a80', '7a98c8', 'b8d6ec', 'e8f6fc', 'ffffff'); ICE = ramp('1c4a80', '3f86c2', '86cdee', 'd8f8ff', 'ffffff'); ROBE = ramp('10102a', '1f2452', '35407e', '5868ac', '8c9cd4'); GOLD = ramp('4a3a5a', '8f80a0', 'd0c4d8', 'ffffff'); SNOW = ramp('5a74a6', 'a4c4e0', 'e2f2fa', 'ffffff')
PALETTE = SKIN + BEARD + ICE + ROBE + GOLD + SNOW
#  hands: x, y, turn, how closed. beard: how far the wind pushes it
BASE = dict(x=0, y=0, r=0., head=(-6, -72, 0.), hf=(-52, -34, -.2, .35), hb=(52, -38, .3, .35), beard=0., mouth=.12, eye=1., puff=0., drift=1., t=0., crown=0., flakes=(), chest=0.)
def hand(f, x, y, a, k, lo, sd):                               # a hand as big as the hero
    c, s = math.cos(a), math.sin(a); Q = lambda u, v: (x + u * c * sd - v * s, y + u * s * sd + v * c)
    f.limb([Q(-3, 6), Q(-7, 10 + 4 * k), Q(-13, 12 + 3 * k)], (4., 3.6, 2.6), SKIN, lo - .04, n=16)
    for j in range(4):
        u = -8 + j * 5.2; L = (13, 15.5, 15, 11.5)[j]; z = Q(u, -6 - (j in (1, 2)) * 1.5); b = (1 - k) * 1.; e1 = Q(u - 2.4 * (1 - k) + (j - 1.5) * 1.6 * (1 - k), -7 - L * .55 * (1 - .4 * k)); e2 = Q(u - 4 * k + (j - 1.5) * 3. * (1 - k), -7 - L * (1 - 1.05 * k)); f.limb([z, e1, e2], (3.6, 3.3, 2.5), SKIN, lo + .03 * (j % 2), n=18); n_ = (e2[0] - e1[0], e2[1] - e1[1]); L_ = math.hypot(*n_) or 1; f.slab([(e2[0] - n_[1] / L_ * 2, e2[1] + n_[0] / L_ * 2), (e2[0] + n_[0] / L_ * 6.5, e2[1] + n_[1] / L_ * 6.5), (e2[0] + n_[1] / L_ * 2, e2[1] - n_[0] / L_ * 2)], ICE, .72 + lo, .2)
    f.form([Q(-11, -6), Q(-3, -9), Q(8, -8), Q(11, -1), Q(8, 8), Q(-1, 11), Q(-10, 6)], SKIN, 7, lo + .04, .12, 2)
    for j in range(3): f.stroke([Q(-6 + j * 5, -5), Q(-5 + j * 4.4, 2)], SKIN[1], .6, None, 10)
def figure(q=None, **kw):
    p = {**BASE, **(q or {}), **kw}; f = Fig(); ox, oy = CX + p['x'], GROUND - p['y']; at = lambda a, b: (ox + a + p['r'] * -b, oy + b); t = p['t']; w = p['beard']; ch = p['chest']
    def sleeve(h, root, lo): e = (ox + h[0], oy + h[1]); a = at(*root); f.limb([a, ((a[0] + e[0]) / 2 + (8 if h[0] > 0 else -8), (a[1] + e[1]) / 2 + 5), (e[0], e[1] + 9)], (13, 12, 13.5), ROBE, lo, lambda q, d: .10 * np.sin(q * 20 + d * 3), n=34); f.limb([(e[0] - 11, e[1] + 11), (e[0], e[1] + 14), (e[0] + 11, e[1] + 11)], (4., 4.6, 4.), BEARD, lo, lambda q, d: .2 * (noise(X * .5, Y * .5, 3) - .5), n=20)
    sleeve(p['hb'], (22, -52), -.16); hand(f, ox + p['hb'][0], oy + p['hb'][1], p['hb'][2], p['hb'][3], -.12, -1)
    # the robe, wide as a hill, and the snow he sits in
    f.form([at(-40, 2) , at(-40, -26), at(-28, -52 - ch), at(-10, -62 - ch), at(14, -62 - ch), at(32, -52 - ch), at(44, -26), at(46, 2)], ROBE, 18, .0, add=.09 * np.sin((X - ox) * .32 + 1.6 * np.sin(Y * .05)))
    for k in range(9): z = at(-33 + k * 8.6, -52 - ch - 8 * math.sin(math.pi * (k + .3) / 8.6)); f.orb(z[0], z[1] + 3, 6.4, 5.6, BEARD, -.03, tex=.2, seed=k)
    # head
    hx_, hy_ = at(p['head'][0] + 4, p['head'][1] - 5 - ch * .6); h = p['head'][2]; c, s = math.cos(h), math.sin(h); Q = lambda a, b: (hx_ + a * c - b * s, hy_ + a * s + b * c); pf = p['puff']
    for k, (a, L) in enumerate(((-2.35, 20), (-2.05, 27), (-1.75, 32), (-1.45, 34), (-1.15, 29), (-.85, 21))):       # the crown grows out of him
        b = a + h; q0 = Q(-15 + k * 6.2, -14 - 4 * math.sin(math.pi * (k + .5) / 6)); e = (q0[0] + math.cos(b) * L * (1 + .25 * p['crown']), q0[1] + math.sin(b) * L * (1 + .25 * p['crown'])); n = (-math.sin(b) * 4.4, math.cos(b) * 4.4); m2 = ((q0[0] * .6 + e[0] * .4), (q0[1] * .6 + e[1] * .4)); f.part(poly([(q0[0] - n[0], q0[1] - n[1]), (m2[0] - n[0], m2[1] - n[1]), e, (m2[0] + n[0], m2[1] + n[1]), (q0[0] + n[0], q0[1] + n[1])]), ICE, .42 + .3 * ((X - q0[0]) * n[0] + (Y - q0[1]) * n[1] < 0) + .02 * (q0[1] - Y) * .5, .3)
        if p['crown'] > .3: f.glow(np.where(f.solid & (np.hypot(X - e[0], Y - e[1]) < 5), p['crown'] * .9, 0), FROST)
    for sd, a in ((-1, -18), (1, 19)):                         # hair to both sides
        for k in range(4): z = Q(a * .86, -10 + k * 5); f.limb([z, (z[0] + sd * (7 + k) + w * 3, z[1] + 8), (z[0] + sd * (6 + 2 * k) + w * 7, z[1] + 20), (z[0] + sd * (9 + 2 * k) + w * 12, z[1] + 30 + k * 2)], (5, 5, 4, .8), BEARD, -.10 + .03 * k, lambda q, d: .13 * np.sin(d * 6 + q * 6), n=26)
    m = f.form([Q(-19, -8), Q(-13, -19), Q(1, -22), Q(14, -18), Q(20, -7), Q(19, 6), Q(10, 13), Q(-9, 13), Q(-19 - pf * 3, 5)], SKIN, 12, .04, .10, 5)
    for k in range(3): f.stroke([Q(-10 + k, -15 + k * 2.6), Q(0, -16.6 + k * 2.4), Q(11 - k, -14.6 + k * 2.6)], SKIN[1], .6, m)
    for ex, sl in ((-9, .22), (7, -.22)): z = Q(ex, -4); f.orb(z[0], z[1] + .4, 6.6, 5.4, SKIN, -.24); f.eye(z[0], z[1], 5., 4.2, FROST, p['eye'], sl, (10, 12, 34))
    for sd, a in ((-1, -2), (1, 2)): f.limb([Q(a, -7), Q(a + sd * 8, -12), Q(a + sd * 16, -10), Q(a + sd * 21 + w * 2, -4)], (2.6, 3.8, 3.4, .8), BEARD, .10, lambda q, d: .14 * np.sin(d * 5 + q * 9), n=26)
    for sd, a in ((-1, -14), (1, 12)): z = Q(a - pf * 2 * (sd < 0), 5); f.orb(z[0], z[1], 5 + 3.4 * pf, 4.4 + 3 * pf, SKIN, .12)
    f.form([Q(-4, -6), Q(1, -6), Q(4, 4), Q(1, 8), Q(-8, 8), Q(-10, 4)], SKIN, 4, .16)
    # the beard: it is a storm that has not started yet
    lw = 30 + ch
    for k, (a, L, wd, lo) in enumerate(((-16, 34, 7, -.10), (17, 36, 7, -.14), (-11, 48, 7.6, -.04), (12, 50, 7.6, -.08), (-5, 58, 8, .0), (6, 58, 8, -.02), (0, 64, 8, .05))):
        z = Q(a, 9); f.limb([z, (z[0] + w * 5 + 2 * math.sin(tau * t + k), z[1] + L * .33), (z[0] + w * 13 - a * .15 + 3 * math.sin(tau * t + k + 1), z[1] + L * .66), (z[0] + w * 24 - a * .3, z[1] + L * .97)], (wd * .8, wd, wd * .8, .9), BEARD, lo, lambda q, d: .16 * np.sin(d * 6 + q * 8 + k), n=40)
    for k in range(3): z = Q(-6 + k * 5, 34 + 8 * (k % 2)); f.limb([(z[0] + w * 12, z[1]), (z[0] + w * 14, z[1] + 6), (z[0] + w * 15, z[1] + 13)], (2.2, 1.6, .5), ICE, .15, n=12)
    g = p['mouth']; z = Q(-3 - 2 * pf, 13 + g * 3); mm = ((X - z[0]) / (7 - 2.4 * pf + 2 * g)) ** 2 + ((Y - z[1]) / (1.4 + 7.4 * g)) ** 2 < 1; f.flat(mm, (10, 12, 34)); f.glow(np.where(mm & (Y > z[1]), g * .5, 0), FROST)
    for sd in (-1, 1): f.limb([Q(-2 + sd * 1, 8.6 - g * 2), Q(-2 + sd * 9, 9 - g * 2.6), Q(-2 + sd * 17, 13), Q(-2 + sd * 23 + w * 3, 20)], (3.2, 4., 3.4, .8), BEARD, .12, lambda q, d: .15 * np.sin(d * 5 + q * 8), n=30)
    sleeve(p['hf'], (-35, -36), .04); hand(f, ox + p['hf'][0], oy + p['hf'][1], p['hf'][2], p['hf'][3], .05, 1)
    dr = p['drift']; pts = [(-66, 3), (-58, -5 * dr), (-40, -11 * dr), (-20, -7 * dr), (0, -12 * dr), (22, -8 * dr), (42, -13 * dr), (60, -5 * dr), (68, 3)]; f.form([(CX + p['x'] * .5 + a, GROUND + b) for a, b in pts], SNOW, 9, .16, .10, 8, line=SKIN[2])
    for x, y, k in p['flakes']: sparks(f, [(CX + x, GROUND + min(0, y), k)], FROST)
    f.p = p; f.z = z; return f
def snow(t, n=12, w=0.): return [(((-120 + 21 * k + 8 * math.sin(tau * (t + k * .3)) - w * ((t + k * .19) % 1) * 60 + 150) % 230) - 150, -136 + ((t + k * .19) % 1) * 134, 1.2 if k % 3 == 0 else .8) for k in range(n)]
def idle(i):
    t, b, l, l2, l3 = sway(i)
    return figure(t=t, y=0, chest=1.6 * b, head=(-6 - .8 * l, -72, .025 * l2), hf=(-52 - .8 * l, -34 - 2 * l, -.2 + .05 * l2, .35 + .10 * l3), hb=(52 + .8 * l, -38 - 2 * l2, .3 - .05 * l2, .35 - .10 * l3), beard=-.10 + .16 * l3, mouth=.12 + .06 * b, eye={11: .4, 12: .08, 13: .5}.get(i, 1.), flakes=snow(t))
AT = steps(BASE, None, dict(hf=(-46, -52, 0., .2), head=(-4, -72, .05), beard=.1), dict(x=3, r=.05, hf=(-30, -88, .5, .1), head=(0, -72, .14), hb=(56, -34, .4, .5), beard=.4, eye=1.2), dict(x=5, r=.08, hf=(-22, -100, .7, .05), head=(2, -72, .18), mouth=.4), dict(x=-8, r=-.14, hf=(-92, -10, -1.25, .0), head=(-14, -67, -.18), hb=(58, -48, .1, .2), beard=-.7, mouth=.9, eye=1.35, drift=1.2), dict(hf=(-93, -7, -1.35, .1), r=-.15, head=(-15, -65, -.2), beard=-.2), dict(x=-6, r=-.10, hf=(-86, -14, -1.0, .3), beard=.3, mouth=.5, head=(-12, -68, -.12)), dict(x=-3, r=-.04, hf=(-70, -26, -.6, .4), hb=(54, -40, .25, .35), head=(-8, -71, -.04), mouth=.2, beard=.2, eye=1.), dict(x=-1, r=0., hf=(-56, -34, -.28, .38), head=(-6, -72, 0.), beard=0., drift=1.), None)
def attack(i):
    if i in (0, 9): return idle(0)
    f = figure(AT[i], t=i / 12, flakes=snow(i / 24))
    if i == 4: sweep(f, CX - 26, GROUND - 58, 76, 4.9, 2.7, 13, 1., FROST)
    if i in (4, 5, 6): dust(f, CX - 98, GROUND + 1, 12, (18, 30, 38)[i - 4], (1.2, 1., .5)[i - 4], 3, SNOW, .8)
    return f
#  he breathes out
HV = steps(BASE, None, dict(chest=4, head=(-3, -74, .06), mouth=.4, beard=-.3, eye=.7), dict(chest=9, r=.05, head=(1, -76, .14), mouth=.8, puff=.4, beard=-.9, hf=(-46, -44, .1, .2), hb=(54, -48, .2, .2)), dict(chest=12, r=.08, head=(4, -77, .18), mouth=.15, puff=1.3, beard=-.4, eye=.4), dict(chest=12, puff=1.5, eye=.2), dict(chest=4, r=-.12, x=-6, head=(-14, -70, -.14), mouth=1.1, puff=.2, beard=.9, eye=1.4, hf=(-62, -22, -.6, .1), hb=(60, -30, .5, .1)), dict(chest=1, r=-.14, head=(-16, -68, -.16), beard=1.3), dict(chest=-2, beard=1.4), dict(chest=-3, head=(-15, -67, -.14), beard=1.1, mouth=.8), dict(chest=-2, r=-.06, x=-3, head=(-10, -70, -.06), beard=.5, mouth=.4, puff=0., hf=(-56, -30, -.3, .3), hb=(55, -36, .35, .3), eye=1.1), dict(chest=0, r=0., x=0, head=(-6, -72, 0.), beard=.1, mouth=.2, eye=1.), None)
def heavy(i):
    if i in (0, 11): return idle(0)
    f = figure(HV[i], t=i / 12, flakes=snow(i / 24, 12, 2. if i > 4 else -1.5)); z = f.z
    if 5 <= i <= 9:
        k = i - 5; z = (CX + HV[i]['x'] + HV[i]['head'][0] - 3 + (HV[i]['r'] * 60), GROUND + HV[i]['head'][1] + 17); f.glow(jet(z[0] - 6, z[1], math.pi - .22, (90, 122, 126, 120, 100)[k], (22, 30, 33, 30, 22)[k], i / 12, (0, 0, .04, .26, .56)[k], (1.1, 1.15, 1.1, .95, .6)[k], .2), FROST)
        if k > 0: dust(f, CX - 108, GROUND + 1, 10, 16 + 6 * k, (0, .8, 1., .8, .5)[k], k, SNOW, .8)
    return f
CT = steps(BASE, None, dict(hf=(-50, -30, -.1, .6), hb=(50, -34, .2, .6), eye=.6, head=(-6, -70, .04)), dict(hf=(-44, -24, .2, 1.), hb=(46, -28, 0., 1.), eye=.2, head=(-6, -68, .08), drift=.9), dict(hf=(-54, -48, -.1, .5), hb=(56, -52, .1, .5), eye=1., crown=.4, drift=1.2), dict(hf=(-62, -80, .1, .0), hb=(64, -84, -.1, .0), head=(-6, -75, -.05), eye=1.4, mouth=.6, crown=1., drift=1.6, beard=.4, chest=4), dict(hf=(-64, -88, .15, .0), hb=(66, -92, -.15, .0), crown=1.3, drift=1.9, mouth=.8), dict(crown=1.4, drift=2.1, beard=-.4), dict(crown=1.3, drift=2.1, beard=.4), dict(crown=1., drift=1.9, mouth=.5, beard=0., hf=(-62, -74, .05, .15), hb=(64, -78, -.05, .15)), dict(crown=.6, drift=1.6, mouth=.3, hf=(-58, -54, -.1, .3), hb=(58, -58, .1, .3), chest=1, eye=1.1, head=(-6, -73, -.02)), dict(crown=.2, drift=1.25, mouth=.15, hf=(-54, -40, -.18, .34), hb=(54, -44, .24, .34), eye=1.), None)
def cast(i): return idle(0) if i in (0, 11) else figure(CT[i], t=i / 12, flakes=snow(i / 14, 12 + 3 * min(i, 11 - i), .5))
HT = steps(BASE, dict(x=4, r=.09, head=(2, -71, .22), mouth=.7, eye=.25, beard=-.8, hf=(-50, -50, .2, .1), hb=(60, -52, .1, .1), drift=.9), dict(x=8, r=.16, head=(7, -69, .36), mouth=1., eye=.1, beard=-1.4, hf=(-46, -64, .4, .0), hb=(64, -64, -.1, .0)), dict(x=7, r=.09, head=(2, -71, .2), mouth=.6, eye=.5, beard=-.4, hf=(-49, -52, .15, .2), hb=(60, -52, .1, .2)), dict(x=4, r=.0, head=(-5, -72, .02), mouth=.3, eye=.8, beard=.6, hf=(-54, -38, -.2, .4), hb=(54, -40, .3, .4)), dict(x=2, r=-.03, head=(-8, -72, -.05), mouth=.15, eye=1., beard=.4, drift=1.), dict(x=1, r=0., head=(-6, -72, 0.), beard=.1, hf=(-53, -35, -.2, .36)), None)
def hurt(i): return idle(0) if i == 6 else figure(HT[i], t=i / 12, flakes=snow(i / 24))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=6, r=.03, head=(-2, -76, .05), mouth=1.2, eye=1.5, crown=1.2, beard=.5, hf=(-58, -78, .1, .0), hb=(62, -82, -.1, .0), chest=5, drift=1.3), dict(r=-.02, head=(-6, -71, -.05), mouth=.8, eye=1., crown=.3, chest=0, hf=(-50, -44, 0., .4), hb=(54, -46, .2, .4), beard=.2), dict(y=-12, r=-.06, head=(-10, -67, -.12), mouth=.5, eye=.7, crown=0., hf=(-52, -22, -.3, .5), hb=(52, -26, .4, .5), drift=1.5), dict(y=-28, r=-.10, head=(-13, -64, -.2), eye=.5, hf=(-56, -8, -.6, .4), hb=(54, -14, .6, .4), drift=1.8, mouth=.35), dict(y=-46, r=-.13, eye=.35, hf=(-60, 10, -.8, .3), hb=(56, 4, .7, .3), drift=2.1), dict(y=-64, eye=.22, drift=2.3, hf=(-60, 26, -.8, .3), hb=(56, 20, .7, .3)), dict(y=-82, eye=.12, drift=2.3), dict(y=-98, drift=2.1), dict(y=-112, drift=1.9))
def death(i):                                                   # the snow closes over him
    f = figure(DT[min(i, 10)], t=i / 12, flakes=snow(i / 14, 18)); f.gone = {12: .12, 13: .32, 14: .55, 15: .85, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 12), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[4], heavy=[6])
