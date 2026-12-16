/* 年度紀事：左右滑動軌道。
   僅此頁使用；搬到 Enfold 時改用主題內建的「內容滑桿 Content Slider」即可不寫 JS。 */
(function () {
  document.querySelectorAll('.xrail').forEach(function (rail) {
    var track = rail.querySelector('.xtrack');
    var bar = rail.querySelector('.xprog i');
    var btns = rail.querySelectorAll('.xrail-btns button');
    if (!track) return;

    function step() {
      var li = track.querySelector('li');
      return li ? li.getBoundingClientRect().width + 16 : 320;
    }
    function sync() {
      var max = track.scrollWidth - track.clientWidth;
      var ratio = max > 0 ? track.scrollLeft / max : 1;
      if (bar) bar.style.width = (track.clientWidth / track.scrollWidth * 100) + '%';
      if (bar) bar.style.marginLeft = (ratio * (100 - track.clientWidth / track.scrollWidth * 100)) + '%';
      btns.forEach(function (b) {
        var d = Number(b.dataset.d);
        b.disabled = max <= 0 || (d < 0 ? track.scrollLeft <= 1 : track.scrollLeft >= max - 1);
      });
    }
    track.addEventListener('scroll', sync, { passive: true });
    window.addEventListener('resize', sync);
    sync();

    btns.forEach(function (b) {
      b.addEventListener('click', function () {
        track.scrollBy({ left: Number(b.dataset.d) * step(), behavior: 'smooth' });
      });
    });

    var down = false, sx = 0, sl = 0;
    track.addEventListener('pointerdown', function (e) {
      if (e.pointerType !== 'mouse') return;
      down = true; sx = e.clientX; sl = track.scrollLeft;
    });
    window.addEventListener('pointermove', function (e) {
      if (!down) return;
      if (Math.abs(e.clientX - sx) > 4) track.classList.add('drag');
      track.scrollLeft = sl - (e.clientX - sx);
    });
    window.addEventListener('pointerup', function () {
      down = false; track.classList.remove('drag');
    });
  });
})();
