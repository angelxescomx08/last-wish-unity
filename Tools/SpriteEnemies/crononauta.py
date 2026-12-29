"""Crononauta Perdido: he pedals the hands of a clock and he has been late since before there were clocks. The bump and the plasters are from last time, when you won."""
import kit; CANVAS = (384, 214, 224, 188); kit.canvas(*CANVAS)
from kit import *
COPPER = ramp('260c14', '5e2218', 'a4481e', 'e2823a', 'ffc684'); DIAL = ramp('6a5870', 'b8a69c', 'ecdcb8', 'fffaea'); BEARD = ramp('4c5478', '8c98b8', 'c8d2e0', 'f2f6fa', 'ffffff'); COAT = ramp('121230', '282e5e', '465692', '768ac4', 'b4c8ec')
SKIN = ramp('4a1c28', '98503c', 'dc9068', 'ffcc9c'); CREST = ramp('4c0820', 'a01a30', 'e8403c', 'ff9068'); HIDE = ramp('1c1014', '44281e', '7c4c2c', 'b87e46'); OCHRE = ramp('4c2c10', '946222', 'd8a440', 'fce494'); TIME = ramp('06071c', '121a4a', '20489a', '3c94d0')
PALETTE = COPPER + DIAL + BEARD + COAT + SKIN + CREST + HIDE + OCHRE + TIME
LIGHT = ramp('1c56b4', '32b0ec', '9cf0f4', 'f4fffa', 'ffffff'); PAST = ramp('6a3414', 'b86a28', 'f0b858', 'fff0c0', 'ffffff')
HUB, REAR, SEAT = (-13., -34.), (41., -11.), (6., -71.)
#  x, y, r, pv: the machine: where, how it is tipped (+ the front wheel goes up) and round what point; wa: how far the wheel has turned; ca: where the long hand points, and the near foot with it; lean, hop: the rider on his saddle; hd: his head (place, turn)
#  e, h: near elbow and hand; e2, h2: the far ones; beard: its five points, from the chin to the tip; jaw; eyes; ship: the wheel, the hind wheel and the rider when they no longer travel together; pages: leaves of the calendar
BASE = dict(x=0., y=0., r=0., pv=(41., 0.), wa=0., ca=2.5, lean=0., hop=(0., 0.), hd=(0., 0., 0.), e=(-7., -83.), h=(-20., -79.), e2=(-16., -86.), h2=(-24., -80.), beard=((-15., -93.), (-2., -84.), (15., -90.), (36., -84.), (55., -92.), (72., -85.)), jaw=.15, eyes=1., brow=0., t=0., lever=0., watch=0, seat=1, foot=None, wheel=None, rear=None, frame=1, pages=(), crack=0, tail=0., spin=1., lens=0., burn=.9, fr=None, heap=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); t = p['t']; tn = about(p['pv'], p['r'], (p['x'], -p['y'])); T = lambda q: (lambda z: (CX + z[0], min(GROUND + .5, GROUND + z[1])) + tuple(q[2:]))(tn(q)); P = lambda *L: [T(q) for q in L]
    rd = about(SEAT, p['lean'], p['hop']); R = lambda *L: P(*[rd(q) for q in L]); hs = 1.2; hh = about((-4, -95), p['hd'][2], (p['hd'][0] - 2, p['hd'][1] + 1), hs); K = lambda *L: R(*[hh(q) for q in L]); turn = p['r'] + p['lean'] + p['hd'][2]
    def page(x, y, a, z=1.):                                      # a day torn off
        c, s = math.cos(a), math.sin(a); g = lambda *L: [(CX + x + (u * c - v * s) * z, min(GROUND + .4, GROUND + y + (u * s + v * c) * z)) for u, v in L]; m = f.slab(g((-4.4, -5), (4.4, -5), (4.4, 5), (-4.4, 5)), DIAL, .92, .2, line=HIDE[0]); f.flat(poly(g((-4.4, -5), (4.4, -5), (4.4, -2.4), (-4.4, -2.4))) & m, CREST[2]); f.stroke(g((-1.6, .4), (1.4, -.4), (-.6, 3.6)), HIDE[0], .6, inside=m)
    for q in p['pages']: page(*q)
    def disc(c, R_, a, fl=1., big=True):                          # the wheel is a clock: tyre, hours, and inside it nothing but time
        x, y = c; dx, dy = X - x, (Y - y) / fl; d = np.hypot(dx, dy); an = np.arctan2(dy, dx) - a; g = Y < GROUND + .4; e = 5. if big else 2.8; side = (dx * LX + dy * LY) / R_; m = (d < R_) & g; f.part(m, HIDE, .42 + .5 * side * np.where(d > R_ - e * .4, 1, -.6) + .18 * (np.sin(an * (44 if big else 16)) > .3) * (d > R_ - 1.8))
        m = (d < R_ - e * .55) & g; f.ink(m, COPPER, .52 + .55 * side * np.where(d > R_ - e * .9, 1, -1)); m = (d < R_ - e) & g; f.flat(m, HIDE[0]); m = (d < R_ - e - .9) & g; f.ink(m, DIAL, .74 + .42 * side)
        w = (an + tau / 24) % (tau / 12) - tau / 24; h = np.round(an / (tau / 12)) % 12
        if big:
            f.flat(m & (np.abs(w) * d < np.where(h % 3 == 0, 1.5, .75)) & (d < R_ - e - 2) & (d > R_ - e - np.where(h % 3 == 0, 7.4, 6.4)), HIDE[0]); r3 = R_ - e - 8.4; f.flat((d < r3 + 1.6) & g, COPPER[1]); f.flat((d < r3 + .6) & g & (side > .05), COPPER[3]); m = (d < r3) & g
            sw = np.sin(np.arctan2(dy, dx) * 3 + 5.4 * np.log(np.maximum(d, 1)) * p['spin'] + tau * t); f.ink(m, TIME, .38 + .44 * sw * (d / r3) ** .5 + .22 * (noise(dx * .5 + 90, dy * .5 + 40, 3) - .5) + .2 * (1 - d / r3), .7); st = noise(np.floor(dx) * 3.7 + 300, np.floor(dy) * 3.1 + 200, 12); f.flat(m & (st > .955), DIAL[3])
            q = (an + tau / 16) % (tau / 8) - tau / 16; f.flat(m & (np.abs(q) * d < .62) & (d > 4), COPPER[3]); f.flat(m & (np.abs(q - .8 / np.maximum(d, 1)) * d < .35) & (d > 4) & (BAYER < .5), COPPER[1])
        else: f.flat(m & (np.abs(w) * d < .7) & (h % 3 == 0) & (d > R_ - e - 3), HIDE[0]); f.stroke([(x, y), (x + math.cos(-tau * t * 3 + a) * 5.6, y + math.sin(-tau * t * 3 + a) * 5.6 * fl)], CREST[2], .7); f.orb(x, y, 1.8, 1.8, COPPER, .2)
    # beard, first the part that goes behind everything
    B = R(*p['beard'])
    def flow(a, b, wd, lo=0.):                                    # locks that cross each other, never one smooth thing
        for off, ph, l in ((-.62, 0., .02), (.66, 2.1, -.10), (.02, 4.2, .08)):
            L = []
            for k in range(12):
                u = a + (b - a) * k / 11; q, q2 = curve(B, max(0, u - .02)), curve(B, min(1, u + .02)); z = math.hypot(*(q2 - q)) or 1; w = float(np.interp(k / 11, np.linspace(0, 1, len(wd)), wd)); g = w * (off + .30 * math.sin(u * 13 + ph)); c_ = curve(B, u); L.append((c_[0] - (q2[1] - q[1]) / z * g, c_[1] + (q2[0] - q[0]) / z * g))
            f.limb(L, tuple(max(.5, x * .60) for x in wd), BEARD, .08 + lo + l, lambda u, dd: .16 * np.sin(u * 24 + ph + dd * 5) - .05, n=70, line=BEARD[0])
    # hind wheel and back bone
    rx_, ry_, ra, rf = p['rear'] or T(REAR)[:2] + (p['wa'] * 3, 1.)
    if p['rear']: rx_, ry_ = CX + rx_, GROUND + ry_
    disc((rx_, ry_), 11.4, ra, rf, False)
    def bone():
        P = (lambda *L: [T(q) for q in L]) if not p['fr'] else (lambda *L: [(CX + z[0], min(GROUND + .5, GROUND + z[1])) + tuple(z[2:]) for z in map(about((24, -50), p['fr'][2], p['fr'][:2]), L)]); A = P((-10, -73), (6, -74), (24, -62), (35, -38), (41, -11)); f.limb(A, (3.2, 3.2, 3., 2.6, 2.4), COPPER, .06, n=70); q = A[-1]; f.orb(q[0], q[1], 3.2, 3.2, OCHRE, .1)
        for u in (.3, .62, .8): a, b = curve(A, u), curve(A, u + .02); z = math.atan2(b[1] - a[1], b[0] - a[0]); f.stroke([(a[0] - math.sin(z) * 3, a[1] + math.cos(z) * 3), (a[0] + math.sin(z) * 3, a[1] - math.cos(z) * 3)], OCHRE[2], .9)
        # his whole life, in a suitcase strapped behind
        c = about((30, -58), -.06 + .05 * p['tail']); C = lambda *L: P(*[c(q) for q in L]); f.form(C((19, -71, 1), (43, -69, 1), (43, -52, 1), (19, -54, 1)), HIDE, 5, .16, .1); f.stroke(C((19, -65), (43, -63)), HIDE[0], .8); f.stroke(C((19.6, -70), (42.6, -68)), HIDE[3], .6)
        for u in (24, 37): f.slab(C((u, -71), (u + 2.6, -70.8), (u + 2.6, -53), (u, -53.4)), OCHRE, .55)
        q = C((31, -58))[0]; f.orb(q[0], q[1], 3.2, 3.2, DIAL, .1); f.stroke([(q[0], q[1] - 2), q, (q[0] + 1.6, q[1] + .6)], HIDE[0], .5); f.slab(C((28.6, -69), (35, -68.6), (34.6, -64.8), (28.4, -65.2)), CREST, .7); f.limb(C((27, -70), (28, -74), (34, -73.6), (35, -69.6)), (1., 1.1, 1.), HIDE, .1, n=20)
    def machine():
        wx, wy, wa, wf = p['wheel'] or T(HUB)[:2] + (p['wa'] + p['r'], 1.)
        if p['wheel']: wx, wy = CX + wx, GROUND + wy
        disc((wx, wy), 34., wa, wf); return wx, wy, wf
    if not p['frame']: bone(); machine()
    flow(.38, 1., (8.4, 9., 8.4, 6.6, 4., 6.4, 4., .5)); q = curve(B, .80); f.orb(q[0], q[1], 2.2, 5., CREST, .1, .2); f.form([(q[0], q[1] - 3), (q[0] + 5, q[1] - 9), (q[0] - 5, q[1] - 9)], CREST, 2, .1)
    if p['frame']:
        # the far leg, behind the wheel; then the wheel
        a2 = p['ca'] + math.pi; q2 = (HUB[0] + math.cos(a2) * 13, HUB[1] + math.sin(a2) * 13)
        if p['seat']: s0, k0 = R((2, -74))[0], P(((SEAT[0] + q2[0]) / 2 - 15, (SEAT[1] + q2[1]) / 2 - 9))[0]; f.limb([s0, k0, P((q2[0] + 1, q2[1] - 6))[0]], (6.6, 5., 3.4), OCHRE, -.22, n=30)
        bone(); wx, wy, wf = machine()
    else: wx, wy, wf = (0, 0, 0)
    def hand(a, L_, w, tail=5):                                   # hour and minute: the cranks he pedals
        x, y = P(HUB)[0]; a += p['r']; c, s = math.cos(a), math.sin(a); f.form([(x - c * tail, y - s * tail), (x - s * w * .6 + c * 2, y + c * w * .6 + s * 2), (x + c * L_ * .55 - s * w, y + s * L_ * .55 + c * w), (x + c * L_, y + s * L_, 1), (x + c * L_ * .55 + s * w, y + s * L_ * .55 - c * w), (x + s * w * .6 + c * 2, y - c * w * .6 + s * 2)], OCHRE, 2, .16, line=HIDE[0])
    if p['frame']:
        hand(p['ca'] + math.pi, 13, 2.2); f.limb(P((-10, -74), (-13, -55), HUB), (3.4, 2.6, 2.2), COPPER, .12, n=40); hand(p['ca'], 24, 3.4); x, y = P(HUB)[0]; f.orb(x, y, 5., 5., COPPER, .1); f.flat(np.hypot(X - x, Y - y) < 3., TIME[0]); f.glow(np.clip(1.2 - np.hypot(X - x + .4, Y - y + .4) / 2.8, 0, 1) * (.8 + .2 * math.sin(tau * t * 2)), LIGHT)
        # head of the machine: lamp, bell, lever
        f.limb(P((-10, -72), (-12, -79)), (2.6, 2.2), COPPER, .1, n=14); L = P((-15, -72), (-22, -73.6), (-24, -68), (-22, -63), (-15, -65)); f.form(L, OCHRE, 3, .08); x, y = P((-22.6, -68.4))[0]; f.orb(x, y, 2.6, 4.6, TIME, .1, p['r']); f.glow(np.clip(1.25 - np.hypot((X - x) / 2.8, (Y - y) / 5), 0, 1) * (np.hypot((X - x) / 2.4, (Y - y) / 4.4) < 1), LIGHT)
        lv = -.5 + 1.5 * p['lever']; x, y = P((-6, -74))[0]; a = lv + p['r']; f.limb([(x, y), (x + math.sin(a) * 15, y - math.cos(a) * 15)], (1.5, 1.2), COPPER, .1, n=16); f.orb(x + math.sin(a) * 16, y - math.cos(a) * 16, 2.8, 2.8, CREST, .16)
    # the rider: far arm, tails of the coat, breeches, coat
    far = lambda: (f.limb(R((-6, -92), p['e2'], p['h2']), (5., 4.4, 3.4), COAT, -.18, n=30), f.orb(*R(p['h2'])[0], 3.4, 3.2, HIDE, .04))
    if p['foot']: a, b, c_, d_ = p['foot']; f.limb(R((8, -74), (c_ + 9, d_ - 2), (a + 9, b - 1)), (6.6, 5., 3.2), OCHRE, -.22, n=30); f.orb(*R((a + 5, b - 1.4))[0], 6., 3.4, HIDE, -.08)
    far(); tl = p['tail']; f.form(R((6, -80), (13, -77), (22 + 3 * tl, -69 - 3 * tl), (27 + 5 * tl, -58 - 5 * tl, 1), (19 + 4 * tl, -61 - 3 * tl), (17 + 4 * tl, -55 - 4 * tl, 1), (8, -66)), COAT, 5, -.12)
    if p['frame']: f.form(P((-3, -73), (3, -76.4), (13, -76.6), (17, -73), (12, -69.6), (2, -69.4)), HIDE, 3, .06)
    ft = p['foot'] or (HUB[0] + math.cos(p['ca']) * 20, HUB[1] + math.sin(p['ca']) * 20 - 3.); s0, F_ = R((5, -74))[0], T(ft); kn = P(((SEAT[0] + ft[0]) / 2 - 17 + .10 * abs(ft[0] + 10), (SEAT[1] + ft[1]) / 2 - 12 + .12 * (ft[1] + 34)))[0] if not p['foot'] else R(p['foot'][2:4])[0]
    if p['foot']: F_ = R(p['foot'][:2])[0]
    d1, d2 = (kn[0] - s0[0], kn[1] - s0[1]), (F_[0] - kn[0], F_[1] - kn[1]); u1, u2 = math.hypot(*d1) or 1, math.hypot(*d2) or 1; n1, n2 = (-d1[1] / u1, d1[0] / u1), (-d2[1] / u2, d2[0] / u2); o = lambda a, n, k: (a[0] + n[0] * k, a[1] + n[1] * k); md = ((s0[0] + kn[0]) / 2, (s0[1] + kn[1]) / 2); cf = (kn[0] + d2[0] * .34, kn[1] + d2[1] * .34)
    f.limb([kn, ((kn[0] + F_[0]) / 2 + n2[0] * -1.4, (kn[1] + F_[1]) / 2 - n2[1] * 1.4), (F_[0], F_[1] - 2)], (4., 4., 2.8), CREST, .04, lambda u, dd: -.34 * (np.sin(u * 26) > .1), n=30)
    f.form([o(s0, n1, 7), o(md, n1, 7.2), o(kn, n1, 5), o(cf, n2, 5.4), o(cf, n2, -5.4), o(kn, n1, -5.4), o(md, n1, -7), o(s0, n1, -7)], OCHRE, 6, .06, .12); f.stroke([o(cf, n2, 5), o(cf, n2, -5)], HIDE[1], 1.); f.stroke([o(s0, n1, 1), o(md, n1, 2), o(kn, n1, 1)], OCHRE[1], .7)
    ang = p['r'] * .6 + .25 * math.sin(p['ca'] + .6) * bool(p['frame']); c, s = math.cos(ang), math.sin(ang); g = lambda *L: [(F_[0] + a * c - b * s, min(GROUND + .5, F_[1] + a * s + b * c)) + tuple(z) for a, b, *z in L]; f.form(g((4, -5), (-2, -5.4), (-7, -2.4), (-11, -.4), (-10.6, 2.6), (4.4, 2.8, 1)), HIDE, 3, .10); f.stroke(g((-10.6, 2.4), (4.4, 2.6)), OCHRE[2], .8)
    q = R((-10, -96), (-1, -99.4), (8, -96), (12, -86), (12, -74), (4, -69.6), (-4, -72), (-9, -80), (-12, -88)); m = ring(q); f.part(m, COAT, relief(m, 8) + .06); x, y = R((0, -84))[0]; c, s = math.cos(p['r'] + p['lean']), math.sin(p['r'] + p['lean']); U, V = (X - x) * c + (Y - y) * s, -(X - x) * s + (Y - y) * c; f.flat(m & ((np.abs(U % 7 - 3.5) < .5) | (np.abs(V % 7 - 3.5) < .5)) & (BAYER < .55), COAT[3]); f.stroke(R((-9, -88), (-5, -80), (-3, -71)), OCHRE[1], .8, inside=m)
    for v in (-84, -78): x, y = R((-4.6 + (v + 84) * .2, v))[0]; f.orb(x, y, 1.5, 1.5, OCHRE, .2)
    def arm():                                                    # with every watch he has been given for being late
        S, E_, W2 = R((3, -92), p['e'], p['h']); f.limb([S, ((S[0] + E_[0]) / 2 + 1, (S[1] + E_[1]) / 2 + 1), E_, W2], (6.4, 5.6, 5., 3.8), COAT, .10, lambda u, dd: .10 * np.sin(u * 30), n=46); a = math.atan2(W2[1] - E_[1], W2[0] - E_[0]); c, s = math.cos(a), math.sin(a)
        for k in (.35, .66, .97): q = (E_[0] + (W2[0] - E_[0]) * k, E_[1] + (W2[1] - E_[1]) * k); w = 5. - 1.2 * k; f.stroke([(q[0] - s * w, q[1] + c * w), (q[0] + s * w, q[1] - c * w)], OCHRE[1], 1.); f.orb(q[0], q[1], 2.3, 2.3, OCHRE, .2); f.flat(np.hypot(X - q[0], Y - q[1]) < 1.4, DIAL[3])
        x, y = W2[0] + c * 4, W2[1] + s * 4; f.form([(x - c * 4 - s * 3, y - s * 4 + c * 3), (x - c * 4 + s * 3, y - s * 4 - c * 3), (x + s * 4, y - c * 4), (x + c * 4 + s * 2, y + s * 4 - c * 2), (x + c * 4 - s * 2.4, y + s * 4 + c * 2.4), (x - s * 4, y + c * 4)], HIDE, 3, .16)
        for k in (-1.2, .6, 2.2): f.stroke([(x + s * k + c, y - c * k + s), (x + s * k + c * 4, y - c * k + s * 4)], HIDE[0], .5)
        if p['watch']:                                            # the pocket one is for emergencies
            wx_, wy_ = x - 5, y - 9 - 0 * c; f.stroke([(x, y - 2), (x - 3, y - 4)], OCHRE[2], .8); f.orb(wx_, wy_, 7.6, 7.6, OCHRE, .1); f.flat(np.hypot(X - wx_, Y - wy_) < 5.8, DIAL[3]); z = -tau * t * 2; f.stroke([(wx_, wy_), (wx_ + math.cos(z) * 4, wy_ + math.sin(z) * 4)], HIDE[0], .6); f.stroke([(wx_, wy_), (wx_ + math.cos(z * .3) * 2.6, wy_ + math.sin(z * .3) * 2.6)], CREST[1], .6); f.orb(wx_, wy_ - 8.6, 1.8, 1.4, OCHRE, .2)
    # head: a flying cap with a centurion's crest; the bump has its own plaster
    b = .4 * tl; C = [(-14, -112), (-12, -118.6), (-4, -122.6 - b), (6, -121.6 - b), (13.4 + b, -115.6), (17 + 2 * b, -106), (16 + 2 * b, -97)]; Ci = [(9, -100), (10, -107), (6, -112.6), (-1, -115.6), (-9, -114)]; m = f.form(K(*C, *Ci), CREST, 4, .06)
    for k in range(10): a = k / 9; u, v = curve(C, .06 + .9 * a), curve(Ci[::-1], a); f.stroke(K(tuple(u), tuple(v)), CREST[k % 2], .8, inside=m)
    jw = p['jaw'] * 5; f.form(K((-12, -113), (-2, -116.6), (8, -112), (9.4, -103), (5, -96), (-4, -93), (-13, -95), (-16, -103), (-15.4, -109)), SKIN, 7, .10); cap = f.form(K((-14.6, -110.6), (-11, -115.6), (-1, -118), (8, -113.6), (11, -106), (10, -97), (6, -92, 1), (2.6, -97), (2, -105), (-3, -110)), HIDE, 5, .16, .12); f.stroke(K((-14, -110.6), (-3, -110.4), (2, -105.4), (2.8, -97)), OCHRE[2], .9); f.stroke(K((-2, -117.6), (3, -111), (3, -105)), HIDE[1], .7, inside=cap); f.stroke(K((10.6, -108), (3, -106.6)), HIDE[0], 1.3)
    x, y = K((6.4, -101))[0]; f.orb(x, y, 2.2, 2.2, OCHRE, .1)
    x, y = K((-10.4, -117))[0]; f.orb(x, y, 5.2, 5.4, SKIN, .22, turn - .4)
    for a in (.7, -.85): f.limb([(x - math.cos(a) * 3.8, y - 1 - math.sin(a) * 3.8), (x + math.cos(a) * 3.8, y - 1 + math.sin(a) * 3.8)], (1.3, 1.3), DIAL, .25, n=10, line=SKIN[0])
    for lx, ly, lr, k in ((-13.6, -106.4, 5.4, 1), (-3.2, -105.6, 7., 0)):
        x, y = K((lx, ly))[0]; f.orb(x, y, lr + 1., lr + 1., OCHRE, .10, line=HIDE[0]); g = np.hypot(X - x, Y - y) < lr - .9; f.flat(g, TIME[0]); e = p['eyes']
        if e > .1: f.glow(np.where(g & (np.abs(Y - y) < lr * e), np.clip(1.30 - np.hypot(X - x + 1, Y - y + 1) / lr * .78, 0, 1), 0), LIGHT); z = tau * (t * (1 if k else 2)) + p['lens']; f.flat(tube([(x, y), (x + math.cos(z) * lr * .66, y + math.sin(z) * lr * .66)], (.7, .7), 12)[0] & g, TIME[0]); f.flat(tube([(x, y), (x + math.cos(z * .5 + 2) * lr * .42, y + math.sin(z * .5 + 2) * lr * .42)], (.7, .7), 12)[0] & g, TIME[0])
        else: f.stroke([(x - lr * .6, y), (x + lr * .6, y + .6)], LIGHT[1], .7)
        if p['crack'] and not k: f.stroke([(x - 3.6, y - 5), (x - .4, y - .6), (x - 2, y + 1), (x + 3, y + 5)], DIAL[3], .6, inside=g)
    if p['heap'] > .02:                                           # in the end there is only beard
        k = p['heap']; cx = R((2, -70))[0][0]; g = GROUND + .5; m = f.form([(cx - 40 * k, g), (cx - 34 * k, g - 12 * k), (cx - 20 * k, g - 20 * k), (cx - 2, g - 25 * k), (cx + 16 * k, g - 22 * k), (cx + 30 * k, g - 13 * k), (cx + 46 * k, g)], BEARD, 12, .02)
        for j in range(9): a = (j - 4) / 4; L = [(cx + a * 12 * k, g - 22 * k + abs(a) * 5), (cx + a * 25 * k + 2 * math.sin(j * 2.), g - 14 * k + abs(a) * 4), (cx + a * 38 * k + 3 * math.sin(j * 1.3), g - 2)]; f.limb(L, (3.4, 4.2, 2.6), BEARD, .10 - .10 * (j % 2), lambda u, dd: .16 * np.sin(u * 16 + j), n=30, line=BEARD[0])
    # beard: moustache, chin, and all the rest of it over the shoulder
    f.form(K((-15, -97 + jw * .4), (-14, -91 + jw), (-9, -85 + jw), (0, -84.6), (6, -89), (5.4, -96), (-1, -96.6), (-6, -94 + jw * .7), (-11, -94 + jw)), BEARD, 5, .12); flow(.0, .46, (4., 8.6, 9.6, 9., 8.), .04)
    if p['heap'] < .6: arm()
    if jw > 1: f.flat(ring(K((-14, -96), (-9, -97.6), (-5, -95.4), (-6, -93.4 + jw), (-12, -93.4 + jw))), SKIN[0])
    for L in (((-12, -98), (-17, -94.6), (-22.6, -96), (-24, -101)), ((-11, -98), (-4, -93.6), (3, -95), (5, -100))): f.limb(K(*L), (2.8, 3.3, 2.4, .8), BEARD, .2, n=30)
    q = K((-16.4, -99.4))[0]; f.orb(q[0], q[1], 5., 4.4, CREST, .10, turn); f.limb(K((-19.4, -100.6), (-14, -102)), (1.3, 1.3), DIAL, .25, n=10, line=CREST[0])
    bw = p['brow'] * 2; f.limb(K((-18, -111.6 + bw), (-12, -112.4 + bw * .2)), (1.5, 1.8), BEARD, .1, n=12); f.limb(K((-8.4, -112 + bw), (-2, -114.2), (3, -111.6)), (2., 2.2, 1.), BEARD, .1, n=16)
    if p['burn'] > .05:                                           # the road burns behind him: the hour that has just gone
        k = p['burn']
        for j, (x, h_) in enumerate(((-2, 9), (9, 12), (19, 8), (29, 5), (45, 7), (54, 5), (62, 3))): x0 = CX + p['x'] + x + 3 * math.sin(tau * (t + j * .37)); f.glow(tongue(x0, GROUND + .5, h_ * k * (1 + .3 * math.sin(tau * (2 * t + j * .29))), 3.2, 5 * k, t * 3 + j * .3, 3) * .95 * (~f.solid) * (Y < GROUND + .5), LIGHT)
    f.p = p; return f
B0 = BASE['beard']
def wave(t, k=1., n=1): return tuple((x + k * j * .5 * math.sin(tau * (n * t - .13 * j)), y + k * j * 1.5 * math.sin(tau * (n * t - .16 * j - .1))) for j, (x, y) in enumerate(B0))
def idle(i):                                                       # he keeps his balance: a palm forwards, a palm back, and a day comes off the calendar without him noticing
    t, b, l, l2, l3 = sway(i); x = 3.4 * l; k = (i - 8) / 13; pg = ((34 + 46 * k + 5 * math.sin(k * 9), -76 - 26 * math.sin(k * 2.6) + 58 * max(0, k - .45) ** 1.5, .3 + k * 5, min(1., .5 + 2 * k, 4 * (1.02 - k))),) if 0 <= k < 1 else ()
    return figure(t=t, x=x, r=.012 * l2, wa=x / 34 + 0., ca=2.5 + 2.2 * x / 34, lean=.022 * l2, hop=(0, -.7 * b), hd=(.7 * l3, -.8 * b, .05 * l3), beard=wave(t), tail=.25 * l3, h=(-20 + .4 * l2, -79 - .4 * b), e=(-7, -83 - .7 * b), eyes={15: .5, 16: 0, 17: .5}.get(i, 1.), brow=-.3 * max(0, l3), jaw=.15 + .1 * b, pages=pg, burn=.75 + .25 * b)
def ghost(f, pose, r, k=1.):                                       # him, but not now
    g = figure(**{**pose, 'burn': 0., 'pages': ()}); s = g.solid; e = grow(grow(s)) & ~s; f.glow(np.where(e, .60 * k, np.where(s & (BAYER < .3), .22, np.where(s & (g.rgb.sum(-1) > 560) & CHECK, .42 * k, 0))) * (~grow(f.solid)), r)
def face(f, x, y, R_, a, k, r=LIGHT, turn=0.):                     # a clock made of light, with its two hands
    d = np.hypot(X - x, Y - y); an = np.arctan2(Y - y, X - x) - turn; w = (an + tau / 24) % (tau / 12) - tau / 24; h = np.round(an / (tau / 12)) % 3 == 0; hot = np.clip(1.15 - np.abs(d - R_) / 1.7, 0, 1) + .8 * np.clip(1.1 - np.abs(d - R_ + 11) / 1., 0, 1) * (np.abs(w) > .06) + (np.abs(w) * d < np.where(h, 2.4, 1.2)) * (d < R_ - 2) * (d > R_ - 9) * .9
    for b, L, wd in ((a, .74, 2.2), (a / 12 - 1.2, .5, 3.)): c, s = math.cos(b), math.sin(b); u, v = (X - x) * c + (Y - y) * s, -(X - x) * s + (Y - y) * c; hot = np.maximum(hot, (u > 0) * (u < R_ * L) * (np.abs(v) < wd * (1 - u / (R_ * L)) + .5) * .85)
    f.glow(np.clip(hot, 0, 1) * k * (~f.solid), r)
def hole(f, x, y, rx, ry, t, side):                                # a way through; what has gone past its plane is not here any more
    a, b = (X - x) / rx, (Y - y) / ry; d = np.hypot(a, b); cut = (X > x) if side == 'x' else (Y < y); f.solid &= ~cut; f.lit &= ~cut; f.air &= ~cut; an = np.arctan2(b, a)
    m = (d < 1) & ~f.solid; sw = np.sin(an * 2 + 7 * d - tau * t * 2) * .5 + .5; f.airrgb[m] = np.array(TIME, np.uint8)[np.clip((sw * d * 3 + (BAYER[...] - .5) * .9).astype(int), 0, 3)][m]; f.air |= m
    f.glow(np.where((d > .80) & (d < 1.22 + .14 * np.sin(an * 7 + tau * t * 3)), np.clip(1.25 - np.abs(d - 1) * 4, 0, 1), 0) * (~f.solid | (side == 'y') & (b < 0) & (d > .9)), LIGHT)
AT = steps(BASE, None, dict(t=.06, x=5, wa=.15, ca=2.8, lean=.06, hop=(1, 0), hd=(1, 1, .06), brow=.6, h=(-19, -80), beard=((-15, -93), (-4, -83), (12, -86), (31, -78), (47, -80), (62, -70)), burn=.6), dict(t=.12, x=13, r=.24, wa=.4, ca=3.3, lean=.12, hop=(2, 1), hd=(2, 1, .10), brow=1., jaw=.4, h=(-18, -81), beard=((-15, -93), (-5, -82), (9, -80), (25, -68), (37, -62), (48, -50)), tail=-.3, burn=.3), dict(t=.18, x=18, r=.72, wa=.8, ca=3.9, lean=.10, hop=(3, 2), hd=(1, 0, -.12), jaw=1., h=(-17, -81), beard=((-15, -93), (-6, -81), (4, -76), (13, -62), (17, -48), (15, -34)), tail=-.6, burn=0.),
    dict(t=.24, x=-22, y=17, r=.50, wa=.2, ca=2.6, lean=-.12, hop=(-2, -3), hd=(-3, 1, -.10), brow=1.2, h=(-22, -80), beard=((-15, -93), (-1, -87), (18, -93), (41, -92), (62, -99), (82, -96)), tail=.8), dict(t=.30, x=-52, y=0, pv=(-13, 0), r=-.20, wa=-.6, ca=1.6, lean=-.10, hop=(-3, 2), hd=(-5, 4, -.16), jaw=1.1, beard=((-15, -93), (-1, -90), (15, -102), (31, -112), (49, -112), (66, -104)), tail=1.2, burn=1.3), dict(t=.36, r=-.11, hop=(-2, 1), hd=(-4, 3, -.1), beard=((-15, -93), (-1, -88), (16, -97), (35, -100), (54, -108), (70, -112)), tail=.6, burn=1.),
    dict(t=.5, x=-37, pv=(41, 0), r=.10, wa=-.2, ca=2., lean=.04, hop=(0, 0), hd=(0, 1, .02), jaw=.4, brow=.5, h=(-20, -79), beard=((-15, -93), (-3, -84), (13, -87), (32, -78), (49, -82), (65, -70)), tail=-.2, burn=.6), dict(t=.66, x=-17, r=.03, wa=.05, ca=2.3, lean=.03, jaw=.15, brow=.2, beard=((-15, -93), (-3, -84), (13, -88), (33, -80), (50, -84), (66, -74)), tail=-.1), dict(t=.84, x=-4, r=0., wa=0., ca=2.45, lean=.01, hd=(0, 0, 0), brow=0., beard=((-15, -93), (-2, -84), (14, -90), (35, -83), (53, -90), (70, -82)), burn=.8, tail=0.))
def attack(i):
    if i == 0: return idle(0)
    f = figure(**AT[i])
    if i == 4: ghost(f, AT[3], PAST, .8)
    if i == 5: ghost(f, {**AT[4], 'x': -34, 'y': 13}, PAST, 1.); f.glow(blast(CX - 95, GROUND - 14, 34, 1.15, 4, .9) * (~f.solid), PAST); dust(f, CX - 66, GROUND - 1, 9, 34, 1.1, 3)
    if i == 6: ghost(f, {**AT[5], 'x': -46}, PAST, .6); f.glow(blast(CX - 97, GROUND - 15, 36, .5, 5, .9) * (~f.solid), PAST); dust(f, CX - 66, GROUND - 2, 9, 42, .8, 3)
    return f
UPB = ((-15, -93), (-3, -85), (13, -96), (26, -112), (28, -130), (16, -140))
CT = steps(BASE, None, dict(t=-.05, lean=.04, wa=-.1, ca=2.3, e=(-6, -80), h=(-18, -72), hd=(0, 1, -.04), brow=.3, burn=.6), dict(t=-.12, lean=.06, wa=-.3, ca=2.0, watch=1, e=(-12, -82), h=(-28, -80), hd=(1, 1, .02), brow=.6, burn=.4, beard=((-15, -93), (-3, -84), (14, -91), (33, -90), (50, -100), (64, -100))), dict(t=-.2, x=2, lean=.08, wa=-.8, ca=1.4, e=(-16, -88), h=(-37, -88), hd=(2, 0, .08), brow=-.6, jaw=.5, beard=((-15, -93), (-3, -85), (13, -95), (30, -103), (44, -117), (52, -128)), tail=.6, burn=.2),
    dict(t=-.3, x=3, r=.04, wa=-1.8, ca=.4, e=(-18, -91), h=(-39, -92), hd=(2, -2, .10), brow=-1., jaw=.9, beard=UPB, tail=1.2, burn=0.), dict(t=-.42, wa=-3., ca=-.7, hop=(0, -2), h=(-40, -94), beard=((-15, -93), (-3, -85), (12, -97), (22, -115), (18, -134), (4, -141))), dict(t=-.54, wa=-4.2, ca=-1.9, hop=(0, -3), h=(-39, -93), beard=UPB, tail=1.), dict(t=-.66, wa=-5.4, ca=-3.0, h=(-40, -94), beard=((-15, -93), (-3, -85), (12, -97), (22, -115), (18, -134), (4, -141)), tail=1.3), dict(t=-.76, wa=-6., ca=-3.6, hop=(0, -1), h=(-38, -91), jaw=.5, beard=((-15, -93), (-3, -85), (13, -95), (29, -104), (42, -118), (46, -130)), tail=.7),
    dict(t=-.84, x=2, r=.02, wa=-6.2, ca=-3.75, hop=(0, 0), e=(-13, -84), h=(-30, -82), hd=(1, 0, .04), brow=-.3, jaw=.2, burn=.3, beard=((-15, -93), (-3, -84), (14, -90), (33, -90), (51, -100), (66, -102)), tail=.3), dict(t=-.94, x=0, r=0., wa=-6.28, ca=2.5 - tau, watch=0, lean=.02, e=(-8, -82), h=(-21, -77), hd=(0, 0, .02), brow=0., burn=.6, beard=((-15, -93), (-2, -84), (15, -90), (35, -86), (54, -95), (70, -90)), tail=.1), None)
def cast(i):
    if i in (0, 11): return idle(0)
    k = {3: .45, 4: .9, 5: 1., 6: .95, 7: 1., 8: .6, 9: .25}.get(i, 0); u = 1 - (i - 3) / 6; f = figure(**{**CT[i], 'pages': tuple((34 + (28 + 8 * j) * u * math.cos(j * 1.9 + i * .6), -62 - (54 * u) * abs(math.sin(j * 1.3 + i * .5)) - 6 * j * u, i * .8 + j, .9) for j in range(5)) if 3 <= i <= 8 else ()})
    if k: face(f, CX + 4, GROUND - 74, 82 if i > 3 else 70, -i * 1.05, k, turn=-i * .13)
    return f
OUT = (84., -60., 10., 64.); IN = (-70., -152., 56., 9.)
HV = steps(BASE, None, dict(t=.05, x=-3, lean=-.05, wa=-.1, ca=2.3, hd=(-1, 1, -.06), brow=.8, lever=0., e=(-3, -80), h=(-9, -89), burn=.5), dict(t=.12, x=6, lean=.10, wa=.4, ca=3., lever=.9, e=(4, -82), h=(3, -87), hd=(2, 0, .1), jaw=.6, beard=((-15, -93), (-6, -82), (6, -80), (22, -70), (36, -70), (48, -58)), tail=-.6, burn=1.1), dict(t=.2, x=30, lean=.14, wa=1.6, ca=4.4, beard=((-15, -93), (-8, -82), (0, -76), (8, -64), (22, -60), (34, -64)), tail=-1., burn=1.5), dict(t=.28, x=74, wa=3.4, ca=6.6, hd=(1, 0, .12), jaw=1., burn=1.7),
    dict(t=.36, x=-62, y=112, pv=(-13, -34), r=-.75, lean=-.1, wa=5., ca=8.4, h=(-21, -80), e=(-7, -83), lever=0., burn=0.), dict(t=.42, x=-64, y=78, r=-.66, wa=6., ca=9.4, lean=-.12, hop=(1, -4), hd=(0, -2, -.05), beard=((-15, -93), (-2, -92), (9, -106), (16, -124), (26, -140), (24, -156)), tail=2.), dict(t=.48, x=-68, y=38, r=-.52, wa=7., ca=10.2, hop=(1, -5), jaw=1.2, brow=1.2, beard=((-15, -93), (-1, -92), (12, -106), (22, -124), (36, -136), (40, -152)), tail=2.2),
    dict(t=.54, x=-72, y=0, r=-.24, wa=7.6, ca=11., lean=-.06, hop=(-3, 4), hd=(-6, 6, -.12), beard=((-15, -93), (0, -92), (15, -106), (28, -122), (45, -128), (60, -124)), tail=2., burn=1.6), dict(t=.6, r=-.15, hop=(-2, 3), hd=(-5, 5, -.08), beard=((-15, -93), (0, -90), (17, -101), (35, -110), (53, -118), (70, -114)), tail=1.2), dict(t=.66, x=-69, r=-.05, hop=(-1, 1), hd=(-3, 3, -.04), jaw=.8, beard=((-15, -93), (-1, -87), (16, -95), (36, -96), (54, -104), (72, -102)), tail=.5, burn=1.2),
    dict(t=.74, x=-46, pv=(41, 0), r=.10, wa=8.2, ca=11.9, lean=.05, hop=(0, 0), hd=(0, 1, .04), jaw=.4, brow=.4, beard=((-15, -93), (-3, -84), (12, -86), (30, -76), (46, -78), (61, -66)), tail=-.4, burn=.7), dict(t=.84, x=-20, r=.04, wa=9., ca=2.5 + 3 * math.pi + .5, lean=.03, jaw=.2, brow=.1, beard=((-15, -93), (-3, -84), (13, -88), (32, -80), (49, -84), (65, -74)), tail=-.1), dict(t=.94, x=-4, r=0., wa=9.42, ca=2.45 + 4 * math.pi, lean=.01, hd=(0, 0, 0), brow=0., jaw=.15, beard=((-15, -93), (-2, -84), (14, -90), (35, -83), (53, -90), (70, -82)), burn=.8, tail=0.))
def heavy(i):                                                      # he goes out through yesterday and comes in through tomorrow, which is higher up
    if i == 0: return idle(0)
    f = figure(**{**HV[i], 'pages': ((52, -30, .5), (66, -84, 1.7), (40, -58, 2.6)) if i == 4 else ()})
    if i in (2, 3, 4, 5): k = {2: .35, 3: .9, 4: 1., 5: .55}[i]; hole2 = (OUT[0] + CX, OUT[1] + GROUND, OUT[2] * (k if i != 5 else .5), OUT[3] * k)
    if i in (2, 3, 4): hole(f, *hole2, i * .17, 'x')
    if i == 5: hole(f, CX + IN[0], GROUND + IN[1], IN[2] * .8, IN[3], i * .17, 'y'); a = (X - hole2[0]) / hole2[2], (Y - hole2[1]) / hole2[3]; d = np.hypot(*a); f.glow(np.clip(1.3 - np.abs(d - 1) * 3, 0, 1) * .8, LIGHT)
    if i in (6, 7): hole(f, CX + IN[0], GROUND + IN[1], IN[2] * (1.05 if i == 6 else .9), IN[3], i * .17, 'y')
    if i == 8:
        f.glow(blast(CX - 96, GROUND - 16, 50, 1.2, 7, .8) * (~f.solid), LIGHT); face(f, CX - 85, GROUND - 34, 74, -2.6, 1., turn=.2); dust(f, CX - 82, GROUND - 1, 12, 62, 1.3, 3)
    if i == 9: f.glow(blast(CX - 98, GROUND - 18, 54, .6, 8, .8) * (~f.solid), LIGHT); face(f, CX - 85, GROUND - 34, 86, -2.4, .75, turn=.35); dust(f, CX - 82, GROUND - 2, 12, 72, 1.1, 3)
    if i == 10: f.glow(blast(CX - 98, GROUND - 18, 50, .3, 9, .8) * (~f.solid), LIGHT); face(f, CX - 85, GROUND - 34, 94, -2.2, .38, turn=.5); dust(f, CX - 82, GROUND - 3, 12, 80, .7, 3)
    return f
HT = steps(BASE, dict(t=.05, x=9, r=.20, wa=.3, lean=.16, hop=(3, -3), hd=(4, -1, .30), jaw=1.2, eyes=.4, brow=-1., e=(-8, -88), h=(-24, -92), beard=((-15, -93), (-2, -80), (8, -72), (22, -66), (32, -74), (40, -86)), tail=-.8, burn=0.), dict(t=.1, x=19, r=.38, wa=.7, lean=.22, hop=(6, -5), hd=(6, -1, .42), h=(-28, -100), crack=1, beard=((-15, -93), (-3, -78), (3, -68), (12, -58), (25, -58), (34, -68)), tail=-1.1, pages=((56, -92, .5, 1.), (72, -74, 1.8, 1.), (62, -110, 2.6, .9))), dict(t=.16, x=20, r=.16, wa=.7, lean=.10, hop=(3, -2), hd=(3, 0, .2), jaw=.9, eyes=.7, e=(-7, -84), h=(-22, -84), beard=((-15, -93), (-3, -82), (12, -82), (28, -72), (43, -72), (56, -62)), tail=0., pages=((66, -74, 1.5, 1.), (84, -50, 2.8, 1.), (74, -100, 3.6, .9))), dict(t=.24, x=15, r=-.04, wa=.5, lean=-.05, hop=(0, 1), hd=(-1, 2, -.08), jaw=.4, brow=1., h=(-20, -79), e=(-7, -83), beard=((-15, -93), (-1, -86), (17, -94), (36, -92), (53, -100), (68, -98)), tail=.6, burn=.4, pages=((74, -44, 2.4, 1.), (92, -14, 3.6, 1.), (84, -78, 4.4, .9))), dict(t=.4, x=9, r=.02, wa=.3, lean=.02, hop=(0, 0), hd=(0, 1, .02), jaw=.2, beard=((-15, -93), (-2, -84), (14, -89), (34, -81), (51, -88), (67, -80)), tail=0., burn=.6, pages=((80, -5, 3., 1.), (90, -46, 5., .9))), dict(t=.7, x=3, r=0., wa=.1, lean=0., hd=(0, 0, 0), brow=.3, crack=0, beard=B0, burn=.8, pages=((92, -5, 5.6, .8),)), None)
def hurt(i): return idle(0) if i == 6 else figure(**HT[i])
FL = dict(frame=0, burn=0., seat=0, pv=(6., -71.))
DT = steps(BASE, dict(HT[0]), dict(HT[1]), dict(t=.2, x=14, r=.30, wa=.6, lean=.05, hop=(1, -3), hd=(1, -1, .1), jaw=1., eyes=1., brow=-1., crack=1, wheel=(-12, -34, .4, 1.), h=(-22, -84), beard=((-15, -93), (-3, -82), (12, -84), (29, -76), (44, -82), (58, -78)), tail=0., burn=0., pages=((60, -70, 1.5, 1.), (76, -48, 2.8, 1.))), dict(FL, t=.26, x=12, r=0., lean=0., hop=(0, -4), wheel=(-38, -34, -.4, 1.), fr=(12, 6, -.35), rear=(54, -11.4, .4, 1.), foot=(-12, -50, -12, -68), h=(-20, -94), e=(-8, -86), h2=(-26, -90), hd=(0, -1, .05), eyes=1.1, jaw=.6, beard=((-15, -93), (2, -86), (17, -94), (30, -106), (44, -116), (55, -126)), pages=((66, -40, 1.5, 1.), (84, -14, 2.8, 1.))),
    dict(t=.3, x=11, y=-14, wheel=(-62, -34, -1.1, 1.), fr=(20, 20, -.72), rear=(68, -11.4, 1.6, 1.), foot=(-16, -52, -10, -70), h=(-22, -100), h2=(-30, -98), jaw=1.2, beard=((-15, -93), (4, -86), (18, -96), (27, -114), (34, -130), (36, -146)), pages=((71, -13, 2.3, 1.), (90, -5, 3., 1.))), dict(t=.35, x=10, y=-45, pages=((75, -5, 2.9, 1.), (91, -5, 3.1, 1.)), wheel=(-84, -33, -1.8, .96), fr=(26, 30, -.86), rear=(82, -11.4, 2.8, 1.), foot=(-22, -48, -10, -68), h=(-20, -96)), dict(t=.4, x=9, y=-58, wheel=(-98, -31, -2.2, .88), fr=(28, 33, -.9), rear=(94, -11, 3.8, .96), foot=(-25, -60, -9, -76), hop=(0, 1), h=(-18, -72), e=(-5, -80), h2=(-24, -70), hd=(-1, 5, -.1), jaw=.5, eyes=.6, beard=((-15, -91), (5, -82), (19, -92), (31, -106), (42, -108), (51, -98)), tail=1.), dict(t=.45, wheel=(-104, -25, -2.5, .70), rear=(100, -9, 4.4, .8), hop=(0, 0), hd=(0, 2, .05), eyes=1., jaw=.2, brow=-.8, beard=((-15, -93), (1, -84), (16, -86), (28, -80), (38, -68), (50, -60)), tail=0., heap=.45),
    dict(t=.5, wheel=(-106, -16, -2.7, .42), rear=(102, -5.4, 4.7, .45), hop=(0, 4), hd=(0, 3, .1), eyes=.8, heap=.72, beard=((-15, -88), (1, -78), (16, -74), (30, -67), (42, -63), (54, -63))), dict(t=.54, wheel=(-106, -8.4, -2.8, .22), rear=(102, -3, 4.8, .24), hop=(0, 10), hd=(0, 2, .06), eyes=.55, jaw=0., heap=.92, beard=((-15, -90), (1, -80), (16, -78), (30, -72), (42, -70), (54, -70))), dict(t=.58, wheel=(-106, -5.6, -2.85, .14), rear=(102, -2., 4.8, .14), hop=(0, 14), eyes=.3, heap=1., beard=((-15, -93), (1, -84), (16, -82), (30, -76), (42, -74), (54, -74))), dict(t=.6, hop=(0, 16), hd=(0, 2, .12), eyes=0.))
def death(i):
    f = figure(**DT[min(i, len(DT) - 1)])
    if i == 6: dust(f, CX + 12, GROUND - 1, 8, 28, .9, 3)
    if i == 9: dust(f, CX - 106, GROUND - 1, 8, 34, .8, 5)
    f.gone = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}.get(i, 0); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), heavy=(heavy, 14), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[5], heavy=[8]); VOICE, HEAVY_VOICE, BITS = 'hourglass', 'chronomancer_future', COPPER
