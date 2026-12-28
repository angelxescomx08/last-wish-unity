"""What the enemies of the travelling fair share: the poses of a body that leans, stretches and falls. Each one adds its own (a mouth, a blade, a spring), written frame by frame in KEYS.

A figure is written standing on the floor, x to the right and y up from its feet; `At` puts a point where the pose of this frame has it.
"""
import math
import kit

REST = dict(x=0, y=0, lean=0., sx=1., sy=1.)
#  every row: x, y, lean (< 0 towards the hero), width, height
ATTACK = [(0, 0, 0, 1, 1), (3, 0, .07, 1.02, .97), (7, 0, .16, 1.04, .94), (9, 0, .20, 1.03, .95), (-14, 3, -.30, .97, 1.02), (-19, 0, -.36, 1.04, .95), (-14, 0, -.22, 1.02, .98), (-7, 0, -.08, 1, 1), (-2, 0, .04, .99, 1.01), (0, 0, 0, 1, 1)]
CAST = [(0, 0, 0, 1, 1), (0, 0, 0, 1.03, .96), (1, 0, .02, 1.07, .91), (1, 0, .03, 1.09, .88), (0, 4, 0, .95, 1.07), (0, 8, -.02, .93, 1.10), (0, 8, .02, .94, 1.09), (0, 6, -.02, .95, 1.07), (0, 2, 0, .99, 1.02), (0, 0, 0, 1.05, .94), (0, 0, 0, 1.01, .99), (0, 0, 0, 1, 1)]
HEAVY = [(0, 0, 0, 1, 1), (2, 0, .05, 1.05, .93), (4, 0, .1, 1.08, .89), (2, 10, .1, .95, 1.06), (-6, 20, .02, .94, 1.08), (-12, 14, -.12, .97, 1.04), (-18, 0, -.24, 1.1, .88), (-19, 0, -.24, 1.07, .92), (-15, 0, -.16, 1.02, .98), (-9, 0, -.07, 1, 1), (-3, 0, 0, 1, 1), (0, 0, 0, 1, 1)]
HURT = [(6, 0, .16, 1.02, .97), (11, 1, .27, 1.03, .95), (9, 0, .18, 1.02, .97), (5, 0, -.05, 1, 1), (2, 0, -.07, .99, 1.01), (1, 0, .02, 1, 1), (0, 0, 0, 1, 1)]
FALL = [(6, 0, .16, 1.02, .97), (11, 1, .27, 1.03, .95), (8, 4, .10, .96, 1.05), (6, 0, -.10, 1.05, .90), (6, 0, -.16, 1.10, .78), (6, 0, -.20, 1.16, .64), (6, 0, -.20, 1.22, .50), (6, 0, -.18, 1.26, .42), (6, 0, -.17, 1.27, .38), (6, 0, -.17, 1.27, .37)]
GONE = {11: .10, 12: .27, 13: .47, 14: .68, 15: .90, 16: 9}


def pose(clip, i, soft=1., breath=1.8, sway=.02):
    """The body in a frame of a clip. soft: how much of the stretch it takes (0: a box); breath and sway: how it stands."""
    if clip == 'idle':
        t = i / 24; return dict(REST, sy=1 + .012 * breath * math.sin(math.tau * t) * soft, sx=1 - .007 * breath * math.sin(math.tau * t) * soft, lean=sway * math.sin(math.tau * (t - .2)))
    x, y, l, a, b = dict(attack=ATTACK, heavy=HEAVY, cast=CAST, hurt=HURT, death=FALL)[clip][min(i, 9) if clip == 'death' else i]; k = soft if clip != 'death' else 1.
    return dict(x=x, y=y, lean=l * (.55 + .45 * soft), sx=1 + (a - 1) * k, sy=1 + (b - 1) * (k if clip != 'death' else .35 + .65 * soft))


def gaze(f, z, rx, ry, r, o, slant, dark):
    """An eye on a pale face: the pit first, wider than its light."""
    k = f.solid; h, w = k.shape; Y, X = kit.np.mgrid[0:h, 0:w] + .5; oo = max(.3, min(1.15, o)); m = (((X - z[0]) / (rx + 1.3)) ** 2 + ((Y - z[1]) / ((ry + 1.3) * oo)) ** 2 < 1) & k & (Y - z[1] > -(ry + 1) * .8 * oo + slant * (X - z[0]))
    f.flat(m, dark); f.eye(z[0], z[1], rx - .4, ry - .3, r, o, slant, dark, look=(-1, .2), k=.92)


def At(p, cx, ground): return lambda a, b: (cx + p['x'] + a * p['sx'] + p['lean'] * b, min(ground + 1, ground - p['y'] - b * p['sy']))


def clips(figure, keys, soft=1., breath=1.8, sway=.02, heavy=False):
    """The five clips (six: an elite has a heavy blow). figure(p, t): draws a pose at the time t (0..1). keys: {name: {clip: values or a function of t}}; what a clip does not say stays with 'rest'."""
    def frame(clip, i):
        t = i / 24 if clip == 'idle' else i / 12; p = pose(clip, i, soft, breath, sway)
        for k, of in keys.items(): v = of.get(clip, of['rest']); p[k] = v(t) if callable(v) else v[min(i, len(v) - 1)] if isinstance(v, list) and v else v
        p['clip'], p['i'] = clip, i; f = figure(p, t); f.gone = GONE.get(i, 0) if clip == 'death' else 0; return f
    return {c: ((lambda i, c=c: frame(c, i)), n) for c, n in (('idle', 24), ('attack', 10), *([('heavy', 12)] if heavy else []), ('cast', 12), ('hurt', 7), ('death', 17))}
