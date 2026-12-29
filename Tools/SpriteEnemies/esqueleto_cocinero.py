"""Cocinero de la Cripta: there was no meat for the broth, so he got in himself. He stirs, he tastes, he serves."""
import kit; CANVAS = (264, 160, 166, 142); kit.canvas(*CANVAS)
from kit import *
SKUL = ramp('2c2430', '75665e', 'b8a585', 'e6d6ac', 'fffae0'); IRON = ramp('0a0a14', '181a28', '2a2f42', '464e64', '7e8a9e'); LINEN = ramp('3c3e5a', '7c84a0', 'b8c0cc', 'e6eae8', 'ffffff'); BROTH = ramp('16240e', '34501a', '64882a', 'a4c43c', 'e4f07c'); TIN = ramp('2a2432', '6a5c60', 'a8988c', 'e4d8c4'); RAG = ramp('3a1420', '7c2c2c', 'c45838'); CARROT = ramp('6a2410', 'd0601c', 'ffa848')
PALETTE = SKUL + IRON + LINEN + BROTH + TIN + RAG + CARROT
#  pot: the middle of its base, its turn, how squashed; ch, head: chest and skull (place, turn); e1, h1: near elbow and hand; e2, h2: far ones; la: where the ladle's bowl is seen from the hand (angle, how long) ; dip: the ladle is inside the broth; slop: how the broth leans; toque: how the hat falls
BASE = dict(pot=(0., 0., 0.), sq=1., ch=(6., -50., 0.), head=(-3., -69.5, 0.), jaw=.2, eyes=.8, brow=0., e1=(31., -47.), h1=(19., -57.), e2=(-22., -53.), h2=(-25., -38.), la=(1.95, 24.), dip=1, slop=0., bub=0., toque=0., full=0., gulp=-1., splash=(), feet=(0., 0., 0.), hold=1, fa=1.57)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); G = lambda x, y: (CX + x, min(GROUND + .5, GROUND + y)); frame = lambda o, a: (lambda u, v, *z: G(o[0] + u * math.cos(a) - v * math.sin(a), o[1] + u * math.sin(a) + v * math.cos(a)) + z)
    P_ = frame(p['pot'], p['pot'][2]); q = p['sq']; P = lambda u, v, *z: P_(u / q ** .6, v * q, *z); C, S = frame(p['ch'], p['ch'][2]), frame(p['head'], p['head'][2]); h1, h2 = G(*p['h1']), G(*p['h2']); sl = p['slop']; pr = p['pot'][2]
    rim = P(0, -37); mouth = ball(rim[0], rim[1], 30 / q ** .6, 7., pr + .06 * sl)[0]; dip = p['dip'] == 1
    def paw(u, lift, lo):                                          # the pot walks on three toes of iron
        a = P(u, -8); b = (a[0] + u * .16, min(GROUND, a[1] + 8 - lift)); f.form([(a[0] - 5, a[1] - 5), (a[0] + 5, a[1] - 5), (b[0] + 3.4, b[1] - 4), (b[0] + 4.6, b[1] + .4), (b[0] - 7, b[1] + .4), (b[0] - 6.4, b[1] - 3), (b[0] - 3, b[1] - 5)], IRON, 4, lo); [f.stroke([(b[0] - 6 + 3.4 * k, b[1] - 1.8), (b[0] - 6.4 + 3.4 * k, b[1])], IRON[0], .6) for k in range(1, 3)]
    def ladle(lo=0.):
        a, n = p['la']; w = (h1[0] + math.cos(a) * n, h1[1] + math.sin(a) * n); b = (h1[0] - math.cos(a) * 15, h1[1] - math.sin(a) * 15); f.limb([b, h1, ((h1[0] + w[0]) / 2, (h1[1] + w[1]) / 2), w], (1.7, 1.4, 1.4, 1.6), TIN, lo, n=50); f.limb([b, (b[0] - math.cos(a) * 3 + math.sin(a) * 2, b[1] - math.sin(a) * 3 - math.cos(a) * 2), (b[0] - math.cos(a) * 1 + math.sin(a) * 5, b[1] - math.sin(a) * 1 - math.cos(a) * 5)], (1.6, 1.4, 1.), TIN, lo + .1, n=14)
        c, s = math.cos(a), math.sin(a); K = lambda u, v, *z: (w[0] + u * c - v * s, w[1] + u * s + v * c) + z
        if not dip:                                                # a ladle where a head would fit
            f.form([K(-1, -9), K(7, -10), K(14, -6), K(16, 0), K(14, 6), K(7, 10), K(-1, 9), K(-3, 0)], TIN, 7, lo + .06); f.flat(ring([K(1, -6), K(6, -7.6), K(11, -4.6), K(12.6, 0), K(11, 4.6), K(6, 7.6), K(1, 6), K(-.6, 0)]), TIN[0]); f.flat(ring([K(3.4, -5), K(8, -5.4), K(11, 0), K(8, 5), K(4, 4.4), K(5.4, 0)]), BROTH[1]); f.flat(ring([K(6.4, -3.6), K(9, -3), K(9.8, 1.4), K(7.4, 3.4), K(7, 0)]), BROTH[3])
            if p['full'] > .1: m = ball(w[0] - 6, w[1] - 3, 9.4, 3.4, .12)[0]; f.form([(w[0] - 15, w[1] - 3), (w[0] - 13, w[1] + 4), (w[0] - 6, w[1] + 7.6), (w[0] + 1, w[1] + 5), (w[0] + 3.4, w[1] - 2)], TIN, 6, lo + .08); f.part(m, BROTH, np.full((H, W), .7)); f.flat(ball(w[0] - 8, w[1] - 3.6, 3, 1.1)[0], BROTH[4])
        return w
    # legs of the pot that are behind
    paw(15, p['feet'][2], -.1)
    # inside of the pot, that is seen behind him
    f.part(mouth, IRON, np.full((H, W), .12)); m = ball(rim[0], rim[1] + 1.4, 26.6 / q ** .6, 5.6, pr + .10 * sl)[0]; f.flat(m, BROTH[2]); f.flat(m & (noise(X * .2 + p['bub'] * 2, Y * .5, 5) > .58), BROTH[3])
    up = p['head'][1] - p['ch'][1] < 60
    # hand that holds on to the rim, from inside
    def far():
        a, e = C(-9, -7), G(*p['e2']); f.limb([a, ((a[0] + e[0]) / 2, (a[1] + e[1]) / 2 - .6), e, ((e[0] + h2[0]) / 2, (e[1] + h2[1]) / 2), h2], (3.4, 1.9, 3.2, 1.8, 2.6), SKUL, -.10, n=44)
        c, s = math.cos(p['fa']), math.sin(p['fa']); K = lambda u, v: (h2[0] + u * c + v * s, h2[1] + u * s - v * c); sp = 1 + 1.1 * (1 - s); [f.limb([K(-1, -2.4 + 2.6 * k), K(2.4 + .6 * sp, (-3 + 2.7 * k) * sp), K(4 + 1.6 * sp, (-2.8 + 2.6 * k) * sp)], (1.6, 1.4, 1.), SKUL, .08, n=12, line=SKUL[0]) for k in range(3)]
    # chest: a barrel of wide flat ribs, with the broth on the inside
    f.limb([C(6, 16), C(5, 4), C(3, -8), S(7, 9)], (3.6, 3.2, 3., 2.8), SKUL, -.16, lambda t, d: -.2 * (np.sin(t * 50) > .4), n=36)
    f.form([C(-13, 1), C(-12, -8), C(-3, -12), C(8, -11), C(14, -4), C(14, 6), C(10, 15), C(-1, 18), C(-10, 14)], IRON, 8, -.18)
    gl = p['gulp']
    if gl >= 0: g = C(1, -9 + 24 * gl); f.glow(np.clip(1.1 - np.hypot((X - g[0]) / 5.4, (Y - g[1]) / 6.6), 0, 1) * .95, BROTH)          # what he drinks is seen going down
    for k, y in enumerate((-6.6, -.4, 6, 12)): w = (12.4, 14, 13, 10)[k]; f.limb([C(w + .4, y - 2.4), C(w - 3, y + 1.6), C(0, y + 3.4), C(-w + 3, y + 2), C(-w, y - .6)], (1.7, 1.9, 1.9, 1.8, 1.3), SKUL, .05, n=40)
    f.form([C(-6.4, -9), C(-3.4, -9.6), C(-3, 6), C(-4.6, 10), C(-6.4, 6)], SKUL, 2, .12)
    # the rag round his neck, that was once a scarf
    f.form([C(-11, -9), C(-9, -14), C(1, -15), C(11, -12), C(13, -8), C(5, -6), C(-3, -5.6)], RAG, 3, .1); f.form([C(-6, -8), C(-3, -8), C(-2, 0), C(-5, 4) + (1,), C(-8, 1)], RAG, 2, .16); f.stroke([C(-8, -10), C(0, -11), C(9, -9.6)], RAG[0], .6)
    # skull: wide as a loaf, with a jaw like a drawer
    def skull():
        j = p['jaw'] * 7; f.form([S(-12, 7 + j), S(-12.6, 12 + j), S(-9, 16.4 + j), S(0, 17 + j), S(8, 13.6 + j), S(12, 4 + j * .3), S(9, 1), S(2, 8 + j)], SKUL, 4, -.07); f.flat(ring([S(-10.4, 6), S(-10.6, 9 + j), S(-3, 11 + j), S(5, 9 + j), S(6, 5)]), SKUL[0]); f.teeth(S(-11.4, 11 + j), S(4, 11.4 + j), 4, -3.4, SKUL, .84, .8)
        h = f.form([S(-13, -1), S(-12.6, -9), S(-3, -12), S(8, -11.4), S(14.6, -5), S(14, 2), S(9, 4.4), S(7, 8), S(-4, 8.8), S(-12.4, 7), S(-14, 3)], SKUL, 9, .06, .05); f.stroke([S(9.4, 4), S(12.6, 2.4), S(13.4, -1)], SKUL[1], .7)
        for x, w, o in ((-7.6, 3.7, .2), (4., 4.6, -.1)): z = S(x, -2.4); f.flat(ball(z[0], z[1], w + .5, 4.4, p['head'][2] + o)[0] & h, SKUL[0]); f.eye(z[0], z[1] + .4, w - 1., 2.9, BROTH, p['eyes'], (.45 if x < 0 else -.45) * p['brow'], SKUL[0], look=(-.8, .3), cut=h)
        f.flat((ring([S(-3.6, 1.4), S(-5.6, 4.6), S(-3.4, 4)]) | ring([S(-2.4, 1.4), S(-2, 4), S(-.6, 4.4)])) & h, SKUL[0]); b = 1.6 * p['brow']; f.stroke([S(-12.6, -7.4), S(-8, -7.6 + b * .4), S(-3.4, -5.6 + b)], SKUL[4], 1.2); f.stroke([S(-1, -5.6 + b), S(4, -8 + b * .4), S(9.6, -7.4)], SKUL[4], 1.2)
        f.teeth(S(-11.6, 6.6), S(6.4, 7), 5, 3.6, SKUL, .98, .86); f.stroke([S(7, -10), S(9, -6.6), S(7.6, -4)], SKUL[1], .6); f.stroke([S(9, -6.6), S(11, -5)], SKUL[1], .5)
        # chef's hat: it has seen better soups
        t = p['toque']; f.form([S(-11, -10), S(-13 - .4 * t, -16), S(-18 - .2 * t, -22), S(-13 + t, -28.6), S(-2 + 1.6 * t, -31 + abs(t) * .5), S(9 + 1.8 * t, -30 + abs(t)), S(18 + 1.4 * t, -25 + t), S(18 + t, -18.6 + t), S(13, -16), S(13, -9)], LINEN, 9, .02, .04)
        for A in (((-7, -16), (-9 + .3 * t, -22), (-5 + t, -27)), ((0, -16), (1 + .5 * t, -22), (3 + 1.4 * t, -28)), ((7, -16), (11 + .6 * t, -21), (12 + 1.4 * t, -26 + .5 * t))): f.stroke([S(*a) for a in A], LINEN[1], .9); f.stroke([S(a[0] + 1.6, a[1]) for a in A], LINEN[4], .6)
        f.form([S(-13.4, -8.6), S(-13, -15.4), S(0, -18), S(14, -14.6), S(14.6, -8), S(0, -10.6)], LINEN, 4, .06); f.stroke([S(-12.4, -10), S(0, -12), S(13.6, -9.4)], LINEN[1], .6)
        for u, v, r in ((-6, -13.4, 1.8), (10 + t, -23 + t, 2.2), (6.6, -20, 1.2)): z = S(u, v); f.flat(ball(z[0], z[1], r * 1.2, r)[0] & f.solid, BROTH[3])
    def near():
        a, e = C(11, -6), G(*p['e1']); f.limb([a, ((a[0] + e[0]) / 2, (a[1] + e[1]) / 2 - .6), e, ((e[0] + h1[0]) / 2, (e[1] + h1[1]) / 2 + .6), h1], (3.6, 2., 3.4, 2., 2.8), SKUL, .07, n=44); f.stroke([(e[0] - 1.4, e[1]), (e[0] + 1.4, e[1] + .8)], SKUL[1], .6); c = math.cos(p['la'][0]), math.sin(p['la'][0])
        [f.limb([(h1[0] + c[0] * k + c[1] * 2.4, h1[1] + c[1] * k - c[0] * 2.4), (h1[0] + c[0] * k - c[1] * .4, h1[1] + c[1] * k + c[0] * .4), (h1[0] + c[0] * k - c[1] * 2.6, h1[1] + c[1] * k + c[0] * 2.6)], (1.4, 1.5, 1.), SKUL, .12, n=12, line=SKUL[0]) for k in (-2.6, 0, 2.6)]
    if p['dip'] == 0: ladle(.0); near()
    if p['hold']: far()
    if p['dip'] != 2: skull()
    if dip: ladle(-.02)
    # the front of the pot: it covers whatever is left of him from the waist down
    f.form([P(-31, -37), P(-30, -31), P(-35, -22), P(-33, -11), P(-22, -4.6), P(0, -3), P(22, -4.6), P(33, -11), P(35, -22), P(30, -31), P(31, -37), P(24, -32.4), P(12, -30), P(0, -29.4), P(-12, -30), P(-24, -32.4)], IRON, 15, .06, .16)
    L = [P(-31, -37), P(-24, -32.4), P(-12, -30), P(0, -29.4), P(12, -30), P(24, -32.4), P(31, -37)]; f.limb(L, (2.5, 2.5, 2.5, 2.5), IRON, .20, n=70); f.stroke([P(-33, -15), P(-16, -9.6), P(0, -8.4), P(16, -9.6), P(33, -15)], IRON[1], .7); f.stroke([P(-31, -23), P(-29, -17), P(-24, -12)], IRON[4], .9)
    for u in (-27, -9, 9, 27): z = P(u, -23 + 4 * math.cos(u / 20)); f.orb(z[0], z[1], 1.7, 1.7, IRON, .3)
    for s_ in (-1, 1): z = P(35 * s_, -24); d = np.hypot((X - z[0]) / 5, (Y - z[1] - 1) / 6.4); f.part((d < 1) & (d > .54), IRON, 1.1 - .5 * d + .1 * s_ * -1)
    # what has boiled over, in drips that run at their own pace
    for u, n, w in ((-21, 11, 1.), (-15.6, 5, .8), (1, 14, 1.1), (5.6, 7, .8), (21, 9, 1.)):
        a = P(u, -34.6 + 5 * (1 - (u / 31.) ** 2)); n = n + 1.8 * math.sin(tau * (p['bub'] + u * .13)); b = (a[0] + u * .03 + 2 * math.sin(pr) * n, a[1] + n); f.limb([(a[0] - 1.6 * w, a[1] - 3.4), a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2), (b[0], b[1] - 1), b], (1.6 * w, 2.4 * w, 1.1 * w, 1.9 * w, 1.6 * w), BROTH, .08, n=26, line=IRON[0])
    for k in range(4): u = (p['bub'] * (1 + k % 2) + k * .37) % 1; z = P((-19, 23, -11, 26)[k], -36 + 1.8 * (k % 2)); w = 1 + 2.4 * u; f.flat(ball(z[0], z[1] - w * .6, w, w)[0], BROTH[3 - (u > .86)]); f.flat(ball(z[0] - .8, z[1] - w * .9, .8, .8)[0], BROTH[4]) if .3 < u < .86 else None
    paw(-17, p['feet'][0], .12); paw(2, p['feet'][1], .18)
    if p['dip'] == 2: ladle(.04); near(); skull()
    if p['dip'] == 3: ladle(.04); near()
    if dip: near()
    for x, y, r in p['splash']: f.orb(CX + x, min(GROUND - r * .5, GROUND + y), r, r * (.8 if y < -2 else .45), BROTH, .15)
    f.p = p; return f
def idle(i):
    t, b, l, l2, l3 = sway(i); c, s = math.cos(tau * t), math.sin(tau * t)              # he stirs, and the whole pot goes round with it
    return figure(pot=(0, 0, .02 * l), sq=1 + .012 * b, ch=(6 + 1.4 * c - 1.4, -50 - .8 * b, .03 * c), head=(-3 + 1.6 * c - 1.6, -69.5 - 1.1 * b, .05 * l2), h1=(19 - 3.5 + 3.5 * c, -57 + 2 * s), e1=(31 - 2 + 2 * c, -47 + 1.2 * s), la=(1.95 + .2 * c - .2, 24), slop=s, bub=t, toque=1.6 * l3, eyes={8: .4, 9: .1, 10: .5}.get(i, .8), jaw=.2 + .12 * max(0, l2), h2=(-25, -38), e2=(-22 + .5 * c, -53 - .4 * b), feet=(0, 0, 0))
AT = steps(BASE, None, dict(pot=(1, 0, .05), sq=.94, ch=(8, -46, .1), head=(1, -65, .06), h1=(21, -62), e1=(34, -50), la=(1.85, 26), brow=.6, h2=(-23, -38), e2=(-19, -51), bub=.1), dict(pot=(4, 0, .13), sq=.95, dip=0, ch=(16, -49, .22), head=(8, -69, .10), h1=(36, -72), e1=(41, -54), la=(-1.1, 24), h2=(-16, -40), e2=(-13, -54), brow=1., eyes=.9, toque=-2, splash=((40, -52, 2.4), (30, -40, 1.8)), bub=.2), dict(pot=(8, 0, .22), sq=.93, ch=(23, -48, .36), head=(14, -68, .18), h1=(48, -68), e1=(50, -50), la=(-.62, 24), h2=(-9, -42), e2=(-6, -55), jaw=.5, eyes=1., toque=-3, splash=((58, -44, 2.4), (46, -26, 1.8), (70, -58, 1.6)), bub=.3),
    dict(pot=(-20, -13, -.20), sq=1.07, ch=(-22, -68, -.32), head=(-37, -87, -.22), h1=(-30, -108), e1=(-10, -90), la=(-2.35, 24), h2=(-52, -47), e2=(-47, -63), jaw=1., eyes=1.1, toque=4, brow=1.3, splash=((8, -86, 2.4), (22, -70, 2.), (-6, -58, 1.8), (30, -48, 1.5)), bub=.4), dict(pot=(-34, 0, -.33), sq=.92, dip=2, ch=(-46, -47, -.62), head=(-64, -59, -.30), h1=(-77, -31), e1=(-55, -36), la=(2.62, 22), h2=(-70, -26), e2=(-66, -40), hold=0, jaw=1.1, toque=-3, splash=((-112, -34, 2.6), (-96, -44, 2.), (-120, -18, 2.), (-80, -36, 1.6), (4, -50, 2.4), (14, -34, 1.8)), bub=.5),
    dict(pot=(-33, 0, -.28), sq=.95, head=(-62, -61, -.34), h1=(-76, -35), la=(2.72, 22), jaw=.8, toque=1.5, splash=((-122, -18, 2.4), (-104, -28, 2.), (-130, -4, 2.2), (-84, -12, 1.6), (12, -22, 2.2), (22, -4, 2.)), bub=.6), dict(pot=(-20, 0, -.08), sq=1.02, ch=(-18, -53, -.14), head=(-29, -73, -.08), h1=(-38, -46), e1=(-10, -44), la=(2.5, 22), h2=(-48, -36), e2=(-43, -52), hold=1, jaw=.3, brow=.6, eyes=.9, toque=2, splash=((-126, -1, 2.6), (-108, -1, 2.), (18, -1, 2.2)), bub=.7), dict(BASE, pot=(-7, 0, .06), sq=.95, ch=(-1, -48, .06), head=(-9, -67, .04), h1=(16, -64), e1=(27, -50), la=(1.75, 27), h2=(-31, -37), e2=(-28, -51), toque=-1.5, brow=.3, bub=.8), dict(pot=(-2, 0, -.02), sq=1.02, ch=(4, -51, .0), head=(-5, -70.5, 0.), h1=(18, -58), e1=(30, -48), la=(1.95, 25), h2=(-27, -38), e2=(-24, -53), toque=.6, brow=.1, bub=.9))
def attack(i):
    f = idle(0) if i == 0 else figure(**AT[i])
    if i == 4: lit = f.lit.copy(); sweep(f, CX - 20, GROUND - 64, 66, 5.9, 4.0, 18, 1.); f.lit = lit | f.lit & ~f.solid
    if i == 5: f.glow(blast(CX - 103, GROUND - 9, 16, 1.5, 5, .8), BROTH); dust(f, CX - 60, GROUND - 1, 9, 34, 1., 2)
    if i == 6: f.glow(blast(CX - 104, GROUND - 3, 20, .8, 6, .3) * (~f.solid), BROTH); dust(f, CX - 60, GROUND - 2, 8, 38, .7, 2)
    return f
# he tastes it. It lacks salt. He blows a kiss to it anyway
CT = steps(BASE, None, dict(h1=(18, -65), e1=(33, -51), la=(1.8, 27), head=(-1, -70, .08), bub=.1), dict(dip=3, full=1., h1=(13, -44), e1=(35, -42), la=(3.42, 22), head=(-5, -68, -.12), ch=(7, -50, .04), eyes=.9, jaw=.1, bub=.2, brow=-.3), dict(h1=(3, -48), e1=(30, -40), la=(3.62, 22), head=(-3, -69, .02), jaw=.8, eyes=.7, bub=.3), dict(h1=(1, -52), e1=(29, -43), la=(3.86, 22), head=(4, -71, .30), ch=(8, -50, .10), jaw=1., full=.5, eyes=.3, gulp=.05, toque=2, bub=.4), dict(h1=(3, -54), la=(4.0, 22), head=(6, -72, .38), full=0., gulp=.2, eyes=.15, toque=2.6, bub=.5),
    dict(h1=(16, -44), e1=(36, -42), la=(3.3, 22), head=(2, -71, .16), jaw=.1, gulp=.45, eyes=.5, toque=1, h2=(-22, -46), e2=(-26, -56), fa=0., bub=.6), dict(dip=1, h1=(20, -58), e1=(32, -47), la=(1.95, 24), gulp=.68, head=(-2, -70, .0), eyes=1.1, h2=(-23, -62), e2=(-25, -46), fa=-1.0, toque=-.6, bub=.7), dict(gulp=.92, h2=(-30, -67), e2=(-28, -49), fa=-1.9, head=(-5, -70, -.12), jaw=.7, eyes=1.15, sq=1.03, brow=-.6, bub=.8), dict(gulp=-1., h2=(-33, -62), e2=(-28, -47), fa=-2.3, head=(-4, -69.5, -.05), jaw=.4, eyes=1., sq=1., brow=0., bub=.9), dict(h2=(-27, -43), e2=(-24, -54), fa=1.5, jaw=.25, eyes=.85, head=(-3, -69.5, 0.), bub=.96), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = figure(**CT[i])
    if i in (2, 3): b = (CX + CT[i]['h1'][0] - 21, GROUND + CT[i]['h1'][1] - 18); f.smoke([(b[0] + 2.4 * math.sin(k * 1.3 + i), b[1] - 6 * k, 3.4 - .7 * k, .9) for k in range(4)], seed=3)
    if 5 <= i <= 8:                                               # it does him good, down to the marrow
        for k in range(9):
            u = (k * .618 + i * .13) % 1; x, y, n = np.abs(X - round(CX + 2 + (-46, 40, -34, 50, 30, -52, -28, 44, 36)[k] + 3 * math.sin(u * 5 + k)) - .5), np.abs(Y - round(GROUND - 26 - 66 * u) - .5), 1 + (k % 3); f.glow(np.where(((x < .8) & (y < n + .6) | (y < .8) & (x < n + .6)) & ~f.solid, 1.05 - .45 * u, 0), BROTH)
    if i in (8, 9): sparks(f, [(CX - 38 - 4 * k - 5 * (i - 8), GROUND - 72 - 5 * ((k * 2) % 5), 1.1) for k in range(4)], BROTH)
    return f
HT = steps(BASE, dict(pot=(5, 0, .16), sq=.96, ch=(17, -51, .30), head=(14, -72, .52), jaw=1., eyes=.2, brow=-.8, h1=(28, -60), e1=(40, -50), la=(1.7, 24), h2=(-12, -70), e2=(-10, -52), fa=-1.6, toque=-3.4, splash=((-38, -58, 2.6), (-30, -72, 2.), (-46, -44, 1.8)), bub=.2), dict(pot=(10, 0, .24), sq=.94, ch=(24, -51, .42), head=(23, -71, .72), jaw=1.2, eyes=.1, h1=(33, -62), e1=(45, -51), h2=(-6, -76), e2=(-3, -56), toque=-4.4, splash=((-50, -56, 2.6), (-40, -78, 2.), (-58, -36, 1.8)), bub=.3), dict(pot=(8, 0, -.06), sq=1.02, ch=(12, -50, .06), head=(5, -71, .14), jaw=.6, eyes=.6, h1=(26, -58), e1=(38, -48), la=(1.9, 24), h2=(-18, -40), e2=(-15, -54), fa=1.57, toque=3.4, splash=((-60, -26, 2.6), (-48, -48, 2.), (-66, -8, 1.8)), bub=.45), dict(pot=(5, 0, .03), sq=.97, ch=(10, -49, -.02), head=(0, -68, -.08), jaw=.2, brow=.9, eyes=.9, h1=(23, -57), e1=(35, -47), h2=(-20, -38), e2=(-17, -52), toque=1.4, splash=((-64, -1, 2.6), (-52, -4, 2.)), bub=.6), dict(BASE, pot=(2, 0, -.01), sq=1.01, ch=(8, -50, 0.), head=(-2, -70, -.02), brow=.6, toque=-.8, splash=((-64, -1, 2.),), bub=.75), dict(BASE, brow=.2, toque=-.2, bub=.9), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
# back to the broth: that was the recipe from the beginning
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(HT[2], jaw=.9, eyes=.9, brow=-.8, splash=()), dict(BASE, ch=(7, -47, -.08), head=(-3, -65, -.14), jaw=.4, brow=-.6, eyes=.9, toque=1, bub=.5), dict(ch=(8, -39, -.12), head=(-2, -56, -.2), h1=(22, -60), e1=(33, -42), la=(1.75, 24), h2=(-25, -39), e2=(-23, -48), jaw=.8, eyes=1.1, brow=-1., splash=((-14, -46, 2.), (26, -47, 1.8)), bub=.6), dict(dip=0, ch=(8, -30, -.1), head=(-3, -46, -.12), h1=(27, -58), e1=(31, -38), la=(-1.1, 20), h2=(-25, -38), e2=(-24, -42), jaw=.3, splash=((-22, -50, 2.), (18, -56, 1.6)), bub=.7),
    dict(ch=(5, -23, 0.), head=(-4, -36, -.06), h1=(27, -56), e1=(28, -36), la=(-1.35, 20), h2=(-26, -36), e2=(-25, -34), eyes=1.2, toque=-1, splash=((-26, -44, 1.6),), bub=.8), dict(ch=(3, -20, 0.), head=(-5, -27, .04), h1=(27, -50), la=(-1.5, 20), e1=(27, -30), hold=0, eyes=.6, toque=1.4, splash=(), bub=.9), dict(head=(-5, -23, .10), h1=(27, -42), e1=(27, -22), la=(-1.6, 20), eyes=0., toque=2, bub=1.), dict(head=(-5, -21.5, .14), h1=(27, -32), la=(-1.7, 18), toque=1, bub=1.1), dict(head=(-5, -21, .12), h1=(20, -25), la=(-1.75, 11), toque=1.4, bub=1.2), dict(h1=(24, -19), la=(-1.75, 2), toque=1., bub=1.3), dict(bub=1.4))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if 6 <= i <= 12: f.smoke([(CX + 4 + 9 * math.sin(k * 2.2 + i * .5), GROUND - 54 - 8 * k - 2 * (i - 6), (5 - .8 * k) * (1 - .1 * (i - 6)), .9) for k in range(4)], seed=4)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5]); VOICE, LIGHT, BITS = 'bonehog', BROTH, SKUL
