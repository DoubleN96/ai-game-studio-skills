/* Playable mechanics for the web. No libraries. MIT, like the code of the repository.
   Each entry of DEMOS: par (sliders), btn (controls) and make(api), which returns { step, draw, press, release, tap }. */
(() => {
  'use strict'
  const ES = document.documentElement.lang === 'es'
  const t = (es, en) => (ES ? es : en)
  const INK = '#14186b', PINK = '#ff4c65', YEL = '#ffd800', PAP = '#f3f5f7', DEEP = '#2a3090', MIST = '#8d92c9'
  const W = 640, H = 360, TAU = Math.PI * 2
  const calm = matchMedia('(prefers-reduced-motion: reduce)')
  const rnd = (a, b) => a + Math.random() * (b - a)
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v))
  const num = v => v.toLocaleString(ES ? 'es-ES' : 'en-GB')

  /* ---------- sound: nothing exists until somebody presses the button ---------- */
  let ac = null
  function tone(f = 220, d = .12, type = 'square', vol = .12, at = 0, to = f) {
    if (!ac) return
    const s = ac.currentTime + Math.max(0, at), o = ac.createOscillator(), g = ac.createGain()
    o.type = type; o.frequency.setValueAtTime(f, s); o.frequency.exponentialRampToValueAtTime(Math.max(20, to), s + d)
    g.gain.setValueAtTime(vol, s); g.gain.exponentialRampToValueAtTime(.0001, s + d)
    o.connect(g).connect(ac.destination); o.start(s); o.stop(s + d + .02)
  }

  /* ---------- drawing ---------- */
  const COAT = new Path2D('M-9 0V-9H-2V0ZM3 0V-9H10V0ZM-13-8 -8-36H8L14-8ZM-6-37V-45H6V-37ZM-17-45Q0-50 17-45L15-42H-15ZM-9-47-6-58H7L9-47Z')
  const BAG = new Path2D('M4-24H16V-13H4Z')
  function man(g, x, y, h = 60, c = INK, bag = PINK, face = 1, sx = 1, sy = 1, rot = 0) {
    g.save(); g.translate(x, y); g.rotate(rot); g.scale(face * h / 60 * sx, h / 60 * sy)
    g.fillStyle = c; g.fill(COAT); g.fillStyle = bag; g.fill(BAG)
    g.strokeStyle = bag; g.lineWidth = 2.5; g.beginPath(); g.moveTo(-7, -35); g.lineTo(8, -23); g.stroke(); g.restore()
  }
  function ghost(g, x, y, r, c = PINK, eye = PAP, sx = 1, sy = 1) {
    g.save(); g.translate(x, y); g.scale(sx, sy); g.fillStyle = c; g.beginPath(); g.moveTo(-r, 0); g.lineTo(-r, -r); g.arc(0, -r, r, Math.PI, 0); g.lineTo(r, 0)
    for (let i = 1; i <= 4; i++) g.lineTo(r - i * r / 2, i % 2 ? -r / 3 : 0)
    g.fill(); g.fillStyle = eye; for (const s of [-1, 1]) { g.beginPath(); g.arc(s * r / 3, -r, r / 7, 0, TAU); g.fill() } g.restore()
  }
  const box = (g, x, y, w, h, c) => { g.fillStyle = c; g.fillRect(x, y, w, h) }
  const disc = (g, x, y, r, c) => { g.fillStyle = c; g.beginPath(); g.arc(x, y, Math.max(0, r), 0, TAU); g.fill() }
  const ring = (g, x, y, r, c, w = 4) => { g.strokeStyle = c; g.lineWidth = w; g.beginPath(); g.arc(x, y, Math.max(0, r), 0, TAU); g.stroke() }
  const line = (g, pts, c, w = 3, dash) => { g.strokeStyle = c; g.lineWidth = w; g.setLineDash(dash || []); g.beginPath(); pts.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.stroke(); g.setLineDash([]) }
  let small = 1 // on a narrow canvas the small labels grow
  function text(g, s, x, y, size = 20, c = INK, align = 'left', big = true) {
    if (!big) size *= small
    g.font = `${big ? 400 : 700} ${size}px ${big ? '"Dela Gothic One"' : '"Atkinson Hyperlegible Next"'}, sans-serif`
    g.fillStyle = c; g.textAlign = align; g.textBaseline = 'alphabetic'; g.fillText(s, x, y)
  }
  function star(g, x, y, r, c, n = 8, k = .45, rot = 0) {
    g.fillStyle = c; g.beginPath()
    for (let i = 0; i < 2 * n; i++) { const q = i % 2 ? r * k : r, a = Math.PI * i / n + rot; g.lineTo(x + q * Math.cos(a), y + q * Math.sin(a)) }
    g.fill()
  }
  function dots(g, x, y, w, h, c, step = 14, r0 = 5, r1 = 0) { // halftone, from r0 (bottom) to r1 (top)
    g.fillStyle = c; g.beginPath()
    for (let j = 0; j * step < h; j++) for (let i = 0; i * step < w; i++) {
      const r = r1 + (r0 - r1) * (j * step / h); if (r < .4) continue
      const cx = x + i * step + (j % 2 ? step / 2 : 0), cy = y + j * step; g.moveTo(cx + r, cy); g.arc(cx, cy, r, 0, TAU)
    }
    g.fill()
  }
  function sparks(list, dt, grav = 700) { for (const p of list) { p.t -= dt; p.vy += grav * dt; p.x += p.vx * dt; p.y += p.vy * dt; p.a += p.w * dt } return list.filter(p => p.t > 0) }
  function drawSparks(g, list) { for (const p of list) { g.save(); g.translate(p.x, p.y); g.rotate(p.a); g.fillStyle = p.c; g.fillRect(-p.s / 2, -p.s / 2, p.s, p.s); g.restore() } }
  const spark = (x, y, a, v, s, c, life) => ({ x, y, vx: Math.cos(a) * v, vy: Math.sin(a) * v, a: rnd(0, 6), w: rnd(-9, 9), s, c, t: life })

  const LR = [['left', '◀', t('Izquierda', 'Left')], ['right', '▶', t('Derecha', 'Right')]]
  const DEMOS = {}

  /* ---------- 1. parry ---------- */
  DEMOS.parry = {
    par: [['win', t('Ventana', 'Window'), 40, 400, 10, 180, 'ms'], ['warn', t('Aviso', 'Warning'), 200, 1200, 50, 650, 'ms'], ['vary', t('Ritmo variable', 'Uneven rhythm'), 0, 100, 5, 40, '%']],
    btn: [['a', t('Parar', 'Parry')]],
    make(A) {
      let now = 0, T = 1.6, pressed = null, out = null, outT = 0, streak = 0, best = 0, fx = [], warn = .65
      const next = () => { warn = A.on ? A.p.warn / 1000 : .5; T = now + .75 + warn + rnd(0, A.p.vary / 100 * 1.3); pressed = null }
      const win = () => (A.on ? A.p.win : 40) / 1000
      return {
        step(dt) {
          now += dt; outT -= dt; fx = sparks(fx, dt)
          if (now >= T) {
            const e = pressed === null ? null : T - pressed, ms = e === null ? 0 : Math.round(e * 1000)
            if (e !== null && e <= win()) {
              out = 'ok'; streak++; best = Math.max(best, streak); tone(880, .22, 'triangle', .2, 0, 1320)
              for (let i = 0; i < 16; i++) fx.push(spark(290, 190, rnd(-2.6, -.4), rnd(120, 420), rnd(4, 11), i % 2 ? YEL : PAP, .6))
              A.say(t(`Parada, ${ms} ms antes del golpe. Seguidas: ${streak}.`, `Parried, ${ms} ms before the blow. In a row: ${streak}.`), 'ok')
            } else {
              out = 'hurt'; streak = 0; tone(110, .25, 'sawtooth', .14, 0, 50)
              A.say(e === null ? t('Te ha dado. No has pulsado.', 'It hit you. You did not press.') : t(`Pronto: has pulsado ${ms} ms antes y la ventana era de ${Math.round(win() * 1000)}.`, `Early: you pressed ${ms} ms before and the window was ${Math.round(win() * 1000)}.`), 'miss')
            }
            outT = .5; next()
          }
        },
        press() { if (pressed === null && T - now < 1.1) { pressed = now; tone(330, .05, 'square', .06) } },
        draw(g) {
          const left = T - now, k = A.on ? clamp(1 - left / warn, 0, 1) : 0, hit = outT > .34
          box(g, 0, 0, W, H, PINK); dots(g, 0, 150, W, 140, '#e43256', 16, 6)
          box(g, 0, 276, W, 84, INK)
          const hurt = out === 'hurt' && outT > 0
          man(g, 230 - (hurt ? 22 * outT * 2 : 0), 278, 118, INK, YEL, 1, 1, hurt ? .92 : 1, hurt ? -.16 : 0)
          const raise = left < warn ? k : 0, a = hit ? .9 : -.5 - raise * 1.5
          g.save(); g.translate(400 - (hit ? 46 : 0) + raise * 16, 278); ghost(g, 0, 0, 62, INK, k > .05 ? YEL : PAP, 1 + raise * .06, 1 + raise * .1)
          g.translate(-34, -74); g.rotate(a); g.lineCap = 'round'; line(g, [[0, 0], [-92, 0]], PAP, 15); g.lineCap = 'butt'; disc(g, -96, 0, 21, PAP); g.restore()
          if (pressed !== null || (out === 'ok' && outT > .2)) { g.save(); g.translate(272, 196); g.rotate(-.35); box(g, -7, -62, 14, 124, YEL); g.restore() }
          if (out === 'ok' && outT > .25) star(g, 292, 190, 60 * outT * 2, PAP, 9, .35)
          if (k > 0) ring(g, 400, 160, 60 + (1 - k) * 90, YEL, 6)
          drawSparks(g, fx)
          text(g, String(streak), 24, 58, 46, INK); text(g, t('seguidas', 'in a row'), 26, 80, 15, INK, 'left', false)
          // time bar: the blow lands at the right end
          const bx = 40, bw = 560, px = 460
          box(g, bx, 304, bw, 30, DEEP)
          if (A.on) {
            box(g, bx + px - win() * 400, 304, win() * 400, 30, YEL); box(g, bx + px, 296, 5, 46, PAP)
            const nx = bx + px - left * 400; if (nx > bx) { box(g, nx - 2, 296, 5, 46, PINK) }
            if (pressed !== null) disc(g, bx + px - (T - pressed) * 400, 319, 9, INK)
          } else text(g, t('sin aviso y con 40 ms de margen', 'no warning and 40 ms of margin'), W / 2, 325, 15, PAP, 'center', false)
        },
      }
    },
  }

  /* ---------- 2. hit stop and shake ---------- */
  DEMOS.hit = {
    par: [['stop', t('Pausa', 'Pause'), 0, 200, 5, 65, 'ms'], ['shake', t('Sacudida', 'Shake'), 0, 24, 1, 9, 'px'], ['bits', t('Chispas', 'Sparks'), 0, 40, 1, 18, ''], ['push', t('Empujón', 'Push'), 0, 400, 10, 220, 'px/s']],
    btn: [['a', t('Golpear', 'Hit')]],
    make(A) {
      let sw = 0, frozen = 0, shake = 0, flash = 0, sq = 0, dx = 0, vx = 0, tilt = 0, fx = [], pops = [], n = 0, big = false, queue = false
      const start = () => { sw = .001; queue = false }
      function contact() {
        n++; big = n % 3 === 0; const k = big ? 2 : 1; pops.push({ x: 430 + dx, y: 120, t: .8, s: big ? 36 : 12 })
        if (A.on) {
          frozen = A.p.stop * k / 1000; shake = calm.matches ? 0 : A.p.shake * (big ? 1.5 : 1); flash = calm.matches ? 0 : .05; sq = .1; vx = A.p.push * k; tilt = .3 * k
          for (let i = 0; i < A.p.bits * k; i++) fx.push(spark(405 + dx, 190, rnd(-1.5, .6), rnd(140, 560), rnd(4, big ? 15 : 10), [YEL, PINK, PAP][i % 3], rnd(.3, .8)))
          tone(big ? 90 : 140, .2, 'square', .2, 0, 40); tone(900, .04, 'sawtooth', .06)
        } else tone(300, .05, 'sine', .08)
        A.say(big && A.on ? t('Remate: el tercer golpe dura el doble.', 'Finisher: the third blow lasts twice as long.') : t(`Golpe ${n}. Pausa de ${A.on ? A.p.stop : 0} ms.`, `Hit ${n}. Pause of ${A.on ? A.p.stop : 0} ms.`), 'hit')
      }
      return {
        step(dt) {
          shake = Math.max(0, shake - dt * 45); flash -= dt
          for (const p of pops) p.t -= dt; pops = pops.filter(p => p.t > 0)
          if (frozen > 0) { frozen -= dt; return }
          fx = sparks(fx, dt); sq = Math.max(0, sq - dt); vx *= Math.pow(.85, dt * 60); dx += vx * dt; dx += (0 - dx) * dt * 3; tilt += (0 - tilt) * dt * 7
          if (sw) { const b = sw; sw += dt; if (b < .16 && sw >= .16) contact(); if (sw > .36) { sw = 0; if (queue) start() } }
        },
        press() { sw ? (queue = true) : start() },
        draw(g) {
          box(g, 0, 0, W, H, YEL); dots(g, 0, 0, W, 300, '#f2b300', 18, 0, 6)
          g.save(); if (shake) g.translate(rnd(-shake, shake), rnd(-shake, shake))
          box(g, -30, 290, W + 60, 100, INK)
          const wind = sw && sw < .16 ? sw / .16 : 0, out = sw >= .16 ? 1 - (sw - .16) / .2 : 0
          man(g, 270 - wind * 16 + out * 34, 292, 130, INK, PINK, 1, 1, 1 - wind * .06, -wind * .14 + out * .2)
          g.save(); g.translate(292 - wind * 16 + out * 34, 214); g.rotate(sw ? (sw < .16 ? -.6 - wind * 1.5 : .25) : -.6); g.lineCap = 'round'; line(g, [[0, 0], [98, 0]], INK, 9); g.lineCap = 'butt'; box(g, 78, -28, 40, 56, PINK); g.restore()
          // the dummy
          g.save(); g.translate(440 + dx, 292); g.rotate(tilt); const s = sq > 0 ? sq / .1 : 0; g.scale(1 - s * .22, 1 + s * .16)
          const c = flash > 0 ? PAP : INK, c2 = flash > 0 ? PAP : PINK
          box(g, -6, -60, 12, 60, c); box(g, -52, -120, 104, 14, c); g.fillStyle = c2; g.beginPath(); g.ellipse(0, -96, 36, 46, 0, 0, TAU); g.fill(); disc(g, 0, -160, 28, c)
          if (flash <= 0) { line(g, [[-14, -168], [-4, -158]], YEL, 4); line(g, [[-4, -168], [-14, -158]], YEL, 4); line(g, [[6, -168], [16, -158]], YEL, 4); line(g, [[16, -168], [6, -158]], YEL, 4) }
          g.restore()
          if (frozen > 0) star(g, 404 + dx, 190, big ? 74 : 46, PAP, 9, .34, n)
          drawSparks(g, fx); g.restore()
          for (const p of pops) { const e = A.on ? 1 + .5 * Math.max(0, (p.t - .68) / .12) : 1; text(g, `-${p.s}`, p.x + 40, p.y - (A.on ? (.8 - p.t) * 60 : 0), (p.s > 12 ? 48 : 30) * e, A.on ? PINK : INK, 'center') }
          for (let i = 0; i < 3; i++) (i < n % 3 || (n && n % 3 === 0 && sw) ? disc : ring)(g, 34 + i * 30, 36, 10, INK, 3)
        },
      }
    },
  }

  /* ---------- 3. coyote time and jump buffer ---------- */
  DEMOS.coyote = {
    par: [['coy', 'Coyote', 0, 200, 10, 100, 'ms'], ['buf', t('Salto guardado', 'Buffer'), 0, 250, 10, 120, 'ms'], ['v', t('Velocidad', 'Speed'), 160, 340, 10, 230, 'px/s']],
    btn: [['a', t('Saltar', 'Jump')]],
    make(A) {
      const G = 1500, J = 520; let seg, x, y, vy, on, air, want, early, flags, saved, falls, dead, idx
      const v = () => A.p.v
      function add() { const l = seg[seg.length - 1], i = seg.length, small = i % 3 === 2; seg.push({ x: l.x + l.w + v() * rnd(.42, .52), w: small ? v() * .4 : v() * rnd(.95, 1.3), y: 262 - (i % 4 === 1 ? 26 : 0) }) }
      function reset() { seg = [{ x: -80, w: 460, y: 262 }]; for (let i = 0; i < 5; i++) add(); x = 60; y = 262; vy = 0; on = true; air = 0; want = 9; early = null; flags = []; saved = falls = 0; dead = 0; idx = 0 }
      const jump = why => { vy = -J; on = false; air = 9; want = 9; tone(280, .12, 'square', .08, 0, 520); if (why) { saved++; flags.push({ x, y: seg[idx].y, why }); A.say(why, 'saved') } }
      reset()
      return {
        press() {
          if (dead) return
          const co = A.on ? A.p.coy / 1000 : 0
          if (on) return jump()
          if (air < 9 && air <= co && vy >= 0) return jump(t(`Salvado: saltaste ${Math.round(air * 1000)} ms después del borde.`, `Saved: you jumped ${Math.round(air * 1000)} ms after the edge.`))
          if (air < 9) early = t(`Tarde por ${Math.round(air * 1000)} ms: ya no había suelo.`, `Late by ${Math.round(air * 1000)} ms: there was no ground.`)
          want = 0
        },
        step(dt) {
          if (dead) { dead -= dt; y += 500 * dt; if (dead <= 0) { dead = 0; const s = seg[idx]; x = s.x + 12; y = s.y; vy = 0; on = true; want = 9; early = null } return }
          x += v() * dt; want += dt
          if (on) { const s = seg[idx]; if (x > s.x + s.w) { on = false; air = 0; vy = 0 } }
          else {
            if (air < 9) air += dt
            const py = y; vy += G * dt; y += vy * dt
            const i = seg.findIndex(s => x >= s.x - 6 && x <= s.x + s.w && py <= s.y + 4 && y >= s.y)
            if (i >= 0 && vy > 0) {
              y = seg[i].y; vy = 0; on = true; idx = i; air = 0; const w = want
              if (w < .4) { if (A.on && w <= A.p.buf / 1000) jump(t(`Salvado: pulsaste ${Math.round(w * 1000)} ms antes de pisar.`, `Saved: you pressed ${Math.round(w * 1000)} ms before landing.`)); else early = t(`Pronto por ${Math.round(w * 1000)} ms: aún no habías pisado.`, `Early by ${Math.round(w * 1000)} ms: you had not landed.`) } else early = null
            }
          }
          if (y > 420) { falls++; dead = .35; tone(200, .3, 'sawtooth', .1, 0, 60); A.say(early || t('Al agua. No has pulsado.', 'Splash. You did not press.'), 'fall') }
          while (seg[seg.length - 1].x < x + 900) add()
        },
        draw(g) {
          const cx = x - 190; box(g, 0, 0, W, H, PAP); disc(g, 500, 90, 54, YEL)
          g.save(); g.translate(-(cx * .25) % 160, 0); g.fillStyle = '#ff9aa6'; g.beginPath(); g.moveTo(-160, H); for (let i = -160; i <= W + 200; i += 80) g.lineTo(i, 210 + ((i / 80) % 2 ? 40 : 0)); g.lineTo(W + 200, H); g.fill(); g.restore()
          box(g, 0, 318, W, 42, PINK); for (let i = 0; i < 12; i++) line(g, [[(i * 70 - cx * .6) % 760 + 0, 334], [(i * 70 - cx * .6) % 760 + 28, 334]], PAP, 3)
          const co = A.on ? A.p.coy / 1000 * v() : 0
          for (const s of seg) { const sx = s.x - cx; if (sx > W || sx + s.w < 0) continue; if (co) { g.globalAlpha = .55; box(g, sx + s.w, s.y, co, 8, YEL); g.globalAlpha = 1 } box(g, sx, s.y, s.w, H - s.y, INK); box(g, sx, s.y, s.w, 8, PINK) }
          for (const f of flags) { const sx = f.x - cx; if (sx > -20 && sx < W) { line(g, [[sx, f.y], [sx, f.y - 46]], INK, 3); g.fillStyle = YEL; g.strokeStyle = INK; g.lineWidth = 2; g.beginPath(); g.moveTo(sx, f.y - 46); g.lineTo(sx + 24, f.y - 37); g.lineTo(sx, f.y - 28); g.closePath(); g.fill(); g.stroke() } }
          man(g, 190, y + (on ? -Math.abs(Math.sin(x / 16)) * 3 : 0), 58, INK, PINK, 1, 1, 1, on ? 0 : clamp(vy / 2400, -.2, .25))
          text(g, String(saved), 24, 54, 42); text(g, t('salvados', 'saved'), 26, 76, 15, INK, 'left', false)
          text(g, String(falls), 130, 54, 42); text(g, t('caídas', 'falls'), 132, 76, 15, INK, 'left', false)
        },
      }
    },
  }

  /* ---------- 4. double jump ---------- */
  DEMOS.double = {
    par: [['j', t('Primer salto', 'First jump'), 320, 560, 10, 440, 'px/s'], ['k', t('Segundo salto', 'Second jump'), 40, 120, 5, 85, '%'], ['f', t('Caída', 'Fall'), 1, 3, .1, 1.8, '×']],
    btn: [...LR, ['a', t('Saltar', 'Jump')]],
    make(A) {
      const G = 1100, pl = [[0, 300, 640], [70, 224, 120], [450, 224, 120], [255, 160, 130]]
      const spots = [[152, 82], [510, 82], [320, 30], [40, 150], [600, 150], [320, 262]]
      let x = 320, y = 300, vy = 0, on = true, left = 1, dir = 1, hold = {}, s = 0, got = 0, top = 300, base = 300, puffs = []
      const go = v => { vy = -v; on = false; base = y; top = y; tone(v > 400 ? 260 : 380, .14, 'square', .08, 0, v > 400 ? 480 : 700) }
      return {
        press(b) {
          if (b !== 'a') { hold[b] = true; return }
          if (on) { left = A.on ? 1 : 0; go(A.p.j) } else if (left > 0) { left--; puffs.push({ x, y, t: .35 }); const b0 = base; go(A.p.j * A.p.k / 100); base = b0 }
        },
        release(b) { if (b === 'a') { if (vy < 0) vy *= .5 } else hold[b] = false },
        step(dt) {
          const d = (hold.right ? 1 : 0) - (hold.left ? 1 : 0); if (d) dir = d; x = clamp(x + d * 230 * dt, 14, W - 14)
          const py = y; vy += G * (vy > 0 ? A.p.f : 1) * dt; y += vy * dt; top = Math.min(top, y); on = false
          for (const [a, b, w] of pl) if (vy >= 0 && x > a - 10 && x < a + w + 10 && py <= b + 1 && y >= b) { y = b; vy = 0; on = true; left = A.on ? 1 : 0 }
          for (const p of puffs) p.t -= dt; puffs = puffs.filter(p => p.t > 0)
          const [sx, sy] = spots[s]
          if (Math.hypot(sx - x, sy - (y - 28)) < 36) { got++; let n; do n = Math.floor(rnd(0, spots.length)); while (n === s); s = n; tone(660, .1, 'triangle', .16); tone(990, .18, 'triangle', .16, .09); A.say(t(`Estrella ${got}.`, `Star ${got}.`), 'star') }
        },
        draw(g) {
          box(g, 0, 0, W, H, INK); dots(g, 0, 60, W, 240, DEEP, 20, 6)
          for (const [a, b, w] of pl) { box(g, a, b, w, b === 300 ? 60 : 14, PINK); if (b !== 300) box(g, a + w / 2 - 4, b + 14, 8, 300 - b, DEEP) }
          line(g, [[0, top - 52], [W, top - 52]], MIST, 2, [4, 8]); text(g, `${Math.round(base - top)} px`, W - 14, top - 58 < 20 ? 24 : top - 58, 15, PAP, 'right', false)
          const [sx, sy] = spots[s]; star(g, sx, sy, 24 + (calm.matches ? 0 : 2 * Math.sin(performance.now() / 200)), YEL, 5, .45, -1.57)
          for (const p of puffs) ring(g, p.x, p.y, 10 + (.35 - p.t) * 90, YEL, 5)
          man(g, x, y, 56, PAP, YEL, dir, vy < 0 ? .94 : 1, vy < 0 ? 1.06 : 1)
          text(g, String(got), 24, 54, 42, PAP); text(g, t('estrellas', 'stars'), 26, 76, 15, PAP, 'left', false)
        },
      }
    },
  }

  /* ---------- 5. on the beat ---------- */
  DEMOS.beat = {
    par: [['bpm', t('Tempo', 'Tempo'), 60, 170, 5, 100, t('ppm', 'bpm')], ['win', t('Ventana', 'Window'), 40, 160, 10, 90, '±ms'], ['lat', t('Retraso', 'Delay'), -150, 150, 10, 0, 'ms']],
    btn: [['a', t('Tocar', 'Tap')]],
    make(A) {
      let now = 0, sched = 0, hist = [], streak = 0, flash = 0, ok = false, last = A.p.bpm, zero = 0
      const len = () => 60 / A.p.bpm
      return {
        step(dt) {
          now += dt; flash -= dt
          if (last !== A.p.bpm) { last = A.p.bpm; zero = now; sched = 0; hist = [] }
          const n = Math.ceil((now - zero) / len())
          if (n > sched && zero + n * len() - now < .1) { sched = n; if (A.on || n % 12 < 4) { tone(n % 4 ? 180 : 260, .09, 'triangle', .22, zero + n * len() - now, 70) } }
        },
        press() {
          const b = len(), e = ((now - zero + b / 2) % b) - b / 2 - A.p.lat / 1000, ms = Math.round(e * 1000)
          hist.push(ms); hist = hist.slice(-12); ok = Math.abs(ms) <= A.p.win; streak = ok ? streak + 1 : 0; flash = .18; tone(ok ? 700 : 160, .07, ok ? 'triangle' : 'sawtooth', .14)
          A.say(ok ? t(`Dentro: ${ms > 0 ? '+' : ''}${ms} ms. Seguidos: ${streak}.`, `In: ${ms > 0 ? '+' : ''}${ms} ms. In a row: ${streak}.`) : ms < 0 ? t(`Pronto por ${-ms} ms.`, `Early by ${-ms} ms.`) : t(`Tarde por ${ms} ms.`, `Late by ${ms} ms.`), ok ? 'ok' : 'miss')
        },
        draw(g) {
          const b = len(), n = Math.floor((now - zero) / b), f = ((now - zero) % b) / b, count = n % 12 < 4, see = A.on || count, p = see ? Math.pow(1 - f, 3) : 0, q = calm.matches ? p * .4 : p
          box(g, 0, 0, W, H, YEL)
          for (let i = 4; i > 0; i--) disc(g, 320, 150, 34 + i * 30 + q * 16, i % 2 ? PINK : YEL)
          disc(g, 320, 150, 40 + q * 14, INK)
          if (A.on) for (let i = 0; i < 8; i++) { const x = i < 4 ? 20 + i * 50 : 430 + (i - 4) * 50, h = 60 + (i * 47) % 70 + q * 26; box(g, x, 268 - h, 40, h, i % 3 ? INK : PINK); box(g, x + 13, 268 - h + 16, 14, 14, YEL) }
          else for (let i = 0; i < 8; i++) { const x = i < 4 ? 20 + i * 50 : 430 + (i - 4) * 50, h = 60 + (i * 47) % 70; box(g, x, 268 - h, 40, h, INK) }
          man(g, 320, 268 - q * 10, 104, PAP, flash > 0 ? (ok ? YEL : PINK) : PINK, 1, 1 + q * .05, 1 - q * .05)
          box(g, 0, 268, W, 92, INK)
          if (!A.on) text(g, count ? String(n % 12 + 1) : t('cuenta tú', 'you count'), 320, 44, count ? 36 : 22, INK, 'center')
          // error of the last taps
          const X = ms => 320 + clamp(ms, -300, 300) * .85; box(g, X(-A.p.win), 298, X(A.p.win) - X(-A.p.win), 34, DEEP); box(g, 318, 290, 4, 50, PAP)
          hist.forEach((ms, i) => disc(g, X(ms), 315, 4 + i / hist.length * 6, Math.abs(ms) <= A.p.win ? YEL : PINK))
          text(g, t('pronto', 'early'), 24, 320, 15, PAP, 'left', false); text(g, t('tarde', 'late'), W - 24, 320, 15, PAP, 'right', false)
          text(g, String(streak), 24, 54, 42)
        },
      }
    },
  }

  /* ---------- 6. push your luck ---------- */
  DEMOS.luck = {
    par: [['base', t('Riesgo inicial', 'First risk'), 0, 30, 1, 8, '%'], ['grow', t('Sube por escalón', 'Grows per step'), 0, 20, 1, 6, 'pts'], ['pay', t('Premio', 'Prize'), 5, 40, 5, 10, '']],
    btn: [['a', t('Bajar otro', 'One more')], ['b', t('Plantarse', 'Cash out')]],
    make(A) {
      let n = 0, bag = 0, bank = 0, y = 0, fall = 0, lost = 0
      const risk = () => clamp(A.p.base + A.p.grow * n, 0, 95), gain = () => A.p.pay * (n + 1)
      return {
        press(b) {
          if (fall > 0) return
          if (b === 'b') { if (bag) A.say(t(`A salvo con ${bag}. En casa: ${bank + bag}.`, `Safe with ${bag}. At home: ${bank + bag}.`), 'bank'); bank += bag; if (bag) { tone(520, .1, 'triangle', .16); tone(780, .2, 'triangle', .16, .1) } bag = n = 0; return }
          const r = risk()
          if (Math.random() * 100 < r) { fall = 1.1; lost = bag; bag = 0; tone(200, .6, 'sawtooth', .12, 0, 40); A.say(A.on ? t(`Se hundió. Había un ${r} % de riesgo. Pierdes ${lost}.`, `It gave way. The risk was ${r}%. You lose ${lost}.`) : t(`Se hundió. Pierdes ${lost}.`, `It gave way. You lose ${lost}.`), 'lost') }
          else { bag += gain(); n++; tone(300 + n * 40, .1, 'triangle', .14); A.say(t(`Llevas ${bag}.`, `You carry ${bag}.`), 'deeper') }
        },
        step(dt) { y += (n - y) * Math.min(1, dt * 8); if (fall > 0) { fall -= dt; if (fall <= 0) n = 0 } },
        draw(g) {
          box(g, 0, 0, W, H, INK); const oy = 130 - y * 46, ox = 60 - y * 24
          for (let i = 0; i < 14; i++) { const sy = oy + i * 46 + 60; if (sy > -60 && sy < H + 60) { g.fillStyle = i <= n ? PINK : DEEP; g.fillRect(ox + i * 24, sy, 150, 14); g.fillRect(ox + i * 24 + 136, sy, 14, 46); if (i > n) for (let k = 0; k < Math.min(i, 5); k++) disc(g, ox + i * 24 + 26 + k * 20, sy - 8, 6, YEL) } }
          const mx = ox + n * 24 + 60, my = oy + n * 46 + 60 + (fall > 0 ? (1.1 - fall) * 380 : 0)
          g.globalAlpha = .6; disc(g, mx + 18, my - 34, 92, '#4a55c4'); g.globalAlpha = 1
          man(g, mx, my, 66, PAP, YEL, 1, 1, 1, fall > 0 ? (1.1 - fall) * 2 : 0); disc(g, mx + 30, my - 24, 8, YEL)
          box(g, 372, 0, 268, H, YEL)
          text(g, t('En la bolsa', 'In the bag'), 396, 40, 16, INK, 'left', false); text(g, num(bag), 394, 92, 52)
          text(g, t('En casa', 'At home'), 540, 40, 16, INK, 'left', false); text(g, num(bank), 540, 80, 26)
          line(g, [[396, 114], [616, 114]], INK, 3)
          text(g, t('Siguiente escalón', 'Next step'), 396, 142, 16, INK, 'left', false); text(g, `+${gain()}`, 394, 182, 34)
          if (A.on) {
            const r = risk(), ev = (1 - r / 100) * (bag + gain()), good = ev >= bag
            for (let i = 0; i < 20; i++) box(g, 396 + (i % 10) * 22, 202 + Math.floor(i / 10) * 22, 18, 18, i < Math.round(r / 5) ? PINK : INK)
            text(g, t(`Riesgo: ${r} %`, `Risk: ${r}%`), 396, 272, 20)
            text(g, t(`De media: ${Math.round(ev)}`, `On average: ${Math.round(ev)}`), 396, 300, 16, INK, 'left', false)
            text(g, good ? t('Compensa bajar', 'Worth going down') : t('Ya no compensa', 'No longer worth it'), 396, 328, 16, INK, 'left', false)
          } else { text(g, '? %', 396, 262, 60) }
        },
      }
    },
  }

  /* ---------- 7. difficulty curve ---------- */
  DEMOS.curve = {
    par: [['a', t('Al empezar', 'At the start'), 0, 60, 5, 15, '%'], ['z', t('Al final', 'At the end'), 50, 100, 5, 100, '%'], ['rest', t('Descansos', 'Rests'), 0, 70, 5, 35, '%']],
    btn: [...LR],
    make(A) {
      const LEN = 40; let now = 0, x = 320, hold = {}, drops = [], acc = 0, hits = [], over = false, hurt = 0, dir = 1
      const cur = s => { const b = A.p.a + (A.p.z - A.p.a) * s / LEN, q = (s % 8) / 8; return b * (1 - (s >= 8 && q < .4 ? A.p.rest / 100 * (1 - q / .4 * .3) * 1.4 : 0)) }
      const mean = () => { let m = 0; for (let i = 0; i < 80; i++) m += cur(i / 2); return m / 80 }
      const I = s => A.on ? clamp(cur(s), 0, 100) : mean()
      return {
        press(b) { if (over) { now = 0; hits = []; drops = []; over = false; A.say('', 'again') } hold[b] = true },
        release(b) { hold[b] = false },
        step(dt) {
          if (over) return
          now += dt; hurt -= dt; const d = (hold.right ? 1 : 0) - (hold.left ? 1 : 0); if (d) dir = d; x = clamp(x + d * 330 * dt, 16, W - 16)
          acc += dt * I(now) * .075; while (acc > 1) { acc--; drops.push({ x: Math.random() < .3 ? clamp(x + rnd(-50, 50), 12, 628) : rnd(12, 628), y: -20, r: rnd(9, 16) }) }
          for (const p of drops) p.y += 210 * dt
          for (const p of drops) if (!p.d && Math.abs(p.x - x) < p.r + 10 && p.y > 196 && p.y < 262) { p.d = 1; hits.push(now); hurt = .3; tone(120, .18, 'sawtooth', .12, 0, 50); A.say(t(`Golpes: ${hits.length}, en el segundo ${Math.round(now)}.`, `Hits: ${hits.length}, at second ${Math.round(now)}.`), 'hit') }
          drops = drops.filter(p => !p.d && p.y < 262)
          if (now >= LEN) { over = true; const early = hits.filter(h => h < 10).length; A.say(t(`Fin: ${hits.length} golpes, ${early} en los diez primeros segundos. Muévete para repetir.`, `The end: ${hits.length} hits, ${early} in the first ten seconds. Move to play again.`), 'end') }
        },
        draw(g) {
          box(g, 0, 0, W, H, PAP); dots(g, 0, 40, W, 224, '#ffc9cf', 18, 7)
          for (const p of drops) { disc(g, p.x, p.y, p.r, PINK); disc(g, p.x - p.r * .3, p.y - p.r * .3, p.r * .25, PAP) }
          man(g, x, 262, 58, hurt > 0 ? PINK : INK, YEL, dir)
          box(g, 0, 262, W, 98, INK)
          const gx = s => 20 + s / LEN * 600, gy = v => 348 - v * .72
          g.fillStyle = YEL; g.beginPath(); g.moveTo(gx(0), 348); for (let s = 0; s <= LEN; s += .25) g.lineTo(gx(s), gy(I(s))); g.lineTo(gx(LEN), 348); g.fill()
          for (const h of hits) { const X = gx(h), Y = gy(I(h)); line(g, [[X - 5, Y - 5], [X + 5, Y + 5]], PINK, 4); line(g, [[X + 5, Y - 5], [X - 5, Y + 5]], PINK, 4) }
          box(g, gx(Math.min(now, LEN)) - 2, 268, 4, 84, PAP)
          text(g, String(hits.length), 24, 54, 42); text(g, t('golpes', 'hits'), 26, 76, 15, INK, 'left', false); text(g, `${Math.max(0, Math.ceil(LEN - now))} s`, W - 24, 48, 28, INK, 'right')
          if (over) { box(g, 120, 96, 400, 74, INK); text(g, t('Muévete para repetir', 'Move to play again'), 320, 141, 24, YEL, 'center') }
        },
      }
    },
  }

  /* ---------- 8. incremental ---------- */
  DEMOS.idle = {
    par: [['cost', t('Encarece', 'Price growth'), 1.02, 1.6, .01, 1.15, '×'], ['prod', t('Cada prensa', 'Each press'), .2, 5, .2, 1, '/s'], ['tap', t('Cada toque', 'Each tap'), 1, 10, 1, 1, '']],
    btn: [['a', t('Imprimir', 'Print')], ['b', t('Comprar prensa', 'Buy a press')]],
    make(A) {
      let v = 0, tot = 0, n = 0, show = 0, pop = 0, ups = [], clock = 0
      const price = () => Math.ceil(10 * Math.pow(A.p.cost, n)), fmt = q => q < 1e4 ? num(Math.floor(q)) : q < 1e6 ? (q / 1e3).toFixed(1) + ' K' : (q / 1e6).toFixed(2) + ' M'
      return {
        press(b) {
          if (b === 'b') {
            const c = price(); if (v >= c) { v -= c; n++; pop = 1; tone(330, .08, 'square', .1); tone(500, .14, 'square', .1, .07); A.say(t(`Prensas: ${n}. La próxima cuesta ${fmt(price())}.`, `Presses: ${n}. The next one costs ${fmt(price())}.`), 'buy') } else A.say(A.on ? t(`Te faltan ${fmt(c - v)}.`, `You need ${fmt(c - v)} more.`) : t('No te llega.', 'Not enough.'), 'poor')
            return
          }
          v += A.p.tap; tot += A.p.tap; pop = .6; if (A.on) ups.push({ x: rnd(90, 200), y: 210, t: .7, s: A.p.tap }); tone(420 + (tot % 8) * 30, .05, 'triangle', .1)
          A.mark('tap')
        },
        step(dt) { clock += dt; const q = n * A.p.prod * dt; v += q; tot += q; show += (v - show) * Math.min(1, dt * 12); pop = Math.max(0, pop - dt * 5); for (const u of ups) { u.t -= dt; u.y -= 70 * dt } ups = ups.filter(u => u.t > 0) },
        draw(g) {
          box(g, 0, 0, W, H, A.on ? YEL : PAP)
          if (A.on) { // the halftone fills with what has been earned
            const k = clamp(Math.log10(1 + tot) / 5, 0, 1); g.fillStyle = PINK; g.beginPath()
            for (let j = 0; j < 21; j++) for (let i = 0; i < 33; i++) { const r = 12 * clamp(k * 1.7 - (1 - j / 21) * .9, 0, 1); if (r > .5) { const cx = i * 20 + (j % 2 ? 10 : 0), cy = j * 18; g.moveTo(cx + r, cy); g.arc(cx, cy, r, 0, TAU) } } g.fill()
            for (let i = 0; i < Math.min(n, 24); i++) { const x = 300 + (i % 8) * 41, y = 128 + Math.floor(i / 8) * 54, d = calm.matches ? 0 : Math.abs(Math.sin(clock * 5 + i)) * 9; box(g, x, y, 34, 42, INK); box(g, x + 5, y + 6 + d, 24, 9, YEL); box(g, x + 5, y + 30, 24, 7, PAP) }
          }
          const e = A.on ? 1 + pop * .12 : 1; box(g, 0, 0, W, 104, INK); text(g, fmt(A.on ? show : v), 28, 76, 56 * e, A.on ? YEL : PAP)
          if (A.on) { text(g, `+${num(Math.round(n * A.p.prod * 10) / 10)} /s`, W - 28, 70, 26, PAP, 'right') }
          man(g, 150, 300 - (A.on ? pop * 8 : 0), 130, INK, A.on ? PAP : INK, 1, 1 + pop * .04, 1 - pop * .04)
          for (const u of ups) text(g, `+${u.s}`, u.x, u.y, 24, INK, 'center')
          box(g, 0, 300, W, 60, INK)
          if (A.on) {
            const c = price(), k = clamp(v / c, 0, 1); box(g, 300, 312, 316, 36, DEEP); box(g, 300, 312, 316 * k, 36, k >= 1 ? YEL : PINK)
            text(g, k >= 1 ? t(`Prensa lista: ${fmt(c)}`, `Press ready: ${fmt(c)}`) : t(`Próxima prensa: ${fmt(c)}`, `Next press: ${fmt(c)}`), 458, 336, 16, k >= 1 ? INK : PAP, 'center', false)
          }
        },
      }
    },
  }

  /* ---------- 9. camera that looks ahead ---------- */
  DEMOS.camera = {
    par: [['look', t('Anticipación', 'Look-ahead'), 0, 230, 10, 150, 'px'], ['soft', t('Suavizado', 'Smoothing'), .05, 1, .05, .35, 's'], ['dead', t('Zona muerta', 'Dead zone'), 0, 120, 10, 40, 'px']],
    btn: [...LR, ['a', t('Saltar', 'Jump')]],
    make(A) {
      const L = 3200, F = 286; let x = 200, y = F, vx = 0, vy = 0, dir = 1, hold = {}, cam = 200, aim = 200, hits = 0, inv = 0, on = true, laps = 0
      const spikes = []; for (let s = 620; s < L - 260; s += rnd(300, 430)) spikes.push(s)
      const houses = Array.from({ length: 26 }, (_, i) => [i * 128 + rnd(0, 40), rnd(60, 150), i % 3])
      return {
        press(b) { if (b === 'a') { if (on) { vy = -560; on = false; tone(280, .12, 'square', .08, 0, 520) } } else hold[b] = true },
        release(b) { if (b !== 'a') hold[b] = false; else if (vy < 0) vy *= .55 },
        step(dt) {
          const d = (hold.right ? 1 : 0) - (hold.left ? 1 : 0); if (d) dir = d; vx += (d * 380 - vx) * Math.min(1, dt * 7); x = clamp(x + vx * dt, 30, L - 30); inv -= dt
          if (x >= L - 31 && d > 0 && laps % 2 === 0) { laps++; A.say(t(`Al otro lado, con ${hits} golpes. Ahora, de vuelta.`, `Across, with ${hits} hits. Now, back.`), 'across') } else if (x <= 31 && d < 0 && laps % 2 === 1) { laps++; A.say(t(`De vuelta en casa, con ${hits} golpes.`, `Home again, with ${hits} hits.`), 'home') }
          vy += 1500 * dt; y += vy * dt; if (y >= F) { y = F; vy = 0; on = true }
          for (const s of spikes) if (inv <= 0 && Math.abs(s - x) < 26 && y > F - 26) { hits++; inv = 1; vx = -dir * 260; tone(110, .2, 'sawtooth', .14, 0, 50); A.say(t(`Púa. Golpes: ${hits}. La veías desde hacía ${Math.round((320 + (cam - x) * dir) / 380 * 100) / 100} s.`, `Spike. Hits: ${hits}. It had been in sight for ${Math.round((320 + (cam - x) * dir) / 380 * 100) / 100} s.`), 'hit') }
          if (A.on) { const goal = x + dir * A.p.look; if (Math.abs(goal - aim) > A.p.dead) aim = goal - Math.sign(goal - aim) * A.p.dead * .5; cam += (aim - cam) * Math.min(1, dt / A.p.soft * 1.6) } else cam = x
        },
        draw(g) {
          const ox = clamp(cam, 200, L - 200) - 320; box(g, 0, 0, W, H, PINK); disc(g, 520 - ox * .03, 130, 50, YEL)
          for (const [hx, hh, k] of houses) { const sx = hx * .5 - ox * .5 + 60; if (sx > -90 && sx < W) { box(g, sx, F - hh, 64, hh, k ? '#ff9aa6' : '#e43256'); g.beginPath(); g.moveTo(sx - 6, F - hh); g.lineTo(sx + 32, F - hh - 30); g.lineTo(sx + 70, F - hh); g.fill() } }
          box(g, 0, F, W, H - F, INK); for (let i = Math.floor(ox / 80); i < (ox + W) / 80; i++) box(g, i * 80 - ox, F, 40, 7, YEL)
          g.fillStyle = PAP; for (const s of spikes) { const sx = s - ox; if (sx > -40 && sx < W + 40) { g.beginPath(); for (let i = -1; i <= 1; i++) { g.moveTo(sx + i * 14 - 8, F); g.lineTo(sx + i * 14, F - 34); g.lineTo(sx + i * 14 + 8, F) } g.fill() } }
          if (inv <= 0 || Math.floor(inv * 6) % 2 || calm.matches) man(g, x - ox, y, 62, INK, YEL, dir, 1, 1, vx / 3800)
          const m = q => 24 + q / L * 592; box(g, 24, 18, 592, 22, INK); for (const s of spikes) box(g, m(s) - 2, 22, 4, 14, PINK); box(g, m(x) - 4, 20, 8, 18, YEL)
          g.strokeStyle = PAP; g.lineWidth = 3; g.strokeRect(m(ox), 12, W / L * 592, 34)
          text(g, String(hits), 24, 90, 38); text(g, t('golpes', 'hits'), 26, 110, 15, INK, 'left', false)
        },
      }
    },
  }

  /* ---------- 10. destruction ---------- */
  DEMOS.break = {
    par: [['n', t('Trozos', 'Pieces'), 2, 16, 1, 9, ''], ['f', t('Fuerza', 'Force'), 60, 600, 20, 280, 'px/s'], ['life', t('Duran', 'Last'), .3, 6, .1, 2.5, 's']],
    btn: [...LR, ['up', '▲', t('Arriba', 'Up')], ['down', '▼', t('Abajo', 'Down')], ['a', t('Golpear', 'Hit')]],
    make(A) {
      const CW = 64, CH = 40, NX = 10, NY = 7; let wall, bits = [], dust = [], cx = 5, cy = 3, shake = 0, gone = 0, seen = false, keys = false, lamp = 7
      const reset = () => { wall = Array.from({ length: NX * NY }, () => 1); gone = 0; seen = false; lamp = Math.floor(rnd(2, 8)) }
      function smash(i, j, px, py) {
        if (i < 0 || j < 0 || i >= NX || j >= NY || !wall[j * NX + i]) return
        wall[j * NX + i] = 0; gone++; const X = i * CW, Y = j * CH + 20
        if (A.on) {
          for (let k = 0; k < A.p.n; k++) { const x = X + rnd(6, CW - 6), y = Y + rnd(6, CH - 6), a = Math.atan2(y - py + rnd(-14, 14), x - px + rnd(-14, 14)); bits.push(spark(x, y, a, rnd(.4, 1.1) * A.p.f, Math.sqrt(CW * CH / A.p.n) * rnd(.55, .95), k % 4 ? PINK : '#c22f57', A.p.life * rnd(.7, 1))); bits[bits.length - 1].vy -= 120 }
          bits = bits.slice(-160); for (let k = 0; k < 4; k++) dust.push({ x: X + rnd(0, CW), y: Y + rnd(0, CH), t: .5, r: rnd(14, 30) }); shake = calm.matches ? 0 : 5; tone(130, .16, 'square', .16, 0, 45)
        } else tone(500, .04, 'sine', .08)
        const lit = [lamp, lamp + 1].every(q => !wall[3 * NX + q])
        if (lit && !seen) { seen = true; tone(520, .12, 'triangle', .16, .1); tone(780, .25, 'triangle', .16, .22); A.say(t(`Había una lámpara detrás. Ladrillos rotos: ${gone}.`, `There was a lamp behind. Bricks broken: ${gone}.`), 'found') } else A.say(t(`Ladrillos rotos: ${gone}.`, `Bricks broken: ${gone}.`), 'break')
        if (gone === NX * NY) setTimeout(reset, 900)
      }
      reset()
      return {
        tap(x, y) { keys = false; const i = Math.floor(x / CW), j = Math.floor((y - 20) / CH); smash(i, j, x, y) },
        press(b) { if (b === 'a') smash(cx, cy, cx * CW + 32, cy * CH + 40); else { cx = clamp(cx + (b === 'right') - (b === 'left'), 0, NX - 1); cy = clamp(cy + (b === 'down') - (b === 'up'), 0, NY - 1) } keys = true },
        step(dt) {
          shake = Math.max(0, shake - dt * 30); for (const p of bits) { p.t -= dt; if (p.y < 326) { p.vy += 1100 * dt; p.x += p.vx * dt; p.y += p.vy * dt; p.a += p.w * dt } else if (Math.abs(p.vy) > 160) { p.vy *= -.32; p.vx *= .6; p.y = 325; p.w *= .5 } else p.y = 327 }
          bits = bits.filter(p => p.t > 0); for (const d of dust) d.t -= dt; dust = dust.filter(d => d.t > 0)
        },
        draw(g) {
          g.save(); if (shake) g.translate(rnd(-shake, shake), rnd(-shake, shake)); box(g, -10, -10, W + 20, H + 20, INK); dots(g, 0, 20, W, 300, DEEP, 18, 7)
          const lx = (lamp + 1) * CW; disc(g, lx, 160, 130, '#4a55c4'); disc(g, lx, 160, 34, YEL); box(g, lx - 5, 188, 10, 134, YEL); star(g, lx, 160, 24, PAP, 8, .5)
          for (let j = 0; j < NY; j++) for (let i = 0; i < NX; i++) if (wall[j * NX + i]) { box(g, i * CW + 1, j * CH + 21, CW - 2, CH - 2, (i + j) % 3 ? PINK : '#ff7a8c'); box(g, i * CW + 1, j * CH + 21, CW - 2, 5, '#ffb3bd') }
          for (const d of dust) { g.globalAlpha = d.t; disc(g, d.x, d.y, d.r * (1.6 - d.t), PAP) } g.globalAlpha = 1
          box(g, -10, 320, W + 20, 60, YEL)
          for (const p of bits) { g.globalAlpha = Math.min(1, p.t * 3); drawSparks(g, [p]) } g.globalAlpha = 1
          if (keys) { g.strokeStyle = PAP; g.lineWidth = 5; g.strokeRect(cx * CW, cy * CH + 20, CW, CH) }
          g.restore()
        },
      }
    },
  }

  /* ---------- 11. turns: weakness and guard ---------- */
  DEMOS.turns = {
    par: [['sh', t('Escudos', 'Shields'), 1, 6, 1, 3, ''], ['mul', t('Daño con guardia rota', 'Damage while broken'), 1, 3, .5, 2, '×'], ['dmg', t('Daño del rival', 'Enemy damage'), 4, 24, 1, 10, '']],
    btn: [['a', t('Filo', 'Blade')], ['b', t('Fuego', 'Fire')], ['c', t('Rayo', 'Bolt')]],
    make(A) {
      let hp, foe, sh, weak, known, broken, turn, lock, q, pop, big, bump, over
      const reset = () => { hp = 100; foe = 120; sh = A.p.sh; weak = Math.floor(rnd(0, 3)); known = [null, null, null]; broken = 0; turn = 0; lock = 0; q = null; pop = []; big = false; bump = [0, 0]; over = false }
      const icon = (g, i, x, y, s, c) => { if (i === 0) line(g, [[x - s * .6, y + s * .6], [x + s * .7, y - s * .7]], c, s * .4); else if (i === 1) { g.fillStyle = c; g.beginPath(); g.moveTo(x, y - s); g.quadraticCurveTo(x + s, y, x + s * .5, y + s * .7); g.lineTo(x - s * .5, y + s * .7); g.quadraticCurveTo(x - s, y, x, y - s); g.fill() } else { g.fillStyle = c; g.beginPath(); g.moveTo(x + s * .3, y - s); g.lineTo(x - s * .6, y + s * .2); g.lineTo(x, y + s * .2); g.lineTo(x - s * .3, y + s); g.lineTo(x + s * .7, y - s * .2); g.lineTo(x + s * .1, y - s * .2); g.fill() } }
      function foeTurn() {
        if (over) return
        if (broken > 0) { broken--; if (!broken) { sh = A.p.sh; A.say(t('Se levanta con la guardia entera.', 'It gets up with a full guard.'), 'up') } return }
        const d = A.p.dmg * (big ? 2 : 1); hp = Math.max(0, hp - d); bump[0] = .3; pop.push({ x: 170, y: 150, s: `-${d}`, t: .9, c: PINK }); tone(110, .2, 'sawtooth', .12, 0, 60); big = !big && turn % 3 === 2
        if (hp <= 0) { over = true; A.say(t(`Has caído en ${turn} turnos. Pulsa para repetir.`, `You fell in ${turn} turns. Press to try again.`), 'lose') } else if (big) A.say(t('Coge aire: el próximo golpe será doble.', 'It takes a breath: the next blow will be double.'), 'warn')
      }
      reset()
      return {
        press(b) {
          if (over) return reset(); if (lock > 0) return
          const i = 'abc'.indexOf(b); if (i < 0) return; turn++; lock = .75; bump[1] = .3; let d = 10, msg
          if (A.on) {
            const w = i === weak; known[i] = w; d = (w ? 11 : 7) * (broken ? A.p.mul : 1)
            if (broken) msg = t(`Sin guardia: ${d} de daño.`, `No guard: ${d} damage.`)
            else if (w) { sh--; if (sh <= 0) { broken = 2; big = false; msg = t('¡Guardia rota! Pierde el turno.', 'Guard broken! It loses its turn.'); tone(700, .3, 'square', .14, 0, 90) } else msg = t(`Le duele. Escudos: ${sh}.`, `That hurts. Shields: ${sh}.`) } else msg = t('Apenas lo nota.', 'It hardly notices.')
          } else msg = t(`${d} de daño, como siempre.`, `${d} damage, as always.`)
          d = Math.round(d); foe = Math.max(0, foe - d); pop.push({ x: 470, y: 120, s: `-${d}`, t: .9, c: d > 11 ? YEL : PAP, k: i }); tone(300 + i * 120, .12, 'square', .12)
          if (foe <= 0) { over = true; msg = t(`Has ganado en ${turn} turnos, con ${hp} de vida. Pulsa para otra ronda.`, `You won in ${turn} turns, with ${hp} health. Press for another round.`) }
          A.say(msg, foe <= 0 ? 'win' : broken ? 'broken' : 'attack'); q = .55
        },
        step(dt) { lock -= dt; bump = bump.map(b => Math.max(0, b - dt)); for (const p of pop) p.t -= dt; pop = pop.filter(p => p.t > 0); if (q !== null) { q -= dt; if (q <= 0) { q = null; foeTurn() } } },
        draw(g) {
          box(g, 0, 0, W, H, INK); g.fillStyle = PINK; g.beginPath(); g.moveTo(0, 250); g.lineTo(W, 200); g.lineTo(W, H); g.lineTo(0, H); g.fill(); dots(g, 340, 20, 300, 190, DEEP, 18, 7)
          man(g, 160 + bump[1] * 90 - bump[0] * 60, 292, 130, PAP, YEL, 1, 1, 1, -bump[0] * .5)
          const down = broken || foe <= 0; ghost(g, 470 + bump[1] * 50, 268, 66 * (big ? 1.1 : 1), down ? MIST : YEL, INK, down ? 1.2 : 1, down ? .55 : 1)
          if (broken) for (let i = 0; i < 3; i++) star(g, 430 + i * 40, 168 - (i % 2) * 14, 10, PAP, 5)
          if (big) { text(g, '!', 556, 150, 60, PINK, 'center') }
          const bar = (x, y, w, k, c) => { box(g, x - 3, y - 3, w + 6, 20, PAP); box(g, x, y, w, 14, INK); box(g, x, y, w * k, 14, c) }
          bar(30, 34, 200, hp / 100, PINK); text(g, String(hp), 30, 76, 22, PAP); bar(400, 34, 210, foe / 120, YEL); text(g, String(foe), 610, 76, 22, PAP, 'right')
          if (A.on) {
            for (let i = 0; i < A.p.sh; i++) { const x = 412 + i * 28; g.fillStyle = i < sh ? PAP : DEEP; g.beginPath(); g.moveTo(x - 10, 60); g.lineTo(x + 10, 60); g.lineTo(x + 10, 74); g.lineTo(x, 84); g.lineTo(x - 10, 74); g.fill() }
            for (let i = 0; i < 3; i++) { box(g, 34 + i * 56, 312, 46, 38, known[i] ? YEL : known[i] === false ? DEEP : PAP); icon(g, i, 57 + i * 56, 331, 13, known[i] === false ? MIST : INK) }
          }
          for (const p of pop) { text(g, p.s, p.x, p.y - (.9 - p.t) * 40, 40, p.c, 'center'); if (p.k !== undefined) icon(g, p.k, p.x - 80, p.y + 60, 30 * Math.min(1, p.t * 2), PAP) }
        },
      }
    },
  }

  /* ---------- 12. layers of depth ---------- */
  DEMOS.layers = {
    par: [['sep', t('Separación', 'Separation'), 0, 2, .1, 1, '×'], ['blur', t('Desenfoque', 'Blur'), 0, 8, 1, 4, 'px'], ['hour', t('Hora', 'Time of day'), 0, 100, 5, 35, '%']],
    btn: LR,
    make(A) {
      let x = 700, hold = {}, dir = 1, walk = 0, idle = 0, key = '', cache = []
      const seed = i => { const s = Math.sin(i * 127.1) * 43758.5; return s - Math.floor(s) }
      const roof = (g, x, y, w, h, wall, top, lit) => { box(g, x, y - h, w, h, wall); g.fillStyle = top; g.beginPath(); g.moveTo(x - 9, y - h); g.lineTo(x + w / 2, y - h - w * .5); g.lineTo(x + w + 9, y - h); g.fill(); for (let i = 0; i < 2; i++) box(g, x + w * (.2 + i * .4), y - h * .68, w * .2, h * .24, lit) }
      const L = [ // speed, blur weight, painter
        [.08, 1, (g, w) => { g.fillStyle = '#ff9aa6'; g.beginPath(); g.moveTo(0, H); for (let i = 0; i <= w; i += 60) g.lineTo(i, 190 - 60 * seed(i)); g.lineTo(w, H); g.fill() }],
        [.22, .7, (g, w, lit) => { for (let i = 0; i < w / 70; i++) roof(g, i * 70, 240, 50 + 14 * seed(i), 40 + 50 * seed(i + 9), PINK, '#c22f57', lit); box(g, 380, 60, 46, 190, '#c22f57'); g.fillStyle = PINK; g.beginPath(); g.moveTo(368, 60); g.lineTo(403, 8); g.lineTo(438, 60); g.fill(); disc(g, 403, 86, 13, lit); box(g, 0, 236, w, 124, '#c22f57') }],
        [.55, .15, (g, w, lit) => { for (let i = 0; i < w / 150; i++) if (i % 4 !== 2) roof(g, i * 150 + 30 * seed(i), 268, 104, 84 + 34 * seed(i + 3), i % 2 ? DEEP : PAP, i % 2 ? PINK : DEEP, lit); else { box(g, i * 150 + 50, 170, 12, 100, DEEP); disc(g, i * 150 + 56, 150, 46, '#3b46b0'); disc(g, i * 150 + 88, 172, 30, DEEP) } box(g, 0, 262, w, 98, DEEP) }],
        [1, 0, (g, w, lit) => { box(g, 0, 286, w, 74, YEL); for (let i = 0; i < w / 44; i++) box(g, i * 44 + (i % 2) * 10, 300 + (i % 3) * 14, 24, 5, '#e0a800'); for (let i = 0; i < w / 340; i++) { const p = i * 340 + 120; box(g, p, 176, 8, 114, INK); box(g, p - 10, 160, 28, 22, INK); box(g, p - 5, 164, 18, 14, lit) } for (let i = 0; i < w / 420; i++) { const p = i * 420 + 250; box(g, p, 262, 90, 8, INK); box(g, p + 8, 268, 7, 22, INK); box(g, p + 74, 268, 7, 22, INK); for (let k = 0; k < 4; k++) disc(g, p + 16 + k * 19, 254, 9, k % 2 ? PINK : PAP) } }],
        [1.75, 1.3, (g, w) => { g.fillStyle = INK; for (let i = 0; i < w / 18; i++) if (seed(Math.floor(i / 16)) > .42) { const b = i * 18, h = 36 + 62 * seed(i); g.beginPath(); g.moveTo(b, H + 10); g.quadraticCurveTo(b + 6, H - h * .6, b + 22 * (seed(i + 4) - .3) * 2, H - h); g.quadraticCurveTo(b + 16, H - h * .5, b + 14, H + 10); g.fill() } }],
      ]
      function build() { // each layer is painted once and blurred by scaling it down
        const b = A.on ? A.p.blur : 0, night = A.on ? A.p.hour > 55 : false, k = [b, night].join(); if (k === key) return; key = k
        cache = L.map(([, q, paint]) => { const w = 3300, s = 1 / (1 + b * q * .9), c = document.createElement('canvas'); c.width = Math.ceil(w * Math.min(1, s)); c.height = Math.ceil(H * Math.min(1, s)); const g = c.getContext('2d'); g.scale(c.width / w, c.height / H); paint(g, w, night ? YEL : INK); return [c, w] })
      }
      return {
        press(b) { hold[b] = true; idle = 0; A.mark('walk') }, release(b) { hold[b] = false },
        drag(dx) { x = clamp(x - dx, 330, 1500); idle = 0; A.mark('drag') },
        step(dt) { idle += dt; let d = (hold.right ? 1 : 0) - (hold.left ? 1 : 0); if (!d && idle > 1.5 && !calm.matches) d = dir * .35; if (hold.left || hold.right) dir = d; if (d) { x += d * 170 * dt; walk += Math.abs(d) * dt } if (x > 1500) { x = 1500; dir = -1 } if (x < 330) { x = 330; dir = 1 } },
        draw(g) {
          build(); const h = A.on ? A.p.hour / 100 : .35, night = h > .55; box(g, 0, 0, W, H, YEL); dots(g, 0, 0, W, 230, '#ffb52e', 16, 8)
          const sx = 90 + h * 460, sy = 60 + h * 150; disc(g, sx, sy, 38, PAP); g.imageSmoothingEnabled = true
          cache.forEach(([c, w], i) => {
            const sp = A.on ? 1 + (L[i][0] - 1) * A.p.sep : 1; g.drawImage(c, 320 - 700 - (x - 700) * sp, 0, w, H)
            if (i === 3) {
              if (A.on) { const s = (.5 - h) * 2; g.globalAlpha = .4; g.fillStyle = INK; g.beginPath(); g.moveTo(310, 306); g.lineTo(332, 306); g.lineTo(332 + s * -90 + 10, 334); g.lineTo(300 - s * 90 - 10, 334); g.fill(); g.globalAlpha = 1 }
              man(g, 320, 306 - Math.abs(Math.sin(walk * 11)) * 3, 74, INK, PINK, dir)
            }
            if (A.on && i < 3) { g.globalAlpha = .1; box(g, 0, 0, W, H, h > .55 ? INK : PAP); g.globalAlpha = 1 }
          })
          if (A.on && night) { g.globalCompositeOperation = 'multiply'; g.globalAlpha = (h - .5) * 1.3; box(g, 0, 0, W, H, '#5b62b8'); g.globalAlpha = 1; g.globalCompositeOperation = 'source-over'; for (let i = 0; i < 6; i++) { const p = i * 340 + 124 + 320 - x; g.globalAlpha = .28; disc(g, p, 172, 62, YEL); g.globalAlpha = 1; disc(g, p, 171, 7, YEL) } }
        },
      }
    },
  }

  /* ---------- mounting ---------- */
  const KEYS = { ' ': 'a', Enter: 'a', j: 'a', z: 'a', k: 'b', x: 'b', l: 'c', c: 'c', ArrowLeft: 'left', ArrowRight: 'right', ArrowUp: 'up', ArrowDown: 'down' }
  const live = new Set(); let raf = 0, before = 0
  const el = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html !== undefined) e.innerHTML = html; return e }
  function frame(ts) { raf = 0; const dt = Math.min(.034, (ts - before) / 1000 || .016); before = ts; for (const d of live) d.tick(dt); if (live.size) raf = requestAnimationFrame(frame) }
  const wake = () => { if (!raf && live.size && !document.hidden) { before = performance.now(); raf = requestAnimationFrame(frame) } }
  document.addEventListener('visibilitychange', () => { if (document.hidden && raf) { cancelAnimationFrame(raf); raf = 0 } else wake() })

  function mount(root) {
    const def = DEMOS[root.dataset.demo]; if (!def) return
    const mini = root.hasAttribute('data-mini'), title = root.dataset.title || ''
    const p = Object.fromEntries(def.par.map(q => [q[0], q[5]]))
    const cv = el('canvas'); cv.width = W; cv.height = H; cv.tabIndex = 0; cv.setAttribute('role', 'application')
    const names = def.btn.map(b => b[2] || b[1]).join(', ')
    cv.setAttribute('aria-label', `${title}. ${t('Juego. Mandos', 'Game. Controls')}: ${names}.`)
    const msg = el('p', 'demo-msg', root.dataset.hint || ''); msg.setAttribute('role', 'status')
    const A = { p, on: true, mark: r => { root.dataset.r = r }, say: (s, r) => { root.dataset.r = r; msg.textContent = s } }
    let game = def.make(A), going = !calm.matches
    const g = cv.getContext('2d')
    const paint = () => { const r = cv.width / W; small = cv.clientWidth < 460 ? 1.4 : 1; g.setTransform(r, 0, 0, r, 0, 0); game.draw(g) }
    const D = { tick(dt) { if (going) game.step(dt); paint() } }
    const start = () => { if (!going) { going = true; go.hidden = true } }
    const press = b => { start(); game.press && game.press(b) }, release = b => { game.release && game.release(b) }
    const go = el('button', 'demo-go', t('Empezar', 'Start')); go.type = 'button'; go.hidden = going; go.onclick = () => { start(); cv.focus({ preventScroll: true }) }
    const screen = el('div', 'demo-screen'); screen.append(cv, go)

    // canvas: tap, drag and keys
    let last = null
    cv.addEventListener('pointerdown', e => { const r = cv.getBoundingClientRect(), x = (e.clientX - r.left) / r.width * W, y = (e.clientY - r.top) / r.height * H; start(); last = x; if (game.tap) game.tap(x, y); else if (def.btn.length === 1) press('a'); else if (!game.drag && def.btn.some(b => b[0] === 'left')) { const b = def.btn.some(q => q[0] === 'a') && y < H * .55 ? 'a' : x < W / 2 ? 'left' : 'right'; press(b); cv.dataset.b = b } else if (!game.drag) press('a'); try { cv.setPointerCapture(e.pointerId) } catch { /* the pointer is already gone */ } })
    cv.addEventListener('pointermove', e => { if (last === null || !game.drag) return; const r = cv.getBoundingClientRect(), x = (e.clientX - r.left) / r.width * W; game.drag(x - last); last = x })
    const up = () => { last = null; if (cv.dataset.b) { release(cv.dataset.b); delete cv.dataset.b } else if (def.btn.length === 1) release('a') }
    cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up)
    const has = b => def.btn.some(q => q[0] === b)
    cv.addEventListener('keydown', e => { const b = KEYS[e.key.length === 1 ? e.key.toLowerCase() : e.key]; if (!b || !has(b) || e.ctrlKey || e.metaKey || e.altKey) return; e.preventDefault(); if (!e.repeat || (root.dataset.demo === 'break' && b !== 'a')) press(b) })
    cv.addEventListener('keyup', e => { const b = KEYS[e.key.length === 1 ? e.key.toLowerCase() : e.key]; if (b && has(b)) release(b) })
    cv.addEventListener('blur', () => def.btn.forEach(b => release(b[0])))

    const hook = (btn, b) => {
      btn.addEventListener('pointerdown', e => { e.preventDefault(); btn.focus({ preventScroll: true }); press(b); btn.classList.add('down') })
      for (const n of ['pointerup', 'pointerleave', 'pointercancel']) btn.addEventListener(n, () => { if (btn.classList.contains('down')) { release(b); btn.classList.remove('down') } })
      btn.addEventListener('keydown', e => { if ((e.key === ' ' || e.key === 'Enter') && !e.repeat) { e.preventDefault(); press(b) } })
      btn.addEventListener('keyup', e => { if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); release(b) } })
      btn.addEventListener('click', e => { if (e.detail === 0 && !e.pointerType) { press(b); setTimeout(() => release(b), 90) } }) // screen readers and switches
      btn.addEventListener('contextmenu', e => e.preventDefault())
    }

    root.textContent = ''
    if (mini) { root.append(screen, msg); document.querySelectorAll('[data-press]').forEach(b => hook(b, b.dataset.press)) } else {
      const bar = el('div', 'demo-bar')
      const sw = el('button', 'sw', `<span>${t('Sin', 'Without')}</span><i></i><span>${t('Con', 'With')}</span>`); sw.type = 'button'; sw.setAttribute('role', 'switch'); sw.setAttribute('aria-checked', 'true'); sw.setAttribute('aria-label', title)
      sw.onclick = () => { A.on = !A.on; sw.setAttribute('aria-checked', String(A.on)); root.classList.toggle('off', !A.on); game = def.make(A); msg.textContent = A.on ? t('Con la ayuda.', 'With the help.') : t('Sin la ayuda.', 'Without the help.'); if (!going) paint() }
      const snd = el('button', 'mini', t('Sonido', 'Sound')); snd.type = 'button'; snd.dataset.sound = ''; snd.setAttribute('aria-pressed', String(!!ac))
      snd.onclick = () => { if (ac) { ac.close(); ac = null } else { ac = new (window.AudioContext || window.webkitAudioContext)(); tone(440, .1, 'triangle', .1) } document.querySelectorAll('[data-sound]').forEach(b => b.setAttribute('aria-pressed', String(!!ac))) }
      const again = el('button', 'mini', t('Reiniciar', 'Restart')); again.type = 'button'
      again.onclick = () => { def.par.forEach(q => { p[q[0]] = q[5] }); knobs.querySelectorAll('input').forEach(i => { i.value = p[i.name]; i.dispatchEvent(new Event('input')) }); game = def.make(A); msg.textContent = t('Valores de partida.', 'Starting values.'); if (!going) paint() }
      bar.append(sw, snd, again)
      const btns = el('div', 'demo-btns'); for (const [b, label, long] of def.btn) { const q = el('button', `key key-${b}`, label); q.type = 'button'; if (long) q.setAttribute('aria-label', long); hook(q, b); btns.append(q) }
      const knobs = el('div', 'knobs')
      for (const [k, label, lo, hi, st, , unit] of def.par) {
        const l = el('label', 'knob', `<span>${label}</span><output></output>`), i = el('input'), o = l.querySelector('output'); Object.assign(i, { type: 'range', name: k, min: lo, max: hi, step: st, value: p[k] })
        const put = () => { p[k] = +i.value; o.textContent = `${num(p[k])}${unit ? (unit === '×' || unit === '%' && !ES ? '' : ' ') + unit : ''}`; i.style.setProperty('--v', (p[k] - lo) / (hi - lo)); if (!going) paint() }
        i.addEventListener('input', put); l.append(i); knobs.append(l); put()
      }
      root.append(bar, screen, msg, btns, knobs)
    }
    const fit = () => { const w = Math.round(Math.min(1280, cv.clientWidth * Math.min(2, devicePixelRatio || 1))); if (w && Math.abs(w - cv.width) > 2) { cv.width = w; cv.height = Math.round(w * H / W) } paint() }
    new ResizeObserver(fit).observe(cv); document.fonts && document.fonts.ready.then(paint)
    new IntersectionObserver(es => { es[0].isIntersecting ? live.add(D) : live.delete(D); wake() }, { threshold: .15 }).observe(cv)
  }
  document.querySelectorAll('[data-demo]').forEach(mount)
})()
