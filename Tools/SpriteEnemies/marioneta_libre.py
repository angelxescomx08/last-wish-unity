"""Marioneta sin Hilos: she cut them herself, one by one, with the big scissors, and has kept the scissors. Nobody told her elbows which way they bend."""
import kit; CANVAS = (334, 180, 198, 158); kit.canvas(*CANVAS)
from kit import *
PAINT = ramp('3c2c48', '8c7690', 'cdb6b0', 'f2e2cc', 'fffaf0'); TEAL = ramp('0a2632', '125268', '1c90a0', '58ccc4', 'bcf4e0'); CREAM = ramp('4c3e58', '9c8c98', 'dccfb8', 'fbf2d8'); YARN = ramp('5c3012', 'b8741c', 'f0b830', 'ffe67c'); RUFF = ramp('4a4c74', 'a4aacb', 'f2f4f8'); RED = ramp('5c1026', 'd0344a', 'ff8c84'); STEEL = ramp('161a30', '465270', '94a6bc', 'e8f2f4'); PEG = ramp('301420', '8c4e30', 'd89a58'); GLINT = ramp('6c4a1c', 'dca43c', 'ffec98', 'fffef4')
PALETTE = PAINT + TEAL + CREAM + YARN + RUFF + RED + STEEL + PEG
#  pel, ch: where pelvis and chest hang (moved, turned); head: the same for the head; k1, a1, t1 / k2, a2, t2: near and far knee, ankle and turn of the shoe; e1, w1, h1: near elbow, wrist, turn of the hand; e2, w2: far ones, those of the scissors
#  sc: where the scissors point and how open they are; gap: how far the far forearm has gone off by itself; br: the plaits, late; cut: how the cut ends curl; up: threads that are not there any more (0..1); off: where each piece ends when nothing holds it
BASE = dict(x=0., y=0., lean=0., sq=1., pel=(0., 0., .06), ch=(0., 0., -.08), head=(0., 0., -.20), k1=(-9., -28.), a1=(-3., -11.), t1=-.9, k2=(10., -22.), a2=(8., -6.), t2=-.25, e1=(25., -67.), w1=(26., -48.), h1=1.62, e2=(-20., -50.), w2=(-31., -60.), sc=(-2.62, .34), br=(0., 0.), cut=0., up=0., jaw=0., eye=1., look=(-.7, .2), lid=0., gap=(0., 0.), off={}, blink=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); at = bend(p['x'], p['y'], p['lean'], p['sq'], 1., 84.); off = p['off']
    def J(name, pts):                                              # a piece where it belongs, or where it fell: always whole
        q = [at(z) for z in pts]; o = off.get(name)
        if not o: return q
        cx, cy = sum(z[0] for z in q) / len(q), sum(z[1] for z in q) / len(q); c, s = math.cos(o[2]), math.sin(o[2]); q = [(o[0] * o[3] + cx * (1 - o[3]) + (z[0] - cx) * c - (z[1] - cy) * s, o[1] * o[3] + cy * (1 - o[3]) + (z[0] - cx) * s + (z[1] - cy) * c) + tuple(z[2:]) for z in q]; low = max(z[1] for z in q) - GROUND - .4
        return [(z[0], z[1] - max(0, low)) + tuple(z[2:]) for z in q]
    def check(m, v, o, a=0., w=7., h_=10.):                      # the harlequin cloth
        c, s = math.cos(a), math.sin(a); u, t = (X - o[0]) * c + (Y - o[1]) * s, -(X - o[0]) * s + (Y - o[1]) * c; g = (np.floor(u / w + t / h_ + 50) + np.floor(u / w - t / h_ + 50)) % 2 == 0; f.ink(m & g, TEAL, v - .10, .3); f.ink(m & ~g, CREAM, v + .06, .3)
    def turned(name, a, b, w0, wm, w1, r, lo, harl=False):         # a limb out of the lathe: waist, belly, neck, a ring at each end
        A, B = J(name, (a, b)); d = (B[0] - A[0], B[1] - A[1]); n = math.hypot(*d) or 1; d = (d[0] / n, d[1] / n); Q = lambda u, v: (A[0] + d[0] * u - d[1] * v, A[1] + d[1] * u + d[0] * v); L = [Q(-.6, -w0 * .7), Q(n * .12, -w0), Q(n * .34, -wm), Q(n * .66, -(wm + w1) * .5), Q(n - 2, -w1), Q(n + .6, -w1 * .7)]; R_ = [Q(n + .6, w1 * .7), Q(n - 2, w1), Q(n * .66, (wm + w1) * .5), Q(n * .34, wm), Q(n * .12, w0), Q(-.6, w0 * .7)]
        m = f.form(L + R_, r, max(3, wm), lo + .06)
        if harl: check(m, relief(m, max(3, wm)) + lo + .08, A, math.atan2(d[1], d[0]) - math.pi / 2, 5.6, 8.4)
        else:
            for u, w in ((n * .14, w0), (n - 3.4, w1)): f.stroke([Q(u, -w * .9), Q(u + .8, 0), Q(u, w * .9)], TEAL[2], .8, m)
            f.stroke([Q(n * .3, -wm * .5), Q(n * .62, -w1 * .5)], r[-1], .5, m)
        return Q
    def peg(q, k=2.3): f.orb(q[0], q[1], k, k, PEG, .10); f.flat(np.hypot(X - q[0] - .4, Y - q[1] - .4) < .8, PEG[0])
    ends = []
    def shoe(name, a, t, lo):
        A = J(name, (a,))[0]; t = t + (off[name][2] if name in off else 0); c, s = math.cos(t), math.sin(t); Q = lambda *L: [(A[0] + u * c - v * s, min(GROUND + .6, A[1] + u * s + v * c)) + tuple(z) for u, v, *z in L]; f.form(Q((3.6, -2.4), (4, 3), (2.6, 5.8), (-5, 5.8), (-11, 5.4), (-14, 3.4, 1), (-9, 1.6), (-4, -1), (-3, -3)), TEAL, 3, lo + .06); f.stroke(Q((-11, 4.8), (2.4, 5)), TEAL[0], .5); f.form(Q((-3.6, -3.4), (4.4, -3.6), (4.4, -.6), (-3.6, -.4)), RUFF, 2, lo); q = Q((-6.4, .6))[0]; f.orb(q[0], q[1], 2.2, 2., RED, lo + .2)
    # frames of the body: pelvis and chest are two blocks with a peg between
    pe, ch = p['pel'], p['ch']; PV = about((3, -40), pe[2], pe[:2]); CH = about((0, -58), ch[2], ch[:2]); hip1, hip2, sh1, sh2 = PV((-1, -36)), PV((9, -37)), CH((10, -62)), CH((-9, -62))
    # head and plaits first of all the far one
    hd = p['head']; HD = about((-1, -68), hd[2], (hd[0] + ch[0], hd[1] + ch[1])); N = lambda *L: J('head', [HD(q) for q in L]); b1, b2 = p['br']; Hc = [HD(q) for q in ((-15, -78), (13, -76), (-1, -96), (-1, -66))]
    def NH(*L):                                                    # everything of the head goes with the head, wherever it rolls
        base = [at(q) for q in Hc]; o = off.get('head')
        if not o: return [at(HD(q)) for q in L]
        cx, cy = sum(z[0] for z in base) / 4, sum(z[1] for z in base) / 4; c, s = math.cos(o[2]), math.sin(o[2]); tx, ty = o[0] * o[3] + cx * (1 - o[3]), o[1] * o[3] + cy * (1 - o[3]); return [(tx + (z[0] - cx) * c - (z[1] - cy) * s, min(GROUND + .5, ty + (z[0] - cx) * s + (z[1] - cy) * c)) + tuple(z[2:]) for z in (at(HD(q)) for q in L)]
    def plait(pts, lo): f.limb(NH(*pts), (3., 3.6, 3.6, 3., 2.2), YARN, lo, lambda q, d: -.34 * ((q * 6) % 1 > .74), n=60); q = NH(pts[-1])[0]; q0 = NH(pts[-2])[0]; d = math.hypot(q[0] - q0[0], q[1] - q0[1]) or 1; g = ((q[0] - q0[0]) / d, (q[1] - q0[1]) / d); f.form([(q[0] - g[1] * 1.4, q[1] + g[0] * 1.4), (q[0] + g[0] * 6 - g[1] * 3.6, q[1] + g[1] * 6 + g[0] * 3.6, 1), (q[0] + g[0] * 5, q[1] + g[1] * 5), (q[0] + g[0] * 6.6 + g[1] * 3.6, q[1] + g[1] * 6.6 - g[0] * 3.6, 1), (q[0] + g[1] * 1.4, q[1] - g[0] * 1.4)], YARN, 2, lo + .1); f.orb(q[0], q[1], 2.4, 2.4, RED, .18)
    plait([(-11, -88), (-18, -95 + b2), (-26, -97 + b2 * 1.6), (-32 + b1 * .4, -92 + b2 * 2.2)], -.10)
    # far leg
    turned('leg2a', hip2, p['k2'], 3.4, 4.2, 2.8, CREAM, -.18, True); Q = turned('leg2b', p['k2'], p['a2'], 2.6, 3.4, 2., PAINT, -.16); shoe('foot2', p['a2'], p['t2'], -.14); q = J('leg2b', (p['k2'], p['a2']))[0]; peg(q); ends.append(q)
    # far arm, and the scissors that fill all of it
    g = p['gap']; e2, w2 = p['e2'], p['w2']; ef = (e2[0] + g[0], e2[1] + g[1]); wf = (w2[0] + g[0], w2[1] + g[1]); Q = turned('arm2b', ef, wf, 2.4, 3., 1.9, PAINT, -.06); q = J('arm2b', (ef, wf))
    if g[0] or g[1]: peg(q[0], 1.9)
    turned('arm2a', sh2, e2, 3.6, 5., 3., CREAM, -.10, True); peg(J('arm2a', (sh2, e2))[1]); W2 = q[1]; ends.append(W2)
    def scissors():
        a, so = p['sc']; o = off.get('sc'); H0 = W2 if not o else J('sc', (wf,))[0]; a = a + (o[2] if o else 0); pv = (H0[0] + math.cos(a) * 13, H0[1] + math.sin(a) * 13)
        for sgn, lo in ((1, -.12), (-1, .08)):
            c, s = math.cos(a + sgn * so), math.sin(a + sgn * so); B = lambda *L: [(pv[0] + u * c - v * s, min(GROUND + .6, pv[1] + u * s + v * c)) + tuple(z) for u, v, *z in L]; k = sgn
            f.form(B((-4, -1.8 * k), (4, -2.8 * k), (18, -2.6 * k), (30, -1.4 * k), (38, 1.6 * k, 1), (28, 2 * k), (12, 2 * k), (-4, 1.8 * k)), STEEL, 3, lo + .10); f.stroke(B((3, 1.2 * k), (18, 1.4 * k), (34, 1.2 * k)), STEEL[3], .6); f.stroke(B((4, -1.6 * k), (18, -1.4 * k), (28, -.6 * k)), STEEL[1], .5)
            f.limb(B((-3, 0), (-9, -1.4 * k), (-13, -4 * k), (-18, -4.4 * k), (-21, -1 * k), (-19, 2.6 * k), (-14, 2.4 * k), (-11, -.6 * k)), (1.7,) * 3, RED, lo + .16, n=60)
        f.orb(pv[0], pv[1], 2.2, 2.2, GLINT[:1] + YARN[1:], .16); return a, so, pv
    a_s = scissors()
    def hand(name, w, a, lo, grab):                                # a mitten of painted wood with its fingers marked
        W_ = J(name, (w,))[0] if name in off else at(w); a = a + (off[name][2] if name in off else 0); c, s = math.cos(a), math.sin(a); Q = lambda *L: [(W_[0] + u * c - v * s, min(GROUND + .6, W_[1] + u * s + v * c)) for u, v in L]
        if grab: f.form(Q((-1, -3), (3, -4), (7, -3), (7.6, 1.6), (4, 3.8), (-1, 2.8)), PAINT, 3, lo + .08); [f.stroke(Q((2 + 1.9 * k, -3), (2.2 + 1.9 * k, 2.6)), PAINT[1], .5) for k in range(3)]
        else: f.form(Q((-1, -2.2), (4, -3.4), (9, -3), (13, -1.2), (12, 1.2), (6, 3), (-1, 2.2)), PAINT, 3, lo + .08); f.form(Q((3, -2), (5, -5.8), (8, -6), (6.6, -2.4)), PAINT, 2, lo + .1); [f.stroke(Q((6, -1.6 + 1.6 * k), (12, -1.2 + 1.2 * k)), PAINT[1], .45) for k in range(3)]
    hand('hand2' if 'hand2' in off else 'arm2b', wf, a_s[0] - (off['sc'][2] if 'sc' in off else 0), .0, True)
    # near arm hangs from an elbow that is still up there
    # pelvis: striped bloomers; chest: harlequin, buttons and a ruff
    L = J('pel', [PV(q) for q in ((-8, -46), (3, -48), (14, -46), (18, -38), (15, -30), (8, -31), (3, -33), (-2, -30), (-9, -29), (-12, -37))]); m = f.form(L, TEAL, 6, .04); o = (sum(q[0] for q in L) / 10, sum(q[1] for q in L) / 10); dv = pe[2] + (off['pel'][2] if 'pel' in off else 0); u = (X - o[0]) * math.cos(dv) + (Y - o[1]) * math.sin(dv); v = relief(m, 6) + .06; f.ink(m & (np.floor(u / 3.2 + 40) % 2 == 0), CREAM, v); f.stroke([L[7], L[6], L[5]], TEAL[0], .7, m)
    for a_, b_ in ((L[9], L[7]), (L[5], L[3])): f.limb([a_, ((a_[0] + b_[0]) / 2, (a_[1] + b_[1]) / 2 + 1.6), b_] if a_ is L[5] else [L[8], ((L[8][0] + L[7][0]) / 2, (L[8][1] + L[7][1]) / 2 + 1), L[7]], (1.4, 1.4), RUFF, .0, n=14)
    if 'pel' not in off: q0, q1 = at(PV((3, -47))), at(CH((1, -49))); f.limb([q0, q1], (2.6, 2.4), PEG, .06, n=12)
    L = J('chest', [CH(q) for q in ((-11, -65), (-4, -68), (6, -68), (12, -65), (11, -57), (8, -49), (1, -47), (-6, -49), (-10, -57))]); m = f.form(L, TEAL, 7, .06); o = (sum(q[0] for q in L) / 9, sum(q[1] for q in L) / 9); dc = ch[2] + (off['chest'][2] if 'chest' in off else 0); check(m, relief(m, 7) + .10, o, dc)
    # near leg
    turned('leg1a', hip1, p['k1'], 3.6, 4.6, 3., CREAM, .02, True); turned('leg1b', p['k1'], p['a1'], 2.8, 3.6, 2.1, PAINT, .08); shoe('foot1', p['a1'], p['t1'], .04); q = J('leg1b', (p['k1'], p['a1']))[0]; peg(q, 2.5); ends.append(q)
    # ruff: a wheel of paper
    R0 = J('ruff', [CH((0, -67))])[0]; dr = dc if 'ruff' not in off else off['ruff'][2]
    for k in range(9): z = -1 + 2 * k / 8; u, v = 15 * z, 2.4 * (1 - z * z) + (k % 2) * .8 - 1; f.orb(R0[0] + u * math.cos(dr) - v * math.sin(dr), min(GROUND - 2, R0[1] + u * math.sin(dr) + v * math.cos(dr)), 3.4, 3.2, RUFF, .04 + .08 * (k % 2))
    # head: an egg of painted wood, with the jaw of a ventriloquist's doll
    j = p['jaw'] * 5; f.form(NH((12, -88), (15, -80), (12, -70), (4, -67), (0, -74), (4, -88)), YARN, 3, -.12)
    if j > .4: f.form(NH((-13, -72), (-13, -70 + j), (-9, -66.4 + j), (-3, -66 + j), (0, -69 + j), (1, -73)), PAINT, 3, -.04); f.flat(ring(NH((-12, -74), (-12, -71 + j * .5), (-1, -71 + j * .5), (0, -74))), PAINT[0])
    h = f.form(NH((-15, -81), (-13, -90), (-5, -95), (5, -94), (11, -87), (12, -78), (7, -70), (0, -67), (-6, -66.6), (-12, -69), (-15, -75)) if j <= .4 else NH((-15, -81), (-13, -90), (-5, -95), (5, -94), (11, -87), (12, -78), (7, -70), (1, -68), (0, -72.4), (-7, -72), (-13, -72.4)), PAINT, 9, .08, .05)
    # painted face: a blue lozenge over an eye, round cheeks
    f.flat(ring(NH((1, -92, 1), (7.4, -83, 1), (1.6, -73.6, 1), (-4, -83, 1))) & h, TEAL[2]); f.stroke(NH((1, -91.6), (7, -83), (1.6, -74.2)), TEAL[1], .5, h)
    for (u, v), w_ in (((-10, -82.6), 3.), ((1.6, -83), 4.)):
        q = NH((u, v))[0]; e_ = np.hypot((X - q[0]) / w_, (Y - q[1]) / (w_ + .4)) < 1; f.flat((np.hypot((X - q[0]) / (w_ + 1), (Y - q[1]) / (w_ + 1.4)) < 1) & h, PAINT[0]); 
        if p['blink'] or p['lid'] >= 1: f.flat(e_ & h, PAINT[2]); f.stroke(NH((u - w_ + .4, v + .8), (u, v + 1.6), (u + w_ - .4, v + .8)), PAINT[0], .7)
        else:
            f.flat(e_ & h, RUFF[2]); q2 = (q[0] + p['look'][0] * w_ * .5, q[1] + p['look'][1] * w_ * .5); f.flat((np.hypot(X - q2[0], Y - q2[1]) < 1.5) & e_ & h, PAINT[0])
            if p['lid'] > 0: f.flat(e_ & h & (Y < q[1] - w_ + 2 * w_ * p['lid']), PAINT[2])
        for z in (-.9, 0, .9): f.stroke(NH((u + z * w_ * .9, v - w_ - .8), (u + z * w_ * 1.4, v - w_ - 3)), PAINT[0], .5)
    for u, v, w_ in ((-12.4, -76, 1.7), (5.4, -75.4, 2.6)): q = NH((u, v))[0]; f.flat((np.hypot((X - q[0]) / w_, (Y - q[1]) / 2.3) < 1) & h, RED[2])
    q = NH((-7, -78.6))[0]; f.orb(q[0], q[1], 1.9, 1.7, RED, .16); f.stroke(NH((-13, -72.6), (-10, -71.4), (-6, -73), (-2, -71.4), (1, -73)), RED[1], .95)
    if j <= .4: f.stroke(NH((-11.4, -71), (-11, -67.6)), PAINT[1], .55); f.stroke(NH((-.6, -71), (-1, -67)), PAINT[1], .55)
    f.stroke(NH((8, -91), (6, -87), (8.6, -84), (7.4, -80)), PAINT[1], .55, h)
    # wool: a fringe of loops, a knot where the main thread was
    f.form(NH((-15, -84), (-16.6, -90), (-10, -97.6), (0, -99.6), (9, -96), (14, -88), (13, -80), (9.6, -85), (6, -89.6), (2, -88, 1), (-1.6, -92), (-6, -88.6, 1), (-9, -91.6)), YARN, 4, .10); [f.stroke(NH(*L), YARN[1], .6) for L in (((-12, -92), (-6, -96.6)), ((-3, -91), (0, -98)), ((4, -90), (5, -97)), ((9, -87), (10.6, -94)))]
    plait([(12, -87), (20, -92 + b1), (28, -91 + b1 * 1.6), (35 + b1 * .3, -84 + b1 * 2.2)], .08); q = NH((-1, -100))[0]; peg(q, 2.); ends.append(q)
    # near arm: up to the elbow it still believes; from there it just hangs
    turned('arm1b', p['e1'], p['w1'], 2.6, 3.2, 2., PAINT, .10); hand('arm1b' if 'arm1b' not in off else 'hand1', p['w1'], p['h1'], .10, False); turned('arm1a', sh1, p['e1'], 3.8, 5.4, 3.2, CREAM, .06, True); q = J('arm1b', (p['e1'], p['w1'])); peg(q[0], 2.5); ends.append(q[1])
    # what is left of the threads: cut ends that curl, and sometimes the memory of the rest
    hot = np.zeros((H, W)); t = p['cut']
    if not off:
        for k, q in enumerate(ends):
            if p['up'] > 0: L = [(q[0], q[1]), (q[0] + 1.5 * math.sin(t + k), q[1] - 40), (q[0] * .9 + CX * .1, 8)]; m_, _, z, _ = tube(L, (.55, .55), 60); hot = np.maximum(hot, np.where(m_ & ((z * 26 - t * 1.5) % 1 < .5 + .5 * p['up']), .55 * p['up'] * np.clip((Y - 8) / 40, .1, 1), 0))
            else: s_ = 1 if k % 2 else -1; L = [q, (q[0] + s_ * 2, q[1] - 4), (q[0] + s_ * (4 + math.sin(t + k)), q[1] - 6.6), (q[0] + s_ * (3 + 2 * math.sin(t + k)), q[1] - 9), (q[0] + s_ * (0 + 2 * math.sin(t + k)), q[1] - 7.6)]; hot = np.maximum(hot, np.where(tube(L, (.6, .5), 30)[0], .36, 0))
        if (g[0] or g[1]) and not off: qa, qb = at(e2), at(ef); m_, _, z, _ = tube([qa, ((qa[0] + qb[0]) / 2, (qa[1] + qb[1]) / 2 + 3), qb], (.6, .6), 40); hot = np.maximum(hot, np.where(m_ & ((z * abs(g[0]) / 5) % 1 < .6), .5, 0))
    f.glow(hot * (~f.solid), GLINT)
    f.p = p; f.piv = a_s[2]; f.sa = a_s[0]; f.ends = ends; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); sn = {8: .52, 9: .06, 10: .46, 11: .06, 12: .30}.get(i, .34 + .03 * l2)      # she hangs from nothing: hips one way, chest the other, the loose arm like a pendulum; and twice she tries the scissors on the air
    return figure(cut=tau * t, x=.8 * l, y=.5 + .5 * b, pel=(1.6 * l, 0, .06 + .06 * l), ch=(-1.2 * l2, -.5 * b, -.08 - .07 * l2), head=(-.6 * l2, .4 * l2, -.20 + .10 * l3), k1=(-9 - 1.2 * l2, -28 - .6 * l), a1=(-3 - 2.6 * l3, -11 - 1. * l2), t1=-.9 + .22 * l3, k2=(10 + .6 * l, -22), e1=(25 - .8 * l2, -67 - 1.2 * l2), w1=(26 + 5 * l3, -48.4 + .4 * abs(l3)), h1=1.62 - .34 * l3, e2=(-20 - .6 * l2, -50 + .8 * l2), w2=(-31 - .8 * l2, -60 + 1.4 * l3), sc=(-2.62 + .05 * l3, sn), br=(1.8 * l3, -1.6 * l3),
        blink=i in (17, 18), jaw=.0 if i not in (8, 10) else .5, look=(-.7, .2) if i < 13 or i > 21 else (.4, .8))
AT = steps(BASE, None,
    dict(cut=.6, x=3, lean=4, sq=.97, ch=(1, 1, .10), head=(1, 1, .10), k1=(-11, -30), a1=(-9, -14), e1=(26, -60), w1=(36, -46), h1=1.2, e2=(-20, -58), w2=(-22, -74), sc=(-1.9, .5), br=(-1, 1.5)),
    dict(cut=1.2, x=7, lean=8, sq=1., ch=(2, 0, .34), pel=(-1, 0, -.10), head=(3, 1, .75), k1=(-15, -34), a1=(-20, -18), t1=-.4, e1=(23, -54), w1=(38, -48), h1=.2, e2=(-15, -82), w2=(-3, -98), sc=(-1.0, .62), br=(-3, 4), look=(-1, .6), jaw=.4),
    dict(cut=1.8, x=11, lean=13, sq=.97, ch=(3, 1, .46), head=(5, 2, 1.25), k1=(-17, -37), a1=(-27, -26), t1=.0, e1=(26, -58), w1=(42, -66), h1=-.7, e2=(-10, -86), w2=(9, -100), sc=(-.35, .75), br=(-4, 6), look=(-1, 1), jaw=.8),
    dict(cut=2.4, x=-22, y=15, lean=-12, sq=1.04, ch=(-2, 0, -.30), pel=(1, 0, .16), head=(-2, 0, -.12), k1=(-20, -33), a1=(-37, -30), t1=.35, k2=(25, -32), a2=(41, -38), t2=2.7, e1=(24, -76), w1=(40, -88), h1=-.8, e2=(-24, -66), w2=(-40, -64), gap=(-7, 0), sc=(3.10, .80), br=(5, -5), jaw=1., look=(-1, 0)),
    dict(cut=3., x=-31, y=0, lean=-17, sq=.92, ch=(-3, 1, -.34), pel=(2, 1, .10), head=(-3, 2, .02), k1=(-19, -22), a1=(-24, -6), t1=0., k2=(23, -22), a2=(37, -8), t2=.75, e1=(22, -56), w1=(38, -52), h1=.1, e2=(-24, -57), w2=(-39, -55), gap=(-32, 0), sc=(3.10, .03), br=(-5, 4), jaw=1.),
    dict(cut=3.4, x=-31, sc=(3.12, .40), gap=(-30, 1), br=(3, -2), jaw=.6), dict(cut=4., x=-20, lean=-6, sq=.97, sc=(3.3, .10), gap=(-10, 0), ch=(-1, 0, -.10), head=(-1, 1, -.4), k1=(-13, -24), a1=(-14, -8), t1=-.2, k2=(16, -22), a2=(20, -6), t2=.1, e2=(-21, -55), w2=(-34, -58), e1=(24, -64), w1=(32, -46), h1=1.2, br=(3, -3), jaw=.1),
    dict(cut=4.8, x=-9, lean=0, sq=1., gap=(0, 0), pel=(1, 0, .16), ch=(0, 0, -.16), head=(0, 0, -.42), sc=(3.55, .3), k1=(-10, -28), a1=(-6, -12), t1=-.7, k2=(12, -22), a2=(11, -6), t2=-.2, w1=(20, -47), h1=1.9, e2=(-20, -51), w2=(-32, -59), br=(-2, 2), look=(-.7, .2)), dict(cut=5.6, x=-2, pel=(0, 0, .08), head=(0, 0, -.26), sc=(3.65, .34), w1=(28, -48), h1=1.5, a1=(-4, -11), t1=-.9, k2=(10, -22), a2=(8, -6), t2=-.25, br=(1, -1)))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i in (5, 6):                                                # two edges that meet: the cut stays in the air
        q = (f.piv[0] - 30, f.piv[1] + 1); hot = np.zeros((H, W)); L = 25 if i == 5 else 17
        for a in (.62, -.62, math.pi / 2): m, _, u, d = tube([(q[0] - L * math.cos(a), q[1] - L * math.sin(a)), q, (q[0] + L * math.cos(a), q[1] + L * math.sin(a))], (.4, 2.6 if a < 1 else 1.8, .4), 50); hot = np.maximum(hot, np.where(m, 1.1 - .5 * d - .5 * abs(u - .5), 0))
        f.glow(hot * (1 if i == 5 else .7) * (~f.solid), GLINT); sparks(f, [(q[0] - (6 + 4 * k) * math.cos(k * 1.1), q[1] + (9 + 3 * k) * math.sin(k * 1.9 + i), 1.2) for k in range(5)], GLINT)
    if i == 5: dust(f, CX - 52, GROUND - 1, 6, 20, .7, 3)
    return f
LIMP = dict(e1=(20, -74), w1=(26, -92), h1=1.3, e2=(-18, -74), w2=(-26, -92), sc=(1.75, .12), k1=(-7, -28), a1=(-6, -12), t1=-.95, k2=(9, -23), a2=(9, -8), t2=-1.05, head=(-3, 3, -.55), lid=.55)
CT = steps(BASE, None,
    dict(cut=.6, head=(0, 0, .16), look=(.1, -1), sc=(-3.1, .2), w2=(-33, -52), e2=(-21, -48), w1=(29, -50)),
    dict(cut=1.2, up=.4, y=2, e1=(23, -72), w1=(30, -66), h1=.4, e2=(-20, -62), w2=(-32, -70), sc=(2.6, .16), head=(0, -1, .20), look=(0, -1), br=(1, 1)),
    dict(LIMP, cut=1.8, up=.75, y=8, head=(0, 0, .05), lid=.2, br=(-1, -1)), dict(LIMP, cut=2.4, up=1., y=15, pel=(2, 0, .10), br=(-3, -3), a1=(-3, -12)), dict(LIMP, cut=3., up=1., y=17, x=3, pel=(4, 0, .20), ch=(1, 0, .02), a1=(2, -12), a2=(16, -9), sc=(1.55, .12), br=(-2, -4), head=(-3, 4, -.45)), dict(LIMP, cut=3.6, up=1., y=17, x=0, pel=(0, 0, .02), ch=(0, 0, -.08), a1=(-6, -11), a2=(9, -7), sc=(1.75, .12), br=(-3, -3)), dict(LIMP, cut=4.2, up=1., y=16, x=-3, pel=(-3, 0, -.12), ch=(-1, 0, -.14), a1=(-14, -12), a2=(1, -8), sc=(1.95, .12), head=(-4, 4, -.65)),
    dict(LIMP, cut=4.8, up=.7, y=13, x=0, lid=0., head=(0, 0, .0), look=(0, -.6), jaw=.5, sc=(1.75, .3), br=(2, 2)),
    dict(cut=5.2, up=0., y=0, x=0, sq=.88, pel=(0, 2, 0.), ch=(0, 3, -.02), head=(0, 5, -.05), k1=(-15, -20), a1=(-9, -7), t1=0., k2=(15, -19), a2=(12, -6), t2=.1, e1=(24, -56), w1=(37, -64), h1=-.7, e2=(-21, -52), w2=(-36, -58), sc=(3.4, .5), lid=0., look=(-.4, .4), jaw=.9, br=(5, -5)),
    dict(cut=5.8, sq=.97, pel=(0, 0, .04), ch=(0, 0, -.06), head=(0, 1, -.14), k1=(-11, -26), a1=(-5, -9), t1=-.6, k2=(11, -22), a2=(9, -6), t2=-.2, e1=(25, -65), w1=(30, -48), h1=1.3, e2=(-20, -51), w2=(-32, -60), sc=(3.6, .3), jaw=0., br=(-1, 1), look=(-.7, .2)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 3 <= i <= 8: sparks(f, [(CX - 34 + 70 * ((j * .37) % 1), GROUND - 16 - 118 * ((j * .23 + i * .09) % 1), .9 + .4 * (j % 2)) for j in range(10)], GLINT); f.glow(np.clip(1 - np.hypot((X - CX) / (30 + 3 * (i % 2)), (Y - GROUND + 1.2) / 3.4), 0, 1) * .34 * (~f.solid), GLINT)
    if i == 9: dust(f, CX, GROUND - 1, 8, 28, 1., 3)
    return f
HT = steps(BASE,
    dict(cut=.5, x=7, lean=12, sq=.98, ch=(4, -2, .20), pel=(-1, 0, -.10), head=(9, -7, .55), k1=(-16, -31), a1=(-24, -20), t1=.2, e1=(26, -76), w1=(42, -88), h1=-.9, e2=(-22, -66), w2=(-34, -80), sc=(-1.9, .7), br=(6, -6), jaw=1.2, look=(0, 0)),
    dict(cut=1., x=11, lean=17, sq=.96, ch=(7, -4, .30), head=(16, -12, 1.0), a1=(-28, -26), w1=(46, -84), w2=(-32, -86), sc=(-1.6, .85), br=(8, -7)),
    dict(cut=1.6, x=11, lean=6, sq=.95, ch=(2, 1, -.10), pel=(1, 0, .12), head=(3, 3, -.35), k1=(-7, -26), a1=(-3, -7), t1=-.2, e1=(26, -62), w1=(33, -44), h1=1.2, e2=(-20, -52), w2=(-32, -60), sc=(-2.7, .3), br=(-5, 5), jaw=.3, look=(.6, .6)),
    dict(cut=2.4, x=6, lean=0, sq=.97, ch=(-1, 0, .06), pel=(0, 0, 0.), head=(-1, 0, .22), w1=(20, -47), h1=1.9, sc=(-2.5, .2), br=(3, -3), jaw=0., look=(-.7, .2), a1=(-3, -9), t1=-.6), dict(cut=3.4, x=2, sq=.99, ch=(0, 0, -.1), pel=(0, 0, .08), head=(0, 0, -.32), k1=(-9, -28), a1=(-3, -11), t1=-.9, w1=(28, -48), h1=1.5, sc=(-2.62, .5), br=(-1, 1), e1=(25, -67), e2=(-20, -50), w2=(-31, -60)), None)
def hurt(i): return idle(0) if i in (5, 6) else figure(**(HT[i] if i < 4 else HT[4]))
#  where each piece ends when the pegs give: across, turn, the frame it lets go
FALL = dict(hand1=(46, 2.2, 3), arm1b=(36, 1.5, 3), hand2=(-50, .6, 3), arm2b=(-39, .9, 4), sc=(-62, .42, 3), arm1a=(30, 1.2, 4), arm2a=(-24, -1.1, 4), foot1=(-20, .9, 5), leg1b=(-12, 1.4, 5), foot2=(26, .5, 5), leg2b=(21, -1.4, 5), leg1a=(-2, 1.2, 5), leg2a=(12, -1., 5), pel=(8, .5, 5), chest=(2, -.7, 5), ruff=(-6, .1, 5), head=(-23, -1.5, 5))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(new=1, cut=2., x=6, head=(0, 0, .10), look=(.9, .9), jaw=.2, sc=(-2.8, .3), e1=(25, -68), w1=(32, -50), h1=1.3, br=(-2, 2)), dict(cut=3., look=(-.8, .9), head=(0, 0, -.12), jaw=.5), dict(cut=4., look=(0, 1), head=(0, 1, .02), jaw=.9), dict(look=(0, -.4), jaw=1.1, sq=.98))
def death(i):
    off = {}
    for n, (dx, a, s) in FALL.items():
        k = (i - s) / 3.
        if i >= 3 and k >= 0: k = min(1., max(.02, k)); w = k * k; roll = min(1, max(0, (i - 7) / 3)) if n == 'head' else 0; off[n] = (CX + 5 + dx - 12 * roll, GROUND - (13 if n == 'head' else 9 if n in ('pel', 'chest') else 2), a * w - .55 * roll, w)
    if off:
        for n in FALL: off.setdefault(n, (0., 0., 0., 0.))
    f = figure(**{**DT[min(i, 5)], 'off': off, 'lid': .6 if i in (8, 9) else 1 if i > 9 else 0, 'jaw': {7: 1.2, 8: .6, 9: .1}.get(i, 0) if i > 6 else DT[min(i, 5)]['jaw'], 'br': (0, 0) if i > 7 else DT[min(i, 5)]['br']})
    if i in (6, 7, 8): dust(f, CX + 2, GROUND - 1, 10, 48, .7 if i != 7 else 1., 4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'mannequin', GLINT, TEAL
