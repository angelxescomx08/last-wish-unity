/* The viewer every enemy page shares: the sprite at 4x on the dungeon night with its halo, the animation picker, frame
   stepping and the strip of frames at combat size. It reads window.EnemyArt (set by the page's <script id="<id>-art">):
   ANIMATIONS, FRAME, EVENTS, INFO (Spanish captions) and durationsMs. */
(function () {
  'use strict';
  const A = window.EnemyArt;
  const root = document.getElementById('viewer');
  root.innerHTML = `
  <div class="work">
    <div class="stage"><canvas id="stage" aria-label="Enemigo animado"></canvas></div>
    <div class="side">
      <div class="label">Animación</div>
      <div class="picker" id="picker" role="group" aria-label="Animación"></div>
      <div class="controls">
        <button id="play" type="button">Pausa</button>
        <button id="prev" type="button" aria-label="Fotograma anterior">◀</button>
        <button id="next" type="button" aria-label="Fotograma siguiente">▶</button>
        <label><input id="halo" type="checkbox" checked> Halo de luz</label>
      </div>
      <div class="readout" id="readout"></div>
      <p class="note" id="note"></p>
    </div>
  </div>
  <div class="strip-wrap">
    <div class="label">Fotogramas a tamaño de combate</div>
    <div class="strip" id="strip"></div>
  </div>`;
  const STAGE_SCALE = Math.max(2, Math.min(4, Math.floor(512 / A.CW)));
  const stage = document.getElementById('stage');
  stage.width = A.CW * STAGE_SCALE; stage.height = A.CH * STAGE_SCALE;
  stage.parentElement.style.aspectRatio = `${A.CW} / ${A.CH}`;
  const EVENTS = {};
  for (const [name, ev] of Object.entries(A.EVENTS || {})) { EVENTS[name] = {}; (ev.strikes || []).forEach(f => { EVENTS[name][f] = 'golpe'; }); }
  const info = n => (A.INFO && A.INFO[n]) || [n, ''];
  const cache = {};
  function toCanvases(c, g) {
    const lit = document.createElement('canvas'), glow = document.createElement('canvas');
    lit.width = glow.width = A.CW; lit.height = glow.height = A.CH;
    const L = lit.getContext('2d').createImageData(A.CW, A.CH), G = glow.getContext('2d').createImageData(A.CW, A.CH);
    for (let i = 0; i < A.CW * A.CH; i++) {
      const o = i * 4;
      let r = c.px[o] + Math.min(4, g.px[o]) * 0.6, gg = c.px[o + 1] + Math.min(4, g.px[o + 1]) * 0.6, b = c.px[o + 2] + Math.min(4, g.px[o + 2]) * 0.6;
      const hot = Math.max(0, Math.max(r, gg, b) - 1) * 0.5;
      r = Math.min(1, Math.min(1, r) + hot); gg = Math.min(1, Math.min(1, gg) + hot); b = Math.min(1, Math.min(1, b) + hot);
      L.data[o] = r * 255 + 0.5; L.data[o + 1] = gg * 255 + 0.5; L.data[o + 2] = b * 255 + 0.5; L.data[o + 3] = c.px[o + 3] > 0.01 ? 255 : 0;
      G.data[o] = Math.min(1, g.px[o] / 2.5) * 255; G.data[o + 1] = Math.min(1, g.px[o + 1] / 2.5) * 255; G.data[o + 2] = Math.min(1, g.px[o + 2] / 2.5) * 255; G.data[o + 3] = 255;
    }
    lit.getContext('2d').putImageData(L, 0, 0); glow.getContext('2d').putImageData(G, 0, 0);
    return { lit, glow };
  }
  function frames(name) {
    if (!cache[name]) { const n = A.ANIMATIONS.find(a => a[0] === name)[1]; cache[name] = Array.from({ length: n }, (_, f) => toCanvases(...A.FRAME[name](f))); }
    return cache[name];
  }
  const strip = document.getElementById('strip'), readout = document.getElementById('readout'), note = document.getElementById('note');
  const playBtn = document.getElementById('play'), haloBox = document.getElementById('halo'), picker = document.getElementById('picker');
  let name = 'idle', frame = 0, playing = !window.matchMedia('(prefers-reduced-motion: reduce)').matches, acc = 0, last = 0, rest = 0;
  function paint(target, fr, scale, withHalo) {
    const t = target.getContext('2d'), sw = A.CW * scale, s = A.CH * scale, css = getComputedStyle(document.documentElement);
    t.fillStyle = css.getPropertyValue('--stage').trim() || '#1c1932'; t.fillRect(0, 0, sw, s);
    t.fillStyle = css.getPropertyValue('--stage-floor').trim() || '#120f22'; t.fillRect(0, A.GROUND * scale, sw, s - A.GROUND * scale);
    // the contact shadow the game draws under every figure (Presentation/Fx/GroundShadow.cs), here as a flat ellipse
    t.fillStyle = 'rgba(10, 6, 18, 0.75)'; t.beginPath(); t.ellipse(A.ROOT_X * scale, (A.GROUND - 0.5) * scale, (A.SHADOW_RX || 17) * scale, 2.4 * scale, 0, 0, Math.PI * 2); t.fill();
    t.imageSmoothingEnabled = false; t.drawImage(fr.lit, 0, 0, sw, s);
    if (!withHalo) return;
    t.save(); t.globalCompositeOperation = 'lighter'; t.imageSmoothingEnabled = true;
    t.filter = `blur(${1.4 * scale}px)`; t.globalAlpha = 0.55 * 0.9; t.drawImage(fr.glow, 0, 0, sw, s);
    t.filter = `blur(${4 * scale}px)`; t.globalAlpha = 0.55 * 1.1; t.drawImage(fr.glow, 0, 0, sw, s);
    t.restore();
  }
  function render() {
    const fr = frames(name);
    paint(stage, fr[frame], STAGE_SCALE, haloBox.checked);
    const n = fr.length, ev = (EVENTS[name] || {})[frame];
    readout.innerHTML = `Fotograma <b>${frame + 1}</b> / ${n} · ${A.durationsMs(n)[frame]} ms${ev ? ` · <b>${ev}</b>` : ''}`;
    strip.querySelectorAll('figure').forEach((el, i) => { el.dataset.on = String(i === frame); });
  }
  function buildStrip() {
    strip.textContent = '';
    frames(name).forEach((fr, i) => {
      const fig = document.createElement('figure'), cv = document.createElement('canvas'), cap = document.createElement('figcaption');
      cv.width = A.CW * 2; cv.height = A.CH * 2; cv.style.width = `${A.CW * 2}px`; cv.style.height = `${A.CH * 2}px`; paint(cv, fr, 2, true);
      cv.addEventListener('click', () => { frame = i; setPlaying(false); render(); });
      const ev = (EVENTS[name] || {})[i];
      cap.innerHTML = String(i + 1) + (ev ? ` <span class="ev">${ev}</span>` : '');
      fig.append(cv, cap); strip.append(fig);
    });
  }
  function select(n) {
    name = n; frame = 0; acc = 0; rest = 0;
    picker.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.anim === n)));
    note.innerHTML = `<strong>${info(n)[0]}.</strong> ${info(n)[1]}`;
    buildStrip(); render();
  }
  function setPlaying(v) { playing = v; playBtn.textContent = v ? 'Pausa' : 'Reproducir'; }
  A.ANIMATIONS.forEach(([n]) => {
    const b = document.createElement('button'); b.type = 'button'; b.dataset.anim = n; b.textContent = info(n)[0];
    b.addEventListener('click', () => select(n)); picker.append(b);
  });
  playBtn.addEventListener('click', () => setPlaying(!playing));
  document.getElementById('prev').addEventListener('click', () => { setPlaying(false); const n = frames(name).length; frame = (frame - 1 + n) % n; render(); });
  document.getElementById('next').addEventListener('click', () => { setPlaying(false); frame = (frame + 1) % frames(name).length; render(); });
  haloBox.addEventListener('change', render);
  function tick(now) {
    const dt = last ? Math.min(0.1, (now - last) / 1000) : 0; last = now;
    if (playing) {
      const fr = frames(name), n = fr.length, loop = A.ANIMATIONS.find(a => a[0] === name)[2];
      if (rest > 0) { rest -= dt; if (rest <= 0) { frame = 0; acc = 0; render(); } }
      else {
        acc += dt;
        const dur = A.durationsMs(n)[frame] / 1000;
        if (acc >= dur) {
          acc -= dur;
          if (frame === n - 1 && !loop) { rest = name === 'death' ? 1.6 : 0.6; }
          else { frame = (frame + 1) % n; render(); }
        }
      }
    }
    requestAnimationFrame(tick);
  }
  setPlaying(playing);
  select('idle');
  requestAnimationFrame(tick);
})();
