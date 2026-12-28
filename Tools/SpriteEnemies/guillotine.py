"""Guillotina Viviente: it never had anything against anybody. It is only that somebody has to finish the sentence."""
import kit; CANVAS = (240, 190, 150, 174); kit.canvas(*CANVAS)
from kit import *
from fair import At, clips
WOOD = ramp('1a0c10', '42201e', '74402a', 'a66a3e', 'd6a064'); IRON = ramp('14151e', '363a4c', '6a7288', 'a8b4c8', 'eef6ff'); RED = ramp('2c0610', '78121e', 'c0282c', 'f0604a'); WICKER = ramp('33200f', '7a5426', 'bc8e48', 'eccb88'); BONE = ramp('5c5048', 'b0a488', 'ece4c4', 'ffffff')
PALETTE = WOOD + IRON + RED + WICKER + BONE; GAZE = ramp('4a0808', 'd02818', 'ff8a40', 'fff0b0')
def figure(p, t):
    f = Fig(); A = At(p, CX, GROUND); s = lambda k: math.sin(tau * (t - k)); bl = p['blade']; mo = p['jaw']; top = 103
    f.form([A(18, 3), A(40, 3), A(36, 9), A(30, 12), A(18, 12)], WOOD, 4, -.15, soft=False); f.limb([A(24, 58), A(35, 8)], (3, 3.2), WOOD, -.15, n=20)          # what holds it from behind
    for x in (15, -21): f.form([A(x, 6), A(x + 8, 6), A(x + 8, top), A(x, top)], WOOD, 4, -.02 if x > 0 else .06, tex=.25, soft=False); f.stroke([A(x + 5, 16), A(x + 4, 56), A(x + 5.5, 94)], WOOD[0], .5)
    f.form([A(-29, top - 6), A(30, top - 6), A(33, top + 4), A(28, top + 9), A(-27, top + 9), A(-32, top + 4)], WOOD, 6, .05, soft=False)                     # its brow
    for x in (-26, 27): f.form([A(x - 4, top + 7), A(x + 4, top + 7), A(x + (7 if x > 0 else -7), top + 18)], IRON, 4, .05, soft=False)
    f.orb(*A(0, top + 1), 5.4, 5.4, IRON, .02); f.orb(*A(0, top + 1), 2.2, 2.2, WOOD, -.2)
    y = 49 + 21 * bl; f.stroke([A(0, top - 4), A(1.5 * s(.1) + p['slack'], (top + y + 25) / 2), A(0, y + 25)], WICKER[2], 1.1, inside=np.ones((kit.H, kit.W), bool))
    f.form([A(-14, y + 16), A(15, y + 16), A(15, y + 27), A(-14, y + 27)], IRON, 4, -.1, soft=False); [f.orb(*A(x, y + 21.5), 1.8, 1.8, IRON, .2) for x in (-10, 11)]
    B = [A(-14, y + 17), A(15, y + 17), A(15, y + 6), A(-14, y - 10)]; f.form(B, IRON, 7, .14, soft=False); f.stroke([A(-13, y - 8.6), A(14.5, y + 6.8)], IRON[4], 1.2)       # the blade, and it looks at you
    z = A(-3, y + 9); f.eye(z[0], z[1], 7.2, 4.6, GAZE, p['eye'], .15, IRON[0], look=(-1.6, .6)); f.stroke([A(-12, y + 14), A(-3, y + 12.6), A(8, y + 15)], IRON[0], .9)
    if p['blood']: [f.limb([A(x, y - 6 + (x + 12) * .5), A(x, y - 6 + (x + 12) * .5 - l)], (1.3, 1.7), RED, .1, n=10) for x, l in ((-9, 5), (-2, 8), (6, 5))]
    J = lambda q: A(*q); lo, hi = 24 - 3 * mo, 45 + 7 * mo                                                          # the board closes like a mouth
    f.flat(poly([J((-17, lo)), J((17, lo)), J((17, hi)), J((-17, hi))]), WOOD[0])
    f.form([J((-21, hi - 9)), J((-21, hi + 5)), J((22, hi + 5)), J((22, hi - 9)), J((9, hi - 9)), J((6, hi - 4)), J((0, hi - 2)), J((-6, hi - 4)), J((-9, hi - 9))], WOOD, 6, .08, tex=.2, soft=False)
    f.form([J((-21, lo + 9)), J((-21, lo - 6)), J((22, lo - 6)), J((22, lo + 9)), J((9, lo + 9)), J((6, lo + 4)), J((0, lo + 2)), J((-6, lo + 4)), J((-9, lo + 9))], WOOD, 6, .02, tex=.2, soft=False)
    for sg, y0 in ((1, hi - 9), (-1, lo + 9)):
        for a, b, n in ((-19, -9.5, 2), (10, 20, 2)): f.teeth(J((a, y0)), J((b, y0)), n, 5.5 * sg, BONE, .82)
        for x, d in ((-6, 4), (0, 6.4), (6, 4)): q = J((x - 2.4, y0 + sg * d)); r = J((x + 2.4, y0 + sg * d)); f.teeth(q, r, 1, 4.6 * sg, BONE, .82)
    for x in (-20, 17): f.form([J((x, hi - 2)), J((x + 5, hi - 2)), J((x + 5, hi + 3)), J((x, hi + 3))], IRON, 2, .05, soft=False)
    if mo > .5: f.limb([J((3, lo + 7)), J((-6, lo + 10)), J((-20 - 8 * mo, lo + 5)), J((-26 - 10 * mo, lo - 4 + 3 * s(.1)))], (4.6, 4.6, 3.8, 1.8), RED, .05)
    f.form([A(-34, 0), A(30, 0), A(28, 11), A(-30, 11)], WOOD, 5, .04, soft=False)
    for x, d in ((-29, p['foot']), (21, 0)):                                                                        # claws under the frame
        g = A(x + d, 0); f.form([(g[0] - 8, g[1] + 1), (g[0] - 7, g[1] - 8), (g[0] + 2, g[1] - 12), (g[0] + 9, g[1] - 7), (g[0] + 9, g[1] + 1)], WOOD, 5, .12); [f.form([(g[0] - 8 + k * 5, g[1] - 3), (g[0] - 11 + k * 5, g[1] + 1), (g[0] - 5 + k * 5, g[1] + 1)], BONE, 2, .15, soft=False) for k in range(3)]
    q = A(-49 + p['basket'], 0); f.form([(q[0] - 14, q[1] - 17), (q[0] - 11, q[1] + 1), (q[0] + 11, q[1] + 1), (q[0] + 14, q[1] - 17)], WICKER, 7, .0, add=.12 * np.sin(X * 1.5) * np.sign(np.sin(Y * 1.2))); f.limb([(q[0] - 14, q[1] - 17), (q[0], q[1] - 15), (q[0] + 14, q[1] - 17)], (2.6, 2.6, 2.6), WICKER, .14, n=24); f.limb([(q[0] - 9, q[1] - 17), (q[0] + 2, q[1] - 20), (q[0] + 9, q[1] - 17)], (2.6, 3.6, 2.6), RED, .02, n=16)
    if p['fall'] > 0: m = poly([A(-14, y + 30), A(15, y + 30), A(15, y + 30 + 34 * p['fall']), A(-14, y + 30 + 34 * p['fall'])]) & (BAYER < .5); f.glow(np.where(m & ~f.solid, .6, 0), IRON)
    f.p = p; return f
KEYS = dict(blade=dict(rest=1., idle=lambda t: 1 + .05 * math.sin(tau * (t - .1)), attack=[1., 1.1, 1.18, 1.2, -.35, -.55, -.5, -.1, .5, .9], cast=[1., .8, .4, .3, .5, .8, 1.05, 1.2, 1.25, 1.15, 1.05, 1.], hurt=[.8, .5, .7, .95, 1.02, 1., 1.], death=[.8, .5, 1.1, .2, -.5, -.55, -.55, -.55, -.55, -.55]), jaw=dict(rest=.05, idle=lambda t: .1 + .12 * max(0, math.sin(tau * t)), attack=[.1, .4, .8, 1.1, .6, -.05, -.05, 0, .05, .05], cast=[.05, .2, .4, .3, .2, .3, .6, 1., 1.1, .8, .3, .05], hurt=[.8, 1., .6, .3, .1, .05, .05], death=[.8, 1., 1.2, .8, .3, .1, .1, .1, .1, .1]),
    slack=dict(rest=0, attack=[0, 0, 0, 0, 5, 9, 8, 5, 2, 0], death=[0, 0, 0, 5, 9, 9, 9, 9, 9, 9]), fall=dict(rest=0, attack=[0, 0, 0, 0, 1, .4, 0, 0, 0, 0]), blood=dict(rest=False), foot=dict(rest=0, attack=[0, 2, 4, 4, -10, -12, -9, -4, 0, 0]), basket=dict(rest=0, attack=[0, 1, 2, 2, -6, -8, -8, -5, -2, 0], cast=[0, 0, 0, 0, 2, 0, -2, 0, 0, 0, 0, 0], hurt=[-3, -5, -4, -2, 0, 0, 0], death=[-3, -5, -8, -9, -10, -10, -10, -10, -10, -10]),
    eye=dict(rest=1., idle=lambda t: .1 if .2 < t < .26 else 1., hurt=[.2, .2, .4, .8, 1, 1, 1], attack=[1, .8, .6, .6, 1.2, 1.2, 1, 1, 1, 1], death=[.2, .2, 1.2, 1, .6, .4, .2, .1, .05, .05]))
CLIPS = clips(figure, KEYS, soft=.35, breath=.8, sway=.012); STRIKES = dict(attack=[4])
