"""El Mariscal Sin Ejército: what came back of his four regiments was the laundry. He hung it on a beam, tied the beam to his back, and has not missed a parade since."""
import kit; CANVAS = (404, 226, 236, 202); kit.canvas(*CANVAS)
from kit import *
OCHRE = ramp('2a130e', '6b3a16', 'b0741e', 'dfae3c', 'f8e494'); TEAL = ramp('071c28', '10404c', '217076', '58aea2'); COAT = ramp('2c2a48', '6f7598', 'b4bccc', 'e6ebea', 'ffffff'); GOLD = ramp('4a2410', 'a5681c', 'eab838', 'fff0a8'); RED = ramp('38081a', '86142a', 'cc3038', 'f8806a'); BOOT = ramp('07060e', '181726', '333349', '6b6f8c'); SKIN = ramp('33182c', '7c4a56', 'b88478', 'dcb49c', 'f6dcc4'); WOOD = ramp('241016', '54301f', '8c5a34', 'c49458')
SOUL = ramp('0e3b4e', '1c7c8c', '56c8b8', 'b8f8dc', 'ffffff')
PALETTE = OCHRE + TEAL + COAT + GOLD + RED + BOOT + SKIN + WOOD
XS = (-65., -38., 40., 67.)                                       # where each one hangs from the beam: the fusilier, the grenadier, the dragoon and the cook
#  a man: w how he swings from his nail, c how his legs lag behind that, g where his gun points and (u, v) where he has it, up: lifted by the string, hat: moved and turned, fold: 0 on parade, 1 laundry, soul: who is inside
def M(w=0., c=0., g=-1.62, u=-11., v=58., up=0., hat=(0., 0., 0.), fold=0., soul=0., x=0.): return dict(w=w, c=c, g=g, u=u, v=v, up=up, hat=hat, fold=fold, soul=soul, x=x)
#  drop: how far his hips have come down; ka, fa, kb, fb: knees and feet, front and back; e1, h1, sa: elbow and hand of the sabre and where it points (0 up, negative to the left); e2, h2: the other arm; flag: the colours in that hand (turn, how much is unfurled); beam: how it tilts, None: it has come off; hat: his; jaw, eye, brow; cape: the wind in it; shots: the muzzles that have just spoken; salute; ghosts: those who come for him
BASE = dict(x=0., y=0., lean=0., sq=1., drop=0., ka=(-8., -30.), fa=(-10., 0.), kb=(9., -30.), fb=(11., 0.), e1=(-27., -74.), h1=(-28., -88.), sa=-.36, sword=1, e2=(26., -76.), h2=(13., -62.), flag=None, beam=0., by=0., men=(M(), M(), M(), M()), head=(0., 0., 0.), hat=(0., 0., 0.), jaw=0., eye=.9, brow=0., cape=0., shots=(), ghosts=(), t=0., wave=0., floor=None, gaze=(-1.2, .2), turn=0., tracers=(), smoke=())
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); B = bend(p['x'], p['y'] - p['drop'], p['lean'], p['sq'], 1., 110.); P = lambda *L: [B(q) for q in L]; G = lambda q: (CX + p['x'] + q[0], min(GROUND + .5, GROUND + q[1])) + tuple(q[2:]); t = p['t']; allp = np.ones((H, W), bool)
    # ---- the beam: it was the axle of the last cannon
    bt = p['beam']; bm = None if bt is None else about((0, -101), bt, (0, -p['by'])); f.muzzle = {}; yaw = math.cos(p['turn'])
    if bm:
        L = [B(bm(q)) for q in ((-79 * yaw, -103), (-40 * yaw, -101.6), (0, -101), (40 * yaw, -101.6), (81 * yaw, -103))]; f.limb(L, (2.6, 3., 3.2, 3., 2.6), WOOD, .04, lambda q, d: .20 * (noise(q * 60, d * 2, 5) - .5), n=90)
        for u in (-79 * yaw, 81 * yaw): z = B(bm((u, -103))); f.orb(z[0], z[1], 3.4, 3.9, GOLD, .1)
        for u in XS: z = B(bm((u * yaw, -102.4))); f.slab([(z[0] - 1.6, z[1] - 4), (z[0] + 1.6, z[1] - 4), (z[0] + 1.6, z[1] + 4), (z[0] - 1.6, z[1] + 4)], GOLD, .5)
    elif p['floor']: a, b = G(p['floor'][0]), G(p['floor'][1]); f.limb([a, b], (2.8, 2.8), WOOD, .0, n=90)
    # ---- the army
    def musket(c, a, cook, lo):
        co, si = math.cos(a), math.sin(a); s = 1 if co <= 0 else -1; Q = lambda *L: [(c[0] + u * co + v * si * s, c[1] + u * si - v * co * s) + tuple(z) for u, v, *z in L]
        if cook:                                                    # the biggest gun in the kitchen
            f.form(Q((-22, 5.6, 1), (-23, -.6, 1), (-9, -2.2), (2, -2), (2, 2.2), (-9, 2.6)), WOOD, 3, .06 + lo); f.form(Q((-2, -2.4, 1), (14, -2.6), (22, -6.4, 1), (23, 0), (22, 6.4, 1), (14, 2.6), (-2, 2.4, 1)), GOLD, 3, .02 + lo); q = Q((22.4, 0))[0]; f.stroke(Q((22, -5.6), (22.6, 0), (22, 5.6)), GOLD[0], .9); return q
        f.limb(Q((-4, -1.2), (12, -1.4), (30, -1.4)), (1.35, 1.25, 1.2), BOOT, .30 + lo, n=26); f.slab(Q((29, -.4), (31, -2.4), (44, -1.2), (31, .8)), COAT, .86 + lo, .2); f.form(Q((-24, 5.2, 1), (-25, -.8, 1), (-10, -2.6), (4, -2.2), (19, -.6), (19, 1.2), (4, 1.6), (-9, 2.4)), WOOD, 3, .08 + lo)
        for u in (6, 16): f.stroke(Q((u, -2.6), (u, 1.6)), GOLD[2], .7)
        q = Q((-4, -3))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1.5, GOLD[2]); return Q((31, -1.4))[0]
    def man(k):
        d = p['men'][k]; fo = d['fold']; lo = (-.02, .03, .0, -.04)[k]; hp = B(bm((XS[k] * yaw, -103))) if bm else (CX + p['x'] + XS[k], GROUND - 104); hp = (hp[0] + d['x'], hp[1] - d['up'])
        def J(q):                                                   # they hang: everything is measured down from the nail
            u, v = q[0], q[1]
            if fo: z = 1 - .84 * fo; return (hp[0] + u * (1 + .5 * fo) + d['w'] * 30 * (v / 104.) + fo * 4 * math.sin(v * .13 + k), min(GROUND + .5, GROUND - (104 - v) * z * (1 - .3 * fo * abs(u) / 14.))) + tuple(q[2:])
            a = d['w'] + d['c'] * max(0, v / 104.) ** 1.5; return (hp[0] + math.sin(a) * v + math.cos(a) * u, min(GROUND + .5, hp[1] + math.cos(a) * v - math.sin(a) * u)) + tuple(q[2:])
        Q = lambda *L: [J(q) for q in L]; ha = about((0, 30), d['hat'][2], d['hat'][:2]); o_ = J((d['hat'][0], 30)); T = (lambda *L: Q(*[ha(q) for q in L])) if fo < .02 else (lambda *L: [(o_[0] + ha(q)[0] - d['hat'][0], min(GROUND + .5, o_[1] + ha(q)[1] - 30)) + tuple(q[2:]) for q in L]); FACE = (TEAL, RED, TEAL, COAT)[k]
        if bm and fo < .5: f.stroke([hp, T((0, 14))[0]], COAT[2], .5, allp)
        for s in (1, -1):                                           # breeches with nobody to iron them, boots with nobody to polish them
            m, q, _ = f.limb(Q((s * 4.4, 68), (s * 5.4, 80), (s * 4.6, 92)), (4.4, 4.2, 3.), COAT, -.14 - .06 * (s > 0) + lo, lambda q, d: .14 * np.sin(q * 9 + d * 3), n=22); f.form(Q((s * 4.6 - 3.8, 88, 1), (s * 4.6 + 3.8, 88, 1), (s * 4.6 + 3.4, 104, 1), (s * 4.6 - 8, 104.4, 1), (s * 4.6 - 7.4, 100.6), (s * 4.6 - 3, 98)), BOOT, 3, .10 + lo); f.stroke(Q((s * 4.6 - 1.6, 90), (s * 4.6 - 1.4, 98)), BOOT[3], .5)
        c = J((d['u'], d['v'])); g = d['g']; di = (math.cos(g), math.sin(g)); near = (c[0] - di[0] * 9, c[1] - di[1] * 9); fwd = (c[0] + di[0] * 9, c[1] + di[1] * 9); lv = abs(math.cos(g)) > .6
        def arm(s, h, l2): a = J((s * 10.4, 43)); f.limb([a, ((a[0] + h[0]) / 2 + (s * 3.4 if not lv else 1), (a[1] + h[1]) / 2 + 4.6), h], (4.2, 3.9, 3.2), OCHRE, l2 + lo, lambda q, d: .12 * np.sin(q * 14 + d * 2), n=26); b = curve([a, ((a[0] + h[0]) / 2 + (s * 3.4 if not lv else 1), (a[1] + h[1]) / 2 + 4.6), h], .82); f.limb([tuple(b), h], (3.9, 3.6), FACE, l2 + .1 + lo, n=10)
        glove = lambda h: f.orb(h[0], h[1], 2.9, 2.6, COAT, .16)
        if fo < .5: arm(1 if not lv else -1, fwd if not lv else fwd, -.14); glove(fwd)
        m = f.form(Q((-5, 37), (-11.6, 40.4), (-13, 47), (-8.4, 60), (-9.6, 67), (-13, 76, 1), (-5, 78), (-.6, 66, 1), (4.6, 78), (13, 76, 1), (9.6, 67), (8.4, 60), (13, 47), (11.6, 40.4), (5, 37)), OCHRE, 7, .06 + lo, .16, k)
        f.slab(Q((-4.6, 38), (4.6, 38), (3.4, 60), (-3.4, 60)), FACE, .62 + lo, .2); [f.slab(Q((s * 1.6, 68), (s * 5, 77.6), (s * 9.6, 76.6)), FACE, .66 + lo) for s in (-1, 1)]
        if k < 3:
            for a, b in (((-9, 40.6), (7, 65)), ((9, 40.6), (-7, 65))): f.stroke(Q(a, ((a[0] + b[0]) / 2, 53), b), COAT[3 if a[0] < 0 else 2], 1.25, m)
            q = J((0, 53.4)); f.orb(q[0], q[1], 2.2, 2.4, GOLD, .16)
        else:                                                       # the cook kept his apron on
            f.form(Q((-7.6, 56, 1), (7.6, 56, 1), (9.4, 76), (5, 84), (-5, 84), (-9.4, 76)), COAT, 5, .02, .1, 3); f.stroke(Q((-7, 56.6), (7, 56.6)), COAT[1], .6); q = J((-2, 70)); f.flat(np.hypot((X - q[0]) / 3.4, (Y - q[1]) / 2.4) < 1, OCHRE[2]); q = J((4, 75)); f.flat(np.hypot((X - q[0]) / 1.7, (Y - q[1]) / 2) < 1, RED[1])
        for v in (43, 48, 58): [f.flat(np.hypot(X - J((s, v))[0], Y - J((s, v))[1]) < 1., GOLD[2]) for s in (-5.8, 5.8)] if k < 3 else None
        if k == 0: q = J((7.6, 63)); f.flat(np.hypot(X - q[0], Y - q[1]) < 2.4, OCHRE[4]); f.flat(np.hypot(X - q[0], Y - q[1]) < 1.7, BOOT[0])               # that is the one that did it
        if k == 1: f.slab(Q((-9.6, 69), (-4, 68.4), (-3.6, 74.6), (-9.8, 75.2)), TEAL, .7, .2); [f.stroke(Q((-9.4 + 2 * j, 68), (-9.2 + 2 * j, 70)), COAT[3], .4) for j in range(3)]
        if k == 2: [f.stroke(Q((6 + j * 1.6, 44 + j * 5), (10 - j, 45.6 + j * 5)), COAT[3], .45) for j in range(4)]
        if fo >= .5: musket((hp[0] - 9, GROUND - 3), -math.pi + .02 * (k - 1), k == 3, lo - .04)
        if fo < .5: f.muzzle[k] = musket(c, g, k == 3, lo); arm(-1 if not lv else 1, near, .02); glove(near)
        for s in (-1, 1): q = J((s * 11, 41)); f.form([(q[0] - 4.4, q[1] + .6), (q[0] - 3, q[1] - 2.4), (q[0] + 3, q[1] - 2.4), (q[0] + 4.4, q[1] + .6), (q[0] + 4, q[1] + 3.6, 1), (q[0] - 4, q[1] + 3.6, 1)], RED if k == 1 else GOLD, 2, .06 + lo)
        # the collar: there is a broomstick in it, and nothing else
        q = J((0, 37.6)); f.form(Q((-6, 41), (-6.4, 35), (0, 33.4), (6.4, 35), (6, 41), (0, 42.6)), FACE, 3, .06 + lo); f.flat(poly(Q((-5.2, 35.4), (0, 34), (5.2, 35.4), (3.4, 38.4), (-3.4, 38.4))), BOOT[0])
        if fo < .6: f.limb([J((0, 38)), T((0, 24))[0]], (1.5, 1.5), WOOD, .1, n=14)
        if d['soul'] > .05:                                         # for as long as the colours are up
            q = T((0, 32.6))[0]; m = np.hypot((X - q[0]) / 6.2, (Y - q[1]) / 6.4) < 1; f.glow(np.where(m, d['soul'] * (1.02 - .42 * np.hypot((X - q[0] + 1.4) / 6.2, (Y - q[1] + 1.4) / 6.4)), 0), SOUL); a = (((np.abs(X - q[0] + 3.2) < .9) | (np.abs(X - q[0] - 1.4) < .9)) & (np.abs(Y - q[1] + .4) < 1.5)) | (np.abs(np.hypot(X - q[0] + .9, (Y - q[1] - 1.6)) - 2.4) < .55) & (Y > q[1] + 2.4); f.flat(a & m, TEAL[0])
        if k == 0:
            f.form(T((-6.8, 29), (-8.8, 15, 1), (0, 13.6), (8.8, 15, 1), (6.8, 29), (0, 30.4)), BOOT, 5, .12); f.stroke(T((-8, 16.6), (0, 15.4), (8, 16.6)), GOLD[2], .8); f.form(T((-8.4, 28), (0, 29.6), (7, 28), (3, 31.8), (-6, 32.6), (-10.4, 31)), BOOT, 2, .22); f.form(T((-5.6, 20), (-1.6, 17.6, 1), (2.4, 20), (1.6, 25), (-1.6, 27), (-4.8, 25)), GOLD, 2, .14); q = T((-1, 10.4))[0]; f.orb(q[0], q[1], 3., 3.8, RED, .1)
        elif k == 1:
            f.form(T((-8, 30), (-9, 22), (-5.6, 11), (0, 3, 1), (5.6, 11), (8.6, 22), (7.6, 30), (0, 31.6)), RED, 5, .06); f.form(T((-8.4, 30.6), (-8, 20), (-4.6, 11.4), (-1.4, 7.4, 1), (2.6, 12), (5.6, 20), (6, 30.6), (-1, 32)), GOLD, 4, .06); q = T((-1.4, 21))[0]; f.flat((np.abs(X - q[0]) + np.abs(Y - q[1]) < 4.6), RED[1]); f.flat(np.abs(X - q[0]) + np.abs(Y - q[1]) < 2.4, GOLD[3]); q = T((0, 2.4))[0]; f.orb(q[0], q[1], 2.8, 2.6, COAT, .14)
        elif k == 2:
            w = 6 * d['w'] + 3 * d['c']; f.limb(T((2, 11), (9, 12), (14 + w, 20), (15 + 2 * w, 32)), (2.6, 4., 3.8, 1.2), BOOT, .10, lambda q, d: .2 * np.sin(d * 7 + q * 4), n=30); f.form(T((-8, 30), (-8.4, 22), (-3.6, 15.4), (3.4, 15.4), (8, 22), (8, 31), (0, 29.4)), GOLD, 5, .04); f.form(T((-4, 17), (-3.6, 10.6), (2, 9.6), (6, 14), (3, 17)), GOLD, 2, .14); f.form(T((-8.6, 27.6), (0, 27), (6, 28), (0, 30.6), (-7, 31.8), (-12, 31)), GOLD, 2, .2); f.stroke(T((-7.6, 25.6), (0, 24.6), (7.6, 26)), GOLD[0], .6)
        else:
            f.form(T((-6.6, 30), (-6.4, 22), (6.4, 22), (6.6, 30), (0, 31.4)), COAT, 3, .04); [f.stroke(T((u, 22.6), (u, 30)), COAT[1], .4) for u in (-3.6, 0, 3.6)]
            for u, v, r in ((5.6, 17, 5.), (-5.8, 17.4, 5.2), (0, 14, 6.2)): q = T((u, v))[0]; f.orb(q[0], q[1], r, r * .86, COAT, .08, tex=.1)
    order = (3, 2, 0, 1); [man(k) for k in order if p['men'][k]['fold'] < .3 or 1]
    # ---- the cape, which was the tent
    w = p['cape']; m = f.form(P((-13, -96), (13, -97), (21, -78), (25 + w * .5, -50), (27 + w, -22), (21 + w * 1.2, -12, 1), (14 + w, -17), (8 + w, -10, 1), (0 + w * .8, -16), (-7 + w * .8, -10, 1), (-13 + w * .7, -18), (-20 + w * .5, -13, 1), (-20 + w * .3, -48), (-17, -78)), TEAL, 9, -.04, .1)
    for a, b in ((-9, -14), (6, 9), (16, 21)): f.stroke(P((a, -80), (a * 1.1 + w * .3, -50), (b + w * .8, -20)), TEAL[0], .9, m)
    f.stroke(P((20, -70), (24 + w * .5, -44), (25 + w, -20)), TEAL[3], .6, m); f.form(P((9 + w * .6, -40), (17 + w * .6, -41), (18 + w * .8, -30), (10 + w * .8, -29)), OCHRE, 2, .0); [f.stroke(P((9 + 2.4 * j + w * .6, -42), (9 + 2.4 * j + w * .6, -39)), COAT[3], .4) for j in range(4)]
    # ---- legs: a leg and its boot are one thing
    def leg(h, kn, ft, lo):
        a, b, c = B(h), G(kn), G((ft[0], ft[1] - 5)); mid = ((b[0] + c[0]) / 2 + .8, (b[1] + c[1]) / 2); pts = [a, ((a[0] + b[0]) / 2 - .8, (a[1] + b[1]) / 2), b, mid, c]; m, q, d = f.limb(pts, (7.4, 7., 5.6, 5.4, 4.), BOOT, .12 + lo, lambda q, d: .10 * np.sin(q * 20), n=54); f.stroke([(a[0] + 2, a[1]), ((a[0] + b[0]) / 2 + 2, (a[1] + b[1]) / 2), (b[0] + 1.6, b[1] - 2)], GOLD[2 if lo > 0 else 1], .8, m); bt = m & (q > .47); f.ink(bt, BOOT, np.where(bt, .10 + lo + .70 * np.exp(-((d - .15) / .5) ** 2) * ((X < curve(pts, .7)[0] + 1.)), 0), .3); f.flat(bt & (q < .53), BOOT[3]); f.flat(m & (np.abs(q - .47) < .012), BOOT[0])
        x, y = c[0], c[1] + 5; f.form([(x - 13, y + .4, 1), (x - 12.4, y - 3.4), (x - 5, y - 7), (x + 3.6, y - 8), (x + 4.4, y + .4, 1)], BOOT, 4, .14 + lo); f.stroke([(x - 10, y - 3.4), (x - 5, y - 5.6)], BOOT[3], .6); f.stroke([(x + 4, y - 3.6), (x + 8.4, y - 4.4)], GOLD[2], .8, allp); f.flat(np.abs(X - x - 9) + np.abs(Y - y + 4.4) < 2.2, GOLD[3])
    leg((5, -58), p['kb'], p['fb'], -.12); leg((-4, -58), p['ka'], p['fa'], .06)
    # ---- the arm that is not the sabre's, when it goes behind
    def left():
        a, e, h = B((13, -90)), B(p['e2']), B(p['h2']); m, q, d = f.limb([a, ((a[0] + e[0]) / 2 + 1.4, (a[1] + e[1]) / 2 - .6), e, ((e[0] + h[0]) / 2, (e[1] + h[1]) / 2), h], (5.8, 5.4, 4.8, 4.4, 3.6), COAT, -.06, lambda q, d: .10 * np.sin(q * 26 + d * 2), n=46); c = m & (q > .70); f.ink(c, TEAL, np.where(c, .62 - .3 * d, 0), .3); f.flat(m & (np.abs(q - .71) < .016), GOLD[2]); f.orb(h[0], h[1], 4., 3.6, COAT, .14, line=TEAL[0]); [f.stroke([(h[0] - 2.4, h[1] - 1.4 + 1.8 * j), (h[0] + .6, h[1] - 1 + 1.9 * j)], COAT[1], .45) for j in range(3)]
    def colours():                                                  # sewn from the four of them
        r, un = p['flag']; h = B(p['h2']); n = (math.sin(r), -math.cos(r)); z = lambda u, v=0.: (h[0] + n[0] * u - n[1] * v, h[1] + n[1] * u + n[0] * v); f.limb([z(-26), z(66)], (1.6, 1.4), WOOD, .14, n=60); L = 60 * un; wv = lambda q, o: (3 + 5 * q) * math.sin(q * 5.4 - tau * p['wave'] + o); up_ = [z(62 + wv(j / 12, 0) * un * .8 + 4 * j / 12, 2 + L * j / 12) for j in range(13)]; dn = [z(25 + wv(j / 12, .5) * un * .8 + 1 * j / 12 + (3 if j % 2 and j > 8 else 0), 2 + L * j / 12 * (.96 if j % 2 else 1.02)) for j in range(13)]
        m = poly(up_ + dn[::-1]); co, si = math.cos(r), math.sin(r); u = ((X - h[0]) * co + (Y - h[1]) * si - 2) / max(1, L); v = -((X - h[0]) * n[0] + (Y - h[1]) * n[1]) * -1; vv = (v - 43 - 4 * u) / 18.5 - (3 + 5 * u) * .8 * un * np.sin(u * 5.4 - tau * p['wave'] + .25) / 18.5; sh = .52 + .22 * np.cos(u * 5.4 - tau * p['wave'] + .3)
        f.part(m, OCHRE, sh + .1); a = m & (u > .5) & (vv > 0); f.ink(a, RED, np.where(a, sh + .06, 0), .4); a = m & (u <= .5) & (vv <= 0); f.ink(a, TEAL, np.where(a, sh + .14, 0), .4); a = m & (u > .5) & (vv <= 0); f.ink(a, COAT, np.where(a, sh + .02, 0), .4); st = m & ((np.abs(vv) < .07) & ((u * 24) % 1 < .55) | (np.abs(u - .5) < .012) & ((vv * 6) % 1 < .55)); f.flat(st, BOOT[1])
        d = np.hypot((u - .5) * L / 11, vv * 18.5 / 11); f.flat(m & (d < 1.1), BOOT[1]); f.flat(m & (d < .95), GOLD[2]); an = np.arctan2(vv, (u - .5) * 3); f.flat(m & (d < .95) & (d > .5) & (np.cos(an * 8) > .2), GOLD[3]); f.flat(m & (d < .44), RED[2])
        q = z(68); f.form([z(65, -2.4), z(68, -3), z(75) + (1,), z(68, 3), z(65, 2.4)], GOLD, 2, .16)
    if p['flag']: colours(); left()
    elif p['h2'][1] < -84: left()
    # ---- the coat: pressed every morning, and on the morning after as well
    f.form(P((4, -66), (11, -62), (17 + w * .3, -46), (17 + w * .5, -28, 1), (10 + w * .5, -31), (6, -50)), COAT, 5, -.16)
    m = f.form(P((-6, -97), (-14, -93), (-15.6, -84), (-11, -72), (-9.6, -62), (-14, -44), (-13, -30, 1), (-7, -36), (-1, -56, 1), (4, -57, 1), (9, -44), (13, -40, 1), (12, -52), (10.6, -63), (12, -73), (16, -84), (14.6, -93), (6, -97)), COAT, 9, .08); f.stroke(P((-12, -60), (-12, -46), (-11, -34)), COAT[1], .6, m); f.stroke(P((-9.4, -62), (0, -58.6), (10.4, -62.4)), COAT[1], .7, m)
    f.form(P((-6, -94), (-1, -91), (4, -94), (5., -80), (1.6, -64), (-1, -61), (-3.6, -64), (-7., -80)), TEAL, 4, .16)
    for j in range(5): y = -88 + 5.6 * j; k = 8.6 - .9 * j; f.stroke(P((-1 - k, y - 1), (-1, y + .8), (-1 + k, y - 1)), GOLD[2], .75); [f.flat(np.hypot(X - B((-1 + s * k, y - 1))[0], Y - B((-1 + s * k, y - 1))[1]) < 1.2, GOLD[3]) for s in (-1, 1)]
    f.limb(P((12, -92), (4, -80), (-5, -68), (-10.6, -60)), (2.6, 2.9, 2.9, 2.6), RED, .10, lambda q, d: .16 * np.sin(d * 5), n=40)
    for j, c in enumerate((GOLD, RED, GOLD)): q = B((9 - j * .6, -80 + 5 * j)); f.flat((np.abs(X - q[0]) < 1.4) & (np.abs(Y - q[1] + 1.6) < 1.8), TEAL[3]); f.orb(q[0], q[1] + 1.8, 2.1, 2.1, c, .2)
    f.form(P((-11.4, -63), (0, -59.6), (11.6, -63), (11.6, -58.4), (0, -54.8), (-11.4, -58.4)), RED, 3, .02); f.limb(P((-9, -58), (-11.4, -50), (-10.6 + w * .1, -43)), (2.4, 2.4, 3.), RED, .04, n=16)
    for s, u in ((-1, -11), (1, 11)): f.limb([B((u, -97)), B((u * .96, -86)), B((u * .8, -78))], (1.5, 1.5, 1.4), WOOD, .10, n=16)                          # the braces that hold the regiment
    if not p['flag'] and p['h2'][1] >= -84: left()
    # ---- the sabre
    def right():
        a, e, h = B((-13, -90)), B(p['e1']), B(p['h1'])
        def steel():
            r = p['sa']; n = (math.sin(r), -math.cos(r)); Z = lambda *L: [(h[0] + n[0] * u - n[1] * v, h[1] + n[1] * u + n[0] * v) + tuple(z) for u, v, *z in L]; f.form(Z((5, -2.4, 1), (26, -1.6), (46, -4.4), (58, -10.4, 1), (48, .6), (30, 3.4), (5, 2.6, 1)), COAT, 3, .16); f.stroke(Z((7, 1.4), (28, 1.8), (46, -1.6), (55, -7.6)), COAT[1], .6)
            for u in (22, 35): q = Z((u, 3.4))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1.2, COAT[0])
            f.limb(Z((-6, 0), (5, 0)), (1.9, 1.9), WOOD, .1, n=12); f.limb(Z((-7, 0), (-4, 6), (3, 6.4), (5.6, 1), (5, -5)), (1.6, 1.4, 1.5, 1.7, 1.4), GOLD, .12, n=26); q = Z((-7.4, 0))[0]; f.orb(q[0], q[1], 2.2, 2.2, GOLD, .16); f.limb([q, (q[0] + 2, q[1] + 6), (q[0] + 1 + w * .2, q[1] + 11)], (.9, 1., 2.2), RED, .16, n=14)
        if p['sword']: steel()
        m, q, d = f.limb([a, ((a[0] + e[0]) / 2 - 1.4, (a[1] + e[1]) / 2 - .6), e, ((e[0] + h[0]) / 2 - .4, (e[1] + h[1]) / 2 + .6), h], (5.8, 5.6, 5., 4.6, 3.8), COAT, .08, lambda q, d: .10 * np.sin(q * 26 + d * 2), n=46); c = m & (q > .70); f.ink(c, TEAL, np.where(c, .74 - .3 * d, 0), .3); f.flat(m & (np.abs(q - .71) < .016), GOLD[2]); f.orb(h[0], h[1], 4.1, 3.8, COAT, .2, line=TEAL[0]); [f.stroke([(h[0] - 3, h[1] - 1.8 + 1.9 * j), (h[0] + 1, h[1] - 1.6 + 2 * j)], COAT[1], .45) for j in range(3)]
    over = p['h1'][1] > -99
    if not over: right()
    def board(s):                                                   # epaulettes: the gold is real, the shoulders are not
        q = B((s * 14.4, -95)); f.form([(q[0] - 7.4, q[1] + 1), (q[0] - 5, q[1] - 3.4), (q[0] + 5, q[1] - 3.4), (q[0] + 7.4, q[1] + 1), (q[0] + 5, q[1] + 3.6), (q[0] - 5, q[1] + 3.6)], GOLD, 4, .10)
        for j in range(6): u = q[0] - 6 + 2.4 * j; f.limb([(u, q[1] + 2.4), (u + s * .4, q[1] + 8 + (j % 2))], (1.15, 1.), GOLD, .06 - .22 * (j % 2), n=8)
    board(1)
    if over: right()
    board(-1)
    # ---- the head: all bone and orders
    hx, hy, hr = p['head']; hd = about((0, -97), hr, (hx, hy), 1.13); h1_ = about((0, -97), hr, (hx, hy)); K = lambda *L: P(*[hd(q) for q in L]); j = p['jaw'] * 5
    f.form(K((-7, -101), (-7.6, -94), (0, -90), (8, -94), (8, -103)), TEAL, 4, .0); f.stroke(K((-7.4, -94.6), (0, -91), (7.8, -94.6)), GOLD[2], .8); f.form(K((-6, -99.4, 1), (-9.6, -103, 1), (-6, -92.6, 1)), COAT, 2, .1); f.form(K((6, -99, 1), (10.6, -103, 1), (7, -92, 1)), COAT, 2, -.04)
    m = f.form(K((-10, -123), (0, -126), (10.6, -122), (12.4, -114), (11, -105), (7.4, -98.6 + j * .4), (1, -95 + j), (-6.4, -94.6 + j), (-9.6, -99 + j * .8), (-10.4, -107), (-11.4, -114)), SKIN, 8, .06, .08)
    f.form(K((9, -116), (13.4, -118), (14.6, -113.6), (12.4, -108.4), (9.4, -109.6)), SKIN, 2, .04); f.stroke(K((11, -115.6), (12.6, -113.6), (11.4, -111)), SKIN[1], .5)
    f.flat(ring(K((2, -108), (7.4, -110), (8.4, -104), (5, -99.6 + j * .4), (2.6, -102.6))) & m, SKIN[1]); f.stroke(K((1.4, -108.4), (1.8, -103), (4, -98.8 + j * .6)), SKIN[0], .5, m)                                  # hollow cheek
    f.form(K((8, -120, 1), (12.6, -119), (12.4, -109), (9.4, -101 + j * .4), (4, -97 + j * .7), (5.4, -101.6 + j * .4), (8.6, -107)), COAT, 3, .06, .3, 2)
    e = K((3.4, -112.6))[0]; f.flat((np.hypot((X - e[0]) / 5.2, (Y - e[1]) / 4.6) < 1) & m, SKIN[1]); f.flat((np.hypot((X - e[0]) / 4.4, (Y - e[1]) / 3.7) < 1) & m, SKIN[0]); f.eye(e[0], e[1], 3.9, 3.2, FIRE, p['eye'], -.28 - .25 * p['brow'], SKIN[0], look=p['gaze'], cut=m); f.flat((np.abs(X - e[0] - p['gaze'][0] + .1) < .85) & (np.abs(Y - e[1] - .1) < 1.6 * p['eye']) & m, SKIN[0])
    f.stroke(K((11.4, -121), (0, -117.6), (-10.6, -112.4)), BOOT[1], .9, m); f.form(K((-11, -116), (-4.6, -117.4), (-3, -112), (-5.6, -108.4), (-10.6, -109.4)), BOOT, 3, .02); f.flat(np.hypot(X - K((-7.6, -113))[0][0], Y - K((-7.6, -113))[0][1]) < .9, GOLD[2])                                                                                            # the other eye is with the first regiment
    b = 1.6 * p['brow']; f.form(K((-1.6, -116.6 + b, 1), (3, -119 + b * .3), (9.4, -119.4 - b, 1), (8.6, -116.4 - b * .8), (3.6, -115.6 + b * .3), (-1, -113.8 + b, 1)), COAT, 2, .22)
    if j > .7: f.flat(ring(K((-8, -101.6), (-3.4, -103), (1.4, -101.8), (1.4, -98.6 + j * .8), (-3, -96.6 + j * .9), (-7.4, -97.6 + j * .9))) & m, SKIN[0]); f.teeth(K((-7, -101.8))[0], K((1, -102))[0], 4, 2., COAT, .8); f.teeth(K((-6.4, -98 + j * .9))[0], K((0, -98 + j * .8))[0], 3, -1.6, COAT, .66)
    else: f.stroke(K((-8, -100.4), (-3.6, -101.4), (2, -99.4)), SKIN[0], .9, m); f.stroke(K((-6, -98), (-3.4, -97.6), (-.6, -98)), SKIN[1], .6, m)
    f.form(K((-5.6, -115), (-9.4, -111), (-13, -107), (-15.6, -103.6, 1), (-11, -102.6), (-6, -103.6), (-3.4, -106)), SKIN, 3, .22, line=SKIN[0]); q = K((-12.6, -105))[0]; g = np.hypot((X - q[0]) / 4., (Y - q[1]) / 3.4) < 1; f.ink(g & f.solid, (RED[1], RED[2], RED[3]), np.where(g, .66 - .1 * (X - q[0]), 0), .3)
    q = K((-13.2, -102.6))[0]; f.slab([(q[0] - 1.3, q[1] - .4), (q[0] + 1.3, q[1] - .4), (q[0] - .2, q[1] + 7)], COAT, .92)                              # the drop has been there since the retreat
    # ---- the hat, athwart: he has never worn it any other way
    ht = about((0, -120), p['hat'][2], p['hat'][:2]); C = lambda *L: P(*[h1_(ht((q[0], -118 + (q[1] + 114) * .93) + tuple(q[2:]))) for q in L]); w2 = p['cape'] * .5
    f.limb(C((4, -137), (10, -144.6), (24 + w2, -145), (35 + w2 * 1.6, -135.4), (37 + w2 * 2, -124)), (2.4, 5., 5.8, 4.8, 1.2), RED, .06, lambda q, d: .22 * np.sin(q * 46 + d * 3), n=60)
    f.form(C((-22, -119), (-10, -133), (4, -138), (18, -131), (25, -119), (0, -118.6)), BOOT, 6, -.08)
    m = f.form(C((-31, -114, 1), (-25, -126), (-13, -138), (0, -143), (13, -139), (25, -128), (32, -115.6, 1), (20, -119.4), (0, -121.4), (-18, -118.6)), BOOT, 9, .12, .1); f.stroke(C((-29, -116.4), (-23.6, -125.6), (-12, -136), (0, -140.6), (12, -136.8), (23.6, -127), (29.6, -117.6)), GOLD[2], 1., m); f.stroke(C((-26, -118), (-12, -122.4), (0, -124), (14, -122.6), (27, -119)), BOOT[3], .5, m)
    q = C((-5, -131))[0]; f.stroke(C((-5, -131), (-3.6, -123)), GOLD[2], 1.1, m); [f.flat(np.hypot(X - q[0], Y - q[1]) < r, c) for r, c in ((5.2, BOOT[0]), (4.6, RED[2]), (3.1, COAT[3]), (1.6, TEAL[2]))]
    for u, v, h in ((-30, -114.4, 6), (-26, -116.6, 4), (30.4, -115.4, 7), (26, -117.6, 4)): q = C((u, v))[0]; f.slab([(q[0] - 1.3, q[1] - .6), (q[0] + 1.3, q[1] - .6), (q[0], q[1] + h)], COAT, .9)
    # ---- what is said with powder
    for k, s in p['shots']:
        q = f.muzzle.get(k)
        if q: f.glow(np.maximum(jet(q[0], q[1], math.pi, 30 * s, 9 * s, k * .3, 0, 1.2, .3), blast(q[0] - 5, q[1], 10 * s, 1.15 * s, k + 3)), FIRE)
    for x0, y0, x1, k in p['tracers']: y = GROUND + y0; f.glow(np.where((np.abs(Y - y) < 1.1) & (X > CX + x1) & (X < CX + x0), k * np.clip(.35 + .75 * (CX + x0 - X) / max(1, x0 - x1), 0, 1), 0), FIRE); f.glow(blast(CX + x1, y, 11, k, int(-y0)), FIRE)
    if p['smoke']: f.smoke([(CX + x, GROUND + y, r, .95) for x, y, r in p['smoke']], COAT[:4], True, 4)
    out = ~grow(f.solid)
    if any(m_['soul'] > .05 for m_ in p['men']):                    # and round them, what is left of them
        g = f.solid.copy()
        for _ in range(3): g = grow(g)
        s = np.max([np.where(np.abs(X - CX - p['x'] - XS[k]) < 19, m_['soul'], 0) for k, m_ in enumerate(p['men'])], 0); f.glow(np.where(g & out & (Y > GROUND - 104), s * (.30 + .22 * noise(X * .2, Y * .14 + 6 * t, 3)), 0), SOUL)
    for n, (x, y, k, s) in enumerate(p['ghosts']): soul(f, CX + x, GROUND - y, k, s, out)
    f.p = p; f.B = B; f.G = G; f.out = out; return f
def soul(f, x, y, k, s, out):                                      # a man of light, at attention; k 4: the one they came for
    Q = lambda *L: [(x + u, y + v) for u, v in L]; big = 1.22 if k == 4 else 1.; Z = lambda *L: [(x + u * big, y + v * big) for u, v in L]
    m = ring(Z((-6, -62), (-11, -58), (-9, -42), (-11, -26), (-6, -24), (-6.4, 0), (-1, 0), (0, -22), (1.4, 0), (6.6, 0), (6, -24), (11, -26), (9, -42), (11, -58), (6, -62))) | (np.hypot(X - x, Y - y + 68 * big) < 6.4 * big) | tube(Z((-9, -57), (-16, -61), (-6, -71)), (3, 2.8, 2.2), 20)[0]
    m |= poly(Z(*((((-7, -72), (-9, -87), (9, -87), (7, -72)), ((-9, -70), (-11, -78), (-9, -85), (-4, -89), (4, -89), (9, -85), (11, -78), (9, -70)), ((-8, -71), (-4, -84), (5, -86), (13, -74), (12, -62), (7, -71)), ((-6, -72), (-10, -84), (0, -90), (10, -84), (6, -72)), ((-21, -71), (-9, -86), (0, -89), (9, -86), (21, -71), (0, -75)))[k])))
    if k == 0: m |= np.hypot(X - x, Y - y + 89) < 3
    q = np.clip((y - Y) / (90 * big), 0, 1); h = np.where(m & out, s * (.20 + .62 * q + .14 * noise(X * .2, Y * .1, 5)), 0); e = ((np.abs(X - x + 3 * big) < 1) | (np.abs(X - x - 1.6 * big) < 1)) & (np.abs(Y - y + 69 * big) < 1.5); f.glow(np.where(e, 0, h), SOUL)
def go(q, **k): return figure(**{**q, **k})
def line(*L, **k): return tuple(M(**{**k, **q}) for q in L)
def idle(i):                                                       # one of them always goes to sleep, and it is always the same one
    t, b, l, l2, l3 = sway(i); z = lambda k: math.sin(tau * (t - .1 - .06 * k)); nod = {7: .15, 8: .35, 9: .6, 10: .85, 11: 1., 12: 1., 13: .9}.get(i, 0.); pull = {13: .3, 14: 1., 15: .8, 16: .3}.get(i, 0.); jolt = {14: 1., 15: .5, 16: -.35, 17: .15}.get(i, 0.)
    men = [M(w=.022 * z(k), c=.03 * z(k + 2), g=-1.62 + .015 * z(k), up=.4 * b, hat=(0, .3 * z(k + 1), 0)) for k in range(4)]
    men[2] = M(w=.02 * z(2) + .05 * nod - .09 * jolt, c=.14 * nod + .16 * jolt, g=-1.62 - .42 * nod + .1 * jolt, v=58 + 5 * nod, up=.4 * b + 7 * max(0, jolt) - 1.6 * nod, hat=(-1.5 * nod, 4. * nod - 7 * max(0, jolt), -.24 * nod + .12 * jolt)); u = pull
    return figure(t=t, sq=1 + .008 * b, lean=.7 * l2 + .8 * u, head=(.2 * l2 + .6 * u, -.4 * b, .012 * l2 + .05 * u), eye={3: .3, 4: .05, 5: .4}.get(i, .9), gaze=(1.5, .3) if 11 <= i <= 16 else (-1.2, .2), brow=.7 if 11 <= i <= 17 else 0., cape=1.4 * l3, hat=(0, 0, .010 * l3), h1=(-28, -88 - .5 * b), e1=(-27, -74 - .3 * b), sa=-.36 + .015 * l2,
                  e2=(26 + 3 * u, -76 - 6 * u), h2=(13, -62) if u == 0 else (13 + 23 * min(1, u * 1.4), -62 - (32 if u < 1 else 25)), beam=.004 * l2, men=tuple(men))
LV = dict(g=-math.pi + .04, u=-13., v=51.)                           # the piece levelled
AT = steps(BASE, None, dict(x=4, lean=4, h1=(-32, -98), e1=(-31, -80), sa=-.12, jaw=.3, brow=.6, cape=-2, men=line(dict(w=-.05), dict(w=-.06), dict(w=-.04), dict(w=-.05), g=-1.8), ka=(-10, -31), fa=(-10, 0)),
    dict(x=9, sq=.96, lean=8, h1=(-33, -107), e1=(-32, -87), sa=.2, jaw=.9, brow=1., eye=1.1, cape=-4, beam=.05, men=line(dict(w=-.12, c=-.1), dict(w=-.13, c=-.1), dict(w=-.10, c=-.1), dict(w=-.11, c=-.1), g=-2.2, v=56), ka=(-15, -34), fa=(-13, -5)),
    dict(x=13, sq=.93, lean=12, h1=(-29, -111), e1=(-31, -90), sa=.55, jaw=1.1, cape=-6, beam=.09, head=(1, 0, .06), men=line(dict(w=-.18, c=-.16), dict(w=-.20, c=-.16), dict(w=-.15, c=-.16), dict(w=-.17, c=-.16), g=-2.7, u=-12, v=53), ka=(-20, -40), fa=(-17, -15), kb=(12, -28), fb=(12, 0), e2=(27, -78), h2=(24, -62)),
    dict(x=-14, y=9, sq=1.05, lean=-11, h1=(-50, -96), e1=(-32, -92), sa=-.95, jaw=1.2, cape=15, beam=-.06, head=(-2, 0, -.05), hat=(2, -2, .08), men=line(dict(w=.40, c=.35), dict(w=.44, c=.4), dict(w=.42, c=.4), dict(w=.46, c=.45), **LV), ka=(-24, -36), fa=(-36, -10), kb=(12, -28), fb=(30, -12), e2=(30, -84), h2=(38, -70)),
    dict(x=-33, y=0, sq=.94, lean=-19, h1=(-58, -80), e1=(-36, -86), sa=-1.60, jaw=1.3, cape=20, beam=-.10, head=(-3, 1, -.08), hat=(3, -3, .12), men=line(dict(w=-.30, c=-.14, g=-math.pi), dict(w=-.34, c=-.18, g=-math.pi - .05), dict(w=-.24, c=-.2), dict(w=-.27, c=-.2), g=-math.pi + .06, u=-17, v=52, hat=(1.5, -3, .1)), ka=(-32, -30), fa=(-37, 0), kb=(6, -24), fb=(32, 0), e2=(30, -82), h2=(40, -74)),
    dict(x=-33, lean=-16, cape=10, jaw=.8, hat=(1, 0, .05), men=line(dict(w=-.20, c=-.2), dict(w=-.23, c=-.22), dict(w=-.12, c=-.25), dict(w=-.14, c=-.25), g=-math.pi + .10, u=-15, v=52)),
    dict(x=-24, sq=.97, lean=-7, h1=(-46, -84), e1=(-34, -80), sa=-1.1, jaw=.2, cape=-3, beam=-.03, head=(-1, 0, -.03), hat=(0, 0, 0), men=line(dict(w=.12, c=.12), dict(w=.14, c=.12), dict(w=.16, c=.14), dict(w=.18, c=.14), g=-2.5, u=-12, v=55), ka=(-18, -31), fa=(-22, 0), kb=(8, -28), fb=(18, 0), e2=(28, -78), h2=(24, -66)),
    dict(x=-11, sq=1., lean=-1, h1=(-33, -87), e1=(-29, -76), sa=-.6, jaw=0., brow=.3, cape=-5, beam=.01, men=line(dict(w=-.08, c=-.08), dict(w=-.08, c=-.08), dict(w=-.06, c=-.08), dict(w=-.07, c=-.08), g=-1.85), ka=(-10, -34), fa=(-12, -5), kb=(9, -30), fb=(12, 0), e2=(26, -76), h2=(14, -62)),
    dict(x=-3, lean=0, h1=(-28, -88), e1=(-27, -74), sa=-.38, cape=2, brow=0., eye=.9, beam=0., head=(0, 0, 0), men=line(dict(w=.03), dict(w=.03), dict(w=.03), dict(w=.03), g=-1.64), ka=(-8, -30), fa=(-10, 0), fb=(11, 0)))
def attack(i):
    if i == 0: return idle(0)
    f = go(AT[i], t=i / 10)
    if i == 4: sweep(f, CX - 34, GROUND - 98, 58, 5.2, 3.3, 11, .9)
    if i in (5, 6):
        k = i - 5
        for q in (0, 1): z = f.muzzle[q]; f.glow(blast(z[0] - 15, z[1], (14, 17)[k], (1.1, .5)[k], 3 + q + i) * f.out, STEELARC)
        dust(f, CX - 82, GROUND + 1, 13, (38, 48)[k], (1.1, .7)[k], 3, COAT[:4], .30)
    return f
HV = steps(BASE, None, dict(lean=1, sq=1.01, head=(0, -1, 0), brow=.6, eye=.6, h1=(-30, -92), sa=-.2, men=line({}, {}, {}, {}, up=2.5, hat=(0, -1, 0))), dict(sq=1.02, jaw=.9, brow=1., eye=1.1, h1=(-32, -104), e1=(-31, -85), sa=0., men=line({}, {}, {}, {}, g=-1.95, v=56, up=1)),
    dict(sq=1.04, lean=3, jaw=1.2, h1=(-30, -112), e1=(-31, -92), sa=.25, cape=2, men=line({}, {}, {}, {}, g=-2.6, u=-12, v=53)), dict(sq=1.03, lean=4, jaw=0., eye=.6, h1=(-28, -114), e1=(-31, -94), sa=.36, cape=-1, men=line(dict(w=-.02), dict(w=-.02), dict(w=-.02), dict(w=-.02), **LV)),
    dict(sq=1.04, lean=5, eye=.45, sa=.42, cape=-2, head=(0, -1, .03), men=line(dict(w=-.04), dict(w=-.04), dict(w=-.03), dict(w=-.03), **LV)), dict(x=-3, sq=.99, lean=-6, jaw=1.2, eye=1.2, brow=1.3, h1=(-48, -98), e1=(-33, -92), sa=-.85, cape=6, head=(-1, 0, -.05), men=line({}, {}, {}, {}, **LV)),
    dict(x=-6, sq=.96, lean=-11, jaw=1.4, h1=(-56, -82), e1=(-34, -86), sa=-1.6, cape=12, shots=((0, 1.15), (1, 1.05)), men=line(dict(w=.10, c=.1), dict(w=.12, c=.1), dict(w=.02), dict(w=.02), **LV), tracers=((-112, -54, -166, 1.), (-104, -47, -158, .9))),
    dict(x=2, sq=1., lean=3, jaw=.3, h1=(-36, -106), e1=(-32, -88), sa=-.1, cape=-8, turn=2.25, beam=.03, hat=(1, -2, .06), shots=(), tracers=(), men=line(dict(w=-.35, c=-.2, g=-2.5), dict(w=-.3, c=-.2, g=-2.5), dict(w=.35, c=.2), dict(w=.42, c=.25), **LV), smoke=((-104, -60, 13), (-118, -54, 15), (-134, -62, 11), (-92, -50, 9), (-126, -72, 9))),
    dict(x=-9, sq=.94, lean=-13, jaw=1.5, h1=(-57, -80), e1=(-34, -85), sa=-1.7, cape=17, turn=math.pi, beam=-.02, hat=(2, -3, .1), shots=((2, 1.25), (3, 1.6)), men=line(dict(w=.12), dict(w=.10), dict(w=.10, c=.1), dict(w=.10, c=.1), **LV), tracers=((-112, -55, -168, 1.1), (-116, -45, -160, 1.1)), smoke=((-104, -76, 10), (-122, -80, 12), (-140, -78, 8), (-88, -74, 6))),
    dict(x=0, sq=.98, lean=4, jaw=.6, h1=(-46, -90), e1=(-33, -84), sa=-1., cape=4, hat=(2, -1, .08), beam=.10, shots=(), tracers=(), men=line(dict(w=-.2, c=-.2, g=-2.2), dict(w=-.2, c=-.2, g=-2.2), dict(w=.34, c=.2, g=-2.3), dict(w=.40, c=.25, g=-2.2), u=-12, v=54, hat=(1, -4, .15)), smoke=((-104, -58, 15), (-122, -52, 18), (-142, -60, 14), (-88, -48, 11), (-130, -76, 12), (-110, -84, 9))),
    dict(x=4, lean=5, jaw=0., brow=.6, eye=.7, h1=(-34, -90), e1=(-30, -78), sa=-.5, cape=-7, turn=4.4, beam=.05, hat=(0, 0, 0), men=line(dict(w=.3, c=.2), dict(w=.25, c=.2), dict(w=-.2, c=-.2), dict(w=-.25, c=-.2), g=-2., v=57), smoke=((-104, -72, 12), (-124, -68, 15), (-144, -74, 11), (-86, -66, 8), (-128, -92, 9))),
    dict(x=3, sq=1., lean=2, h1=(-29, -88), e1=(-28, -75), sa=-.4, cape=5, turn=5.7, beam=-.03, men=line(dict(w=-.28, c=-.2), dict(w=-.25, c=-.2), dict(w=-.2, c=-.2), dict(w=-.22, c=-.2), g=-1.7, v=58), smoke=((-108, -86, 8), (-128, -84, 11), (-146, -90, 7), (-124, -104, 5))),
    dict(x=1, lean=0, cape=3, turn=0., beam=.02, head=(0, 0, 0), men=line(dict(w=.14, c=.1), dict(w=.12, c=.1), dict(w=.13, c=.1), dict(w=.15, c=.1), g=-1.62), smoke=((-130, -98, 6), (-146, -104, 4))), dict(x=0, sa=-.36, h1=(-28, -88), e1=(-27, -74), cape=0, brow=0., eye=.9, beam=0., men=line(dict(w=-.04), dict(w=-.04), dict(w=-.04), dict(w=-.04)), smoke=()))
def heavy(i):                                                      # two and two: the front rank fires, the beam goes round, and the front rank fires
    if i == 0: return idle(0)
    f = go(HV[i], t=i / 14)
    if i in (7, 9): dust(f, CX - 158, GROUND + 1, 8, 18, .9, i, COAT[:4], .7)
    return f
def souls(k, **q): return line({}, {}, {}, {}, soul=k, **q)
CT = steps(BASE, None, dict(sq=.99, head=(0, 1, .02), eye=.5, h1=(-29, -76), e1=(-27, -72), sa=-1.4, e2=(25, -78), h2=(8, -70), men=line({}, {}, {}, {}, hat=(0, 1, 0))), dict(sq=.98, head=(-1, 2, -.08), eye=.06, h1=(-29, -68), e1=(-27, -70), sa=-2.3, e2=(24, -82), h2=(3, -80), men=line({}, {}, {}, {}, hat=(-1, 3, -.12), v=60)),
    dict(sq=.98, eye=.4, e2=(28, -80), h2=(27, -84), flag=(1.0, .22), wave=.1, men=souls(.12, hat=(-1, 2, -.08), v=60)), dict(sq=1.01, head=(0, 0, .02), eye=1., jaw=.5, h1=(-30, -82), e1=(-28, -74), sa=-1., e2=(28, -92), h2=(30, -103), flag=(.42, .7), wave=.25, cape=4, men=souls(.6, up=1)), dict(sq=1.03, head=(0, -1, .05), eye=1.15, jaw=1.1, brow=.4, h1=(-31, -91), e1=(-29, -78), sa=-.42, e2=(27, -95), h2=(29, -110), flag=(.14, 1.05), wave=.42, cape=8, men=souls(1., up=2, hat=(0, -2, 0), g=-1.57, v=55)),
    dict(wave=.62, cape=7), dict(wave=.82, cape=8, jaw=.7), dict(wave=1.02, cape=6, jaw=.3, sq=1.02, men=souls(.85, up=1, hat=(0, -1, 0), g=-1.57, v=56)), dict(wave=1.22, sq=1., jaw=0., brow=0., eye=.8, e2=(28, -90), h2=(30, -100), flag=(.5, .62), cape=3, men=souls(.45, g=-1.6)), dict(sq=.99, eye=.6, head=(0, 0, 0), e2=(28, -78), h2=(25, -78), flag=(1.15, .18), cape=1, h1=(-29, -87), e1=(-27, -74), sa=-.38, men=souls(.12)), None)
def cast(i): return idle(0) if i in (0, 11) else go(CT[i], t=i / 12)
HT = steps(BASE, dict(x=8, lean=13, head=(3, 0, .16), hat=(4, -5, .20), jaw=1.1, eye=.12, brow=-1., h1=(-36, -96), e1=(-31, -84), sa=-.75, e2=(29, -84), h2=(34, -72), cape=-9, beam=.10, men=line(dict(w=-.34, c=-.2), dict(w=-.36, c=-.2), dict(w=-.28, c=-.2), dict(w=-.30, c=-.25), g=-2.1, hat=(1, -7, .3)), ka=(-14, -32), fa=(-19, -4), fb=(14, 0)), dict(x=15, lean=20, head=(4, 0, .22), hat=(7, -9, .34), jaw=1.3, eye=.05, h1=(-40, -100), e1=(-32, -88), sa=-1., cape=-13, beam=.17, men=line(dict(w=-.46, c=-.3), dict(w=-.5, c=-.3), dict(w=-.4, c=-.3), dict(w=-.42, c=-.35), g=-2.4, hat=(3, -11, .55)), ka=(-18, -32), fa=(-25, -8), kb=(14, -28), fb=(19, 0)),
    dict(x=14, lean=8, head=(1, 0, .08), hat=(4, -6, .16), jaw=.5, eye=.6, brow=.6, h1=(-32, -90), e1=(-29, -78), sa=-.6, cape=4, beam=.02, men=line(dict(w=.22, c=.2), dict(w=.24, c=.2), dict(w=.3, c=.2), dict(w=.32, c=.2), g=-1.9, hat=(2, -6, .3)), ka=(-10, -31), fa=(-13, 0), kb=(10, -29), fb=(14, 0)), dict(x=9, lean=-3, head=(-1, 1, -.04), hat=(0, 1, -.04), jaw=0., eye=.9, brow=1.2, h1=(-28, -86), e1=(-27, -73), sa=-.4, e2=(27, -77), h2=(16, -62), cape=5, beam=-.04, men=line(dict(w=-.14, c=-.1), dict(w=-.15, c=-.1), dict(w=-.12, c=-.1), dict(w=-.13, c=-.1), g=-1.7, hat=(0, 1, -.05)), ka=(-8, -30), fa=(-10, 0), kb=(9, -30), fb=(11, 0)),
    dict(x=5, lean=1, head=(0, 0, 0), hat=(0, 0, 0), cape=-2, beam=.02, men=line(dict(w=.08, c=.05), dict(w=.08, c=.05), dict(w=.07, c=.05), dict(w=.07, c=.05), g=-1.62)), dict(x=2, lean=0, brow=.5, h1=(-28, -88), e1=(-27, -74), sa=-.36, h2=(13, -62), e2=(26, -76), cape=1, beam=0., men=line(dict(w=-.03), dict(w=-.03), dict(w=-.03), dict(w=-.03))), None)
def hurt(i): return idle(0) if i == 6 else go(HT[i], t=i / 12)
#  the strings go one after another; he stays where he is until there is nobody left to leave
def heap(a, b, c, d): return tuple(M(w=.25 * math.sin(k * 2 + 1) * (0 < u < 1), fold=u, g=-1.62 - .5 * u, hat=((2., -3., 3., -4.)[k] * u, (1., 1., 2., 0.)[k] * u, (.35, -1.2, .5, -.4)[k] * u)) for k, u in enumerate((a, b, c, d)))
KN = dict(ka=(-21, -27), fa=(-20, 0), kb=(12, -5), fb=(27, 0))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=14, drop=9, lean=6, head=(1, 1, .06), hat=(2, -2, .1), jaw=.6, eye=.7, brow=-.4, h1=(-32, -80), e1=(-29, -76), sa=-2.6, e2=(27, -78), h2=(26, -60), cape=2, beam=.13, men=heap(0, 0, 0, .55), ka=(-16, -32), fa=(-17, 0), kb=(12, -22), fb=(18, 0)), dict(drop=20, lean=2, head=(0, 1, .02), h1=(-32, -76), sa=-3.0, beam=.08, men=heap(.5, 0, 0, 1.), ka=(-20, -29), fa=(-20, 0), kb=(12, -11), fb=(25, 0), hat=(1, 0, .05)),
    dict(drop=27, lean=0, h1=(-31, -77), e1=(-29, -78), sa=-math.pi, beam=.02, jaw=.2, men=heap(1, 0, .5, 1), gaze=(1.4, .4), **KN), dict(men=heap(1, .5, 1, 1), beam=-.10, head=(0, 2, .06), gaze=(-1.6, .8), eye=.8), dict(men=heap(1, 1, 1, 1), beam=None, floor=((-74, -2.4), (84, -2.4)), head=(0, 2, -.03), eye=.5, jaw=0., gaze=(-1.2, 1.2)), dict(head=(-1, 3, -.10), eye=.10, lean=-3, hat=(0, 0, 0)),
    dict(head=(0, 1, .03), eye=.9, brow=-.8, gaze=(-1.6, -.4), lean=1, ghosts=tuple((x, 2, k, .5) for k, x in enumerate((-78, -50, 52, 80)))), dict(lean=2, sq=1.02, head=(1, 0, .08), eye=1.1, jaw=.3, e2=(31, -100), h2=(20, -119), ghosts=tuple((x, 4, k, .9) for k, x in enumerate((-78, -50, 52, 80)))), dict(eye=1., jaw=0., ghosts=tuple((x, 6, k, 1.05) for k, x in enumerate((-78, -50, 52, 80)))),
    dict(lean=-2, sq=.99, head=(-1, 3, -.10), eye=.3, e2=(27, -78), h2=(22, -60), ghosts=tuple((x, 9, k, 1.) for k, x in enumerate((-78, -50, 52, 80))) + ((12, 12, 4, .5),)), dict(lean=-6, sq=.97, head=(-3, 5, -.24), hat=(-1, 1, -.08), eye=.05, ghosts=tuple((x, 13, k, 1.) for k, x in enumerate((-80, -52, 50, 78))) + ((8, 22, 4, .95),)), dict(ghosts=tuple((x, 19, k, 1.) for k, x in enumerate((-84, -56, 46, 74))) + ((2, 29, 4, 1.05),)),
    dict(ghosts=tuple((x, 26, k, .95) for k, x in enumerate((-89, -61, 41, 69))) + ((-4, 36, 4, 1.05),)), dict(ghosts=tuple((x, 34, k, .7) for k, x in enumerate((-94, -66, 36, 64))) + ((-10, 44, 4, .8),)), dict(ghosts=()))
def death(i):
    f = go(DT[i], t=i / 12)
    if i in (3, 4, 5, 6): x = (67, -65, 40, -38)[i - 3]; dust(f, CX + 14 + x, GROUND + 1, 7, 17, .8, i, COAT[:4], .3)
    f.gone = {11: .08, 12: .16, 13: .28, 14: .42, 15: .60, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 15), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[7, 9]); VOICE, LIGHT, BITS = 'commander', FIRE, OCHRE; HEAVY_VOICE = 'bombard_attack'
