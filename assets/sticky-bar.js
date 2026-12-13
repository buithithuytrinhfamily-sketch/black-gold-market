/* Thanh nút dính đáy màn hình, CHỈ trên điện thoại (thêm 13/12/2026, học từ IPS 17).
   Nút VIP (thêm 13/12 sau soi đối thủ) đi thẳng ô 6, ẩn trên chính trang /vip/.
   Nút Telegram đi qua cửa sổ xin email sẵn có (bgm-tg-gate), nên luồng là 2 → 3 → 1.
   GA4: track.js tự đo telegram_click / cta_gift_click; link_text có chữ "sticky" để tách riêng. */
(function () {
  if (document.getElementById('bgmSticky')) return;
  var css = '.bgm-sticky{display:none}@media(max-width:768px){.bgm-sticky{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:9000;gap:8px;padding:10px 12px calc(10px + env(safe-area-inset-bottom));background:#14110d;border-top:1px solid #3a2f1d;box-shadow:0 -6px 20px rgba(0,0,0,.25);transform:translateY(110%);transition:transform .25s ease}.bgm-sticky.is-on{transform:none}.bgm-sticky a{flex:1;display:flex;align-items:center;justify-content:center;min-height:46px;border-radius:10px;font:700 15px/1.2 Inter,system-ui,sans-serif;text-decoration:none;text-align:center}.bgm-sticky .s-tg{background:#e3b341;color:#14110d}.bgm-sticky .s-tg{flex:1.4}.bgm-sticky .s-gift{background:transparent;color:#f5e6c4;border:1px solid #6b5a36}.bgm-sticky .s-vip{flex:.8;background:#2a2116;color:#e3b341;border:1px solid #e3b341}@media(max-width:380px){.bgm-sticky a{font-size:13.5px}}body.has-bgm-sticky{padding-bottom:76px}}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);
  /* Dùng đúng link Telegram mà trang đang dùng, để số đo không lệch. */
  var first = document.querySelector('a[href*="t.me/"]');
  var tg = first ? first.getAttribute('href') : 'https://t.me/+SZITu2vhCUViODk1';
  var bar = document.createElement('div');
  bar.className = 'bgm-sticky'; bar.id = 'bgmSticky'; bar.setAttribute('role', 'region'); bar.setAttribute('aria-label', 'Quick links');
  bar.innerHTML = '<a class="s-tg" href="' + tg + '" target="_blank" rel="noopener">Join free Telegram<span hidden> sticky</span></a>' +
                  '<a class="s-gift" href="/blueprint/">Free Blueprint<span hidden> sticky</span></a>' +
                  (/^\/vip\//.test(location.pathname) ? '' : '<a class="s-vip" href="/vip/#tickets">VIP<span hidden> sticky</span></a>');
  document.body.appendChild(bar);
  document.body.classList.add('has-bgm-sticky');
  /* Hiện sau khi khách cuộn một chút, không che phần đầu trang. */
  function check() { if (window.scrollY > 300) bar.classList.add('is-on'); else bar.classList.remove('is-on'); }
  window.addEventListener('scroll', check, { passive: true }); check();
})();
