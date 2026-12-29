"""Diva del Abismo: she sings where no light gets, so she brings her own spotlight. It grows out of her forehead."""
import kit; CANVAS = (400, 198, 250, 176); kit.canvas(*CANVAS)
from kit import *
SKIN = ramp('142436', '37607a', '6b9fa8', 'a8d0c4', 'e2f4e0'); GOWN = ramp('1a0414', '480c26', '861a36', 'c23a46', 'f07c62'); VELVET = ramp('0b0716', '20122e', '3c2350', '6a4478', 'a87cae'); FIN = ramp('3a1026', '8e2c2a', 'dc6a34', 'f8c47c', 'fff2d8'); GOLD = ramp('4c2a10', 'a06a1c', 'e4b03c', 'fff0a4'); LIP = ramp('4c0420', 'c41c48', 'ff6a7c'); BONE = ramp('8a86a4', 'e4e0d8', 'ffffff'); SHADE = ramp('1a4a8e', '3c8cd4'); ROSE = ramp('1c4a28', '4c9438')
GLOW = ramp('1c5c94', '3cb4d4', 'a4f4e4', 'f8fff0')
PALETTE = SKIN + GOWN + VELVET + FIN + GOLD + LIP + BONE + SHADE + ROSE
#  puff: the air she has taken in; head; jaw: how open that mouth is; e, w, tr: far elbow and wrist, and where the trident points (bent: it is cardboard); e2, w2, op: near elbow and wrist, and how open her hand is; sk: how the skirt trails, fl: how much it opens; fan: her collar; lure: how her lamp swings; lamp: how much light it gives
BASE = dict(x=0., y=0., lean=0., sq=1., wide=1., puff=0., head=(0., 0., 0.), jaw=0., eye=.75, brow=0., e=(-34., -68.), w=(-51., -59.), tr=-1.60, bent=0., e2=(27., -63.), w2=(5., -65.), op=.3, a2=3.3, sk=0., fl=1., fan=1., lure=(0., 0.), lamp=1., down=0., roses=(), arms=1, t=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); t = p['t']; at = bend(p['x'], p['y'], p['lean'], p['sq'] * .955, p['wide'], 110., .06); P = lambda *L: [at(q) for q in L]; pf, sk, fl = p['puff'], p['sk'], p['fl']; w_ = lambda k, a=1.: a * math.sin(tau * (t + k)); flo = lambda q: (q[0], min(GROUND + .5, q[1])) + tuple(q[2:]); D = lambda x, y, *z: flo(at((x * (1 + (fl - 1) * min(1, max(0, (y + 56) / 40))) + sk * max(0, (y + 56) / 56) ** 1.5, y)) + z)
    # her tail, that the gown does not manage to hide
    K = [D(30, -12), D(44, -5), D(55, -6 + w_(.3)), D(61, -15 + w_(.2, 2))]; e, e0 = K[-1], curve(K, .9); a0 = math.atan2(e[1] - e0[1], e[0] - e0[0]) + .06 * w_(.1); f.limb(K, (9, 7.4, 5, 3.2), SKIN, -.10, lambda q, d: .22 * (np.sin(q * 50 + np.cos(d * 3) * 2) > .2) - .1, n=40)
    f.form([(e[0] + math.cos(a0 + u) * r_, e[1] + math.sin(a0 + u) * r_) + z for u, r_, z in ((2.4, 3, ()), (1.25, 9, ()), (.85, 22, (1,)), (.5, 15, ()), (.2, 21, (1,)), (-.1, 15, ()), (-.4, 24, (1,)), (-.75, 14, ()), (-1.1, 20, (1,)), (-1.5, 8, ()), (-2.4, 3, ()))], FIN, 4, -.02, add=.26 * np.sin(np.hypot(X - e[0], Y - e[1]) * .75))
    # the collar: a lionfish, open to its full
    o = at((3, -80 - 2 * pf)); n = 11; fa = p['fan']; ang = [-math.pi / 2 + (k - (n - 1) / 2) * .285 * fa + .02 * w_(k * .1) + .008 * p['lean'] for k in range(n)]; R_ = [(43 + 6 * (k % 2) - .5 * abs(k - 5) - 8 * (k == 5)) * (.55 + .45 * fa) for k in range(n)]; L = []
    for k in range(n): L.append((o[0] + math.cos(ang[k]) * R_[k], o[1] + math.sin(ang[k]) * R_[k], 1)); L += [(o[0] + math.cos((ang[k] + ang[k + 1]) / 2) * min(R_[k], R_[k + 1]) * .88, o[1] + math.sin((ang[k] + ang[k + 1]) / 2) * min(R_[k], R_[k + 1]) * .88)] if k < n - 1 else []
    d = np.hypot(X - o[0], Y - o[1]); f.form(L + [(o[0] + 10, o[1] + 6), (o[0] - 10, o[1] + 6)], FIN, 5, -.08, add=.25 * np.sign(np.sin(d * .60 + 1.)) - .04)
    for k in range(n): f.limb([o, (o[0] + math.cos(ang[k]) * R_[k] * .6, o[1] + math.sin(ang[k]) * R_[k] * .6), (o[0] + math.cos(ang[k]) * (R_[k] + 2), o[1] + math.sin(ang[k]) * (R_[k] + 2))], (1.8, 1.6, .7), FIN, .26 if k % 2 else .10, n=22, line=FIN[1])
    # far arm and the trident: painted wood, with a plaster where it broke in the second act
    def hand(W, a, o_, lo, near):
        ca, sa = math.cos(a), math.sin(a); Z = lambda *L: [(W[0] + u * ca - v * sa, W[1] + u * sa + v * ca) + tuple(z) for u, v, *z in L]
        for k in range(4): v = -3 + 2 * k; b = .5 * o_ * (k - 1.5); f.limb(Z((1, v * .7), (5.6 * (.6 + .4 * o_) + 1, v + 3 * b * .5 + (1 - o_) * .4), (9.4 * (.5 + .5 * o_) + 1.4, v * 1.1 + 5 * b + (1 - o_) * (1.6 - k * .6))), (1.9, 1.7, 1.), VELVET, lo + .10 + .05 * (k % 2), n=14, line=VELVET[0])
        f.form(Z((-3, -3.4), (2, -4), (4, 0), (2, 4), (-3, 3.4)), VELVET, 3, lo + .08); f.limb(Z((-1, -3), (2, -6 - o_), (5.4, -7 - 2 * o_)), (1.7, 1.5, .9), VELVET, lo + .14, n=12, line=VELVET[0])
    def sleeve(s0, e_, w0, lo, back):
        A, E, W = at(s0), at(e_), at(w0); f.limb([A, ((A[0] + E[0]) / 2, (A[1] + E[1]) / 2 + 1.5), E, ((E[0] + W[0]) / 2, (E[1] + W[1]) / 2 + .6), W], (7, 7.2, 6., 4.8, 3.4), SKIN, lo, n=40); m, v, q, d_ = tube([A, ((A[0] + E[0]) / 2, (A[1] + E[1]) / 2 + 1.5), E, ((E[0] + W[0]) / 2, (E[1] + W[1]) / 2 + .6), W], (7, 7.2, 6., 4.8, 3.4), 40); f.ink(m & (q > .34), VELVET, v + lo + .04 - .3 * (np.abs(q - .53) < .02)); f.flat(m & (np.abs(q - .35) < .022), GOLD[2])
        return A, E, W
    if p['arms']:
        A, E, W = sleeve((-13, -79 - 2 * pf), p['e'], p['w'], -.10, True); a = p['tr']; ca, sa = math.cos(a), math.sin(a); b = p['bent']; Z = lambda *L: [flo((W[0] + u * ca - v * sa, W[1] + u * sa + v * ca) + tuple(z)) for u, v, *z in L]; B = lambda *L: Z(*[(u, v + b * max(0, u - 33) ** 1.4 * .22) + tuple(z) for u, v, *z in L])
        f.limb(Z((-60, 0), (-10, 0), (33, 0)), (1.9, 1.9, 1.9), GOLD, .02, n=70); f.limb(B((33, 0), (45, 0), (55, 0), (63, 0)), (1.9, 1.8, 1.6, .5), GOLD, .10, n=30)
        for sg in (-1, 1): f.limb(B((35, 0), (38, 5 * sg), (42, 8.6 * sg), (50, 8.4 * sg), (57, 7 * sg)), (1.8, 1.9, 1.9, 1.6, .5), GOLD, .06, n=34); f.form(B((51, 6 * sg), (59, 7 * sg, 1), (51, 10.6 * sg)), GOLD, 2, .2)
        f.form(B((53, -3), (65, 0, 1), (53, 3)), GOLD, 2, .2); q = Z((31, 0))[0]; f.orb(q[0], q[1], 3.2, 3.2, GOLD, .1); f.form(Z((13, -3), (20, -3), (20, 3), (13, 3)), BONE, 2, .0); f.stroke(Z((14.6, -2.4), (18.6, 2.4)), BONE[0], .5); f.stroke(Z((18.6, -2.4), (14.6, 2.4)), BONE[0], .5)
        hand(W, a - 1.57 if abs(a + 1.57) > .6 else 3.0, 0., .0, False)
    # what the gown is lined with: a web, and what goes at the end of a web
    hem = [-45 + 14.2 * k for k in range(8)]; tip = lambda k: D(hem[k] + w_(k * .13, 1.4), 0)
    f.form([D(-42, -13), D(6, -16), D(50, -13), D(52, -1), D(6, 0), D(-46, -1)], LIP, 5, -.12); [f.stroke([D(x, -12), D(x * 1.04, -1)], LIP[0], .7) for x in range(-40, 54, 5)]
    for k in range(8):
        q = tip(k); g = -1 if k < 4 else 1; f.limb([(q[0], q[1] - 7), (q[0] + g * 1.5, q[1] - 2.8), (q[0] + g * 6, q[1] - 2.2), (q[0] + g * (9 + w_(k * .2, .8)), q[1] - 5.4), (q[0] + g * 6.6, q[1] - 7.4)], (3.4, 3., 2.2, 1.5, .7), GOWN, .12, n=26)
    L = [D(-11, -56), D(-23, -48), D(-35, -32), D(-43 , -14)]
    for k in range(8): q = tip(k); L += [(q[0], q[1] - 1.4, 1)] + ([(lambda u, v: ((u[0] + v[0]) / 2, u[1] - 10.5))(tip(k), tip(k + 1))] if k < 7 else [])
    m = f.form(L + [D(51, -16), D(42, -34), D(28, -49), D(12, -56)], GOWN, 15, -.05)
    for k in range(8):
        q = tip(k); c = (hem[k] - 5) / 50; Q = [D(1 + 11 * c, -55), D(1 + 30 * c, -40), D(3 + 43 * c, -20), (q[0], q[1] - 3)]; f.stroke(Q, GOWN[0], .9, m); f.stroke([(u + 1.8, v) for u, v in Q[1:]], GOWN[4 if k < 4 else 3], .6, m)
        if k < 7: c2 = (hem[k] + 2.1) / 50; Q = [D(1 + 24 * c2, -44), D(3 + 42 * c2, -24), D(4 + 47 * c2, -12)]; f.stroke(Q, GOWN[1], .8, m); f.stroke([(u - 1.6, v) for u, v in Q], GOWN[3], .5, m)
    for k in range(7):                                             # sequins, or what she calls sequins
        c2 = (hem[k] + 7.1) / 50
        for j, (v, u) in enumerate(((-10.6, 47.5), (-17, 45), (-24, 41))): q = D(4 + u * c2, v); s_ = .5 + .5 * math.sin(tau * (t * 2 + k * .21 + j * .17)); f.glow(np.where(np.abs(X - q[0]) + np.abs(Y - q[1]) < (1.7 if j == 0 else 1.1), (.35 + .6 * s_) * min(1.2, p['lamp'] + .1), 0), GLOW)
    # overskirt of velvet, gathered up like a curtain
    for S, lo in (((( 4, -57), (20, -53), (34, -40), (43, -25), (37, -20), (28, -26), (20, -20, 1), (14, -31), (8, -42)), -.02), (((2, -57), (-12, -56), (-23, -49), (-33, -36), (-39, -23), (-32, -19), (-24, -27), (-17, -21, 1), (-10, -34), (-4, -44)), .06)):
        g = f.form([D(*q) for q in S], VELVET, 7, lo); f.stroke([D(*q[:2]) for q in S[3 if S[0][0] == 4 else 4:]], GOLD[2], .9)
        for a_, b_, c_ in (((8, -54), (18, -44), (24, -26)), ((12, -54), (26, -44), (35, -26))) if S[0][0] == 4 else (((-4, -54), (-12, -44), (-18, -26)), ((-9, -54), (-22, -44), (-31, -25))): f.stroke([D(*a_), D(*b_), D(*c_)], VELVET[0], .8, g); f.stroke([(q[0] + 1.6, q[1]) for q in (D(*a_), D(*b_), D(*c_))], VELVET[3], .5, g)
    # bodice, and the lungs of the company
    z = 1 + .13 * pf; f.form(P((-10, -54), (-12 * z, -61), (-19 * z, -66 + 1.4 * pf), (-23.4 * z, -73 + .4 * pf), (-21 * z, -82 - 2.4 * pf), (-11, -88 - 3 * pf), (3, -89 - 3 * pf), (14, -85 - 2 * pf), (17 * (1 + .1 * pf), -74), (13 + 1.2 * pf, -62), (11.6, -54), (1, -49)), GOWN, 10, .04, .05)
    f.stroke(P((-19 * z, -65.6 + 1.4 * pf), (-8, -64 + pf), (4, -66), (15, -70)), GOWN[0], .9); [f.stroke(P((x, -64), (x * .8 - .4, -52)), GOWN[1], .7) for x in (-8, -2.6, 3, 9)]; [f.stroke(P((x + 1.4, -63), ((x + 1.4) * .8 - .4, -52.6)), GOWN[4], .45) for x in (-8, -2.6)]
    f.form(P((-11.6, -56), (0, -51), (12.6, -56), (12, -52.6), (.6, -46.4, 1), (-11, -52.6)), GOLD, 2, .02)
    for k in range(9): q = at((-22 * z + (36 + 4 * pf) * k / 8, -81.6 - 2 * pf + 5.4 * math.sin(math.pi * (k / 8) ** .8))); f.form([(q[0] - 3.4, q[1] - 2.4), (q[0] + 3.4, q[1] - 2.4), (q[0] + 2.8, q[1] + 2.6), (q[0], q[1] + 4), (q[0] - 2.8, q[1] + 2.6)], FIN, 2, .24 - .1 * (k % 2))
    q = at((-9 * z, -76 - pf)); f.orb(q[0], q[1] + 2, 3.2, 3.6, GLOW[:3] and SHADE + BONE[1:], .1); f.stroke([(q[0] - 4, q[1] + 2), (q[0] - 2, q[1] - 2), (q[0] + 2, q[1] - 2), (q[0] + 4, q[1] + 2)], GOLD[2], .7)
    # neck, chins and that face
    o_ = at((-7 + p['head'][0], -86 - 2 * pf + p['head'][1])); hr = p['head'][2] + .008 * p['lean']; hd = about((-7, -86), hr); K_ = lambda *L: [(lambda z: (o_[0] + z[0] + 7, o_[1] + z[1] + 86) + tuple(z[2:]))(hd(q)) for q in L]; j = p['jaw']; J = 13 * j
    f.form([*P((9, -87 - 2 * pf), (-14, -86 - 2 * pf))] + K_((-16, -94), (6, -96)), SKIN, 5, -.12); [f.orb(*(lambda q: (q[0], q[1]))(at((-15 + 3.3 * k, -87.4 - 2 * pf + 2.6 * math.sin(math.pi * k / 7)))), 1.9, 1.9, BONE, .1, line=SKIN[0]) for k in range(8)]
    # hair behind: wound up like a nautilus
    hz = K_((2, -115))[0]; rx, ry = 16.5, 15.5; ca, sa = math.cos(hr), math.sin(hr); u, v = ((X - hz[0]) * ca + (Y - hz[1]) * sa) / rx, (-(X - hz[0]) * sa + (Y - hz[1]) * ca) / ry
    f.form(K_((-16, -103), (-17, -113), (-12, -124), (0, -130.4), (12, -127), (19, -117), (18, -106), (12, -97), (10, -88), (4, -92)), VELVET, 9, .02); rr, aa = np.hypot(u, v), np.arctan2(v, u); hm = (f.rgb[..., None, :] == np.array(VELVET, np.uint8)).all(-1).any(-1) & (rr < 1.12) & f.solid; sp = np.sin(np.log(np.maximum(rr, .06)) * 6.6 + aa + 1.0); f.flat(hm & (sp > .84), VELVET[0]); f.flat(hm & (sp < -.80) & (sp > -.97), VELVET[4]); f.flat(hm & (sp <= -.97), SHADE[1])
    f.form(K_((8, -100), (15, -108), (22, -109, 1), (19, -101), (25, -97, 1), (19, -93), (20, -86, 1), (12, -88), (7, -92)), FIN, 3, .04, add=.2 * np.sin((X + Y) * 1.1)); q = K_((7, -87))[0]; f.orb(q[0], q[1] + 1, 2, 3, GOLD, .2)
    h = f.form(K_((-21, -104), (-12, -110), (0, -108.6), (7, -101), (7.4, -91), (4, -84 + .5 * J), (-5, -79 + J), (-17, -78.6 + J), (-25, -82 + J), (-27.4, -88 + .6 * J), (-25, -93), (-23, -98)), SKIN, 8, .05)
    # mouth: painted with care around something that should not be painted
    if j > .06:
        f.form(K_((-26.6, -91), (-17, -93.6), (-6, -92.6), (0, -88 + .3 * J), (-2, -83 + .85 * J), (-9, -80 + J), (-19, -80 + J), (-26, -83.6 + J)), LIP, 3, .10); f.flat(ring(K_((-24.8, -89.8), (-17, -91.4), (-7, -90.4), (-2.4, -87.4 + .3 * J), (-4.4, -84 + .82 * J), (-10, -82.4 + J), (-19, -82.4 + J), (-24.4, -85 + J))), LIP[0]); f.form(K_((-20, -84 + .92 * J), (-14, -86.6 + .8 * J), (-7, -85 + .85 * J), (-9, -83 + .97 * J), (-18, -83 + .97 * J)), LIP, 2, .2)
        f.teeth(K_((-24.6, -90.4))[0], K_((-3.6, -89.4))[0], 7, 2.6 + 3.4 * min(1, j), BONE, .95, .55); f.teeth(K_((-6, -83.4 + .95 * J))[0], K_((-24, -84.4 + J))[0], 6, 3 + 5 * min(1, j), BONE, .95, .5)
    else:
        f.form(K_((-28, -86.4), (-23, -89.6), (-18, -88), (-13, -89.4), (-5, -88), (-1.6, -86, 1), (-6, -83), (-15, -81.4), (-24, -82.4)), LIP, 3, .08); f.stroke(K_((-27, -86.2), (-16, -86), (-3, -86.4)), LIP[0], .8); f.teeth(K_((-4.4, -85.6))[0], K_((-26, -85.6))[0], 6, 6.4, BONE, .95, .42)
    f.stroke(K_((-18, -95), (-21.4, -93.6), (-18.6, -92.4)), SKIN[1], .7); q = K_((-1, -89 + .3 * J))[0]; f.flat((np.abs(X - q[0]) < 1.1) & (np.abs(Y - q[1]) < 1.1), VELVET[0]); q = K_((1, -94 + .3 * J))[0]; f.flat((np.hypot((X - q[0]) / 4.4, (Y - q[1]) / 2.6) < 1) & h & CHECK, LIP[2])
    br = p['brow']
    for x, y, wd, k in ((-18.4, -99.4, 3.6, 1), (-6.4, -99.2, 4.6, -1)):
        q = K_((x, y))[0]; f.flat((np.hypot((X - q[0]) / (wd + 1), (Y - q[1]) / 4.4) < 1) & h, SHADE[0]); f.eye(q[0], q[1] + .8, wd, 3.8, GLOW, p['eye'], (.22 * k + .3 * br * k), VELVET[0], look=(-1, .4), cut=h); f.flat((np.abs(X - q[0] + 1.2) < .9) & (np.abs(Y - q[1] - 1.) < 2.2 * min(1, p['eye'])), VELVET[0])
        f.form(K_((x - wd - 1.6, y + .6 - 2.4 * p['eye'] * .5), (x - wd * .5, y - 4.6), (x + wd * .6, y - 4.8), (x + wd + 1.4, y + .4 - 1.2 * p['eye']), (x + wd * .4, y + 1.2 - 3.6 * p['eye'] * .8), (x - wd * .5, y + 1. - 3.4 * p['eye'] * .8)), SHADE, 2, .24)
        for u_ in (-1, 0, 1): q0 = K_((x + (wd + .6) * (.9 if k < 0 else -.9) - u_ * .5, y - 1 - u_ * 1.2))[0]; q1 = K_((x + (wd + 4.4) * (1 if k < 0 else -1), y - 3 - u_ * 2.6))[0]; f.stroke([q0, q1], VELVET[0], .55, np.ones_like(f.solid))
        f.stroke(K_((x - wd - 1, y - 6 - br * k * 1.4), (x, y - 8.4), (x + wd + 1, y - 6.4 + br * k * 1.4)), VELVET[1], .8, h | f.solid)
    f.form(K_((-22, -102), (-20, -109), (-12, -114), (0, -113), (9, -106), (9, -99), (3, -105), (-6, -108.4), (-15, -107)), VELVET, 4, .12); f.stroke(K_((-20, -106), (-11, -111.6), (0, -110.6), (7, -105)), VELVET[4], .6)
    f.form(K_((6, -103), (10.6, -98), (9.6, -91), (11.6, -86, 1), (6.4, -90), (5.4, -97)), VELVET, 2, .10)
    # her own spotlight
    lx, ly = p['lure']; Q = K_((-13, -111), (-14, -122), (-20, -128)) + [(o_[0] - 24 + lx * .6, o_[1] - 40 + ly * .5), (o_[0] - 27 + lx, o_[1] - 31 + ly)]; f.limb(Q, (2.4, 1.8, 1.4, 1.2, 1.3), VELVET, .16, n=50); q = Q[-1]; f.form([(q[0] - 2.4, q[1] - 1), (q[0], q[1] - 3.4), (q[0] + 2.4, q[1] - 1), (q[0] + 3, q[1] + 2), (q[0] - 3, q[1] + 2)], GOLD, 2, .1); lm = p['lamp']
    f.orb(q[0], q[1] + 5.4, 4.4, 4.6, SHADE + BONE[1:], .1); f.glow(np.where(np.hypot(X - q[0], Y - q[1] - 5.4) < 4.2, np.clip(lm * (1.25 - np.hypot(X - q[0] + 1, Y - q[1] - 4.4) / 6), 0, 1.1), 0), GLOW); d = np.hypot(X - q[0], Y - q[1] - 5.4); f.glow(np.where((d > 5.4) & (d < 7.4 + 2.6 * lm) & ~f.solid, np.clip(.40 * lm * (1.5 - d / 9.5), 0, .42), 0), GLOW)
    if p['arms']:
        S0 = at((12, -80 - 2 * pf)); sleeve((13, -77 - 2 * pf), p['e2'], p['w2'], .04, False); hand(at(p['w2']), p['a2'], p['op'], .06, True)
        for k, (u_, v_) in enumerate(((6, -2), (2, 5), (-3, -5), (0, 0))): f.orb(S0[0] + u_, S0[1] + v_, (6.4, 6.4, 6.6, 8.4)[k], (6., 5.4, 5.4, 7.)[k], GOWN, .02 + .05 * (k > 1), line=GOWN[0] if k < 3 else GOWN[1])
        for u_ in (-4, 0, 4): f.stroke([(S0[0] + u_ * .5, S0[1] - 6), (S0[0] + u_, S0[1]), (S0[0] + u_ * .7, S0[1] + 6)], FIN[3], .6)
    for x, y, a, z in p['roses']:
        x, y = CX + x, min(GROUND - 2.4, GROUND + y); ca, sa = math.cos(a), math.sin(a); f.limb([(x, y), (x + ca * 6, y + sa * 6), (x + ca * 11, y + sa * 11)], (.9, .8, .7), ROSE, .2, n=12); f.form([(x + ca * 6, y + sa * 6), (x + ca * 7 - sa * 3, y + sa * 7 + ca * 3), (x + ca * 10 - sa * 2, y + sa * 10 + ca * 2)], ROSE, 1, .3); f.orb(x, y, 3.4 * z, 3.2 * z, LIP, .16, line=LIP[0]); f.stroke([(x - 1.6, y - .4), (x, y + 1), (x + 1.4, y - .8), (x - .4, y - 1.4)], LIP[0], .5)
    f.p = p; return f
def voice(f, x, y, R, k, wide=.6, w=2., a0=math.pi, seed=0.):       # what comes out of her: rings that tremble, thick in the middle and thin at the ends
    d = np.hypot(X - x, Y - y); an = np.arctan2(Y - y, X - x); da = np.abs((an - a0 + math.pi) % tau - math.pi) / wide; hot = np.zeros_like(d)
    for n, r_ in enumerate(R): e = np.abs(d - r_ - (.6 + r_ * .016) * np.sin(an * 17 + n * 2.1 + seed)) / (w * (.7 + r_ / 170) * np.sqrt(np.clip(1.02 - da * (1 + .12 * (n % 2)), 0, 1)) + .01); hot = np.maximum(hot, np.where(e < 1, k * (1.1 - .45 * e - .35 * da) * (1 - .05 * n), 0))
    f.glow(hot * (~f.solid), GLOW)
def idle(i):
    t, b, l, l2, l3 = sway(i); o = {14: .10, 15: .32, 16: .45, 17: .36, 18: .46, 19: .30, 20: .08}.get(i, 0)                                # mi, mi, mi
    f = figure(t=t, sq=1 + .010 * b, lean=-1.2 * l2 + 2.2 * o, puff=.18 + .20 * b + .5 * o, head=(-.6 * l2, .3 * l2 - 1.4 * o, .025 * l2 + .22 * o), jaw=o, eye={6: .4, 7: .06, 8: .45}.get(i, .75 - .9 * o if o < .4 else .3), brow=-.6 * o, e=(-34, -68 + .5 * l2), w=(-51 + .3 * l2, -59), e2=(27 + .5 * l2, -63 - .8 * l2), w2=(5 + .4 * l2 - 3 * o, -65 - .8 * l2 - 2 * o), op=.3 + .08 * l3 + .8 * o, sk=1.5 * l3, fan=1 + .012 * b + .03 * o, lure=(2.0 * l3, 1.1 * l2), lamp=1 + .08 * math.sin(tau * 3 * t))
    if o > .2: voice(f, CX - 26, GROUND - 78, (12 + 3 * (i - 15), 19 + 3 * (i - 15)), .7, .5, 1.)
    return f
AT = steps(BASE, None, dict(lean=3, head=(1, 0, -.02), eye=.9, brow=.6, e=(-31, -72), w=(-42, -68), tr=-1.95, sk=-1.4, lure=(-2, 0), t=.1), dict(x=4, lean=7, sq=.975, puff=.5, head=(1, 0, -.04), brow=1., e=(-23, -66), w=(-25, -62), tr=-2.75, sk=-4, lure=(-4, 1), e2=(24, -62), t=.2), dict(x=8, lean=12, sq=.95, puff=.9, eye=1.1, e=(-9, -60), w=(-6, -57), tr=-3.10, sk=-6, lure=(-6, 1), jaw=.2, t=.3),
    dict(x=-24, y=3, lean=-11, sq=1.03, puff=.4, head=(-2, 0, .02), jaw=.7, e=(-36, -70), w=(-50, -66), tr=-3.10, e2=(28, -72), w2=(42, -80), op=1., a2=-.5, sk=11, fl=.92, lure=(9, -2), fan=.9, t=.42), dict(x=-44, y=0, lean=-18, sq=.95, puff=.1, head=(-3, 1, .06), jaw=1.1, eye=1.15, e=(-42, -66), w=(-62, -60), tr=-3.16, bent=.10, e2=(30, -76), w2=(45, -90), op=1.2, a2=-.8, sk=15, fl=1.05, lure=(-7, 2), t=.5), dict(lean=-16, w=(-60, -60), bent=-.9, jaw=.7, sk=8, lure=(3, 1), t=.58),
    dict(x=-28, lean=-4, sq=.98, head=(-1, 1, -.04), jaw=.15, brow=-.8, eye=1.1, e=(-36, -70), w=(-52, -66), tr=-2.3, bent=-.8, e2=(28, -66), w2=(22, -76), op=.5, a2=3.6, sk=-5, fl=1., fan=1., lure=(-3, 0), t=.7), dict(x=-12, lean=2, sq=1., brow=.4, eye=.6, jaw=0., e=(-34, -70), w=(-50, -62), tr=-1.75, bent=.35, e2=(27, -64), w2=(8, -67), op=.3, a2=3.3, sk=-3, lure=(2, 0), t=.84), dict(x=-2, lean=1, head=(0, 0, 0.), brow=0., eye=.75, e=BASE['e'], w=BASE['w'], tr=-1.60, bent=0., sk=1, w2=BASE['w2'], e2=BASE['e2'], puff=.15, t=.95))
def under(f, *a, **k):                                             # a wake that passes behind her
    m, l0, c0 = f.solid.copy(), f.lit.copy(), f.light.copy(); sweep(f, *a, **k); f.lit[m] = l0[m]; f.light[m] = c0[m]
def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i])
    if i in (4, 5):
        x1 = CX - (112 if i == 4 else 158); y = GROUND - (61 if i == 4 else 54)
        for k in (-1, 0, 1): L = 74 - 12 * abs(k); u = np.clip((X - x1 + 6) / L, 0, 1); f.glow(np.where((np.abs(Y - y - 7.6 * k - (X - x1) * .02) < 1.7 * (1 - u)) & (X > x1 + 2) & (X < x1 + L), .95 * (1 - u), 0) * (~f.solid), STEELARC)
        dust(f, CX + (6 if i == 4 else -24), GROUND - 1, 8, 36, .8, 3)
    if i == 5:
        for k in (-1, 0, 1): f.glow(blast(CX - 172, GROUND - 53 + 9 * k, 13 + 4 * (k == 0), 1.05, 3 + k) * (~f.solid), STEELARC)
    if i == 6: f.glow(blast(CX - 172, GROUND - 53, 21, .42, 5) * (~f.solid), STEELARC)
    return f
HV = steps(BASE, None, dict(eye=.1, jaw=.12, head=(0, 0, -.06), brow=-.5, op=1., w2=(1, -68), lean=-1, puff=.1, t=.08), dict(lean=4, puff=.9, eye=.35, jaw=.3, head=(1, -1, .10), op=.7, fan=.86, lamp=.75, sk=-2, lure=(-2, 1), t=.16), dict(lean=7, puff=1.6, sq=1.02, jaw=.42, head=(2, -1, .20), fan=.7, lamp=.5, sk=-4, w=(-50, -62), lure=(-4, 2), eye=.12, t=.24), dict(lean=10, puff=2.2, sq=1.03, jaw=.5, head=(3, -2, .28), fan=.58, lamp=.3, sk=-6, e2=(29, -66), w2=(7, -72), lure=(-5, 3), t=.32), dict(lean=11, puff=2.5, jaw=.05, head=(3, -2, .24), fan=.5, lamp=.16, eye=1.2, brow=.6, t=.40),
    dict(lean=9, puff=2.6, sq=1., head=(3, -1, .20), lamp=.12, brow=1., t=.46), dict(x=-8, lean=-6, puff=1.6, jaw=1.0, head=(-1, 0, .05), fan=1.05, lamp=1.4, e2=(28, -74), w2=(34, -86), a2=-1.1, op=1., sk=6, lure=(7, -3), t=.54), dict(x=-18, lean=-14, puff=.3, sq=.98, jaw=2., head=(-4, -1, .10), eye=1.25, fan=1.22, lamp=2., e=(-37, -76), w=(-55, -76), tr=-1.75, e2=(32, -82), w2=(47, -98), a2=-1.0, op=1.3, sk=13, fl=1.08, lure=(10, -5), t=.62), dict(x=-17, lean=-13, jaw=1.85, head=(-4, 0, .06), sk=11, lure=(7, -5), t=.68), dict(x=-17, lean=-14, jaw=2., head=(-4, -1, .11), puff=.1, sk=13, lure=(10, -4), eye=.9, t=.74),
    dict(x=-12, lean=-8, jaw=.8, puff=-.1, head=(-2, 1, 0.), fan=1.05, lamp=1.2, eye=.3, brow=0., e=(-35, -70), w=(-52, -62), tr=-1.62, e2=(29, -72), w2=(38, -78), sk=2, fl=1., lure=(-3, 0), t=.82), dict(x=-6, lean=0, jaw=.2, puff=.6, head=(0, 1, -.06), fan=1., lamp=1., eye=.1, e2=(28, -65), w2=(12, -68), a2=3.4, op=.6, sk=-4, lure=(-3, 1), t=.90), dict(x=-1, lean=.5, jaw=0., puff=.3, head=(0, 0, .02), eye=.6, e=BASE['e'], w=BASE['w'], tr=-1.6, e2=BASE['e2'], w2=BASE['w2'], op=.35, a2=3.3, sk=-1, lure=(1, 0), t=.97))
def heavy(i):                                                      # the impossible note: the glasses go first
    if i == 0: return idle(0)
    f = figure(**HV[i]); mx, my = CX - 34, GROUND - 78
    if i in (3, 4): voice(f, mx, my, (34 - 9 * (i - 3), 48 - 9 * (i - 3)), .42, .5, 1., seed=i)
    if i == 7: voice(f, mx, my, (14, 26, 39), 1., .7, 2.6)
    if i in (8, 9, 10):
        k = i - 8; voice(f, mx - 22, my + 4, [18 + 17 * n + 5.6 * k for n in range(7)], 1.12 - .12 * k, .58, 3.6, math.pi - .04, seed=k * 2.)
        f.glow(blast(CX - 176, GROUND - 68, 30 - 4 * k, 1. - .28 * k, 4 + k) * (~f.solid), GLOW)
        for n in range(11): a = n * .57 + .2; q = (CX - 172 + math.cos(a) * (20 + 9 * k + 5 * (n % 3)), GROUND - 68 + math.sin(a) * (17 + 8 * k + 4 * (n % 2)) + 5 * k * k); z = 3.4 - .5 * k; f.glow(np.where(poly([(q[0] + z * math.cos(n * 2.3 + k), q[1] + z * math.sin(n * 2.3 + k)), (q[0] + z * .6 * math.cos(n * 2.3 + k + 2.1), q[1] + z * .6 * math.sin(n * 2.3 + k + 2.1)), (q[0] + z * math.cos(n * 2.3 + k + 3.6), q[1] + z * math.sin(n * 2.3 + k + 3.6))]), .95, 0) * (~f.solid), GLOW)
        dust(f, CX + 6, GROUND - 1, 8, 58, .7 - .1 * k, 4 + k)
    if i == 11: voice(f, mx - 30, my + 4, (92, 112), .5, .5, 2.6, seed=3.)
    return f
CURT = dict(sq=.80, fl=1.24, lean=-6, head=(-5, 4, -.14), eye=.08, brow=-.6, e=(-41, -72), w=(-62, -80), tr=-1.95, e2=(31, -70), w2=(48, -84), op=1.2, a2=-.6, lamp=1.6)
CT = steps(BASE, None, dict(head=(0, -1, .08), puff=.5, eye=.5, brow=-.6, e2=(29, -66), w2=(20, -72), op=.7, a2=3.8, sk=-2, lure=(-2, 0), t=.1), dict(sq=.99, lean=2, puff=.6, e=(-38, -70), w=(-57, -68), tr=-1.75, e2=(31, -72), w2=(44, -86), op=1.1, a2=-.8, fl=1.05, lamp=1.2, sk=-1, eye=.3, t=.2, roses=((-118, -96, .6, 1.),)), dict(CURT, sq=.90, fl=1.14, lean=-2, head=(-2, 2, -.05), roses=((-88, -84, 1.4, 1.), (-126, -88, .2, 1.)), t=.3), dict(CURT, puff=0., sk=3, lure=(-3, 3), roses=((-62, -40, 2.2, 1.), (-94, -92, 1.0, 1.), (64, -104, 2.6, 1.)), t=.4), dict(sq=.77, lure=(-1, 4), roses=((-58, -1, 3.4, 1.), (-70, -62, 1.8, 1.), (62, -62, 3., 1.)), t=.5), dict(sq=.78, lure=(1, 3), roses=((-58, -1, 3.4, 1.), (-74, -1, 2.9, 1.), (64, -2, 3.3, 1.), (-86, -56, 1.2, 1.), (80, -70, 2.4, 1.)), t=.6),
    dict(sq=.86, fl=1.14, lean=-3, head=(-3, 2, -.06), eye=.2, w2=(40, -80), lure=(3, 1), t=.7, roses=((-58, -1, 3.4, 1.), (-74, -1, 2.9, 1.), (64, -2, 3.3, 1.), (-90, -1, .3, 1.), (80, -1, 3.6, 1.))), dict(sq=.96, fl=1.05, lean=1, puff=.5, head=(0, 0, .08), eye=.3, e=(-37, -70), w=(-55, -64), tr=-1.68, e2=(29, -66), w2=(10, -70), a2=3.4, op=.2, lure=(2, 0), sk=-3, t=.78), dict(sq=1.01, fl=1., lean=2, puff=.7, head=(0, -1, .10), lamp=1.3, sk=-2, w2=(4, -69), t=.86), dict(sq=1., lean=0, puff=.3, head=(0, 0, .02), e=BASE['e'], w=BASE['w'], tr=-1.6, e2=BASE['e2'], w2=(5, -66), eye=.6, brow=0., lamp=1.05, sk=0, lure=(0, 0), op=.3, a2=3.3, roses=(), t=.94), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if 3 <= i <= 9:                                                # the spotlight, for once, comes from above
        k = min(1, (i - 2) / 2) * (1 if i < 8 else .75 - .3 * (i - 8)); w = 20 + Y * .38; u = np.abs(X - CX - 2) / w; f.glow(np.where((u < 1) & (Y < GROUND - 1) & (np.clip(Y / 60, 0, 1) * k > BAYER * .9) & ((np.floor(X) + np.floor(Y) * 2) % 4 < 2 + (np.abs(u - .93) < .05) * 2), .12 + .20 * (np.abs(u - .93) < .05), 0) * (~f.solid), GLOW); e = ((X - CX - 2) / 82) ** 2 + ((Y - GROUND + 1) / 6.) ** 2; f.glow(np.where((e < 1) & (e > .72) & (Y < GROUND + 3), .5 * k, 0) * (~f.solid), GLOW)
        sparks(f, [(CX + 4 + 64 * math.sin(n * 2.1 + i * .3), GROUND - 12 - ((n * 31 + i * 13) % 112), 1.3 if n % 2 else .9) for n in range(12)], GLOW)
    return f
HT = steps(BASE, dict(x=8, lean=14, sq=.99, puff=.3, head=(3, 0, .26), jaw=1.2, eye=.1, brow=-1., e=(-36, -78), w=(-54, -84), tr=-1.95, e2=(26, -82), w2=(34, -100), a2=-1.3, op=1.3, sk=-9, fl=1.05, fan=.8, lure=(-12, -5), t=.1), dict(x=16, lean=19, head=(5, 1, .36), w=(-52, -90), tr=-2.1, w2=(38, -102), sk=-13, fan=.7, lure=(-15, -10), eye=.05, t=.2), dict(x=12, lean=8, sq=.97, head=(1, 0, .10), jaw=.7, eye=1.25, e=(-34, -72), w=(-50, -66), tr=-1.7, e2=(28, -70), w2=(12, -78), a2=3.6, op=1.2, sk=7, fan=.9, lure=(8, 0), t=.35), dict(x=7, lean=-3, sq=.98, head=(-2, 1, -.04), jaw=.25, eye=1., brow=1.2, fan=1.14, puff=.8, w2=(6, -70), a2=3.4, op=.6, sk=6, lure=(6, 1), t=.5), dict(x=3, lean=0, sq=1., head=(0, 0, .04), jaw=0., eye=.8, brow=.9, fan=1.1, e=BASE['e'], w=BASE['w'], tr=-1.6, e2=BASE['e2'], w2=BASE['w2'], op=.3, a2=3.3, sk=-3, lure=(-3, 0), t=.7), dict(x=0, brow=.4, fan=1.03, puff=.4, eye=.6, sk=-1, lure=(1, 0), t=.86), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=12, lean=6, sq=1., puff=.9, head=(1, -1, .18), jaw=.6, eye=.3, brow=-1.2, e=(-34, -70), w=(-50, -62), tr=-1.66, e2=(28, -92), w2=(16, -108), a2=3.0, op=1., sk=4, fan=1., lure=(5, 0), fl=1., t=.3), dict(x=8, lean=-6, head=(-2, 0, .06), jaw=1., puff=.4, sk=9, lure=(8, 2), t=.4, lamp=1.3), dict(x=10, lean=9, sq=.96, head=(3, 0, .24), jaw=1.3, eye=.1, sk=-6, lure=(-7, 1), t=.5, lamp=.8), dict(x=8, lean=2, sq=.86, fl=1.16, head=(1, 1, .16), jaw=.9, w=(-52, -56), tr=-1.9, sk=3, lure=(4, 2), lamp=1.1, t=.6), dict(sq=.70, fl=1.3, lean=-3, puff=0., head=(-1, 2, .04), jaw=.6, w=(-54, -44), tr=-2.4, e2=(32, -72), w2=(28, -92), fan=.9, lamp=.7, lure=(-3, 3), t=.7), dict(sq=.54, fl=1.44, head=(-2, 3, -.08), jaw=.35, e=(-40, -48), w=(-58, -20), tr=-2.95, e2=(36, -56), w2=(46, -40), a2=.6, op=.8, fan=.8, lamp=1., lure=(4, 4), eye=.05, t=.8),
    dict(sq=.42, fl=1.55, head=(-3, 4, -.18), jaw=.2, w=(-60, -8), tr=-3.14, w2=(52, -14), fan=.72, lamp=.6, lure=(-1, 6), t=.88, roses=((-70, -40, 1.6, 1.),)), dict(sq=.38, fl=1.58, head=(-3, 4, -.22), jaw=.1, lamp=.9, lure=(1, 7), roses=((-84, -2, 3.2, 1.), (30, -46, 1.6, 1.)), t=.96), dict(lamp=.4, lure=(0, 7), roses=((-84, -2, 3.2, 1.), (26, -24, 2.6, 1.)), t=1.04), dict(lamp=.7, t=1.1), dict(lamp=.3, t=1.16), dict(lamp=.5, t=1.2), dict(lamp=.2, t=1.24))
def death(i):
    j = min(i, len(DT) - 1); f = figure(**DT[j])
    if i in (3, 4): voice(f, CX - 26, GROUND - 80, (16, 27, 38) if i == 3 else (30, 42, 54), .9 - .3 * (i - 3), .5, 1.8, seed=i)
    if i in (7, 8): dust(f, CX + 6, GROUND - 1, 9, 76, .8 - .2 * (i - 7), 3)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 14), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, HEAVY_VOICE, LIGHT, BITS = 'siren', 'mourner_wail', GLOW, GOWN
