"""Camaleón Cuántico: he is on the signpost. He is also under it. Ask him which one is the real one and both of them blink."""
import kit; CANVAS = (300, 152, 178, 132); kit.canvas(*CANVAS)
from kit import *
LIME = ramp('0e2a26', '1b5c3a', '3c9c3e', '92d03e', 'e2f47c'); VIOL = ramp('1a0f44', '43259a', '844ce0', 'cc86ff', 'ffd6ff'); PLANK = ramp('22141e', '4e2e2c', '87563a', 'c08c50', 'e8c07c'); EYES = ramp('6a5a6c', 'e8d8b0', 'fffbea'); GUM = ramp('5a1034', 'b8305c', 'f4728c', 'ffb8bc'); INKY = ramp('0d0818', '2a1c3c'); TUFT = ramp('1c4a2c', '4c8c34', 'a4cc4c'); PSI = ramp('15356e', '2088c8', '58dcf0', 'c4fff4', 'ffffff')
PALETTE = LIME + VIOL + PLANK + EYES + GUM + INKY + TUFT
FONT = {'A': ('.#.', '#.#', '###', '#.#', '#.#'), 'Q': ('.##.', '#..#', '#..#', '#.##', '.###'), 'U': ('#.#', '#.#', '#.#', '#.#', '###'), 'I': ('#', '#', '#', '#', '#'), 'Y': ('#.#', '#.#', '.#.', '.#.', '.#.'), 'L': ('#..', '#..', '#..', '#..', '###'), ' ': ('..',) * 5}
WORDS = ['.'.join(z) for z in zip(*(FONT[q] for q in 'AQUI Y ALLI'))]
#  one of him: at: where he holds on, his turn; up: 1 on top, -1 hanging; head: moved and turned; look, look2: where each eye goes (they never agree); roll: how rolled up his tail is; arch: how high his back; feet: how much each one lifts (near front, near back, far front, far back) ; tongue: from the mouth, points; glass: 1 he is not there
ONE = dict(at=(0., 0.), rot=0., up=1, head=(0., 0., 0.), jaw=0., look=(-1.2, .3), look2=(.6, -.6), lid=.24, roll=1., arch=0., feet=((0., 0.), (0., 0.), (0., 0.), (0., 0.)), tongue=None, glass=0., tail=(0., 0.), skin=0)
BASE = dict(a=dict(ONE), b=dict(ONE, up=-1, look=(1.2, .4), look2=(-.8, -.4), lid=.42), board=(0., 0., 0.), wave=0., thr=.72, hide=(), post=1)
def one(f, o, swap):                                              # the whole animal, once
    A, B = (LIME, VIOL) if (o['up'] > 0) != bool(o['skin']) else (VIOL, LIME); z = .90; c, s = math.cos(o['rot']), math.sin(o['rot']); bx, by = CX + o['at'][0], GROUND + (-58.5 if o['up'] > 0 else -44.5) + o['at'][1]; ar = o['arch']; before = f.solid.copy(), f.rgb.copy()
    def M(q): x, y = q[0] * z, q[1] * z; return (bx + x * c - y * s, min(GROUND + .6, by + (x * s + y * c) * o['up'])) + tuple(q[2:])
    P = lambda *L: [M(q) for q in L]; own = np.zeros((H, W), bool)
    def leg(sh, el, x, k, lo):
        nonlocal own
        lx, ly = o['feet'][k]; ft = (x + lx, -1 + ly); m = f.limb(P(sh, (el[0] + lx * .5, el[1] + ly * .6), (ft[0], ft[1] - 1.6)), (4.6, 3.4, 2.6), A, lo, n=26)[0]; own |= m
        for d in (-1, 1): own |= f.form(P((ft[0] - 1.6 * d, ft[1] - 3.4), (ft[0] + 3.6 * d, ft[1] - 2.6), (ft[0] + 5.6 * d, ft[1] + 1.2), (ft[0] + 4.4 * d, ft[1] + 3.6, 1), (ft[0] + 1.6 * d, ft[1] + 1.4), (ft[0], ft[1] + 1)), A, 2, .10 + lo)
    # tail: from the rump under and round, until there is no more of it
    r = o['roll']; tx, ty = o['tail']; C0 = (33 + tx + 5 * (1 - r), -17 + ty + 4 * (1 - r)); T = [(19, -17 - ar)]
    for k in range(17): u = k / 16; q = (12.4 * (1 - u) ** .85 + 1.6) * (1 + .5 * (1 - r)); an = 2.5 - u * tau * 1.55 * r; T.append((C0[0] + math.cos(an) * q + 16 * (1 - r) * u, C0[1] + math.sin(an) * q))
    own |= f.limb(P(*T), (6.4, 4.8, 3.9, 3.3, 2.7, 2.2, 1.5), A, .02, n=110)[0]
    leg((-13, -16), (-20, -10), -17, 2, -.20); leg((9, -15), (1, -9), 5, 3, -.20)
    # body, thin and tall, with a saw along the back
    top = ((-17, -25), (-11, -31.6 - ar), (-1, -34.4 - 1.4 * ar), (10, -31 - ar), (19, -22 - .5 * ar))
    for k in range(10): q0, q1 = curve(top, k / 10), curve(top, k / 10 + .085); own |= f.slab(P((q0[0], q0[1] + 2), ((q0[0] + q1[0]) / 2 + 1.6, (q0[1] + q1[1]) / 2 - 4.4), (q1[0], q1[1] + 2)), A, .74 - .3 * (k % 2))
    own |= f.form(P((-19, -14), (-8, -9.4), (6, -8.6), (18, -12), (22, -18), (19, -23 - .5 * ar), (10, -31 - ar), (-1, -34 - 1.4 * ar), (-11, -31 - ar), (-19, -24)), A, 11, .05, .10)
    for x, y in ((-9, -24), (-3, -28), (4, -25), (10, -21), (1, -19), (-5, -17), (12, -26), (6, -14)): q = M((x, y - .5 * ar)); own |= f.orb(q[0], q[1], 1.6, 1.4, A, .26, line=A[2])[0]
    f.stroke(P((-16, -12.6), (-6, -11), (6, -10.4), (17, -13.6)), A[4], .7)
    hd = o['head']; own |= f.limb(P((-10, -22), (-17 + hd[0] * .5, -22 + hd[1] * .5), (-23 + hd[0], -21 + hd[1])), (9.4, 8.4, 7.6), A, .0, n=20)[0]
    leg((-9, -14), (-16, -8), -9, 0, .08); leg((13, -14), (7, -8), 14, 1, .08)
    # head
    hd = o['head']; Hd = about((-20, -21), hd[2], hd[:2]); K = lambda *L: P(*[Hd((-26 + q[0], -23 + q[1]) + tuple(q[2:])) for q in L]); j = o['jaw']
    q = K((-8.6, -7))[0]; own |= f.orb(q[0], q[1], 4.6, 4.3, A, .02)[0]; g = np.hypot(X - q[0] - o['look2'][0], Y - q[1] - o['look2'][1] * o['up']) < 2.2; f.flat(g, EYES[1]); f.flat(np.hypot(X - q[0] - 1.5 * o['look2'][0], Y - q[1] - 1.5 * o['look2'][1] * o['up']) < .9, INKY[0])
    if o['tongue']: L = [M(w) for w in o['tongue']]; e = L[-1]; f.limb([K((-9, 4 + 2 * j))[0]] + L, (2.6, 1.9, 1.7, 1.7), GUM, .06, n=70); f.orb(e[0], e[1], 5.4, 4.8, GUM, .12); f.flat(np.hypot(X - e[0] + 2.6, Y - e[1]) < 1.8, GUM[0])
    if j > .05: own |= f.form(K((-15, 3), (-15 - j, 6 + 6 * j), (-8, 9 + 8 * j), (2, 9 + 5 * j), (8, 4)), A, 3, -.02); f.flat(ring(K((-14, 3), (-13.6, 5 + 4.6 * j), (-7.6, 7 + 6.4 * j), (0, 7 + 4 * j), (3, 3))), GUM[0])
    hm = f.form(K((-17.4, 1.6), (-13, -3.6), (-6, -8), (3, -12), (13.6, -19, 1), (13, -8), (12, 2), (7, 7), (-2, 7.4 - 2.4 * min(1, j * 3)), (-12, 6.6 - 1.6 * min(1, j * 3))), A, 7, .08, .10); own |= hm
    f.stroke(K((-5, -7.6), (4, -10.6), (12.4, -17)), A[4], .8); f.stroke(K((4, -9), (9, -4), (9, 2)), A[1], .7); f.stroke(K((-16.6, 3.4), (-10, 4.6), (-1, 4.8), (5, 2.6), (7, -.6)), INKY[0] if j < .05 else A[0], .8); q = K((-14.4, -.6))[0]; f.flat((np.abs(X - q[0]) < .8) & (np.abs(Y - q[1]) < .7), A[0])
    # the near eye: a turret
    q = K((-2, -3.4))[0]; own |= f.orb(q[0], q[1], 6.9, 6.7, A, .10)[0]; L = o['look']; e = (q[0] + L[0] * 1.3, q[1] + L[1] * 1.3); d = np.hypot(X - e[0], Y - e[1]); f.flat((np.abs(d - 5) < .55) & (np.hypot(X - q[0], Y - q[1]) < 6), A[1]); g = (d < 3.9); sg = Y - e[1] > -3.9 + 7.8 * o['lid']; f.flat(g, A[1]); f.flat(g & sg, EYES[2]); f.flat((np.hypot(X - e[0] - L[0] * .9, Y - e[1] - L[1] * .7) < 1.7) & g & sg, INKY[0]); own &= ~g
    # his stripes are the other one, showing through
    X1, Y1 = (X - bx) * c + (Y - by) * o['up'] * s, -(X - bx) * s + (Y - by) * o['up'] * c; g = own & f.solid & (np.sin(X1 * .40 + .010 * (Y1 + 17) ** 2 * (1 if o['up'] > 0 else 1) + swap[0] * o['up']) > swap[1] + np.where((X1 < -19 * z + hd[0]) & (swap[1] > .1), .30, 0))
    a, b = np.array(A, np.uint8), np.array(B, np.uint8); rgb = f.rgb.copy()
    for k in range(5): f.rgb[g & (rgb == a[k]).all(-1)] = b[k]
    if o['glass'] > .02:                                          # not there: what is left is the air that goes round him
        k = o['glass']; whole = f.solid & ~before[0] | (f.rgb != before[1]).any(-1); i = whole.copy(); i[1:] &= whole[:-1]; i[:-1] &= whole[1:]; i[:, 1:] &= whole[:, :-1]; i[:, :-1] &= whole[:, 1:]; keep = np.hypot(X - q[0], Y - q[1]) < 5.4; cut = whole & ~keep
        if k < .99: cut &= (np.sin(Y * .62 + 4 * k) < 2.3 * k - 1.15)
        f.solid[cut] = before[0][cut]; f.rgb[cut] = before[1][cut]; f.glow(np.where(cut & (whole & ~i), .72, np.where(cut & (np.abs((Y1 * .5 + X1 * .16 + swap[0]) % 3.) < .5), .36, 0)), PSI)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); bx, by, br = p['board']; Bd = about((8, -51), br, (bx, by)); Q = lambda *L: [(CX + x, min(GROUND + .6, GROUND + y)) + tuple(z) for x, y, *z in (Bd(q) for q in L)]; G = lambda *L: [(CX + q[0], min(GROUND + .6, GROUND + q[1])) + tuple(q[2:]) for q in L]
    # the post and its bit of ground
    f.form(G((-14, 1), (-8, -4), (2, -6.4), (13, -6.6), (22, -4), (30, 1)), PLANK, 3, -.12, .2); m = f.form([Q((5, -66))[0], Q((8, -69.4))[0], Q((11.4, -66))[0]] + G((12, -30), (12.6, -2), (4, -2), (4.4, -30)), PLANK, 4, .04, .2); f.stroke(G((8, -36), (9, -22), (8.4, -8)), PLANK[1], .6)
    for x, h in ((-9, 5), (-4, 7), (15, 8), (20, 6), (25, 4)): f.form(G((x - 2, .4), (x - 1.4 + (x % 3), -h, 1), (x + 2, .4)), TUFT, 2, .2)
    # one board that points both ways
    m = f.form(Q((-46, -51.4, 1), (-36, -60, 1), (-10, -59), (14, -59.6), (40, -59, 1), (50, -51, 1), (40, -43, 1), (12, -43.8), (-12, -43.2), (-36, -43, 1)), PLANK, 3, .16, .10, soft=True); f.stroke(Q((-38, -56.6), (-10, -56.2), (20, -56.8), (41, -56)), PLANK[4], .5); f.stroke(Q((-39, -45.6), (-8, -45.2), (24, -45.8), (41, -45.2)), PLANK[1], .6)
    for x in (-37, 41): q = Q((x, -51))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1.3, INKY[0]); f.flat(np.hypot(X - q[0] + .5, Y - q[1] + .6) < .6, PLANK[4])
    o = Q((-19, -53.6))[0]; t = math.atan2(Q((20, -53.6))[0][1] - o[1], Q((20, -53.6))[0][0] - o[0]); u, v = (X - o[0]) * math.cos(t) + (Y - o[1]) * math.sin(t), -(X - o[0]) * math.sin(t) + (Y - o[1]) * math.cos(t); i, k = np.floor(v).astype(int), np.floor(u).astype(int); g = (i >= 0) & (i < 5) & (k >= 0) & (k < len(WORDS[0])); T = np.zeros((H, W), bool); A = np.array([[q == '#' for q in r] for r in WORDS]); T[g] = A[i[g], k[g]]; f.flat(T & m, INKY[1])
    for w in ('b', 'a'):
        if w not in p['hide']: one(f, {**ONE, **p[w]}, (p['wave'], p['thr']))
    f.p = p; return f
def idle(i):                                                      # each eye goes its own way; half way round, he is the other one for a while
    t, b, l, l2, l3 = sway(i); th = {10: .55, 11: .25, 12: -.2, 13: -.7, 14: -1.2, 15: -1.2, 16: -1.2, 17: -1.2, 18: -.7, 19: -.2, 20: .25, 21: .55}.get(i, .72); see = lambda k: ((-1.2, .3), (1., -.6), (0., 1.5), (-1.2, -.7), (.9, .5))[(k // 5) % 5]; f1, f2 = ({16: -2.6, 17: -4.4, 18: -3.}.get(i, 0) for _ in range(2))
    a = dict(arch=1.3 * b, head=(-.7 * b, -.5 * b, .03 * l), tail=(.6 * l, -.8 * l2), roll=1 - .035 * (1 + l3), look=see(i), look2=see(i + 7), lid={7: .7, 8: 1., 9: .5}.get(i, .24), feet=((f1 * .4, f1), (0, 0), (0, 0), (0, 0))); b_ = dict(arch=1.3 * l3, head=(-.7 * l3, -.5 * l3, .03 * l2), tail=(.6 * l2, -.8 * l3), roll=1 - .035 * (1 + b), look=see(i + 12), look2=see(i + 3), lid={19: .8, 20: 1., 21: .6}.get(i, .42), up=-1)
    return figure(a=a, b=b_, wave=tau * t, thr=th)
LK = dict(look=(-1.9, .2), look2=(-1.5, .2), lid=.12)
def two(a, b, **kw): return dict(a=a, b={**b, 'up': -1}, **kw)
AT = [None, two(dict(LK, at=(4, 0), head=(3, 1, .08), arch=2, roll=1.), dict(LK, at=(3, 0), head=(3, 1, .08), arch=1.4), wave=.5), two(dict(LK, at=(8, 0), rot=.03, head=(9, 2, .16), arch=5, jaw=.2, feet=((3, -2), (0, 0), (2, -3), (0, 0))), dict(LK, at=(7, 0), rot=.03, head=(7, 2, .14), arch=4, jaw=.12), board=(1, 0, .02), wave=1.2, thr=.6), two(dict(LK, at=(11, 0), rot=.05, head=(12, 4, .24), arch=8, jaw=.4, lid=0., feet=((6, -4), (0, 0), (5, -5), (0, 0)), tail=(-2, 1)), dict(LK, at=(10, 0), rot=.05, head=(11, 4, .22), arch=7, jaw=.35, lid=0., tail=(-2, 1)), board=(2, 0, .035), wave=2., thr=.5),
    two(dict(LK, at=(-7, 0), rot=-.03, head=(-5, -1, -.06), arch=-2, jaw=1., lid=0., roll=.86, tongue=((-52, -20), (-64, -25), (-76, -18)), feet=((-6, -3), (0, 0), (-8, -4), (3, 0))), dict(LK, at=(-6, 0), rot=-.03, head=(-5, -1, -.06), arch=-2, jaw=.9, lid=0., roll=.86, tongue=((-50, -20), (-58, -15), (-66, -21))), board=(-2, 0, -.03), wave=2.8, thr=.35), two(dict(LK, at=(-14, 1), rot=-.05, head=(-10, -2, -.06), arch=-5, jaw=1.2, lid=.1, roll=.66, tongue=((-60, -20), (-84, -17), (-106, -13)), feet=((-9, -3), (4, 0), (-12, -5), (8, 0)), tail=(3, 0)), dict(LK, at=(-13, 1), rot=-.05, head=(-9, -2, -.06), arch=-5, jaw=1.1, lid=.1, roll=.68, tongue=((-58, -21), (-80, -22), (-97, -19)), tail=(3, 0)), board=(-4, 0, -.05), wave=3.6, thr=.2),
    two(dict(LK, at=(-10, 1), rot=-.03, head=(-6, -1, .02), arch=-1, jaw=1., lid=.45, roll=.78, tongue=((-58, -25), (-84, -20), (-108, -13)), feet=((-4, 0), (2, 0), (-6, 0), (4, 0))), dict(LK, at=(-9, 1), rot=-.03, head=(-6, -1, .02), arch=-1, jaw=.9, lid=.5, roll=.8, tongue=((-56, -16), (-78, -18), (-99, -19))), board=(-2, 0, -.02), wave=4.2, thr=.35), two(dict(at=(3, 0), rot=.03, head=(5, -1, .12), arch=4, jaw=.8, lid=.7, roll=1., tongue=((-46, -30), (-58, -16), (-68, -27)), feet=((2, 0), (0, 0), (2, 0), (0, 0))), dict(at=(3, 0), rot=.03, head=(4, -1, .10), arch=3, jaw=.8, lid=.7, tongue=((-46, -14), (-56, -27), (-64, -18))), board=(1, 0, .02), wave=4.9, thr=.5),
    two(dict(at=(3, 0), head=(3, -3, .16), arch=3, jaw=.12, lid=.9, look=(.6, .8)), dict(at=(2, 0), head=(3, -2, .14), arch=2, jaw=.1, lid=.95, look=(-.8, .6)), wave=5.6, thr=.65), two(dict(at=(1, 0), head=(1, -1, .05), arch=1, lid=.5), dict(at=(.6, 0), head=(1, -.6, .04), arch=.6, lid=.6, look=(1.2, .4), look2=(-.8, -.4)), wave=6., thr=.72)]
def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i])
    if i in (5, 6): [f.glow(blast(CX + x, GROUND + y, 20 if i == 5 else 19, 1. if i == 5 else .40, 3 + k) * (~f.solid), PSI) for k, (x, y) in enumerate(((-114, -72), (-106, -28)))]
    return f
ASK = ('.####.', '##..##', '##..##', '....##', '...##.', '..##..', '..##..', '......', '..##..', '..##..')
def ask(f, x, y, up, k):                                          # one asks. The other one, upside down, begins to ask
    u, v = np.floor(X - CX - x).astype(int) + 3, np.floor((Y - GROUND - y) * up).astype(int) + 5; u = u if up > 0 else 5 - u; g = (u >= 0) & (u < 6) & (v >= 0) & (v < 10); T = np.zeros((H, W)); A = np.array([[q == '#' for q in r] for r in ASK]) * 1.; T[g] = A[v[g], u[g]]; f.glow(T * k * (~f.solid), PSI)
DN, UP = dict(look=(0., 2.), look2=(-.6, 1.2)), dict(look=(0., -2.), look2=(-.6, -1.2))
CT = [None, two(dict(DN, head=(0, 1, -.08), lid=.3), dict(UP, head=(0, 1, -.08), lid=.3), wave=.8, thr=.6), two(dict(DN, head=(1, 0, -.14), lid=.1, jaw=.15), dict(UP, head=(1, 0, -.14), lid=.1, jaw=.15), wave=1.8, thr=.2), two(dict(DN, head=(2, -1, -.06), lid=0., glass=.35), dict(UP, head=(2, 1, -.12), lid=0.), wave=2.8, thr=.86), two(dict(look=(-1.4, 0), look2=(1, 0), lid=.1, glass=.7), dict(UP, lid=0., glass=.3), wave=3.8, thr=.86), two(dict(look=(1.4, 0), lid=.2, glass=1.), dict(look=(-1.4, 0), lid=.1, glass=.7), wave=4.8, thr=.86), two(dict(look=(-1.4, .4), lid=.2, glass=1.), dict(look=(1.4, -.2), lid=.2, glass=1.), wave=5.8, thr=.86), two(dict(look=(0, 1.6), lid=1., glass=.8), dict(look=(0, -1.6), lid=.2, glass=1.), wave=6.8, thr=.86), two(dict(DN, lid=.3, glass=.35), dict(UP, lid=1., glass=.75), wave=7.8, thr=.86), two(dict(DN, lid=.2, head=(0, -1, .05)), dict(UP, lid=.3, glass=.3), wave=8.8, thr=.86), two(dict(lid=.6, head=(0, 0, .02)), dict(lid=.7, look=(1.2, .4), look2=(-.8, -.4)), wave=10.4, thr=.55), None]
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8: k = (.6, .85, 1., .9, .6)[i - 4]; ask(f, 2, -77 - (i % 2), 1, k * (i > 4)); ask(f, -2, -26 + (i % 2), -1, k * (i > 4))
    return f
OW = dict(lid=0., look=(.4, -.4), look2=(-.8, -.8))
HT = [two(dict(OW, at=(15, -5), rot=.28, head=(6, -3, .30), jaw=1., arch=4, roll=.7, feet=((-6, -8), (0, 0), (-9, -10), (2, -2))), dict(OW, at=(10, 1), rot=.18, head=(5, -2, .26), jaw=.9, arch=3, roll=.75, feet=((-5, -6), (0, 0), (-8, -7), (0, 0))), board=(6, -1, .10), wave=1., thr=.1), two(dict(OW, at=(24, -9), rot=.46, head=(8, -5, .40), jaw=1.2, arch=6, roll=.5, feet=((-9, -11), (-3, -6), (-12, -12), (-2, -8))), dict(OW, at=(17, 3), rot=.32, head=(7, -3, .34), jaw=1.1, arch=5, roll=.55, feet=((-8, -9), (0, 0), (-10, -10), (0, 0))), board=(9, -1, .16), wave=2., thr=-.3),
    two(dict(at=(14, -1), rot=.10, head=(3, 1, .10), jaw=.5, lid=.5, look=(1, 1), look2=(-1, 1), roll=.9, feet=((-3, -4), (0, 0), (-4, -4), (0, 0))), dict(at=(12, 0), rot=.08, head=(3, 1, .10), jaw=.4, lid=.6, look=(-1, 1), look2=(1, 1), roll=.9), board=(4, 0, -.06), wave=3., thr=-1.2), two(dict(at=(8, 0), rot=-.03, head=(-1, 2, -.05), arch=2, lid=.7, look=(1, .4)), dict(at=(6, 0), rot=-.02, head=(-1, 2, -.05), arch=2, lid=.7), board=(2, 0, .04), wave=4., thr=-.5), two(dict(at=(3, 0), head=(1, 0, .03), lid=.4, arch=1), dict(at=(2, 0), head=(1, 0, .03), lid=.5, arch=1), board=(1, 0, -.02), wave=5., thr=.2), two(dict(at=(1, 0), lid=.35), dict(at=(.5, 0), lid=.5, look=(1.2, .4), look2=(-.8, -.4)), wave=5.8, thr=.6)]
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
FLAT = dict(up=-1, skin=1, lid=1., look=(0, 0), look2=(0, -1), jaw=.35, tongue=((-44, -21), (-49, -26), (-54, -33)))
DT = [HT[0], HT[1], two(dict(at=(13, -1), rot=.08, head=(2, 0, .08), jaw=.6, lid=.2, look=(0, 2.), look2=(1, 1)), dict(at=(11, 0), rot=.06, head=(2, 0, .08), jaw=.6, lid=.2, look=(0, -2.), look2=(1, -1)), board=(3, 0, -.05), wave=3., thr=-1.2), two(dict(DN, at=(10, 0), head=(2, 1, -.10), jaw=.3, lid=0.), dict(UP, at=(8, 0), head=(2, 1, -.10), jaw=.4, lid=0., glass=.35), board=(2, 0, .03), wave=4., thr=.2), two(dict(DN, at=(8, 0), head=(3, 2, -.24), jaw=.5, lid=0.), dict(UP, at=(7, 0), head=(3, 2, -.2), jaw=.7, lid=0., glass=.7), wave=5., thr=.8), two(dict(DN, at=(7, 0), head=(4, 3, -.30), jaw=.7, lid=0., feet=((-3, -5), (0, 0), (-4, -6), (0, 0))), dict(UP, at=(6, 0), lid=.6, glass=1.), wave=6., thr=1.1),
    dict(a=dict(at=(2, -2), rot=-.32, head=(0, -2, .16), jaw=1.1, lid=0., look=(-1, 1), look2=(-1, .6), roll=.7, arch=2, feet=((-6, -8), (0, 0), (-10, -10), (2, -4))), hide=('b',), board=(-2, 0, -.10), wave=6., thr=2.), dict(a=dict(at=(-34, 4), rot=-1.45, head=(2, -3, .3), jaw=1.2, lid=0., look=(-1, 0), look2=(-1, 0), roll=.45, arch=3, feet=((-7, -6), (-6, -5), (-8, -8), (4, -6))), hide=('b',), board=(0, 0, -.22), wave=6., thr=2.), dict(a=dict(FLAT, at=(-22, 9), rot=-.06, head=(1, 5, .2), jaw=.8, lid=.6, roll=.6, arch=-4, feet=((-3, -4), (4, -5), (-6, -2), (-2, -6))), hide=('b',), board=(0, 0, -.30), wave=6., thr=2.), dict(a=dict(FLAT, at=(-22, 13.4), head=(0, 2, .05), roll=.35, feet=((2, 2), (-2, 3), (4, 1), (2, 4)), tail=(2, 6)), hide=('b',), board=(0, 0, -.24), wave=6., thr=2.), dict(a=dict(FLAT, at=(-22, 13.4), head=(0, 1, 0.), roll=.18, feet=((3, 4), (-3, 5), (5, 3), (3, 5)), tail=(1, 8)), hide=('b',), board=(0, 0, -.27), wave=6., thr=2.)]
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (8, 9): dust(f, CX - 24, GROUND - 1, 8, 36, 1. - .4 * (i - 8), 3)
    if i == 5: ask(f, -2, -26, -1, .8)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'salamander', PSI, LIME
