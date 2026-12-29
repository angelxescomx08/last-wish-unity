"""Cobradora de Almas: she does not shout, she does not run, she has it in writing. The beads of her abacus used to be people who asked for an extension."""
import kit; CANVAS = (440, 238, 268, 214); kit.canvas(*CANVAS)
from kit import *
SUIT = ramp('352f4e', '766e90', 'b4acb8', 'e2dacf', 'fcf7ea'); COAL = ramp('07050d', '130f22', '241e3a', '423a62', '7a72a6'); SKIN = ramp('38061e', '7a1236', 'b82850', 'e45c72', 'ffaca4'); WING = ramp('1c0a2a', '431648', '762862', 'ae4478'); GOLD = ramp('4a2410', 'ae6c1e', 'f0bc4a', 'fff0b0'); PAPER = ramp('8a7c80', 'dacdb8', 'fdf8e8'); SILK = ramp('5c0818', 'b81a30', 'f2505a', 'ffb8a8')
SOUL = ramp('113a5e', '2688ac', '64dcd6', 'c4fff0', 'ffffff')
PALETTE = SUIT + COAL + SKIN + WING + GOLD + PAPER + SILK
#  um: the hand on the umbrella; ax: where its point looks (x, y, towards us); op: how open; spin; grip: from the hand to the top of the shaft; front: the umbrella passes in front of her; e1, w1: elbow and wrist of the arm of the ledger; e2: elbow of the other; book: turn, how open, moved from the hand; silk: the ribbon that marks the page, from the book on; legs: knee and foot of each; tail; ab: how the abacus swings; tally: beads; suck: how far the ledger has swallowed her; left: what is left of her
SILKY = ((0., 4.), (-3., 16.), (3., 28.), (-3., 40.), (1., 50.)); TAILY = ((9., -47.), (28., -30.), (47., -20.), (55., -34.), (46., -46.))
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., head=(0., 0., 0.), jaw=0., eyes=.85, brow=.25, um=(17., -62.), ax=(.26, -.56, -.79), op=1., spin=0., grip=58., R=51., front=0, e1=(-23., -60.), w1=(-32., -67.), e2=(29., -57.), sh=0., book=(0., 1., 0., 0.), silk=SILKY, bf=1, k1=(-10., -24.), f1=(-13., 0.), k2=(8., -24.), f2=(9., 0.), tail=TAILY, ab=0., tally=0., hem=0., glow=.45, um2=None, floor=None, body=1, suck=0., shades=None, sheets=(), long=20., t=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide'], tall=100., dip=.06); P = lambda *L: [at(q) for q in L]; F = lambda x, y: (CX + x, min(GROUND + .5, GROUND + y)); t = p['t']; hm = p['hem']
    def brolly(h, A, o, spin, grip, R, long=20.):                     # a bat that agreed to be an umbrella: eight fingers, the skin between them, and a claw on every tip
        n = math.sqrt(sum(v * v for v in A)); A = np.array(A) / n; U = np.cross(A, (0, 0, 1.) if abs(A[2]) < .97 else (0, 1., 0)); U /= np.linalg.norm(U); V = np.cross(A, U); O = np.array((h[0] + A[0] * grip, h[1] + A[1] * grip, A[2] * grip)); psi = 1.2
        def pt(th, u): r = (.10 * math.sin(math.pi * min(1, u)) + .015) * (1 - o) + o * math.sin(psi * u) / psi * 1.12; o_ = min(o, 1.); z = u * (1 - o_) + (o_ - 4 * max(0, o - 1)) * (1 - math.cos(psi * u)) / psi; return O + R * (r * (math.cos(th) * U + math.sin(th) * V) - z * A)
        S = []
        for k in range(8):
            a, b = tau * (k + spin) / 8, tau * (k + 1 + spin) / 8; L = [pt(a, u) for u in (0, .3, .6, .85, 1.)] + [pt(a + (b - a) * u, 1 - .27 * math.sin(math.pi * u) ** .8) for u in (.14, .3, .5, .7, .86)] + [pt(b, u) for u in (1., .85, .6, .3)]; nn = np.cross(pt(a, .7) - O, pt(b, .7) - O); nn = nn / (np.linalg.norm(nn) or 1); nn = nn if nn @ A > 0 else -nn; S.append((np.mean([q[2] for q in L]), a, b, L, nn))
        S.sort(key=lambda s: s[0]); e = (h[0] - A[0] * long, h[1] - A[1] * long); mid = O[2] - A[2] * R * .5
        def shaft():
            f.limb([(O[0], O[1]), h, e], (1.5, 1.6, 1.6), COAL, .22, n=50); d = (-A[0], -A[1]); s = 1 if d[0] <= 0 else -1; f.limb([e, (e[0] + d[0] * 5, e[1] + d[1] * 5), (e[0] + d[0] * 8.6 - d[1] * 3 * s, e[1] + d[1] * 8.6 + d[0] * 3 * s), (e[0] + d[0] * 6 - d[1] * 7 * s, e[1] + d[1] * 6 + d[0] * 7 * s)], (2.2, 2.2, 2.1, 1.7), GOLD, .10, n=24)
        def skin(s):
            z, a, b, L, nn = s; out = nn[2] > 0; m = poly([(q[0], q[1]) for q in L]); r = COAL if out else WING; q = nn if out else -nn; f.part(m, r, .40 + .42 * float(q @ np.array((LX, LY, LZ))) + (.16 if out else .10) * np.clip(np.hypot(X - O[0], Y - O[1]) / R, 0, 1.2) - .05 + .12 * (noise(X * .22, Y * .22, 5) - .5), .5)
            if o > .3: [f.stroke([(v[0], v[1]) for v in (pt(a + (b - a) * .5, .22), pt(a + (b - a) * w, .5), pt(a + (b - a) * w2, .70))], r[1 if not out else 2], .5, m, 16) for w, w2 in ((.36, .24), (.64, .76))]
            for g in (a, b): f.limb([(v[0], v[1]) for v in (pt(g, 0), pt(g, .35), pt(g, .7), pt(g, 1.))], (1.5, 1.2, 1., .8), COAL if out else SKIN, .30 if out else .0, n=24); v0, v1 = pt(g, .98), pt(g, 1.13); f.limb([(v0[0], v0[1]), (v1[0], v1[1])], (1.7, .4), SUIT, .16, n=8)
        def tip(): f.limb([(O[0], O[1]), (O[0] + A[0] * 11, O[1] + A[1] * 11)], (2.6, .5), GOLD, .16, n=12)
        if A[2] < -.05: tip(); [skin(s) for s in S]; shaft()
        else: [skin(s) for s in S if s[0] < mid]; shaft(); [skin(s) for s in S if s[0] >= mid]; tip()
        return O
    def ledger(b, a, o, silk, under=False):                           # open on her palm like a tray; shut, a brick
        c, s = math.cos(a), math.sin(a); Z = lambda *L: [(b[0] + u * c - v * s, b[1] + u * s + v * c) + tuple(z) for u, v, *z in L]; free = np.ones((H, W), bool)
        if silk: L = [(b[0] + x, min(GROUND + .3, b[1] + y)) for x, y in silk]; f.limb(L, (1.6, 2.1, 2.3, 2.3, 2.1, 1.7), SILK, .06, lambda q, d: .30 * np.sin(q * 5.2 * math.pi + tau * t), n=90); e, e0 = L[-1], curve(L, .93); an = math.atan2(e[1] - e0[1], e[0] - e0[0]); f.slab([(e[0] + u * math.cos(an) - v * math.sin(an), min(GROUND + .3, e[1] + u * math.sin(an) + v * math.cos(an))) for u, v in ((-2, -2.4), (4.6, -3.4), (2, 0), (4.6, 3.4), (-2, 2.4))], SILK, .62)
        if o > .25:
            k = (1 - o) * 11; f.slab(Z((-20, -5 - k), (0, 3), (17, -5 - k), (17, -1 - k), (0, 7), (-20, -1 - k)), SILK, .30); f.form(Z((-18, -8 - k, 1), (-9, -8.6 - k * .6), (0, -1, 1), (0, 4.6, 1), (-18, -3 - k, 1)), PAPER, 3, .10); f.form(Z((0, -1, 1), (8, -8.6 - k * .6), (15.4, -8 - k, 1), (15.4, -3 - k, 1), (0, 4.6, 1)), PAPER, 3, -.06)
            for n in range(3): f.stroke(Z((-16, -5.8 - k + n * 1.3), (-9, -5.9 - k * .6 + n * 1.5), (-1, .8 + n * 1.2)), PAPER[0], .4); f.stroke(Z((1, .8 + n * 1.2), (7, -5.9 - k * .6 + n * 1.5), (14, -5.8 - k + n * 1.3)), PAPER[0], .4)
            return Z((-2, -6))[0]
        f.form(Z((-13, -5, 1), (12, -5, 1), (13, 5, 1), (-13, 5, 1)), SILK, 3, -.05, .1); f.slab(Z((-12, -3), (-14.6, -3), (-14.6, 3.4), (-12, 3.4)), PAPER, .8); [f.stroke(Z((x, -5), (x, 5)), GOLD[2], .8) for x in (-9, 9)]; f.form(Z((-3.6, -2.4), (0, -3.6), (3.6, -2.4), (2.4, 2), (0, 3), (-2.4, 2)), GOLD, 2, .2); [f.flat((np.abs(X - q[0]) < .8) & (np.abs(Y - q[1]) < .8), COAL[0]) for q in Z((-1.4, -.6), (1.4, -.6))]; return Z((0, -6))[0]
    def souls(x, y, k):                                               # what is written on the open page
        for n in range(4): u = (t * 2 + n * .25) % 1; f.glow(tongue(x + 5 * math.sin(n * 2.4 + tau * t), y + 3 - 26 * u * k, (9 - 5 * u) * (.5 + .5 * k), 2.7 * (1 - .5 * u), 3 * math.sin(tau * t + n * 2), t * 2 + n * .3) * (1.1 - .5 * u) * (~f.solid), SOUL)
        f.glow(np.clip(1 - np.hypot((X - x) / 17, (Y - y - 2) / 7), 0, 1) * .62 * k * (~f.solid), SOUL)
    fl = p['floor']
    if fl and fl.get('um'): O = fl['um']; brolly(F(*O[0]), O[1], O[2], O[3], O[4], O[5])
    if not p['body']:
        if fl and fl.get('book'): b = fl['book']; q = ledger(F(*b[:2]), b[2], b[3], fl.get('silk')); p['glow'] > .02 and souls(q[0], q[1], p['glow'])
        if p['shades']: glasses(f, F(*p['shades'][:2]), p['shades'][2])
        f.p = p; return f
    hand2 = at(p['um'])
    if not p['front'] and not p['um2']: brolly(hand2, p['ax'], p['op'], p['spin'], p['grip'], p['R'], p['long'])
    # tail, and the two tails of the coat: raspberry lining
    f.limb(P(*p['tail']), (3., 2.6, 2.1, 1.7, 1.4), SKIN, -.04, n=60); T = P(*p['tail']); e, e0 = T[-1], curve(T, .93); an = math.atan2(e[1] - e0[1], e[0] - e0[0]); f.form([(e[0] + u * math.cos(an) - v * math.sin(an), e[1] + u * math.sin(an) + v * math.cos(an)) + z for u, v, z in ((0, -1, ()), (-2.4, -5.4, (1,)), (8.6, 0, (1,)), (-2.4, 5.4, (1,)), (0, 1, ()))], SKIN, 3, .06)
    f.form(P((4, -60), (15, -57), (22 + hm * .4, -40), (30 + hm, -18), (33 + 1.4 * hm, -7, 1), (22 + hm, -13), (12 + hm * .4, -30), (4, -46)), SILK, 6, -.14); f.form(P((9, -60), (17, -56), (25 + hm * .4, -40), (35 + hm, -20), (39 + 1.4 * hm, -9, 1), (30 + hm, -14), (20 + hm * .5, -30), (11, -46)), SUIT, 6, -.06)
    f.stroke(P((14, -52), (22 + hm * .4, -36), (34 + 1.2 * hm, -13)), SUIT[1], .6)
    def leg(h, k, ft, lo):                                            # trousers with a crease that could cut
        a, b, c = at(h), at(k), at(ft); d = (c[0] - b[0]) * .12; sh = lambda *L: [(c[0] + u, min(GROUND + .5, c[1] + v)) + tuple(z) for u, v, *z in L]; f.form(sh((-15, .5, 1), (-9, -3.4), (-3, -6.4), (4, -6), (5, .5, 1)), COAL, 3, .16); f.stroke(sh((-12, -1.4), (-5, -4)), COAL[4], .5)
        f.form([(a[0] - 7.6, a[1] - 3), (b[0] - 6.4, b[1]), (c[0] - 6.8 + d, c[1] - 4.4, 1), (c[0] + 5.6 + d, c[1] - 2.4, 1), (b[0] + 6.4, b[1]), (a[0] + 8, a[1] - 3)], SUIT, 6, lo); f.stroke([(a[0] - 1, a[1] + 2), (b[0] - 1.2, b[1]), (c[0] - 1.6 + d, c[1] - 4.6)], SUIT[1], .7); f.stroke([(a[0] - 2, a[1] + 4), (b[0] - 2.4, b[1]), (c[0] - 2.8 + d, c[1] - 5)], SUIT[4], .5)
        f.stroke([(a[0] + 4, a[1] + 2), (b[0] + 3, b[1]), (c[0] + 2.4 + d, c[1] - 4)], SUIT[2], .5); f.stroke([(a[0] - 5, a[1] + 4), (b[0] - 4.4, b[1]), (c[0] - 4.6 + d, c[1] - 5)], SUIT[2], .5)
    leg((9, -46), p['k2'], p['f2'], -.08); leg((-4, -46), p['k1'], p['f1'], .03)
    def sleeve(S, E, w, lo):
        s, e = at(S), at(E); L = math.hypot(w[0] - e[0], w[1] - e[1]) or 1; u = ((w[0] - e[0]) / L, (w[1] - e[1]) / L); z = (w[0] - u[0] * 3.4, w[1] - u[1] * 3.4); f.limb([s, ((s[0] + e[0]) / 2 - .06 * (e[1] - s[1]), (s[1] + e[1]) / 2 + .06 * (e[0] - s[0])), e, ((e[0] + z[0]) / 2, (e[1] + z[1]) / 2 + .6), z], (6.4, 5.8, 5.2, 4.8, 4.8), SUIT, lo, lambda q, d: -.22 * ((np.abs(q - .42) < .02) | (np.abs(q - .50) < .02)), n=48)
        f.stroke([s, e, z], SUIT[2], .5); f.limb([z, (w[0] - u[0] * .4, w[1] - u[1] * .4)], (4.6, 4.2), COAL, .10, n=8); f.flat((np.abs(X - z[0] - u[0] * 2 + u[1] * 2.4) < 1) & (np.abs(Y - z[1] - u[1] * 2 - u[0] * 2.4) < 1), GOLD[3])
    def glove(w, a, lo, palm=0):                                      # four fingers and no patience
        c, s = math.cos(a), math.sin(a); Z = lambda *L: [(w[0] + u * c - v * s, w[1] + u * s + v * c) for u, v in L]
        f.form(Z((-1, -3.6), (4, -4), (7.4, -2.6), (7.6, 2), (4, 4), (-1, 3.4)), COAL, 3, .14 + lo)
        if palm: [f.limb(Z((5, v), (10, v * 1.2 - .6), (14.4 - abs(v) * .8, v * 1.3 - 2.4)), (1.7, 1.4, .5), COAL, .18 + lo, n=12) for v in (2.6, 0, -2.6)]; f.limb(Z((2, -3), (4.4, -7), (8, -8.4)), (1.6, 1.3, .5), COAL, .18 + lo, n=12)
        else: [f.stroke(Z((3, v), (7.4, v)), COAL[0], .5) for v in (-1.4, 1.2)]; f.stroke(Z((1, -3), (6, -3.2)), COAL[4], .5)
    def ledgerarm():
        w = at(p['w1']); a, o, bx, by = p['book']; sleeve((-14 + p['sh'], -76), p['e1'], w, .02); glove(w, math.pi + a * .6 if o > .25 else math.pi + a, 0, o > .25)
        if o > -1: b = (w[0] - 6 * math.cos(a * .6) + bx, w[1] - 5 + by) if o > .25 else (w[0] - 9 * math.cos(a) + bx, w[1] - 9 * math.sin(a) + by); q = ledger(b, a, o, p['silk']); (o <= .25) and glove(w, math.pi + a, 0); return q
    if not p['bf']: ledgerarm()
    # the coat: shoulders like a ledge, two rows of buttons, not one wrinkle too many
    J = [(-9, -80.6), (-21 + p['sh'], -81.6, 1), (-19.6 + p['sh'], -74), (-13, -64), (-12, -55), (-15, -44, 1), (-8, -42.6), (0, -45, 1), (4, -47), (12, -44), (17, -46, 1), (15, -56), (18, -67), (25, -75), (27.4, -82.6, 1), (12, -81.4), (3, -84)]
    m = f.form(P(*J), SUIT, 9, .05)
    for x0, x1, x2 in ((-14, -9, -11.6), (12, 9, 11), (18, 12.4, 14)): f.stroke(P((x0, -74), (x1, -58), (x2, -46)), SUIT[2], .5, m)
    f.stroke(P((-4, -61), (-1.6, -54), (0, -46)), SUIT[1], .8, m); f.stroke(P((14, -70), (12.4, -60), (14, -48)), SUIT[1], .7, m); f.stroke(P((-15, -55), (-3, -57)), SUIT[2], .5, m)
    f.flat(poly(P((-8, -84), (4, -84), (-3.6, -61))), COAL[1]); f.stroke(P((-6, -80), (-4.4, -68)), COAL[2], .6)
    f.form(P((-5.6, -82), (-1.6, -82), (-1.8, -78.6), (.4, -66), (-2.8, -61.4, 1), (-5.8, -66), (-4.6, -78.6)), SILK, 2, .08); f.stroke(P((-4.6, -78.4), (-1.8, -78.6)), SILK[0], .6)
    f.slab(P((-8, -84), (-16, -76.4), (-12, -74), (-13.4, -71.4), (-3.4, -59.6), (-5, -68)), COAL, .52, .3); f.slab(P((3, -85), (12, -77), (7.6, -74.6), (9, -71.6), (-3, -59.4), (.8, -70)), COAL, .44, .3); f.stroke(P((-15, -76), (-8, -83)), COAL[4], .5); f.stroke(P((4, -83.6), (11.4, -77)), COAL[3], .5)
    for x, y in ((-9.6, -56), (.6, -56), (-10, -50), (1.4, -50)): q = at((x, y)); f.orb(q[0], q[1], 1.5, 1.5, GOLD, .24, line=SUIT[1])
    f.slab(P((11, -69), (17, -69.6), (15.6, -73.6), (13.4, -71), (11.6, -73)), SILK, .7)
    # what hangs from her belt: the frame, the wires, and four souls on each
    def abacus():
        a, w = at((9, -53)), p['ab']; o = (a[0] + 7 + 5 * w, a[1] + 7); Z = lambda *L: [(o[0] + u * math.cos(w * .3) + v * math.sin(w * .3), o[1] - u * math.sin(w * .3) + v * math.cos(w * .3)) for u, v in L]
        for u in (-8, 9): f.stroke([a, Z((u, 0))[0]], GOLD[2], .5)
        f.slab(Z((-10, 0), (11, 0), (11, 18), (-10, 18)), COAL, .12)
        for r in range(3):
            y = 4 + 5 * r; f.stroke(Z((-9, y), (10, y)), GOLD[1], .4)
            for n in range(4): k = (p['tally'] + r * 1.7) % 4.; u = -6.6 + 3.7 * n + (3.4 if n >= 4 - k else 0); q = Z((u, y))[0]; f.orb(q[0], q[1], 1.9, 2.1, PAPER, .10); f.glow(np.where(np.abs(X - q[0]) + np.abs(Y - q[1]) < 1.6, .5 + .3 * p['glow'], 0), SOUL)
        for A, B in (((-10, 0), (11, 0)), ((-10, 18), (11, 18)), ((-10, 0), (-10, 18)), ((11, 0), (11, 18))): f.limb(Z(A, B), (1.5, 1.5), GOLD, .10, n=20)
    abacus()
    # head: everything pulled back until it hurts
    hd = about((0, -86), p['head'][2], p['head'][:2]); K = lambda *L: P(*[hd(q) for q in L]); j = p['jaw'] * 4
    f.limb([at((1, -80)), K((-1, -91))[0]], (4.8, 4.4), SKIN, -.20, n=14); f.form(P((-10, -84), (-7, -89.6, 1), (-3, -84.4), (3, -90, 1), (8, -85), (3, -80), (-6, -80)), COAL, 3, .12)
    f.limb(K((22, -121), (12, -113)), (1.5, 1.4), SILK, .10, n=14); f.form(K((3, -110), (6, -118), (13, -120), (19, -115), (18, -107), (10, -103)), COAL, 5, .12); f.stroke(K((7, -116), (13, -116.6), (16, -111), (12, -107)), COAL[3], .7); f.stroke(K((8, -112), (12, -113), (13, -110)), COAL[3], .6); f.limb(K((12, -113), (5, -107), (2, -104)), (1.4, 1.3, .5), GOLD, .16, n=16)
    f.limb(K((-1, -111), (3., -118), (1, -125), (-4.6, -128.6)), (3., 2.6, 1.9, .5), SUIT, -.12, lambda q, d: -.25 * (np.abs((q * 5) % 1 - .5) > .36), n=40)
    if j > .3: f.form(K((-15.6, -93), (-15, -88 + j), (-9.6, -84 + j), (-3, -86.4 + j * .7), (2, -92)), SKIN, 4, -.03); f.flat(ring(K((-14.6, -93), (-13, -88.6 + j), (-8, -87.4 + j * .8), (-4, -92))), SKIN[0])
    h = f.form(K((-14.6, -109), (-16.6, -101), (-15.6, -94), (-13, -88.6), (-9.8, -84.6, 1), (-4.6, -88), (3., -95), (5.6, -103), (2, -110), (-6, -113)) if j <= .3 else K((-14.6, -109), (-17, -101), (-17, -94.4), (-12, -91.6), (-6, -91.6), (0, -91), (4, -94), (5.6, -102), (2, -110), (-6, -113)), SKIN, 7, .06)
    f.stroke(K((-1.6, -96), (-3.4, -92), (-7, -89.4)), SKIN[1], .7, h); f.stroke(K((-2.6, -97), (.6, -98)), SKIN[1], .5, h); f.form(K((3, -97), (4, -102.4), (13.6, -106.4, 1), (9.6, -98.6), (5, -94.6)), SKIN, 3, .08); f.stroke(K((5, -99), (10, -103.4)), SKIN[1], .7); q = K((5, -92.4))[0]; f.orb(q[0], q[1] + 1, 1.5, 2., GOLD, .3)
    for e, w, s in ((-13.6, 2.7, .62), (-5.6, 3.7, -.5)):
        q = K((e, -100))[0]; f.flat((np.hypot((X - q[0]) / (w + 1.), (Y - q[1]) / 3.) < 1) & h, SKIN[0]); f.eye(q[0], q[1] + .3, w, 2.9, SOUL, p['eyes'], s * (1 + .4 * p['brow']) + p['head'][2] * .7, COAL[0], look=(-.8, .3), cut=h); f.flat((np.abs(X - q[0] + .9) < .6) & (np.abs(Y - q[1] - .4) < 1.5 * p['eyes']) & h & (p['eyes'] > .3), COAL[0])
    if j <= .3: f.form(K((-15, -91), (-13, -92.2), (-11.4, -91.4), (-9.6, -92), (-6, -91.6), (-9, -89), (-12.6, -88.8)), SILK, 2, -.16, line=SKIN[1]); f.stroke(K((-14.6, -90.8), (-10.4, -90.4), (-6, -91.6), (-4.4, -93)), SKIN[0], .55); q = K((-7.4, -90.2))[0]; f.flat((np.abs(X - q[0]) < .8) & (np.abs(Y - q[1]) < 1.1), SUIT[4])
    else: f.teeth(K((-15, -92.4))[0], K((-4.4, -91.6))[0], 5, 1.9, SUIT, .95)
    f.form(K((-14.4, -102), (-18, -98), (-21, -94.4, 1), (-16.4, -93.4), (-13.4, -95.6)), SKIN, 2, .16); f.stroke(K((-13.6, -96), (-15.4, -94.6)), SKIN[1], .5)
    for e, y, u, v in ((-2.4, -101.6, .6, -103.8), (-1.8, -100.6, 1.6, -101.8), (-16, -101.4, -18, -102.6)): f.stroke(K((e, y), (u, v)), COAL[0], .55)
    q = K((-3.6, -91))[0]; f.flat((np.abs(X - q[0]) < .6) & (np.abs(Y - q[1]) < .6), COAL[0])
    b = 1.8 * p['brow']; f.stroke(K((-17, -105.6 - b * .3), (-12.6, -103.4 + b)), COAL[0], .9); f.stroke(K((-9.6, -103.4 + b), (-4, -106.2), (.4, -105.2 - b * .3)), COAL[0], 1.)
    f.form(K((-15.4, -106, 1), (-15, -111), (-9, -116), (1, -116), (8, -111), (9, -103), (6, -99, 1), (4.6, -104), (0, -108.4), (-6, -108.6), (-10.4, -104.6, 1), (-12.6, -108)), COAL, 5, .10)
    for A in (((-12, -110), (-6, -113.6), (4, -112)), ((-8, -108.6), (-1, -111), (6, -107)), ((-11, -112.4), (-4, -115), (4, -114.4))): f.stroke(K(*A), COAL[3], .55)
    f.stroke(K((-8, -114.4), (-2, -115.2)), COAL[4], .7); f.limb(K((-9.6, -110), (-14, -117), (-13, -125), (-7.4, -129.6)), (3.2, 2.8, 2.1, .5), SUIT, .06, lambda q, d: -.25 * (np.abs((q * 5) % 1 - .5) > .36), n=40)
    if not p['shades']:                                               # half-moons: over them she looks at you, through them she reads you
        for e, w in ((-13.8, 3.7), (-5.4, 4.6)): f.stroke(K((e - w, -98.6), (e - w * .8, -95.8), (e, -94.6), (e + w * .8, -95.8), (e + w, -98.6), (e, -98.2), (e - w, -98.6)), GOLD[2], .5)
        f.stroke(K((-.8, -98.6), (4, -99.6)), GOLD[2], .5); f.stroke(K((1, -98), (2.4, -90), (7, -88), (8, -96)), GOLD[1], .45)
    # the arm of the umbrella, and the one of the ledger, that goes last because it is what she came for
    if p['front'] and not p['um2']: brolly(hand2, p['ax'], p['op'], p['spin'], p['grip'], p['R'], p['long'])
    if p['um2'] and not p['suck']: O = p['um2']; brolly(F(*O[0]), *O[1:])
    sleeve((20, -76), p['e2'], hand2, -.02); a = math.atan2(-p['ax'][1], -p['ax'][0]); glove((hand2[0] + 3 * math.cos(a + 1.57), hand2[1] + 3 * math.sin(a + 1.57)), a - 1.57, -.04)
    q = ledgerarm() if p['bf'] else None
    if q and p['book'][1] > .25 and p['glow'] > .02: souls(q[0], q[1], p['glow'])
    f.p = p
    if p['suck']: genie(f, p['suck'], CX + p['x'], CX + fl['book'][0], GROUND + fl['book'][1] - 4); O = p['um2']; O and brolly(F(*O[0]), *O[1:])
    if fl and fl.get('book'): b = fl['book']; q = ledger(F(*b[:2]), b[2], b[3], fl.get('silk')); p['glow'] > .02 and souls(q[0], q[1], p['glow'])
    if p['shades']: glasses(f, F(*p['shades'][:2]), p['shades'][2])
    for x, y, a in p['sheets']:                                       # receipts
        o = F(x, min(-3, y)); c, s = math.cos(a), math.sin(a); f.form([(o[0] + u * c - v * s, min(GROUND + .5, o[1] + u * s + v * c), 1) for u, v in ((-4, -5), (4, -5.6), (4.6, 5), (-3.4, 5.4))], PAPER, 2, .14); [f.stroke([(o[0] - 2.4 * c - v * s, o[1] - 2.4 * s + v * c), (o[0] + 2.4 * c - v * s, o[1] + 2.4 * s + v * c)], PAPER[0], .4) for v in (-2.4, 0, 2.4)]
    return f
def glasses(f, o, a):
    for u, w in ((-4.4, 3.8), (4.4, 3.8)): c = (o[0] + u * math.cos(a), o[1] + u * math.sin(a)); d = np.hypot(X - c[0], Y - c[1]); f.flat((np.abs(d - w) < .7) & (Y > c[1] - 1), GOLD[2]); f.flat((np.abs(Y - c[1] + 1) < .6) & (np.abs(X - c[0]) < w), GOLD[2])
def genie(f, k, cx, bx, by):                                         # what is owed goes back into the book, feet first
    h = np.clip(by - Y, 0, 400); q = np.clip(h / 125, 0, 1); q = q * q * (3 - 2 * q); wd = np.clip((h / (30 + 105 * k)) ** .75, .07, 1); xs = cx + (X - (bx + (cx - bx) * q)) / wd; ys = Y - 150 * k - 4
    a, b = np.clip(ys.astype(int), 0, H - 1), np.clip(xs.astype(int), 0, W - 1); ok = (ys >= 0) & (xs >= 0) & (xs < W) & (Y < by)
    for n in ('solid', 'lit', 'norim'): z = getattr(f, n); z[:] = z[a, b] & ok
    f.rgb[:] = f.rgb[a, b]; f.light[:] = f.light[a, b]; f.lit &= f.solid
def behind(f, draw):                                                # light at her back
    k, l, c = f.solid.copy(), f.lit.copy(), f.light.copy(); draw(); f.lit = np.where(k, l, f.lit); f.light[k] = c[k]
def idle(i):
    t, b, l, l2, l3 = sway(i); tap = {3: .4, 4: 1., 5: .2, 13: .4, 14: 1., 15: .2}.get(i, 0.); over = {18: .5, 19: 1., 20: 1., 21: 1., 22: .5}.get(i, 0.)          # with the tail she keeps the count; over the glasses she keeps you
    return figure(t=t, spin=t, sq=1 + .010 * b, lean=-.5 * l, head=(-.4 * l2 - 1.4 * over, .4 * l2 + 1.6 * over, .02 * l2 - .10 * over), ax=(.26 + .03 * l2, -.56, -.79), um=(17, -62 - .6 * l), e2=(29 + .5 * b, -57 - .5 * l), e1=(-23 - .4 * b, -60 - .6 * l), w1=(-32, -67 - 1.0 * l2), silk=((0, 4), (-3 + .8 * l, 16), (3 + 1.6 * l2, 28), (-3 + 2.4 * l3, 40 - .5 * l2), (1 + 4. * l3, 50 - l2)), tail=((9, -47), (28, -30 + l), (47 - 6 * tap, -20 + 1.4 * l2 - 2 * tap), (55 + 1.4 * l2 - 14 * tap, -34 + l2 - 3 * tap), (46 + 3 * l3 - 17 * tap, -46 + l3 + 7 * tap)),
        tally=2. if 5 <= i < 15 else 0., ab=.10 * l3 - .3 * tap, hem=1.4 * l3, eyes={9: .4, 10: .08, 11: .5}.get(i, .85 + .15 * over), brow=.25 + .5 * over, glow=.45 + .12 * l2)
AT = steps(BASE, None, dict(lean=4, sq=.98, head=(1, 1, .05), e1=(-24, -57), w1=(-27, -64), book=(.1, 0., 0, 0), silk=((0, 5), (6, 14), (4, 26), (10, 36), (8, 46)), brow=.7, ax=(.3, -.5, -.8), ab=.3, hem=-1, spin=.2, glow=0., t=.1), dict(x=3, lean=9, sq=.96, bf=0, head=(2, 1, .08), e1=(-28, -90), w1=(-20, -112), book=(1.1, 0., 0, 0), silk=((4, -6), (16, -14), (30, -6), (40, 8), (54, 8)), ax=(.4, -.42, -.8), brow=1., hem=-3, ab=.8, tail=((9, -47), (26, -26), (46, -20), (62, -28), (66, -42)), spin=.5, t=.2), dict(x=7, lean=15, sq=.93, wide=1.02, head=(2, 2, .12), e1=(-24, -98), w1=(-4, -124), book=(1.7, 0., 0, 0), silk=((2, -8), (18, -20), (36, -20), (50, -6), (66, 4), (82, -4), (90, -16)), ax=(.5, -.3, -.8), hem=-5, ab=1.1, brow=1.3, k1=(-14, -26), f1=(-22, -2), eyes=1., spin=.8, t=.3),
    dict(x=-13, lean=-12, sq=1.03, wide=.99, bf=1, head=(-1, -1, -.08), e1=(-36, -90), w1=(-51, -102), book=(-.5, 0., 0, 0), silk=((-4, -6), (4, -24), (-12, -42), (-40, -44), (-66, -26), (-80, -2)), ax=(.55, -.5, -.68), hem=5, ab=-1., jaw=.5, k1=(-28, -30), f1=(-36, -5), k2=(14, -24), f2=(24, 0), tail=((9, -47), (28, -38), (48, -40), (62, -50), (74, -44)), spin=1.4, t=.5), dict(x=-22, lean=-20, sq=.93, wide=1.03, head=(-2, 2, -.14), e1=(-34, -74), w1=(-54, -70), book=(.15, 0., 0, 0), silk=((-10, 0), (-26, -7), (-46, 3), (-66, -4), (-88, 3), (-104, -1)), ax=(.6, -.42, -.68), hem=8, ab=-1.3, jaw=.8, k1=(-24, -25), f1=(-32, 0), k2=(16, -25), f2=(32, 0), eyes=1.05, spin=2., t=.6), dict(lean=-18, w1=(-52, -68), silk=((-10, 0), (-24, -12), (-40, 0), (-56, -13), (-74, -2), (-84, -16)), jaw=.5, hem=5, ab=-.5, t=.7),
    dict(x=-14, lean=-9, sq=.97, wide=1.01, head=(-1, 1, -.06), e1=(-30, -64), w1=(-42, -62), book=(.05, 0., 0, 0), silk=((-4, 5), (-14, 14), (-28, 12), (-36, 26), (-50, 34)), ax=(.36, -.52, -.78), hem=0, ab=.6, jaw=0., brow=.6, k1=(-16, -24), f1=(-24, 0), k2=(14, -24), f2=(24, 0), tail=TAILY, spin=2.4, t=.8), dict(x=-5, lean=-2, sq=.99, wide=1., head=(0, 0, 0), e1=(-25, -60), w1=(-35, -65), book=(0, .7, 0, 0), silk=((0, 4), (-7, 16), (-8, 28), (-18, 38), (-20, 50)), glow=.2, hem=-1.5, ab=-.4, k1=(-10, -24), f1=(-15, 0), k2=(9, -24), f2=(14, -2), spin=2.8, t=.9), dict(x=0, lean=0, sq=1., e1=(-23, -60), w1=(-32, -67), book=(0, 1., 0, 0), silk=((0, 4), (-2, 16), (6, 28), (2, 40), (8, 50)), ax=BASE['ax'], glow=.4, hem=.6, ab=.2, f1=(-13, 0), k2=(8, -24), f2=(9, 0), brow=.3, spin=3., t=1.))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 5:
        c = (CX - 186, GROUND - 55); f.glow(np.where(f.solid, 0, blast(c[0], c[1], 25, 1.15, 6, .8)), SOUL)
        for a in range(6): u = a * tau / 6 + .3; f.glow(np.clip(1.1 - tube([(c[0] + 14 * math.cos(u), c[1] + 12 * math.sin(u)), (c[0] + 38 * math.cos(u), c[1] + 32 * math.sin(u))], (2.2, .5), 20)[3] * .6, 0, 1) * (~f.solid), SOUL)
        behind(f, lambda: [sweep(f, CX - 62, GROUND - 48, 92 - 7 * k, 5.1, 3.5, 5., .8 - .2 * k, SILK + [PAPER[2]], .75) for k in range(2)])
    if i == 4: behind(f, lambda: [sweep(f, CX - 26, GROUND - 82, 76 - 6 * k, 6.0, 4.0, 5., .75 - .2 * k, SILK + [PAPER[2]]) for k in range(2)])
    if i == 6: sparks(f, [(CX - 180 + 30 * math.cos(a * 1.4), GROUND - 58 + 26 * math.sin(a * 2.), 1.2 if a % 2 else .8) for a in range(9)], SOUL)
    return f
SHY = dict(front=1, um=(-12., -62.), ax=(-.88, -.14, .45), grip=36., R=60., e2=(8., -56.), bf=0, book=(0., 0., 4., 6.), e1=(-20., -58.), w1=(-22., -52.), silk=None, glow=0.)
CT = steps(BASE, None, dict(sq=.98, lean=2, head=(0, 1, .03), book=(0, .5, 0, 0), glow=.2, um=(17, -68), ax=(.1, -.7, -.6), e2=(29, -62), spin=.4, brow=.6, t=.1), dict(sq=.97, lean=3, book=(0, 0., 2, 3), e1=(-22, -58), w1=(-26, -58), silk=((0, 5), (3, 16), (0, 26), (4, 36)), um=(9, -80), ax=(-.3, -.86, -.2), op=.8, e2=(26, -72), grip=46, spin=.8, hem=-2, t=.2), dict(SHY, op=.85, ax=(-.7, -.6, .38), um=(-6, -68), e2=(14, -62), sq=.95, lean=2, head=(1, 2, .04), spin=1.2, t=.3), dict(SHY, op=1., sq=.94, lean=4, wide=1.02, head=(2, 3, .10), eyes=1.05, brow=1.1, jaw=.3, spin=1.5, hem=2, tail=((9, -47), (28, -26), (44, -36), (40, -56), (52, -66)), t=.4), dict(sq=.955, head=(2, 1, .04), jaw=.7, um=(-12, -63), ab=.5, t=.5), dict(sq=.935, head=(2, 3, .12), jaw=.35, um=(-12, -61), ab=-.5, t=.6), dict(sq=.96, head=(2, 0, .05), jaw=.75, um=(-12, -63), ab=.5, t=.7), dict(sq=.94, head=(2, 3, .10), jaw=.3, um=(-12, -62), ab=-.4, t=.8),
    dict(jaw=0., op=.8, front=0, ax=(.05, -.95, .15), um=(17, -84), grip=44, R=54., e2=(29, -72), sq=.97, lean=1, head=(1, 1, .02), brow=.6, spin=2.2, ab=.2, hem=0, t=.86), dict(front=0, bf=1, op=1., um=(17, -66), ax=(.14, -.64, -.7), R=51., grip=56., e2=(29, -61), book=(0, .7, 0, 0), e1=(-23, -59), w1=(-31, -65), silk=((0, 4), (0, 16), (5, 27), (1, 38), (5, 48)), glow=.25, sq=.99, lean=0, head=(0, 0, 0), eyes=.9, brow=.3, tail=TAILY, spin=2.6, t=.94), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i]); k = {4: .6, 5: 1., 6: .9, 7: 1., 8: .6}.get(i, 0.)
    if k:                                                            # and behind the skin of the umbrella, something else is laughing too
        p = f.p; n = math.sqrt(sum(v * v for v in p['ax'])); c = (CX + p['um'][0] + 4 + p['ax'][0] / n * p['grip'] + 13, GROUND + p['um'][1] * p['sq'] + p['ax'][1] / n * p['grip'] - 2)
        for x, w, s in ((-9, 6.4, .6), (10, 7.4, -.5)): f.eye(c[0] + x, c[1] - 10, w, 6.4, SOUL, k, s, COAL[0], look=(-1, 1))
        L = [(c[0] - 17, c[1] + 6), (c[0] - 6, c[1] + 13 + 3 * k), (c[0] + 8, c[1] + 13 + 3 * k), (c[0] + 21, c[1] + 3), (c[0] + 8, c[1] + 7), (c[0] - 5, c[1] + 8)]; m = ring(L) & f.solid; f.glow(np.where(m, (.55 + .3 * (np.abs((X - c[0]) % 5 - 2.5) > .8)) * k, 0), SOUL); f.flat(m & (np.abs((X - c[0]) % 5 - 2.5) < .5), COAL[0])
        def ring_():
            for q in range(9): a = q * tau / 9 + i * .5; x, y = CX - 14 + 72 * math.cos(a), GROUND - 58 + 60 * math.sin(a); f.glow(tongue(x, y + 6, 15 * k, 4.2, 6 * math.sin(a), i * .2 + q * .3, -5 * math.sin(a)) * (Y < GROUND - 1) * (~f.solid), SOUL)
        behind(f, ring_)
    return f
FLY = dict(um=(17., -117.), ax=(-.10, -1., .20), e2=(27., -97.), grip=33., R=66., op=1., front=0)
BT = steps(BASE, None, dict(sq=.95, lean=4, book=(0, 0., 0, 2), w1=(-28, -60), e1=(-24, -57), silk=((0, 5), (3, 16), (0, 28), (5, 40)), op=.7, ax=(.5, -.2, -.6), um=(20, -58), brow=.8, glow=0., spin=.2, t=.08), dict(front=1, x=4, sq=.87, wide=1.03, lean=9, head=(1, 3, .08), op=.06, um=(24, -54), e2=(35, -62), ax=(.60, .62, .1), grip=45, R=46., silk=((0, 5), (6, 14), (6, 24), (14, 32)), hem=-3, brow=1.1, k1=(-14, -25), k2=(5, -26), t=.16), dict(x=9, sq=.76, wide=1.06, lean=14, head=(2, 5, .12), um=(30, -46), ax=(.7, .5, .1), hem=-6, ab=.8, eyes=1.05, brow=1.4, k1=(-19, -26), k2=(2, -27), tail=((9, -47), (28, -22), (48, -14), (62, -24), (58, -38)), t=.24),
    dict(FLY, x=-6, y=20, sq=1.06, wide=.97, lean=-6, head=(-1, -2, -.05), op=.45, k1=(-6, -22), f1=(-4, 2), k2=(10, -22), f2=(16, 2), w1=(-34, -58), e1=(-27, -66), silk=((0, 5), (8, 18), (4, 32), (12, 46)), hem=-5, ab=-.6, tail=((9, -47), (22, -26), (24, -6), (32, 10), (26, 22)), t=.34), dict(FLY, x=-30, y=36, sq=1.03, lean=-4, head=(-1, 0, -.12), book=(0, 0., 0, 2), k1=(-13, -27), f1=(0, -8), k2=(6, -24), f2=(16, 1), hem=13, ab=.8, spin=.5, silk=((0, 5), (8, 14), (20, 16), (30, 26), (42, 24)), tail=((9, -47), (26, -32), (42, -24), (54, -32), (66, -26)), t=.42), dict(x=-62, y=37, spin=1., lean=-9, head=(-2, 2, -.2), k1=(-14, -28), f1=(-3, -10), hem=16, jaw=.5, silk=((0, 5), (10, 10), (22, 6), (34, 14), (46, 8)), t=.5),
    dict(x=-78, y=20, lean=-26, sq=.98, front=1, op=.05, um=(-24, -62), e2=(-2, -76), ax=(-.60, .80, .1), grip=46, R=46., long=8., head=(-2, 1, -.18), w1=(-10, -90), e1=(-26, -88), bf=0, book=(1.2, 0., 0, 0), silk=((4, -4), (14, -16), (26, -16), (36, -28), (48, -26)), k1=(-6, -28), f1=(10, -12), k2=(16, -30), f2=(34, -20), hem=14, ab=1., jaw=.8, tail=((9, -47), (30, -44), (48, -52), (62, -48), (74, -58)), t=.56), dict(x=-86, y=0, lean=-18, sq=.80, wide=1.06, um=(-22, -60), e2=(-2, -68), ax=(-.52, .85, .1), grip=46, head=(-3, 2, -.12), w1=(6, -114), e1=(-14, -106), k1=(-28, -26), f1=(-24, 0), k2=(14, -20), f2=(32, 0), hem=4, silk=((4, -4), (10, -18), (4, -30), (16, -42), (12, -54)), eyes=1.15, t=.62),
    dict(lean=-12, sq=.86, bf=1, e1=(-26, -84), w1=(-34, -98), book=(-.1, 1., 0, 0), glow=1.1, silk=((0, 4), (-6, 14), (0, 26), (-8, 36)), head=(-1, 1, -.02), jaw=.7, hem=1, tail=((9, -47), (28, -34), (44, -22), (56, -34), (50, -48)), t=.7), dict(lean=-10, sq=.88, w1=(-34, -101), glow=1.3, jaw=.4, silk=((0, 4), (-3, 15), (3, 27), (-3, 38)), t=.78), dict(x=-58, lean=-2, sq=.95, wide=1.01, op=.05, um=(4, -58), e2=(23, -60), ax=(-.62, .78, .1), grip=46, w1=(-32, -74), e1=(-24, -64), glow=.8, jaw=0., brow=.6, eyes=.95, k1=(-14, -25), f1=(-22, -3), k2=(12, -24), f2=(20, 0), hem=-2, tail=TAILY, head=(0, 0, 0), t=.86), dict(front=0, x=-24, lean=2, sq=.98, wide=1., op=.5, um=(17, -66), e2=(29, -61), ax=(.3, -.75, -.5), grip=52, R=51., long=20., w1=(-32, -68), glow=.6, k1=(-10, -25), f1=(-8, 0), k2=(5, -25), f2=(2, -4), hem=-3, t=.93), dict(x=-5, lean=0, sq=1., op=1., um=(17, -62), e2=(29, -57), ax=BASE['ax'], grip=58., w1=(-32, -67), e1=(-23, -60), silk=SILKY, glow=.5, k1=(-11, -24), f1=(-15, 0), k2=(8, -24), f2=(10, 0), hem=0, ab=0, brow=.3, eyes=.88, t=.98))
def heavy(i):
    f = idle(0) if i == 0 else figure(**BT[i]); c = (CX - 142, GROUND)
    if i == 3: dust(f, CX + 8, GROUND - 1, 6, 30, .7, 2)
    if i == 4: dust(f, CX + 4, GROUND - 1, 9, 44, 1., 3)
    if i in (5, 6): sparks(f, [(CX - 20 - 32 * (i - 5) + 60 * math.cos(a * 1.7), GROUND - 60 - 46 * math.sin(a * 2.3), 1.2 if a % 2 else .8) for a in range(9)], SOUL)
    if i == 7: behind(f, lambda: [f.glow(np.clip(1 - tube([(CX - 40 + 12 * k, GROUND - 176 + 8 * k), (CX - 72 + 10 * k, GROUND - 120 + 6 * k), (CX - 108 + 9 * k, GROUND - 66 + 5 * k)], (1., 3.4), 150)[3], 0, 1) * (.95 - .2 * abs(k - 1)), SOUL) for k in range(4)])
    if i == 8: behind(f, lambda: f.glow(blast(c[0], c[1] - 16, 56, 1.2, 4, 1.05) * (Y < GROUND), SOUL)); dust(f, c[0], GROUND - 1, 12, 74, 1.15, 5); [f.glow(np.clip(1.2 - tube([(c[0], c[1] - 4), (c[0] + 62 * math.cos(a), c[1] - 4 + 70 * math.sin(a))], (3., .8), 90)[3] * .8, 0, 1) * (~f.solid), SOUL) for a in (3.5, 4.0, 4.6, 5.2)]
    if i in (9, 10):                                                 # paid in advance: it all goes up into the page
        q = f.p; b = (CX + q['x'] - 46, GROUND - 92); r = i - 9
        def draw():
            f.glow(blast(c[0], c[1] - 6, 30 - 8 * r, .75 - .3 * r, 9 + i, .6) * (Y < GROUND), SOUL)
            for n in range(5):
                u = ((n * .37 + r * .3) % 1); x0 = c[0] - 40 + 22 * n; L = [(x0, GROUND - 6), (x0 - 14 * math.cos(n), GROUND - 50 - 8 * n), (b[0] - 26 + 12 * n, b[1] - 24), (b[0] + 1, b[1])]; f.glow(np.clip(1 - tube(L, (1.2, 1.6, 2.2, 1.4), 170)[3], 0, 1) * (.75 - .15 * r), SOUL); s = curve(L, .25 + .6 * u); f.glow(np.clip(1.15 - np.hypot(X - s[0], Y - s[1]) / 5., 0, 1), SOUL)
        behind(f, draw)
    if i == 9: dust(f, c[0], GROUND - 1, 9, 84, .7, 5)
    return f
def slips(k): return tuple((x * k - 26, -72 + y * k + 52 * k * k, r + 3 * k) for x, y, r in ((-46, -50, .3), (-20, -74, 1.2), (-70, -22, 2.), (14, -84, .7)))
HT = steps(BASE, dict(x=8, lean=14, sq=.98, head=(4, -2, .30), jaw=.9, eyes=1.1, brow=-1., um=(22, -74), e2=(34, -68), ax=(.5, -.62, -.6), op=1.1, spin=.3, e1=(-26, -78), w1=(-38, -92), book=(-.6, .8, 0, 0), silk=((0, 4), (-14, 8), (-24, 0), (-38, 4), (-48, -6)), glow=0., hem=5, ab=-1.2, k1=(-14, -26), f1=(-24, -6), sheets=slips(.3), tail=((9, -47), (26, -36), (36, -18), (52, -14), (64, -24)), t=.1), dict(x=16, lean=20, sq=.94, head=(6, 0, .42), eyes=.25, um=(24, -78), op=1.5, ax=(.6, -.6, -.52), e1=(-24, -84), w1=(-38, -104), k1=(-16, -28), f1=(-30, -12), hem=8, sheets=slips(.62), t=.2), dict(x=12, lean=8, sq=.95, head=(2, 2, .10), jaw=.3, eyes=.6, brow=.2, um=(18, -64), e2=(30, -58), op=1.3, ax=(.4, -.55, -.7), e1=(-24, -64), w1=(-34, -74), book=(-.2, .9, 0, 0), silk=((0, 4), (-8, 14), (-6, 26), (-16, 36), (-14, 48)), k1=(-14, -24), f1=(-24, 0), hem=-3, ab=.7, sheets=slips(.98), t=.4), dict(x=7, lean=0, sq=.97, head=(-1, 2, -.06), jaw=0., eyes=.95, brow=1.2, op=1., um=(17, -61), e2=(29, -56), ax=(.22, -.56, -.8), e1=(-23, -59), w1=(-32, -66), book=(0, 1, 0, 0), silk=SILKY, f1=(-19, 0), k1=(-13, -24), hem=1, ab=-.3, sheets=slips(1.28), tail=TAILY, t=.6), dict(x=2, sq=.99, head=(0, 1, -.02), brow=.9, f1=(-15, 0), k1=(-11, -24), glow=.3, ab=.1, hem=0, sheets=tuple((x, -2.4, r) for x, _, r in slips(1.42)[1:3]), t=.8), dict(x=0, sq=1., head=(0, 0, 0), brow=.5, f1=(-13, 0), k1=(-10, -24), glow=.4, ab=0, sheets=(), t=.95), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
BK = -46.
UA = (.42, -.20, -.88)
def debt(b, o=1., silk=((0, 5), (-12, 7), (-22, 7), (-34, 7), (-44, 7))): return dict(book=(BK, b, 0., o), silk=silk)
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=10, lean=4, sq=.98, head=(0, 1, -.08), jaw=.5, eyes=1.2, brow=-1., book=(0, -2., 0, 0), e1=(-26, -64), w1=(-39, -58), floor=debt(-34., .9, ((0, 4), (4, -10), (-4, -22), (4, -34))), um=(18, -64), e2=(30, -58), op=1.2, ax=(.35, -.55, -.7), f1=(-22, 0), k1=(-14, -24), hem=2, glow=.3, sheets=slips(1.1), t=.3), dict(floor=debt(-7.5), glow=1.5, lean=9, head=(1, 0, -.02), jaw=.9, eyes=1.25, w1=(-36, -84), e1=(-28, -74), op=1., um=(20, -66), sheets=(), hem=-3, tail=((9, -47), (28, -34), (42, -20), (56, -26), (62, -40)), t=.4), dict(x=9, glow=1.9, lean=15, sq=.96, head=(2, -1, .10), jaw=1.1, w1=(-30, -96), e1=(-28, -82), um2=((46, -92), (.5, -.8, -.4), 1., .5, 40., 51.), um=(26, -82), e2=(32, -70), ax=(-.4, 1., 0), k1=(-16, -26), f1=(-26, -4), hem=-9, tail=((9, -47), (6, -28), (-8, -18), (-20, -10), (-30, -10)), t=.5),
    dict(x=4, lean=4, sq=1.05, wide=.96, head=(-1, -3, -.05), suck=.12, um2=((62, -84), (.6, -.66, -.6), 1., .8, 40., 51.), um=(24, -98), e2=(30, -82), w1=(-24, -104), e1=(-28, -88), t=.6), dict(suck=.38, um2=((72, -66), (.55, -.5, -.7), 1., 1.1, 40., 51.), t=.7), dict(suck=.66, um2=((76, -44), (.42, -.22, -.88), 1., 1.4, 40., 51.), t=.9),
    dict(new=1, body=0, floor=dict(debt(-7.5), um=((76, -42), UA, 1., 1.45, 40., 51.)), glow=1.1, shades=(BK + 2, -52, .5), t=1.), dict(floor=dict(debt(-7.5, .5), um=((76, -41), UA, 1., 1.5, 40., 51.)), glow=.6, shades=(BK + 1, -34, .1), t=1.1), dict(floor=dict(debt(-5.6, 0.), um=((76, -41), UA, 1., 1.5, 40., 51.)), glow=0., shades=(BK, -13.4, -.05), t=1.2))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i == 11: f.smoke([(CX + BK + 26 * math.cos(a * 1.3), GROUND - 6 - 5 * (a % 3), 4.4 - .5 * (a % 3), 1.) for a in range(8)], SMOKE, seed=4)
    f.gone = {11: .0, 12: .20, 13: .42, 14: .66, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 14), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, HEAVY_VOICE, LIGHT, BITS = 'countess', 'countess_bite', SOUL, SUIT
