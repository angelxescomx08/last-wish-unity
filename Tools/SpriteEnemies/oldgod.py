"""El Dios Olvidado: nobody prays to it any more, so it has started giving orders."""
import kit; CANVAS = (320, 208, 204, 190); kit.canvas(*CANVAS)
from kit import *
STONE = ramp('12101e', '2c2a3e', '4e4c60', '7f7c86', 'b4aea8', 'e4dcc8', 'fffbec'); GOLD = ramp('2e1610', '6e3f1c', 'b87a2a', 'ecbc4a', 'fff0a8', 'ffffff'); SKIN = ramp('140f2a', '2c2258', '4f3f92', '8570c8', 'c0acf0'); DIV = ramp('4a1a5a', 'b03a8a', 'ff8a6a', 'ffe08a', 'ffffff'); CLOTH = ramp('2a0a1c', '5f1830', 'a8323a', 'e87850')
PALETTE = STONE + GOLD + SKIN + CLOTH
#  four hands: x, y, turn, which gesture (0 open, 1 a raised finger, 2 a fist, 3 flat, palm down)
BASE = dict(x=0, y=8, face=(-2, -84, 0.), ring=0., lit=-1, lk=0., h1=(-46, -62, -.5, 0), h2=(46, -62, .5, 0), h3=(-38, -24, .2, 1), h4=(38, -24, -.2, 3), third=.5, eye=.75, mouth=.0, hem=0., t=0., cr=.2, sc=1.)
def hand(f, x, y, a, kind, sd, lo):
    c, s = math.cos(a), math.sin(a); Q = lambda u, v: (x + u * c * sd - v * s, y + u * s * sd + v * c)
    f.limb([Q(-7, 3), Q(-12, -2 if kind != 2 else 0), Q(-11 if kind != 2 else -3, -8 if kind != 2 else -4)], (3.4, 3., 2.4), SKIN, lo - .03, n=14)
    for j in range(4):
        u = -6 + j * 4.2; L = (13, 16, 15, 11)[j]
        if kind == 0: P = [Q(u, -6), Q(u + (j - 1.5) * .8, -6 - L * .5), Q(u + (j - 1.5) * 1.7, -6 - L)]
        elif kind == 1: P = [Q(u, -6), Q(u, -6 - 9), Q(u + .4, -6 - 18)] if j == 1 else [Q(u, -6), Q(u + 1, -11), Q(u + .5, -5)]
        elif kind == 2: P = [Q(u, -6), Q(u, -10.5), Q(u - .5, -4)]
        else: P = [Q(u, -6), Q(u - 2, -12), Q(u - 7, -15)]
        f.limb(P, (2.8, 2.6, 1.7), SKIN, lo + .04 * (j % 2), n=18); z = curve(P, .34); f.orb(z[0], z[1], 2.9, 2., GOLD, lo + .1)
    f.form([Q(-9, -5), Q(-2, -8), Q(8, -7), Q(10, 0), Q(7, 8), Q(-2, 9), Q(-9, 4)], SKIN, 6, lo + .03); z = Q(0, 0); d = np.hypot(X - z[0], Y - z[1]); f.flat(d < 3.4, SKIN[0]); f.glow(np.where(d < 2.8, .85 - d * .12, 0), DIV); f.limb([Q(-7, 9), Q(0, 11), Q(7, 9)], (2.8, 3., 2.8), GOLD, lo + .06, lambda q, d: .16 * (np.sin(q * 26) > 0), n=20)
def sigil(f, x, y, r, kind, k):                                 # a sword, a shield, a foot: what it forbids
    u, v = (X - x) / r, (Y - y) / r; d = np.hypot(u, v); g = (np.abs(d - 1) < 1.1 / r)
    if kind == 0: g |= (np.abs(u) < .13) & (v > -.7) & (v < .3) | (np.abs(v - .3) < .10) & (np.abs(u) < .4) | (np.abs(u) < .09) & (v > .3) & (v < .7)
    elif kind == 1: w = np.sqrt(np.clip(1 - np.clip((v + .1) / .75, 0, 1) ** 1.6, 0, 1)) * .5; g |= (np.abs(np.abs(u) - w) < .11) & (v > -.5) & (v < .66) | (np.abs(v + .5) < .1) & (np.abs(u) < .52) | (np.abs(u) < .08) & (v > -.5) & (v < .5)
    else: g |= ((u + .02) / .30) ** 2 + ((v - .1) / .5) ** 2 < 1; [g.__ior__(np.hypot(u - (-.34 + j * .19), v + .52 - .05 * abs(j - 1.5)) < .11) for j in range(4)]
    f.glow(np.where(g, k, 0), DIV)
def figure(q=None, **kw):
    p = {**BASE, **(q or {}), **kw}; f = Fig(); ox, oy = CX + p['x'], GROUND - p['y']; at = lambda q: (ox + q[0], oy + q[1]); t = p['t']; fx, fy = at(p['face'][:2]); r = p['face'][2]; w = p['hem']
    # the wheel behind its head
    R0 = 41; d = np.hypot(X - fx - 2, Y - fy + 2); an = (np.arctan2(Y - fy + 2, X - fx - 2) - p['ring']) % tau; m = (d < R0) & (d > R0 - 7.6); f.part(m, GOLD, .46 - ((X - fx) * -LX + (Y - fy) * -LY) / R0 * .16 + .14 * (np.abs((an * 24 / tau) % 1 - .5) < .2)); e = (np.abs(d - R0 + 1) < .8) | (np.abs(d - R0 + 6.8) < .7); f.ink(e & m, GOLD, np.full((H, W), .84), .2)
    for k in range(12): a = p['ring'] + k * tau / 12; z = (fx + 2 + math.cos(a) * R0, fy - 2 + math.sin(a) * R0); L = 9 if k % 2 else 14; n = (-math.sin(a) * 2.6, math.cos(a) * 2.6); f.part(poly([(z[0] + n[0], z[1] + n[1]), (z[0] + math.cos(a) * L, z[1] + math.sin(a) * L), (z[0] - n[0], z[1] - n[1])]), GOLD, .55 + .2 * (k % 2))
    # the body: a column of cloth with no feet, and four sleeves
    def sleeve(h, root, lo): z = at(root); e = at(h[:2]); f.limb([z, ((z[0] + e[0]) / 2 + (6 if h[0] > 0 else -6), (z[1] + e[1]) / 2 + 7), (e[0], e[1] + 11)], (7.6, 7., 8.4), CLOTH, lo, lambda q, d: .12 * np.sin(q * 20 + d * 4), n=34)
    sleeve(p['h2'], (15, -58), -.14); hand(f, *at(p['h2'][:2]), p['h2'][2], p['h2'][3], -1, -.10); sleeve(p['h4'], (14, -44), -.10); hand(f, *at(p['h4'][:2]), p['h4'][2], p['h4'][3], -1, -.06)
    hem = [(ox - 22 + 7 * w, oy - 8), (ox - 12 + 10 * w, oy + 1), (ox + 10 * w, oy - 4), (ox + 12 + 9 * w, oy + 2), (ox + 23 + 7 * w, oy - 8)]; f.robe([at((-19, -60)), at((0, -66)), at((19, -60))], hem, CLOTH, 6, .02, 10., 3, R=9)
    f.form([at((-9, -62)), at((9, -62)), at((8, -30)), at((6 + 4 * w, -12)), at((0 + 6 * w, -4)) + (1,), at((-6 + 4 * w, -12)), at((-8, -30))], GOLD, 5, -.02, add=.10 * (np.abs(((Y - oy) * .5 + np.abs(X - ox - 1) * .5) % 6 - 3) < 1)); 
    for k in range(3): z = at((0 + 1.6 * w * k, -50 + k * 13)); d = np.hypot((X - z[0]) / 1.4, Y - z[1]); f.flat(d < 3.6, STONE[0]); f.eye(z[0], z[1], 4.4, 3., DIV, max(.2, p['eye'] * (.9 - .1 * k)), 0, STONE[0])
    f.limb([at((-21, -60)), at((-8, -56)), at((8, -56)), at((21, -60))], (5., 5.6, 5.6, 5.), GOLD, .06, lambda q, d: .18 * (np.sin(q * 34) > .2), n=36)
    # the mask
    c, s = math.cos(r), math.sin(r); S = p['sc']; Q = lambda a, b: (fx + (a * c - b * s) * S, fy + (a * s + b * c) * S)
    for sd in (1, -1): f.form([Q(sd * 19, -6), Q(sd * 27, -4), Q(sd * 29, 12), Q(sd * 24, 26) + (1,), Q(sd * 18, 14)], GOLD, 4, .02 - .08 * (sd > 0))
    f.form([Q(-20, -20), Q(-14, -36), Q(-7, -30), Q(0, -44) + (1,), Q(7, -30), Q(14, -36), Q(20, -20), Q(0, -24)], GOLD, 5, .06)
    m = f.form([Q(-21, -14), Q(-14, -26), Q(0, -29), Q(14, -26), Q(21, -14), Q(20, 6), Q(12, 22), Q(0, 29), Q(-12, 22), Q(-20, 6)], STONE, 15, .06, .09, 4); f.stroke([Q(0, -28), Q(0, -20)], STONE[2], .7, m)
    e = p['eye']
    for sd in (-1, 1): z = Q(sd * 9.6, -2); f.orb(z[0], z[1], 8 * S, 5.6 * S, STONE, -.12); f.eye(z[0], z[1], 6.8 * S, 4.4 * S, DIV, e, -.12 * sd, STONE[0], look=(-1, .6), cut=m); f.form([Q(sd * 2.6, -7), Q(sd * 9, -12.6), Q(sd * 18.6, -8), Q(sd * 9.6, -9.4)], STONE, 2, .22)
    z = Q(0, -15.5); o = p['third']; g = ((X - z[0]) / (3.8 * S * max(.12, o))) ** 2 + ((Y - z[1]) / (7.4 * S)) ** 2 < 1; f.flat(grow(g) & m, STONE[1]); f.flat(g & m, STONE[0]); f.glow(np.where(g & m, .45 + .7 * o - np.hypot(X - z[0], Y - z[1]) * .06, 0), DIV)
    f.form([Q(-2.6, -4), Q(2.6, -4), Q(4.6, 8), Q(0, 10.4), Q(-4.6, 8)], STONE, 3.4, .16); mo = p['mouth']; z = Q(0, 16 + 1.5 * mo); g = ((X - z[0]) / ((7 + 1.5 * mo) * S)) ** 2 + ((Y - z[1]) / ((.9 + 6.4 * mo) * S)) ** 2 < 1; f.flat(g & m, STONE[0]); f.glow(np.where(g & m, mo * .8, 0), DIV); f.limb([Q(-8, 14 - 2 * mo), Q(0, 13.4 - 3.4 * mo), Q(8, 14 - 2 * mo)], (1., 1.6, 1.), STONE, .16, n=18)
    if p['cr'] > 0:
        for k, L in enumerate(([(13, -25), (9, -17), (14, -9), (11, 0)], [(-19, 4), (-12, 8), (-13, 16), (-7, 21)], [(-9, -27), (-11, -19), (-16, -14)], [(4, 28), (6, 20), (13, 15)])[:1 + int(3.99 * min(1, p['cr']))]): f.stroke([Q(*z) for z in L], STONE[0], .5 + .5 * p['cr'], m, 24); tm = tube([Q(*z) for z in L], (.5,) * len(L), 24)[0]; f.glow(np.where(tm & m, p['cr'] * .9, 0) * (p['cr'] > .4), DIV)
    sleeve(p['h1'], (-15, -58), .04); hand(f, *at(p['h1'][:2]), p['h1'][2], p['h1'][3], 1, .06); sleeve(p['h3'], (-14, -44), .07); hand(f, *at(p['h3'][:2]), p['h3'][2], p['h3'][3], 1, .10)
    if p['lk'] > 0: sigil(f, ox - 2, oy - 146 + 2 * math.sin(tau * t), 15 * min(1, .4 + p['lk'] * .6), int(p['lit']), min(1.05, p['lk']))
    d = ((X - ox) / 26) ** 2 + ((Y - GROUND) / 2.8) ** 2; f.glow(np.where((d < 1) & ~f.solid & CHECK, .3, 0), DIV); f.p = p; return f
def fl(P, t, k, a=2.): x, y, r, g = P; return (x + a * .7 * math.sin(tau * (t - k)), y + a * math.cos(tau * (t - k)), r + .07 * math.sin(tau * (t - k - .1)), g)
def idle(i):
    t, b, l, l2, l3 = sway(i)
    return figure(t=t, y=8 + 2.6 * b, face=(-2 - .6 * l, -84 - .8 * l, .02 * l2), ring=t * tau / 12, h1=fl(BASE['h1'], t, 0), h2=fl(BASE['h2'], t, .25), h3=fl(BASE['h3'], t, .5), h4=fl(BASE['h4'], t, .75), third=.5 + .16 * l3, hem=.4 * l3, eye={9: .4, 10: .1, 11: .5}.get(i, .75))
def ps(P, i, **kw): q = {**P[i], **kw}; kw = {}; q['ring'] = q.get('ring', 0) or i * tau / 60; return figure(q, t=i / 12, **kw)
AT = steps(BASE, None, dict(h1=(-40, -86, -.2, 3), face=(0, -84, .04), third=.7), dict(x=5, h1=(-26, -112, .3, 3), h3=(-42, -30, .1, 1), face=(3, -84, .09), third=.9, eye=.9, hem=-.5), dict(x=7, y=11, h1=(-18, -120, .5, 3), face=(5, -84, .12), third=1.), dict(x=-10, y=4, h1=(-94, -16, -1.5, 3), face=(-10, -80, -.12), third=1.2, eye=1.1, mouth=.7, hem=1.2, h2=(50, -72, .3, 0), h3=(-34, -30, .3, 2)), dict(h1=(-95, -10, -1.6, 3), face=(-11, -78, -.14), mouth=.4, hem=.6), dict(x=-7, h1=(-86, -20, -1.4, 3), face=(-8, -81, -.08), mouth=.1, third=.8, hem=0), dict(x=-4, y=6, h1=(-68, -42, -.9, 0), face=(-4, -83, -.03), eye=.8, h2=BASE['h2'], h3=(-38, -26, .2, 1), hem=-.3, mouth=0, third=.6), dict(x=-1, y=8, h1=(-52, -58, -.6, 0), face=BASE['face'], h3=BASE['h3'], hem=0., third=.5), None)
def attack(i):
    if i in (0, 9): return idle(0)
    f = ps(AT, i)
    if i == 4: sweep(f, CX - 34, GROUND - 62, 74, 5.2, 2.8, 14, 1., DIV)
    if i in (4, 5, 6): dust(f, CX - 104, GROUND + 1, 10, (18, 28, 34)[i - 4], (1.1, .9, .5)[i - 4], 3)
    return f
#  two hands are enough to end something
HV = steps(BASE, None, dict(h1=(-58, -76, -.7, 0), h2=(58, -76, .7, 0), third=.8, y=10), dict(y=15, h1=(-76, -90, -1., 0), h2=(76, -90, 1., 0), h3=(-52, -40, -.2, 0), h4=(52, -40, .2, 0), third=1.1, eye=1., face=(-2, -86, 0.)), dict(y=18, h1=(-86, -96, -1.2, 0), h2=(84, -96, 1.2, 0), mouth=.4, third=1.3), dict(y=16, h1=(-88, -84, -1.3, 0), h2=(62, -96, .9, 0), mouth=.6), dict(y=12, x=-18, h1=(-78, -52, 1.2, 0), h2=(-50, -52, 1.2, 0), h3=(-62, -36, .8, 2), h4=(6, -44, .2, 2), mouth=1.1, face=(-14, -82, -.10), third=1.5, hem=1.4, eye=1.2), dict(y=11, h1=(-76, -50, 1.25, 0), h2=(-54, -50, 1.25, 0), hem=.8), dict(y=10, h1=(-80, -52, 1.1, 0), h2=(-46, -54, 1., 0), mouth=.7, face=(-12, -83, -.08), third=1.2), dict(x=-13, y=9, h1=(-80, -62, .2, 0), h2=(-6, -66, .6, 0), h3=(-52, -28, .4, 0), h4=(28, -34, 0., 0), mouth=.3, hem=0, eye=.9, face=(-8, -84, -.04)), dict(x=-7, y=8, h1=(-62, -64, -.3, 0), h2=(30, -66, .5, 0), h3=(-42, -24, .3, 1), h4=(38, -26, -.2, 3), mouth=.1, third=.8), dict(x=-2, h1=(-50, -62, -.5, 0), h2=(44, -62, .5, 0), face=BASE['face'], h3=BASE['h3'], h4=BASE['h4'], mouth=0., third=.5, eye=.75), None)
def heavy(i):
    if i in (0, 11): return idle(0)
    f = ps(HV, i)
    if 5 <= i <= 8:
        k = i - 5; o = (CX - 84, GROUND - 62); d = np.hypot(X - o[0], Y - o[1])
        for q in range(2): rr = 18 + 19 * k - q * 11; f.glow(np.where((np.abs(d - rr) < 2.4 - .5 * k) & (rr > 4) & ~f.solid, 1.05 - .22 * k - .2 * q, 0), DIV)
        if k == 0: f.glow(np.where(~f.solid & (d < 34) & (np.abs((np.arctan2(Y - o[1], X - o[0]) * 10 / tau) % 1 - .5) < .16), 1. - d / 48, 0), DIV)
    return f
CT = steps(BASE, None, dict(lit=0, lk=.2, third=.7, h1=(-44, -72, -.4, 1), h2=(44, -72, .4, 1), eye=.5), dict(lk=.5, third=1., h1=(-40, -86, -.2, 1), h2=(40, -86, .2, 1), y=11, eye=.9), dict(lk=.8, y=14, h1=(-36, -98, -.1, 1), h2=(36, -98, .1, 1), mouth=.5, third=1.3), dict(lk=1.05, y=16, h1=(-34, -104, 0., 1), h2=(34, -104, 0., 1), mouth=1., eye=1.2, third=1.6, h3=(-48, -30, -.4, 0), h4=(48, -30, .4, 0), cr=.6), dict(hem=.5), dict(hem=-.4), dict(mouth=.8, hem=.3), dict(lk=.8, y=13, mouth=.4, h1=(-38, -94, -.2, 1), h2=(38, -94, .2, 1), third=1.1, eye=1.), dict(lk=.5, y=10, mouth=.1, h1=(-42, -80, -.35, 0), h2=(42, -80, .35, 0), h3=(-41, -26, .1, 1), h4=(41, -26, -.1, 3), cr=.3), dict(lk=.2, y=8, h1=(-45, -68, -.45, 0), h2=(45, -68, .45, 0), third=.7, eye=.75, mouth=0., cr=.2, h3=BASE['h3'], h4=BASE['h4']), None)
def order(i, lit): return idle(0) if i in (0, 11) else ps(CT, i, lit=lit)          # what it forbids: 0 to strike, 1 to hide, 2 to run
def cast(i): return order(i, 0)
def shield(i): return order(i, 1)
def foot(i): return order(i, 2)
HT = steps(BASE, dict(x=6, face=(6, -83, .18), eye=.2, mouth=.5, h1=(-34, -78, .1, 0), h2=(60, -76, .9, 0), h3=(-30, -34, .5, 0), h4=(48, -34, .4, 0), hem=-1., cr=.6, third=.2), dict(x=13, face=(13, -80, .32), eye=.1, mouth=.8, h1=(-24, -88, .3, 0), h2=(70, -86, 1.2, 0), h3=(-22, -42, .7, 0), h4=(56, -42, .7, 0), hem=-1.8, cr=.9), dict(x=11, face=(7, -82, .18), eye=.4, mouth=.4, h1=(-32, -78, .1, 0), h2=(62, -76, .9, 0), hem=-.6, cr=.7, third=.4), dict(x=6, face=(0, -84, .02), eye=.65, mouth=.1, h1=(-44, -64, -.4, 0), h2=(50, -64, .6, 0), h3=(-37, -26, .2, 1), h4=(41, -26, -.1, 3), hem=.5, cr=.45), dict(x=2, face=(-4, -84, -.03), eye=.75, mouth=0., third=.5, hem=.3, cr=.3), dict(x=1, face=BASE['face'], h1=BASE['h1'], h2=BASE['h2'], hem=0., cr=.2), None)
def hurt(i): return idle(0) if i == 6 else ps(HT, i)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=9, y=14, face=(0, -87, 0.), eye=1.2, mouth=1.2, third=1.8, cr=1., h1=(-54, -92, -.6, 0), h2=(54, -92, .6, 0), h3=(-46, -44, -.3, 0), h4=(46, -44, .3, 0), hem=.3), dict(y=17, h1=(-60, -98, -.8, 0), h2=(60, -98, .8, 0), third=2.2), dict(y=16, h1=(-56, -84, -.9, 0), h2=(56, -84, .9, 0), eye=.9, mouth=.8, third=1.4), dict(y=8, h1=(-52, -52, -1.2, 0), h2=(52, -52, 1.2, 0), h3=(-44, -18, -.8, 0), h4=(44, -18, .8, 0), eye=.6, mouth=.4, third=.8, face=(-3, -81, -.08)), dict(y=-6, h1=(-54, -30, -1.6, 0), h2=(54, -30, 1.6, 0), face=(-6, -77, -.18), eye=.4, mouth=.2, third=.4), dict(y=-26, face=(-9, -72, -.28), h1=(-56, -14, -1.7, 0), h2=(56, -14, 1.7, 0), h3=(-44, -4, -1, 0), h4=(44, -4, 1, 0), eye=.25, mouth=.1), dict(y=-46, face=(-12, -66, -.36), h1=(-58, 0, -1.7, 0), h2=(58, 0, 1.7, 0), eye=.12, third=.2), dict(y=-60, face=(-14, -62, -.42), h1=(-58, 0, -1.7, 0), h2=(58, 0, 1.7, 0), eye=.05), dict(y=-70))
def death(i):
    f = ps(DT, min(i, 10)); f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0)
    if 3 <= i <= 6: k = i - 3; o = (CX + 8, GROUND - 98); an = np.arctan2(Y - o[1], X - o[0]); d = np.hypot(X - o[0], Y - o[1]); f.glow(np.where(~f.solid & (np.abs((an * 9 / tau + .06 * i) % 1 - .5) < .10) & (d < 60 + 14 * k), (1. - .2 * k) * (1 - d / (74 + 14 * k)), 0), DIV)
    if 7 <= i <= 10: dust(f, CX, GROUND + 1, 13, 30 + 7 * (i - 7), (.9, 1., .7, .3)[i - 7], 4, None, .25)
    return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 12), cast=(cast, 12), shield=(shield, 12), foot=(foot, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[4], heavy=[5], cast=[4], shield=[4], foot=[4])   # the sign blazes: it hurts
