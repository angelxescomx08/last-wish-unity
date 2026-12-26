"""La Vela Maldita, the first one (it has its own canvas and pencils; the rest share kit.py)."""
import numpy as np, math
W, H, GROUND, CX = 152, 100, 93, 104
Y, X = np.mgrid[0:H, 0:W].astype(float); X += .5; Y += .5
BAYER = (np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])[np.ix_(np.arange(H) % 4, np.arange(W) % 4)] + .5) / 16
def hx(s): return tuple(int(s[i:i+2], 16) for i in (0, 2, 4))
R = dict(wax=['21122e','432a4e','6f465e','9f6d66','c99a74','e8c594','fbe8bf'], hot=['4a1a2c','86302f','c4552f','ec8a40','fbb961','fddc97','fff5d2'],
         brass=['1c1220','4a2c22','8a5a28','c98f38','f4c964','fff0b4'], fire=['3d0f14','8f2419','d9531e','f5973a','ffd47a','fff6dc'], smoke=['2a2233','3d3348','574a66','7a6c8a'])
INK, RIM = hx('07050c'), hx('7a68d8')
R = {k: [hx(c) for c in v] for k, v in R.items()}
def noise(x, y, s=0):
    xi, yi = np.floor(x).astype(int), np.floor(y).astype(int); fx, fy = x - xi, y - yi; fx, fy = fx*fx*(3-2*fx), fy*fy*(3-2*fy)
    def h(a, b): n = (a*374761393 + b*668265263 + s*974711) & 0xffffffff; n = ((n ^ (n >> 13)) * 1274126177) & 0xffffffff; return ((n ^ (n >> 16)) & 0xffff) / 65535
    return (h(xi,yi)*(1-fx)+h(xi+1,yi)*fx)*(1-fy) + (h(xi,yi+1)*(1-fx)+h(xi+1,yi+1)*fx)*fy
def curve(pts, t):                                    # Catmull-Rom through the points, t 0..1
    p = np.array([pts[0]] + list(pts) + [pts[-1]], float); n = len(pts) - 1; t = np.clip(np.asarray(t, float), 0, 1) * n; i = np.minimum(t.astype(int), n - 1); f = (t - i)[..., None]
    a, b, c, d = p[i], p[i+1], p[i+2], p[i+3]; return .5*((2*b)+(c-a)*f+(2*a-5*b+4*c-d)*f**2+(3*b-a-3*c+d)*f**3)
class Fig:
    def __init__(s): s.rgb = np.zeros((H, W, 3), np.uint8); s.solid = np.zeros((H, W), bool); s.fire = np.zeros((H, W, 3), np.uint8); s.lit = np.zeros((H, W), bool); s.emit = np.zeros((H, W, 3), float)
    def ramp(s, m, ramp, v, dith=.55, glow=None):     # v 0..1 over the ramp, ordered dither between steps
        n = len(ramp); k = np.clip(np.floor(np.clip(v, 0, .999) * n + (BAYER - .5) * dith), 0, n - 1).astype(int); s.rgb[m] = np.array(ramp, np.uint8)[k[m]]; s.solid |= m
        if glow is not None: s.emit[m] = (np.array(ramp, float)[k] / 255 * glow)[m]
    def flat(s, m, c): s.rgb[m] = c; s.solid |= m
    def flame(s, hot, gain=1.):                        # light on top of everything, no ink; its edge is dithered
        m = (hot > .05) & ~((hot < .14) & ((X.astype(int) + Y.astype(int)) % 2 == 0)); k = np.digitize(hot, [.13, .25, .43, .66, .86]); s.fire[m] = np.array(R['fire'], np.uint8)[k[m]]; s.lit |= m
        s.emit[m] = np.array(R['fire'], float)[k[m]] / 255 * (np.array([.05, .3, .8, 1., 1., 1.])[k[m]] * gain)[:, None]
def tongue(bx, by, h, w, bend=0., t=0., beat=0., lean=0.):  # a drop of fire: round below, a tip above that lags behind
    v = (by - Y) / max(h, .1); body = np.where(v < .22, .55 + .45 * np.clip((v + .14) / .36, 0, 1), np.clip(1 - (v - .22) / .78, 0, 1) ** .85); cx = bx + bend * np.clip(v, 0, 1.2) ** 1.5 + lean * np.clip(v, 0, 1) + math.sin(math.tau * (t + beat)) * .16 * w * np.sin(np.clip(v, 0, 1) * 4.2 + math.tau * t)
    d = np.abs(X - cx) / np.maximum(w * body, .3); return np.where((v > -.14) & (v < 1) & (d < 1), (1 - d * d) * (1.1 - .72 * np.clip(v, 0, 1)), 0)
def tube(pts, wid, n=60):                              # a limb of wax along its own curve: distance, side, place
    t = np.linspace(0, 1, n); c = curve(pts, t); w = np.interp(t, np.linspace(0, 1, len(wid)), wid); best = np.full((H, W), 9e9); u = np.zeros((H, W)); at = np.zeros((H, W))
    for i in range(n):
        j = min(i + 1, n - 1); k = max(i - 1, 0); tx, ty = c[j] - c[k]; L = math.hypot(tx, ty) or 1; dx, dy = X - c[i, 0], Y - c[i, 1]; d = np.hypot(dx, dy) / w[i]; m = d < best; best[m] = d[m]; u[m] = ((dy * .85 + dx * .5) / w[i])[m]; at[m] = t[i]
    return best, u, at
def shade_wax(f, m, light, heat):                      # the wax near its flame lets the light through
    cold = m & (heat < .5 + (BAYER - .5) * .5); f.ramp(cold, R['wax'], light, .32); f.ramp(m & ~cold, R['hot'], light + .02, glow=.28)
BASE = dict(x=0, y=0, h=46, top=-3., mid=1.2, wb=13.5, wm=10., wt=10.2, t=0., eyes=1., slant=.32, look=0., mouth=.3, mw=7.6, face=1., glow=1., fh=17., fw=5.6, bend=1.5, lean=0., heat=1., drips=(.0,)*6, pool=1.,
    armF=[(-7, 35), (-15, 35), (-21, 30), (-23, 23)], wF=(3.6, 3.5, 3., 2.8), fF=[(-7, -2), (-7, 3), (-4, 8), (1, 7)], armB=[(8, 31), (15, 31), (19, 35), (19, 40)], wB=(3.6, 3.3, 2.9, 2.6), fB=[(-3, 6), (1, 8), (4, 5)], drop=None, dish=0., hang=(3.5, 6.), arms=True, blink=0.)
def figure(**kw):
    p = dict(BASE); p.update(kw); f = Fig(); bx = CX + p['x']; by = GROUND - 6 - p['y']; h = p['h']; ty = by - h; t = p['t']
    # the brass dish it was left on: ring behind, plate, rim
    tilt = p['dish']; ex, ey = (X - bx) / 21., (Y - (by + 2.) - tilt * (X - bx)) / 4.4
    rx, ry = bx + 24, by - 1 + tilt * 24; ring = np.hypot(X - rx, (Y - ry) * 1.05); rm = (ring < 6.2) & (ring > 3.3); f.ramp(rm, R['brass'], .62 - (X - rx) * .05 - (Y - ry) * .06)
    foot = (np.abs(X - bx) < 11) & (Y > by + 3) & (Y < GROUND + 1.5 - p['y']); f.ramp(foot, R['brass'], .32 - (X - bx) * .018)
    plate = ex**2 + ey**2 < 1; f.ramp(plate, R['brass'], .5 - ex * .28 - ey * .2); inner = (ex / .86)**2 + ((ey + .22) / .72)**2 < 1; f.ramp(inner & plate, R['brass'], .2 - ex * .1)
    pw = 15.6 * p['pool']; pool = ((X - bx) / pw)**2 + ((Y - (by + .4)) / 3.3)**2 < 1 + .22 * np.sin(X * .9 + 1); f.ramp(pool & plate | pool & (Y < by + 1), R['wax'], .46 - (X - bx) * .012 - (Y - by) * .05)
    floor = lambda y, k=0: min(y, GROUND - 1.5 + k); sh = lambda q: [(bx + p['top'] * .55 + a, floor(ty + b)) for a, b in q]
    def arm(pts, wid, fingers, back):
        P = sh(pts); d, u, at = tube(P, wid); m = d < 1; ends = []
        for (fx, fy) in fingers:
            q = P[-1]; dd, uu, aa = tube([q, (q[0] + fx * .55, floor(q[1] + fy * .55 + .4, .5)), (q[0] + fx, floor(q[1] + fy, 2))], (wid[-1] * .8, 1.5, .75), 24); k = dd < 1; better = k & (~m | (dd < d)); u = np.where(better, uu, u); at = np.where(better, 1 + aa, at); m |= k
        if not back:                                     # wax hangs from the arm: its weight is written in every frame
            for tt, ln in zip((.38, .68), p['hang']):
                q = curve(P, tt); ln = min(ln, GROUND - 1.5 - q[1] - 2.4); dd, uu, aa = tube([(q[0], q[1] + 1), (q[0] + .3, q[1] + 2 + ln * .55), (q[0] + .3, q[1] + 2.4 + ln)], (1.9, 1.1, 1.35), 20); k = (dd < 1) & ~m & (ln > .5); u = np.where(k, uu * .6 + .15, u); at = np.where(k, 1, at); m |= k
        edge = np.zeros_like(m)
        if not back:                                     # ink where it crosses the body, so it reads in front of it
            g = m.copy(); g[1:] |= m[:-1]; g[:-1] |= m[1:]; g[:, 1:] |= m[:, :-1]; g[:, :-1] |= m[:, 1:]; edge = g & ~m & f.solid & (X > P[0][0] - 40) & (np.hypot(X - P[0][0], Y - P[0][1]) > wid[0] + 1.5); f.flat(edge, R['wax'][0])
        light = (.36 if back else .56) - u * .3 - at * .04 + .08 * np.sqrt(np.clip(1 - u * u, 0, 1)); f.ramp(m, R['wax'], light, .3)
    if p['arms']: arm(p['armB'], p['wB'], p['fB'], True)
    # the candle: every row has its own middle and its own width; it leans, swells and melts
    v = np.clip((by + 1 - Y) / (h + 1), 0, 1); c = curve([(0, p['wb'] + 1.5), (p['mid'] * .5, p['wb'] - 1.5), (p['mid'], p['wm']), (p['mid'] * .4 + p['top'] * .6, p['wm'] - .3), (p['top'], p['wt'])], v[:, 0]); cx = (bx + c[:, 0])[:, None]; hw = c[:, 1][:, None] + .5 * np.sin(Y * .55 + 1.7) ; u = (X - cx) / hw
    crown = ty + 1.2 * np.sin(u * 5 + .6) + .8 * np.sin(u * 11 + 2)     # the melted rim is uneven
    body = (np.abs(u) < 1) & (Y > crown) & (Y < by + 1.5)
    lit = .36 - u * .25 + .18 * np.sqrt(np.clip(1 - u * u, 0, 1)) + .3 * np.exp(-(Y - ty) / 10) * p['heat'] - .16 * (1 - v) + .14 * (noise(u * 3.4 + 9, Y * .09, 3) - .5); heat = np.exp(-(Y - ty) / 8.5) * 1.05 * p['heat'] * p['glow']
    shade_wax(f, body, lit, heat)
    # wax that ran down and set: ridges with a round end, each with its light and its shadow
    for i, (uu, ln, ww) in enumerate([(-.86, 31, 2.3), (-.5, 7, 1.9), (-.08, 10, 2.), (.36, 8, 1.9), (.66, 27, 2.4), (.92, 17, 2.)]):
        end = ty + ln + p['drips'][i]; dx = X - (cx + uu * hw); r = ww * (1 + .22 * np.clip((Y - ty) / max(ln, 1), 0, 1)); m = body & (np.abs(dx) < r) & (Y < end) | body & (np.hypot(dx, Y - end) < r * 1.05); s = body & ~m & ((np.abs(dx - 1) < r) & (Y < end + 1) | (np.hypot(dx - .8, Y - end - 1.2) < r * 1.05))
        shade_wax(f, s, lit - .26, heat - .15); shade_wax(f, m, lit + .13 - dx / r * .16, heat)
    lip = body & (Y < crown + 1.6); f.ramp(lip, R['hot'], .86 - u * .1, glow=.5 * p['heat']); 
    # the face, cut in the wax: it is hollow and the light is inside
    if p['face'] > 0:
        fx = bx + p['top'] * .8 + p['mid'] * .1 - .9 + p['look']; fy = ty + 15.5; hole = np.zeros((H, W), bool); ember = np.zeros((H, W))
        for side, ex0, w0 in ((-1, -4.7, 2.9), (1, 4.1, 3.5)):
            o = p['eyes']; dx, dy = X - (fx + ex0), Y - fy; brow = -3.3 * o + p['slant'] * 1.7 * dx * -side; hole |= ((dx / w0)**2 + (dy / (3.7 * max(o, .16)))**2 < 1) & (dy > brow)
            ember = np.maximum(ember, (1 if p['blink'] == 0 else np.abs(dy - 1.6) < 1.1 - p['blink'] * .6) * (1.25 - np.hypot(dx + .4 - p['look'] * .3, (dy - 1.1 * o) * 1.1) / (1.5 + .5 * o) - .3 * p['blink']))
        mx = (X - (fx - .3)) / p['mw']; my = fy + 7.6; saw = np.abs(((X - fx) / 2.9) % 2 - 1); gape = p['mouth']; arch = np.clip(1 - mx**2, 0, 1) ** .55; smile = -2.6 * (np.abs(mx) ** 1.8) * (1 - gape * .6)
        up = my + smile - 1.4 * arch * gape + (saw - .5) * 2.6 * min(1, gape * 2.4) * arch; dn = my + smile + .8 + (1.2 + 9 * gape) * arch - (1 - saw) * 2.4 * min(1, gape * 1.6) * arch; hole |= (np.abs(mx) < 1) & (Y > up) & (Y < dn)
        deep = np.clip((Y - my + 1) / (3 + 9 * gape), 0, 1) * (Y > my - 4) * (.35 + .75 * gape); ember = np.maximum(ember, deep)
        hole &= body; g = hole.copy(); g[1:] |= hole[:-1]; g[:-1] |= hole[1:]; edge = g & ~hole & body; f.rgb[edge & (Y > fy)] = R['wax'][5]; f.rgb[edge & (Y <= fy)] = R['wax'][1]; f.flat(hole, hx('160a16'))
        lit_in = hole & (ember * p['glow'] > .12 + (BAYER - .5) * .1); f.ramp(lit_in, R['fire'], ember * p['glow'] * .98, .25, glow=1.05)
    if p['arms']: arm(p['armF'], p['wF'], p['fF'], False)
    if p['drop']:
        for (dx, dy, r) in p['drop']: m = np.hypot((X - bx - dx), (Y - ty - dy) * .8) < r; f.ramp(m, R['wax'], .75 - (X - bx - dx) * .1)
    # wick and flame
    wx, wy = bx + p['top'] + .3, ty - .5; wick = (np.abs(X - wx - (wy - Y) * .12) < 1) & (Y > wy - 4.5) & (Y < wy + 2); f.flat(wick, hx('1b1020'))
    if p['fh'] > 1:
        a = tongue(wx, wy - 1.5, p['fh'], p['fw'], p['bend'], t * 3, 0, p['lean']); b = tongue(wx - p['fw'] * .55, wy - 1, p['fh'] * .55, p['fw'] * .55, p['bend'] * .5 - 1.2, t * 4, .4, p['lean'] * .5); c2 = tongue(wx + p['fw'] * .6, wy - 1, p['fh'] * .62, p['fw'] * .5, p['bend'] * .7 + 1.4, t * 3, .7, p['lean'] * .6); f.flame(np.maximum(a, np.maximum(b, c2)) * p['heat'])
    f.p, f.wick, f.bx, f.by, f.ty = p, (wx, wy), bx, by, ty; return f
def finish(f):                                           # one ink outline, a cold rim on the side away from its light
    s = f.solid.copy(); o = np.zeros_like(s); o[1:] |= s[:-1]; o[:-1] |= s[1:]; o[:, 1:] |= s[:, :-1]; o[:, :-1] |= s[:, 1:]; o &= ~s
    right = s & ~np.roll(s, -1, 1) & (Y > f.ty + 6); right[:, -1] = False; f.rgb[right & (BAYER < .8)] = RIM
    fig = np.zeros((H, W, 4), np.uint8); fig[s, :3] = f.rgb[s]; fig[s, 3] = 255; fig[o] = (*INK, 255); fire = np.zeros((H, W, 4), np.uint8); fire[f.lit, :3] = f.fire[f.lit]; fire[f.lit, 3] = 255; return fig, fire, f.emit
def lay(fig, fire): out = fig.copy(); m = fire[..., 3] > 0; out[m] = fire[m]; return out
tau = math.tau
def merge(f, hot, gain=1.):
    g = Fig(); g.flame(hot, gain); m = g.lit; f.fire[m] = g.fire[m]; f.lit |= m; f.emit[m] = np.maximum(f.emit[m], g.emit[m])
def spark(f, pts):                                   # a few embers: a hot core, its arms when it is big
    hot = np.zeros((H, W))
    for x, y, k in pts:
        d = np.hypot(X - .5 - round(x), Y - .5 - round(y)); hot = np.maximum(hot, np.where(d < .6, .9 * min(1, k), 0))
        if k > 1: hot = np.maximum(hot, np.where((np.abs(X - .5 - round(x)) + np.abs(Y - .5 - round(y)) < 1.2), .5, 0))
    merge(f, hot)
def jet(f, reach, wide, t, start=0., drop=5., heat=1.):      # fire poured out of the mouth: it opens as it goes, its edge breaks in tongues
    p = f.p; x0 = f.bx + p['top'] * .8 + p['mid'] * .1 - 5 + p['look']; y0 = f.ty + 15.5 + 11; s = (x0 - X) / reach; ax = y0 + drop * np.clip(s, 0, 1) ** 1.6; w = wide * (.34 + .66 * np.clip(s, 0, 1) ** .7)
    n = noise(X * .16 + t * 7, Y * .3 + 4, 11); n2 = noise(X * .38 + t * 11, Y * .55 + 9, 12); d = np.abs(Y - ax + (n - .5) * 5) / np.maximum(w * (.72 + .56 * n2), .4); tip = np.clip((1.02 + .22 * (n2 - .5) - s) * 3.2, 0, 1); root = np.clip((s - start) * 5, 0, 1) if start > 0 else (s > -.03)
    merge(f, np.where((s > -.03) & (s < 1.15) & (d < 1), (1 - d * d) * (1.18 - .55 * np.clip(s, 0, 1)) * tip * root * (.8 + .4 * n) * heat, 0))
def gobs(f, pts):                                    # wax thrown with the fire
    for x, y, r in pts: m = (np.hypot((X - x) * .8, Y - y) < r) & ~f.solid; f.ramp(m, R['wax'], .74 - (Y - y) * .12, .2)
def smoke(f, balls):
    for x, y, r, k in balls:
        d = np.hypot(X - x, Y - y); m = (d < r) & ~f.solid; f.ramp(m, R['smoke'], (.72 - ((X - x) * .35 + (Y - y) * .6) / r * .45) * k, .2)
PAL = np.array(sorted({x for v in R.values() for x in v} | {INK, RIM, (255, 252, 246)}), int)
def flash(fig, k):                                   # the blow lights the whole figure, always with colours of its own palette
    m = fig[..., 3] > 0; q = fig[m, :3] * (1 - k) + np.array([255, 250, 240]) * k; fig[m, :3] = PAL[np.argmin(((q[:, None] - PAL[None]) ** 2).sum(-1), 1)]
def melt(fig, fire, f, k):                           # it goes out from the ground up, with a wavy border
    y = GROUND + 3 - k * 26 + 3 * (noise(X * .22, X * 0, 21) - .5) * 2; gone = (Y > y) | (Y > y - 3) & (BAYER < .5); fig[gone] = 0; fire[gone] = 0
A = BASE['armF']; B = BASE['armB']
def off(pts, d): return [(a + x, b + y) for (a, b), (x, y) in zip(pts, d)]
def idle(i):
    t = i / 24; b = math.sin(tau * t); l = math.sin(tau * (t - .13)); l2 = math.sin(tau * (t - .24)); up = [0,0,0,1,1,1,1,1,1,0,0,0,0,0,-1,-1,-1,-1,-1,-1,0,0,0,0][i]
    hang = [3.5,3.6,3.8,4,4.3,4.6,5,5.4,5.8,6.3,6.8,7.4,8,8.7,4.2,3,2.6,2.6,2.8,3,3.1,3.2,3.3,3.4][i]; drop = [(-16.6, [42, 46][i - 14] - up, 1.35)] if i in (14, 15) else None
    curl = [0,0,0,.5,1,1.6,2,2,1.4,.7,.2,0,0,0,0,.4,.9,1.2,1.1,.8,.5,.3,.1,0][i]
    return figure(t=t, h=46 + up, top=-3 + .9 * b, mid=1.2 - .5 * b, wm=10 - .25 * b, bend=1.5 - 2.6 * l, fh=17 + 1.8 * math.sin(tau * t * 2 + 1), blink={17: .5, 18: 1., 19: .5}.get(i, 0), look=-1 if 5 <= i <= 10 else 0, mouth=.3 + .06 * l, glow=.92 + .1 * math.sin(tau * t * 3),
        armF=off(A, [(0, 0), (0, .6 * l), (-.6 * l, 1.1 * l), (-1.2 * l2, 1.9 * l2)]), fF=[(-7 + curl * .5, -2 + curl), (-7 + curl, 3 + curl * .6), (-4 + curl * .6, 8 - curl * .6), (1 + curl * .5, 7)], armB=off(B, [(0, 0), (.3 * l, .3 * l), (.7 * l2, .6 * l2), (1.1 * l2, .8 * l2)]), hang=(hang * .62, hang), drop=drop)
def attack(i):
    P = [None,
      dict(x=2, h=43, top=1, mid=2.4, wm=11, bend=5, fh=13, mouth=.12, eyes=.7, t=.05, armF=[(-6, 34), (-13, 37), (-17, 34), (-15, 28)], fF=[(-5, -4), (-6, 0), (-5, 4), (-1, 5)], armB=off(B, [(0, 0), (1, -2), (3, -3), (5, -2)])),
      dict(x=4, h=38, top=5, mid=3.6, wm=12.6, wt=11.4, bend=8, fh=9, heat=.85, mouth=.02, eyes=.45, t=.1, armF=[(-6, 32), (-11, 37), (-10, 41), (-5, 40)], wF=(3.6, 3.7, 3.3, 3), fF=[(-4, 2), (-3, 5), (0, 6), (4, 5)], armB=[(8, 28), (16, 25), (22, 26), (25, 31)], fB=[(-1, 6), (3, 6), (6, 3)], hang=(2, 2)),
      dict(x=1, y=3, h=49, top=-8, mid=2.5, wb=12, wm=8.8, wt=9.4, bend=12, lean=5, fh=19, fw=4.8, mouth=.55, eyes=1.1, t=.16, dish=.07, armF=[(-6, 36), (-13, 40), (-13, 47), (-8, 51)], wF=(3.4, 3.2, 2.8, 2.5), fF=[(-2, 6), (1, 7), (4, 6), (6, 3)], armB=[(8, 31), (17, 26), (25, 24), (32, 27)], wB=(3.6, 3., 2.6, 2.2), fB=[(5, 5), (7, 2), (6, -2)], hang=(6, 7)),
      dict(x=-5, h=40, top=-15, mid=-3.5, wb=15, wm=11, bend=9, lean=7, fh=15, fw=6.4, mouth=1.1, mw=8.4, eyes=1.25, slant=.45, t=.2, armF=[(-4, 32), (-13, 35), (-20, 40), (-22, 46)], wF=(3.6, 3.4, 3., 2.8), fF=[(-7, 1), (-5, 3), (0, 3), (4, 2)], armB=[(10, 28), (19, 27), (27, 31), (33, 37)], fB=[(3, 6), (6, 5), (7, 1)], hang=(4, 3)),
      dict(x=-6, h=39, top=-16, mid=-4, wb=15.4, wm=11.4, bend=6, lean=5, fh=19, fw=6.6, mouth=1.15, mw=8.6, eyes=1.2, slant=.45, t=.26, armF=[(-4, 32), (-14, 34), (-22, 40), (-22, 46)], fF=[(-7, 1), (-5, 3), (0, 3), (5, 2)], armB=[(10, 28), (19, 28), (26, 33), (31, 40)], fB=[(1, 6), (5, 6), (7, 3)], hang=(5, 4)),
      dict(x=-5, h=40, top=-13, mid=-2.6, wb=14.8, wm=11, bend=1, lean=2, fh=17, mouth=.85, mw=8.2, eyes=1.05, t=.33, armF=[(-5, 33), (-14, 36), (-20, 42), (-20, 47)], fF=[(-6, 1), (-4, 3), (1, 3), (5, 2)], armB=[(9, 29), (18, 31), (23, 37), (25, 43)], fB=[(-1, 6), (3, 6), (6, 4)], hang=(6, 5)),
      dict(x=-2, h=44, top=-7, mid=-.4, bend=-4, lean=-1, fh=16, mouth=.45, eyes=.9, t=.42, armF=[(-6, 34), (-15, 37), (-21, 39), (-22, 41)], fF=[(-5, 4), (-3, 6), (1, 6), (4, 3)], armB=[(8, 31), (16, 33), (19, 39), (18, 44)], hang=(4, 7)),
      dict(x=0, h=47, top=-2, mid=2, bend=-2.4, fh=17, mouth=.3, t=.7, armF=[(-7, 35), (-15, 36), (-22, 33), (-25, 27)], fF=[(-7, 0), (-6, 5), (-2, 8), (2, 7)], armB=off(B, [(0, 0), (.5, .6), (1, 1), (.4, 1)]), hang=(3, 6))]
    if i in (0, 9): return idle(0)
    f = figure(**P[i]); mx = f.bx + P[i]['top'] * .8 - 7; my = f.ty + 27
    if i == 2: spark(f, [(mx - 9, my + 2, .8), (mx - 5, my - 6, .6), (mx - 13, my - 3, .5)])
    if i == 3: spark(f, [(mx - 8, my - 1, 1.2), (mx - 15, my + 3, .8)])
    if i == 4: jet(f, 50, 11, .1, drop=3); gobs(f, [(mx - 30, my - 9, 1.6), (mx - 17, my + 11, 1.4)])
    if i == 5: jet(f, 58, 15, .45, drop=6); gobs(f, [(mx - 41, my - 9, 1.5), (mx - 29, my + 16, 1.7), (mx - 12, my + 13, 1.2)]); spark(f, [(mx - 36, my - 14, 1.2), (mx - 22, my - 12, .8)])
    if i == 6: jet(f, 60, 13, .8, start=.34, drop=6, heat=.86); gobs(f, [(mx - 38, my + 19, 1.5), (mx - 20, my + 18, 1.2)]); spark(f, [(mx - 40, my - 15, .9), (mx - 25, my - 15, 1.2), (mx - 12, my - 6, .7)])
    if i == 7: jet(f, 62, 8, 1.2, start=.72, drop=2, heat=.6); smoke(f, [(mx - 30, my - 8, 3.4, .8), (mx - 22, my - 13, 2.4, .9), (mx - 10, my - 5, 2., .8)]); spark(f, [(mx - 44, my - 10, .7), (mx - 18, my - 19, .7)])
    if i == 8: smoke(f, [(mx - 28, my - 17, 2.4, .7), (mx - 19, my - 21, 1.6, .8)])
    return f
def hurt(i):
    P = [dict(x=4, h=43, top=4, mid=4.5, wm=11, bend=-9, lean=-3, fh=13, mouth=.8, mw=7, eyes=.3, slant=-.3, t=.1, armF=[(-6, 34), (-15, 32), (-23, 32), (-29, 34)], fF=[(-7, 2), (-6, 5), (-6, -2), (-2, 6)], armB=[(8, 30), (12, 24), (12, 17), (9, 12)], fB=[(-4, -4), (0, -6), (4, -4)], hang=(3, 3)),
      dict(x=8, h=41, top=8, mid=6, wm=11.4, bend=-13, lean=-5, fh=11, fw=4.8, mouth=.95, mw=7, eyes=.25, slant=-.35, t=.2, dish=-.06, y=1, armF=[(-6, 33), (-15, 30), (-24, 28), (-31, 28)], wF=(3.6, 3.1, 2.7, 2.4), fF=[(-7, -1), (-7, 3), (-5, 6), (-4, -4)], armB=[(8, 29), (15, 24), (18, 17), (17, 11)], fB=[(-3, -5), (1, -6), (5, -3)], hang=(2, 2)),
      dict(x=8, h=42, top=6, mid=5, bend=-5, fh=12, mouth=.7, mw=7, eyes=.4, slant=-.2, t=.3, armF=[(-6, 34), (-15, 34), (-23, 35), (-29, 39)], fF=[(-6, 4), (-3, 7), (1, 7), (-7, 0)], armB=[(8, 30), (16, 27), (21, 24), (23, 19)], fB=[(-1, -6), (3, -5), (5, -1)], hang=(5, 5)),
      dict(x=5, h=44, top=0, mid=2.6, bend=6, lean=2, fh=15, mouth=.4, eyes=.7, slant=.1, t=.42, armF=[(-7, 35), (-13, 39), (-17, 44), (-18, 49)], fF=[(-4, 5), (0, 7), (3, 5), (-6, 2)], armB=[(8, 31), (16, 31), (22, 32), (25, 35)], fB=[(1, 6), (5, 4), (6, 0)], hang=(4, 6)),
      dict(x=2, h=47, top=-6, mid=.4, bend=5, lean=1, fh=18, mouth=.3, eyes=.95, t=.55, armF=[(-7, 36), (-14, 39), (-21, 39), (-26, 36)], fF=[(-7, 1), (-5, 6), (-1, 8), (3, 6)], armB=off(B, [(0, 0), (0, 1), (-1, 2), (-2, 2)]), hang=(3, 5)),
      dict(x=1, h=46, top=-4, mid=1, bend=0, fh=17, mouth=.3, t=.8, armF=off(A, [(0, 0), (0, 1), (-1, 3), (-2, 4)]), hang=(2.5, 4))]
    if i == 6: return idle(0)
    f = figure(**P[i]); mx, my = f.bx - 12, f.ty + 20
    if i in (1, 2, 3): gobs(f, [[(mx - 12, my + 2, 1.7), (mx - 7, my - 9, 1.4), (mx - 17, my + 12, 1.2)], [(mx - 18, my + 6, 1.6), (mx - 12, my - 9, 1.3), (mx - 22, my + 20, 1.2)], [(mx - 20, my + 20, 1.4), (mx - 15, my + 2, 1.2)]][i - 1])
    return f
def cast(i):
    P = [None, dict(h=43, top=-4, mid=1, wm=11, fh=13, mouth=.15, eyes=.7, t=.08, armF=[(-7, 34), (-15, 37), (-20, 36), (-20, 31)], hang=(3, 5)),
      dict(h=38, top=-5, mid=.5, wm=12.4, wt=11.4, fh=8, fw=5, heat=.9, mouth=.02, eyes=.4, t=.16, armF=[(-7, 31), (-14, 37), (-15, 43), (-10, 45)], fF=[(-3, 5), (1, 6), (4, 5), (5, 2)], armB=[(8, 28), (16, 33), (17, 39), (12, 42)], fB=[(-4, 4), (-6, 1), (-1, 6)], hang=(4, 3)),
      dict(h=36, top=-5, mid=0, wm=13, wt=12, fh=6, fw=4.6, heat=.85, mouth=.02, eyes=.3, t=.24, armF=[(-7, 30), (-13, 37), (-12, 43), (-6, 43)], fF=[(3, 3), (5, 1), (4, -2), (-1, 5)], armB=[(8, 27), (15, 33), (14, 39), (8, 41)], fB=[(-5, 2), (-5, -1), (-2, 5)], hang=(3, 2)),
      dict(h=42, top=-4, mid=1, wm=11, fh=16, fw=6, mouth=.3, eyes=.9, t=.3, armF=[(-7, 33), (-17, 35), (-24, 32), (-27, 26)], wF=(3.6, 3.2, 2.7, 2.4), fF=[(-5, -4), (-7, 0), (-5, 4), (-1, -6)], armB=[(8, 29), (17, 29), (23, 25), (26, 19)], fB=[(-1, -6), (4, -5), (6, -1)], hang=(5, 5)),
      dict(h=49, top=-3, mid=1.4, wb=12.6, wm=9, wt=9.8, fh=26, fw=7, mouth=.75, eyes=1.15, slant=.42, t=.36, y=1, armF=[(-7, 36), (-18, 34), (-25, 26), (-27, 17)], fF=[(-5, -5), (-7, -1), (-2, -7), (2, -5)], armB=[(8, 32), (18, 29), (24, 21), (25, 12)], fB=[(-2, -6), (3, -6), (6, -2)], hang=(7, 6)),
      dict(h=47, top=-3, mid=1.2, wm=9.6, fh=34, fw=8.6, mouth=1., mw=8.2, eyes=1.25, slant=.45, glow=1.15, t=.42, armF=[(-7, 35), (-19, 33), (-27, 24), (-30, 14)], fF=[(-6, -4), (-7, 1), (-3, -7), (2, -6)], armB=[(8, 31), (19, 28), (26, 19), (28, 9)], fB=[(-3, -6), (2, -7), (6, -3)], hang=(8, 7)),
      dict(h=45, top=-3.4, mid=1, wb=14, fh=31, fw=8.8, bend=2.6, mouth=.95, mw=8.2, eyes=1.2, slant=.45, glow=1.1, t=.5, armF=[(-7, 34), (-19, 33), (-27, 25), (-31, 16)], fF=[(-6, -3), (-7, 2), (-4, -6), (1, -7)], armB=[(8, 30), (19, 28), (26, 20), (29, 11)], fB=[(-2, -6), (3, -6), (6, -2)], hang=(6, 9)),
      dict(h=44, top=-3.6, mid=1, wb=14.2, fh=27, fw=8, bend=-2, mouth=.8, eyes=1.1, slant=.4, t=.6, armF=[(-7, 34), (-18, 34), (-26, 28), (-30, 20)], fF=[(-7, -2), (-7, 3), (-5, -5), (0, 7)], armB=[(8, 30), (18, 29), (25, 24), (28, 17)], fB=[(-1, -6), (4, -5), (6, 0)], hang=(4, 5)),
      dict(h=44, top=-4, mid=1, wb=14, fh=22, fw=6.8, bend=2, mouth=.5, eyes=1., t=.72, armF=[(-7, 34), (-17, 36), (-25, 34), (-29, 29)], fF=[(-7, 1), (-6, 5), (-2, 8), (2, 7)], armB=[(8, 30), (17, 31), (23, 31), (26, 29)], fB=[(1, 6), (5, 4), (6, 0)], hang=(3, 6)),
      dict(h=45, top=-3.4, mid=1.1, fh=19, fw=6, bend=0, mouth=.35, t=.86, armF=off(A, [(0, 0), (-1, 1), (-2, 3), (-3, 4)]), armB=off(B, [(0, 0), (1, 1), (2, 0), (3, -2)]), hang=(3, 4))]
    if i in (0, 11): return idle(0)
    f = figure(**P[i]); wx, wy = f.wick
    if i in (2, 3): spark(f, [(wx - 9 + 2 * i, wy - 10 + 3 * i, .8), (wx + 11 - 2 * i, wy - 13 + 3 * i, .8), (wx - 3, wy - 19 + 2 * i, .6)])
    if i >= 5:
        k = i - 5; pts = [(-12, -4, 1.2), (13, -8, 1.2), (-17, 6, .8), (18, 3, .8), (-8, -20, .8), (9, -24, 1.2)]; spark(f, [(wx + a * (1 + .22 * k), wy + b - 6 * k + (k * k) * .5, c - .16 * k) for a, b, c in pts if c - .16 * k > .3 and wy + b - 6 * k + k * k * .5 > 3])
    return f
def death(i):
    P = [None, None,
      dict(x=6, h=47, top=2, mid=4, bend=-6, lean=0, fh=29, fw=7.6, mouth=1.1, mw=7.4, eyes=1.25, slant=-.35, t=.3, armF=[(-6, 36), (-16, 31), (-22, 22), (-23, 12)], fF=[(-5, -5), (-6, 0), (-1, -7), (3, -5)], armB=[(8, 32), (16, 26), (20, 17), (19, 8)], fB=[(-3, -6), (2, -6), (5, -2)], hang=(5, 7)),
      dict(x=6, h=45, top=1, mid=3.6, bend=4, fh=22, fw=6.4, mouth=1.15, mw=7.4, eyes=1.1, slant=-.4, t=.4, glow=.95, armF=[(-6, 35), (-16, 32), (-22, 25), (-22, 16)], fF=[(-5, -5), (-6, 0), (-1, -7), (3, -4)], armB=[(8, 31), (16, 27), (21, 20), (21, 12)], fB=[(-3, -6), (2, -6), (5, -2)], hang=(8, 9)),
      dict(x=5, h=43, top=0, mid=3, bend=-9, lean=-6, fh=9, fw=4, heat=.75, mouth=.9, mw=7.2, eyes=.8, slant=-.45, t=.5, glow=.6, armF=[(-6, 34), (-16, 35), (-22, 33), (-24, 28)], fF=[(-6, 2), (-3, 7), (1, 7), (-7, -2)], armB=[(8, 30), (16, 31), (21, 30), (23, 26)], fB=[(2, 6), (5, 3), (5, -2)], hang=(9, 10)),
      dict(x=5, h=40, top=-1.5, mid=2.4, wb=14.6, fh=0, heat=.4, mouth=.7, mw=7, eyes=.6, slant=-.5, glow=.3, t=.6, armF=[(-6, 32), (-14, 36), (-18, 40), (-18, 44)], fF=[(-4, 5), (0, 6), (3, 5), (-6, 1)], armB=[(8, 28), (15, 32), (18, 37), (17, 42)], hang=(8, 6)),
      dict(x=4, h=35, top=-4, mid=1, wb=16, wm=11.8, wt=10.6, fh=0, heat=.2, mouth=.55, mw=7, eyes=.5, slant=-.55, glow=.12, t=.6, armF=[(-7, 28), (-14, 33), (-17, 38), (-16, 41)], fF=[(-5, 2), (-1, 4), (3, 3), (-6, -1)], armB=[(9, 25), (15, 30), (18, 35), (18, 38)], fB=[(-2, 3), (2, 4), (5, 1)], hang=(5, 3)),
      dict(x=4, h=29, top=-7, mid=-1, wb=17, wm=12.8, wt=10.8, fh=0, heat=0., mouth=.4, mw=6.6, eyes=.45, slant=-.6, glow=0., armF=[(-8, 22), (-15, 27), (-19, 31), (-21, 33)], fF=[(-5, 1), (-3, 3), (1, 3), (-5, -2)], armB=[(9, 20), (16, 25), (19, 29), (20, 32)], fB=[(3, 2), (0, 3), (5, 0)], hang=(2, 1)),
      dict(x=4, h=23, top=-9.5, mid=-2.6, wb=18, wm=14, wt=10.4, pool=1.08, fh=0, heat=0., mouth=.3, mw=5.6, eyes=.35, slant=-.6, glow=0., armF=[(-9, 16), (-15, 21), (-20, 25), (-23, 26)], wF=(3.2, 2.9, 2.5, 2), fF=[(-4, 0), (-3, 2), (-1, 2), (1, 2)], armB=[(9, 15), (16, 20), (20, 24), (22, 26)], wB=(3, 2.8, 2.3, 1.8), fB=[(3, 1), (1, 2), (4, 0)], hang=(0, 0)),
      dict(x=4, h=17, top=-10, mid=-3, wb=18.6, wm=15, wt=9.6, pool=1.14, fh=0, heat=0., face=0, glow=0.), dict(x=4, h=12, top=-9, mid=-3, wb=18.8, wm=15.6, wt=9, pool=1.18, fh=0, heat=0., face=0, glow=0.), dict(x=4, h=8, top=-7, mid=-2, wb=19, wm=16, wt=9, pool=1.2, fh=0, heat=0., face=0, glow=0.)]
    if i < 2: return hurt(i)
    k = min(i, 11); f = figure(arms=i < 9, **P[k]); wx, wy = f.wick
    S = {4: [(wx - 4, wy - 13, 2.2, .7)], 5: [(wx - 1, wy - 8, 2.8, .95), (wx - 4, wy - 15, 3.2, .85), (wx - 1, wy - 22, 2.4, .75)], 6: [(wx + 1, wy - 8, 2.4, 1.), (wx - 2, wy - 16, 3.4, .9), (wx + 2, wy - 25, 3.4, .8), (wx - 1, wy - 33, 2.4, .7)], 7: [(wx, wy - 7, 1.8, 1.), (wx + 3, wy - 16, 2.8, .9), (wx, wy - 27, 3.4, .8), (wx + 4, wy - 37, 2.8, .7)],
         8: [(wx + 1, wy - 8, 1.4, .9), (wx + 5, wy - 21, 2.4, .85), (wx + 2, wy - 33, 2.8, .75), (wx + 6, wy - 44, 2.2, .7)], 9: [(wx + 3, wy - 15, 1.4, .8), (wx + 6, wy - 30, 2., .75), (wx + 3, wy - 42, 2.2, .7)], 10: [(wx + 5, wy - 28, 1.4, .7), (wx + 4, wy - 42, 1.7, .7)], 11: [(wx + 5, wy - 42, 1.2, .7)]}
    f.after = S.get(i, []); return f
CLIPS = dict(idle=(idle, 24), attack=(attack, 10), cast=(cast, 12), hurt=(hurt, 7), death=(death, 17)); STRIKES = dict(attack=[4])
FLASH = {('hurt', 0): .8, ('hurt', 1): .35, ('death', 0): .8, ('death', 1): .35}
def frame(clip, i):
    fn, n = CLIPS[clip]; f = fn(i); fig, fire, emit = finish(f)
    if getattr(f, 'after', None):                      # the smoke of the wick has no ink: it is air
        g = Fig(); smoke(g, f.after); m = g.solid & (fig[..., 3] == 0); fig[m, :3] = g.rgb[m]; fig[m, 3] = 255
    k = FLASH.get((clip, i), 0); 
    if k: flash(fig, k)
    if clip == 'death' and i >= 12: melt(fig, fire, f, [.16, .42, .7, .95, 9][i - 12])
    emit = emit * ((fig[..., 3] > 0) | (fire[..., 3] > 0))[..., None]
    edge = np.zeros((H, W), bool); edge[0] = edge[-1] = True; edge[:, 0] = edge[:, -1] = True; fig[edge] = 0; fire[edge] = 0
    return fig, fire, emit
def frames(only=None):
    out = {}
    for name, (fn, n) in CLIPS.items():
        if only and name not in only: continue
        row = []
        for i in range(n):
            fig, fire, emit = frame(name, i); hot = (emit.max(-1) > .30) & (fire[..., 3] == 0) & (fig[..., 3] > 0); fire[hot] = fig[hot]; row.append((fig, fire))
        out[name] = row
    return out
