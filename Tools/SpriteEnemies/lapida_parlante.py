"""Lápida Parlante: here lies somebody. The stone has been telling it wrong for two hundred years."""
import kit; CANVAS = (264, 150, 158, 132); kit.canvas(*CANVAS)
from kit import *
STONE = ramp('13141f', '2f3346', '555c72', '868ea0', 'bcc3c8', 'e8ebe4'); MOSS = ramp('10241c', '25502c', '4c8638', '8fc04a'); EARTH = ramp('150e14', '32222a', '553a34', '7d5a42', 'a88458'); PIT = ramp('07070e', '10121c'); GHOST = ramp('0f3a34', '1f8a6c', '5ae8a8', 'd8ffe4'); IVY = ramp('0f2418', '2c6130', '62a03e'); ROSE = ramp('4a0a20', 'a82440', 'e86a70'); BONE = ramp('6b5660', 'b7a48c', 'efe2bd', 'fffdf0')
PALETTE = STONE + MOSS + EARTH + PIT + IVY + ROSE + BONE
#  o: the corner it turns on (at the floor), r: its turn; talk: how far its jaw of stone parts; root: how much it has grown into the ground; clods: earth in the air; hands: bony fingers that hold it up from below
BASE = dict(o=(0., 0.), r=0., sq=1., wide=1., talk=.1, eyes=.8, brow=0., look=0., root=0., clods=(), y=0., hole=1., pick=0., arm=0., crack=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); c, s = math.cos(p['r']), math.sin(p['r']); ox, oy = CX + p['o'][0], GROUND + p['o'][1] - p['y']; hy = p['hole']; tk = p['talk'] * 7
    #  the drawing stands on y = 0; what is above the mouth goes up when it talks
    def T(q): u = q[0] * p['wide']; v = (q[1] - (tk if q[1] < -21 else 0)) * p['sq']; return (ox + u * c - v * s, min(GROUND + 3, oy + u * s + v * c)) + tuple(q[2:])
    P = lambda *L: [T(q) for q in L]
    f.form([(CX - 34, GROUND + .4), (CX - 22, GROUND - 5 * hy), (CX, GROUND - 8 * hy), (CX + 24, GROUND - 5 * hy), (CX + 38, GROUND + .4)], EARTH, 4, -.1, .2)
    for q in p['pick'] and ((-30, 1), (34, -1)) or (): pass
    top = [(-19, -21), (-20, -44), (-17, -56), (-9, -64), (0, -66.6), (9, -64), (17, -56), (20, -44), (19, -21)]; low = [(-19, -21.01 + .02), (-19, 4), (19, 4), (19, -20.99)]
    # its thickness: the side and the top of the block, behind the face
    d = lambda L, k=1: [(x + 6.5 * k, y - 2.6 * k) for x, y in L]
    side = np.zeros((H, W), bool)
    for k in range(1, 14): side |= poly([T(q) for q in d([(-19, 4), *top, (19, 4)], k / 13)])
    f.part(side, STONE, .34 - .10 * np.clip((Y - GROUND + 66) / 66, 0, 1) + .22 * (noise(X * .3, Y * .3, 8) - .5)); f.stroke([T(q) for q in d([(-9, -64), (0, -66.6), (9, -64), (17, -56), (20, -44), (20, -30)], 1)], STONE[3], .6)
    f.flat(poly([*P((-18, -22.5), (22, -23.6)), T((22, -19)), T((-18, -18))]), PIT[0])     # what there is between its two halves
    if tk > 1.2:
        q = T((0, -21)); f.glow(np.where(poly([*P((-15, -21.5), (16, -21.5)), T((16, -19.4)), T((-15, -19.4))]), np.clip(.9 - np.hypot(X - q[0], (Y - q[1]) * 1.4) / 26, 0, 1) * min(1, tk / 5), 0), GHOST)
    # the face of the stone: lower half, then the upper one, with its worn edge
    L = f.form(P((-19, -20), (-12, -19), (-6, -20.6), (0, -18.8), (7, -20.4), (13, -19), (19, -20), (19.6, -8), (19, 4), (-19, 4), (-19.6, -8)), STONE, 5, .02, .32, soft=False)
    m = f.form(P(*top[:1], (-20, -32), *top[1:-1], (20, -32), (19, -21), (13, -20), (7, -21.4), (0, -19.8), (-6, -21.6), (-12, -20)), STONE, 6, .05, .32)
    f.stroke(P((-15, -23), (-16, -42), (-13.4, -53), (-7, -59.6), (0, -61.6), (7, -59.6), (13.4, -53), (16, -42), (15, -23)), STONE[1], .7); f.stroke(P((-14, -23), (-15, -42), (-12.4, -52.4), (-6.4, -58.6), (0, -60.4), (6.4, -58.6), (12, -53)), STONE[5], .45)
    q = T((0, -55)); f.stroke(P((0, -59), (0, -51)), STONE[1], .9); f.stroke(P((-2.8, -56.4), (2.8, -56.4)), STONE[1], .9)          # its little cross
    # brow, nose and eyes, carved
    b = p['brow'] * 1.6; lk = p['look']
    for e, w, sl in ((-8, 4.6, .36), (7, 5., -.36)): q = T((e, -39)); f.eye(q[0], q[1], w, 4., GHOST, p['eyes'], sl * (1 + .8 * p['brow']) + s * .7, PIT[0], look=(-1.4 + lk, 0)); k = 1 if e < 0 else -1; f.form(P((e - 6.6 * k, -46.6), (e, -46.6 + b * .5), (e + 5.6 * k, -42.4 + b), (e + 5 * k, -40.6 + b), (e, -43.4 + b * .5), (e - 6.4 * k, -43.2)), STONE, 2, .16)
    f.form(P((-2.6, -40), (1, -40), (2, -31), (-4.4, -30.4)), STONE, 2, .12); f.stroke(P((-4, -30), (1.6, -30.4)), STONE[0], .8)
    f.teeth(T((-14, -21.8)), T((14, -21.8)), 6, 2.6 + tk * .16, STONE, .92); f.teeth(T((-13, -19.2)), T((14, -19.4)), 6, -2.2 - tk * .14, STONE, .75)
    for y, a, z in ((-14, -13, 11), (-9.6, -11, 13), (-5, -13, 6)):                                                                        # what is written on it, worn away
        for k in range(int((z - a) / 3)): f.stroke(P((a + k * 3, y), (a + k * 3 + (1.9 if (k * 5 + int(-y)) % 4 else .6), y)), STONE[1], .55)
    f.stroke(P((20, -34), (14, -31), (15, -26), (10, -23)), STONE[0], .7); f.stroke(P((-20, -13), (-14, -11), (-15, -5)), STONE[0], .7)
    if p['crack'] > 0:
        C = P((-3, -67), (2, -56), (-4, -47), (3, -36), (-3, -27), (4, -15), (-1, 2)); f.stroke([tuple(q) for q in curve(C, np.linspace(0, p['crack'], 14))], PIT[0], 1.3, n=70); f.stroke(P((2, -56), (10, -52), (13, -44)) if p['crack'] > .5 else P((2, -56), (4, -55)), PIT[0], .8)
    # moss and ivy, that have been listening to it
    for x, y, n in ((-17, -57, 5), (-19, -30, 3), (12, -63, 5), (-18, 0, 4), (14, -2, 3)):
        for k in range(n): q = T((x + k * 1.9, y + (.9 * (k % 2)) + (-.5 * k if x < -10 and y < -40 else 0))); f.orb(q[0], q[1], 1.9 - .2 * (k % 2), 1.6, MOSS, .08 - .05 * (k % 3), line=MOSS[0])
    V = P((24, 2), (22, -10), (17, -18), (19, -30), (14, -40), (17, -50)); f.limb(V, (1., .9, .6), IVY, .1, n=50)
    for k, a in enumerate((.12, .28, .42, .58, .72, .86, .98)): q = curve(V, a); z = 2.6 if k % 2 else -2.8; f.orb(q[0] + z, q[1], 2.1, 1.6, IVY, .22 - .1 * (k % 2), .5, line=IVY[0])
    q = T((13.4, -39.6)); f.orb(q[0], q[1], 2.6, 2.5, ROSE, .15); f.stroke([(q[0] - 1, q[1]), (q[0] + .6, q[1] - .6), (q[0] + .8, q[1] + .8)], ROSE[0], .4)
    # roots, when it holds on to the ground
    if p['root'] > .05:
        for x, z, h in ((-17, -16, 9), (-8, -9, 6), (9, 11, 7), (18, 20, 10)): u = p['root']; a = T((x, -4 * u)); f.limb([a, (a[0] + z * .5 * u, GROUND - h * u - 2), (a[0] + z * u, GROUND - 1), (a[0] + z * 1.5 * u, GROUND + 1)], (2.4 * u + .6, 2. * u + .4, 1.2, .5), IVY, .02, n=30)
    # the earth it comes out of, in front
    for x, y, r in ((-24, 0, 4.4), (-15, -1.4, 5), (-4, -.6, 4.6), (8, -1.2, 5), (19, -.6, 5.2), (29, .4, 4)): f.orb(CX + x, GROUND + y * hy, r, r * .8 * (.4 + .6 * hy), EARTH, .05, tex=.3, seed=x) if hy > .25 else None
    for x, y, r in p['clods']: f.orb(CX + x, min(GROUND - r * .6, GROUND + y), r, r * .85, EARTH, .1)
    low = Y > GROUND + .6; f.solid &= ~low; f.lit &= ~low; f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); say = max(0., math.sin(tau * 5 * t)) * (.25 < t < .7)        # it talks to itself: the same sentence, always
    return figure(r=.025 * l, talk=.1 + .55 * say, y=.6 * max(0, b), look=1.4 if 3 < i < 8 else 0, eyes={19: .4, 20: .1, 21: .5}.get(i, .8), brow=.15 * l2)
CL = ((-20, -14, 2.6), (12, -18, 2.2), (-34, -8, 1.8), (28, -10, 2.4))
AT = steps(BASE, None, dict(r=.07, sq=.96, talk=0., brow=.5), dict(r=.20, sq=.95, wide=1.03, brow=1., eyes=.6, o=(4, 0), clods=CL[:2]), dict(r=.27, sq=1.03, o=(2, 0), y=11, hole=.5, eyes=1., talk=.3, clods=CL), dict(r=-.62, o=(-22, 0), y=13, sq=1.03, hole=.5, talk=.9, eyes=1.2, clods=((-30, -26, 2.6), (18, -30, 2.2), (-46, -16, 1.8), (38, -18, 2.4))), dict(r=-1.46, o=(-23, -16), y=0, talk=.0, eyes=.9, sq=.97, hole=.6, clods=((-36, -34, 2.6), (24, -22, 2.2), (-56, -20, 1.8), (46, -8, 2.4))), dict(r=-1.42, o=(-23, -17), talk=.3, clods=((-40, -24, 2.6), (28, -6, 2.2), (-64, -8, 1.8), (50, -1, 2.4))), dict(r=-.78, o=(-20, -8), y=2, talk=.1, brow=.4, hole=.7, clods=((-44, -1, 2.6), (30, -1, 2.2), (-68, -1, 1.8))), dict(r=.10, o=(-4, 0), y=4, sq=1.03, hole=.85, brow=.1, eyes=.8, clods=()), dict(r=.03, o=(-1, 0), y=0, sq=.97, wide=1.02, hole=1., brow=0.))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: sweep(f, CX - 20, GROUND - 8, 70, 4.9, 3.9, 16, .8, STEELARC)
    if i == 5: dust(f, CX - 58, GROUND - 1, 12, 36, 1.35, 3); f.glow(blast(CX - 92, GROUND - 8, 12, .9, 4, .7), STEELARC)
    if i == 6: dust(f, CX - 58, GROUND - 2, 12, 44, .9, 3)
    return f
CT = steps(BASE, None, dict(sq=.97, talk=.6, eyes=.9), dict(y=5, sq=1.02, talk=.9, brow=.4, clods=CL[:2], hole=.8), dict(y=9, sq=1.03, talk=.4, r=.05, hole=.7, clods=CL, eyes=1.), dict(y=-6, sq=.94, wide=1.05, r=0., talk=0., hole=1.5, brow=1., clods=((-26, -24, 2.6), (16, -28, 2.2), (-42, -14, 1.8), (36, -16, 2.4)), root=.3), dict(y=-7, sq=.97, wide=1.03, root=.75, hole=1.6, clods=((-32, -20, 2.6), (22, -18, 2.2), (-52, -6, 1.8), (44, -8, 2.4)), eyes=1.1), dict(root=1.05, sq=1., wide=1., talk=.7, clods=((-36, -1, 2.6), (26, -1, 2.2), (-56, -1, 1.8), (48, -1, 2.4))), dict(root=1., talk=.3), dict(root=.95, talk=.6, clods=()), dict(root=.6, y=-4, talk=.2, hole=1.3, eyes=.9, brow=.5), dict(root=.25, y=-1, talk=.1, hole=1.1, eyes=.8, brow=.2), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i == 4: dust(f, CX, GROUND - 1, 10, 36, 1.1, 5)
    if i == 5: dust(f, CX, GROUND - 2, 10, 42, .7, 5)
    if 5 <= i <= 8: sparks(f, [(CX + 30 * math.cos(k * 1.9 + i * .4), GROUND - 22 - ((k * 13 + i * 5) % 48), 1.1 if k % 2 else .8) for k in range(9)], GHOST)
    return f
HT = steps(BASE, dict(r=.26, o=(4, 0), talk=.9, eyes=.2, brow=-.6, clods=((-16, -30, 2.2), (14, -48, 1.8))), dict(r=.36, o=(7, 0), talk=.7, eyes=.15, clods=((-24, -36, 2.2), (26, -50, 1.8)), hole=.9), dict(r=.10, o=(6, 0), talk=.3, eyes=.5, clods=((-32, -22, 2.2), (36, -34, 1.8))), dict(r=-.10, o=(3, 0), talk=.1, eyes=.8, brow=.7, hole=1., clods=((-38, -2, 2.2), (42, -10, 1.8))), dict(r=.05, o=(1, 0), brow=.6, clods=((-38, -1, 2.2), (44, -1, 1.8))), dict(r=-.02, o=(0, 0), brow=.2, clods=()), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0], crack=.2), dict(HT[1], crack=.35), dict(r=.12, o=(6, 0), talk=1., eyes=1.1, brow=-.6, crack=.55, clods=()), dict(r=-.05, o=(3, 0), talk=.7, crack=.75), dict(r=.05, talk=1., crack=1., eyes=1.2), dict(r=.24, o=(5, 0), talk=.4, eyes=.8), dict(r=.68, o=(13, -1), talk=.2, eyes=.6, y=0, clods=((-20, -16, 2.2), (8, -12, 1.8))), dict(r=1.30, o=(20, -13), talk=0., eyes=.4, sq=.99, clods=((-28, -14, 2.2), (0, -8, 1.8), (80, -18, 2.))), dict(r=1.49, o=(20, -18), eyes=.25, clods=((-32, -1, 2.2), (-4, -1, 1.8), (90, -10, 2.))), dict(r=1.47, o=(20, -18), eyes=.12, clods=((-32, -1, 2.2), (94, -1, 2.))), dict(eyes=.05))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (8, 9): dust(f, CX + 50, GROUND - 1, 12, 42, 1.3 if i == 8 else .8, 6)
    if 9 <= i <= 14: k = i - 9; q = np.hypot((X - CX - 56 - 3 * math.sin(k)) / 1.3, Y - GROUND + 34 + 9 * k); f.glow(np.where((q < 8 - k) & (~f.solid), .8 - .12 * k, 0), GHOST)          # whoever was below leaves at last
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'totem', GHOST, STONE
