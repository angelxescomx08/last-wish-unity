"""The kit of the third lot (Domain LegendContent, LegendRelics): drawings written as short lines of parts, shared by the relic icons (32x32) and the animated card illustrations (88x64).

A drawing is a string of parts separated by «;», painted in order. Coordinates are those of a 32x32 icon with its middle in (16, 16); a card moves, turns and scales it.
  P pal x,y x,y x,y …      a polygon              E pal x,y rx[,ry]        an ellipse
  R pal x0,y0 x1,y1        a box                  L pal x0,y0 x1,y1 … w    a stroke w thick through its points
  O pal x,y r w            a ring                 A pal x,y r a0,a1 w      an arc (degrees, 0 = right, 90 = up)
  S pal x,y r [n] [turn]   a star of n points     H pal x,y s              a heart
  T pal x,y r              a drop, point up       X pal x,y r w            a cross (×)
A capital letter has its own ink outline; a small one is a detail painted on what is already there, without outline. Light comes from the upper left, as in docs/art-style.md.
Everything here is drawn for the game: the cards that wink at a series do it with their name and what they do, never with its characters or its logos.
"""
import math

import numpy as np

from pixelkit import Canvas, hexc, dilate, erode, shift
from rogue_art import K, L, FRAMES, ease_out, ease_in_out, star4, motes, vignette
from mage_pool_art import KG, LG, lerp
from warrior_pool_art import KW

INK = K['ink']


def _p(*h):
    return tuple(hexc(x) for x in h)


# shade, body, light, shine
PAL = {
    'steel': _p('#4a5474', '#98a2c0', '#dfe6fb', '#ffffff'), 'iron': _p('#1e2234', '#454d6c', '#8b95b8', '#cfd7f0'), 'gold': _p('#8a5518', '#e8a83a', '#ffe08a', '#fffbe0'), 'brass': _p('#5a3a1c', '#b06a34', '#ffc48a', '#fff0d8'),
    'wood': _p('#3a2114', '#7a4a28', '#b87a46', '#e8b884'), 'dark': _p('#120d1c', '#2a2140', '#54457c', '#8a7ab0'), 'red': _p('#6a1220', '#c8322e', '#ff7a5a', '#ffe0c8'), 'wine': _p('#3a0a18', '#7a1a2e', '#b83a4a', '#f08a8a'),
    'blue': _p('#1c3a78', '#3d7ae0', '#8fc4ff', '#eaf6ff'), 'navy': _p('#0e1838', '#22387a', '#4a6ab8', '#9ab8f0'), 'cyan': _p('#137ea3', '#2fc4e6', '#b0f6ff', '#ffffff'), 'green': _p('#1f6a34', '#4fb84e', '#b4f28a', '#f2ffd8'),
    'teal': _p('#0e4a4a', '#2a9a8a', '#8ae8cc', '#e6fff4'), 'tox': _p('#2f7a2a', '#8fe04a', '#d8ff9a', '#ffffff'), 'purple': _p('#55248a', '#9a5ae0', '#d8b8ff', '#ffffff'), 'pink': _p('#9a2a6e', '#ee6ab4', '#ffb8e0', '#ffffff'),
    'orange': _p('#a8481a', '#f08a2e', '#ffc878', '#fff2d0'), 'yellow': _p('#b88a1a', '#ffd84a', '#fff4a8', '#ffffff'), 'bone': _p('#a8906c', '#efe4c8', '#ffffff', '#ffffff'), 'paper': _p('#b89a6a', '#ecd8a8', '#fff6dc', '#ffffff'),
    'white': _p('#a8aed0', '#eef2ff', '#ffffff', '#ffffff'), 'grey': _p('#4a4658', '#7e7a92', '#b8b4cc', '#eceaf6'), 'stone': _p('#2e2a3c', '#5c5878', '#8a87a8', '#c4c2dc'), 'skin': _p('#a8603c', '#eaaa7a', '#ffd8b0', '#fff2e0'),
    'black': _p('#0a0712', '#1a1428', '#3a3252', '#6a5e92'), 'ice': _p('#2f6f9e', '#7cc8ee', '#e6fbff', '#ffffff'), 'fire': _p('#c8322e', '#ff9a2e', '#ffe07a', '#fffbe0'), 'straw': _p('#8a6420', '#e0b850', '#fff0a0', '#fffbe0'),
    'lime': _p('#5a8a1a', '#b0e03a', '#ecff9a', '#ffffff'), 'choc': _p('#2e160e', '#5e3420', '#94583a', '#d09870'), 'ink': (INK, INK, INK, INK), 'glass': _p('#4a7a9a', '#a8d8ee', '#f0fcff', '#ffffff'),
}
LIGHT = {'gold': np.array([1, .72, .28, 1]), 'yellow': np.array([1, .8, .35, 1]), 'fire': LG['fire'], 'orange': np.array([1, .55, .2, 1]), 'red': np.array([1, .22, .2, 1]), 'wine': np.array([.8, .1, .2, 1]), 'cyan': L['cyan'], 'ice': np.array([.4, .8, 1, 1]), 'blue': np.array([.3, .55, 1, 1]),
         'purple': L['violet'], 'pink': LG['pink'], 'green': np.array([.35, 1, .4, 1]), 'tox': np.array([.5, 1, .3, 1]), 'teal': np.array([.3, 1, .8, 1]), 'white': L['white'], 'lime': np.array([.7, 1, .3, 1]), 'steel': np.array([.6, .7, 1, 1]), 'bone': np.array([1, .9, .7, 1])}


def cols(pal):
    """The three colours a spark goes through, from its core out."""
    p = PAL[pal]; return p[3], p[2], p[0]


def light(pal):
    return LIGHT.get(pal, L['white'])


class At:
    """Where a drawing is put: moved, turned and scaled (mirrored with a negative width)."""

    def __init__(s, c, x=16.0, y=16.0, k=1.0, ang=0.0, w=1.0):
        s.c, s.k, s.w = c, k, w; ca, sa = math.cos(ang), math.sin(ang); s.ca, s.sa, s.x, s.y, s.ang = ca, sa, x, y, ang
        dx, dy = c.x - x, c.y - y; ww = w if abs(w) > 0.06 else 0.06; s.u = (dx * ca + dy * sa) / (k * ww) + 16; s.v = (-dx * sa + dy * ca) / k + 16

    def at(s, u, v):
        a, b = (u - 16) * s.k * s.w, (v - 16) * s.k; return s.x + a * s.ca - b * s.sa, s.y + a * s.sa + b * s.ca


def _xy(w):
    a, b = w.split(','); return float(a), float(b)


def _star(n, r, inner=0.45, turn=0.0):
    return [(math.sin(turn + i * math.pi / n) * (r if i % 2 == 0 else r * inner), -math.cos(turn + i * math.pi / n) * (r if i % 2 == 0 else r * inner)) for i in range(2 * n)]


def mask(at, op, a):
    """The pixels of one part."""
    c, u, v, o = at.c, at.u, at.v, op.upper()
    if o == 'P': return c.poly([at.at(*_xy(q)) for q in a])
    if o == 'E':
        x, y = _xy(a[0]); r = a[1].split(','); rx = float(r[0]); ry = float(r[-1]); return ((u - x) / rx) ** 2 + ((v - y) / ry) ** 2 <= 1
    if o == 'R':
        (x0, y0), (x1, y1) = _xy(a[0]), _xy(a[1])
        if at.ang == 0 and at.k == 1 and at.w == 1: return (u >= x0) & (u <= x1 + 1) & (v >= y0) & (v <= y1 + 1)
        return c.poly([at.at(x0, y0), at.at(x1 + 1, y0), at.at(x1 + 1, y1 + 1), at.at(x0, y1 + 1)])
    if o == 'L':
        w = float(a[-1]); pts = [_xy(q) for q in a[:-1]]; m = np.zeros((c.h, c.w), bool)
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            dx, dy = x1 - x0, y1 - y0; q = np.clip(((u - x0) * dx + (v - y0) * dy) / max(1e-6, dx * dx + dy * dy), 0, 1); m |= np.hypot(u - x0 - q * dx, v - y0 - q * dy) <= max(w, 0.62 / at.k)
        return m
    if o in 'OA':
        x, y = _xy(a[0]); r = float(a[1]); w = float(a[-1]); m = np.abs(np.hypot(u - x, v - y) - r) <= max(w, 0.55 / at.k)
        if o == 'A':
            a0, a1 = _xy(a[2]); an = np.degrees(np.arctan2(-(v - y), u - x)); m &= ((an - a0) % 360) <= (a1 - a0) % 360.001
        return m
    if o == 'S':
        x, y = _xy(a[0]); n = int(a[2]) if len(a) > 2 else 5; return c.poly([at.at(x + p, y + q) for p, q in _star(n, float(a[1]), 0.45 if n > 4 else 0.32, float(a[3]) if len(a) > 3 else 0.0)])
    if o == 'H':
        x, y = _xy(a[0]); k = float(a[1]); lx, ly = (u - x) / k, (v - y) / k
        return (np.hypot(lx + 3.1, ly + 1.6) <= 3.7) | (np.hypot(lx - 3.1, ly + 1.6) <= 3.7) | ((ly >= -1.2) & (np.abs(lx) <= 6.5 - (ly + 1.2) * 0.92) & (ly < 6.4))
    if o == 'T':
        x, y = _xy(a[0]); r = float(a[1]); return (np.hypot(u - x, v - y) <= r) | ((v < y) & (v > y - r * 2.4) & (np.abs(u - x) <= (v - y + r * 2.4) * 0.48))
    if o == 'X':
        x, y = _xy(a[0]); r, w = float(a[1]), float(a[2]); p, q = ((u - x) + (v - y)) * 0.7071, ((v - y) - (u - x)) * 0.7071; return ((np.abs(p) <= r) & (np.abs(q) <= w)) | ((np.abs(q) <= r) & (np.abs(p) <= w))
    raise ValueError(op)


def solid(c, m, pal, a=1.0, line=True, keep=None, flash=0.0):
    """One part of any shape: ink round it, its body, light on its upper left edge and shade on the lower right."""
    p = PAL[pal] if isinstance(pal, str) else pal
    if line: c.put(dilate(m) & ~m if keep is None else dilate(m) & ~m & keep, INK, a)
    if keep is not None: m = m & keep
    big = m.sum() > 60; c.put(m, p[1], a); lo = m & ~shift(m, -1, -1); hi = m & ~shift(m, 1, 1) & ~lo
    if big: c.put(m & ~shift(m, -2, -2), p[0], a * 0.55)
    c.put(lo, p[0], a); c.put(hi, p[2], a)
    if big: top = hi & ~shift(hi, 1, 0) & ~shift(hi, 0, 1); c.put(top, p[3], a)
    if flash > 0: c.put(m, K['white'], flash)


def draw(c, text, x=16.0, y=16.0, k=1.0, ang=0.0, w=1.0, a=1.0, g=None, glow=None, gain=0.5, flash=0.0, keep=None, only=None):
    """Paints a drawing. `glow` lights its whole silhouette in the emissive layer; `only` paints it in one palette (a ghost, a shadow). Returns its silhouette."""
    whole = np.zeros((c.h, c.w), bool)
    if a <= 0.02 or k <= 0.03: return whole
    at = At(c, x, y, k, ang, w)
    for part in text.replace('\n', ' ').split(';'):
        q = part.split()
        if not q: continue
        m = mask(at, q[0], q[2:]); solid(c, m, only or q[1], a, q[0].isupper(), keep, flash); whole |= m
    if keep is not None: whole &= keep
    if g is not None and glow is not None: g.add(whole, light(glow) if isinstance(glow, str) else glow, gain * a)
    return whole


# ---------------------------------------------------------------------------------------- the scene of a card
class S:
    """One frame of a card: what every illustration asks for again and again, in few words. `f` goes from 0 to 23 and the last one meets the first."""

    def __init__(s, f, bg, *more):
        s.f, s.t = f, f / FRAMES; s.c, s.g = Canvas(88, 64), Canvas(88, 64); bg(s.c, s.g, s.t, *more); s._shake = (0, 0)

    # time
    def go(s, a, b, ease=ease_in_out): return ease(min(1.0, max(0.0, (s.f - a) / float(max(1e-6, b - a)))))
    def hold(s, a, b, c, d): return s.go(a, b) * (1 - s.go(c, d))
    def pop(s, at, life=5): q = s.f - at; return 1 - q / float(life) if 0 <= q < life else 0.0
    def on(s, a, b): return a <= s.f < b
    def since(s, *hits): q = [s.f - h for h in hits if s.f >= h]; return min(q) if q else -99
    def wave(s, n=1, ph=0.0): return math.sin((s.t * n + ph) * 2 * math.pi)

    # things
    def put(s, text, x, y, k=1.0, ang=0.0, **kw): return draw(s.c, text, x, y, k, ang, g=s.g, **kw)
    def glow(s, x, y, r, pal, k=0.5):
        l = light(pal) if isinstance(pal, str) else pal; d = np.hypot(s.c.x - x, s.c.y - y); s.g.add(d < r, l, k * np.clip(1 - d / r, 0, 1) ** 1.6)
    def star(s, x, y, arm, pal, gain=1.2): p = PAL[pal]; star4(s.c, s.g, x, y, max(1, int(arm)), core=K['white'], col=p[2], edge=p[1], light=light(pal), gain=gain)
    def ring(s, x, y, r, pal, a=1.0, w=0.7, squash=1.0):
        d = np.hypot(s.c.x - x, (s.c.y - y) / squash); m = np.abs(d - r) <= w; s.c.put(m, PAL[pal][2], a); s.g.add(m, light(pal), 0.8 * a)
    def sparks(s, born, x, y, pal, n=14, v=(0.9, 2.5), life=6, seed=0, gravity=0.08, spread=(0.0, 2 * math.pi)):
        from mage_art import sparks
        sparks(s.c, s.g, s.f, born, x, y, 11000 + seed + int(born) * 7, n, v, life, cols(pal), light(pal), gravity=gravity, spread=spread)
    def hit(s, born, x, y, pal='fire', arm=14, n=14, reach=20, seed=0, shake=0):
        a = s.f - born
        if 0 <= a <= 5: s.ring(x, y, 3 + reach * ease_out(a / 5.0), pal, 1 - a / 6.0, 1.1 - 0.12 * a)
        if 0 <= a <= 3: s.star(x, y, arm * (1.0, 0.7, 0.42, 0.2)[a], pal, 1.6); s.glow(x, y, reach, pal, 0.9 * (1 - a / 4.0))
        s.sparks(born, x, y, pal, n, seed=seed)
        if shake and 0 <= a <= 2: s._shake = ((shake, -shake, 1)[a], (1, 0, 0)[a])
    def gather(s, born, life, x, y, pal, n=14, r=24, seed=0):
        from rogue_pool_art import converge
        converge(s.c, s.g, s.f, x, y, born, life, 11500 + seed, n, r, cols(pal), light(pal))
    def slash(s, born, x, y, ang, half, w, pal='steel', life=4):
        from rogue_pool_art_3 import slash_line
        a = s.f - born
        if 0 <= a < life: slash_line(s.c, s.g, x, y, ang, half * (0.75 + 0.25 * min(1, a)), w * (1 - a / float(life)), (PAL[pal][0], PAL[pal][1], PAL[pal][2], K['white']), light(pal), 1 - a / float(life + 1))
    def foe(s, x, y, *hits, r=8.0, a=1.0):
        from warrior_pool_art import foe_sigil
        foe_sigil(s.c, s.g, x, y, s.t, r=r, hit=s.since(*hits), a=a)
    def trail(s, x0, y0, x1, y1, u, pal, n=6, r=1.6, arc=0.0):
        """Something bright on its way from one place to another, with its tail."""
        for i in range(n, -1, -1):
            q = u - i * 0.055
            if 0 <= q <= 1:
                x, y = lerp(x0, x1, q), lerp(y0, y1, q) - math.sin(q * math.pi) * arc; m = s.c.disc(x, y, max(0.6, r * (1 - i / float(n + 1)))); s.c.put(m, PAL[pal][3 if i == 0 else 2 if i < 3 else 1], 1 - i / float(n + 2)); s.g.add(m, light(pal), 0.9 * (1 - i / float(n + 1)))
    def ray(s, x0, y0, x1, y1, w, pal, a=1.0):
        dx, dy = x1 - x0, y1 - y0; ln = max(1e-6, math.hypot(dx, dy)); u = ((s.c.x - x0) * dx + (s.c.y - y0) * dy) / ln; v = np.abs((s.c.x - x0) * dy - (s.c.y - y0) * dx) / ln; m = (u >= 0) & (u <= ln) & (v <= w)
        s.c.put(m, PAL[pal][1], a); s.c.put(m & (v <= w * 0.62), PAL[pal][2], a); s.c.put(m & (v <= w * 0.3), K['white'], a); s.g.add(m, light(pal), 0.9 * a)
    def ward(s, x, y, size, a):
        from warrior_pool_art_4 import ward_n
        if a > 0.03: ward_n(s.c, s.g, x, y, size, a)
    def up(s, born, x, y, pal='red', n=3, life=8):
        from warrior_art import rising_chevrons
        rising_chevrons(s.c, s.g, s.f, x, y, born, life, PAL[pal][2], light(pal), n)
    def num(s, text, x, y, a, b, size=2, pal=None):
        from breaker_art import number
        if a <= s.f < b: q = s.f - a; number(s.c, s.g, text, x, y - (1 if q == 0 else 0), size, 0.9 if q < 2 else 0.5, None if pal is None else (PAL[pal][3], PAL[pal][2], PAL[pal][1], PAL[pal][0]))
    def multi(s, n, x, y, born=-9, size=2):
        from breaker_art import multi, pop_of
        multi(s.c, s.g, n, x, y, size, 0.6, pop_of(s.f, born))
    def times(s, x, y, k=1.0, ang=0.0, lit=0.6):
        from breaker_art import times
        times(s.c, s.g, x, y, k, lit, ang)
    def mana(s, x, y, k=1.8, gain=1.0):
        from rogue_pool_art import mana_drop
        if k > 0.3: mana_drop(s.c, s.g, x, y, k, gain)
    def card(s, x, y, kind='attack', k=1.0, ang=0.0, a=1.0, w=1.0, **kw):
        from strategy_art_5 import card
        if a > 0.03 and k > 0.05: card(s.c, s.g, x, y, kind, k, ang, w, a, f=s.f, **kw)
    def smoke(s, born, x, y, n=5, life=8, big=1.0, spread=3.0, seed=0, pal=None):
        from mage_pool_art import smoke
        smoke(s.c, s.f, born, x, y, n, life, 11800 + seed, spread, 1.2, big, None if pal is None else (PAL[pal][0], PAL[pal][1]))
    def shadow(s, x, y, rx, a=0.5): s.c.put(((s.c.x - x) / rx) ** 2 + ((s.c.y - y) / (rx * 0.22)) ** 2 <= 1, INK, a)
    def dust(s, seed, pal, n=6): motes(s.c, s.g, s.t, seed, n, (4, 8, 84, 48), PAL[pal][2], PAL[pal][1], light(pal), gain=0.35)

    def done(s, seed=0, pal='gold', dark=0.72, n=6):
        from warrior_art import shake
        s.dust(12000 + seed, pal, n); vignette(s.c, dark)
        if s._shake != (0, 0): shake(s.c, s.g, *s._shake)
        return s.c, s.g


def room(top, mid, low, floor, y=50):
    """A plain dark place in the colours of its card."""
    from breaker_art import night
    return lambda c, g, t: night(c, g, t, top, mid, low, floor, y)


# ---------------------------------------------------------------------------------------- the gallery
_PLACES = {}


def place(name):
    """A background by its name, wherever it was drawn."""
    if not _PLACES:
        import importlib
        for m in ('rogue_pool_art', 'rogue_pool_art_2', 'rogue_pool_art_3', 'rogue_pool_art_4', 'rogue_pool_art_5', 'rogue_pool_art_6', 'warrior_pool_art', 'warrior_pool_art_2', 'warrior_pool_art_3', 'warrior_pool_art_4',
                  'mage_pool_art', 'mage_pool_art_3', 'mage_pool_art_4', 'strategy_art'):
            for n, f in vars(importlib.import_module(m)).items():
                if callable(f) and getattr(f, '__module__', '') == m: _PLACES.setdefault(n, f)
    return _PLACES[name]


class Gallery:
    """The cards of a module: `@art('m_rosquilla', 'tavern', 12, 'pink', 'gold')` over a function that draws one frame on an S. CARDS is what export_game_card_art.py asks for."""

    def __init__(s): s.scenes, s.CARDS = {}, []

    def __call__(s, card, bg, still, spark='gold', mote='purple', dark=0.66):
        def keep(fn):
            back = place(bg) if isinstance(bg, str) else bg

            def frame(f):
                q = S(f, back); fn(q); return q.done(len(s.CARDS) + sum(map(ord, card)) % 97, mote, dark)
            rgb = lambda pal: tuple(int(round(v * 255)) for v in PAL[pal][2][:3])
            s.scenes[card] = frame; s.CARDS.append((card, card, still, rgb(spark), rgb(mote))); return fn
        return keep

    def render(s, card):
        out = [s.scenes[card](f) for f in range(FRAMES)]; return [b for b, _ in out], [g for _, g in out]
