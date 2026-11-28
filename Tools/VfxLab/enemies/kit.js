/* Shared raster kit for the enemies drawn by code (docs/art-style.md section 3.1). It holds only the plumbing every page
   repeated: the palette, the Bayer-dithered raster, outline and rim light, curved spines with widths (the way a limb, a
   wing finger, a tail or a chain is written for ONE frame), the effect vocabulary (star4, sparks, smoke, motes, speed
   lines, crescents, rings) and the frame/export API that export_enemy_art.py reads. It draws nothing by itself: each page's
   <script id="<id>-art"> computes its whole figure as one label map per frame and writes every pose.
   The page loads it with <script src="kit.js">; the exporter puts it in front of the page's script when it runs Node. */
(function (root) {
  'use strict';
  const hex = h => [parseInt(h.slice(1, 3), 16) / 255, parseInt(h.slice(3, 5), 16) / 255, parseInt(h.slice(5, 7), 16) / 255];
  const ramp = a => a.map(hex);
  const mix = (a, b, t) => [a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t];
  const clamp01 = v => v < 0 ? 0 : v > 1 ? 1 : v;
  const smooth = (e0, e1, d) => clamp01((d - e0) / (e1 - e0));
  const sstep = (e0, e1, d) => { const t = smooth(e0, e1, d); return t * t * (3 - 2 * t); };
  const frac = v => v - Math.floor(v);
  const lerp = (a, b, t) => a + (b - a) * t;
  const easeOut = t => 1 - Math.pow(1 - clamp01(t), 3);
  const easeInOut = t => { t = clamp01(t); return t * t * (3 - 2 * t); };
  const rad = d => d * Math.PI / 180;

  const K = {};
  for (const [k, v] of Object.entries({
    ink: '#07050c', void1: '#04020a', rimc: '#58dcff', rimv: '#3a2163', white: '#ffffff',
    cyan1: '#137ea3', cyan2: '#2fc4e6', cyan3: '#8ff1ff', violet1: '#55248a', violet2: '#8a47cf', violet3: '#c79bff', violet4: '#f0e0ff',
    steel2: '#98a2c0', steel3: '#cdd5ec', steel4: '#f4f7ff', smoke0: '#2a2233', smoke1: '#3d3348', dust0: '#2b2433', dust1: '#3e3546',
    warm: '#f2b35e', ember: '#a8603a', gold: '#8a6a3a'
  })) K[k] = hex(v);
  const RAMPS = {
    cyan: ramp(['#0d3550', '#137ea3', '#2fc4e6', '#8ff1ff', '#e6feff']),
    violet: ramp(['#2d1346', '#55248a', '#8a47cf', '#c79bff', '#f0e0ff']),
    steel: ramp(['#3d435c', '#646d8c', '#98a2c0', '#cdd5ec', '#f4f7ff']),
    iron: ramp(['#0e0d17', '#191827', '#272639', '#3a3a52', '#53546f', '#767a96']),
    fire: ramp(['#3d0f14', '#8f2419', '#d9531e', '#f5973a', '#ffd47a', '#fff6dc']),
    gold: ramp(['#2e1f0e', '#4f3818', '#8a6a3a', '#c09a52', '#ecd28a']),
    bone: ramp(['#26212e', '#433c4e', '#6a6279', '#9a92a9', '#cbc4d6']),
    smoke: ramp(['#1c1724', '#2a2233', '#3d3348', '#544a62']),
    inner: ramp(['#040209', '#0a0614', '#130c22'])
  };
  const LIGHT = { cyan: [0.25, 0.85, 1.0], white: [1, 1, 1], violet: [0.6, 0.3, 1.0], blue: [0.2, 0.45, 1.0], warm: [1.0, 0.6, 0.25],
    fire: [1.0, 0.42, 0.1], ember: [1.0, 0.68, 0.3] };

  function rng(seed) { let s = seed >>> 0 || 1; return () => { s = (s + 0x6D2B79F5) >>> 0; let t = s; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
  const uni = (r, a, b) => a + (b - a) * r();
  const h2 = (x, y) => { let h = Math.imul(x | 0, 374761393) + Math.imul(y | 0, 668265263); h = Math.imul(h ^ (h >>> 13), 1274126177); return ((h ^ (h >>> 16)) >>> 0) / 4294967296; };
  const vnoise = (x, y) => {
    const xi = Math.floor(x), yi = Math.floor(y), fx = x - xi, fy = y - yi, sx = fx * fx * (3 - 2 * fx), sy = fy * fy * (3 - 2 * fy);
    const a = h2(xi, yi), b = h2(xi + 1, yi), c = h2(xi, yi + 1), d = h2(xi + 1, yi + 1);
    return a + (b - a) * sx + (c - a) * sy + (a - b - c + d) * sx * sy;
  };
  /** A cubic Bezier through four control points [x, y]. */
  const bez = (P, t) => { const s = 1 - t, k0 = s * s * s, k1 = 3 * s * s * t, k2 = 3 * s * t * t, k3 = t * t * t; return [k0 * P[0][0] + k1 * P[1][0] + k2 * P[2][0] + k3 * P[3][0], k0 * P[0][1] + k1 * P[1][1] + k2 * P[2][1] + k3 * P[3][1]]; };

  /** The raster of one cell size: canvases (paint and light), masks, Bayer dithering, outline, rims, spines, effects. */
  function raster(CW, CH, GROUND) {
    const N = CW * CH;
    const BAY = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]];
    const B = new Float32Array(N);
    for (let y = 0; y < CH; y++) for (let x = 0; x < CW; x++) B[y * CW + x] = (BAY[y % 4][x % 4] + 0.5) / 16;
    class Cv { constructor() { this.px = new Float32Array(N * 4); } }
    const val = (a, i) => typeof a === 'number' ? a : typeof a === 'function' ? a(i) : a[i];
    function put(c, m, col, a = 1) {
      for (let i = 0; i < N; i++) {
        if (!m[i]) continue;
        if (B[i] < val(a, i)) { const o = i * 4, cc = typeof col === 'function' ? col(i) : col; c.px[o] = cc[0]; c.px[o + 1] = cc[1]; c.px[o + 2] = cc[2]; c.px[o + 3] = 1; }
      }
    }
    function add(g, m, light, a = 1) {
      for (let i = 0; i < N; i++) {
        if (!m[i]) continue;
        const al = val(a, i), o = i * 4;
        g.px[o] += light[0] * al; g.px[o + 1] += light[1] * al; g.px[o + 2] += light[2] * al; g.px[o + 3] = 1;
      }
    }
    const idx = (x, y) => { x = Math.floor(x); y = Math.floor(y); return x < 0 || y < 0 || x >= CW || y >= CH ? -1 : y * CW + x; };
    function putPx(c, x, y, col, a = 1) {
      const i = idx(x, y); if (i < 0 || B[i] >= a) return;
      const o = i * 4; c.px[o] = col[0]; c.px[o + 1] = col[1]; c.px[o + 2] = col[2]; c.px[o + 3] = 1;
    }
    function addPx(g, x, y, light, a = 1) {
      const i = idx(x, y); if (i < 0) return;
      const o = i * 4; g.px[o] += light[0] * a; g.px[o + 1] += light[1] * a; g.px[o + 2] += light[2] * a; g.px[o + 3] = 1;
    }
    const mask = fn => { const m = new Uint8Array(N); for (let y = 0; y < CH; y++) for (let x = 0; x < CW; x++) { const i = y * CW + x; if (fn(x + 0.5, y + 0.5, i, x, y)) m[i] = 1; } return m; };
    const at = (m, x, y) => x >= 0 && y >= 0 && x < CW && y < CH ? m[y * CW + x] : 0;
    function dilate(m, diag = false) {
      const o = new Uint8Array(N);
      for (let y = 0; y < CH; y++) for (let x = 0; x < CW; x++) {
        const i = y * CW + x;
        o[i] = m[i] || at(m, x - 1, y) || at(m, x + 1, y) || at(m, x, y - 1) || at(m, x, y + 1) ||
          (diag && (at(m, x - 1, y - 1) || at(m, x + 1, y - 1) || at(m, x - 1, y + 1) || at(m, x + 1, y + 1))) ? 1 : 0;
      }
      return o;
    }
    const outline = m => { const d = dilate(m); for (let i = 0; i < N; i++) d[i] = d[i] && !m[i] ? 1 : 0; return d; };
    const nb = (m, dx, dy) => { const o = new Uint8Array(N); for (let y = 0; y < CH; y++) for (let x = 0; x < CW; x++) o[y * CW + x] = at(m, x + dx, y + dy); return o; };
    const up = m => nb(m, 0, -1), down = m => nb(m, 0, 1), left = m => nb(m, -1, 0), right = m => nb(m, 1, 0);
    const and = (...ms) => { const o = new Uint8Array(N); for (let i = 0; i < N; i++) { let v = 1; for (const m of ms) if (!m[i]) { v = 0; break; } o[i] = v; } return o; };
    const or = (...ms) => { const o = new Uint8Array(N); for (let i = 0; i < N; i++) { for (const m of ms) if (m[i]) { o[i] = 1; break; } } return o; };
    const not = m => { const o = new Uint8Array(N); for (let i = 0; i < N; i++) o[i] = m[i] ? 0 : 1; return o; };
    /** Pixels of the label map with any of these labels. */
    const is = (lab, ...ls) => { const s = new Set(ls); const m = new Uint8Array(N); for (let i = 0; i < N; i++) if (s.has(lab[i])) m[i] = 1; return m; };
    const solid = lab => { const m = new Uint8Array(N); for (let i = 0; i < N; i++) m[i] = lab[i] ? 1 : 0; return m; };
    /** Pixels whose 4-neighbour in the direction (dx, dy) is inside `of` (where one zone meets another). */
    const touching = (m, of, dx, dy) => and(m, nb(of, dx, dy));
    function line(x0, y0, x1, y1) {
      x0 = Math.round(x0); y0 = Math.round(y0); x1 = Math.round(x1); y1 = Math.round(y1);
      const pts = []; const dx = Math.abs(x1 - x0), dy = -Math.abs(y1 - y0), sx = x0 < x1 ? 1 : -1, sy = y0 < y1 ? 1 : -1;
      let err = dx + dy;
      for (;;) { pts.push([x0, y0]); if (x0 === x1 && y0 === y1) break; const e2 = 2 * err; if (e2 >= dy) { err += dy; x0 += sx; } if (e2 <= dx) { err += dx; y0 += sy; } }
      return pts;
    }
    function toneIdx(i, light, n, amp) { return Math.max(0, Math.min(n - 1, Math.floor(light * (n - 1) + 0.5 + (B[i] - 0.5) * amp))); }
    /** A zone painted with its ramp (dark -> light) by a light value 0..1 per pixel, dithered between tones. */
    function paintZone(c, m, rp, light, amp = 0.55) {
      for (let i = 0; i < N; i++) {
        if (!m[i]) continue;
        const col = rp[toneIdx(i, val(light, i), rp.length, amp)], o = i * 4;
        c.px[o] = col[0]; c.px[o + 1] = col[1]; c.px[o + 2] = col[2]; c.px[o + 3] = 1;
      }
    }
    /** The figure is opaque: light from effects drawn behind it must not shine through (clears the light under it). */
    function clearLight(g, m) { const mo = dilate(m); for (let i = 0; i < N; i++) if (mo[i]) { const o = i * 4; g.px[o] = g.px[o + 1] = g.px[o + 2] = 0; } }
    /** One figure: anything not 4-connected to the seed pixel is dropped. Returns how many pixels were dropped. */
    function keep(lab, seed) {
      for (let i = GROUND * CW; i < N; i++) lab[i] = 0;   // nothing below the floor: what reaches it is cut flat by it
      const reach = new Uint8Array(N), stack = [];
      let s = Array.isArray(seed) ? idx(seed[0], seed[1]) : seed;
      if (s < 0 || !lab[s]) {   // the seed fell on a gap or under the floor (a figure rising out of it): the nearest pixel
        const sx = Array.isArray(seed) ? seed[0] : (seed % CW), sy = Array.isArray(seed) ? seed[1] : (seed / CW) | 0;
        let best = 1e18; s = -1;
        for (let i = 0; i < N; i++) if (lab[i]) { const d = (i % CW + 0.5 - sx) ** 2 + (((i / CW) | 0) + 0.5 - sy) ** 2; if (d < best) { best = d; s = i; } }
      }
      if (s >= 0 && lab[s]) { reach[s] = 1; stack.push(s); }
      while (stack.length) {
        const i = stack.pop(), x = i % CW, y = (i / CW) | 0;
        if (x > 0 && !reach[i - 1] && lab[i - 1]) { reach[i - 1] = 1; stack.push(i - 1); }
        if (x < CW - 1 && !reach[i + 1] && lab[i + 1]) { reach[i + 1] = 1; stack.push(i + 1); }
        if (y > 0 && !reach[i - CW] && lab[i - CW]) { reach[i - CW] = 1; stack.push(i - CW); }
        if (y < CH - 1 && !reach[i + CW] && lab[i + CW]) { reach[i + CW] = 1; stack.push(i + CW); }
      }
      let lost = 0;
      for (let i = 0; i < N; i++) if (!reach[i] && lab[i]) { lab[i] = 0; lost++; }
      return lost;
    }
    /** Samples of a curved spine (cubic Bezier through P, four points in cell px) with its half width w(t) at each sample,
        its tangent (tx, ty) and the normal (nx, ny) on the side that hangs (down, or back when it runs vertically). */
    function spine(P, w, NS = 48) {
      const S = [];
      for (let k = 0; k <= NS; k++) {
        const t = k / NS, q = bez(P, t), q0 = bez(P, Math.max(0, t - 0.02)), q1 = bez(P, Math.min(1, t + 0.02));
        let tx = q1[0] - q0[0], ty = q1[1] - q0[1]; const tl = Math.hypot(tx, ty) || 1; tx /= tl; ty /= tl;
        let nx = -ty, ny = tx; if (ny < 0 || (Math.abs(ny) < 0.2 && nx < 0)) { nx = -nx; ny = -ny; }
        S.push({ x: q[0], y: q[1], r: typeof w === 'function' ? w(t) : w, t, tx, ty, nx, ny });
      }
      return S;
    }
    /** Writes a spine into the label map as discs along it (no straight bar, no pivot): each pixel takes the nearest
        disc; T: where along the spine (0..1), V: across it (-1 top/front side .. 1 the hanging side). `free(i)` says
        which pixels it may take (e.g. only empty ones for a limb behind the body). Returns the pixels it took. */
    function fillSpine(lab, L, S, free, aux = {}) {
      let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
      for (const s of S) { x0 = Math.min(x0, s.x - s.r); x1 = Math.max(x1, s.x + s.r); y0 = Math.min(y0, s.y - s.r); y1 = Math.max(y1, s.y + s.r); }
      const took = [];
      for (let y = Math.max(0, Math.floor(y0) - 1); y <= Math.min(CH - 1, Math.ceil(y1) + 1); y++)
        for (let x = Math.max(0, Math.floor(x0) - 1); x <= Math.min(CW - 1, Math.ceil(x1) + 1); x++) {
          const i = y * CW + x, px = x + 0.5, py = y + 0.5;
          if (free && !free(i)) continue;
          let best = 1e9, bk = 0;
          for (let k = 0; k < S.length; k++) { const s = S[k], dd = Math.hypot(px - s.x, py - s.y) - s.r; if (dd < best) { best = dd; bk = k; } }
          if (best > 0) continue;
          const s = S[bk];
          lab[i] = L; took.push(i);
          if (aux.T) aux.T[i] = s.t;
          if (aux.V) aux.V[i] = ((px - s.x) * s.nx + (py - s.y) * s.ny) / Math.max(0.5, s.r);
        }
      // the centre line stays one 4-connected path however thin it gets (samples further apart than a pixel are joined
      // by a line, and every diagonal step gets its corner)
      let prev = null;
      const mark = (q, s) => {
        const i = idx(q[0], q[1]); if (i < 0 || (free && !free(i) && lab[i] !== L)) return;
        if (lab[i] !== L) { lab[i] = L; took.push(i); if (aux.T) aux.T[i] = s.t; if (aux.V) aux.V[i] = 0; }
      };
      for (const s of S) {
        const p = [Math.floor(s.x), Math.floor(s.y)];
        const path = prev ? line(prev[0], prev[1], p[0], p[1]) : [p];
        let last = prev;
        for (const q of path) {
          if (last && q[0] !== last[0] && q[1] !== last[1]) mark([q[0], last[1]], s);
          mark(q, s); last = q;
        }
        prev = p;
      }
      return took;
    }
    /** A thin hooked stroke (a finger, a claw, a horn tip, a wisp): it starts at (x, y) heading `ang` (radians, screen),
        bends by `hook` towards the tip and thins from w0 to w1. 4-connected. Returns the tip. */
    function stroke(lab, L, x, y, ang, hook, len, w0, w1, free, T) {
      let cx = x, cy = y, prev = null; const step = 0.2;
      const mark = (xx, yy, v) => { const i = idx(xx, yy); if (i < 0 || (free && !free(i))) return; lab[i] = L; if (T) T[i] = v; };
      for (let s = 0; s <= len; s += step) {
        const v = s / len, a = ang + hook * Math.pow(v, 1.6), w = w0 * (1 - v) + w1 * v;
        for (let yy = Math.floor(cy - w - 1); yy <= cy + w + 1; yy++) for (let xx = Math.floor(cx - w - 1); xx <= cx + w + 1; xx++)
          if ((xx + 0.5 - cx) ** 2 + (yy + 0.5 - cy) ** 2 <= w * w) mark(xx, yy, v);
        const p = [Math.floor(cx), Math.floor(cy)];
        mark(p[0], p[1], v);
        if (prev && p[0] !== prev[0] && p[1] !== prev[1]) mark(p[0], prev[1], v);
        prev = p; cx += Math.cos(a) * step; cy += Math.sin(a) * step;
      }
      return [cx, cy];
    }
    function inPoly(P, x, y) {
      let inside = false;
      for (let i = 0, j = P.length - 1; i < P.length; j = i++) {
        const [xi, yi] = P[i], [xj, yj] = P[j];
        if ((yi > y) !== (yj > y) && x < (xj - xi) * (y - yi) / (yj - yi) + xi) inside = !inside;
      }
      return inside;
    }
    /** Writes the region inside a closed outline (e.g. a wing membrane between the bones of this frame). */
    function fillRegion(lab, L, P, free, aux) {
      let x0 = 1e9, y0 = 1e9, x1 = -1e9, y1 = -1e9;
      for (const [x, y] of P) { x0 = Math.min(x0, x); x1 = Math.max(x1, x); y0 = Math.min(y0, y); y1 = Math.max(y1, y); }
      for (let y = Math.max(0, Math.floor(y0)); y <= Math.min(CH - 1, Math.ceil(y1)); y++)
        for (let x = Math.max(0, Math.floor(x0)); x <= Math.min(CW - 1, Math.ceil(x1)); x++) {
          const i = y * CW + x; if (free && !free(i)) continue;
          if (inPoly(P, x + 0.5, y + 0.5)) { lab[i] = L; if (aux) aux(i, x + 0.5, y + 0.5); }
        }
    }
    /** Death: the figure comes apart from the shadow line up along a ragged line (two frequencies + dither).
        `level`: rows above the shadow line already gone. Returns the label map before it dissolved. */
    function fadeUp(lab, level) {
      const lab0 = Int8Array.from(lab);
      if (level <= -50) return lab0;
      for (let i = 0; i < N; i++) {
        if (!lab[i]) continue;
        const x = i % CW, y = (i / CW) | 0, rag = 2.2 * Math.sin(x * 0.55 + 1.3) + 1.4 * Math.sin(x * 1.37) + (B[i] - 0.5) * 3;
        if (GROUND - y < level + rag) lab[i] = 0;
      }
      return lab0;
    }
    /** The burning edge where the figure has already come apart (only the real edge glows). */
    function burnEdge(c, g, lab0, m, col, hot, light, gain = 0.5) {
      const gone = mask((x, y, i) => lab0[i] && !m[i]), edge = and(m, dilate(gone));
      put(c, edge, col); put(c, and(edge, mask((x, y, i) => B[i] < 0.4)), hot); add(g, edge, light, gain);
      return edge;
    }
    /** Rim light: cyan on the front (left, towards the hero) and on top in front of `topTo`, violet behind. `fig` is the
        part that takes a rim (no faces, eyes or thin parts). Thin parts get a highlight of their own ramp instead. */
    function rims(c, g, m, fig, o = {}) {
      const topTo = o.topTo ?? CW, gain = o.gain ?? 0.42, top = and(not(up(m)), mask(x => x < topTo));
      // o.topOnly: wide thin parts (wing membranes, cloth) take the cyan only on their upper edge, not on every stair step
      const rimC = and(fig, o.topOnly ? or(and(not(left(m)), not(o.topOnly)), top) : or(not(left(m)), top));
      const rimV = and(fig, not(right(m)), not(rimC));
      put(c, rimV, K.rimv, o.violet ?? 0.8);
      put(c, rimC, o.col || K.rimc); add(g, rimC, LIGHT.cyan, gain);
      return { rimC, rimV };
    }
    /** The hit flash over the whole figure. */
    function flash(c, m, k, col = hex('#fff4ee')) {
      if (k <= 0) return;
      for (let i = 0; i < N; i++) if (m[i]) { const w = k * 0.85, o = i * 4; c.px[o] = c.px[o] * (1 - w) + col[0] * w; c.px[o + 1] = c.px[o + 1] * (1 - w) + col[1] * w; c.px[o + 2] = c.px[o + 2] * (1 - w) + col[2] * w; }
    }
    const inCell = (x, y) => x >= 2 && y >= 2 && x < CW - 2 && y < CH - 2;
    // ------------------------------------------------------------------------------------------ effects
    /** The style's signature: a white core, arms that fade out, short diagonals when the arm is 3 or more. */
    function star4(c, g, x, y, arm, o = {}) {
      const core = o.core || K.white, col = o.col || RAMPS.cyan[3], edge = o.edge || RAMPS.cyan[2], light = o.light || LIGHT.cyan, gain = o.gain ?? 1, diag = o.diag ?? true;
      x = Math.floor(x); y = Math.floor(y);
      for (let i = 1; i <= arm; i++) {
        const k = i / (arm + 0.5), colr = k < 0.55 ? col : edge;
        for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { if (!inCell(x + dx * i, y + dy * i)) continue; putPx(c, x + dx * i + 0.5, y + dy * i + 0.5, colr); addPx(g, x + dx * i + 0.5, y + dy * i + 0.5, light, gain * (1 - k) * 0.9); }
      }
      if (diag && arm >= 3) for (const [dx, dy] of [[1, 1], [1, -1], [-1, 1], [-1, -1]]) for (let i = 1; i <= Math.max(1, Math.floor(arm / 3)); i++) { if (!inCell(x + dx * i, y + dy * i)) continue; putPx(c, x + dx * i + 0.5, y + dy * i + 0.5, edge); addPx(g, x + dx * i + 0.5, y + dy * i + 0.5, light, gain * 0.35); }
      if (inCell(x, y)) { putPx(c, x + 0.5, y + 0.5, core); addPx(g, x + 0.5, y + 0.5, LIGHT.white, gain * 1.2); }
    }
    /** Sparks thrown from (ox, oy) `age` frames ago, with gravity and a 1 px trail. o: hot, col, dark, light, grav, life. */
    function sparks(c, g, ox, oy, age, seed, count, speed, ang, spread, o = {}) {
      if (age <= 0) return;
      const grav = o.grav ?? 0.14, life = o.life ?? 7, hot = o.hot || RAMPS.cyan[4], col = o.col || RAMPS.cyan[2], dark = o.dark || RAMPS.cyan[1], light = o.light || LIGHT.cyan;
      const r = rng(seed);
      for (let i = 0; i < count; i++) {
        const a0 = ang + uni(r, -spread, spread), spd = uni(r, speed * 0.45, speed), lf = life * uni(r, 0.7, 1.0);
        if (age > lf) continue;
        const x = ox + Math.cos(a0) * spd * age, y = oy + Math.sin(a0) * spd * age + grav * age * age, k = 1 - age / (lf + 1);
        if (y >= GROUND || !inCell(x, y)) continue;
        if (o.solid && i % 2 === 0) { putPx(c, x, y, o.solid[1]); putPx(c, x + 1, y, o.solid[0]); continue; }
        putPx(c, x, y, age < 2.5 ? hot : col); addPx(g, x, y, light, k * (o.gain ?? 1));
        if (age < 4) for (const [qx, qy] of line(x, y, x - Math.cos(a0) * spd * 0.9, y - Math.sin(a0) * spd * 0.9 - grav * age * 1.5).slice(1)) { if (!inCell(qx, qy)) continue; putPx(c, qx + 0.5, qy + 0.5, dark, k); addPx(g, qx + 0.5, qy + 0.5, light, 0.3 * k * (o.gain ?? 1)); }
      }
    }
    /** Solid little puffs that rise and spread (smoke, dust, spores without light unless o.light). */
    function puffs(c, g, x, y, age, k, seed = 5, n = 6, o = {}) {
      if (k <= 0.05 || age <= 0) return;
      const q = rng(seed), lo = o.lo || K.smoke0, hi = o.hi || K.smoke1, rise = o.rise ?? 1.7, spread = o.spread ?? 4, grow = o.grow ?? 0.45;
      for (let j = 0; j < n; j++) {
        const cx = x + uni(q, -spread, spread) + age * uni(q, -0.6, 0.8) * (o.drift ?? 1), cy = y - age * uni(q, rise * 0.7, rise * 1.3), rr = (1.2 + grow * age) * uni(q, 0.7, 1.1) * k;
        for (let yy = Math.floor(cy - rr); yy <= cy + rr; yy++) for (let xx = Math.floor(cx - rr); xx <= cx + rr; xx++) {
          const e = Math.hypot(xx + 0.5 - cx, yy + 0.5 - cy) / rr; if (e > 1 || yy >= GROUND || !inCell(xx, yy)) continue;
          putPx(c, xx + 0.5, yy + 0.5, e < 0.55 && xx < cx ? hi : lo);
          if (o.light) addPx(g, xx + 0.5, yy + 0.5, o.light, (o.gain ?? 0.2) * (1 - e) * k);
        }
      }
    }
    /** Motes: 1 px points that rise waving and light up and fade with sin(pi u); the brightest become 5 px crosses.
        Integer cycles per loop, so the idle has no seam. */
    function motes(c, g, t, seed, count, area, o = {}) {
      const r = rng(seed); const [x0, y0, x1, y1] = area, cols = o.cols || [RAMPS.cyan[3], K.violet3], lights = o.lights || [LIGHT.cyan, LIGHT.violet], gain = o.gain ?? 0.6;
      for (let i = 0; i < count; i++) {
        const px = uni(r, x0, x1), phase = r(), cycles = r() < 0.7 ? 1 : 2, wob = uni(r, 1.0, 2.5);
        const u = frac(t * cycles + phase), y = y1 - u * (y1 - y0), x = px + Math.sin((u * 2 + phase) * Math.PI * 2) * wob, a = Math.sin(u * Math.PI);
        if (a < 0.2 || !inCell(x, y) || y >= GROUND) continue;
        const k = i % 3 === 0 ? 1 : 0, col = cols[k] || cols[0], lt = lights[k] || lights[0];
        if (o.under && o.under[idx(x, y)]) continue;
        putPx(c, x, y, col, Math.min(1, a * 1.4)); addPx(g, x, y, lt, gain * a);
        if (a > 0.85 && i % 4 === 1) for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { putPx(c, x + dx, y + dy, col, 0.6); addPx(g, x + dx, y + dy, lt, gain * 0.3); }
      }
    }
    /** 1 px speed lines behind something that moves along (ux, uy). */
    function speedLines(c, g, x, y, ux, uy, k, seed, o = {}) {
      if (k <= 0) return;
      const r = rng(seed), vx = -uy, vy = ux, count = o.count ?? 6, spread = o.spread ?? 8, len = o.len || [7, 12], start = o.start ?? 4;
      const cols = o.cols || [RAMPS.cyan[3], K.steel3], light = o.light || LIGHT.cyan;
      for (let i = 0; i < count; i++) {
        const off = uni(r, -spread, spread), st = start + uni(r, 0, 6), ln = uni(r, len[0], len[1]) * (0.6 + 0.4 * k);
        const sx = x - ux * st + vx * off, sy = y - uy * st + vy * off;
        for (const [qx, qy] of line(sx, sy, sx - ux * ln, sy - uy * ln)) { if (!inCell(qx, qy) || qy >= GROUND) continue; putPx(c, qx + 0.5, qy + 0.5, cols[i % 2], Math.min(1, k * 1.6)); addPx(g, qx + 0.5, qy + 0.5, light, 0.45 * k); }
      }
    }
    /** An elliptical ring 1 px wide (shockwaves, ground rings). */
    function ring(c, g, cx, cy, r, k, ry, o = {}) {
      if (k <= 0.02) return;
      ry = ry ?? r;
      const col = o.col || RAMPS.cyan[3], light = o.light || LIGHT.cyan, gain = o.gain ?? 0.8, from = o.from ?? 0, to = o.to ?? 1;
      const m = mask((x, y) => {
        if (!inCell(x, y) || (o.above && y >= GROUND)) return false;
        const a = frac(Math.atan2(y - cy, x - cx) / (2 * Math.PI)); if (a < from || a > to) return false;
        return Math.abs(Math.hypot((x - cx) / Math.max(r, 0.5), (y - cy) / Math.max(ry, 0.5)) - 1) * Math.max(r, ry) < 0.6;
      });
      put(c, m, col, k); add(g, m, light, gain * k);
    }
    /** A crescent swept round (cx, cy) from angle a0 (tail) to a1 (head): thick and white at the head, thinning into the
        accent at the tail. `from`..`to` (0..1) is the part drawn. o: cols [dark, mid, bright], light. */
    function crescent(c, g, cx, cy, r, a0, a1, from, to, k, o = {}) {
      if (k <= 0.02 || to <= from) return;
      const wmax = o.w ?? 1.8, cols = o.cols || [RAMPS.cyan[1], RAMPS.cyan[2], RAMPS.cyan[3]], light = o.light || LIGHT.cyan, ry = o.ry ?? 1;
      const steps = Math.ceil(Math.abs(a1 - a0) * r * 3);
      for (let s = 0; s <= steps; s++) {
        const v = s / steps; if (v < from || v > to) continue;
        const w = (v - from) / Math.max(1e-6, to - from), a = a0 + (a1 - a0) * v, x = cx + Math.cos(a) * r, y = cy + Math.sin(a) * r * ry;
        const rr = 0.35 + wmax * Math.pow(w, 1.6);
        for (let yy = Math.floor(y - rr - 1); yy <= y + rr + 1; yy++) for (let xx = Math.floor(x - rr - 1); xx <= x + rr + 1; xx++) {
          const dd = Math.hypot(xx + 0.5 - x, yy + 0.5 - y); if (dd > rr || !inCell(xx, yy) || yy >= GROUND) continue;
          const wk = w * k, hot = wk > 0.8 && dd < rr * 0.6, col = hot ? K.white : wk > 0.5 ? cols[2] : wk > 0.22 ? cols[1] : cols[0];
          putPx(c, xx + 0.5, yy + 0.5, col, wk > 0.1 ? 1 : 0.5);
          addPx(g, xx + 0.5, yy + 0.5, hot ? LIGHT.white : light, k * (0.15 + 0.7 * w));
        }
      }
    }
    /** A flame pixel by heat 0..1 (FIRE ramp, dithered), light in proportion. */
    function firePx(c, g, x, y, heat, gain = 1, F = RAMPS.fire) {
      const i = idx(x, y); if (i < 0 || y >= GROUND || !inCell(x, y)) return;
      const n = F.length - 1, tIdx = Math.max(0, Math.min(n, Math.floor(heat * n + 0.5 + (B[i] - 0.5) * 0.9)));
      putPx(c, x, y, F[tIdx]); addPx(g, x, y, tIdx >= n - 1 ? LIGHT.ember : LIGHT.fire, gain * (0.15 + 0.22 * tIdx * 5 / n));
    }
    /** Sound arcs (a screech, a wail, a caw) rolling out of (cx, cy) towards the hero: `count` arcs, one every 0.9 frames
        of `age`. o: cols [bright, a, b] (alternating), lights [la, lb], speed (px per frame), life (frames), span (half
        angle of the arc, radians), dir (the angle it rolls towards, default left), ry. */
    function arcs(c, g, cx, cy, age, o = {}) {
      const count = o.count ?? 3, cols = o.cols || [RAMPS.cyan[4], RAMPS.cyan[3], K.violet3], lights = o.lights || [LIGHT.cyan, LIGHT.violet];
      const speed = o.speed ?? 6.5, life = o.life ?? 5.5, span = o.span ?? 0.95, dir = o.dir ?? Math.PI, ry = o.ry ?? 0.85, gain = o.gain ?? 0.75;
      for (let j = 0; j < count; j++) {
        const a = age - j * 0.9; if (a <= 0) continue;
        const r = 4 + a * speed, k = 1 - a / life; if (k <= 0.05) continue;
        const n = Math.ceil(r * span * 2.6);
        for (let s = 0; s <= n; s++) {
          const v = s / n, ang = dir - span + 2 * span * v, edgeK = Math.sin(Math.PI * v);
          if (edgeK < 0.25) continue;
          const x = cx + Math.cos(ang) * r, y = cy + Math.sin(ang) * r * ry, alt = j % 2 === 1;
          if (!inCell(x, y) || y >= GROUND - 1) continue;
          putPx(c, x, y, k > 0.6 && edgeK > 0.8 ? cols[0] : alt ? cols[2] : cols[1], Math.min(1, k * 1.6 * edgeK));
          addPx(g, x, y, alt ? lights[1] : lights[0], gain * k * edgeK);
        }
      }
    }
    /** A bite: two crescents that close like jaws in front of (x, y). k: how strong; open: how wide. o: cols, light, w. */
    function bite(c, g, x, y, k, open, o = {}) {
      const r = (o.r ?? 6) + 3 * open, opt = { cols: o.cols, light: o.light, w: o.w ?? 1.6 };
      crescent(c, g, x, y - 1, r, Math.PI * 1.15, Math.PI * 0.62, 0, 1, k, opt);
      crescent(c, g, x, y + 2, r, Math.PI * 0.85, Math.PI * 1.38, 0, 1, k, opt);
    }
    /** Drops thrown from (x, y) `age` frames ago that fall (blood, slime, venom, sap). o: cols [dark, mid, bright], light,
        grav, vx [min, max], vy [min, max]. */
    function drops(c, g, x, y, age, seed = 3, n = 6, o = {}) {
      if (age < 0) return;
      const r = rng(seed), cols = o.cols || [RAMPS.cyan[1], RAMPS.cyan[2], RAMPS.cyan[3]], light = o.light || LIGHT.cyan, grav = o.grav ?? 0.28;
      const vxr = o.vx || [-1.2, 0.6], vyr = o.vy || [-1.2, 0.2];
      for (let i = 0; i < n; i++) {
        const vx = uni(r, vxr[0], vxr[1]), vy = uni(r, vyr[0], vyr[1]), lf = uni(r, 4, 6.5); if (age > lf) continue;
        const px = x + vx * age, py = y + vy * age + grav * age * age, k = 1 - age / (lf + 1);
        if (py >= GROUND - 1 || !inCell(px, py)) continue;
        putPx(c, px, py, age < 2 ? cols[2] : cols[1]); addPx(g, px, py, light, (o.gain ?? 0.5) * k);
        if (age < 3) putPx(c, px, py - 1, cols[0], 0.8);
      }
    }
    /** A hole or crack in the floor at (cx, GROUND): a flat dark ellipse `rx` wide with a lit lip (a summoned minion comes up
        out of it; drawn before the figure, which covers it). k 0..1: how open. */
    function hole(c, cx, rx, k, o = {}) {
      if (k <= 0.05) return;
      const w = rx * k, lip = o.lip || K.dust1, dark = o.dark || K.void1;
      for (let y = GROUND - 2; y <= GROUND + 1; y++) for (let x = Math.floor(cx - w - 1); x <= cx + w + 1; x++) {
        const e = Math.hypot((x + 0.5 - cx) / Math.max(1, w), (y + 0.5 - (GROUND - 0.5)) / 1.6);
        if (e > 1 || !inCell(x, y)) continue;
        putPx(c, x + 0.5, y + 0.5, e > 0.78 && y <= GROUND - 1 ? lip : dark);
      }
    }
    return { CW, CH, N, GROUND, B, Cv, val, put, add, putPx, addPx, idx, mask, at, dilate, outline, nb, up, down, left, right, and, or, not,
      is, solid, touching, line, toneIdx, paintZone, clearLight, keep, spine, fillSpine, stroke, inPoly, fillRegion, fadeUp, burnEdge,
      rims, flash, inCell, star4, sparks, puffs, motes, speedLines, ring, crescent, firePx, arcs, bite, drops, hole };
  }

  /** The frame and export API every page hands to export_enemy_art.py (and to page.js): idle loop, actions that end on
      idle frame 0, a death (and terminal clips) that ends on an empty frame, silhouettes for the one-mass check.
      spec: R (raster), ANIMATIONS [[name, frames, loop]], LOOP, FPS, ROOT_X, IDLE (pose defaults), idlePose(t, f),
      POSES { clip: [per-frame pose] }, figure(p) -> { lab, lost, ... }, draw(name, f, p, F, c, g, t), EVENTS, META,
      points() -> { chest, eyes, body, claw }, INFO (Spanish captions for the viewer). */
  function animation(spec) {
    const { R, ANIMATIONS, FPS = 12, LOOP = 24, IDLE, idlePose, POSES, figure, draw } = spec;
    const N_OF = {}, LOOPING = {};
    for (const [n, k, l] of ANIMATIONS) { N_OF[n] = k; LOOPING[n] = l; }
    const terminal = new Set((spec.META && spec.META.terminal) || []);
    const withP = (p, o) => Object.assign({}, p, o);
    const ends = name => name === 'death' || terminal.has(name);
    const endsOnIdle = name => name !== 'idle' && !ends(name) && !LOOPING[name];
    const poseOf = (name, f) => {
      if (name === 'idle') return idlePose(f / LOOP, f);
      const arr = POSES[name]; if (!arr || !arr.length) return idlePose(0, 0);
      return withP(IDLE, arr[Math.min(f, arr.length - 1)]);
    };
    const emptyAt = (name, f) => ends(name) && f === N_OF[name] - 1;
    const restAt = (name, f) => endsOnIdle(name) && f === N_OF[name] - 1;
    const timeOf = (name, f) => name === 'idle' ? f / LOOP : endsOnIdle(name) ? frac((f - (N_OF[name] - 1)) / LOOP) : frac(f / LOOP);
    const poseAt = (name, f) => restAt(name, f) ? idlePose(0, 0) : poseOf(name, f);
    function frame(name, f) {
      const c = new R.Cv(), g = new R.Cv();
      if (emptyAt(name, f)) return [c, g];
      if (restAt(name, f)) return frame('idle', 0);
      const p = poseOf(name, f), F = figure(p);
      draw(name, f, p, F, c, g, timeOf(name, f));
      return [c, g];
    }
    const FRAME = {}; for (const [n] of ANIMATIONS) FRAME[n] = f => frame(n, f);
    const silhouetteOf = (name, f) => emptyAt(name, f) ? new Uint8Array(R.N) : R.solid(figure(poseAt(name, f)).lab);
    const lostOf = (name, f) => emptyAt(name, f) ? 0 : figure(poseAt(name, f)).lost;
    const dissolving = (name, f) => ends(name) && (emptyAt(name, f) || (poseAt(name, f).fade || 0) > 0 || !!poseAt(name, f).apart);
    const durationsMs = n => Array.from({ length: n }, (_, i) => Math.round((i + 1) * 1000 / FPS) - Math.round(i * 1000 / FPS));
    return Object.assign({ CW: R.CW, CH: R.CH, GROUND: R.GROUND, FPS, LOOP, ROOT_X: spec.ROOT_X, ANIMATIONS, EVENTS: spec.EVENTS || {},
      META: spec.META || {}, FRAME, durationsMs, silhouetteOf, lostOf, dissolving, figure, pose: poseAt, render: (p, name = 'idle', f = 0, t = 0) => {
        const c = new R.Cv(), g = new R.Cv(); draw(name, f, p, figure(p), c, g, t); return [c, g];
      }, points: spec.points, INFO: spec.INFO || {}, TITLE: spec.TITLE || '' }, spec.extra || {});
  }

  root.EnemyKit = { hex, ramp, mix, clamp01, smooth, sstep, frac, lerp, easeOut, easeInOut, rad, K, RAMPS, LIGHT, rng, uni, h2, vnoise, bez,
    raster, animation };
})(typeof window !== 'undefined' ? window : globalThis);
