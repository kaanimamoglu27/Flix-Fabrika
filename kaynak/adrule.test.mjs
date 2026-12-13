import assert from 'node:assert/strict';
import { createInterRule, LOCK_MS } from './adrule.js';
const log = []; let t = 0;
const mk = () => createInterRule({ lock: async (ms) => { log.push('lock' + ms); t += ms; }, show: async () => { log.push('ad@' + t); return true; } });
// 1) hazırlanmış olsa bile düğme basılmadan reklam açılmaz
let r = mk(); r.arm(); await Promise.resolve(); assert.deepEqual(log, [], 'düğmesiz reklam açılmamalı');
// 2) hazır değilken Devam: reklam yok
assert.equal(await mk().onContinue(), false); assert.deepEqual(log, []);
// 3) hazır + Devam: önce 1 sn kilit, sonra reklam
assert.equal(LOCK_MS, 1000); assert.equal(await r.onContinue(), true); assert.deepEqual(log, ['lock1000', 'ad@1000']);
// 4) tek seferlik: ikinci Devam reklam açmaz
log.length = 0; assert.equal(await r.onContinue(), false); assert.deepEqual(log, []);
// 5) kilit sürerken ikinci basış çift reklam açmaz
r = mk(); r.arm(); const [a, b] = await Promise.all([r.onContinue(), r.onContinue()]); assert.equal(+a + +b, 1);
console.log('adrule: 5/5 geçti');
