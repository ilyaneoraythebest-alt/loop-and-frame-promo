(() => {
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (calm) document.querySelectorAll('video[autoplay]').forEach(v => { v.removeAttribute('autoplay'); v.pause(); });
  // Catalogue: filter, and play a card only while it is on screen or under the pointer
  const cards = [...document.querySelectorAll('.kit-card')], btns = [...document.querySelectorAll('.filter-btn')];
  btns.forEach(b => b.addEventListener('click', () => {
    btns.forEach(x => { x.classList.toggle('active', x === b); x.setAttribute('aria-pressed', x === b); });
    cards.forEach(c => { c.hidden = b.dataset.f !== 'all' && c.dataset.cat !== b.dataset.f; });
  }));
  const play = v => { if (!v.src) v.src = v.dataset.src; v.play().then(() => v.classList.add('on')).catch(() => {}); };
  const stop = v => { v.pause(); v.classList.remove('on'); };
  if (!calm) {
    if (matchMedia('(hover: hover)').matches) cards.forEach(c => { const v = c.querySelector('video'); c.addEventListener('mouseenter', () => play(v)); c.addEventListener('mouseleave', () => stop(v)); });
    else if ('IntersectionObserver' in window) { const io = new IntersectionObserver(l => l.forEach(x => { const v = x.target.querySelector('video'); x.isIntersecting ? play(v) : stop(v); }), { threshold: .75 }); cards.forEach(c => io.observe(c)); }
  }
  // Phone preview with real files
  const s = document.getElementById('sim'); if (!s) return;
  const $ = i => document.getElementById(i), K = JSON.parse(s.dataset.kits), r = s.dataset.r, L = s.dataset.l;
  let i = 0, air = false, tm;
  const draw = () => { const k = K[i];
    $('sim-video').hidden = air; $('sim-room').hidden = $('sim-frame').hidden = !air;
    $('sim-room').src = `${r}media/sim/room-${k.room}.webp`; $('sim-frame').src = `${r}media/sim/${k.id}-frame.webp`; $('sim-alert').src = `${r}media/sim/${k.id}-alert-${L}.webp`; $('sim-name').textContent = k.n;
    const v = $('sim-video'), u = `${r}media/v/${k.id}-${L}.mp4`; if (!v.src.endsWith(u.replace(/^(\.\.\/)+/, ''))) { v.poster = `${r}media/p/${k.id}-${L}.webp`; v.src = u; } if (!air && !calm) v.play().catch(() => {}); if (air) v.pause();
    $('sim-mode').textContent = air ? $('sim-mode').dataset.open : $('sim-mode').dataset.air; };
  const show = () => { const a = $('sim-alert'); a.classList.add('on'); clearTimeout(tm); tm = setTimeout(() => a.classList.remove('on'), 3200); };
  $('sim-mode').onclick = () => { air = !air; draw(); if (air) setTimeout(show, 500); };
  $('sim-show').onclick = () => { if (!air) { air = true; draw(); } show(); };
  $('sim-next').onclick = () => { i = (i + 1) % K.length; draw(); if (air) setTimeout(show, 400); };
})();
