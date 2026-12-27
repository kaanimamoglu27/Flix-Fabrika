// Flix Fabrika 2.7 — fabrika karnesi: oyuncunun gerçek fabrikasının fotoğrafı ve sayılarıyla 1080x1350 paylaşım kartı.
// Kart yalnız oyuncunun yaptığını gösterir; ödül yoktur. Gönderme işi app/www/flix-share.js içinde (window.FlixShare).
import { LANG } from './i18n.js';
import { PADS } from './config.js';
import { SV, fmt, factoryLevel, patronTier, factoryShot, patronShot } from './game.js';

const EN = LANG === 'en', tr6 = (s) => (window.FlixI18n ? FlixI18n.t(s) : s); // cümle, satırlara bölünmeden önce çevrilir
const TIER = { 'Çırak': 'APPRENTICE', 'Usta': 'MASTER', 'Şef': 'CHIEF', 'Patron': 'BOSS', 'Efsane': 'LEGEND' };
const W = 1080, H = 1350, NAVY = '#0b2a5e', RED = '#e22511', YEL = '#ffc20e', CREAM = '#fff7e8', LINE = '#ecdcc0';
export const karneText = () => EN ? `My FLIX factory reached level ${factoryLevel()}. How far will yours get?` : `FLIX fabrikam Sv ${factoryLevel()} oldu. Seninki kaça çıkar?`;

function stats() {
  const s = [[EN ? 'Areas opened' : 'Açılan bölüm', SV.unl.length + ' / ' + PADS.length], [EN ? 'Sales made' : 'Yapılan satış', fmt(SV.made || 0)]];
  if (SV.earn >= 0) s.push([EN ? 'Money earned' : 'Kazanılan para', '₺' + fmt(SV.earn)]); else if (SV.ipm >= 1) s.push([EN ? 'Income per minute' : 'Dakikada kazanç', '₺' + fmt(SV.ipm)]); // eski kayıtta toplam bilinmez, uydurulmaz
  s.push([EN ? 'Orders done' : 'Biten sipariş', fmt(SV.ctDone || 0)]); return s;
}
export async function drawKarne() {
  const F = (px, fam = 'BC') => fam === 'BC' ? `italic 900 ${px}px BC, 'Arial Narrow', sans-serif` : `${fam} ${px}px R, system-ui, sans-serif`;
  try { await Promise.all([document.fonts.load(F(80), 'Aış'), document.fonts.load(F(30, 700), 'Aış'), document.fonts.load(F(30, 800), 'Aış')]); } catch {}
  const logo = new Image(); logo.src = window.FLIX_LOGO; await logo.decode().catch(() => {});
  const cv = document.createElement('canvas'); cv.width = W; cv.height = H; const c = cv.getContext('2d');
  const rr = (x, y, w, h, r) => { c.beginPath(); c.roundRect(x, y, w, h, r); };
  const fit = (t, px, max, fam) => { c.font = F(px, fam); while (c.measureText(t).width > max && px > 18) c.font = F(--px, fam); return px; };
  const lines = (t, max) => { const o = []; let l = ''; for (const w of t.split(' ')) { const n = l ? l + ' ' + w : w; if (c.measureText(n).width > max && l) { o.push(l); l = w; } else l = n; } o.push(l); return o; };
  // zemin: lacivert fabrika duvarı ve ikaz şeridi
  c.fillStyle = NAVY; c.fillRect(0, 0, W, H); c.fillStyle = 'rgba(255,255,255,.035)'; for (let y = 0; y < H; y += 60) for (let x = (y / 60) % 2 ? -60 : 0; x < W; x += 120) c.fillRect(x + 3, y + 3, 114, 54);
  c.save(); c.beginPath(); c.rect(0, H - 34, W, 34); c.clip(); c.fillStyle = YEL; c.fillRect(0, H - 34, W, 34); c.fillStyle = '#1b1330'; for (let x = -40; x < W + 40; x += 68) { c.beginPath(); c.moveTo(x, H); c.lineTo(x + 34, H - 34); c.lineTo(x + 68, H - 34); c.lineTo(x + 34, H); c.fill(); } c.restore();
  // karne kağıdı
  c.save(); c.translate(W / 2, 520); c.rotate(-0.014); c.translate(-W / 2, -520);
  c.shadowColor = 'rgba(0,0,0,.4)'; c.shadowBlur = 34; c.shadowOffsetY = 16; c.fillStyle = CREAM; rr(54, 54, 972, 924, 30); c.fill(); c.shadowColor = 'transparent';
  c.save(); rr(54, 54, 972, 924, 30); c.clip(); c.fillStyle = RED; c.fillRect(54, 54, 972, 142); c.fillStyle = '#8a0f04'; c.fillRect(54, 196, 972, 8); c.restore();
  if (logo.width) { const h = 116; c.drawImage(logo, 80, 66, h * logo.width / logo.height, h); }
  c.textBaseline = 'alphabetic'; c.textAlign = 'left'; c.fillStyle = '#fff'; fit(EN ? 'FACTORY REPORT CARD' : 'FABRİKA KARNESİ', 104, 764); c.shadowColor = 'rgba(0,0,0,.3)'; c.shadowOffsetY = 5; c.fillText(EN ? 'FACTORY REPORT CARD' : 'FABRİKA KARNESİ', 226, 162); c.shadowColor = 'transparent'; c.shadowOffsetY = 0;
  // fotoğraf: oyuncunun fabrikası şu an nasılsa öyle
  const ph = factoryShot(888, 480); c.fillStyle = '#fff'; rr(84, 228, 912, 504, 18); c.fill(); c.strokeStyle = LINE; c.lineWidth = 3; c.stroke();
  c.save(); rr(96, 240, 888, 480, 10); c.clip(); c.drawImage(ph, 96, 240); c.restore();
  // karne satırları
  const st = stats(), cw = 446;
  st.forEach(([k, v], i) => { const x = 84 + (i % 2) * (cw + 20), y = 752 + Math.floor(i / 2) * 104; c.fillStyle = '#fff'; rr(x, y, cw, 92, 18); c.fill(); c.strokeStyle = LINE; c.lineWidth = 3; c.stroke();
    c.fillStyle = '#5a6784'; const vw = (() => { fit(v, 58, 220); return c.measureText(v).width; })(); fit(k, 29, cw - 62 - vw, 700); c.fillText(k, x + 22, y + 56); fit(v, 58, 220); c.fillStyle = NAVY; c.textAlign = 'right'; c.fillText(v, x + cw - 24, y + 66); c.textAlign = 'left'; });
  c.restore();
  // damga: fabrika seviyesi
  const lv = String(factoryLevel()), tn = patronTier()[2]; c.save(); c.translate(884, 330); c.rotate(0.12);
  c.shadowColor = 'rgba(0,0,0,.35)'; c.shadowBlur = 18; c.shadowOffsetY = 8; c.beginPath(); for (let i = 0; i < 48; i++) { const a = i / 48 * Math.PI * 2, r = i % 2 ? 146 : 134; c.lineTo(Math.cos(a) * r, Math.sin(a) * r); } c.closePath(); c.fillStyle = YEL; c.fill(); c.shadowColor = 'transparent'; c.shadowOffsetY = 0;
  c.beginPath(); c.arc(0, 0, 118, 0, 7); c.lineWidth = 6; c.strokeStyle = '#3b2508'; c.stroke(); c.fillStyle = '#3b2508'; c.textAlign = 'center'; c.font = F(34); c.fillText(EN ? 'LEVEL' : 'SEVİYE', 0, -56); fit(lv, 138, 200); c.fillStyle = RED; c.fillText(lv, -4, 48); c.fillStyle = '#3b2508'; fit(EN ? TIER[tn] || tn : tn.toLocaleUpperCase('tr-TR'), 36, 160); c.fillText(EN ? TIER[tn] || tn : tn.toLocaleUpperCase('tr-TR'), 0, 88); c.restore();
  // patron ve meydan okuma balonu
  const bx = 60, by = 1010, bw = 640, bh = 176; c.fillStyle = '#fff'; c.beginPath(); c.moveTo(bx + bw - 60, by + 60); c.lineTo(bx + bw + 62, by + 104); c.lineTo(bx + bw - 60, by + 132); c.fill(); rr(bx, by, bw, bh, 34); c.fill();
  c.fillStyle = NAVY; const dare = EN ? `My factory is level ${lv}. How far will yours get?` : tr6(`Benim fabrikam Sv ${lv}. Seninki kaça çıkar?`); let px = 62; c.font = F(px); let ls = lines(dare, bw - 60); while (ls.length > 2 && px > 34) { c.font = F(px -= 2); ls = lines(dare, bw - 60); }
  c.textAlign = 'left'; ls.forEach((l, i) => c.fillText(l, bx + 32, by + bh / 2 + px * 0.34 + (i - (ls.length - 1) / 2) * px * 1.08));
  c.save(); c.beginPath(); c.arc(880, 1148, 152, 0, 7); c.fillStyle = '#fff'; c.fill(); c.beginPath(); c.arc(880, 1148, 142, 0, 7); c.clip(); c.drawImage(patronShot(320), 738, 1006, 284, 284); c.restore();
  // oyunun adı ve nereden indirildiği
  c.fillStyle = YEL; c.font = F(74); (c.rawText || c.fillText).call(c, 'FLIX FABRİKA', 60, 1256) /* mağazadaki ad, çevrilmez */; c.fillStyle = '#fff'; fit(EN ? 'Play free · flixgamestudios.com' : 'Ücretsiz oyna · flixgamestudios.com', 31, 640, 700); c.fillText(EN ? 'Play free · flixgamestudios.com' : 'Ücretsiz oyna · flixgamestudios.com', 62, 1300);
  if (window.FlixGun) FlixGun.seal(c, 988, 1012, 80);
  return cv;
}
