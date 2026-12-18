// The notebook: two boards, 240 pages on 120 leaves, turned one leaf at a time.
// A spread k shows page 2(k-1) on the left and 2(k-1)+1 on the right. Spread 0 is the book
// shut; spread 1 is the inside of the front cover and page 1; the last is page 240 and the
// inside of the back cover. On a narrow screen the camera holds one page of the spread.
;(() => {
  const N = NOTEBOOK
  const drawn = new Set(N.drawn)
  const LAST = N.pages / 2 + 1
  const book = document.getElementById('book')
  const camera = book.parentElement
  const says = document.querySelector('.says')
  const TURN = parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--turn')) * 1000 || 680
  let s = 0,
    focus = 'R',
    busy = false

  const pad = (n) => String(n).padStart(3, '0')
  const leftOf = (k) => (k >= 2 ? 2 * (k - 1) : null)
  const rightOf = (k) => (k >= 1 && k < LAST ? 2 * (k - 1) + 1 : null)
  const spreadOf = (n) => Math.floor(n / 2) + 1
  const el = (tag, cls) => {
    const e = document.createElement(tag)
    if (cls) e.className = cls
    return e
  }
  const img = (src, cls) => {
    const i = el('img', cls)
    i.src = src
    i.alt = ''
    i.draggable = false
    i.decoding = 'async'
    return i
  }

  // Each page ages a little differently: a few spots, a darker corner where the thumb turns it.
  function rand(seed) {
    let a = seed >>> 0
    return () => {
      a = (a + 0x6d2b79f5) >>> 0
      let t = Math.imul(a ^ (a >>> 15), 1 | a)
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296
    }
  }
  function age(face, n) {
    const r = rand(n * 7919 + 13),
      outer = n % 2 ? '100%' : '0%',
      layers = [],
      sizes = []
    const spots = 1 + Math.floor(r() * 4)
    for (let i = 0; i < spots; i++) {
      layers.push(`radial-gradient(circle ${(0.3 + r() * 1.1).toFixed(2)}mm at ${(6 + r() * 88).toFixed(1)}% ${(4 + r() * 92).toFixed(1)}%, rgb(146 92 38 / ${(0.14 + r() * 0.2).toFixed(2)}), transparent)`)
      sizes.push('auto')
    }
    layers.push(`radial-gradient(ellipse 34mm 30mm at ${outer} 100%, rgb(112 80 44 / ${(0.1 + r() * 0.1).toFixed(2)}), transparent 72%)`)
    layers.push(`radial-gradient(ellipse 30mm 22mm at ${outer} 0%, rgb(112 80 44 / ${(0.04 + r() * 0.06).toFixed(2)}), transparent 72%)`)
    layers.push('radial-gradient(ellipse 78% 74% at 50% 50%, transparent 58%, rgb(152 104 40 / 0.26) 100%)')
    layers.push(`linear-gradient(${n % 2 ? 'to left' : 'to right'}, rgb(150 104 44 / 0.16), transparent 9mm)`)
    layers.push('url(paper.webp)')
    sizes.push('auto', 'auto', 'auto', 'auto', '62mm 62mm')
    face.style.backgroundImage = layers.join(',')
    face.style.backgroundSize = sizes.join(',')
    face.style.backgroundPosition = Array(layers.length - 1).fill('0 0').concat(`${(r() * 62).toFixed(1)}mm ${(r() * 62).toFixed(1)}mm`).join(',')
  }

  // One page: its paper, the other side of its leaf showing through, and its ink.
  function page(n, cls) {
    const f = el('div', `face paper ${n % 2 ? 'recto' : 'verso'} ${cls}`)
    age(f, n)
    const other = n % 2 ? n + 1 : n - 1
    if (drawn.has(other)) f.append(img(`pages/${pad(other)}.svg`, 'ghost'))
    for (const st of N.stains || []) {
      if (st.page !== n && st.page !== other) continue
      const s = img('stain.webp', st.page === n ? 'stain' : 'stain through')
      s.style.left = `${st.page === n ? st.x : 100 - st.x}%`
      s.style.top = `${st.y}%`
      s.style.width = `${st.size}%`
      f.append(s)
    }
    if (n === 1) f.append(printed())
    if (drawn.has(n)) f.append(img(`pages/${pad(n)}.svg`, 'ink'))
    return f
  }
  function printed() {
    const p = el('div', 'printed')
    p.innerHTML = '<p>In case of loss, please return to:</p><span class="rule"></span><span class="rule"></span><span class="rule"></span><p class="reward">As a reward: $</p>'
    return p
  }
  function cover(which, cls) {
    const c = el('div', `cover ${which} ${cls || ''}`)
    if (which === 'outside') c.append(el('div', 'spine'))
    else c.append(el('div', 'paper endpaper'))
    return c
  }

  // Lay out spread k. A turn in progress passes the sides to show under the leaf.
  function show(k, under) {
    const L = under ? under.left : leftOf(k),
      R = under ? under.right : rightOf(k),
      shut = under ? under.shut : k === 0
    book.replaceChildren()
    book.classList.toggle('shut', shut)
    book.classList.toggle('open', !shut)
    if (!shut && !(under && under.bare)) book.append(el('div', 'board left'))
    book.append(el('div', 'board right'))
    const kk = under ? under.k : k
    for (const [side, count] of [
      ['left', Math.max(0, kk - 1)],
      ['right', Math.max(0, LAST - kk)],
    ]) {
      if (!count || (shut && side === 'left')) continue
      const st = el('div', `stack ${side}`)
      st.style.width = `${(0.5 + (3 * count) / (LAST - 1)).toFixed(2)}mm`
      book.append(st)
    }
    if (L) book.append(page(L, 'l'))
    if (R) book.append(page(R, 'r'))
    if (shut) book.append(cover('outside', 'still'))
    const ribbon = el('div', 'ribbon')
    if (!shut && !under && (L === N.ribbon || R === N.ribbon)) ribbon.classList.add('here')
    book.append(ribbon)
    if (shut) book.append(el('div', 'band'))
  }

  function turn(dir) {
    if (busy) return
    const from = s,
      to = s + dir
    if (to < 0 || to > LAST) return
    busy = true
    const leaf = el('div', `leaf ${dir > 0 ? 'fwd' : 'back'}`)
    if (dir > 0) {
      if (from === 0) leaf.append(cover('outside', 'front'), cover('inside', 'back'))
      else {
        leaf.append(page(rightOf(from), 'front'))
        leaf.append(leftOf(to) ? page(leftOf(to), 'back') : el('div', 'face back blank'))
      }
      show(to, { k: to, left: leftOf(from), right: rightOf(to), shut: false, bare: from === 0 })
    } else {
      if (from === 1) leaf.append(cover('inside', 'front'), cover('outside', 'back'))
      else {
        leaf.append(page(leftOf(from), 'front'))
        leaf.append(rightOf(to) ? page(rightOf(to), 'back') : el('div', 'face back blank'))
      }
      show(to, { k: to, left: leftOf(to), right: to === 0 ? 1 : rightOf(from), shut: false, bare: to === 0 })
    }
    leaf.append(el('div', 'shade'))
    book.append(leaf)
    s = to
    if (narrow()) focus = dir > 0 ? (leftOf(s) ? 'L' : 'R') : rightOf(s) ? 'R' : 'L'
    place()
    leaf.getBoundingClientRect()
    requestAnimationFrame(() => {
      leaf.style.transform = `rotateY(${dir > 0 ? -180 : 180}deg)`
      leaf.classList.add('mid')
      setTimeout(() => leaf.classList.remove('mid'), TURN * 0.5)
    })
    setTimeout(() => {
      show(s)
      busy = false
      settle()
    }, TURN + 30)
  }

  // On a narrow screen, forward first moves the eye from the left page to the right one.
  function step(dir) {
    if (busy) return
    if (narrow() && s > 0) {
      if (dir > 0 && focus === 'L' && rightOf(s)) return look('R')
      if (dir < 0 && focus === 'R' && leftOf(s)) return look('L')
    }
    turn(dir)
  }
  function look(side) {
    focus = side
    place()
    settle()
  }
  function go(k, side) {
    s = Math.max(0, Math.min(LAST, k))
    focus = side || (rightOf(s) ? 'R' : 'L')
    show(s)
    place(true)
    settle()
  }

  const narrow = () => innerWidth < 760 && innerHeight > innerWidth
  function place(still) {
    const px = 96 / 25.4,
      vw = innerWidth,
      vh = innerHeight
    let scale, cx
    if (narrow()) {
      scale = Math.min((vw - 20) / (134 * px), (vh * 0.94) / (216 * px))
      cx = s === 0 ? 201 : focus === 'L' ? 67 : 201
    } else {
      const w = s === 0 ? 134 : 268
      scale = Math.min((vw * 0.94) / (w * px), (vh * 0.9) / (216 * px), 1.4)
      cx = s === 0 ? 201 : 134
    }
    camera.classList.toggle('still', !!still)
    camera.style.transform = `scale(${scale.toFixed(4)}) translate(${-cx}mm, -108mm)`
    if (still) camera.getBoundingClientRect()
  }
  function settle() {
    const L = leftOf(s),
      R = rightOf(s)
    let n = null
    if (s > 0) n = narrow() ? (focus === 'L' ? L : R) || L || R : L || R
    history.replaceState(null, '', n ? `#${n}` : location.pathname)
    says.textContent = s === 0 ? 'The notebook, shut.' : narrow() ? `Page ${n}` : [L, R].filter(Boolean).map((p) => `page ${p}`).join(' and ')
    for (const k of [s - 1, s + 1])
      for (const p of [leftOf(k), rightOf(k)]) if (p && drawn.has(p)) new Image().src = `pages/${pad(p)}.svg`
  }

  // Tap or click the right of the book to go on, the left to go back; or swipe; or the keys.
  let down = null
  book.addEventListener('pointerdown', (e) => {
    down = { x: e.clientX, y: e.clientY }
  })
  addEventListener('pointerup', (e) => {
    if (!down) return
    const dx = e.clientX - down.x,
      dy = e.clientY - down.y
    down = null
    if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy)) return step(dx < 0 ? 1 : -1)
    if (Math.abs(dx) < 10 && Math.abs(dy) < 10) step(e.clientX > innerWidth * (narrow() ? 0.35 : 0.5) || s === 0 ? 1 : -1)
  })
  addEventListener('keydown', (e) => {
    if (e.metaKey || e.ctrlKey || e.altKey) return
    if (['ArrowRight', 'PageDown', ' '].includes(e.key)) step(1)
    else if (['ArrowLeft', 'PageUp'].includes(e.key)) step(-1)
    else if (e.key === 'Home') go(0)
    else if (e.key === 'End') go(spreadOf(N.ribbon), N.ribbon % 2 ? 'R' : 'L')
    else return
    e.preventDefault()
  })
  addEventListener('resize', () => place(true))
  addEventListener('hashchange', () => {
    const n = parseInt(location.hash.slice(1), 10)
    if (n >= 1 && n <= N.pages && !busy) go(spreadOf(n), n % 2 ? 'R' : 'L')
  })

  const n = parseInt(location.hash.slice(1), 10)
  if (n >= 1 && n <= N.pages) go(spreadOf(n), n % 2 ? 'R' : 'L')
  else go(0)
})()
