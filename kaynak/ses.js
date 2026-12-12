// ---- Flix Fabrika: the machines are the band. Loops of different lengths (six, eight, four) mesh like gears and only line up once a bar ----
const FAB_KIT = (() => {
  const ins = ({make, norm, modal, sin, exp, TAU, SR, rnd, lp, reson, osc, table, drop, burst, add}) => ({
    plate: [(f) => modal(f, 1.6, [[1, 1, 3], [1.51, .5, 5], [2.75, .5, 7], [4.1, .25, 12]], .12), [60, 70, 80]],
    pipe: [(f) => { const o = osc(table([1, .15, .4, .05, .12])), r = reson(); return norm(make(.7, (t) => (o(f) + .5 * r(rnd(), f * 2, 10) * exp(-t * 5)) * Math.min(1, t * 22) * Math.pow(1 - t / .7, .9))); }, [48, 58, 68]],
    piston: [() => { const r = reson(); return add(SR * .45, [drop(.3, 88, 48, 22, 12, .3), 1], [norm(make(.22, (t) => r(rnd(), 1900 + 2600 * t, 1) * sin(Math.PI * t / .22))), .3, .14]); }],
    cog: [() => add(SR * .06, [modal(1420, .05, [[1, 1, 95], [2.4, .5, 130]], .8), 1])], cog2: [() => add(SR * .06, [modal(980, .05, [[1, 1, 85], [2.1, .5, 120]], .8), 1])],
    belt: [() => { const l = lp(.06); return norm(make(.5, (t) => l(rnd()) * (.55 + .45 * sin(TAU * 12 * t)) * sin(Math.PI * t / .5))); }],
  });
  return {ins, sig: [0, 2, 7, 11], sigT: [0, .5, 1, 2], home: 'main', songs: {main: {g: 2.1, bpm: 92, root: 60, scale: 'lyd', beat: 24, acc: 'x.....', bars: 8, ch: [0, 0, 4, 4, 5, 5, 1, 1], t: [
    {i: 'piston', v: .3, p: ['x...........x...........']}, {i: 'cog', v: .13, pan: .35, p: ['x..o..x.']}, {i: 'cog2', v: .12, pan: -.35, p: ['..x.o.']}, {i: 'belt', v: .07, p: ['x...........']},
    {i: 'plate', v: .13, c: 1, pan: -.25, rv: .35, p: ['0...4.7...4.', '2...4.8...4.']}, {i: 'plate', v: .1, c: 1, o: 12, pan: .3, rv: .4, p: ['7.....4.']}, {i: 'pipe', v: .2, c: 1, o: -12, p: ['0...........4.....2.....', '0...........4...........']},
    {i: 'kalimba', v: .17, rv: .5, o: 12, p: ['', '', '4.....2.....1.....2.....', '4.......................', '', '', '6.....4.....2.....1.....', '0.......................']}]}}};
})();

// replaces the sounds of sfx.js (same names), after the game bundle has run. Every effect is one of the factory's own machines:
// plate (steel), pipe (steam organ), piston, cog wheels, belt. X.music is the separate music switch of the settings panel.
(function () {
  const X = window.__FSFX; if (!X || !window.FlixSes) return;
  const M = 'flix_fabrika_mus'; let mus = true; try { mus = localStorage.getItem(M) !== '0'; } catch (e) {}
  // busy: samples are only built here (without a Worker) while the main menu is open
  const s = FlixSes(Object.assign({musicVol: 0.5, sound: X.enabled, music: mus, busy: () => !document.body.classList.contains('menu'), fx: ['plate', 'pipe', 'piston', 'cog', 'cog2', 'belt', 'steam', 'coin', 'thud', 'boing', 'tick2']}, FAB_KIT)), h = s.hit; let n = 0; const last = {};
  const G = (name, gap, f) => { X[name] = (a) => { if (!X.enabled) return; const t = performance.now(); if (t - (last[name] || 0) < gap) return; last[name] = t; f(a); }; };
  s.play('main'); s.level(0.7);
  X.unlock = () => { if (!X.enabled) return; s.setSound(true); s.setMusic(mus); s.unlock(); }; X.suspend = (on) => s.hush(!!on); X.stats = () => s.stats();
  X.setMusic = (on) => { s.setSound(X.enabled); s.setMusic(on && mus); if (on) s.unlock(); };
  X.music = (on) => { if (on !== undefined) { mus = !!on; try { localStorage.setItem(M, mus ? '1' : '0'); } catch (e) {} s.setMusic(mus); if (mus) X.unlock(); } return mus; };
  G('step', 60, () => { h(n % 2 ? 'cog' : 'cog2', 60, {v: 0.05, rate: 0.6, j: 0.2}); n++; });
  G('click', 40, () => { h('cog', 60, {v: 0.22}); h('plate', s.deg(0, 1), {v: 0.1}); });
  G('nope', 80, () => { h('cog2', 60, {v: 0.3, rate: 0.8}); h('cog2', 60, {v: 0.28, t: 0.1, rate: 0.6}); h('pipe', s.deg(0), {v: 0.12, t: 0.02, bend: 0.9, len: 0.25}); });
  G('rotate', 200, () => { for (let i = 0; i < 8; i++) h(i % 2 ? 'cog2' : 'cog', 60, {v: 0.14, t: i * 0.085, rate: 1 + i * 0.05}); h('belt', 60, {v: 0.16}); h('piston', 60, {v: 0.3, t: 0.72}); });
  G('slide', 200, () => { h('belt', 60, {v: 0.3}); h('piston', 60, {v: 0.3, t: 0.45}); });
  G('thunk', 60, () => { h('piston', 60, {v: 0.5}); h('plate', s.deg(0), {v: 0.1, rv: 0.3, t: 0.03}); });
  G('chime', 60, (i) => [0, 1, 2].forEach((k) => h('plate', s.deg(k + (i || 0), 1), {v: 0.15, t: k * 0.07, rv: 0.45})));
  G('feather', 200, () => { s.duck(1.2, 0.35); s.sig('plate', {v: 0.3, o: 12, gap: 0.12}); s.sig('pipe', {v: 0.14, o: 0, gap: 0.12, t: 0.06}); });
  G('stamp', 60, () => { h('piston', 60, {v: 0.26, rate: 1.4}); });
  G('truck', 400, () => { for (const t of [0, 0.24]) { h('pipe', 55, {v: 0.2, t, len: 0.18}); h('pipe', 59, {v: 0.16, t, len: 0.18}); } h('steam', 60, {v: 0.2, rate: 0.5, t: 0.46}); });
  G('buy', 60, () => { h('piston', 60, {v: 0.3}); h('plate', s.deg(2, 1), {v: 0.22, t: 0.06}); h('plate', s.deg(4, 1), {v: 0.24, t: 0.14, rv: 0.35}); });
  G('coin', 50, () => h('coin', 60, {v: 0.16, j: 0.06})); G('tick', 40, () => h('tick2', 60, {v: 0.06}));
  G('milestone', 200, () => { s.duck(1.4, 0.3); s.sig('plate', {v: 0.36, o: 12}); s.sig('pipe', {v: 0.22, o: 0}); h('piston', 60, {v: 0.4}); h('steam', 60, {v: 0.18, t: 0.3}); });
  G('pick', 40, () => h('plate', s.deg(n++ % 5, 1), {v: 0.09})); G('drop', 40, () => { h('cog2', 60, {v: 0.14, j: 0.15}); h('pipe', s.deg(4 - (n++ % 4)), {v: 0.07, len: 0.2}); });
  G('pop', 40, () => { h('cog', 60, {v: 0.16, j: 0.15}); h('piston', 60, {v: 0.12, rate: 1.7, j: 0.1}); });
})();
