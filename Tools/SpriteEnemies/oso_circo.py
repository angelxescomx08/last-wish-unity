"""El Gran Circo de Invierno: the tamer ran, the acrobats ran, the band ran. The bear put the tent on and went out to do all the numbers himself."""
import kit; CANVAS = (432, 262, 262, 236); kit.canvas(*CANVAS)
from kit import *
FUR = ramp('3f4468', '7a86ac', 'b2c0d4', 'e3eaee', 'ffffff'); RED = ramp('38091c', '861a2e', 'd23530', 'ff6e42', 'ffb27c'); CANVASS = ramp('6a3c22', 'c08a3a', 'f0c660', 'fff0b4', 'fffdec'); BRASS = ramp('43230f', '935c1e', 'd8a034', 'fbdd78'); BLUE = ramp('0e1840', '1f3f88', '3a7ccc', '86ccf4'); SOOT = ramp('07060d', '1c1a2a', '3a384e', '6e6c86'); LEATHER = ramp('2a141a', '5e3022', '9c5c34', 'd0955a'); GUM = ramp('5a1030', 'b03a58', 'f08a92')
BULB = ramp('b4500e', 'f0962a', 'ffd65c', 'fff5be', 'ffffff')
PALETTE = FUR + RED + CANVASS + BRASS + BLUE + SOOT + LEATHER + GUM
#  r: the turn of the whole number, bear, tent and bicycle; y: how high; fly: 1 nobody touches the floor
#  ped: the pedals; head; jaw; lid; e, w, a, cl: near arm: elbow, wrist, turn of the paw, claws out; e2, w2, a2, cl2: far arm; held: which paws hold a club (it is a drumstick too)
#  clubs: the ones in the air: x, y, turn, colour; tent: (how it swells, how the tip lags); fall: it comes down on him; bulbs: their light; run: where the light is running; hat: the tamer's
BASE = dict(x=0., y=0., r=0., sq=1., fly=0., ped=0., wheel=None, head=(5., -1., 0.), jaw=.34, lid=.1, brow=0., look=0., e=(-40., -54.), w=(-74., -60.), a=-2.3, cl=0., e2=(-36., -56.), w2=(-60., -56.), a2=-2., cl2=0., held=(0, 0), clubs=(), tent=(0., 0.), fall=0., bulbs=.8, run=0., flag=0., hat=(0., 0., 0.), chain=0., drum=0., legs=None, bike=1, heap=0, loose=None, hatab=None, bk=(0., 0., 0.), ear=0., t=0., seen=.8)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); t = p['t']; r, sq = p['r'], p['sq']; c, s = math.cos(r), math.sin(r); PV = 62 * sq; ox, oy = CX + p['x'], GROUND - p['y'] - PV; ALL = np.ones((H, W), bool)
    if not p['fly']: oy += GROUND - max(oy + u * s + (PV - 12.5) * c + 12.5 for u in (-31, 27)) - p['y']
    def T1(q): u, v = q[0], q[1] * sq + PV; return (ox + u * c - v * s, min(GROUND + .6, oy + u * s + v * c)) + tuple(q[2:])
    T = lambda *L: [T1(q) for q in L]; dx, dy = X - ox, Y - oy; U, V = dx * c + dy * s, (-dx * s + dy * c - PV) / sq
    def at(o, a, k=1.): z, y = math.cos(a), math.sin(a); return lambda *L: [(o[0] + k * (u * z - v * y), min(GROUND + .6, o[1] + k * (u * y + v * z))) + tuple(w) for u, v, *w in L]
    def tufts(L, r_=FUR, a=1, b=4, m=None):                           # a brushstroke of fur: shadow below, light above
        for u, v, n, g in L: Z = at(T1((u, v))[:2], g + r); f.stroke(Z((-n * .5, -1.4), (0, .6), (n * .5, -1.6)), r_[a], .7, m); f.stroke(Z((-n * .4, .6), (.2, 2.4), (n * .5, .2)), r_[b], .55, m)
    # --- a club: turned wood, painted
    def club(x, y, a, k):
        Z = at((x, y), a); r_ = (RED, BLUE, CANVASS)[k % 3]; f.form(Z((-14, -1.2), (-6, -1.5), (0, -3), (6, -4.6), (12, -3.6), (14.4, 0), (12, 3.6), (6, 4.6), (0, 3), (-6, 1.5), (-14, 1.2)), CANVASS, 3, .16); m = ring(Z((3.4, -4.4), (12, -3.8), (14.6, 0), (12, 3.8), (3.4, 4.4))) & ring(Z((-14, -1.2), (-6, -1.5), (0, -3), (6, -4.6), (12, -3.6), (14.4, 0), (12, 3.6), (6, 4.6), (0, 3), (-6, 1.5), (-14, 1.2))); f.ink(m, r_, .3 + relief(m, 3) * .8); f.stroke(Z((3.2, -4), (3.2, 4)), BRASS[3], .7); q = Z((-14, 0))[0]; f.orb(q[0], q[1], 1.9, 1.9, r_, .14)
    # --- the bicycle, made for a seven year old
    kx, ky, kr = p['bk']; bT = about((-2, -13), kr, (kx, ky)); BT = lambda *L: T(*[bT(q) for q in L]); th = p['ped']; wh = p['wheel'] if p['wheel'] is not None else th
    def wheel(u, lo, q=None):
        q = q or BT((u, -12.5))[0]; d = np.hypot(X - q[0], Y - q[1]); an = np.arctan2(Y - q[1], X - q[0]); m = (d < 12.6) & (d > 9.); f.part(m, SOOT, .42 + lo - .3 * ((X - q[0]) + (Y - q[1])) / 18); f.flat((d < 9.4) & (d > 8.2), BRASS[3]); [f.stroke([(q[0] + 8.6 * math.cos(wh + k * math.pi / 4), q[1] + 8.6 * math.sin(wh + k * math.pi / 4)), (q[0] - 8.6 * math.cos(wh + k * math.pi / 4), q[1] - 8.6 * math.sin(wh + k * math.pi / 4))], FUR[2], .45, ALL) for k in range(4)]; f.orb(q[0], q[1], 2.2, 2.2, BRASS, .1); z = (q[0] + 6 * math.cos(wh + .4), q[1] + 6 * math.sin(wh + .4)); f.orb(z[0], z[1], 1.7, 1.7, RED, .2); f.norim |= d < 9
    crank = (-2., -13.); foot = lambda a: (crank[0] + 7 * math.cos(a), crank[1] + 6 * math.sin(a))
    def leg(hip, a, lo, far):
        fo = foot(a) if p['legs'] is None else p['legs'][far]; h, k_, e = T1(hip), None, None; kn = ((hip[0] + fo[0]) / 2 - 17 - (fo[1] + 13) * .4, (hip[1] + fo[1]) / 2 - 5 + (fo[1] + 13) * .25); m, q, d = f.limb(T(hip, ((hip[0] + kn[0]) / 2, (hip[1] + kn[1]) / 2 - 3), kn, ((kn[0] + fo[0]) / 2 - 1, (kn[1] + fo[1]) / 2), (fo[0] + 1, fo[1] - 5)), (15, 14, 11.6, 9, 7.6), FUR, lo, lambda q, d: .10 * (noise(X * .45, Y * .45, 4) - .5), n=60)
        tufts([(kn[0] - 3, kn[1] - 3, 7, -.6), (kn[0] + 5, kn[1] + 4, 7, .3), ((kn[0] + fo[0]) / 2 + 3, (kn[1] + fo[1]) / 2, 6, 1.2)], m=m)
        z = p.get('toes', 0.); Z = at(T1((fo[0], fo[1] - 1))[:2], r + z); f.form(Z((8, -6), (9, 0), (7, 4.4), (-8, 4.6), (-15, 3.6), (-16.4, -1), (-11, -5.4), (-2, -8)), FUR, 5, lo + .06); [f.stroke(Z((-15 + k * 3.8, -2.4), (-14.4 + k * 3.8, 2.6)), FUR[1], .6) for k in range(1, 4)]; [f.form(Z((-16.4 + k * 3.8, 1.2), (-13.4 + k * 3.8, 1.4), (-16 + k * 3.8, 5.4, 1)), SOOT, 1, .2) for k in range(4)]
    def frame_():
        f.limb(BT((-31, -12.5), (-25, -32), (-22, -42)), (1.5, 1.5, 1.5), BLUE, .12, n=24); f.limb(BT((-26, -29), (-2, -13), (14, -31)), (1.6, 1.8, 1.6), BLUE, .1, n=30); f.limb(BT((-25, -31), (13, -30)), (1.6, 1.6), BLUE, .16, n=24); f.limb(BT((27, -12.5), (14, -31), (13, -36)), (1.5, 1.5, 1.4), BLUE, .1, n=20); f.limb(BT((27, -12.5), (-2, -13)), (1.4, 1.4), BLUE, -.05, n=20)
        q = BT((-2, -13))[0]; d = np.hypot(X - q[0], Y - q[1]); f.part((d < 5.4) & (d > 2.6), BRASS, .5); f.stroke([(q[0] + 7 * math.cos(th + r), q[1] + 6 * math.sin(th + r)), (q[0] - 7 * math.cos(th + r), q[1] - 6 * math.sin(th + r))], SOOT[2], 1.1, ALL)
        f.limb(BT((-21, -42), (-26, -46), (-33, -44)), (1.4, 1.4, 1.6), BRASS, .1, n=16); q = BT((-36, -45))[0]; f.orb(q[0], q[1], 3.4, 3., RED, .1); f.form(BT((-27, -47), (-34, -52), (-38, -56, 1), (-41, -50, 1), (-34, -48)), BRASS, 2, .1)
    # --- a paw as big as the front wheel
    def arm(S0, e, w, a, claws, lo, has, k):
        S_, e, w = T1(S0), T1(e), T1(w); m, q, d = f.limb([S_[:2], ((S_[0] + e[0]) / 2 + 1, (S_[1] + e[1]) / 2 + 2), e[:2], ((e[0] + w[0]) / 2, (e[1] + w[1]) / 2 + 1), w[:2]], (13, 12.6, 11.4, 10.4, 9.), FUR, lo, lambda q, d: .10 * (noise(X * .45, Y * .45, 4) - .5), n=70); a += r
        d1 = math.atan2(w[1] - e[1], w[0] - e[0])
        for u, b in ((.25, .55), (.55, -.4), (.8, .5), (1.05, -.2)): z = (e[0] + (w[0] - e[0]) * u - math.sin(d1) * 6 * b, e[1] + (w[1] - e[1]) * u + math.cos(d1) * 6 * b); Z = at(z, d1 + .4 * b); f.stroke(Z((-3.4, -1.4), (0, .8), (3.4, -1.4)), FUR[1], .7, m); f.stroke(Z((-3, .6), (.4, 2.4), (3.4, .4)), FUR[4], .55, m)
        Z = at(w, a)
        if has: q = Z((12, 1))[0]; club(q[0] + 9 * math.cos(a - 1.5), q[1] + 9 * math.sin(a - 1.5), a - 1.5, k)
        f.form(Z((-5, -8.6), (5, -10.6), (13, -8.6), (17, -3), (17, 4), (12, 9), (4, 10), (-5, 8)), FUR, 6, lo + .10); [f.stroke(Z((11 + (k_ == 1), -5.4 + 5 * k_), (17.4, -5.4 + 4.6 * k_)), FUR[1], .75) for k_ in range(3)]
        if claws > .1: [f.form(Z((15, -8 + 4.8 * k_), (16.4, -4.6 + 4.8 * k_), (15.4 + 9 * claws, -3.4 + 5.2 * k_ + 1.6, 1)), SOOT, 1.4, .34) for k_ in range(4)]
        else: [f.form(Z((15.6, -7 + 4.4 * k_), (16.6, -4 + 4.4 * k_), (20, -4 + 4.5 * k_, 1)), SOOT, 1, .3) for k_ in range(4)]
        if claws > .1: f.orb(*Z((6, 1))[0], 4.6, 4., SOOT, .04); [f.orb(*Z((12.4, -5.4 + 4.6 * k_))[0], 1.7, 1.6, SOOT, .06) for k_ in range(3)]
        return Z
    # --- the big top: it was made for eight hundred people and it fits him
    sw, lag = p['tent']; g = p['fall']; mixp = lambda A, B: [tuple(x + (y - x) * g for x, y in zip(a, b)) for a, b in zip(A, B)]
    PRO = mixp([(-141, 15., 17.), (-134, 10., 21.), (-122, 3., 27.), (-108, -6., 35.), (-94, -15. - sw, 42. + sw), (-80, -23. - sw, 47. + sw * 1.4), (-66, -29. - 1.4 * sw, 51. + sw * 2), (-56, -31. - 1.6 * sw, 52. + sw * 2)], [(-66, 6., 14.), (-62, -6., 22.), (-55, -22., 32.), (-46, -36., 42.), (-35, -46., 50.), (-22, -54., 57.), (-9, -60., 62.), (2, -63., 65.)])
    vs = [q[0] for q in PRO]; top, hem = vs[0], vs[-2]; lagx = lambda v: lag * np.clip((-v - 84) / 56, 0, 1.2) ** 1.6 * (1 - g); lf, rt = np.interp(V, vs, [q[1] for q in PRO]) + lagx(V), np.interp(V, vs, [q[2] for q in PRO]) + lagx(V); z_ = np.clip((U - lf) / np.maximum(rt - lf, 1), 0, 1); NS = 8
    hemv = lambda u: hem + (4.5 - 3 * g) * abs(math.sin(u * math.pi * NS)) + 7 * (1 - g) * (u - .5) ** 2 * -1 + 2 * (1 - g)
    TP = lambda u, v: T1(((np.interp(v, vs, [q[1] for q in PRO]) + float(lagx(v))) * (1 - u) + (np.interp(v, vs, [q[2] for q in PRO]) + float(lagx(v))) * u, v))[:2]
    def tent():
        edge = hem + (4.5 - 3 * g) * np.abs(np.sin(z_ * math.pi * NS)) - 7 * (1 - g) * (z_ - .5) ** 2 + 2 * (1 - g); m = (V > top) & (V < edge) & (U > lf) & (U < rt); k = np.floor(z_ * NS).astype(int); k = np.clip(k, 0, NS - 1); q = np.clip((V - top) / (hem - top), 0, 1); w = z_ * NS - k; wob = .5 * np.sin(q * 7 + k * 2.1 + 3 * g) * (.3 + g)
        v = .60 - .40 * (z_ - .30) + .30 * (w - .5) * -1 + .22 * np.sin(math.pi * w) - .10 * q + .16 * wob; v = v + (relief(m, 7) - .55) * .5; f.part(m, RED, v); f.ink(m & (k % 2 == 1), CANVASS, v + .10); f.flat(m & (w < 1.1 * NS / np.maximum(rt - lf, 1)) & (q > .12), RED[1])
        band = m & (V > edge - 7.4); f.ink(band & (k % 2 == 0), CANVASS, v + .02); f.ink(band & (k % 2 == 1), RED, v - .02); f.flat(m & (np.abs(V - edge + 7.6) < .7), BRASS[2]); f.flat(m & (V > edge - 1.3), BRASS[3])
        # the way in. Somebody is still inside, and it is not the audience
        if g < .3 and p['seen'] > .05:
            d = ring([TP(.66, -100) + (1,), TP(.585, -80), TP(.55, -66) + (1,), TP(.80, -64) + (1,), TP(.745, -80)]) & m; f.flat(d, SOOT[0]); e = grow(d) & ~d & m; f.flat(e, BRASS[3])
            for u in (.635, .705): q_ = TP(u, -78); f.glow(np.where(np.hypot((X - q_[0]) / 2., (Y - q_[1]) / (2.2 * min(1, p['seen']))) < 1, .75, 0), BULB); f.flat(np.hypot(X - q_[0] + .4, Y - q_[1]) < .7, SOOT[0])
        for u, v0 in ((.12, -92), (.30, -112), (.90, -88)):            # patches: it has been through several winters
            if g < .5: q_ = TP(u, v0); Z = at(q_, r + .2); f.slab(Z((-4, -3.4), (4, -3.8), (4.2, 3.4), (-3.8, 3.6)), BLUE, .56, .3, .3); [f.stroke(Z(a, b), CANVASS[3], .45) for a, b in (((-4.6, -1), (-3, -1)), ((3, 1), (5, 1)), ((-1, -4.4), (-1, -2.8)), ((1, 2.8), (1, 4.4)))]
        q0 = TP(.5, top); pt = at(q0, r + lag * .03 * (1 - g)); f.limb(pt((0, 5), (0, -9)), (1.3, 1.1), BRASS, .1, n=10); q = pt((0, -10))[0]; f.orb(q[0], q[1], 2.4, 2.4, BRASS, .2); fl = p['flag']; f.form(pt((1, -8.6), (8, -9.6 + 1.4 * math.sin(fl)), (15, -7 + 2.4 * math.sin(fl - 1)), (23, -7.4 + 3 * math.sin(fl - 2), 1), (15, -3 + 2.4 * math.sin(fl - 1)), (8, -3 + 1.4 * math.sin(fl)), (1, -2.6)), BLUE, 2, .16)
        f.stroke([TP(.02, -100 if g < .5 else -30), TP(.0, -66 if g < .5 else -10)], BRASS[1], .6)
        for j in range(NS + 1):                                     # the bulbs: one is always about to go
            u = min(.985, max(.015, j / NS)); q_ = TP(u, hemv(u) - 1); lit = p['bulbs'] * (.55 + .45 * (math.cos(tau * (j / 3 - p['run'])) > .3)) * (0 if j == 6 and math.sin(t * tau * 5) > .2 else 1); f.orb(q_[0], q_[1] + 1, 2.1, 2.3, CANVASS, -.16); f.glow(np.clip((1.25 - np.hypot(X - q_[0], Y - q_[1] - 1) / (1.8 + 1.4 * lit)) * lit, 0, 1), BULB)
    # --- the bear
    def body():
        m = f.form(T((-10, -92), (-24, -84), (-33, -70), (-36, -56, 1), (-32.6, -56), (-33, -44, 1), (-28, -44), (-22, -34, 1), (-12, -32), (2, -29), (14, -28), (30, -31), (41, -40), (47, -39, 1), (45, -50), (50, -54, 1), (46.4, -64), (42, -86), (24, -98), (4, -98)), FUR, 15, .0, .10, 2, add=-.22 * np.clip(1 - np.abs(V + 56) / 9, 0, 1) * (U > -30)); tufts([(-20, -48, 8, .1), (-8, -40, 8, -.1), (6, -46, 8, 0), (20, -40, 8, .1), (34, -46, 8, -.3), (-26, -60, 7, .4), (12, -34, 7, 0), (30, -54, 7, -.2), (-4, -52, 7, .1), (40, -58, 6, -.5)], m=m); q = T1((47, -42)); f.orb(q[0], q[1], 6.4, 6, FUR, .02, line=FUR[0])
    def drum():
        b = p['drum']; Z = at(T1((-35 - .8 * b, -47 + 1.2 * b))[:2], r - .24 + .04 * b); f.limb([T1((-8, -80))[:2], T1((-24, -62))[:2], Z((8, -9))[0]], (1.6, 1.6, 1.6), LEATHER, .1, n=20)
        f.form(Z((-15, -8, 1), (15, -8, 1), (14.4, 10), (8, 13), (0, 14), (-8, 13), (-14.4, 10)), BLUE, 7, .04)
        for k in range(5): u = -12 + k * 6; f.stroke(Z((u - 3, -5), (u, 10 - abs(u) * .1), (u + 3, -5)), BRASS[3], .7)
        f.limb(Z((-15, 9), (0, 13.6), (15, 9)), (1.6, 1.8, 1.6), RED, .1, n=24); f.limb(Z((-15.4, -7), (0, -2.6), (15.4, -7)), (1.8, 2., 1.8), RED, .1, n=24); q = Z((0, -8))[0]; m = ball(q[0], q[1], 15.6, 4.6, r - .24)[0]; f.part(m, RED, .6); m = ball(q[0], q[1] - .4, 13.6, 3.4, r - .24)[0]; f.flat(m, CANVASS[4]); f.flat(m & (np.hypot((X - q[0] - 2) / 9, (Y - q[1] - 1.4) / 2.2) < 1), CANVASS[3])
        if b > .2: f.glow(np.where((np.abs(np.hypot((X - q[0]) / 8, (Y - q[1]) / 2) - 1) < .3) & m, .8 * b, 0), BULB)
    def head():
        hx_, hy_, hr = p['head']; H_ = about((-6, -88), hr, (hx_, hy_)); K = lambda *L: T(*[H_(q) for q in L]); j = p['jaw']; rr = r + hr; er = p['ear']
        q = K((-2, -112 + er))[0]; f.orb(q[0], q[1], 6.4, 6., FUR, -.12)
        # collar, with the last three links of what used to hold him
        f.form(K((8, -100), (10, -84), (2, -72), (-12, -70), (-20, -76), (-8, -82), (0, -100)), FUR, 7, -.10); f.limb(K((6, -102), (6, -86), (-4, -76), (-19, -74)), (3.2, 3.6, 3.6, 3.2), RED, .04, n=40); [f.orb(*K(z)[0], 1.3, 1.3, BRASS, .24) for z in ((5.4, -94), (3.4, -85), (-3, -78.4), (-11, -75.6))]
        q = K((-17, -73))[0]; ch = p['chain']; f.orb(q[0], q[1], 2.6, 2.6, BRASS, .1)
        for k in range(4): z = (q[0] + ch * k * .9 + math.sin(ch * .6) * k, q[1] + 4 + k * 4.4); d = np.hypot((X - z[0]) / (2.4 if k % 2 else 1.5), (Y - z[1]) / 2.9); f.part((d < 1), BRASS, .56); f.flat(d < .42, SOOT[0])
        # jaw, tongue, and all the teeth of the poster
        if j > .02:
            jw = about((-20, -86), -.52 * j); J = lambda *L: K(*[jw(q) for q in L]); f.form(J((-14, -90), (-20, -81), (-34, -79), (-44, -80), (-49.6, -83.6), (-47.6, -87.6), (-30, -88), (-16, -92)), FUR, 5, -.10); f.flat(ring([*K((-18, -89), (-34, -91), (-51, -90)), *J((-48, -86), (-34, -84.4), (-20, -85))]), GUM[0]); f.form([*J((-20, -87)), *K((-30, -88)), *J((-44, -88), (-46, -85.6), (-32, -84.6))], GUM, 2, .1); f.teeth(J((-48.4, -85.4))[0], J((-26, -84.6))[0], 8, -2.4 - 2.6 * j, FUR, .95, .9)
        hd = f.form(K((-2, -110), (-14, -115), (-25, -111), (-32, -105.6), (-42, -104), (-51, -103), (-56, -98), (-54.6, -90.8), (-46, -88.4), (-34, -87.6), (-25, -85.4), (-25.6, -80, 1), (-17, -81.6), (-14, -76.6, 1), (-6, -79), (0, -76, 1), (3, -84), (7, -89, 1), (4, -100)), FUR, 10, .15, .06, 4)
        if j > .02: f.teeth(K((-52, -90.6))[0], K((-25, -88))[0], 9, 2.8 + 2.6 * j, FUR, .98, .9)
        f.stroke(K((-54, -90.8), (-44, -88), (-32, -87.4), (-24.6, -89.6), (-21, -94)), FUR[0], .9); f.stroke(K((-24, -88), (-20.6, -92), (-20.6, -95.6)), FUR[0], .7)          # the smile goes on past where a smile ends
        f.form(K((-46.6, -104.4), (-52.6, -106), (-58.6, -102.6), (-58.4, -96.6), (-54, -93.6), (-49.6, -97)), SOOT, 3, -.10, line=SOOT[0]); f.stroke(K((-55, -103.4), (-51.6, -104.2)), SOOT[3], 1.1); q = K((-56.4, -97.4))[0]; f.flat(np.hypot(X - q[0], Y - q[1]) < 1.1, SOOT[0]); [f.flat(np.hypot(X - z[0], Y - z[1]) < .7, FUR[1]) for z in K((-47, -93.6), (-43, -92.4), (-46, -96.6))]
        tufts([(-8, -92, 7, .9), (-2, -98, 7, 1.), (-12, -84, 6, .5), (-18, -108, 6, -.3), (-30, -96, 5, .1)], m=hd)
        # eyes: wide open, like whoever cannot afford a mistake
        for u, v, z in ((-33.6, -104.4, 3.2), (-22.4, -103.6, 4.4)):
            q = K((u, v))[0]; m = np.hypot(X - q[0], (Y - q[1]) / 1.06) < z + 1.1; f.flat(m & hd | (m & (u < -30)), SOOT[0]); m = np.hypot(X - q[0], (Y - q[1]) / 1.06) < z; f.flat(m, FUR[4]); lx = p['look']; f.glow(np.where(m & (np.hypot(X - q[0] + .9 - lx, Y - q[1] - .3) < z * .62), .72, 0), BULB); f.flat(np.hypot(X - q[0] + 1.1 - lx, Y - q[1] - .3) < z * .30, SOOT[0])
            ld = m & ((Y - q[1]) * math.cos(rr) - (X - q[0]) * math.sin(rr) + (.34 * p['brow']) * (X - q[0]) * (1 if u > -30 else -1) < -z + 2 * z * p['lid']); f.flat(ld, FUR[2]); f.flat(grow(ld) & m & ~ld, SOOT[0])
        b = p['brow']; f.stroke(K((-38, -110 + 1.4 * b), (-33, -111.4 + b), (-30, -109 + 2.6 * b)), FUR[0], 1.1); f.stroke(K((-27, -109.4 + 2.6 * b), (-22, -112 + b), (-16, -110)), FUR[0], 1.2)
        q = K((-6, -111 + er))[0]; f.orb(q[0], q[1], 6.8, 6.4, FUR, .10, line=FUR[0]); f.orb(q[0] - 1, q[1] + 1.2, 3.4, 3.1, FUR, -.42, line=FUR[1]); f.stroke([(q[0] - 3, q[1] - 5), (q[0] + 1, q[1] - 5.8)], FUR[4], .7)
        # the muzzle he bit through: one strap still hangs
        f.stroke(K((-6, -100), (-16, -99), (-27, -95.6)), LEATHER[1], 1.2, hd); f.stroke(K((-6, -101), (-16, -100), (-26, -96.6)), LEATHER[3], .5, hd); q = K((-27.4, -95.6))[0]; f.limb([q, (q[0] - 1 + ch * .8, q[1] + 6), (q[0] + 1.4 * ch, q[1] + 12)], (1.4, 1.4, 1.), LEATHER, .1, n=16); f.slab([(q[0] - 2.2, q[1] - 2), (q[0] + 2, q[1] - 2), (q[0] + 2, q[1] + 2), (q[0] - 2.2, q[1] + 2)], BRASS, .7)
        ax, ay, ar = p['hat']
        if not p['hatab']: hat(at(K((-22 + ax, -113.6 + ay))[0], rr + ar - .20))
        f.K = K
    def hat(Z):
        f.form(Z((-6, 0), (-6.6, -14), (0, -15.4), (6.6, -14), (6, 0)), SOOT, 4, -.12); f.slab(Z((-6.2, -5), (6.2, -5), (6, -1), (-6, -1)), RED, .7, .4); f.limb(Z((-11, 0), (0, 1.4), (11, 0)), (1.3, 1.7, 1.3), SOOT, .0, n=24); f.stroke(Z((-3.6, -13), (-3.4, -6)), SOOT[3], .8)
    # --- in order: what is behind, the machine, him, his roof, his face
    if p['loose'] is not None: wheel(0, .05, (CX + p['loose'], GROUND - 12.5))
    if p['heap']:                                                   # there is no more number: there is a tent on the floor with a bear inside
        head(); tent(); Z = at((CX + p['x'] - 45, GROUND - 6), math.pi); f.form(Z((-10, -8), (5, -10), (13, -8), (17, -3), (17, 4), (12, 6), (-10, 6)), FUR, 6, .10); [f.stroke(Z((11, -5 + 4 * k_), (17, -4.6 + 3.8 * k_)), FUR[1], .75) for k_ in range(3)]; [f.form(Z((15.4, -6 + 3.8 * k_), (16.4, -3.4 + 3.8 * k_), (20, -4 + 3.9 * k_, 1)), SOOT, 1, .3) for k_ in range(3)]
    else:
        if p['bike']: wheel(27, -.1)
        a1, a2 = th, th + math.pi; leg((14, -44), a2, -.16, 1)
        if p['bike']: wheel(-31, 0.); frame_()
        arm((-14, -78), p['e2'], p['w2'], p['a2'], p['cl2'], -.13, p['held'][1], 1); body(); leg((12, -42), a1, .04, 0); drum()
        arm((-8, -76), p['e'], p['w'], p['a'], p['cl'], .05, p['held'][0], 0)
        if g < .4: tent(); head()
        else: head(); tent()
    [club(CX + q[0], min(GROUND - 4, GROUND + q[1]), q[2], int(q[3])) for q in p['clubs']]
    if p['hatab']: z = p['hatab']; hat(at((CX + z[0], GROUND + z[1]), z[2]))
    f.p = p; f.T = T; return f
def loop(t, x=0., up=0., out=0., spin=0., who=range(5)):            # a shower of five: up from the near paw, down on the far one. up: he sends them to the roof; out: they leave
    L = []
    for j in who:
        q = (t + j / 5) % 1.
        if q < .84: u = q / .84; c = (-98 + 34 * u, -72 - 72 * 4 * u * (1 - u), -1.3 - tau * 2 * u)
        else: u = (q - .84) / .16; c = (-64 - 34 * u, -72 + 5 * math.sin(math.pi * u), -1.3 - .6 * math.sin(math.pi * u))
        L.append((c[0] + x + out * 62 * math.sin(j * 2.5 + .8), c[1] - up * (23 + 6 * (j % 3)) - (up > 0) * max(0, c[1] + 110) * min(1, up) + out * 22 * math.cos(j * 1.9), c[2] - spin * (1 + .2 * (j % 2)), j))
    return tuple(L)
def idle(i):
    t, b, l, l2, l3 = sway(i); x = 5 * l; k = math.cos(tau * 5 * t); k2 = math.cos(tau * 5 * (t - .04))
    return figure(t=t, x=x, r=.035 * l2, ped=.6 + x / 9, wheel=.6 + x / 12.5, sq=1 + .008 * b, clubs=loop(t, x), e=(-40, -54 - .8 * k), w=(-74, -60 - 3 * k), a=-2.3 - .12 * k, e2=(-36, -56 + .6 * k2), w2=(-60, -56 + 2.4 * k2), a2=-2. + .1 * k2, head=(5 - .5 * l2, -1 - .5 * k2 * .6, .05 * l3 + .03), look=-.3 * k, jaw=.34 + .05 * l3, lid={15: .5, 16: 1., 17: .5}.get(i, .1), chain=1.1 * l3, tent=(.5 * b, -3.4 * l3), flag=tau * 2 * t, run=2 * t, ear={6: 1.4, 7: -.6}.get(i, 0.), seen={3: .5, 4: .15, 5: .5}.get(i, .9))
AT = steps(BASE, None, dict(x=5, r=.03, sq=.95, ped=1.1, wheel=1., head=(4, 2, -.05), jaw=.2, brow=.7, e=(-40, -50), w=(-68, -46), a=-2.4, e2=(-36, -58), w2=(-62, -66), a2=-1.9, up=.5, spin=1., chain=-1, tent=(0, 2)), dict(x=12, r=.17, sq=1., ped=1.9, wheel=1.6, head=(6, -2, .02), jaw=.6, brow=1.2, e=(-36, -92), w=(-54, -122), a=-1.8, cl=.6, e2=(-34, -54), w2=(-52, -40), a2=2.6, up=1.1, spin=3., chain=-3, tent=(1, 5), flag=1.), dict(x=17, r=.28, ped=2.2, wheel=2., head=(6, -2, .06), jaw=.8, brow=1.5, e=(-28, -102), w=(-46, -136), a=-1.5, cl=1., w2=(-50, -38), up=1.5, spin=5., chain=-4, tent=(1.5, 8), flag=2.),
    dict(x=-14, r=.02, ped=3.6, wheel=-.4, head=(2, 0, -.06), jaw=1.1, e=(-54, -92), w=(-92, -104), a=-2.7, cl=1.2, e2=(-20, -58), w2=(-32, -44), up=1.7, spin=7., chain=5, tent=(2, -9), flag=3.4, bulbs=1.), dict(x=-28, r=-.16, sq=.95, ped=4.4, wheel=-1.6, head=(1, 3, -.10), jaw=1.3, e=(-58, -62), w=(-96, -40), a=2.7, cl=1.4, up=1.6, spin=9., chain=6, tent=(2.5, -12), flag=4.4, bulbs=1.2), dict(x=-28, r=-.13, sq=.97, jaw=1., w=(-95, -38), cl=1.2, up=1.4, spin=11., chain=2, tent=(1, -5), flag=5.2),
    dict(x=-18, r=-.05, sq=1., ped=3., wheel=-.8, head=(4, -1, .04), jaw=.6, brow=.4, e=(-50, -56), w=(-84, -56), a=-2.8, cl=.4, e2=(-32, -58), w2=(-54, -54), a2=-2.2, up=1., spin=12., chain=-3, tent=(0, 4), flag=6., bulbs=.9), dict(x=-8, r=.02, ped=1.6, wheel=0., head=(5, -2, .10), jaw=.4, brow=0., look=-.6, e=(-42, -54), w=(-76, -62), a=-2.3, cl=0., e2=BASE['e2'], w2=BASE['w2'], a2=-2., up=.5, spin=12.5, chain=2, tent=(0, 2), bulbs=.8), dict(x=-2, r=.01, ped=.8, wheel=.4, head=(5, -1, .05), jaw=.34, up=.12, spin=12.566, w=(-74, -61), chain=-1, tent=(0, -1)))
def act(p, t=0.):                                                   # the clubs follow the number he is doing
    p = dict(p); up, out, spin, who = (p.pop(k, d) for k, d in (('up', 0.), ('out', 0.), ('spin', 0.), ('who', range(5)))); p['clubs'] = loop(0., p.get('x', 0.) if out < 1 and up <= .9 else 0., up, out, spin, who); return figure(**p)
def attack(i):
    if i == 0: return idle(0)
    f = act({**AT[i], 't': i / 10, 'run': i * .35})
    if i in (4, 5):
        l, m = f.light.copy(), f.lit.copy(); [sweep(f, CX - 62, GROUND - 74, 84 - 11 * k, (4.7, 4.0)[i - 4], (3.3, 2.35)[i - 4], 7, (1., .85)[i - 4], BULB) for k in range(3)]; q = f.solid; f.light[q] = l[q]; f.lit[q] = m[q]
    if i in (5, 6): f.glow(blast(CX - 142, GROUND - 14, 25 + 6 * (i - 5), 1.15 - .5 * (i - 5), 3, .8) * (~f.solid), BULB); dust(f, CX - 138, GROUND - 1, 8, 28 + 10 * (i - 5), 1.1 - .4 * (i - 5), 3, FUR[1:], .4)
    return f
HI, LO = 1.25, 2.25                                                  # the turn of a paw with the stick up and with the stick down on the drum
ST = dict(held=(1, 1), who=(2, 3, 4), up=1.7)
CT = steps(BASE, None, dict(ST, up=.8, spin=2., r=.01, x=2, head=(6, 0, .02), jaw=.1, e=(-42, -56), w=(-74, -66), a=1., e2=(-36, -60), w2=(-66, -70), a2=1., tent=(0, 1)), dict(ST, spin=4., x=0, sq=.97, head=(6, 1, .02), jaw=.0, brow=.8, look=-.4, e=(-46, -62), w=(-78, -82), a=HI, e2=(-36, -52), w2=(-56, -56), a2=LO, drum=.5, bulbs=.3, tent=(.6, 0)), dict(spin=5., e=(-42, -52), w=(-61, -56), a=LO, e2=(-40, -60), w2=(-72, -82), a2=HI, drum=.6, bulbs=.4, head=(6, 2, .04), sq=.96), dict(spin=6., e=(-46, -62), w=(-79, -84), a=HI, e2=(-36, -52), w2=(-56, -56), a2=LO, bulbs=.6, drum=.7, head=(6, 1, .02), tent=(1.2, 0)), dict(spin=7., e=(-42, -52), w=(-61, -56), a=LO, e2=(-40, -60), w2=(-72, -84), a2=HI, bulbs=.8, drum=.8, head=(6, 2, .05), sq=.95),
    dict(spin=8., sq=1.03, r=.05, head=(7, -4, .16), jaw=.7, brow=-.4, look=0., e=(-54, -74), w=(-90, -104), a=.5, e2=(-46, -78), w2=(-76, -118), a2=.6, drum=0., bulbs=1.1, tent=(2, 3), chain=-3), dict(spin=9., sq=.90, r=-.02, head=(5, 2, .02), jaw=1.1, brow=1., e=(-42, -52), w=(-62, -56), a=LO + .1, e2=(-36, -50), w2=(-54, -54), a2=LO + .1, drum=1.3, bulbs=1.5, tent=(6, -2), chain=5), dict(spin=10., sq=1.02, r=.03, head=(7, -4, .14), jaw=1.2, brow=-.6, e=(-54, -68), w=(-94, -84), a=-.2, e2=(-46, -76), w2=(-80, -114), a2=.4, drum=.5, bulbs=1.3, tent=(4, 2), chain=-2), dict(spin=11., up=1.2, sq=1., head=(6, -2, .10), jaw=.7, e=(-48, -60), w=(-86, -74), a=-.8, e2=(-40, -60), w2=(-74, -72), a2=-.6, bulbs=1., drum=0., tent=(2, 1)), dict(BASE, up=.35, spin=12.2, x=1, head=(5, -2, .06), w=(-74, -63), w2=(-60, -60), tent=(.5, -.6)), None)
def cast(i):
    if i in (0, 11): return idle(0)
    f = act({**CT[i], 't': i / 12, 'run': i * .33, 'flag': i * .9, 'ped': .6})
    if i in (7, 8):                                                 # the last beat of the roll can be seen
        for k in range(3): R_ = 34 + 25 * k + 20 * (i - 7); d = np.hypot(X - CX + 40, (Y - GROUND + 58) / .9); an = np.arctan2(Y - GROUND + 58, X - CX + 40); f.glow(np.where(np.abs(d - R_ - 3 * np.sin(an * 12 + k)) < 1.9 - .4 * k, (.95 - .2 * k) * (1.1 - .4 * (i - 7)), 0) * (~f.solid), BULB)
    if 2 <= i <= 6: [f.glow(np.where(np.abs(np.hypot(X - CX + 40, (Y - GROUND + 58) / .9) - 30 - 9 * k - 5 * (i % 2)) < .8, .34 - .06 * k, 0) * (np.abs(np.sin(np.arctan2(Y - GROUND + 58, X - CX + 40) * 5)) > .5) * (~f.solid), BULB) for k in range(2)]
    if i >= 6: sparks(f, [(CX - 20 + 100 * math.cos(j * 2.4 + i), GROUND - 96 + 74 * math.sin(j * 1.7 + i * .6), 1.2) for j in range(12)], BULB)
    return f
TUCK = dict(fly=1., head=(4, 9, -.34), lid=1., jaw=.1, e=(-36, -52), w=(-46, -36), a=1.6, e2=(-32, -48), w2=(-40, -28), a2=1.4, tent=(-5, -3), sq=.90)
HV = steps(BASE, None, dict(x=8, sq=.97, ped=1.4, wheel=1.4, head=(5, -3, .10), jaw=.5, up=.5, spin=1., chain=-1, tent=(0, 2)), dict(x=20, r=.05, sq=.88, ped=2.6, wheel=2.6, head=(5, 4, -.10), jaw=.05, brow=1.2, lid=.4, e=(-40, -44), w=(-62, -34), a=2.6, e2=(-36, -44), w2=(-54, -28), a2=2.6, up=1.1, spin=3., tent=(4, 0), bulbs=.4), dict(x=24, r=.09, sq=.82, ped=3., wheel=3., head=(5, 6, -.14), brow=1.5, lid=.5, up=1.5, spin=4., tent=(6, 2), bulbs=.3), dict(x=10, r=-.10, y=30, fly=1., sq=1.10, ped=4., head=(5, -4, .16), jaw=1.2, lid=0., brow=-.5, e=(-44, -92), w=(-66, -122), a=-1.6, cl=.5, e2=(-34, -94), w2=(-46, -126), a2=-1.4, tent=(-4, -9), out=.2, up=1.2, spin=6., bulbs=1., chain=5),
    dict(TUCK, x=2, y=54, r=-1.5, out=1., up=.9, cl=0.), dict(x=-10, y=68, r=-3.5, out=1.3), dict(x=-24, y=74, r=-6.0, spin=9.), dict(x=-38, y=72, r=-8.9, spin=11.), dict(x=-50, y=60, r=-12.1, out=1.4, spin=13.), dict(x=-62, y=40, r=-15.9, spin=15.), dict(fly=0., x=-72, y=0, r=0., sq=.70, ped=.6, head=(3, 7, -.08), lid=0., jaw=1.3, brow=1.2, e=(-46, -66), w=(-84, -74), a=-2.8, cl=1., e2=(-36, -80), w2=(-60, -104), a2=-1.9, tent=(15, 0), bulbs=1.5, out=1.5, up=.6, spin=17., chain=6), dict(sq=.82, jaw=1., tent=(8, 0), out=1.3, up=.3, spin=18., bulbs=1.2, chain=2),
    dict(sq=1.05, x=-66, r=.05, y=6, head=(5, -5, .16), jaw=.8, brow=-.5, w=(-82, -92), a=-2.2, cl=.3, tent=(-2, 2), out=.4, up=.9, spin=18.6, bulbs=1.), dict(x=-36, y=0, r=.06, sq=.98, ped=3., wheel=2., head=(5, -2, .10), jaw=.5, brow=0., cl=0., w=(-76, -66), a=-2.3, e=(-41, -55), e2=(-36, -58), w2=(-60, -62), a2=-2., tent=(1, 4), out=.12, up=.6, bulbs=.9, chain=-3), dict(x=-10, r=.03, sq=1., ped=1.4, wheel=1., head=(5, -1, .05), jaw=.38, tent=(0, 2), out=0., up=.2, spin=18.85, w=(-74, -61), w2=(-60, -57), bulbs=.8, chain=1))
def heavy(i):
    if i == 0: return idle(0)
    f = act({**HV[i], 't': i / 16, 'run': i * .4, 'flag': i * 1.1})
    if 5 <= i <= 10:                                                # three turns: you can count them
        l, m = f.light.copy(), f.lit.copy(); x, y, r = HV[i]['x'], HV[i]['y'], HV[i]['r']; [sweep(f, CX + x, GROUND - y - 56, 92 - 8 * k, (r + 1.9 + k * 2.1) % tau + tau, (r + .1 + k * 2.1) % tau + tau if (r + .1 + k * 2.1) % tau < (r + 1.9 + k * 2.1) % tau else (r + .1 + k * 2.1) % tau, 6, .85, BULB) for k in range(3)]; q = f.solid; f.light[q] = l[q]; f.lit[q] = m[q]
    if i in (11, 12):
        k = i - 11; f.smoke([(CX - 74 + sd * (48 + 14 * j + 14 * k), GROUND - 4 - 14 * abs(math.sin(j * 1.9 + 1)) * (1 + .4 * k), (15 - 2.1 * j) * (1.1, .8)[k], 1.1) for sd in (-1, 1) for j in range(6)], FUR[1:], seed=5)
        for j in range(15): a = math.pi * (1.02 + .96 * j / 14); r0, r1 = 62 + 12 * k, (112 + 18 * (j % 3)) * (1 + .12 * k); c, s = math.cos(a), math.sin(a) * .86; f.glow(tube([(CX - 74 + c * r0, GROUND - 8 + s * r0), (CX - 74 + c * (r0 + r1) / 2, GROUND - 8 + s * (r0 + r1) / 2), (CX - 74 + c * r1, GROUND - 8 + s * r1)], (.4, 3. - 1.2 * k, .3), 24)[0] * (1.05 - .45 * k) * (~f.solid), BULB)
        f.glow(np.where(np.hypot((X - CX + 74) / (98 + 16 * k), (Y - GROUND) / 10) < 1, 1. - .4 * k, 0) * (~f.solid), BULB)
    return f
HT = steps(BASE, dict(x=9, r=.17, ped=1.6, wheel=1.2, head=(8, -4, .20), jaw=1., lid=0., brow=-1.2, look=.8, e=(-42, -72), w=(-70, -96), a=-1.8, e2=(-32, -80), w2=(-48, -106), a2=-1.4, hat=(-1, -8, -.4), chain=-5, tent=(3, 8), out=.45, spin=1., bulbs=.4, flag=1.), dict(x=17, r=.30, ped=2.6, wheel=2., head=(10, -5, .30), jaw=1.3, w=(-62, -108), w2=(-42, -116), hat=(-3, -17, -.9), chain=-7, tent=(5, 13), out=.95, spin=2.4, bulbs=.2, flag=2.), dict(x=12, r=.08, ped=1.8, wheel=1.4, head=(6, -2, .08), jaw=.7, look=0., e=(-44, -58), w=(-76, -72), a=-2.2, e2=(-36, -62), w2=(-62, -72), a2=-2., hat=(-2, -10, -.4), chain=3, tent=(1, -6), out=.55, spin=3.8, up=.8, bulbs=.9, flag=3.), dict(x=5, r=-.10, ped=.9, wheel=.8, head=(4, 0, -.04), jaw=.3, brow=.8, w=(-76, -56), w2=(-64, -60), hat=(0, -2, .1), chain=4, tent=(0, -5), out=.25, spin=5., up=.5, bulbs=.6), dict(x=1, r=.035, ped=.6, wheel=.6, head=(5, -1, .06), jaw=.36, brow=.3, w=(-74, -61), e=BASE['e'], a=-2.3, e2=BASE['e2'], w2=(-60, -57), hat=(0, 0, 0), chain=-1.5, tent=(0, 2), out=.14, spin=6., up=.1, bulbs=.8), None)
def hurt(i): return idle(0) if i == 6 else act({**HT[i], 't': i / 12, 'run': i * .3})
def rain(k): return tuple((-86 + 22 * j + 10 * math.sin(j * 2.2) * (1 + .4 * k), min(-4., -150 - 16 * (j % 3) + 30 * k - 4 * j) if -150 - 16 * (j % 3) + 30 * k - 4 * j < -4 else -4., (j * 1.4 + k * 1.3) if -150 - 16 * (j % 3) + 30 * k - 4 * j < -4 else (0. if j % 2 else math.pi), j) for j in range(5))
SIT = dict(bike=1, bk=(34., 24., .12), y=-27., legs=((-33., -32.), (-28., -30.)))
#  a circus does not die: it closes. The canvas comes down on the last artist
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(x=8, r=-.16, ped=3., wheel=1.2, head=(4, 0, -.06), jaw=.9, lid=0., brow=-1.2, e=(-46, -80), w=(-80, -98), a=-2.2, e2=(-30, -86), w2=(-38, -118), a2=-1.4, hat=(-1, -7, .3), chain=5, tent=(1, -9), bulbs=.8, flag=3.), dict(x=10, r=.20, ped=1., wheel=2., head=(7, -2, .14), w=(-60, -104), a=-1.7, w2=(-44, -96), hat=(-2, -12, -.4), chain=-5, tent=(2, 10), bulbs=.5), dict(x=8, r=-.05, sq=.93, head=(5, 5, -.12), jaw=.5, lid=.55, brow=-.6, e=(-42, -54), w=(-66, -46), a=2.4, e2=(-36, -54), w2=(-56, -40), a2=2.4, hat=(-3, -19, -.8), chain=2, tent=(3, -4), bulbs=.35, look=.6),
    dict(x=4, r=.06, sq=.86, fly=1., bike=0, loose=44., y=-30., legs=((-30., -32.), (-24., -30.)), head=(5, 2, .08), jaw=.8, lid=.3, e=(-40, -62), w=(-66, -80), a=-2.2, e2=(-34, -60), w2=(-52, -72), a2=-1.8, hat=(-4, -14, -1.3), tent=(8, 4), fall=.12, bulbs=.3), dict(r=.0, sq=.88, head=(5, 4, -.06), jaw=.3, lid=.5, e=(-38, -50), w=(-58, -42), a=2.5, e2=(-34, -50), w2=(-50, -40), a2=2.5, hat=(-1, 0, -.2), tent=(4, 0), fall=.35, loose=62., seen=0., bulbs=.25), dict(heap=1, fly=1, y=0, x=0, sq=1.06, r=0., fall=.86, head=(-12, 76, .02), jaw=.1, lid=.8, hatab=(5, -78, .3), loose=80., tent=(0, 0), legs=None, bulbs=.2), dict(sq=.94, fall=1., head=(-12, 77, 0.), lid=1.05, jaw=0., hatab=(6, -61, -.12), loose=93., bulbs=.12), dict(sq=1.02, hatab=(6, -66, .05), loose=100., bulbs=.08), dict(sq=1., hatab=(6, -65, -.05), loose=103., bulbs=0.))
def death(i):
    p = dict(DT[min(i, len(DT) - 1)])
    if i < 2: f = act({**p, 't': i / 12, 'run': i * .3})
    else: f = figure(**{**{k: v for k, v in p.items() if k not in ('up', 'out', 'spin', 'who')}, 't': min(i, 11) / 12, 'run': i * .2, 'flag': (i * .9 if i < 8 else 7.), 'clubs': rain(i - 2.)})
    if i in (5, 6, 8, 9): k = {5: .8, 6: .5, 8: 1.1, 9: .6}[i]; f.smoke([(CX + sd * (50 + 12 * j + 8 * (i in (6, 9))), GROUND - 3 - 8 * abs(math.sin(j * 1.9 + 1)), (11 - 1.9 * j) * k, 1.05) for sd in (-1, 1) for j in range(5)], FUR[1:], seed=5)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 16), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[11]); VOICE, HEAVY_VOICE, LIGHT, BITS = 'walrus', 'oldwinter_heavy', BULB, FUR
