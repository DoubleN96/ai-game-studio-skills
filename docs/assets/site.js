/* Small helpers of the web: trailers on demand, search, colours, the blind test and the copy buttons. MIT. */
(() => {
  'use strict'
  const ES = document.documentElement.lang === 'es', $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)]

  // the menu closes with Escape and when you leave it
  const menu = $('.menu')
  if (menu) { document.addEventListener('keydown', e => { if (e.key === 'Escape' && menu.open) { menu.open = false; $('summary', menu).focus() } }); document.addEventListener('click', e => { if (!menu.contains(e.target)) menu.open = false }) }

  // trailers: YouTube is asked for nothing until this click
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-video]'); if (!b) return
    const f = document.createElement('iframe')
    f.src = `https://www.youtube-nocookie.com/embed/${encodeURIComponent(b.dataset.video)}?autoplay=1&rel=0`
    f.title = b.dataset.title; f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen'; f.allowFullscreen = true; f.referrerPolicy = 'strict-origin-when-cross-origin'
    b.closest('.ref-pic').replaceChildren(f); f.focus()
  })

  // copy
  $$('.code').forEach(c => {
    const b = document.createElement('button'), word = ES ? 'Copiar' : 'Copy'; b.type = 'button'; b.className = 'copy'; b.textContent = word
    b.setAttribute('aria-label', `${word}: ${$('h3', c).textContent}`)
    b.onclick = async () => {
      const code = $('code', c)
      try { await navigator.clipboard.writeText(code.textContent); b.textContent = ES ? 'Copiado' : 'Copied' } catch { getSelection().selectAllChildren(code); b.textContent = ES ? 'Seleccionado' : 'Selected' }
      setTimeout(() => { b.textContent = word }, 1800)
    }
    $('h3', c).after(b)
  })

  // the bag: search and filters. The search is kept in the address, so it can be shared
  const q = $('#q')
  if (q) {
    const flat = s => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''), items = $$('.it').map(e => [e, flat(e.dataset.s)]), out = $('.find .n'), kinds = $$('.find [data-k]')
    let kind = ''
    const run = () => {
      const words = flat(q.value).split(/\s+/).filter(Boolean); let n = 0
      for (const [e, s] of items) { const ok = (!kind || e.dataset.k === kind) && words.every(w => s.includes(w)); e.hidden = !ok; n += ok }
      out.textContent = n ? (n === 1 ? out.dataset.one : out.dataset.n.replace('{n}', n)) : out.dataset.none
      const u = new URLSearchParams(); if (q.value) u.set('q', q.value); if (kind) u.set('k', kind); history.replaceState(null, '', u.size ? `?${u}` : location.pathname)
    }
    const pick = k => { kind = k; kinds.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.k === k))) }
    const u = new URLSearchParams(location.search); q.value = u.get('q') || ''; pick(kinds.some(b => b.dataset.k === u.get('k')) ? u.get('k') : '')
    q.addEventListener('input', run); kinds.forEach(b => { b.onclick = () => { pick(b.dataset.k); run() } }); run()
  }

  // does it stand out? The same sum as check_art.py: the difference of L*
  const A = $('#g-fig'), B = $('#g-bg')
  if (A && B) {
    const L = h => { const v = [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16) / 255).map(x => x <= .04045 ? x / 12.92 : ((x + .055) / 1.055) ** 2.4), y = .2126 * v[0] + .7152 * v[1] + .0722 * v[2]; return y > .008856 ? 116 * Math.cbrt(y) - 16 : 903.3 * y }
    const o = $('.g-out'), run = () => {
      const d = Math.abs(L(A.value) - L(B.value)); $$('.g-f').forEach(e => { e.style.fill = A.value }); $$('.g-b').forEach(e => { e.style.fill = B.value })
      o.innerHTML = `<b>${d.toFixed(1).replace('.', ES ? ',' : '.')}</b> ${d < 12 ? o.dataset.no : o.dataset.ok}`; o.classList.toggle('bad', d < 12)
    }
    A.oninput = B.oninput = run; run()
  }

  // the blind test
  const quiz = $('.quiz')
  if (quiz) {
    let right = 0, done = 0
    quiz.addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b || b.disabled) return
      const ok = b.dataset.ok === '1'; right += ok; done++
      $$('button', b.parentNode).forEach(x => { x.disabled = true; if (x.dataset.ok === '1') x.classList.add('right') }); b.classList.add(ok ? 'right' : 'wrong'); b.setAttribute('aria-pressed', 'true')
      const s = $('.score'); s.textContent = (ok ? (ES ? 'Sí. ' : 'Yes. ') : (ES ? 'No, era el otro. ' : 'No, it was the other one. ')) + (done === 6 ? quiz.dataset.done.replace('{n}', right) : '')
      const next = $('button:not(:disabled)', quiz); if (next && e.detail === 0) next.focus()
    })
  }
})()
