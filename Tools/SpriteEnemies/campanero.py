"""Campanero Sordo: he lives in his bell. He keeps the clapper in his hand, one palm behind his ear, and has heard nothing for forty years."""
import kit; CANVAS = (280, 164, 156, 140); kit.canvas(*CANVAS)
from kit import *
BRONZE = ramp('1a0f18', '45261f', '7c4824', 'b87a2c', 'e8b548', 'fff0a8'); PATINA = ramp('123034', '22584e', '3f8c74', '86c4a0'); FLESH = ramp('2c1420', '6c3238', 'a85c4c', 'd88c68', 'f4bc90'); IRON = ramp('0f111c', '2b3042', '565f78', '98a4b8', 'dce6ec'); RAG = ramp('14142a', '2b3052', '4c5682', '7c88b0'); COTTON = ramp('8c88a4', 'd4d0dc', 'ffffff'); SOUND = ramp('5a3208', 'c88420', 'ffd45c', 'fff6c4')
PALETTE = BRONZE + PATINA + FLESH + IRON + RAG + COTTON
BELL = [(-9, -29), (0, -30.6), (9, -29), (16, -25), (19.6, -17), (20.6, -4), (22.6, 7), (28, 16), (37, 23), (37.4, 27), (28, 31), (14, 33.4), (0, 34), (-14, 33.4), (-28, 31), (-37.4, 27), (-37, 23), (-28, 16), (-22.6, 7), (-20.6, -4), (-19.6, -17), (-16, -25)]
#  c, r: middle of the bell and how it tilts; hd: the head on its crown (offset, turn); inn: how far head and limbs have gone in; e, h, ca: elbow and fist of the arm with the clapper, and where the clapper points; e2, h2: elbow and palm of the arm of the ear; f1, f2: feet; ring: how the bronze trembles
BASE = dict(c=(5., -42.), r=.05, hd=(0., 0., .12), inn=0., e=(-31., -45.), h=(-36., -25.), ca=2.10, e2=(45., -58.), h2=(33., -72.), d2=-1.75, cup=1., f1=(-6., 0.), f2=(17., 0.), jaw=0., eyes=.8, brow=0., ring=0., t=0., crack=.5, back=0, near=1, toes=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); cx, cy, r = CX + p['c'][0], GROUND + p['c'][1], p['r']; c, s = math.cos(r), math.sin(r); inn = p['inn']; G = lambda q: (CX + q[0], min(GROUND + .6, GROUND + q[1])) + tuple(q[2:])
    V = lambda u, v: (cx + u * c - v * s, min(GROUND + .8, cy + u * s + v * c)); B = lambda *L: [V(*q[:2]) + tuple(q[2:]) for q in L]
    def leg(d, u, lo):                                            # short, bowed, and a bare foot like a shovel
        if inn > .8: return
        a, b = V(u, 29), G(d); m = ((a[0] + b[0]) / 2 + (-3 if u < 0 else 4), (a[1] + b[1]) / 2 - 1); f.limb([a, m, (b[0] + 1, b[1] - 5)], (7., 6., 4.4), RAG, lo, n=20); f.form([(b[0] + 5.4, b[1] - 6), (b[0] + 6.6, b[1] + .5, 1), (b[0] - 11, b[1] + .5), (b[0] - 12, b[1] - 2.4), (b[0] - 6, b[1] - 4.6), (b[0] - 2.4, b[1] - 7)], FLESH, 4, lo + .04)
        for k in range(3): f.stroke([(b[0] - 10 + k * 2.6, b[1] - 2.6), (b[0] - 9.4 + k * 2.6, b[1] + .4)], FLESH[1], .5)
    def arm(S, E, H, lo):                                         # an arm that has been pulling a rope for forty years
        a, e, h = S, G(E), G(H); q = curve([a, e, h], np.array([0., .3, .5, .72, .9, 1.])); f.limb([tuple(z) for z in q], (4.6, 5.2, 4.8, 6.4, 5., 3.6), FLESH, lo, n=44)
        L = math.hypot(h[0] - e[0], h[1] - e[1]) or 1; n = ((h[1] - e[1]) / L, -(h[0] - e[0]) / L); m = ((e[0] * .45 + h[0] * .55), (e[1] * .45 + h[1] * .55))
        for k in (-3.6, 0, 3.6): z = (m[0] + (h[0] - e[0]) / L * k, m[1] + (h[1] - e[1]) / L * k); f.stroke([(z[0] + n[0] * 1, z[1] + n[1] * 1), (z[0] + n[0] * 3 + .8, z[1] + n[1] * 3 + 1)], FLESH[1], .5)
        d = curve([a, e, h], .10), curve([a, e, h], .22); f.limb([tuple(d[0]), tuple(d[1])], (6., 6.6), RAG, lo + .05, n=12)
    def clapper():
        h = G(p['h']); a = p['ca']; u = (math.cos(a), math.sin(a)); K = lambda k, z=0.: (h[0] + u[0] * k - u[1] * z, min(GROUND - .3, h[1] + u[1] * k + u[0] * z)); b = K(25); b = (b[0], min(GROUND - 7.4, b[1])); g = (b[0] - h[0], b[1] - h[1]); L = math.hypot(*g) or 1; u = (g[0] / L, g[1] / L)
        f.limb([K(-8), h, (b[0], b[1])], (2.2, 2., 3.), IRON, .06, n=30); f.orb(b[0], b[1], 8.6, 8.2, IRON, -.02); z = (b[0] + u[0] * 9, min(GROUND - 2.4, b[1] + u[1] * 9)); f.orb(z[0], z[1], 3., 2.8, IRON, .05); f.stroke([(b[0] - u[1] * 7.4 - u[0] * 3, b[1] + u[0] * 7.4 - u[1] * 3), (b[0] - u[0] * .6, b[1] - u[1] * .6), (b[0] + u[1] * 7.4 - u[0] * 3, b[1] - u[0] * 7.4 - u[1] * 3)], IRON[1], .6); return h, u
    def fist(h, u, lo=.06):
        n = (-u[1], u[0]); F = lambda k, z: (h[0] + u[0] * k + n[0] * z, h[1] + u[1] * k + n[1] * z); f.form([F(-5.4, -3), F(-5, 3.6), F(0, 5), F(5, 3.6), F(5.4, -3), F(0, -4.4)], FLESH, 4, lo)
        for k in (-2.6, 0, 2.6): f.stroke([F(k, 4), F(k, -1.)], FLESH[1], .55)
    def bat(lo=.05):
        if inn > .8: return
        hold = clapper(); arm(V(-13, -11), p['e'], p['h'], lo); fist(*hold)
    leg(p['f2'], 12, -.14); leg(p['f1'], -11, .04)
    if p['toes'] > .05:                                           # all of him that is left outside
        for u, l, k in ((13, -.16, 0), (-9, .02, 1)): v = 30 + 9 * p['toes'] + 1.4 * math.sin(p['t'] * 60 + k * 2); f.limb(B((u, 24), (u, v)), (6., 4.6), RAG, l, n=14); f.form(B((u - 4.6, v - 3), (u - 5, v + 3), (u, v + 5.4), (u + 8, v + 5), (u + 12, v + 3.6), (u + 12, v - .4), (u + 6, v - 1), (u + 3.6, v - 4)), FLESH, 4, l + .04); [f.stroke(B((u + 12.4, v + .6 + q * 1.5), (u + 9.6, v + .8 + q * 1.5)), FLESH[1], .45) for q in range(3)]
    # the arm of the ear, behind everything but the hand
    if inn < .8:
        h = G(p['h2']); e = G(p['e2']); arm(V(14, -13), p['e2'], p['h2'], -.08); d = p['d2']; T = lambda q, l: (h[0] + math.cos(d + q) * l, h[1] + math.sin(d + q) * l)
        f.form([T(-1.6, 4), T(-.7, 7), T(0, 8.6), T(.7, 7.4), T(1.6, 4.4), T(3.1, 3)], FLESH, 4, -.02)
        for q, l in ((-.66, 11), (-.22, 13.4), (.2, 13), (.62, 11)): z = q * (1 - .35 * p['cup']); f.limb([T(z, 5.4), T(z - .06 * p['cup'], l * .75), T(z - .30 * p['cup'], l)], (2.3, 2.1, 1.5), FLESH, .02, n=18, line=FLESH[0])
    if p['back']: bat(-.06)
    # head: small, all jaw, and two ears you could keep bread in
    a = p['hd']; hc = V(-3 + a[0], -38.5 + a[1] + 27 * inn); hr = a[2] - .05 + r; ch, sh = math.cos(hr), math.sin(hr); K = lambda *L: [(hc[0] + q[0] * ch - q[1] * sh, hc[1] + q[0] * sh + q[1] * ch) + tuple(q[2:]) for q in L]; j = p['jaw']
    def head():
        f.form(K((7, -5), (12, -11), (18, -10), (19.4, -3), (15, 4), (9, 6)), FLESH, 4, -.02); f.stroke(K((10, -5), (14, -7.4), (16, -3), (12.6, 1.6)), FLESH[1], .8); f.form(K((9, -3), (13, -4.6), (15.4, -1), (12, 2), (9, 1)), COTTON, 2, .12)
        f.form(K((-9, -3), (-13, -9), (-17, -8), (-16, -2), (-11, 2)), FLESH, 3, -.10)
        h = f.form(K((-9, -9), (-3, -13.6), (5, -12.4), (10, -6), (11, 2), (10.6, 9), (3, 13 + j), (-8, 13.4 + j), (-14, 9.4 + j * .8), (-13.4, 3), (-11, -3)), FLESH, 8, .05)
        for q in ((-5, -11.4, 1, -14), (-1, -12.6, 4, -16.4), (4, -12, 8, -14.6)): f.stroke(K(q[:2], ((q[0] + q[2]) / 2 - .6, (q[1] + q[3]) / 2 - .8), q[2:]), BRONZE[1], .6, inside=np.ones((H, W), bool))
        f.stroke(K((-6, -8.4), (-1, -9.6), (4, -8.4)), FLESH[1], .6)
        for e, w, sl in ((-7.6, 2.7, .4), (1.4, 3.5, -.35)):
            q = K((e, -2.4))[0]; f.flat((np.hypot((X - q[0]) / (w + 1.2), (Y - q[1]) / 3.8) < 1) & h, FLESH[1]); f.eye(q[0], q[1], w, 2.9, SOUND, p['eyes'] * (1 if e > 0 else .72), sl * (1 + p['brow']), FLESH[0], look=(-1 if e > 0 else 1, .3), cut=h)
            if p['eyes'] > .3: f.flat((np.abs(X - q[0] + (1 if e > 0 else -.4)) < .8) & (np.abs(Y - q[1] - .3) < 1.2) & h, FLESH[0])
        b = 1.6 * p['brow']; f.form(K((-12, -5.4 - b * .3), (-6, -7.4), (-3, -4.6 + b), (2, -7.6), (7, -6.6 - b * .3), (6.4, -4.4), (1, -5), (-3, -2.4 + b), (-7, -4.6), (-11, -3.6)), BRONZE, 2, -.34)
        f.form(K((-5, -2), (-9.6, 3), (-8, 5.6), (-3, 5.4), (-1, 2.4)), FLESH, 3, .16)
        if j > .6: f.flat(ring(K((-12, 7.6), (-6, 6.6), (3, 7), (6, 8), (2, 10.4 + j), (-8, 10.8 + j))) & h, FLESH[0]); f.teeth(K((-10.6, 7.4))[0], K((3, 7.4))[0], 4, 2.2, COTTON, .8, .7)
        else: f.stroke(K((-12.4, 8.6), (-5, 7.6), (6, 9)), FLESH[0], .9)
        for x in (-9.4, -.6): f.slab(K((x, 8.6 + j), (x + 2.4, 8.6 + j), (x + 2., 5. + j), (x + .6, 5. + j)), COTTON, .7)        # the two teeth he has left come from below
    if inn > .02: head()
    # the bell: one single casting, green where the rain has run
    U = (X - cx) * c + (Y - cy) * s; W_ = -(X - cx) * s + (Y - cy) * c; m = ring(B(*BELL)); wd = np.interp(W_, [-31, -25, -17, -4, 7, 16, 24, 34], [11, 16, 19.6, 20.6, 22.6, 28, 37.4, 37.4]); q = np.clip(U / wd, -1, 1); lt = .74 - .40 * np.abs(q + .34) ** 1.5 - .22 * (q > .5) * (q - .5) + .16 * np.exp(-((q + .42) / .10) ** 2) - .06 * np.exp(-((q - .62) / .10) ** 2) - .10 * np.clip((W_ - 12) / 18, 0, 1); wob = p['ring'] * .10 * np.sin(W_ * .9 + p['t'] * 40)
    if inn < .8 or 1: f.part(m, BRONZE, lt + wob + .12 * (noise(U * .4 + 60, W_ * .4 + 60, 8) - .5))
    run = noise(U * .34 + 80, U * 0 + 3, 5); g = m & (W_ < -18 + 34 * run ** 1.6 + 8 * (noise(U * .5 + 9, W_ * .3 + 40, 6) - .5)) & (W_ > -28); f.ink(g, PATINA, lt + .02 + .3 * (noise(U * .5 + 60, W_ * .5 + 60, 4) - .5))
    dip = np.sqrt(np.clip(1 - q * q, 0, 1)); lip = m & (W_ - 8.5 * dip > 18.6); f.ink(lip, BRONZE, lt + .12 - .02 * (W_ - 8.5 * dip - 18)); f.flat(m & (np.abs(W_ - 8.5 * dip - 18.2) < .7), BRONZE[1]); f.flat(lip & (np.abs(W_ - 8.5 * dip - 20.4) < .6) & (q < .2) & (q > -.85), BRONZE[5])      # the lip, thick, where it rings
    for v, w, k in ((-25.4, 1.3, 4), (-22.6, .7, 1), (3.4, .7, 1), (5.8, 1.4, 4), (8.4, .7, 1)):                     # mouldings
        e = np.abs(W_ - v - (4. if v < 0 else 5.6) * dip) < w * .62; f.flat(e & m, BRONZE[k if k == 1 else 3]); f.flat(e & m & (q < .1) & (q > -.8), BRONZE[k if k == 1 else 5 if w > 1.2 else 4])
    for x, y in ((0, -12), (0, -8), (0, -4), (0, 0), (-4, -7), (4, -7)): z = V(x + 1, y); f.orb(z[0], z[1], 2.1, 2.1, BRONZE, .22, line=BRONZE[1])                                     # a cross cast in studs
    if p['crack'] > 0: k = p['crack']; f.stroke(B((15, 32), (11, 26), (16, 21 - 4 * k), (10, 15 - 7 * k), (15, 9 - 12 * k), (12, 3 - 18 * k)), BRONZE[0], .9, inside=m)
    if inn <= .02:                                                # collar of rope round his neck
        f.form(B((-13, -29), (-9, -33), (0, -34), (9, -33), (13, -29), (8, -26.6), (0, -25.8), (-8, -26.6)), BRONZE, 3, .02)
        for k in range(6): f.stroke(B((-10 + k * 4, -31), (-8.4 + k * 4, -26)), BRONZE[1], .5)
    elif inn > .9: f.flat(ring(B((-10, -29), (0, -31), (10, -29), (0, -27))), BRONZE[0])
    z = V(-13, -11); 
    if p['near']: f.flat((np.hypot((X - z[0]) / 7, (Y - z[1]) / 7.4) < 1) & m, BRONZE[0])
    if inn <= .02: head()
    if not p['back']: bat()
    f.p = p; return f
def toll(f, x, y, R, k, a0=0., n=3, back=True):                    # what everybody hears but him
    d, an = np.hypot(X - x, (Y - y) * 1.08), np.arctan2(Y - y, X - x)
    for j in range(n): f.glow(np.where((np.abs(d - R - 9 * j) < 1.5 - .35 * j) & (np.abs(np.sin(an * 1.5 + a0)) > .42 + .12 * j) & (Y < GROUND - 13), k - .2 * j, 0) * (~f.solid if back else 1), SOUND)
def idle(i):
    t, b, l, l2, l3 = sway(i); lean = ease((i - 8) / 4.) * (1 - ease((i - 18) / 4.))                 # he leans the ear out: "eh?"
    return figure(t=t, c=(5 + .8 * l + 1.6 * lean, -42 - .9 * b), r=.05 + .022 * l2 + .05 * lean, hd=(.5 * l3 - 1.5 * lean, .5 * l2 + 1 * lean, .12 + .03 * l3 - .26 * lean), e=(-31 + .5 * l2, -45 - .9 * b), h=(-36 + .4 * l2, -25 - .6 * l2), e2=(45 + .8 * l + 2 * lean, -58 - 1.2 * b + 2 * lean), h2=(33 + .6 * l2 + 1.6 * lean, -72 - 1.2 * l2 + 1 * lean), d2=-1.75 - .05 * l3 + .1 * lean, cup=1 + .3 * lean, eyes={4: .35, 5: .06, 6: .4}.get(i, .8 + .25 * lean), brow=-.5 * lean)
AT = steps(BASE, None, dict(c=(8, -40), r=.14, hd=(0, 1, .05), brow=.7, e=(-22, -40), h=(-19, -21), ca=1.75, e2=(44, -50), h2=(42, -66), d2=-1.2, cup=.4, t=.1), dict(c=(12, -39), r=.26, hd=(-1, 1, -.16), brow=1., e=(-10, -34), h=(8, -22), ca=.55, e2=(46, -56), h2=(56, -68), d2=-.9, cup=0., t=.2), dict(c=(17, -39), r=.38, hd=(-2, 1, -.30), brow=1.2, eyes=1., jaw=1., e=(-2, -36), h=(24, -34), ca=-.35, e2=(47, -54), h2=(58, -64), t=.3, f1=(-4, 0), f2=(20, 0)),
    dict(c=(-4, -45), r=-.02, hd=(-1, 0, -.1), jaw=3., e=(-22, -38), h=(-22, -20), ca=2.2, e2=(34, -66), h2=(47, -76), d2=-.7, f1=(-22, -3), f2=(14, 0), t=.4), dict(c=(-24, -46), r=-.34, hd=(-1, 1, .06), jaw=4.5, eyes=1.1, e=(-56, -50), h=(-75, -56), ca=3.35, e2=(16, -70), h2=(32, -80), d2=-.6, f1=(-46, -2), f2=(2, -7), t=.5, ring=1.), dict(c=(-24, -45), r=-.30, jaw=3., e=(-55, -52), h=(-72, -61), ca=3.62, h2=(33, -76), d2=-.5, f1=(-44, 0), f2=(4, -4), ring=.8, t=.6),
    dict(c=(-13, -42), r=-.10, hd=(0, 1, .05), jaw=.6, eyes=.8, brow=.5, e=(-45, -48), h=(-57, -34), ca=2.7, e2=(30, -62), h2=(36, -76), d2=-1.1, cup=.5, f1=(-26, 0), f2=(4, 0), ring=.4, t=.7), dict(c=(-3, -41), r=.02, hd=(0, 1, .1), jaw=0., brow=.2, e=(-36, -46), h=(-43, -27), ca=2.25, e2=(39, -58), h2=(33, -72), d2=-1.6, cup=.9, f1=(-14, 0), f2=(11, 0), ring=0., t=.8), dict(c=(3, -41.5), r=.04, brow=0., e=(-32, -45), h=(-37, -25), ca=2.12, e2=BASE['e2'], h2=BASE['h2'], d2=-1.75, cup=1., f1=BASE['f1'], f2=BASE['f2'], t=.9))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: sweep(f, CX - 2, GROUND - 40, 47, .1, 1.95, 13, .9)
    if i == 5: sweep(f, CX - 26, GROUND - 40, 62, 1.6, 2.9, 11, .6); f.glow(blast(CX - 110, GROUND - 62, 15, 1.05, 5), SOUND); toll(f, CX - 108, GROUND - 62, 19, .95, .6, 2)
    if i == 6: f.glow(blast(CX - 111, GROUND - 66, 13, .4, 7), SOUND); toll(f, CX - 108, GROUND - 64, 27, .7, .9, 2)
    return f
CT = steps(BASE, None, dict(c=(5, -40), r=.03, hd=(0, 1, 0.), e2=(42, -48), h2=(40, -60), d2=-1.3, cup=.5, brow=.3, t=.08), dict(c=(5, -40), hd=(0, 1, 0.), inn=.35, e=(-26, -40), h=(-28, -26), ca=2.0, e2=(37, -44), h2=(38, -34), d2=1.2, t=.16), dict(c=(4, -37), r=0., inn=.75, e=(-21, -40), h=(-22, -30), ca=1.8, e2=(28, -46), h2=(30, -38), eyes=1., t=.24), dict(c=(4, -31.4), r=0., inn=1., near=0, brow=.6, t=.32, ring=.6), dict(r=.17, c=(5, -32.4), t=.40, ring=1.), dict(r=.02, c=(4, -31.4), t=.48, ring=.8), dict(r=-.17, c=(3, -32.4), t=.56, ring=1.), dict(r=0., c=(4, -31.4), t=.64, ring=.5), dict(c=(4, -37), inn=.75, near=1, e=(-21, -40), h=(-22, -30), ca=1.8, ring=.2, t=.72), dict(c=(5, -41), inn=.3, e=(-28, -42), h=(-31, -26), ca=2., e2=(40, -50), h2=(38, -62), d2=-1.4, ring=0., eyes=.9, brow=0., t=.85), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 4 <= i <= 8: toll(f, CX + 4, GROUND - 32, 42 + 5 * ((i - 4) % 3), 1. if i in (5, 7) else .75, i * .35, 3)
    if i == 4: dust(f, CX + 4, GROUND - 1, 9, 36, .9, 2)
    return f
HT = steps(BASE, dict(c=(11, -42), r=.24, hd=(3, -2, .30), jaw=4., eyes=.15, brow=-1., e=(-26, -54), h=(-34, -68), ca=-2.5, e2=(48, -60), h2=(58, -74), d2=-.9, cup=0., f1=(-4, -2), f2=(20, 0), ring=1., t=.1), dict(c=(17, -42), r=.36, hd=(5, -2, .45), jaw=4.6, e=(-20, -56), h=(-24, -74), ca=-2.2, e2=(53, -58), h2=(65, -70), d2=-.7, f1=(0, -6), f2=(23, 0), ring=1., t=.2), dict(c=(15, -41), r=.12, hd=(0, 0, -.12), jaw=2., eyes=.5, e=(-23, -48), h=(-32, -40), ca=2.7, e2=(50, -52), h2=(56, -64), d2=-1., f1=(1, 0), f2=(23, 0), ring=.8, t=.35), dict(c=(11, -41), r=-.05, hd=(-1, 1, .10), jaw=0., eyes=.7, brow=.7, e=(-26, -45), h=(-32, -27), ca=2.2, e2=(48, -54), h2=(44, -68), d2=-1.3, cup=.4, f1=(-2, 0), f2=(20, 0), ring=.5, t=.5), dict(c=(8, -41.5), r=.05, hd=(0, 1, .08), brow=.5, e=(-29, -45), h=(-34, -25), ca=2.1, e2=(46, -57), h2=(36, -71), d2=-1.65, cup=.9, f1=BASE['f1'], f2=BASE['f2'], ring=.2, t=.7), dict(c=(6, -42), brow=.2, hd=BASE['hd'], e=BASE['e'], h=BASE['h'], e2=BASE['e2'], h2=BASE['h2'], d2=-1.75, cup=1., ring=0., t=.85), None)
def hurt(i):
    if i == 6: return idle(0)
    f = figure(**HT[i])
    if i in (0, 1, 2): toll(f, CX + 12, GROUND - 42, 46 + 7 * i, .9 - .2 * i, i * .5, 2)
    return f
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(c=(14, -41), r=.10, hd=(0, 0, .0), jaw=3., eyes=1.1, brow=-1., e=(-22, -46), h=(-30, -34), ca=2.3, e2=(48, -46), h2=(50, -30), d2=1.2, cup=.3, f1=(0, 0), f2=(22, 0), crack=.8, ring=.8, t=.3), dict(c=(11, -39), r=-.12, hd=(-1, 1, .2), jaw=1., eyes=.8, e=(-24, -38), h=(-34, -20), ca=2.4, e2=(40, -40), h2=(44, -22), crack=1., ring=.5, t=.4), dict(c=(8, -36), r=.06, hd=(0, 0, 0), inn=.35, jaw=2., eyes=1., e=(-22, -34), h=(-32, -14), ca=2.8, e2=(36, -38), h2=(42, -20), crack=1.15, t=.5), dict(c=(6, -31.4), r=0., inn=.85, near=0, crack=1.2, ring=1., t=.6), dict(c=(4, -32), r=-.22, crack=1.25, t=.68), dict(c=(-2, -33), r=-.62, ring=.4, toes=.4, t=.76), dict(c=(-10, -34), r=-1.10, ring=.3, toes=.8, t=.84), dict(c=(-17, -36.6), r=-1.46, ring=.7, toes=1.1, t=.92), dict(c=(-16, -36.6), r=-1.40, ring=.3, toes=1., t=1.), dict(c=(-16.6, -36.6), r=-1.43, ring=0., t=1.08))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i in (5, 6): dust(f, CX + 6, GROUND - 1, 9, 38, 1. if i == 5 else .7, 2)
    if i in (5, 6, 7): toll(f, CX + 6, GROUND - 34, 40 + 9 * (i - 5), .95 - .25 * (i - 5), i * .4, 3)
    if i in (9, 10): dust(f, CX - 14, GROUND - 1, 9, 36, .9 if i == 9 else .6, 6)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'anvil', SOUND, BRONZE
