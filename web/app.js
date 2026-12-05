// redgreen gallery: theme filter, search, and a lightbox with zoom, keyboard and swipe.
// Everything here is an enhancement: without it, each frame links to its own page.
(() => {
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const wall = $('.wall');

  // Illustration pages: arrow keys follow the previous / next links.
  if (!wall) {
    addEventListener('keydown', e => {
      if (e.altKey || e.ctrlKey || e.metaKey || /INPUT|TEXTAREA/.test(e.target.tagName)) return;
      const a = e.key === 'ArrowLeft' ? $('.pager .prev') : e.key === 'ArrowRight' ? $('.pager .next') : null;
      if (a) location.href = a.href;
    });
    const copy = $('[data-copy]');
    if (copy && navigator.clipboard) {
      copy.hidden = false;
      copy.onclick = () => navigator.clipboard.writeText(copy.dataset.copy).then(() => {
        const text = copy.textContent;
        copy.textContent = 'Copied';
        setTimeout(() => { copy.textContent = text; }, 1600);
      });
    }
    return;
  }

  // ---- Filter + search ---------------------------------------------------------------
  const works = $$('.work'), chips = $$('.chip'), search = $('.search');
  const status = $('.status'), empty = $('.empty');
  const params = new URLSearchParams(location.search);
  let theme = chips.some(c => c.dataset.theme === params.get('theme')) ? params.get('theme') : '';
  search.value = params.get('q') || '';

  const visible = () => works.filter(w => !w.hidden);

  function apply(push) {
    const q = search.value.trim().toLowerCase();
    works.forEach(w => { w.hidden = !((!theme || w.dataset.theme === theme) && (!q || w.dataset.text.includes(q))); });
    chips.forEach(c => c.setAttribute('aria-pressed', String(c.dataset.theme === theme)));
    const n = visible().length;
    status.textContent = n === works.length ? `${n} illustrations` : `${n} of ${works.length} illustrations`;
    empty.hidden = n > 0;
    if (push) {
      const p = new URLSearchParams();
      if (theme) p.set('theme', theme);
      if (q) p.set('q', q);
      const query = p.toString();
      history.replaceState(null, '', (query ? '?' + query : location.pathname) + location.hash);
    }
  }
  chips.forEach(c => c.addEventListener('click', () => { theme = c.dataset.theme; apply(true); }));
  search.addEventListener('input', () => apply(true));
  $('.empty button').addEventListener('click', () => { theme = ''; search.value = ''; apply(true); search.focus(); });
  addEventListener('keydown', e => {
    if (e.key === '/' && document.activeElement !== search && !lb.open) { e.preventDefault(); search.focus(); }
  });

  // ---- Lightbox ----------------------------------------------------------------------
  const lb = $('.lb'), stage = $('.lb-stage'), img = $('img', stage), bar = $('.lb-bar');
  const zoomBtn = $('[data-act=zoom]');
  let current = null;

  const idOf = w => $('a', w).getAttribute('href').replace(/\/$/, '');

  function show(work) {
    current = work;
    const id = idOf(work), thumb = $('img', work);
    zoom(false);
    // Never leave the previous picture up: show this one's thumbnail at once, swap in the full size once it has loaded.
    img.removeAttribute('srcset');
    img.src = `thumbs/${id}.png`;
    img.alt = thumb.alt;
    const srcset = `images/${id}.png 1080w, large/${id}.png 2160w`;
    const load = (retry) => {
      const full = new Image();
      full.sizes = img.sizes;
      full.srcset = srcset;
      full.src = `images/${id}.png` + (retry ? `?r=${Date.now()}` : '');
      full.decode().then(() => {
        if (current !== work) return;
        img.src = full.src;
        if (!retry) img.srcset = srcset;  // the same URLs as `full`: served from cache, and zoom can still pick large/
      }, () => { if (!retry && current === work) setTimeout(() => load(true), 800); });  // one retry, then keep the thumbnail
    };
    $('.lb-no').textContent = $('.mono', work).textContent;
    $('.lb-title').textContent = $('h2', work).textContent;
    $('.lb-cap').textContent = $('.plate p', work).textContent;
    const list = visible();
    $('.lb-pos').textContent = `${list.indexOf(work) + 1} of ${list.length}`;
    $('[data-act=page]').href = `${id}/`;
    const dl = $('[data-act=download]');
    dl.href = `images/${id}.png`;
    dl.download = `redgreen-${id}.png`;
    if (!lb.open) lb.showModal();
    sizes();
    load(false);
    history.replaceState(null, '', location.pathname + location.search + '#' + id);
    for (const step of [-1, 1]) {  // warm the neighbours
      const next = list[list.indexOf(work) + step];
      if (next) new Image().src = `images/${idOf(next)}.png`;
    }
  }

  function sizes() {
    lb.style.setProperty('--bar', bar.offsetHeight + 'px');
    img.sizes = lb.classList.contains('zoomed') ? '170vmin' : `min(100vw, ${Math.max(200, innerHeight - bar.offsetHeight)}px)`;
  }

  function move(step) {
    const list = visible(), i = list.indexOf(current);
    if (list.length) show(list[(i + step + list.length) % list.length]);
  }

  function zoom(on, at) {
    lb.classList.toggle('zoomed', on);
    zoomBtn.setAttribute('aria-pressed', String(on));
    zoomBtn.textContent = on ? '−' : '+';
    zoomBtn.setAttribute('aria-label', on ? 'Zoom out' : 'Zoom in');
    sizes();
    if (on) {  // keep the clicked point under the cursor, or centre
      const fx = at ? at[0] : .5, fy = at ? at[1] : .5;
      stage.scrollLeft = img.offsetWidth * fx - stage.clientWidth / 2;
      stage.scrollTop = img.offsetHeight * fy - stage.clientHeight / 2;
    }
  }

  works.forEach(w => $('a', w).addEventListener('click', e => {
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button || !lb.showModal) return;
    e.preventDefault();
    show(w);
  }));

  lb.addEventListener('click', e => {
    const act = e.target.closest('[data-act]')?.dataset.act;
    if (act === 'close') lb.close();
    else if (act === 'prev') move(-1);
    else if (act === 'next') move(1);
    else if (act === 'zoom') zoom(!lb.classList.contains('zoomed'));
    else if (e.target === stage) lb.close();
  });
  img.addEventListener('click', e => {
    if (dragged) return;
    const r = img.getBoundingClientRect();
    zoom(!lb.classList.contains('zoomed'), [(e.clientX - r.left) / r.width, (e.clientY - r.top) / r.height]);
  });
  lb.addEventListener('close', () => {
    zoom(false);
    history.replaceState(null, '', location.pathname + location.search);
    const a = current && $('a', current);
    if (a) { a.focus({ preventScroll: true }); a.scrollIntoView({ block: 'nearest' }); }
    current = null;
  });
  lb.addEventListener('keydown', e => {
    if (e.altKey || e.ctrlKey || e.metaKey) return;
    if (e.key === 'ArrowLeft') move(-1);
    else if (e.key === 'ArrowRight') move(1);
    else if (e.key === '+' || e.key === '=' || e.key === 'z') zoom(true);
    else if (e.key === '-' || e.key === '0') zoom(false);
    else return;
    e.preventDefault();
  });
  addEventListener('resize', () => lb.open && sizes());

  // Swipe to navigate (fit view); drag to pan with a mouse (zoomed view).
  let start = null, dragged = false;
  stage.addEventListener('pointerdown', e => {
    dragged = false;
    start = { x: e.clientX, y: e.clientY, left: stage.scrollLeft, top: stage.scrollTop, type: e.pointerType };
  });
  stage.addEventListener('pointermove', e => {
    if (!start || start.type !== 'mouse' || !lb.classList.contains('zoomed') || !e.buttons) return;
    const dx = e.clientX - start.x, dy = e.clientY - start.y;
    if (Math.abs(dx) + Math.abs(dy) > 5) { dragged = true; stage.classList.add('drag'); }
    stage.scrollLeft = start.left - dx;
    stage.scrollTop = start.top - dy;
  });
  const end = e => {
    stage.classList.remove('drag');
    if (start && start.type !== 'mouse' && !lb.classList.contains('zoomed')) {
      const dx = e.clientX - start.x, dy = e.clientY - start.y;
      if (Math.abs(dx) > 60 && Math.abs(dx) > 1.5 * Math.abs(dy)) { dragged = true; move(dx < 0 ? 1 : -1); }
    }
    start = null;
  };
  stage.addEventListener('pointerup', end);
  stage.addEventListener('pointercancel', () => { start = null; stage.classList.remove('drag'); });
  img.addEventListener('dragstart', e => e.preventDefault());

  // ---- Start -------------------------------------------------------------------------
  apply(false);
  const openLinked = () => {  // #012-slug opens that illustration, even if the filters hide it
    const linked = works.find(w => '#' + idOf(w) === location.hash);
    if (linked && linked !== current) { linked.hidden = false; show(linked); }
  };
  addEventListener('hashchange', openLinked);
  openLinked();
})();
