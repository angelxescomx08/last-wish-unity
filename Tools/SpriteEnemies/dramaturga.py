"""La Dramaturga: she has written how it ends. She lies on her stomach in her own theatre, bored, kicking her heels over the roof, and looks at you to copy you better."""
import kit; CANVAS = (424, 232, 250, 206); kit.canvas(*CANVAS)
from kit import *
VELVET = ramp('051a26', '0b3c4a', '136c76', '35a59c', 'a2e4c6'); GILT = ramp('3c1c1c', '8a5226', 'd29a3c', 'f7d878', 'fffbd6'); CREAM = ramp('4a4464', '8c86a2', 'cabfc2', 'f0e7d6', 'ffffff'); BLACK = ramp('08070f', '1a1728', '332f48', '5a5476', '9690ae'); PLUM = ramp('1a0a1e', '3a1636', '63284e', '94486a', 'cf8892'); SKIN = ramp('3e2446', '8c5e7c', 'cb9a9c', 'f1cfba', 'fff2e2'); RED = ramp('48091a', '9c1a2a', 'e0432f', 'ffa06c')
PAPER = ramp('7c5f48', 'c4a67a', 'ecd9aa', 'fffbe8'); SKY = ramp('4d7aa8', '86b8d0', 'bfe0e0', 'f2f4de'); WOOD = ramp('1c0f1a', '452826', '744830', 'a8764a'); BLOT = ramp('0a0d2c', '1d2a72', '4260c8', '9ab4ff'); LIME = ramp('6f8f2a', 'b4d048', 'e8f584', 'fbffd0', 'ffffff')
PALETTE = VELVET + GILT + CREAM + BLACK + PLUM + SKIN + RED + PAPER + SKY + WOOD + BLOT
#  th: the theatre (away from its place, its turn about piv); skew: how it wobbles; cur: how closed the curtain is; scene: 0 the snowy set, 1 the tragedy; lamps: the footlights
#  body, head: away from their place and turned; e, w: elbow and wrist of the hand that writes, pen: where the plume points, from the nib up; fist: she holds it like a dagger
#  e2, w2: the other arm; palm: 0 a fist under the chin, 1 an open hand, 2 the hand on the forehead; pa: its turn; b1, b2: the boots over the roof: turn and height
BASE = dict(x=0., y=0., th=(0., 0., 0.), piv=10., sq=1., skew=0., cur=0., scene=0., lamps=.7, body=(0., 0., 0.), head=(-3., -2., 0.), lid=.42, brow=0., jaw=0., look=(-1.4, .6), e=(-43., -29.), w=(-61., -37.), pen=-1.95, fist=0., nib=1, e2=(43., -27.), w2=(6., -58.), palm=0., pa=0., b1=(-.16, 2.), b2=(.16, -4.), scarf=0., hair=0., doll=(0., 0., 0.), roll=0., pages=(), mask=0., inside=0., front=0, stand=0., hop=(0., 0.), fin=0., t=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); t = p['t']; ox, oy = CX + p['x'], GROUND - p['y']; G = lambda *L: [(ox + q[0], min(GROUND + .6, oy + q[1])) + tuple(q[2:]) for q in L]; wv = lambda k, a=1.: a * math.sin(tau * (t + k))
    tx, ty, tr = p['th']; px, sq, sk = p['piv'], p['sq'], p['skew']; c, s = math.cos(tr), math.sin(tr)
    def T1(q): u, v = q[0] - px - sk * q[1] / 100, q[1] * sq; return (ox + px + tx + u * c - v * s, min(GROUND + .6, oy + ty + u * s + v * c)) + tuple(q[2:])
    T = lambda *L: [T1(q) for q in L]; dx, dy = X - (ox + px + tx), Y - (oy + ty); V = (-dx * s + dy * c) / sq; U = dx * c + dy * s + px + sk * V / 100; night = p['scene'] > .5
    def at(o, a, k=1.): z, y = math.cos(a), math.sin(a); return lambda *L: [(o[0] + k * (u * z - v * y), min(GROUND + .6, o[1] + k * (u * y + v * z))) + tuple(r) for u, v, *r in L]
    card = lambda L, r, R=2, lo=0., **k: f.form([q[:2] for q in L], r, R, lo, soft=False, **k)          # cut with scissors: no round corners
    # --- her boots: she is too long for the house, and they come out through the roof
    def boot(u, b, sd, lo):
        if b[1] < -24: return
        o = T1((u, -100))[:2]; Z = at(o, b[0] + tr); h = b[1]; up = 31 + h; P = lambda *L: Z(*[(q[0] * sd, *q[1:]) for q in L])
        f.limb(P((0, 6), (.6, -up * .5), (0, -up)), (6.4, 5.6, 4.2), CREAM, lo + .1, lambda q, d: 0, n=40); z = (X - o[0]) * math.sin(b[0] + tr) - (Y - o[1]) * math.cos(b[0] + tr); f.ink(tube(P((0, 6), (.6, -up * .5), (0, -up)), (6.4, 5.6, 4.2), 40)[0] & (z % 6 < 3), RED, .42 + lo)
        m = f.form(P((-5.2, -up - 3), (-5.2, -up - 7), (-7, -up - 11), (-10, -up - 14), (-10, -up - 17, 1), (-6, -up - 16.6), (1, -up - 14.6), (10, -up - 14), (18, -up - 15.4), (20.4, -up - 12), (15, -up - 7.4), (8, -up - 7), (5.6, -up - 5.6), (5.4, -up - 3)), BLACK, 5, lo + .10)
        f.stroke(P((-9.6, -up - 16.6), (-5, -up - 16.4), (1, -up - 14.8), (10, -up - 14.2), (18, -up - 15.4)), RED[2], 1.1); f.form(P((-10.6, -up - 13), (-4.6, -up - 13.6), (-6, -up - 20, 1), (-9.4, -up - 20, 1)), RED, 2, lo + .1); f.stroke(P((-5, -up - 3.6), (0, -up - 2.6), (5, -up - 3.6)), BLACK[4], .8); q = P((1, -up - 9))[0]; f.flat((np.abs(X - q[0]) < 1.9) & (np.abs(Y - q[1]) < 1.5), GILT[3]); f.flat((np.abs(X - q[0]) < .7) & (np.abs(Y - q[1]) < .7), BLACK[0])
        f.stroke(P((9, -up - 11.6), (15, -up - 12.6)), BLACK[4], .6)
    boot(65, p['b2'], 1, -.14); boot(50, p['b1'], 1, .02)
    st = p['stand']
    if st > 1:                                                      # when somebody has to die she gets up, with the house on her back
        for u, lo, z in ((38, -.10, 1), (-6, .04, 0)):
            a = T1((u, -4)); k_ = (a[0] * .5 + (ox + u - 4 - 6 * z) * .5 - 5, a[1] * .5 + oy * .5 - 2); e = (ox + u - 6 + 4 * z, oy - 5 - p['hop'][z]); L = [a[:2], k_, e]; f.limb(L, (7.4, 6., 4.4), CREAM, lo + .1, n=40); m = tube(L, (7.4, 6., 4.4), 40)[0]; f.ink(m & ((Y - a[1]) % 6 < 3), RED, .42 + lo)
            Z = at(e, 0.); f.form(Z((5.4, -4), (6, 1), (8.4, 5, 1), (4.4, 5, 1), (3, 2.6), (-4, 5), (-16, 5, 1), (-17, 2), (-9, -1), (-5, -4)), BLACK, 4, lo + .08); f.stroke(Z((-16, 5), (-5, 4.6), (2, 2.6)), RED[2], 1.); f.form(Z((5, 1), (9, .6), (8.6, 5, 1), (5, 5, 1)), RED, 2, lo + .1)
    # --- the set: painted cardboard
    op = (U > -36) & (U < 56) & (V > -100) & (V < -22); hor = np.clip((V + 100) / 74, 0, 1); an = np.arctan2(V + 71, U - 30)
    if not night:
        f.part(op, SKY, .12 + .62 * hor + .13 * (np.sin(an * 14) > 0)); f.stroke(T((30, -100), (30, -78)), WOOD[1], .5); q = T1((30, -71)); f.orb(q[0], q[1], 7.4, 7.4, GILT, .14, line=GILT[1]); f.orb(q[0], q[1], 5., 5., GILT, .2, line=GILT[1]); [f.flat(np.hypot(X - q[0] - z, Y - q[1] + .8) < .8, GILT[0]) for z in (-2, 2)]; f.stroke([(q[0] - 2, q[1] + 1.6), (q[0], q[1] + 2.6), (q[0] + 2, q[1] + 1.6)], GILT[0], .5)
        card(T((14, -30), (13, -56, 1), (17, -62, 1), (21, -56, 1), (21, -50, 1), (26, -50, 1), (26, -56, 1), (31, -62, 1), (36, -56, 1), (36, -48, 1), (42, -48, 1), (41, -65, 1), (45, -74, 1), (49, -65, 1), (50, -30, 1)), SKY, 2, -.26, line=SKY[0]); [f.flat((np.abs(X - q[0]) < 1.1) & (np.abs(Y - q[1]) < 1.6), GILT[3]) for q in T((17, -52), (31, -53), (45, -61), (45, -53))]
        f.form(T((-36, -24), (-30, -40), (-18, -46), (-6, -38), (6, -36), (18, -43), (32, -38), (44, -44), (56, -40), (56, -24, 1)), CREAM, 4, .12, cut=op)
    else:
        f.part(op, RED, .10 + .66 * hor + .12 * (np.sin(an * 14) > 0)); f.stroke(T((34, -100), (34, -88)), WOOD[0], .5); q = T1((34, -78)); f.orb(q[0], q[1], 11., 11., CREAM, .10, line=RED[0]); [f.stroke([(q[0] + z - 2.4, q[1] - 2 + .5 * abs(z)), (q[0] + z, q[1] - 3), (q[0] + z + 2.4, q[1] - 2 + .5 * abs(z))], CREAM[0], .7) for z in (-4, 4)]; f.stroke([(q[0] - 4, q[1] + 6), (q[0], q[1] + 3), (q[0] + 4, q[1] + 6)], CREAM[0], .8)
        card(T((10, -28), (10, -50, 1), (13, -58, 1), (17, -47, 1), (20, -52, 1), (23, -44, 1), (30, -47, 1), (33, -66, 1), (37, -57, 1), (40, -62, 1), (42, -46, 1), (48, -50, 1), (56, -42, 1), (56, -28, 1)), BLACK, 2, -.1); [f.flat((np.abs(X - q[0]) < 1.1) & (np.abs(Y - q[1]) < 1.6), GILT[3]) for q in T((14, -46), (36, -52), (36, -44))]
        for k, (u, h, w_) in enumerate(((-28, 20, 5), (-14, 26, 6), (2, 18, 5), (22, 21, 6), (44, 24, 6), (54, 16, 5))): f.form(T((u - w_, -24), (u - w_ * .8, -28 - h * .3), (u - 1 + wv(k * .3, 2), -28 - h, 1), (u + w_ * .3, -28 - h * .45), (u + w_ * .8, -30 - h * .6, 1), (u + w_, -24)), GILT if k % 2 else RED, 3, .08, cut=op)
    # --- the curtain, gathered at both sides
    def drape(sd):
        u = U + 36 if sd < 0 else 56 - U; q = np.clip((V + 100) / 76, 0, 1); tie = 16 - 8 * np.exp(-((q - .60) / .20) ** 2) + 3 * q ** 3; w = tie * (1 - p['cur']) + (46.6 + 1.2 * np.sin(q * 9 + sd)) * p['cur']; m = op & (u < w); z = np.clip(u / np.maximum(w, 1), 0, 1); n = 3 + 4 * p['cur']
        f.part(m, VELVET, .44 + .36 * np.sin(z * tau * n / 1.5 + 1.4 * q * (1 - p['cur']) + wv(.1, .3) * q) - .12 * z * (sd > 0) - .10 * q); e = m & (u > w - 2.2); f.flat(e, GILT[2]); f.flat(e & ((V % 3) < 1), GILT[4]); g = m & (V > -27); f.flat(g, GILT[2]); f.flat(g & ((U % 3) < 1), GILT[1])
        if p['cur'] < .4:
            uu = -36 if sd < 0 else 56; f.limb(T((uu, -58), (uu - sd * 5, -54.6), (uu - sd * 10.5, -56)), (1.8, 2., 1.6), GILT, .1, n=20); q = T1((uu - sd * 6, -53)); f.limb([q, (q[0] + 1.4 * wv(.3), q[1] + 7)], (1.4, 2.2), GILT, .04, n=12)
    def swag(): drape(1); drape(-1); valance()
    def valance():
      z = (U + 36) / 92 * 4; sc = np.abs(np.sin(z * math.pi)); vb = -90 + 9 * sc; m = op & (V < vb); f.part(m, VELVET, .62 - .30 * np.clip((V + 100) / 16, 0, 1) + .26 * np.sin((V + 100 - 8 * sc) * 1.25)); e = m & (V > vb - 2.4); f.flat(e, GILT[2]); f.flat(e & ((U % 3) < 1), GILT[4]); [f.limb(T((u, -98), (u + wv(.2, .5), -86)), (1.4, 2.4), GILT, .05, n=14) for u in (-13, 10, 33)]
    if not p['front']: swag()
    # --- the house itself: twisted columns of plaster and gold, frozen from the cornice down
    for sd, u0 in ((-1, -43), (1, 63)):
        cu = u0 + 1.5 * np.sin(V * .30); a = (U - cu) / 5.6; m = (np.abs(a) < 1) & (V > -92) & (V < -30); tw = (V * .30 + a * 1.9) % tau; f.part(m, CREAM, .60 - .34 * a - .24 * a * a + .16 * np.sin(tw)); g = m & (tw > 4.0) & (tw < 5.1); f.ink(g, GILT, .66 - .42 * a)
        for v0, v1, w_, r_ in ((-31, -26, 7.4, GILT), (-27, -20, 9., CREAM), (-95, -90, 7., GILT), (-100, -94, 9., CREAM)): f.slab(T((u0 - w_, v0), (u0 + w_, v0), (u0 + w_, v1), (u0 - w_, v1)), r_, .66, .5, .3)
        for k in (-1, 1): q = T1((u0 + k * 6, -95)); f.orb(q[0], q[1], 2.6, 2.6, GILT, .1); f.flat(np.hypot(X - q[0], Y - q[1]) < .8, GILT[0])
    f.slab(T((-56, -108), (76, -108), (73, -99), (-53, -99)), CREAM, .74, .5, .35); f.slab(T((-54, -103), (74, -103), (73, -99.6), (-53, -99.6)), VELVET, .4, .3); [f.flat((np.abs(U - u) < 1.3) & (np.abs(V + 101.4) < 1.2) & f.solid, GILT[3]) for u in range(-49, 73, 8)]; f.slab(T((-58, -111), (78, -111), (77, -107), (-57, -107)), GILT, .7, .4, .4)
    PT = lambda *L: T(*[(q[0], -110 + (q[1] + 110) * .72) + tuple(q[2:]) for q in L])
    for sd, a, b in ((-1, -54, -12), (1, 74, 32)):                  # the broken pediment: two scrolls that never met
        k = -sd; f.form(PT((a, -110), (a, -113), (a + k * 14, -116), (a + k * 27, -123), (b - k * 4, -132), (b + k * 2, -131), (b + k * 3, -126), (b - k * 2, -123), (b - k * 4, -118), (b - k * 2, -110)), CREAM, 5, .06 - .06 * (sd > 0)); f.limb(PT((a - k, -112.4), (a + k * 14, -117), (a + k * 27, -125), (b - k * 5, -134), (b + k * 2.6, -132.6), (b + k * 3, -126.6), (b - k * 2, -126), (b - k * 2.4, -129)), (1.9, 2., 2.1, 2.2, 2., 1.8, 1.6, 1.2), GILT, .08, n=70)
        for x, h in ((a + k * 4, 0), (a + k * 13, 2), (a + k * 24, 7)): f.limb(PT((x - k * 4, -115.6 - h), (x + k * 4, -117.6 - h * 1.3)), (1.6, 2.2), CREAM, .34, n=14)
    for u, h in ((-54, 9), (-49, 14), (-45, 7), (-30, 6), (-24, 9), (0, 5), (24, 7), (47, 9), (52, 5), (65, 8), (70, 15), (75, 8)): f.form(T((u - 1.9, -108), (u + 1.9, -108), (u + .4, -107 + h, 1)), SKY, 2, .30, line=SKY[0])
    # the two masks that preside over the house: they always agree with the audience
    for u, v, r, sad in ((18, -120, .22, 1), (5, -119.6, -.16, 0)):
        Z = at(T1((u, v))[:2], r + tr + .05 * wv(.2)); f.form(Z((-9, -9), (0, -11), (9, -9), (9, 2), (4, 10), (0, 11.6), (-4, 10), (-9, 2)), GILT if sad else CREAM, 5, .04 if sad else .12); d = GILT[0] if sad else CREAM[0]; bad = sad or p['mask'] < 0
        for z in (-4.2, 4.2): f.stroke(Z((z - 2.4, -2.4 if bad == (z > 0) or not bad else -.6), (z, -3.6 if not bad else -2.6), (z + 2.4, -2.4 if bad == (z < 0) or not bad else -.6)), d, .95)
        f.form(Z((-5, 3), (0, 5), (5, 3), (2.6, 7.4), (0, 8.4), (-2.6, 7.4)) if not bad else Z((-5, 8), (-3, 4), (0, 2.6), (3, 4), (5, 8), (0, 5.4)), [d] * 4, 2); f.stroke(Z((0, -2), (-.6, 1)), d, .5)
    # --- the boards, the apron and its footlights
    f.slab(T((-52, -26), (72, -26), (78, -19), (-60, -19)), WOOD, .74, .3, -.2); [f.stroke(T((u, -26), (u * 1.09 - 1, -19.6)), WOOD[1], .5) for u in range(-44, 72, 13)]
    m = (np.abs(U - 9) < 69 - .10 * (V + 19)) & (V > -19.4) & (V < .8); f.part(m, WOOD, .42 - .10 * (U / 70) + .10 * (noise(U * .10, V * .8, 3) - .5)); f.slab(T((-61, -20.6), (79, -20.6), (79, -16.6), (-61, -16.6)), GILT, .72, .4, .5); f.slab(T((-60, -3.4), (78, -3.4), (78, .8), (-60, .8)), GILT, .5, .4, .5)
    for u0 in (-42, -14, 32, 60): f.slab(T((u0 - 11, -14.6), (u0 + 11, -14.6), (u0 + 11, -5), (u0 - 11, -5)), VELVET, .52, .3); f.stroke(T((u0 - 11, -14.6), (u0 + 11, -14.6), (u0 + 11, -5), (u0 - 11, -5), (u0 - 11, -14.6)), GILT[2], .6, n=90); [f.flat((np.abs(U - u0 - k * 6.4) + np.abs(V + 9.8) < 2.6 - .9 * abs(k)) & f.solid, GILT[3 - abs(k)]) for k in (-1, 0, 1)]
    f.form(T((1, -3), (1, -14), (9, -19.6), (17, -14), (17, -3)), GILT, 4, .02); f.flat(ring(T((3.4, -4), (3.4, -12), (9, -15.6), (14.6, -12), (14.6, -4))) & f.solid, BLACK[0]); [f.glow(np.where(np.hypot((X - q[0]) / 1.5, (Y - q[1]) / 1.) < 1, .8, 0), LIME) for q in T((6.8, -8.6), (11, -8.6))]          # the prompter: he knows, and he is not allowed to say
    # her doll of you: she has it already in its place
    du, dv, dr = p['doll']; Z = at(T1((66 + du, -24 + dv))[:2], dr + tr); f.stroke(Z((0, 2), (0, -14)), WOOD[3], .8); f.form(Z((-6, -9), (-5, -20), (-2, -24), (2, -24), (6, -18), (8, -8), (0, -7)), RED, 3, .10); f.orb(*Z((-1, -28))[0], 4.2, 4.4, SKIN, .14); f.form(Z((-5, -28), (-4, -33), (1, -34), (4.6, -30), (5, -23), (2, -26), (0, -30.6)), WOOD, 2, .1); f.limb(Z((-4, -18), (-9, -20), (-15, -26)), (1.2, 1., .5), CREAM, .2, n=18); [f.stroke(Z(a, b), BLACK[0], .75) for a, b in (((-4, -20), (4, -11)), ((4, -20), (-4, -11)))]
    # --- the manuscript, that runs off the boards and does not finish on the floor either
    r_ = p['roll']; f.form(T((-34, -24), (-56, -24.6), (-62, -21), (-65 + wv(.1, .7), -12), (-64 + wv(.3, .7), -4), (-70, -.6), (-82 - r_, -.4), (-81 - r_, -3.6), (-73, -4.4), (-72 + wv(.3, .7), -12), (-71 + wv(.1, .6), -22), (-66, -28), (-56, -30), (-38, -29)), PAPER, 3, .22); f.orb(*T1((-83 - r_, -3.6))[:2], 4., 4., PAPER, .06); f.stroke(T((-85 - r_, -4), (-83 - r_, -5.6), (-81.4 - r_, -3.6), (-83, -2.6)), PAPER[0], .5)
    for k in range(4): f.stroke(T((-69 + .4 * k, -22 + k * 4.6), (-66 + .3 * k, -21.4 + k * 4.6)), BLOT[1], .55); f.stroke(T((-60 + k * 6, -28.4), (-57.4 + k * 6, -26)), BLOT[1], .55)
    # --- she
    bx, by, br = p['body']; B_ = about((8, -26), br, (bx, by)); A = lambda *L: T(*[B_(q) for q in L]); hx_, hy_, hr = p['head']; H_ = about((-4, -58), hr, (hx_, hy_)); K = lambda *L: A(*[H_(q) for q in L]); lampy = np.clip((Y - oy + 46) / 26, 0, 1)
    def torso():
        m = f.form(A((-30, -30), (-31, -44), (-25, -54), (-13, -60), (2, -63), (18, -62), (32, -58), (42, -49), (45, -36), (43, -25), (10, -22), (-27, -24)), PLUM, 12, .02)
        for L in (((-20, -54), (-21, -40), (-17, -26)), ((-10, -58), (-9, -42), (-7, -25)), ((4, -58), (5, -42), (4, -25)), ((18, -58), (19, -42), (16, -25)), ((30, -55), (32, -42), (29, -26))): f.stroke(A(*L), PLUM[1], .9, m); f.stroke(A(*[(x + 1.8, y) for x, y in L]), PLUM[3], .55, m)
    def sleeve(L, w, lo):
        m, q, d = f.limb(L, w, PLUM, lo, lambda q, d: .10 * np.sin(q * 66), n=60); return m
    def plume():                                                    # an ostrich feather longer than her arm
        o = T(p['w'])[0]; fi = p['fist']; Z = at((o[0] - 5 + 1 * fi, o[1] + 2), p['pen'] + tr); tip = 13; bend_ = 5 * math.sin(p['hair'] * .5) + 1.5 * wv(.2)
        f.limb(Z((-tip, 0), (0, 0), (18, 0), (40, 1 + bend_ * .4), (66, 5 + bend_)), (.5, 1.2, 1.2, 1., .5), GILT, .16, n=50); f.form(Z((-tip - 4, 0, 1), (-tip + 4, -1.9), (-tip + 5, 1.9)), GILT, 2, -.05)
        m = f.form(Z((10, .6), (16, -5), (22, -5.4), (28, -9.4), (36, -8), (44, -11 + bend_ * .4), (52, -7 + bend_ * .6), (62, -8 + bend_), (72, 2 + bend_ * 1.2), (75, 12 + bend_ * 1.4, 1), (66, 13 + bend_), (56, 12 + bend_ * .8), (52, 14 + bend_ * .7, 1), (42, 9 + bend_ * .4), (34, 10, 1), (24, 6)), CREAM, 5, .14)
        for k in range(9): u = 15 + k * 6.4; b = bend_ * (u / 66) ** 2; y0 = u / 66 * 4; f.stroke(Z((u, y0 + b), (u + 5, y0 - 4 + b), (u + 8, y0 - 8 + b)), CREAM[1 + k % 2], .5, m); f.stroke(Z((u, y0 + b), (u + 5, y0 + 4 + b), (u + 6, y0 + 9 + b)), CREAM[1], .5, m)
        q = Z((68, 5 + bend_))[0]; d = np.hypot(X - q[0], Y - q[1]); f.flat(m & (d < 12) & (d > 9.4), VELVET[3]); f.flat(m & (d <= 9.4), VELVET[2]); f.flat(m & (d < 5), BLOT[1]); f.stroke(Z((0, 0), (18, 0), (40, 1 + bend_ * .4), (64, 5 + bend_)), GILT[3], .6, m); f.nib = Z((-tip - 4, 0))[0]
    def near():
        S = A((-20, -47))[0]; e, w = T(p['e'])[0], T(p['w'])[0]; md = ((S[0] + e[0]) / 2 - 1.6, (S[1] + e[1]) / 2 - .6); d2 = math.atan2(w[1] - e[1], w[0] - e[0]); sleeve([S, md, e, ((e[0] * .45 + w[0] * .55), (e[1] * .45 + w[1] * .55) + .4), w], (8.6, 8., 6.8, 5.4, 3.8), .06)
        Z = at(w, d2); f.form(Z((-4, -5), (1, -5.6), (2, 0), (1, 5.6), (-4, 5)), CREAM, 2, .12); f.flat(np.hypot(X - Z((-1, 3.4))[0][0], Y - Z((-1, 3.4))[0][1]) < .9, RED[2]); a = p['pen'] + tr; q = (w[0] - 5 + p['fist'], w[1] + 2)
        f.form(Z((0, -3.6), (5, -5), (9, -3), (9, 2.6), (4, 4.4), (0, 3.6)), SKIN, 3, .08); r = lambda u, v: (q[0] + u * math.cos(a) - v * math.sin(a), q[1] + u * math.sin(a) + v * math.cos(a)); z = Z((7, 0))[0]
        if p['fist'] < .5:
            for k, (u, v) in enumerate(((7, 1), (3.4, 1.4), (-.6, 1.6))): f.limb([z, ((z[0] + r(u, v)[0]) / 2 - 3.4, (z[1] + r(u, v)[1]) / 2 - 2.6 + 1.6 * k), r(u, v)], (1.9, 1.7, 1.), SKIN, .12 - .03 * k, n=18, line=SKIN[1])
            f.limb([Z((3, -3))[0], r(9, -2.4), r(3, -1.4)], (1.9, 1.6, 1.), SKIN, .14, n=16, line=SKIN[1]); f.flat(np.hypot(X - r(-.6, 1.6)[0], Y - r(-.6, 1.6)[1]) < 1.3, BLOT[1])
        else:
            for k in range(4): f.limb([r(-4 + k * 3, -3.6), r(-4.4 + k * 3, .4), r(-3.6 + k * 3, 3.4)], (1.6, 1.8, 1.3), SKIN, .14 - .03 * k, n=14, line=SKIN[1])
            f.limb([r(6, -2.6), r(1, -3.4), r(-4, -1.6)], (1.8, 1.7, 1.2), SKIN, .16, n=14, line=SKIN[1])
    def far():
        S = A((33, -50))[0]; e, w = T(p['e2'])[0], (K(p['w2'])[0] if p['palm'] in (0, 2) else T(p['w2'])[0]); md = ((S[0] + e[0]) / 2 + 3.4, (S[1] + e[1]) / 2 - 1); sleeve([S, md, e, ((e[0] + w[0]) / 2, (e[1] + w[1]) / 2 + 1.4), w], (9., 8.2, 6.8, 5.4, 3.8), -.02); a = math.atan2(w[1] - e[1], w[0] - e[0]); return w, a
    def hand2(w, a):
        Z = at(w, a + p['pa']); f.form(Z((-4, -5), (1, -5.6), (2, 0), (1, 5.6), (-4, 5)), CREAM, 2, .1)
        if p['palm'] < .5:
            f.form(Z((0, -4), (6, -5.4), (12, -4), (13, 1), (9, 5), (0, 4)), SKIN, 4, .04); [f.stroke(Z((8 + k * .4, -4 + 2.5 * k), (12.6, -3 + 2.3 * k)), SKIN[1], .55) for k in range(1, 4)]
        else:
            f.form(Z((0, -4), (7, -5.4), (10, -2), (10, 3), (5, 5), (0, 4)), SKIN, 3, .08)
            for k, (b, n) in enumerate(((-.62, 11), (-.22, 13), (.14, 13), (.5, 11))): f.limb(Z((8, -3.4 + 2.3 * k), (8 + n * .55 * math.cos(b), -3 + 2.3 * k + n * .5 * math.sin(b)), (8 + n * math.cos(b * 1.1), -3 + 2.3 * k + n * math.sin(b * 1.1) + 1.2)), (1.8, 1.6, .8), SKIN, .12 - .02 * k, n=18, line=SKIN[1])
            f.limb(Z((3, 3), (7, 9), (12, 11)), (1.9, 1.6, .9), SKIN, .08, n=16, line=SKIN[1])
    def head():
        h = p['hair']; sc = p['scarf']
        for u, v, a, r_, n in ((10, -90, -.60, RED, 25), (14, -84, -.28, VELVET, 27), (6, -95, -.95, CREAM, 23)):          # spare pens, always at hand
            Z = at(K((u, v))[0], a + hr + br + .03 * h); f.stroke(Z((-4, 0), (n, 0)), GILT[3], .8, np.ones((H, W), bool)); m = f.form(Z((4, 0), (8, -3.6), (n - 6, -4), (n + 2, -.6, 1), (n - 5, 3.6), (8, 3)), r_, 3, .12); f.stroke(Z((4, 0), (n - 1, -.4)), r_[1], .6, m)
        f.form(K((-13, -103), (0, -102), (10, -95), (15 + h * .3, -82), (18 + h, -66), (19 + h * 1.4, -56, 1), (10 + h, -55), (0, -58), (-8, -66)), BLACK, 9, -.22)
        # collar and scarf
        f.form(K((-15, -60), (-3, -65), (9, -62), (13, -54), (9, -47), (-4, -45), (-16, -50)), PLUM, 5, .10); [f.stroke(K((-14 + .5 * k, -57 + 3 * k), (-2, -59 + 3 * k), (11, -57.4 + 3 * k)), PLUM[1], .6) for k in range(4)]
        fc = f.form(K((-33, -88), (-34.6, -78), (-33, -68), (-29, -60), (-23, -54.6), (-16, -56), (-8, -63), (-2, -74), (0, -88), (-10, -97), (-26, -97)), SKIN, 9, .10)
        j = p['jaw']
        if j > .15: f.form(K((-31, -64), (-29, -56 + 3 * j), (-23, -52 + 5 * j), (-15, -55 + 3 * j), (-12, -62)), SKIN, 5, .02)
        f.stroke(K((-9, -66), (-14, -60), (-20, -57)), SKIN[1], .7, fc); f.ink(ball(*K((-11, -69))[0], 3.6, 2.6)[0] & fc, RED, .80)
        # nose: she looks at you along it
        f.form(K((-31, -82), (-36, -76), (-42.6, -69.6), (-41, -66.6), (-34, -67), (-28, -70), (-27, -78)), SKIN, 4, .14); f.stroke(K((-40, -66.8), (-34, -67.4), (-30, -69.4)), SKIN[1], .7)
        # mouth
        if j > .15: f.flat(ring(K((-32, -63.4), (-25, -64), (-19, -62), (-22, -57 + 4 * j), (-28, -56.6 + 4 * j))), RED[0]); f.stroke(K((-32.4, -63.6), (-28, -64.6), (-24, -64), (-18.6, -62)), RED[2], 1.1); f.stroke(K((-30.6, -58 + 4 * j), (-25, -55.8 + 4 * j), (-20, -58.6 + 4 * j)), RED[2], 1.2); f.stroke(K((-30, -62), (-23, -62)), CREAM[4], .8)
        else: f.form(K((-33, -62.6), (-29, -64.8), (-26.6, -63.8), (-24, -64.4), (-18, -61, 1), (-25, -59.4), (-30, -59.8)), RED, 2, .12); f.stroke(K((-32.4, -62), (-26, -62), (-18.4, -61.2)), RED[0], .55)
        f.flat(np.hypot(X - K((-15, -64.6))[0][0], Y - K((-15, -64.6))[0][1]) < .9, BLACK[0])
        # fringe, cut with a ruler, and the lock that points at whoever is next
        f.form(K((-36, -82, 1), (-35.6, -92), (-28, -101), (-14, -104.6), (0, -102), (9, -94), (13 + h * .3, -80), (14 + h * .8, -66), (8 + h, -58), (-4 + h * .8, -57), (-14 + h * .6, -62.6, 1), (-7, -69), (-4.4, -77), (-5, -85, 1), (-20, -84.4)), BLACK, 8, -.13); m = ring(K((-36, -82, 1), (-35.6, -92), (-28, -101), (-14, -104.6), (0, -102), (9, -94), (13 + h * .3, -80), (14 + h * .8, -66), (8 + h, -58), (-4 + h * .8, -57), (-14 + h * .6, -62.6, 1), (-7, -69), (-4.4, -77), (-5, -85, 1), (-20, -84.4)))
        f.form(K((-15, -104), (-9, -104), (-13, -94), (-16, -85, 1), (-21, -85, 1), (-19, -95)), CREAM, 3, .12, cut=m, line=BLACK[1])
        for L in (((-24, -99), (-30, -92), (-31.6, -85)), ((-5, -100), (-8, -93), (-8.6, -87)), ((3, -97), (4, -82), (0 + h * .5, -62)), ((8, -91), (10, -78), (7 + h * .7, -62))): f.stroke(K(*L), BLACK[1], .8, m)
        f.stroke(K((-33, -90), (-22, -92.4), (-8, -92), (4, -88), (9, -82)), BLACK[4], 1., m); f.stroke(K((-30, -92.6), (-20, -94.8), (-10, -94.6)), BLACK[4], .5, m)
        # the spectacles: cat's eyes, and the footlights in them
        for u, v, rx, ry, sd in ((-28.4, -76.4, 4.8, 4.9, -1), (-14.6, -76.4, 6.2, 5.4, 1)):
            q = K((u, v))[0]; R = K((u - rx - 1, v - 1.6), (u - rx * .5, v - ry - .4), (u + rx * .5, v - ry - .4), (u + rx + 1, v - 1.6), (u + rx * .7, v + ry * .8), (u, v + ry + .6), (u - rx * .7, v + ry * .8)); w_ = K((u + sd * rx * .2, v - ry - .6), (u + sd * (rx + 1), v - ry * .5 - 1.4), (u + sd * (rx + 4.4), v - ry - 2.8, 1), (u + sd * rx * .7, v - ry - 1.4)); f.form(w_, RED, 2, .16); g = ring(R); f.part(g, RED, .74); z = np.hypot((X - q[0]) / (rx - .4), (Y - q[1]) / (ry - .6)) < 1; f.flat(z, SKIN[0]); f.glow(np.where(z, (.98 - .10 * np.hypot(X - q[0] - 1, Y - q[1] + 1)) * (.7 + .3 * p['lamps']), 0), LIME); lk = p['look']; e = z & (np.hypot(X - q[0] - lk[0], Y - q[1] - lk[1]) < 1.9); f.flat(e, BLACK[0])
            ld = z & ((X - q[0]) * -math.sin(hr + br) + (Y - q[1]) * math.cos(hr + br) + sd * .28 * p['brow'] * (X - q[0]) < -ry + 2 * ry * p['lid']); f.flat(ld, SKIN[2]); f.flat(z & ~ld & grow(ld), BLACK[0])
        f.stroke(K((-23.4, -77.4), (-21.2, -78.4), (-20, -77.4)), RED[2], .9); f.stroke(K((-7.6, -78), (-5, -78.6)), RED[1], .9)
    def scarf():
        sc = p['scarf']; f.form(K((-17, -53), (-4, -57), (12, -54), (16, -47), (8, -42), (-6, -41), (-18, -45)), RED, 4, .06); f.stroke(K((-15, -48), (-3, -51), (13, -48.6)), RED[1], .8); f.stroke(K((-12, -51.6), (-3, -54), (9, -52.4)), RED[3], .6)
    def tail():
        sc = p['scarf']; L = [K((-3, -47))[0], *A((-6 - sc, -38), (-11 - 3 * sc, -25 - 2 * sc)), (A((-12 - 6 * sc, -9 - 5 * sc))[0])]; m, q, d = f.limb(L, (3.6, 4.4, 4.4, 4.8), RED, .06, lambda q, d: .10 * np.sin(q * 30) - .34 * ((q > .70) & (q < .75)) - .34 * ((q > .82) & (q < .87)), n=50); e = L[-1]; [f.stroke([(e[0] + k * 1.9, e[1] + 3), (e[0] + k * 2.2 - sc, e[1] + 8)], RED[2 - k % 2], .7, np.ones((H, W), bool)) for k in range(-2, 3)]
    if p['inside'] < .5:
        torso(); scarf(); w, a = far(); tail()
        if p['palm'] == 1: hand2(w, a)
        if p['fist'] > .5: plume()
        head()
        if p['palm'] != 1: hand2(w, a)
        if p['fist'] <= .5: plume()
        near()
    if p['front']: swag()
    # footlights: shells of gold in front of everything, and what they throw up
    L_ = p['lamps']; hot = np.zeros((H, W))
    for u in (-46, -24, -2, 20, 42, 64):
        q = T1((u, -19.6)); Z = at(q[:2], tr); f.form(Z((-5, 1.4), (-4.6, -3), (0, -5.6), (4.6, -3), (5, 1.4)), GILT, 3, .06); [f.stroke(Z((k * .7, 1), (k * 1.5, -3.4)), GILT[1], .45) for k in (-2, 0, 2)]
        z = Z((0, -5.6))[0]; hot = np.maximum(hot, np.clip(L_ * (1.3 - np.hypot((X - z[0]) / (3.2 + 2.4 * L_), np.where(Y > z[1], (Y - z[1]) / 2., (Y - z[1]) / (2.4 + 4.6 * L_)))), 0, 1))
    f.glow(hot, LIME)
    for x, y, a, z in p['pages']:
        q = (CX + x, min(GROUND - 1, GROUND + y)); Z = at(q, a); cz = abs(math.cos(z)) * .8 + .2; m = card(Z((-6, -7.6 * cz, 1), (5, -8 * cz, 1), (6, 7.6 * cz, 1), (-5, 8 * cz, 1)), PAPER, 2, .2); [f.stroke(Z((-3.4, k * 3.2 * cz), (3.2, k * 3.2 * cz)), BLOT[1], .45, m) for k in (-1, 0, 1)]
    if p['fin'] > .05:                                              # she had it written from the first page
        z = p['fin']; q = G((8, -30 * z))[0]; f.limb([(q[0], q[1] + 6), (q[0], GROUND - 1)], (1.4, 1.4), WOOD, .1, n=10); f.slab([(q[0] - 17, q[1] - 11), (q[0] + 17, q[1] - 13), (q[0] + 17, q[1] + 6), (q[0] - 17, q[1] + 8)], PAPER, .8, .2)
        for k, L in enumerate((('111', '100', '110', '100', '100'), ('111', '010', '010', '010', '111'), ('1001', '1101', '1011', '1001', '1001'))):
            for a, row in enumerate(L):
                for b, on in enumerate(row):
                    if on == '1': x, y = q[0] - 12 + k * 8 + b * 2, q[1] - 7.6 - k * .5 + a * 2.2; f.flat((X - x >= 0) & (X - x < 2) & (Y - y >= 0) & (Y - y < 2.2), RED[1])
    f.p = p; f.T = T; f.K = K; return f
def write(i): return math.sin(i * 2.1) * (3 <= i <= 12)          # the pen only rests to look at you
def idle(i):
    t, b, l, l2, l3 = sway(i); w = write(i); up = {13: .5, 14: 1., 15: 1., 16: 1., 17: 1., 18: .5}.get(i, 0.)
    return figure(t=t, body=(0, -.9 * b, 0.), head=(-3 - .6 * l2, -2 - .9 * b - .8 * up, .03 * l3 + .05 * up), w=(-61 + 1.6 * w - 1.5 * up + (i in range(3, 13)) * (i - 8) * .5, -37 + .7 * abs(w) - 4 * up), pen=-1.95 + .06 * w + .20 * up, look=(-1.4 - .8 * up, .6 - 1.2 * up), lid={20: .7, 21: 1.1, 22: .7}.get(i, .42 - .16 * up), brow=.5 * up, b1=(-.16 + .26 * l, 2 - 2 * l), b2=(.16 - .24 * l2, -4 + 2 * l2), scarf=.25 * l3, hair=.5 * l3, doll=(0, 0, .05 * l2), lamps=.7 + .07 * math.sin(tau * 3 * t))
TIGHT = dict(fist=1., nib=0)
AT = steps(BASE, None, dict(body=(3, -2, .03), head=(0, -5, .10), lid=.2, brow=.7, e=(-38, -34), w=(-54, -52), pen=-1.7, b1=(0, 3), b2=(.05, -1), look=(-2, -.4)), dict(TIGHT, th=(2, 0, .03), skew=2, body=(10, -1, .10), head=(3, -2, .10), lid=.35, brow=1.3, e=(-16, -31), w=(-32, -34), pen=-.50, palm=1, e2=(56, -44), w2=(66, -66), pa=-.4, b1=(-.1, 6), b2=(.1, 4), scarf=-.6, hair=-1.), dict(th=(5, 0, .05), skew=4, body=(15, 1, .15), head=(4, 0, .10), lid=.5, brow=1.6, e=(-8, -29), w=(-23, -31), pen=-.42, w2=(70, -72), b1=(.1, 8), b2=(-.1, 6), scarf=-1., hair=-1.6),
    dict(th=(-7, 0, -.05), skew=-5, body=(-20, -3, -.12), head=(-6, -1, -.10), lid=.05, brow=1.4, jaw=.5, e=(-64, -50), w=(-92, -46), pen=-.12, e2=(52, -40), w2=(68, -58), pa=.2, b1=(.5, 4), b2=(.7, 0), scarf=1.4, hair=2.2), dict(th=(-11, 0, -.07), skew=-7, body=(-30, 0, -.18), head=(-9, 0, -.10), jaw=.9, e=(-76, -45), w=(-106, -37), pen=.06, w2=(72, -52), b1=(.7, 2), b2=(.9, -2), scarf=1.8, hair=2.6, lamps=1.1), dict(th=(-10, 0, -.06), skew=-5, body=(-28, 1, -.17), jaw=.6, w=(-104, -35), scarf=.8, hair=1.2, lamps=.9, b1=(.5, 2), b2=(.6, -3)),
    dict(th=(-5, 0, -.02), skew=-1, body=(-15, 0, -.08), head=(-5, -2, -.02), jaw=.15, lid=.3, brow=.6, e=(-58, -38), w=(-82, -44), pen=-.7, e2=(48, -32), w2=(54, -54), b1=(.1, 2), b2=(.3, -3), scarf=-.4, hair=-.6), dict(th=(-1, 0, 0.), skew=1, body=(-5, 0, -.02), head=(-3, -2, .02), jaw=0., lid=.4, brow=.2, e=(-47, -31), w=(-68, -44), pen=-1.5, fist=0., nib=1, palm=0, pa=0., e2=(44, -28), w2=(8, -56), scarf=-.3, hair=-.3, lamps=.75), dict(th=(0, 0, 0), skew=0, body=(-1, 0, 0), e=(-44, -29), w=(-63, -39), pen=-1.9, w2=(6, -58), scarf=0., hair=0., b1=(-.1, 2), b2=(.2, -4)))
SPILL = (BLOT[1], BLOT[2], BLOT[3], CREAM[3], CREAM[4])
def leaves(i, n, x, y, vx, vy, g=5.2, w=17): return tuple((x + vx * (1 + .5 * math.sin(k * 2.3)) * i + w * math.sin(k * 4.1 + 1), min(-2., y + (vy - 5 * (k % 3)) * i + g * i * i / 2 + 7 * math.cos(k * 1.9)), .5 * math.sin(k + i * .9) if y + (vy - 5 * (k % 3)) * i + g * i * i / 2 < -3 else 0., k + i * 1.1) for k in range(n))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**{**AT[i], 't': i / 10, 'pages': leaves(i - 5, 5, -120, -50, 6, -15) if 5 <= i <= 8 else ()})
    if i == 4: [f.glow(tube([(CX - 20 + 14 * k, GROUND - 62 + 12 * k), (CX - 60 + 9 * k, GROUND - 60 + 9 * k), (CX - 100 + 5 * k, GROUND - 52 + 5 * k)], (.3, 1.6, 2.), 30)[0] * (.9 - .2 * k) * (~f.solid), LIME) for k in range(3)]
    if i in (5, 6):
        x, y = f.nib; k = i - 5; f.glow(blast(x - 6, y, 19 + 6 * k, 1.1 - .45 * k, 5, .9) * (~f.solid), SPILL)
        for j in range(11): a = j * .57 + .3; d = (18 + 9 * (j % 3)) * (1 + .5 * k); f.orb(x - 6 + math.cos(a) * d, min(GROUND - 1.4, y + math.sin(a) * d * .8 + 5 * k), 1.4 + 1.3 * (j % 3 == 0), 1.6 + 1.1 * (j % 3 == 0), BLOT, .1)
    return f
IN = dict(fist=1., e=(-14., -27.), w=(-24., -34.), pen=-.42, e2=(44., -30.), w2=(6., -58.))
CT = steps(BASE, None, dict(head=(-2, -6, .08), lid=.1, look=(-2, -.6), brow=-.6, w=(-54, -48), pen=-1.6, b1=(0, 0), b2=(0, -6), lamps=.6), dict(IN, body=(11, 1, .02), head=(-1, -1, .04), lid=.3, brow=.6, b1=(0, -9), b2=(0, -14), lamps=.4, cur=.25, scarf=-.5, front=1), dict(body=(14, 2, .02), cur=.78, b1=(0, -25), b2=(0, -25), lamps=.25), dict(cur=1., inside=1, lamps=.15, mask=-1), dict(cur=1., lamps=1.2, scene=1., skew=2.),
    dict(cur=.45, inside=0, front=0, scene=1., mask=-1, body=(4, -4, 0.), head=(0, -5, .16), lid=0., brow=-.8, jaw=.7, look=(-1.6, -1.), fist=1., e=(-46, -48), w=(-62, -72), pen=-1.2, palm=1, e2=(62, -52), w2=(76, -74), pa=.1, lamps=1.3, skew=0., scarf=.6), dict(cur=0., body=(2, -5, 0.), head=(-2, -6, .20), jaw=1.1, w=(-68, -80), e=(-50, -52), pen=-1.0, w2=(80, -82), lamps=1.4, scarf=.3), dict(head=(-3, -5, .14), jaw=.8, w=(-66, -78), pen=-1.1, w2=(79, -80), lamps=1.25, scarf=.5), dict({**BASE, **IN}, scene=1., mask=-1, body=(12, 1, .02), head=(-1, -1, .04), cur=.75, front=1, lamps=.4, b1=(0, -25), b2=(0, -25)), dict(BASE, cur=.35, body=(3, 0, 0), head=(-2, -2, .03), lid=.3, w=(-56, -43), pen=-1.75, b1=(-.1, -5), b2=(.1, -10), lamps=.6), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**{**CT[i], 't': i / 12, 'pages': leaves(i - 6, 6, 4, -120, 0, -9, 3.) if i in (7, 8) else ()})
    if 5 <= i <= 8:                                                 # the follow spots come down from nowhere
        for u, a in ((-34, .30), (56, -.30)): y = np.maximum(Y - GROUND + 176, 0); z = np.abs(X - CX - u + y * a) / (5 + y * .15); f.glow(np.where((z < 1) & (Y < GROUND - 1) & (y > 4 * (z * 3 + 1)), .13, 0) * (~f.solid), LIME[1:] + LIME[4:])
    return f
UPON = dict(stand=2., b1=(0., -30.), b2=(0., -30.), scene=1., mask=-1)
HV = steps(BASE, None, dict(head=(-3, -4, .06), lid=.15, look=(-1.6, 1.2), brow=.6, w=(-58, -34), pen=-1.7, lamps=.5, b1=(0, 1), b2=(0, -3)), dict(head=(-4, -2, -.04), w=(-72, -33), pen=-2.2, lid=.4, brow=1.2, jaw=.2, lamps=.35), dict(head=(-1, -7, .14), lid=.0, look=(-2.2, 0), brow=1.6, jaw=.35, fist=1., e=(-56, -34), w=(-64, -54), pen=-1.62, palm=1, e2=(60, -40), w2=(64, -60), pa=-.3, b1=(0, -12), b2=(0, -17), scene=1., mask=-1, lamps=.9),
    dict(UPON, th=(0, -8, .02), hop=(0, 0), sq=.95, body=(0, 2, 0), head=(-1, 0, .06), lid=.2, lamps=1.), dict(th=(3, -24, .06), sq=1., head=(-2, -6, .10), jaw=.5, skew=2, scarf=.3), dict(th=(8, -34, .13), sq=1.03, head=(-1, -7, .14), jaw=.9, lid=0., skew=5, scarf=-.6, hair=-1., lamps=1.2), dict(th=(4, -16, .08), sq=.93, head=(-1, 1, .02), jaw=.2, lid=.35, brow=1.9, skew=3, scarf=.8, hair=1.),
    dict(x=-26, th=(-4, -52, -.16), sq=1.06, hop=(16, 24), head=(-6, -4, -.08), jaw=1.1, lid=0., skew=-6, scarf=-1.6, hair=-2.4, lamps=1.3), dict(x=-60, th=(-2, -40, -.20), hop=(22, 24), sq=1.04, skew=-8, scarf=-2.4, hair=-3.), dict(x=-74, stand=0., th=(0, 0, 0), sq=.80, hop=(0, 0), skew=0, body=(0, 3, 0), head=(-3, 4, -.06), jaw=1.2, lid=0., scarf=1.8, hair=2., lamps=1.5), dict(sq=.88, head=(-3, 1, -.02), jaw=.9, scarf=.4, hair=.4, lamps=1.2), dict(sq=1.02, head=(-3, -3, .06), jaw=.4, lid=.3, brow=.8, scarf=-.2, hair=0., lamps=.9),
    dict(x=-46, stand=2., th=(0, -20, .06), sq=1.02, hop=(6, 12), head=(-3, -3, .06), jaw=.15, scarf=.8, hair=.8, lamps=.8, skew=2), dict(BASE, x=-12, sq=.93, body=(0, 1, 0), head=(-3, 0, .03), lid=.5, b1=(0, -16), b2=(0, -20), w=(-60, -42), pen=-1.8, scarf=-.6, e2=(47, -30), w2=(14, -54), cur=.1), dict(BASE, x=-2, b1=(-.1, -2), b2=(.1, -7), lid=.5, w=(-61, -39), scarf=.2))
def heavy(i):
    if i == 0: return idle(0)
    f = figure(**{**HV[i], 't': i / 16, 'pages': leaves(i - 10, 9, -76, -34, 3, -24, 6., 104) if 10 <= i <= 13 else ()})
    if i in (8, 9): [f.glow(tube([(CX - 6 + 26 * k - 34 * (i - 8), GROUND - 168 + 10 * abs(k - 1)), (CX - 22 + 26 * k - 34 * (i - 8), GROUND - 192 + 10 * abs(k - 1))], (2.2, .3), 16)[0] * .7 * (~f.solid), LIME) for k in range(4)]
    if 10 <= i <= 12:
        k = i - 10; f.smoke([(CX - 66 + sd * (70 + 13 * j + 11 * k), GROUND - 3 - (13 - 2.4 * j) * (.5 + .4 * k) * abs(math.sin(j * 1.9 + 1)), (13 - 1.9 * j) * (1., 1., .7)[k], 1.1) for sd in (-1, 1) for j in range(5)], CREAM, seed=5 + k)
        if k < 2:                                                   # the whole pit lights up from under the boards
            for j in range(15): a = math.pi * (1.02 + .96 * j / 14); r0, r1 = 74 + 10 * k, (112 + 16 * (j % 3)) * (1 + .12 * k); c, s = math.cos(a), math.sin(a) * .72; f.glow(tube([(CX - 66 + c * r0, GROUND - 8 + s * r0), (CX - 66 + c * (r0 + r1) / 2, GROUND - 8 + s * (r0 + r1) / 2), (CX - 66 + c * r1, GROUND - 8 + s * r1)], (.4, 2.8 - 1.2 * k, .3), 24)[0] * (1.05 - .4 * k) * (~f.solid), LIME)
            f.glow(np.where(np.hypot((X - CX + 66) / (104 + 14 * k), (Y - GROUND) / 9) < 1, 1. - .4 * k, 0) * (~f.solid), LIME)
        for j in range(12): a = math.pi * (1.06 + .08 * j); d = (92 + 9 * (j % 3)) * (1 + .16 * k); f.orb(CX - 66 + math.cos(a) * d, min(GROUND - 1.5, GROUND - 6 + math.sin(a) * d * .62 + 9 * k * k), 1.7 + .8 * (j % 2), 1.7 + .8 * (j % 2), GILT if j % 2 else SKY, .1)
    return f
HT = steps(BASE, dict(th=(6, 0, .07), skew=5, body=(6, -3, .10), head=(4, -5, .26), lid=-.2, brow=-1., jaw=1., look=(.6, -.8), e=(-46, -42), w=(-60, -64), pen=-1.2, palm=1, e2=(58, -48), w2=(70, -76), b1=(.5, 4), b2=(.8, 2), scarf=1.4, hair=-1.6, lamps=.3, mask=-1), dict(th=(11, 0, .11), skew=8, body=(9, -4, .14), head=(6, -5, .36), jaw=1.2, w=(-55, -76), pen=-.9, w2=(76, -84), b1=(.8, 6), b2=(1.1, 4), scarf=2.2, hair=-2.6, lamps=.15), dict(th=(8, 0, .05), skew=2, body=(6, -2, .07), head=(2, -3, .16), jaw=.6, lid=.1, w=(-57, -58), pen=-1.4, w2=(68, -66), b1=(.3, 3), b2=(.5, 0), scarf=.4, hair=.6, lamps=.5), dict(th=(4, 0, -.01), skew=-3, body=(2, 0, .02), head=(-2, -1, -.02), jaw=.1, lid=.55, brow=1.4, look=(-1.8, .4), w=(-60, -44), pen=-1.8, e2=(50, -34), w2=(44, -52), b1=(-.1, 1), b2=(.1, -4), scarf=-.6, hair=.8, lamps=.65), dict(th=(1, 0, 0), skew=-1, body=(0, 0, 0), head=(-3, -2, 0), jaw=0., lid=.5, brow=.8, palm=0, e2=(44, -28), w2=(6, -58), w=(-61, -38), pen=-1.95, scarf=-.2, hair=.2, mask=0.), dict(th=(0, 0, 0), skew=0, brow=.3, lamps=.7), None)
def hurt(i): return idle(0) if i == 6 else figure(**{**HT[i], 't': i / 12, 'pages': leaves(i, 6, -82, -44, -5, -17) if i < 5 else ()})
#  the last scene is hers: she faints, thanks, and the curtain falls. Then so does everything else
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(th=(4, 0, 0), skew=0, body=(4, -5, .04), head=(1, -8, .22), palm=2, e2=(56, -58), w2=(0, -92), pa=-.5, lid=.3, brow=-1.6, jaw=.7, look=(-.6, -1.6), fist=0., e=(-46, -40), w=(-66, -62), pen=-1.5, b1=(-.1, 6), b2=(.1, 4), lamps=1.2, scarf=.4, hair=.2, mask=-1), dict(body=(5, -6, .06), head=(2, -8, .30), jaw=1., lid=.6, w=(-70, -70), pen=-1.2, lamps=1.35), dict(body=(6, -4, .08), head=(4, -5, .40), jaw=.8, lid=1.1, w=(-58, -50), pen=-1.8, b1=(-.1, 8), b2=(.1, 7), lamps=1.), dict(IN, body=(14, 5, .10), head=(4, 4, .42), e=(-2, -28), w=(-10, -28), pen=-.5, palm=1, e2=(48, -34), w2=(40, -30), pa=1.2, jaw=.4, lid=1.1, cur=.35, front=1, b1=(.5, 2), b2=(.7, -4), lamps=.6), dict(cur=1., inside=1, b1=(.8, 0), b2=(1., -6), lamps=.35), dict(skew=9, sq=.92, th=(2, 0, .02), lamps=.12, b1=(.9, -2), b2=(1.1, -8)), dict(skew=20, sq=.66, th=(-2, 0, 0), b1=(.7, 2), b2=(.9, -4), lamps=0., fin=.35), dict(skew=30, sq=.42, th=(-6, 0, 0), b1=(.4, 6), b2=(.7, 0), fin=1.12), dict(skew=33, sq=.36, fin=1.), dict(sq=.35))
def death(i):
    f = figure(**{**DT[min(i, len(DT) - 1)], 't': min(i, 11) / 12, 'pages': leaves(i, 6, -82, -44, -5, -17) if i < 2 else leaves(i - 7, 7, 10, -70, 5, -14, 5.) if 8 <= i else ()})
    if i in (8, 9, 10): k = i - 8; f.smoke([(CX + 6 + sd * (66 + 12 * j + 6 * k), GROUND - 2 - 5 * abs(math.sin(j * 1.9 + 1)) * (1 + k), (10 - 1.8 * j) * (.8, 1.1, .7)[k], 1.) for sd in (-1, 1) for j in range(4)], CREAM, seed=5)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 16), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[10]); VOICE, HEAVY_VOICE, LIGHT, BITS = 'illusionist', 'mirrorqueen_shatter', LIME, PAPER
