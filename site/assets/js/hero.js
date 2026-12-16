/* 首頁主視覺輪播：自動播放 + 左右箭頭 + 可點擊指示 + 觸控滑動。
   搬到 Enfold 時改用主題內建的 Easy Slider（自動輪播與箭頭皆為選項），不需這支程式。 */
(function () {
  var hero = document.querySelector('.hero[data-slider]');
  if (!hero) return;

  var slides = hero.querySelectorAll('.hslide');
  var caps   = hero.querySelectorAll('.hcap');
  var dots   = hero.querySelectorAll('.hero-dots button');
  var n = slides.length;
  if (!n) return;

  var DUR = 7000, i = 0, timer = null;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function show(k) {
    i = (k % n + n) % n;
    for (var j = 0; j < n; j++) {
      slides[j].classList.toggle('is-active', j === i);
      if (caps[j]) caps[j].classList.toggle('is-active', j === i);
      if (dots[j]) {
        dots[j].classList.toggle('is-active', j === i);
        dots[j].setAttribute('aria-current', j === i ? 'true' : 'false');
      }
    }
  }
  function stop()  { if (timer) { clearInterval(timer); timer = null; } }
  function start() { if (reduce) return; stop(); timer = setInterval(function () { show(i + 1); }, DUR); }
  function go(k)   { show(k); start(); }

  var prev = hero.querySelector('.hero-nav.prev');
  var next = hero.querySelector('.hero-nav.next');
  if (prev) prev.addEventListener('click', function () { go(i - 1); });
  if (next) next.addEventListener('click', function () { go(i + 1); });
  Array.prototype.forEach.call(dots, function (d, k) {
    d.addEventListener('click', function () { go(k); });
  });

  // 滑鼠移入暫停、分頁切走暫停
  hero.addEventListener('mouseenter', stop);
  hero.addEventListener('mouseleave', start);
  document.addEventListener('visibilitychange', function () {
    if (document.hidden) stop(); else start();
  });

  // 鍵盤左右鍵
  hero.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowLeft')  { e.preventDefault(); go(i - 1); }
    if (e.key === 'ArrowRight') { e.preventDefault(); go(i + 1); }
  });

  // 觸控滑動
  var x0 = null;
  hero.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
  hero.addEventListener('touchend', function (e) {
    if (x0 === null) return;
    var dx = e.changedTouches[0].clientX - x0;
    if (Math.abs(dx) > 45) go(dx < 0 ? i + 1 : i - 1);
    x0 = null;
  }, { passive: true });

  hero.classList.add('is-ready');
  show(0);
  start();
})();
