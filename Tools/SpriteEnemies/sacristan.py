"""Sacristán Avaro: he hugs the collection box as if it were his, and holds out the other hand."""
import kit; CANVAS = kit.SMALL; kit.canvas(*CANVAS)
from kit import *
CLOTH = ramp('0c0a16', '1c182c', '322b48', '4e4468', '766a92'); WHITE = ramp('3a3350', '6f6684', 'a9a0b0', 'd8d0d0', 'f6f0e4'); SKIN = ramp('2e1a2a', '6a3f48', 'a8705c', 'd8a07a', 'f4cda0'); WOOD = ramp('1c0f16', '42261f', '744828', 'a8743a', 'd8a860'); GOLD = ramp('4a2410', 'a0621c', 'e0a030', 'ffdc6a', 'fffbd0'); HAIR = ramp('4a4458', '8a8494', 'c8c2c4', 'f4f0ea'); IRON = ramp('14141f', '363a4c', '6c7488', 'b0b8c4'); EYES = ramp('5a2a08', 'c8761a', 'ffc840', 'fff8c8')
PALETTE = CLOTH + WHITE + SKIN + WOOD + GOLD + HAIR + IRON
HEM = [(-18, -20), (-14, -17.5), (-10, -19), (-6, -16.5), (-2, -18), (2, -15.5), (6, -17.5), (10, -15.5), (14, -17.5), (18, -16), (22, -18.5), (26, -18), (29, -21)]
#  e, w: elbow and wrist of the arm that begs; lip: where the mouth of its sleeve hangs; ha: how the hand is turned; grab: 0 open palm, 1 it closes on the box. box: where the box is, its turn; lid: open
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., head=(0., 0., 0.), jaw=.1, eyes=.62, brow=0., e=(-21., -45.), w=(-35., -37.), lip=(3., 10.), ha=0., grab=0., box=(0., 0., 0.), lid=0., hem=0., keys=0., coins=(), toss=1, back=0)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], p['wide']); P = lambda *L: [at(q) for q in L]; hm = p['hem']; T = lambda q: (q[0] + hm * max(0, 1 + q[1] / 40) * (1 if len(q) < 4 else 0),) + tuple(q[1:]); D = lambda *L: [at(T(q)) for q in L]
    # cassock: one mass from the hunch to the hem, that drags behind him
    f.form(D((-9, -50), (-15, -38), (-15, -24), (-21, -9), (-24, -.5, 1), (-12, .5), (2, -.5), (16, .5), (33, -.5, 1), (29, -10), (27, -26), (27, -42), (22, -58), (10, -66), (-3, -62)), CLOTH, 13)
    for a, b, c, d in (((-10, -30), (-14, -15), (-17, -1), 1), ((-1, -26), (-3, -12), (-4, 0), 0), ((8, -28), (9, -13), (9, 0), 1), ((17, -32), (20, -15), (22, 0), 0)): f.stroke(D(a, b, c), CLOTH[d], 1.1); f.stroke([(x + 1.6, y) for x, y in D(a, b, c)], CLOTH[3], .6)
    f.form(P((-24, -.5), (-19, -6), (-12, -4), (-9, .5)), IRON, 3, -.1); f.form(P((3, .5), (6, -4), (13, -3), (14, .5)), IRON, 3, -.2)
    # the white surplice, short, with its lace
    f.form(D((-10, -51), (-15, -40), (-17, -28), *HEM, (28, -34), (25, -48), (17, -58), (4, -60)), WHITE, 9, .10, .04)
    for x0, y0, x1, y1 in ((-8, -42, -12, -21), (2, -44, 0, -20), (11, -46, 13, -20), (19, -48, 23, -21)): f.stroke(D((x0, y0), ((x0 + x1) / 2 + 1, (y0 + y1) / 2), (x1, y1)), WHITE[1], .9); f.stroke(D((x0 + 2, y0), ((x0 + x1) / 2 + 3, (y0 + y1) / 2), (x1 + 2, y1)), WHITE[4], .6)
    for q in HEM[1::2]: x, y = D(q)[0]; f.flat(np.hypot(X - x, Y - y + 2.4) < 1.1, WHITE[1])
    f.stroke(D(*[(x, y - 5.5) for x, y in HEM]), WHITE[1], .6)
    # little cape over the hunch
    f.form(P((-11, -56), (-16, -46), (-13, -39), (-3, -37), (8, -38), (19, -41), (28, -46), (26, -57), (18, -66), (7, -70), (-4, -65)), CLOTH, 9, .06); f.stroke(P((-14, -41), (-3, -38.6), (8, -39.6), (19, -42.6), (27, -47)), GOLD[1], .7)
    for a, b in (((6, -64), (10, -41)), ((15, -63), (20, -44)), ((-3, -60), (-3, -40))): f.stroke(P(a, ((a[0] + b[0]) / 2 + 1.6, (a[1] + b[1]) / 2), b), CLOTH[1], 1.); f.stroke(P((a[0] + 1.8, a[1]), ((a[0] + b[0]) / 2 + 3.2, (a[1] + b[1]) / 2), (b[0] + 1.4, b[1])), CLOTH[4], .55)
    # keys hanging from the belt: they always arrive late
    kx, ky = D((15, -14))[0]; kx += 3 * p['keys']; f.stroke([P((14, -22))[0][:2], (kx, ky)], IRON[2], .7)
    for a, b in ((-2.6, 1), (.4, 3), (3, .4)): x, y = kx + a, ky + b; z = 1.6 * p['keys']; f.stroke([(x, y), (x + .4 + z, y + 7)], GOLD[2], .8); f.flat(np.abs(np.hypot(X - x, Y - y + 1) - 1.9) < .7, GOLD[2]); f.flat((np.abs(X - x - 1.6 - z) < 1.1) & (np.abs(Y - y - 6) < .8), GOLD[1])
    def coffer():
        B = about((-1, -34), p['box'][2], p['box'][:2]); Q = lambda *L: P(*[B(q) for q in L])
        f.slab(Q((-14, -42), (-14, -27), (5, -24), (5, -39)), WOOD, .52, .16, .1); f.slab(Q((5, -39), (5, -24), (12, -27), (12, -41)), WOOD, .26)
        u = p['lid']; f.slab(Q((-14, -42), (5, -39), (12, -41), (-6, -44)), WOOD, .84 if u < .1 else .1)
        for x, y in ((-14, -42), (-5.4, -40.7), (3.2, -39.4)): f.slab(Q((x, y), (x, y + 15), (x + 2, y + 15.4), (x + 2, y + .4)), GOLD, .5)
        q = Q((-4.6, -32))[0]; f.flat((np.abs(X - q[0]) < 1.3) & (np.abs(Y - q[1]) < 1.7), WOOD[0])
        if u < .1: f.flat(ring(Q((-9, -42.4), (-3, -41.6), (-2, -42.2), (-8, -43))), WOOD[0])
        else:
            for k in range(6): q = Q((-10 + k * 3.6, -41.6 + .4 * k - (k % 2) * 1.6))[0]; f.orb(q[0], q[1], 2.4, 1.8, GOLD, .16)
            f.form(Q((-6, -44), (12, -41), (12 + 1 * u, -41 - 10 * u), (3, -47 - 11 * u), (-6 + 1 * u, -44 - 10 * u)), WOOD, 4, .1); q = Q((-2, -44))[0]; f.glow(np.clip(1 - np.hypot((X - q[0]) / 11, (Y - q[1] + 2) / 5), 0, 1) * .5 * u * (Y < q[1] + 1) * (~f.solid), EYES)
    arm = lambda: (f.form(P((14, -50), (21, -41), (19 + p['box'][0] * .4, -30 + p['box'][1] * .4), (9 + p['box'][0] * .8, -24 + p['box'][1]), (0 + p['box'][0], -24 + p['box'][1]), (-1 + p['box'][0], -29 + p['box'][1]), (6 + p['box'][0] * .7, -33 + p['box'][1] * .7), (8, -42)), CLOTH, 6, .04), f.stroke(P((17, -46), (15 + p['box'][0] * .3, -34 + p['box'][1] * .4), (5 + p['box'][0] * .8, -27 + p['box'][1])), CLOTH[1], .9),
        f.form(P(*[(q[0] + p['box'][0], q[1] + p['box'][1]) for q in ((1, -30), (-4, -31), (-8, -29.5), (-9, -27), (-5, -25.6), (0, -25))]), SKIN, 3, .08),
        [(f.stroke(P((-3.4 - k * .4 + p['box'][0], -30.4 + k * 1.5 + p['box'][1]), (-9 - k * .1 + p['box'][0], -30 + k * 1.45 + p['box'][1])), SKIN[4], .6), f.stroke(P((-3.6 + p['box'][0], -29.6 + k * 1.5 + p['box'][1]), (-8.6 + p['box'][0], -29.2 + k * 1.45 + p['box'][1])), SKIN[1], .45)) for k in range(4)])
    if not p['grab']: coffer(); arm()
    else: f.form(P((14, -50), (22, -42), (22, -31), (15, -24), (10, -26), (12, -33), (10, -42)), CLOTH, 5, -.04); f.form(P((9, -26), (15, -26), (14, -20), (9, -19)), SKIN, 2, -.05)
    # near sleeve: a wide bell that hangs, drawn from where elbow and wrist are written, and the hand
    def near():
        s0, e, w = (5., -53.) if p['back'] else (-6., -50.), p['e'], p['w']; u1 = math.hypot(e[0] - s0[0], e[1] - s0[1]) or 1; u2 = math.hypot(w[0] - e[0], w[1] - e[1]) or 1; n1 = (-(e[1] - s0[1]) / u1, (e[0] - s0[0]) / u1); n2 = (-(w[1] - e[1]) / u2, (w[0] - e[0]) / u2); L = p['lip']
        if p['grab']: coffer()
        v = lambda a, n, k: (a[0] + n[0] * k, a[1] + n[1] * k)
        f.form(P(v(s0, (0, -1), 5), v(((s0[0] + e[0]) / 2, (s0[1] + e[1]) / 2), n1, 5.4), v(e, n1, 4.6), v(w, n2, 3.6), v(w, n2, -2.4), (w[0] + L[0], w[1] + L[1]), (w[0] * .62 + e[0] * .38 + L[0], w[1] * .62 + e[1] * .38 + L[1]), v(e, n1, -7), v(s0, n1, -9), (14, -46) if p['back'] else (0, -44)), CLOTH, 7, .10)
        m = ((e[0] + w[0]) / 2, (e[1] + w[1]) / 2); f.stroke(P(s0, v(e, n1, -1.6), v(m, n2, -5)), CLOTH[1], 1.); f.stroke(P(v(s0, n1, 3), v(e, n1, 2.4), v(w, n2, 1)), CLOTH[4], .6)
        f.form(P(v(w, n2, 3.4), v(w, (n2[0] - n2[1], n2[1] + n2[0]), 1.6), (w[0] + L[0] - 1.6, w[1] + L[1]), (w[0] + L[0] + 1.4, w[1] + L[1] - .6), v(w, n2, -2)), WHITE, 2, .04)
        H_ = about((-35, -37), p['ha'], (w[0] + 35, w[1] + 37)); K = lambda *L: P(*[H_(q) for q in L])
        if p['grab']:
            f.form(K((-33, -40), (-39, -41.6), (-43, -39), (-42, -34.4), (-36, -33), (-33, -34)), SKIN, 3, .1)
            for k in range(4): f.stroke(K((-37.4 - k * 1.5, -40.6), (-37 - k * 1.5, -36.6)), SKIN[1], .5)
        else:
            f.form(K((-33.4, -39.6), (-41, -40.6), (-45, -39), (-44, -35.6), (-38, -34), (-33.6, -34.8)), SKIN, 3, .08)
            for A in (((-43, -39.6), (-49, -41), (-52.4, -45)), ((-44.4, -38.4), (-50.6, -38.4), (-55, -41.6)), ((-44.2, -36.8), (-50, -35.8), (-54.6, -38)), ((-39.6, -40), (-41, -45), (-39.6, -48.6))): f.limb(K(*A), (1.7, 1.35, .8), SKIN, .12, n=22, line=SKIN[1])
            if p['toss']: q = K((-45.6, -41.6))[0]; f.orb(q[0], q[1], 2.5, 1.5, GOLD, .2)
    if p['back']: near()
    # neck and head, that come out of the hunch like a vulture's
    hd = about((-3, -58), p['head'][2], p['head'][:2]); Q = lambda *L: P(*[hd(q) for q in L]); j = p['jaw']
    n0, n1, n2 = hd((-13, -60)), hd((-7, -57)), hd((-15, -53)); f.form(P((-3, -62), n0, n2, (-7, -49), (-1, -52)), SKIN, 5, -.16); f.form(P((-3, -57), (-11, -52), (-16, -49.4), (-13, -46), (-5, -46), (1, -52)), WHITE, 3, .04)
    f.form(Q((3, -70), (7, -66), (5, -60), (1, -57), (-3, -60)), HAIR, 3, -.08)
    if j > .2: f.form(Q((-20, -57), (-20 + j, -53 + 4 * j), (-14, -51 + 5 * j), (-7, -55 + 3 * j), (-6, -60)), SKIN, 4, -.05); f.flat(ring(Q((-19.6, -57), (-18, -54 + 3 * j), (-13, -53.6 + 3.6 * j), (-9, -57), (-14, -58.6))), SKIN[0])
    h = f.form(Q((-6, -79), (1, -75), (3, -67), (-2, -60), (-10, -55), (-18, -53.4), (-22, -56), (-21, -62), (-20, -70), (-14, -77)) if j <= .2 else Q((-6, -79), (1, -75), (3, -67), (-2, -60), (-9, -57), (-17, -56), (-22, -57), (-21, -62), (-20, -70), (-14, -77)), SKIN, 8, .05)
    f.form(Q((-19, -67), (-25, -64), (-30, -57), (-28, -55), (-23, -57), (-18, -60)), SKIN, 4, .10); f.stroke(Q((-28, -55.6), (-23, -57.4), (-19.6, -59.6)), SKIN[1], .7); q = Q((-25, -57.4))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < .9, SKIN[0])
    for e, w, s in ((-19.4, 2.5, .56), (-11.4, 3.4, -.4)): q = Q((e, -66))[0]; f.eye(*q, w, 2.7, EYES, p['eyes'], s * (1 + p['brow']), SKIN[0], cut=h)
    b = 2.2 * p['brow']; f.stroke(Q((-22, -70 - b * .3), (-18.4, -68.6 + b)), HAIR[3], 1.3); f.stroke(Q((-15.4, -68.6 + b), (-10, -71.4), (-6.6, -70 - b * .4)), HAIR[3], 1.4)
    if j <= .2: f.stroke(Q((-20.6, -55.6), (-15, -56.6), (-9.4, -60.6)), SKIN[0], .9); q = Q((-15.4, -55.6))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < .8, GOLD[3])
    else: f.teeth(Q((-19, -56.8))[0], Q((-10.4, -57.6))[0], 3, 2., HAIR, .8); q = Q((-14.6, -56))[0]; f.flat((np.abs(X - q[0]) < .9) & (np.abs(Y - q[1]) < 1.2), GOLD[3])
    f.stroke(Q((-8, -62), (-7, -59.6)), SKIN[1], .6); f.stroke(Q((-12.8, -61.6), (-9.6, -62.4)), SKIN[1], .55); f.stroke(Q((-13, -76), (-9, -77.4), (-5, -77)), SKIN[4], .7)
    f.form(Q((-3, -69), (1.6, -71), (2.4, -66), (-1, -62.6)), SKIN, 2, .05); f.stroke(Q((-1, -69), (.6, -67), (-.8, -64.6)), SKIN[1], .6); f.form(Q((-2, -73), (3, -74), (6, -70), (2.6, -69.6)), HAIR, 2, .1)
    if not p['back']: near()
    for x, y, t in p['coins']: x, y = CX + x, min(GROUND - 1.4, GROUND + y); f.orb(x, y, .8 + 1.9 * abs(math.cos(t)), 2.3 if y < GROUND - 1.5 else 1.3, GOLD, .2)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); beg = max(0., math.sin(tau * 2 * t)) * (.3 < t < .85)        # twice in every breath the hand insists
    return figure(sq=1 + .012 * b, lean=-.8 * l, head=(-.6 * l2 - 1.2 * beg, .5 * l2, .03 * l2 - .05 * beg), e=(-21 - .6 * l, -45 - .7 * l), w=(-35 - 2 * beg, -37 - .8 * l2 - 1.6 * beg), lip=(3 + .8 * l3 + beg, 10 - .4 * l3), ha=.05 * l2 - .16 * beg, hem=.6 * l3, keys=.5 * l3, eyes={11: .35, 12: .08, 13: .4}.get(i, .62 + .06 * beg))
UP = dict(grab=1., toss=0)
AT = steps(BASE, None, dict(lean=5, sq=.95, head=(2, 1, .10), e=(-15, -40), w=(-13, -27), lip=(8, 6), ha=.5, box=(0, -1, -.05), brow=.6, eyes=.5, keys=-.5), dict(UP, back=1, lean=9, sq=.94, wide=1.02, head=(2, 1, -.08), e=(17, -66), w=(17, -80), lip=(8, 12), ha=1.75, box=(26, -53, .3), brow=1., eyes=.7, hem=-1, keys=-1), dict(UP, back=1, lean=12, sq=1.04, head=(0, 0, -.2), e=(19, -70), w=(12, -88), lip=(9, 13), ha=1.5, box=(14, -61, .1), jaw=.7, brow=1., eyes=.85, hem=-2, keys=-1.3),
    dict(UP, x=-10, lean=-15, sq=.96, head=(-1, 2, -.12), e=(-24, -52), w=(-42, -46), lip=(14, 5), ha=-.1, box=(-44, -14, -.4), jaw=1., brow=1.2, eyes=.9, hem=5, keys=2), dict(UP, x=-13, lean=-20, sq=.86, wide=1.06, head=(-1, 4, -.2), e=(-25, -41), w=(-41, -22), lip=(13, -3), ha=-.6, box=(-46, 17, -.7), jaw=.8, brow=1.2, hem=4, keys=1.4, coins=((-66, -34, .4), (-53, -46, 1.2), (-78, -20, 2.), (-40, -38, .2))), dict(UP, x=-12, lean=-17, sq=.89, wide=1.04, head=(-1, 3, -.16), e=(-25, -42), w=(-39, -25), lip=(5, 8), ha=-.5, box=(-44, 13, -.6), jaw=.5, brow=1., hem=2, keys=-.4, coins=((-74, -24, 1.), (-52, -40, 2.2), (-86, -1, 0), (-36, -22, 1.1))),
    dict(UP, x=-8, lean=-9, sq=.95, wide=1.01, head=(-1, 1, -.1), e=(-22, -44), w=(-31, -31), lip=(4, 10), ha=-.2, box=(-31, 2, -.3), jaw=.15, brow=.6, hem=-1, keys=-1, coins=((-80, -1, 0), (-54, -10, .4))), dict(x=-4, lean=-3, sq=.98, head=(1, 1, .06), e=(-18, -42), w=(-22, -32), lip=(5, 9), ha=.2, box=(-3, 0, -.05), grab=0., brow=.3, eyes=.55, jaw=.1, hem=0, keys=.4, toss=0, coins=((-80, -1, 0), (-56, -1, .4))), dict(x=-1, lean=-1, sq=1., e=(-20, -45), w=(-31, -36), lip=(3, 10), ha=.05, box=(0, 0, 0), head=(0, 0, .02), brow=0., toss=1, keys=0., coins=()))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: sweep(f, CX - 22, GROUND - 50, 52, 5.1, 3.3, 17, 1.)
    if i == 5: sweep(f, CX - 22, GROUND - 50, 52, 3.9, 2.75, 9, .55); f.glow(blast(CX - 58, GROUND - 14, 15, 1., 3, .8), EYES); dust(f, CX - 58, GROUND - 1, 7, 15, 1., 2)
    if i == 6: dust(f, CX - 58, GROUND - 2, 7, 19, .7, 2)
    return f
def ring_of(t, k, n=5): return tuple((-6 + math.cos(t * tau + a * tau / n) * (15 + 4 * k), -46 - 46 * k + 5 * math.sin(t * tau + a * tau / n) - 3 * (a % 2), t * 9 + a) for a in range(n)) if k > .05 else ()
CT = steps(BASE, None, dict(lean=3, head=(2, 3, -.2), e=(-19, -41), w=(-26, -33), lip=(5, 9), ha=.3, toss=0, eyes=.5, brow=.3), dict(lean=4, sq=.96, head=(2, 5, -.34), e=(-18, -40), w=(-24, -30), lip=(4, 9), ha=.5, lid=.25, eyes=.6), dict(lean=2, sq=.98, head=(1, 3, -.3), e=(-26, -43), w=(-37, -47), lip=(3, 13), ha=.6, lid=.7, eyes=.9, jaw=.4), dict(lean=5, sq=1.03, head=(3, -2, -.02), e=(-27, -48), w=(-37, -63), lip=(3, 15), ha=1., lid=1., eyes=1.1, jaw=.9, keys=1., brow=-.6),
    dict(lean=6, sq=1.04, head=(4, -3, .05), w=(-39, -65)), dict(lean=5, w=(-37, -64), ha=.9, keys=-.4), dict(lean=4, head=(3, -2, 0.), w=(-38, -62), ha=1.05), dict(lean=2, sq=1., head=(2, 0, -.1), e=(-26, -44), w=(-37, -49), lip=(3, 12), ha=.7, lid=.6, jaw=.4, eyes=.9), dict(lean=0, sq=.97, head=(1, 3, -.24), e=(-19, -41), w=(-27, -32), ha=.5, lid=.1, jaw=.1, eyes=.7, brow=.4), dict(lean=-1, sq=.99, head=(0, 1, -.08), e=(-20, -43), w=(-27, -36), lip=(4, 10), ha=.3, lid=0., eyes=.6, brow=.2), None)
def cast(i):
    if i in (0, 11): return idle(0)
    k = {3: .35, 4: .8, 5: 1., 6: .96, 7: .8, 8: .4}.get(i, 0); f = figure(**{**CT[i], 'coins': ring_of(i * .11, k)})
    if k: sparks(f, [(CX - 6 + 24 * math.cos(j * 2.4 + i), GROUND - 56 - 38 * k + 14 * math.sin(j * 1.7 + i * 1.3), .9 + (j % 3 == 0)) for j in range(9)], EYES)
    return f
HT = steps(BASE, dict(x=5, lean=11, sq=.97, head=(4, -2, .30), jaw=1., eyes=.2, brow=-1., e=(-24, -56), w=(-37, -62), lip=(5, 13), ha=.6, toss=0, box=(2, -2, .12), hem=-3, keys=-2, coins=((-50, -66, .5), (-58, -58, 1.4))), dict(x=9, lean=15, sq=.94, head=(5, 0, .42), jaw=1.1, e=(-22, -60), w=(-33, -71), lip=(4, 14), ha=1., box=(3, -3, .2), hem=-4, keys=-1, coins=((-60, -60, 1.5), (-70, -44, 2.4))), dict(x=8, lean=8, sq=.96, head=(3, 1, .2), jaw=.6, eyes=.4, e=(-20, -50), w=(-28, -54), lip=(6, 11), ha=.7, box=(1, 0, .05), hem=-1, keys=1.2, coins=((-66, -36, 2.4), (-80, -14, 3.))), dict(x=5, lean=3, sq=.98, head=(1, 1, .05), jaw=.3, eyes=.5, brow=.8, e=(-19, -44), w=(-24, -40), lip=(5, 10), ha=.4, box=(0, 0, 0.), hem=1, keys=.6, coins=((-70, -1, 0), (-86, -1, 0))), dict(x=3, lean=1, sq=1., head=(0, 0, 0.), jaw=.1, eyes=.6, brow=.6, e=(-20, -45), w=(-30, -38), ha=.1, coins=()), dict(x=1, brow=.2, w=(-34, -37), ha=0., toss=1, hem=0, keys=0.), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
def spill(k): return tuple((-10 - (7 + a * 6.3) * k ** .8 * (1 if a % 3 else -.8), min(-1., -26 - (22 + 5 * (a % 3)) * k * (2.1 - k * 1.5) + 16 * k * k), k * (6 + a) if k < 1.4 else 0) for a in range(8))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=8, lean=6, sq=1., head=(3, -1, .15), jaw=.9, eyes=.9, brow=-1., e=(-20, -52), w=(-31, -58), lip=(5, 12), ha=.8, box=(-2, 2, -.05), coins=(), hem=0, keys=1), dict(x=6, lean=-4, sq=.95, head=(0, 2, -.1), jaw=.6, eyes=1., e=(-22, -44), w=(-32, -40), lip=(5, 9), ha=.2, box=(-9, 6, -.3), keys=.4), dict(x=4, lean=-10, sq=.86, wide=1.04, head=(-1, 4, -.24), jaw=.8, eyes=1.1, e=(-23, -40), w=(-35, -32), lip=(5, 7), ha=-.2, box=(-18, 12, -.6), lid=.4, hem=1), dict(x=3, lean=-13, sq=.74, wide=1.09, head=(-2, 6, -.3), e=(-24, -36), w=(-39, -27), ha=-.3, box=(-24, 17, -.8), lid=.8), dict(x=2, lean=-14, sq=.62, wide=1.14, head=(-2, 8, -.36), jaw=.6, eyes=.8, e=(-24, -32), w=(-41, -23), lip=(6, 5), ha=-.3, box=(-26, 18, -.8)), dict(lean=-15, sq=.50, wide=1.2, head=(-3, 9, -.42), jaw=.4, eyes=.6, e=(-24, -29), w=(-43, -19), lip=(7, 4)), dict(lean=-15, sq=.42, wide=1.24, head=(-4, 9, -.46), jaw=.3, eyes=.35, w=(-44, -17), lip=(8, 3)), dict(sq=.38, wide=1.26, eyes=.15), dict(eyes=.05, sq=.37))
def death(i):
    k = max(0., (i - 3) / 5); f = figure(**{**DT[min(i, len(DT) - 1)], 'coins': DT[i]['coins'] if i < 2 else spill(min(2.2, k * 1.3)) if i > 3 else (), 'toss': 0})
    if i in (7, 8): dust(f, CX - 4, GROUND - 1, 8, 24, .8 if i == 7 else .5, 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'zealot', GOLD, CLOTH
