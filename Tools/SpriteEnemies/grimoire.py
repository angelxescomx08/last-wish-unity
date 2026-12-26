"""Grimorio Prohibido: a book that reads you. Its covers are jaws, its ribbon a tongue; what it writes, you may not do."""
from kit import *
HIDE = ramp('190d26', '341a48', '57296c', '813f8f', 'ae67b0', 'dba3d2'); PAGE = ramp('4a3446', '8a6d64', 'c9ad84', 'ecdbab', 'fffbe2'); GOLD = ramp('3a2014', '8a5a28', 'd39a3a', 'f8d66e', 'fff3b8'); TONGUE = ramp('4a0c22', '94203a', 'd8485a', 'ff9a8c'); IRON = ramp('16161f', '383a4a', '6a6f84', 'aeb6c6'); TOOTH = ramp('6b5660', 'b7a48c', 'efe2bd', 'fffdf0')
PALETTE = HIDE + PAGE + GOLD + TONGUE + IRON + TOOTH
BASE = dict(x=0, y=0, up=.42, dn=.16, tilt=0., L=44., d=(9., -13.), T=7.5, eye=1., look=(-1.5, 1.), tongue=[(-8, 0), (-22, 3), (-36, 9), (-44, 17)], runes=.45, seal=0., loose=(), chain=0., bend=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); sx, sy = CX + 14 + p['x'], GROUND - 35 - p['y']; L, T = p['L'], p['T']; dx, dy = p['d']
    au, ad = math.pi + p['up'] + p['tilt'], math.pi - p['dn'] + p['tilt']; U = (math.cos(au), math.sin(au)); D = (math.cos(ad), math.sin(ad)); nu = (U[1], -U[0]); nd = (D[1], -D[0])       # nu, nd: towards the mouth
    if nu[1] < 0: nu = (-nu[0], -nu[1])
    if nd[1] > 0: nd = (-nd[0], -nd[1])
    S0 = (sx + nu[0] * -T * .75, sy - T * .75); S1 = (sx, sy + T * .75); P = lambda O, V, a, N, b, k=0.: (O[0] + V[0] * a + N[0] * b + dx * k, O[1] + V[1] * a + N[1] * b + dy * k)
    q4 = lambda O, V, N, a0, a1, b0, b1, k=0.: [P(O, V, a0, N, b0, k), P(O, V, a1, N, b0, k), P(O, V, a1, N, b1, k), P(O, V, a0, N, b1, k)]
    def local(O, V, N): return (X - O[0]) * V[0] + (Y - O[1]) * V[1], (X - O[0]) * N[0] + (Y - O[1]) * N[1]
    rib = lambda b: .16 * (np.floor(b * 1.0) % 2 == 0)
    # what is left of its chain
    cs = p['chain']; C = [(sx + 6, sy - 4), (sx + 13 + cs, sy + 3), (sx + 12 + cs * 2, sy + 12), (sx + 16 + cs * 3, sy + 19)]
    for k in range(6): z = curve(C, k / 5.); z = (z[0], min(z[1], GROUND + 1)); r = np.hypot((X - z[0]) / (1.3 if k % 2 else 1.), (Y - z[1]) / (1. if k % 2 else 1.3)); f.part((r < 2.6) & (r > 1.0), IRON, .72 - (Y - z[1]) * .12)
    # lower jaw: cover, pages, the open page with its writing
    f.part(poly(q4(S1, D, nd, -2, L + 2.5, -3.2, .2, 1.)) | poly([P(S1, D, -2, nd, 0), P(S1, D, L + 2.5, nd, 0), P(S1, D, L + 2.5, nd, 0, 1), P(S1, D, -2, nd, 0, 1)]), HIDE, np.full((H, W), .30))
    a, b = local(S1, D, nd); top = [P(S1, D, 0, nd, T), P(S1, D, L, nd, T), P(S1, D, L, nd, T, 1), P(S1, D, 0, nd, T, 1)]; f.part(poly(top), PAGE, .78 - (a / L) * .10 + .06 * np.sin(a * .5)); pg = poly([P(S1, D, 3, nd, T, .1), P(S1, D, L - 3, nd, T, .1), P(S1, D, L - 3, nd, T, .92), P(S1, D, 3, nd, T, .92)])
    kk = -(b - T) / max(.1, -(dx * nd[0] + dy * nd[1])) if False else (b - T) / (dx * nd[0] + dy * nd[1]); aa = a - kk * (dx * D[0] + dy * D[1]); line = (np.abs((kk * 4.2) % 1 - .5) < .22) & (noise(np.floor(aa / 2.2) * 3.1, np.floor(kk * 4.2) * 7.7, 5) > .36); f.rgb[pg & line] = HIDE[1]
    if p['runes'] > 0: f.glow(np.where(pg & line, p['runes'] * (.7 + .5 * noise(aa * .2, kk * 3 + 9, 6)), 0), ARCANE)
    fr = poly(q4(S1, D, nd, 0, L, 0, T)); f.part(fr, PAGE, .52 + rib(b) - a / L * .12); f.part(poly(q4(S1, D, nd, -2, L + 2.5, -3.2, 0)), HIDE, .58 + .02 * (b + 3))
    for a0 in (L - 5,): f.part(poly(q4(S1, D, nd, a0, L + 3, -3.8, .6)), GOLD, .66 - (a - a0) * .03)
    teeth(f, S1, D, nd, L, T, P, 1)
    # the ribbon
    if p['tongue']:
        W0 = [(sx - 6 + x * 1., sy + 1 + y) for x, y in p['tongue']]; m, v, q, d = tube(W0, (3.2, 3.6, 3.4, 2.9)); e = W0[-1]; g = W0[-2]; L2 = math.hypot(e[0] - g[0], e[1] - g[1]) or 1; ex, ey = (e[0] - g[0]) / L2, (e[1] - g[1]) / L2
        fork = ((X - e[0]) * ex + (Y - e[1]) * ey > -.5) & (np.abs(-(X - e[0]) * ey + (Y - e[1]) * ex) < 1.1); f.part(m & ~fork, TONGUE, v + .06 - .16 * (d > .62))
    # upper jaw
    a, b = local(S0, U, nu); f.part(poly(q4(S0, U, nu, 0, L, 0, T)), PAGE, .60 + rib(b) - a / L * .1 - b * .015); teeth(f, S0, U, nu, L, T, P, 0)
    out = [P(S0, U, -2, nu, -3.2), P(S0, U, L + 2.5, nu, -3.2), P(S0, U, L + 2.5, nu, -3.2, 1), P(S0, U, -2, nu, -3.2, 1)]; den = dx * U[1] - dy * U[0]; k = ((X - out[0][0]) * U[1] - (Y - out[0][1]) * U[0]) / (den or 1); aa = (X - out[0][0] - k * dx) * U[0] + (Y - out[0][1] - k * dy) * U[1]       # place on the cover
    cover = poly(out); f.part(cover, HIDE, .66 - aa / L * .08 + .18 * (k - .5) + .14 * (noise(aa * .22, k * 5, 3) - .5)); frame = cover & ((k < .10) | (k > .90) | (aa < 3) | (aa > L + 2)); f.ink(frame, HIDE, np.full((H, W), .84), 0)
    corner = cover & (((aa < 8) | (aa > L - 3.5)) & ((k < .30) | (k > .70))) & ((np.minimum(aa, L + 4.5 - aa) / 8 + np.minimum(k, 1 - k) / .30) < 1.05); f.ink(corner, GOLD, .76 - (k - .5) * .2 + .1 * np.sin(aa))
    f.part(poly(q4(S0, U, nu, -2, L + 2.5, -3.2, 0)), HIDE, np.full((H, W), .42)); f.part(poly(q4(S0, U, nu, L - 5, L + 3, -3.6, .6)), GOLD, np.full((H, W), .60))
    # the spine that holds both, with its bands
    m, v, q, _ = tube([P(S0, U, -1, nu, -2.), (sx + 5.5, sy + (S1[1] - sy) * .1), P(S1, D, -1, nd, -2.)], (3.2, 3.9, 3.2), 30); m2, v2, q2, _ = tube([P(S0, U, -1, nu, -2., 1), (sx + 5.5 + dx, sy + dy), P(S1, D, -1, nd, -2., 1)], (3.2, 3.9, 3.2), 30); f.part(m2 & ~f.solid, HIDE, v2 * .7)
    f.part(m, HIDE, v); f.ink(m & (np.abs(q - .28) < .07), GOLD, v + .1); f.ink(m & (np.abs(q - .72) < .07), GOLD, v + .1)
    # the eye on the cover
    ec = P(S0, U, L * .50, nu, -3.2, .52); ea = (aa - L * .50 - 2) / 10.5; ek = (k - .52) / .40; d = ea * ea + ek * ek; o = p['eye']; socket = cover & (d < 1); f.ink(socket, GOLD, .62 - ek * .3 - ea * .2); lid = cover & (d < .78); f.ink(lid, HIDE, np.full((H, W), .12), 0); ball_ = lid & (np.abs(ek) < .86 * o * np.sqrt(np.clip(1 - ea * ea / .78, 0, 1)))
    f.ink(ball_, TOOTH, .92 - d * .5); lx, lk = p['look']; r = np.hypot((ea * 10.5 - lx) , (ek * 5.6 - lk) * 1.25); f.glow(np.where(ball_ & (r < 4.4), 1.05 - r / 7., 0), ARCANE); f.flat(ball_ & (np.abs(ea * 10.5 - lx) < .95) & (np.abs(ek * 5.6 - lk) < 2.9), (16, 6, 26))
    if p['seal'] > 0: sign(f, sx - L * .62 + p.get('sx', 0), sy - 1 + p.get('sy', 0), 10 + 12 * p['seal'], p['seal'], p.get('kind', 0), p.get('spin', 0.))
    for x, y, an, s in p['loose']: leaf(f, CX + x, GROUND + y, an, s)
    f.top = S0[1] - 24; f.p = p; return f
def teeth(f, O, V, N, L, T, P, low):
    n = 7
    for i in range(n):
        a = L * (.16 + .80 * i / (n - 1)); w = 2.4; h = (5.4 if i in (n - 1, n - 2) else 3.6) * (.9 if low else 1.05) * (1 + .25 * (i % 2)); f.part(poly([P(O, V, a - w, N, T - .4), P(O, V, a + w, N, T - .4), P(O, V, a + .4, N, T + h)]), TOOTH, .80 - (X - P(O, V, a, N, 0)[0]) * .09)
def leaf(f, x, y, an, s=1.):                                    # a page that got away
    c, k = math.cos(an), math.sin(an); w, h = 5.2 * s, 6.6 * s; q = [(-w, -h), (w, -h * .8), (w, h), (-w, h * .85)]; m = poly([(x + a * c - b * k * .7, y + a * k + b * c * .7) for a, b in q]); v = ((X - x) * -k + (Y - y) * c); f.part(m, PAGE, .82 - .22 * (np.abs(v % 2.6 - 1.3) < .55) - (X - x) * .015)
def sign(f, x, y, r, k, kind, spin):                            # the seal: a ring, its marks and what it forbids (0 a sword, 1 a shield)
    d = np.hypot(X - x, (Y - y)); an = np.arctan2(Y - y, X - x) + spin; hot = np.where(np.abs(d - r) < 1.0, .95, 0) + np.where((np.abs(d - r * .78) < 1.4) & (np.abs((an * 8 / tau) % 1 - .5) < .26), .62, 0); u, w = X - x, Y - y; q = r * .5
    if kind == 0: g = (np.abs(u + w) < 1.3) & (np.abs(u - w) < q * 2) | (np.abs(u + w - 0) < q * .9) & (np.abs(u - w + q * .8) < 1.3)
    else: g = (np.abs(np.abs(u) - q * .75 * np.sqrt(np.clip(1 - np.clip(w / q, -.0, 1) ** 2, 0, 1))) < 1.1) & (w > -q * .8) & (w < q) | (np.abs(w + q * .8) < 1.) & (np.abs(u) < q * .75)
    cross = (np.abs(u - w) < 1.5) & (d < r * .92) if kind == 1 else (np.abs(u - w) < 1.5) & (d < r * .92); f.glow(np.maximum(hot, np.where(g, .85, 0)) * k, ARCANE); f.glow(np.where(cross, 1. * k, 0), HEXED)
def idle(i):
    t = i / 24; b = math.sin(tau * t); l = math.sin(tau * (t - .15)); l2 = math.sin(tau * (t - .3)); l3 = math.sin(tau * (t - .45))
    return figure(y=2.4 * b, up=.42 + .07 * l, dn=.16 + .04 * l, tilt=.025 * l2, eye={15: .5, 16: .08, 17: .5}.get(i, 1.), look=(-1.5 - (1.6 if 6 <= i <= 11 else 0), 1. - (.8 if 6 <= i <= 11 else 0)), tongue=[(-8, 0), (-22, 3 + 1.0 * l), (-35, 9 + 2.2 * l2), (-43 + 1.2 * l3, 17 + 3.4 * l3)], runes=.42 + .16 * l2, chain=1.2 * l2)
def attack(i):
    P = [None, dict(x=3, y=1, up=.20, dn=.07, eye=.7, tongue=[(-8, 0), (-20, 1), (-30, 4), (-36, 9)], runes=.3), dict(x=9, y=4, up=.07, dn=.02, tilt=.16, eye=.5, tongue=None, runes=.2, chain=2.), dict(x=3, y=4, up=.86, dn=.50, tilt=.06, eye=1.15, runes=1., tongue=[(-8, 0), (-22, -7), (-35, -9), (-46, -4)], look=(-3, 2), chain=3.),
      dict(x=-20, y=0, up=.05, dn=.03, tilt=-.10, eye=.8, look=(-3, 2), tongue=None, runes=.3, chain=-3., L=45, loose=((-62, -66, .6, .9), (-72, -40, 1.8, 1.), (-58, -14, 2.6, .8))), dict(x=-21, y=-2, up=.16, dn=.10, tilt=-.14, eye=.6, look=(-3, 2), tongue=None, runes=.6, chain=-2., loose=((-70, -72, 1.0, .9), (-82, -36, 2.3, 1.), (-66, -6, 3.0, .8))),
      dict(x=-14, y=0, up=.52, dn=.26, tilt=-.04, eye=1., tongue=[(-8, 0), (-24, 2), (-40, -2), (-52, -11)], runes=.7, chain=1., loose=((-76, -68, 1.5, .8), (-88, -26, 2.9, .9))), dict(x=-7, y=2, up=.48, dn=.20, eye=1., tongue=[(-8, 0), (-23, 5), (-38, 6), (-49, 1)], chain=2.4, loose=((-80, -58, 2.1, .7),)), dict(x=-2, y=1, up=.40, dn=.15, tongue=[(-8, 0), (-22, 4), (-36, 10), (-46, 14)], chain=1.)]
    if i in (0, 9): return idle(0)
    f = figure(**P[i])
    if i == 4: sparks(f, [(CX - 64, GROUND - 60, 1.2), (CX - 66, GROUND - 50, 1.2), (CX - 60, GROUND - 26, 1.2), (CX - 70, GROUND - 30, .8), (CX - 52, GROUND - 18, .8), (CX - 56, GROUND - 70, .8)], ARCANE); f.glow(np.where((np.abs(np.hypot((X - CX + 52), (Y - GROUND + 40) * 1.2) - 24) < 1.2) & (X < CX - 58), .75, 0), ARCANE)
    return f
def hurt(i):
    P = [dict(x=5, y=2, up=.62, dn=.10, tilt=.18, eye=1.2, look=(1, 0), tongue=[(-8, 0), (-18, -6), (-24, -14), (-25, -23)], loose=((-30, -66, .4, .9),), chain=-3), dict(x=11, y=4, up=.70, dn=.16, tilt=.34, eye=.08, tongue=[(-8, 0), (-17, -7), (-21, -16), (-19, -25)], loose=((-40, -74, 1.1, .9), (-36, -34, 2.0, .8)), chain=-5), dict(x=11, y=1, up=.44, dn=.12, tilt=.22, eye=.1, tongue=[(-8, 0), (-20, -2), (-31, -7), (-39, -15)], loose=((-46, -66, 1.9, .9), (-42, -22, 2.8, .8)), chain=2),
      dict(x=6, y=-3, up=.26, dn=.10, tilt=-.02, eye=.5, tongue=[(-8, 0), (-22, 5), (-34, 12), (-40, 21)], loose=((-50, -52, 2.7, .8), (-45, -8, 3.3, .8)), chain=4), dict(x=3, y=-2, up=.34, dn=.13, tilt=-.05, eye=.9, tongue=[(-8, 0), (-22, 5), (-35, 12), (-42, 21)], loose=((-52, -34, 3.3, .7),), chain=2), dict(x=1, y=-1, up=.40, dn=.15, eye=1., tongue=[(-8, 0), (-22, 4), (-35, 10), (-43, 18)], chain=.8)]
    return idle(0) if i == 6 else figure(**P[i])
def cast(i):                                                    # it opens on the right page and writes what is forbidden
    P = [None, dict(up=.22, dn=.08, eye=.6, tongue=[(-8, 0), (-18, 1), (-26, 4), (-31, 9)], runes=.3), dict(y=2, up=.05, dn=.02, eye=.3, tongue=None, runes=.2), dict(x=6, y=5, up=.66, dn=.30, tilt=.06, eye=1.1, tongue=None, runes=.9, loose=((-38, -36, .4, .8), (16, -80, 1.2, .8))), dict(x=8, y=4, up=.86, dn=.40, tilt=.06, eye=1.2, look=(-3, 2), tongue=None, runes=1.1, seal=.35, loose=((-46, -58, 1.1, .8), (-2, -90, 2.0, .8), (34, -40, .5, .8))),
      dict(x=8, y=4, up=.92, dn=.44, tilt=.06, eye=1.25, look=(-3, 2), tongue=None, runes=1.2, seal=.8, spin=.3, loose=((-60, -76, 1.8, .8), (-20, -94, 2.9, .7), (36, -56, 1.3, .8))), dict(x=8, y=4, up=.94, dn=.46, tilt=.06, eye=1.3, look=(-3, 2), tongue=None, runes=1.25, seal=1., spin=.5, loose=((-74, -84, 2.5, .8), (-38, -96, 3.6, .7), (34, -72, 2.1, .8))), dict(x=8, y=4, up=.93, dn=.45, tilt=.06, eye=1.25, look=(-3, 2), tongue=None, runes=1.2, seal=1., spin=.7, loose=((-86, -70, 3.1, .8), (28, -88, 2.8, .7))),
      dict(x=7, y=7, up=.82, dn=.38, tilt=.05, eye=1.15, look=(-2, 1.4), tongue=None, runes=.9, seal=.62, spin=1., loose=((-92, -48, 3.7, .7),)), dict(x=4, y=4, up=.62, dn=.28, eye=1., tongue=[(-8, 0), (-18, 1), (-26, 0), (-32, -4)], runes=.7), dict(x=1, y=1, up=.48, dn=.20, tongue=[(-8, 0), (-22, 2), (-35, 5), (-44, 10)], runes=.55, chain=1)]
    return idle(0) if i in (0, 11) else figure(**P[i])
def death(i):
    if i < 2: return hurt(i)
    P = [dict(x=10, y=2, up=1.0, dn=.52, tilt=.10, eye=1.35, look=(0, 0), runes=1.3, tongue=[(-8, 0), (-20, -10), (-30, -22), (-34, -34)], loose=((-34, -78, .4, .9), (-40, -40, 1.2, .9), (12, -92, 2.0, .9)), chain=3), dict(x=10, y=1, up=.90, dn=.46, tilt=.04, eye=1.2, look=(1, -1), runes=1.0, tongue=[(-8, 0), (-22, -6), (-34, -8), (-44, -4)], loose=((-46, -90, 1.0, .9), (-54, -48, 1.9, .9), (4, -92, 2.6, .8), (34, -84, .6, .9), (-36, -20, 2.7, .8)), chain=-2),
      dict(x=9, y=-6, up=.72, dn=.30, tilt=-.02, eye=.8, look=(1, 1), runes=.6, tongue=[(-8, 0), (-22, 2), (-34, 8), (-42, 18)], loose=((-56, -94, 1.7, .9), (-66, -56, 2.6, .9), (-8, -92, 3.2, .8), (40, -76, 1.3, .9), (-48, -14, 3.4, .8)), chain=-3), dict(x=8, y=-17, up=.40, dn=.10, tilt=-.02, eye=.5, runes=.3, tongue=[(-8, 0), (-22, 4), (-35, 10), (-46, 14)], loose=((-62, -84, 2.3, .9), (-74, -46, 3.2, .9), (-18, -94, 3.9, .8), (44, -60, 2.0, .9), (-56, -3, 3.9, .8)), chain=2),
      dict(x=8, y=-21, up=.16, dn=.01, eye=.3, runes=.15, tongue=[(-8, 0), (-22, 2), (-36, 7), (-50, 9)], loose=((-66, -68, 3.0, .9), (-78, -30, 3.9, .9), (-24, -80, 4.5, .8), (46, -42, 2.6, .9), (-60, 0, 4.4, .8)), chain=4), dict(x=8, y=-22, up=.24, dn=.0, eye=.22, runes=0, tongue=[(-8, 0), (-22, 3), (-36, 8), (-51, 10)], loose=((-68, -50, 3.6, .9), (-80, -14, 4.4, .9), (-28, -62, 5.1, .8), (44, -24, 3.2, .9), (-60, 0, 4.4, .8)), chain=5), dict(x=8, y=-22, up=.10, dn=.0, eye=.14, runes=0, tongue=[(-8, 0), (-22, 4), (-36, 9), (-51, 10)], loose=((-70, -32, 4.2, .9), (-80, 0, 4.7, .9), (-30, -46, 5.7, .8), (41, -8, 3.9, .9), (-60, 0, 4.4, .8)), chain=5),
      dict(x=8, y=-22, up=.05, dn=.0, eye=.07, runes=0, tongue=[(-8, 0), (-22, 5), (-36, 9.5), (-51, 10)], loose=((-71, -14, 4.6, .9), (-80, 0, 4.7, .9), (40, 0, 4.4, .9), (-60, 0, 4.4, .8)), chain=5), dict(x=8, y=-22, up=.04, dn=.0, eye=.04, runes=0, tongue=[(-8, 0), (-22, 5), (-36, 9.5), (-51, 10)], loose=((-71, 0, 4.7, .9), (-80, 0, 4.7, .9), (40, 0, 4.4, .9), (-60, 0, 4.4, .8)), chain=5)]
    f = figure(**P[min(i - 2, 8)]); f.gone = {11: .08, 12: .25, 13: .46, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[4])
