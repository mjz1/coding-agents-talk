// Paste into the browser pane's javascript tool with the deck open. Steps every slide to its last step and
// reports any whose content passes y=690 (the footer zone) or x=1240, plus images that failed to load.
(() => {
  const bad = [];
  window.deck.slides.forEach((s, i) => {
    window.deck.go(i, true);
    const sr = s.getBoundingClientRect(), k = sr.width / 1280;
    let b = 0, r = 0;
    s.querySelectorAll('*').forEach(e => {
      const q = e.getBoundingClientRect();
      if (!q.width || e.closest('.foot,.mtrack,.sbar,.bloat,.neck svg,.burst')) return;
      b = Math.max(b, (q.bottom - sr.top) / k); r = Math.max(r, (q.right - sr.left) / k);
    });
    if (b > 690 || r > 1240) bad.push({slide: s.dataset.title, bottom: Math.round(b), right: Math.round(r)});
  });
  const broken = [...document.images].filter(i => !i.naturalWidth && !i.classList.contains('slot')).map(i => i.getAttribute('src'));
  window.deck.go(0);
  return JSON.stringify({slides: window.deck.slides.length, overflow: bad, brokenImages: broken});
})()
