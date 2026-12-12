// ---- Flix Fabrika: the machines are the band. Cogs (marimba), presses (wood, anvil), steam on the off-beats, and a music box on top ----
const FAB_SONGS = (() => {
  const A = ['0...4...3...7...', '6.5.4...2.......', '0...4...3...9...', '8.7.5...4.......'], B = ['7...5...4...2...', '5...4...2.......', '3...5...4...1...', '4.......7.......'], R = ['', '', '', ''];
  return {main: {g: 1.6, bpm: 80, root: 60, scale: 'lyd', bars: 20, ch: [0, 5, 1, 4, 0, 5, 3, 4], t: [{i: 'marimba', v: 0.17, c: 1, o: -12, pan: -0.25, p: ['0.4.2.4.7.4.2.4.', '0.4.2.4.9.7.4.2.']}, {i: 'kalimba', i2: 'bell', v: 0.17, rv: 0.6, pan: 0.15, p: [...R, ...A, ...R, ...B, ...A]}, {i: 'pad', v: 0.07, c: 1, o: -12, k: [0, 2, 4], rv: 0.4, p: ['x...............']}, {i: 'bass', v: 0.24, c: 1, o: -24, p: ['0.......0.....4.']}, {i: 'wood2', v: 0.09, pan: 0.35, p: ['x..o..x...x.....']}, {i: 'steam', v: 0.04, pan: -0.4, p: ['', '', '', '........x.......']}, {i: 'anvil', v: 0.03, rv: 0.5, pan: 0.4, p: ['', '....x...........']}, {i: 'kick', v: 0.2, p: ['x.......x.......']}]}};
})();
// replaces the sounds of sfx.js (same names), after the game bundle has run
(function () {
  const X = window.__FSFX; if (!X || !window.FlixSes) return;
  const s = FlixSes({songs: FAB_SONGS, home: 'main', musicVol: 0.5, sound: X.enabled, fx: ['marimba', 'wood', 'wood2', 'steam', 'anvil', 'kalimba', 'bell', 'coin', 'thud', 'boing', 'tek', 'cow']}), h = s.hit; let n = 0; const last = {};
  const G = (name, gap, f) => { X[name] = (a) => { if (!X.enabled) return; const t = performance.now(); if (t - (last[name] || 0) < gap) return; last[name] = t; f(a); }; };
  s.play('main'); s.level(0.7);
  X.unlock = () => { if (!X.enabled) return; s.setSound(true); s.unlock(); }; X.suspend = (on) => s.hush(!!on); X.setMusic = (on) => { s.setSound(X.enabled); s.setMusic(on); if (on) s.unlock(); }; X.stats = () => s.stats();
  G('step', 60, () => { h('tek', 60, {v: 0.09, rate: 0.7, j: 0.2}); n++; if (n % 4 === 0) h('marimba', s.deg((n / 4) % 4), {v: 0.07}); });
  G('click', 40, () => { h('wood', 60, {v: 0.25}); h('kalimba', s.deg(0, 1), {v: 0.14}); });
  G('nope', 80, () => { h('wood2', 60, {v: 0.3}); h('wood2', 60, {v: 0.26, t: 0.1, rate: 0.78}); });
  G('rotate', 200, () => { for (let i = 0; i < 8; i++) h('wood2', 60, {v: 0.13, t: i * 0.085, rate: 1 + i * 0.06}); h('steam', 60, {v: 0.14, rate: 0.7}); h('anvil', 60, {v: 0.12, t: 0.72, rv: 0.4}); });
  G('slide', 200, () => { h('steam', 60, {v: 0.2, rate: 0.6}); h('thud', 60, {v: 0.25, t: 0.5}); });
  G('thunk', 60, () => { h('thud', 60, {v: 0.5}); h('anvil', 60, {v: 0.12, rate: 0.7, rv: 0.3, t: 0.03}); });
  G('chime', 60, (i) => [0, 1, 2].forEach((k) => h('bell', s.deg(k + (i || 0), 1), {v: 0.15, t: k * 0.07, rv: 0.5})));
  G('feather', 200, () => { s.duck(1.2, 0.35); s.sig('kalimba', {v: 0.32, o: 12, gap: 0.12}); s.sig('bell', {v: 0.14, o: 24, gap: 0.12, t: 0.06}); });
  G('stamp', 60, () => { h('thud', 60, {v: 0.24, rate: 1.5}); h('steam', 60, {v: 0.06, rate: 2}); });
  G('truck', 400, () => { h('cow', 60, {v: 0.14, rate: 0.62}); h('cow', 60, {v: 0.14, rate: 0.62, t: 0.2}); h('steam', 60, {v: 0.2, rate: 0.5, t: 0.4}); });
  G('buy', 60, () => { h('anvil', 60, {v: 0.16, rv: 0.3}); h('kalimba', s.deg(2, 1), {v: 0.26, t: 0.05}); h('kalimba', s.deg(4, 1), {v: 0.26, t: 0.12, rv: 0.3}); });
  G('coin', 50, () => h('coin', 60, {v: 0.16, j: 0.06})); G('tick', 40, () => h('tick2', 60, {v: 0.06}));
  G('milestone', 200, () => { s.duck(1.2, 0.3); s.sig('marimba', {v: 0.4, o: 12}); s.sig('bell', {v: 0.2, o: 12}); h('steam', 60, {v: 0.18, t: 0.36}); });
  G('pick', 40, () => h('kalimba', s.deg(n++ % 5, 1), {v: 0.13})); G('drop', 40, () => { h('wood2', 60, {v: 0.12, j: 0.15}); h('marimba', s.deg(4 - (n++ % 4)), {v: 0.1}); });
  G('pop', 40, () => { h('boing', 60, {v: 0.2, rate: 1.4, j: 0.15}); });
})();
