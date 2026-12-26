"""Mano Ladrona: the severed hand of a thief. It walks on its fingers and has an eye on its back."""
from kit import *
SKIN = ramp('1a1822', '373a47', '55635f', '7d8f70', 'a9b58a', 'd2d6a8', 'f0eccb'); NAIL = ramp('17121c', '3b2c3c', '6d5a60', 'b3a18e', 'e9dcc0')
MEAT = ramp('3a0f1c', '7d1f2c', 'bb3b3c', 'e87a62'); BONE = ramp('4a3a44', '97846f', 'd9c9a0', 'fbf3d2'); GOLD = ramp('3a2014', '8a5a28', 'd39a3a', 'f8d66e', 'fff3b8'); CLOTH = ramp('1b1128', '35204e', '57357c', '8558ab')
WHITE = ramp('5a3a3c', 'a98a6e', 'e8d8ae', 'fff9e0')
PALETTE = SKIN + NAIL + MEAT + BONE + GOLD + CLOTH + WHITE
#            tip x, tip y, knee: index, middle, ring, little, thumb — the tips stand on the ground (y 0) and the knee says how high it bends
REST = [(-37, 0, 15), (-25, 2, 13), (-9, 3, 9), (6, 2, 8), (21, 1, 9)]
ROOT = [(-14, -4, 4.6), (-12, 1, 4.9), (-6, 5, 4.7), (2, 6, 4.2), (9, 3, 4.7)]
BASE = dict(x=0, y=0, rot=0., F=REST, wrist=(20, -23), eye=1., look=-1.6, coin=None, coins=(), bw=17., bh=11.5, cuff=0., smear=0)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); px = CX + p['x']; py = GROUND - 27 - p['y']; c, s = math.cos(p['rot']), math.sin(p['rot'])
    at = lambda a, b: (px + a * c - b * s, py + a * s + b * c)
    def finger(i, far):
        a, b, w = ROOT[i]; r = at(a, b); tx, ty, k = p['F'][i]; T = (CX + p['x'] + tx, min(GROUND + 1.8, GROUND + ty - p['y'] * (0 if ty >= -1 else 1))); d = (T[0] - r[0], T[1] - r[1]); L = math.hypot(*d) or 1; n = (d[1] / L, -d[0] / L) if d[0] <= 0 else (-d[1] / L, d[0] / L)
        n = (n[0], n[1]) if n[1] < 0 or abs(n[1]) < .2 else (-n[0], -n[1]); K1 = (r[0] + d[0] * .38 + n[0] * k * .8, r[1] + d[1] * .30 + min(n[1], -.25) * k); K2 = (r[0] + d[0] * .76 + n[0] * k * .62, r[1] + d[1] * .66 + min(n[1], -.1) * k * .4)
        m, v, q, _ = tube([r, K1, K2, T], (w, w * 1.02, w * .84, w * .62)); lo = -.20 if far else 0.
        for j, kn in enumerate((K1, K2)): b2, v2, _, _ = ball(kn[0], kn[1], w * (1.10 - .12 * j)); v = np.where(b2 & ~m | b2 & m & (v2 > v), v2, v); m |= b2
        crease = (np.abs(q - .40) < .018) | (np.abs(q - .70) < .018); f.part(m, SKIN, v + lo - .16 * crease)
        dx, dy = T[0] - K2[0], T[1] - K2[1]; L = math.hypot(dx, dy) or 1; nm, nv, _, _ = tube([(T[0] - dx / L * 1.5, T[1] - dy / L * 1.5), (T[0] + dx / L * 2.5 - 1, T[1] + dy / L * 1.6), (T[0] + dx / L * 5 - 2.4, min(GROUND + 3.2, T[1] + dy / L * 3))], (w * .5, w * .4, .7), 16); f.part(nm, NAIL, nv + .12 + lo)
    for i in (3, 2): pass
    finger(0, True); finger(3, True)
    # the wrist: cut flesh, bone, a cuff in rags and the bracelet it never gave back
    wx, wy = p['wrist']; A = at(9, -2); B = at(wx, wy); mid = ((A[0] + B[0]) / 2 + 2, (A[1] + B[1]) / 2 + 1); m, v, q, _ = tube([A, mid, B], (10, 8.6, 8.4)); f.part(m, SKIN, v)
    ux, uy = B[0] - mid[0], B[1] - mid[1]; L = math.hypot(ux, uy) or 1; ux, uy = ux / L, uy / L; ang = math.atan2(uy, ux)
    al = (X - mid[0]) * ux + (Y - mid[1]) * uy; ac = -(X - mid[0]) * uy + (Y - mid[1]) * ux
    rag = m & (al > 1.5 + 1.8 * np.sin(ac * 1.3 + p['cuff'])) ; f.ink(rag, CLOTH, v * .95 + .1 * np.sin(ac * 1.7)); hem = rag & (al < 3.2 + 1.8 * np.sin(ac * 1.3 + p['cuff'])); f.ink(hem, GOLD, v)
    cut, cv, _, _ = ball(B[0] + ux * 3.2, B[1] + uy * 3.2, 3.6, 8.0, ang); f.part(cut, MEAT, cv * .9 + .12); b2, bv, _, _ = ball(B[0] + ux * 4.6, B[1] + uy * 4.6, 2.6, 3.6, ang); f.part(b2, BONE, bv + .15)
    # the back of the hand
    m, v, nx, ny = ball(px, py, p['bw'], p['bh'], p['rot'] - .12); kn = np.zeros((H, W))
    for a, b, w in ROOT[:3]: K = at(a + 3, b - 5); d = np.hypot(X - K[0], Y - K[1]); kn += np.clip(1 - d / 4.5, 0, 1) * .22
    vein = np.exp(-(np.abs(((X - px) * c + (Y - py) * s) * .5 + (Y - py) * 1.1 + 5 + 2 * np.sin(X * .4)) / 1.1) ** 2) * .16; f.part(m, SKIN, v + kn - vein)
    gm, gv, gq, _ = tube([at(8, -14), at(12.5, -8), at(13, 1), at(9, 9)], (1.9, 2.1, 2.1, 1.8)); f.part(gm, GOLD, gv + .1)
    finger(1, False); finger(2, False); finger(4, False)
    # the eye on its back
    ex, ey = at(-2.5, -2.5); o = p['eye']; em, ev, _, _ = ball(ex, ey, 7.2, 6.2 , p['rot']); f.part(em, SKIN, ev * .62 + .02); wh, wv, _, _ = ball(ex, ey, 5.8, max(.7, 4.9 * o), p['rot'])
    if o > .2:
        f.ink(wh, WHITE, wv + .16); ix, iy = ex + p['look'], ey + .5; d = np.hypot((X - ix), (Y - iy)); hot = np.where(wh & (d < 3.1), 1.02 - d / 5.2, 0); f.glow(hot, FIRE[1:] ); f.flat(wh & (np.abs(X - ix) < .95) & (np.abs(Y - iy) < 2.6), (20, 9, 14))
    else: f.flat(wh, SKIN[0])
    if p['coin']:
        x, y, r = p['coin']; coin(f, CX + p['x'] + x, GROUND + y, r)
    for x, y, r in p['coins']: coin(f, CX + x, GROUND + y, r)
    f.top = py - 30; f.p = p; return f
def coin(f, x, y, turn=1.):
    m, v, _, _ = ball(x, y, max(.9, 3.6 * abs(turn)), 3.6); f.part(m, GOLD, v + .2); g = (np.hypot((X - x) / max(.5, abs(turn)), Y - y) < 1.7); f.ink(g & m, GOLD, v - .1)
TEST = [{}, {}, {}]
del TEST
def idle(i):
    t = i / 24; b = math.sin(tau * t); lift = lambda k: [0, 1.5, 4, 5, 3, 1][k] if 0 <= k < 6 else 0
    tap = [lift(int(i - s)) for s in (3, 5, 7, 40, 11)]; up = [0,0,0,1,1,1,1,1,1,1,0,0,0,0,0,-1,-1,-1,-1,-1,-1,-1,0,0][i]
    return figure(y=up, rot=.03 * b, F=[(x + (1 if tap[j] > 2 else 0), y - tap[j], k + tap[j] * .3 - up * .5) for j, (x, y, k) in enumerate(REST)], wrist=(20 + 1.4 * math.sin(tau * (t - .15)), -23 - .8 * math.sin(tau * (t - .15))), cuff=.6 * math.sin(tau * (t - .3)), eye={17: .45, 18: .05, 19: .5}.get(i, 1.), look=-1.6 if i < 8 or i > 14 else .8)
def attack(i):
    P = [None, dict(x=4, y=-4, rot=-.12, wrist=(18, -24), eye=.7, F=[(-36, 0, 17), (-24, 2, 15), (-9, 3, 11), (6, 2, 9), (21, 1, 10)]),
      dict(x=9, y=-7, rot=-.30, wrist=(12, -27), eye=.55, F=[(-31, 0, 20), (-20, 2, 18), (-6, 3, 13), (8, 2, 10), (24, 1, 11)]),
      dict(x=-2, y=13, rot=.12, wrist=(27, -13), eye=1.15, F=[(-38, -52, 4), (-46, -43, 3), (-45, -30, 2), (18, -4, 5), (27, -1, 5)], bw=18.5, bh=10.5),
      dict(x=-20, y=5, rot=.34, wrist=(28, -15), eye=1.2, look=-2.6, F=[(-49, -24, 9), (-52, -13, 9), (-45, -3, 8), (12, 2, 4), (24, 1, 4)], bw=19, bh=10.5, coins=((-66, -34, .9), (-74, -20, .4), (-70, -8, 1.))),
      dict(x=-21, y=2, rot=.26, wrist=(27, -17), eye=.6, look=-2.4, F=[(-32, -17, 15), (-31, -10, 16), (-26, -4, 13), (6, 2, 6), (20, 1, 6)], coins=((-61, -17, .8), (-77, -40, .5), (-80, -26, .9), (-66, -47, .3))),
      dict(x=-13, y=1, rot=.10, wrist=(24, -20), eye=.8, look=1.4, F=[(-27, -14, 16), (-27, -8, 16), (-23, -2, 13), (4, 2, 7), (19, 1, 8)], coins=((-47, -19, 1.), (-46, -28, .5), (-72, -24, .7))),
      dict(x=-5, y=0, rot=.0, wrist=(21, -23), look=1.2, F=[(-29, -11, 16), (-26, -5, 15), (-15, 2, 11), (5, 2, 8), (20, 1, 9)], coins=((-37, -14, .8),)),
      dict(x=-1, y=0, rot=-.02, wrist=(20, -24), look=-.4, F=[(-35, -5, 16), (-25, 0, 14), (-10, 3, 10), (6, 2, 8), (21, 1, 9)])]
    return idle(0) if i in (0, 9) else figure(**P[i])
def hurt(i):
    P = [dict(x=5, y=2, rot=.18, eye=1.3, look=0, wrist=(24, -18), F=[(-41, -9, 12), (-30, -3, 12), (-9, 3, 9), (9, 2, 7), (25, 1, 7)]), dict(x=10, y=5, rot=.30, eye=.05, wrist=(26, -14), F=[(-43, -20, 9), (-37, -11, 9), (-14, 0, 8), (13, 2, 6), (29, 1, 6)], bh=10.5, bw=18),
      dict(x=10, y=2, rot=.20, eye=.05, wrist=(24, -18), F=[(-40, -13, 12), (-33, -5, 11), (-11, 2, 9), (12, 2, 7), (28, 1, 7)]), dict(x=6, y=-3, rot=-.06, eye=.4, wrist=(17, -25), F=[(-37, -3, 15), (-27, 2, 14), (-9, 3, 10), (9, 2, 8), (24, 1, 9)]),
      dict(x=3, y=-1, rot=-.05, eye=.8, wrist=(18, -25), F=[(-37, 0, 15), (-25, 2, 14), (-9, 3, 10), (7, 2, 8), (22, 1, 9)]), dict(x=1, y=0, rot=0, wrist=(20, -24))]
    return idle(0) if i == 6 else figure(**P[i])
def cast(i):                                                    # it tosses one of your coins and catches it
    P = [None, dict(y=-3, rot=-.05, look=1., F=[(-36, 0, 16), (-25, 1, 15), (-9, 3, 11), (6, 2, 9), (21, 1, 9)]), dict(y=-4, rot=.06, look=-1.6, F=[(-33, -14, 14), (-29, -13, 13), (-9, 3, 11), (6, 2, 9), (21, 1, 9)], coin=(-35, -19, 1.)),
      dict(y=-5, rot=.02, look=-2, F=[(-31, -17, 13), (-27, -16, 12), (-9, 3, 12), (6, 2, 10), (21, 1, 10)], coin=(-33, -23, .8)), dict(y=2, rot=.12, look=-2, eye=1.15, F=[(-38, -34, 6), (-34, -33, 5), (-10, 3, 8), (7, 2, 7), (22, 1, 8)], coin=(-37, -52, .3)),
      dict(y=2, rot=.12, look=-2, eye=1.15, F=[(-39, -32, 7), (-34, -30, 6), (-10, 3, 8), (7, 2, 7), (22, 1, 8)], coin=(-37, -67, .9)), dict(y=1, rot=.10, look=-2, eye=1.2, F=[(-39, -30, 8), (-33, -28, 7), (-10, 3, 8), (7, 2, 7), (22, 1, 8)], coin=(-37, -74, .15)),
      dict(y=1, rot=.10, look=-2, eye=1.15, F=[(-39, -29, 8), (-33, -28, 7), (-10, 3, 8), (7, 2, 7), (22, 1, 8)], coin=(-37, -66, .8)), dict(y=0, rot=.08, look=-2, F=[(-39, -29, 9), (-32, -28, 8), (-10, 3, 9), (6, 2, 8), (21, 1, 8)], coin=(-36, -48, .3)),
      dict(y=-3, rot=0, look=-1.8, eye=.6, F=[(-33, -17, 13), (-29, -13, 13), (-9, 3, 11), (6, 2, 9), (21, 1, 9)], coin=(-35, -21, 1.)), dict(y=-1, rot=0, look=.6, F=[(-34, -7, 15), (-27, -3, 14), (-9, 3, 10), (6, 2, 8), (21, 1, 9)])]
    if i in (0, 11): return idle(0)
    f = figure(**P[i])
    if i in (5, 6, 7): sparks(f, [(CX - 37 + (5 if i != 6 else -5), GROUND - [0, 71, 79, 70][i - 4], 1.2), (CX - 42, GROUND - 62, .7)], GOLD[1:])
    return f
def flee(i):                                                    # smoke, and your gold with it
    P = [None, dict(y=-3, look=-2.2, eye=.8), dict(y=-6, look=-2.4, eye=.35, rot=-.05, F=[(-35, 0, 17), (-24, 2, 16), (-9, 3, 13), (6, 2, 11), (21, 1, 11)]), dict(y=4, look=-2, eye=1., rot=.06, F=[(-34, -26, 8), (-24, 2, 11), (-9, 3, 9), (6, 2, 7), (21, 1, 8)], coins=((-38, -34, .5),)), dict(y=6, look=-2, rot=.08, F=[(-38, -36, 6), (-24, 2, 10), (-9, 3, 8), (6, 2, 7), (21, 1, 8)])]
    if i == 0: return idle(0)
    f = figure(**P[i]) if i < 5 else Fig(); k = i - 3; f.p = None
    if i >= 3:
        B = [(-24, -6, 9), (-8, -14, 12), (10, -9, 12), (24, -20, 10), (-16, -30, 11), (4, -36, 13), (18, -44, 9), (-30, -20, 8), (30, -6, 8), (-4, -54, 8)]; g = [0, .55, 1., 1.12, 1.1, .95, .72, .46, .2][min(8, k + 1)] if i < 11 else 0
        if i < 6: m = np.zeros((H, W), bool)
        balls = [(CX + x * (1 + .05 * k), GROUND + y - 1.6 * k * (1 + j % 3 * .3), r * g * (1 - .06 * ((j * 5 + k) % 3)), .95 - .03 * k) for j, (x, y, r) in enumerate(B) if r * g > 1.6]
        f.smoke(balls, over=True, seed=k)
        if i in (3, 4): sparks(f, [(CX - 34 + 9 * j, GROUND - 6 - 7 * ((j * 3 + i) % 4), 1.2) for j in range(7)], GOLD[1:])
    return f
def death(i):
    if i < 2: return hurt(i)
    P = [dict(x=9, y=7, rot=.10, eye=1.3, look=0, wrist=(22, -20), F=[(-40, -34, 5), (-36, -24, 5), (-20, -14, 6), (20, -10, 6), (30, -6, 6)]), dict(x=8, y=-2, rot=-.12, eye=1.1, wrist=(26, -14), F=[(-45, 0, 9), (-34, 2, 8), (-12, 3, 8), (15, 2, 6), (32, 1, 6)]),
      dict(x=7, y=-10, rot=-.08, eye=.8, wrist=(31, -5), F=[(-50, 1, 5), (-39, 2, 5), (-14, 4, 6), (18, 3, 4), (35, 1, 5)]), dict(x=7, y=-15, rot=0, eye=.5, wrist=(33, 3), F=[(-52, 1, 3), (-41, 3, 3), (-16, 4, 4), (19, 3, 3), (36, 2, 4)], bh=10.5), dict(x=7, y=-15, rot=0, eye=.35, wrist=(33, 4), F=[(-48, 0, 5), (-37, 2, 6), (-15, 4, 5), (17, 3, 4), (34, 2, 5)], bh=10.5),
      dict(x=7, y=-15, rot=0, eye=.25, wrist=(33, 5), F=[(-40, -3, 9), (-30, 0, 10), (-13, 3, 8), (14, 2, 7), (29, 1, 8)], bh=10.5), dict(x=7, y=-16, rot=0, eye=.12, wrist=(33, 6), F=[(-32, -5, 13), (-23, -2, 13), (-10, 2, 10), (10, 2, 9), (24, 0, 10)], bh=10.5), dict(x=7, y=-16, rot=0, eye=.05, wrist=(33, 6), F=[(-27, -7, 15), (-19, -3, 15), (-8, 2, 11), (8, 1, 10), (20, -1, 11)], bh=10.5)]
    f = figure(**P[min(i - 2, len(P) - 1)]); f.gone = ({11: .10, 12: .30, 13: .52, 14: .74, 15: .93, 16: 9}.get(i, 0)); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), flee=(flee, 12), death=(death, 17)); STRIKES = dict(attack=[4])
