/* Android only: the main menu's FLIX RUSH / FLIX 3 2 1 buttons and promo cards point at the App Store.
   Until those games are on Google Play, hide the menu buttons and the shop's list and never open an App Store link on Android. */
(function () {
  var C = window.Capacitor;
  if (!C || !C.getPlatform || C.getPlatform() !== 'android') return;
  var st = document.createElement('style'); st.textContent = '#mmPromo,#shBody .promo{display:none!important}';
  (document.head || document.documentElement).appendChild(st);
  var open = window.open;
  window.open = function (u) { if (typeof u === 'string' && u.indexOf('apps.apple.com') >= 0) return null; return open.apply(window, arguments); };
})();
