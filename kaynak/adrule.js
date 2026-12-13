// Geçiş reklamı kuralı (Kaan): reklam kendiliğinden açılmaz. Doğal mola gelince yalnız "hazır" işaretlenir;
// reklam ancak oyuncu Devam / Tekrar gibi bir düğmeye bastıktan sonra ve 1 sn'lik dokunuş kilidinin ardından açılır.
export const LOCK_MS = 1000;
export function createInterRule({ show, lock }) {
  let due = false, busy = false;
  return {
    arm() { due = true; },
    isDue: () => due,
    async onContinue() { if (!due || busy) return false; busy = true; due = false; try { await lock(LOCK_MS); return await show(); } finally { busy = false; } },
  };
}
