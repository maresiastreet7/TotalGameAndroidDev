const styles = `
.tg-demo {
  --ink:#10172b; --lime:#bef76a; --violet:#b39aff; --orange:#ffaf69;
  background:radial-gradient(ellipse at top,#25294a,transparent 58%),var(--ink);
  color:#fafaff; font:500 13px/1.3 system-ui,sans-serif; text-align:center;
  display:flex; flex-direction:column; align-items:center; justify-content:space-evenly;
  width:100%; height:100%; box-sizing:border-box; padding:10px 15px; gap:7px;
  font-variant-numeric:tabular-nums;
}
.tg-demo .title {display:flex; align-items:center; gap:7px; font-size:21px; font-weight:850; letter-spacing:-.7px}
.tg-demo .title svg {color:var(--lime); width:21px; height:24px}
.tg-demo .stats {display:flex; width:100%; justify-content:space-around; gap:6px}
.tg-demo .stats span {flex:1; font-size:10px; text-transform:uppercase; letter-spacing:.8px; color:#b9c3df}
.tg-demo .stats b {display:block; font-size:18px; letter-spacing:0; color:var(--lime)}
.tg-demo .stats span:nth-child(2) b {color:var(--orange)}
.tg-demo .stats span:last-child b {color:var(--violet)}
.tg-demo .hint {color:#dae0f7; font-size:12px}
.tg-demo button {
  display:grid; place-items:center; border:0; border-radius:14px; cursor:pointer; padding:0;
  color:var(--ink); background:var(--lime); font:800 15px system-ui,sans-serif;
  width:100%; min-height:44px; touch-action:manipulation; user-select:none;
}
.tg-demo button:focus-visible {outline:2px solid white; outline-offset:2px}
.tg-demo button:disabled {cursor:default; opacity:1}
.tg-demo button:active:enabled {transform:scale(.96)}
.tg-demo .board {
  display:grid; width:min(100%,218px); aspect-ratio:1; gap:8px;
  grid-template-columns:repeat(3,1fr); grid-auto-rows:1fr;
}
.tg-demo .board button {
  background:linear-gradient(145deg,#293554,#1e2946); box-shadow:inset 0 1px #ffffff18,inset 0 -3px #0002;
  color:#7e8eb2; font-size:26px;
}
.tg-demo .board button.lit {
  background:linear-gradient(135deg,#ffd48e,var(--orange)); color:var(--ink);
  box-shadow:0 0 22px #ffa45c55,inset 0 -4px #0002;
}
.tg-demo .board .lit svg {width:50%; height:auto}
.tg-demo .echo {grid-template-columns:repeat(2,1fr)}
.tg-demo .echo button {font-size:30px; border:2px solid currentColor; color:var(--violet)}
.tg-demo .echo button:nth-child(2) {color:var(--orange)}
.tg-demo .echo button:nth-child(3) {color:#74dce9}
.tg-demo .echo button:nth-child(4) {color:var(--lime)}
.tg-demo .echo button.lit {background:white; color:var(--ink); box-shadow:0 0 24px #ffffff69}
.tg-demo .total {
  display:grid; align-content:center; width:min(100%,192px); aspect-ratio:1; border-radius:50%;
  border:3px solid var(--violet); box-shadow:inset 0 0 24px #b39aff33,0 0 0 7px #b39aff12;
  margin:10px 0; color:#d5c9ff;
}
.tg-demo .total b {color:white; line-height:1.15}
.tg-demo .undo {background:var(--violet)}
.tg-demo .undo:disabled, .tg-demo .action:disabled {opacity:.55}
`

// Keep a session fallback for previews with browser storage disabled.
const session = new Map()
function read(key) {
  try {
    const n = Number(localStorage.getItem(key))
    if (Number.isInteger(n) && n >= 0 && n <= 2147483647) return n
  } catch {}
  return session.get(key) || 0
}

function save(key, value) {
  session.set(key, value)
  try { localStorage.setItem(key, String(value)) } catch {}
}

export function mountGame(root, preset, lang) {
  const t = (en, es) => lang === 'es' ? es : en
  const tally = preset === 'app'
  const memory = preset === 'memory'
  const key = 'tg.designer.' + preset
  const screen = document.createElement('div')
  screen.className = 'tg-demo'
  screen.lang = lang
  screen.innerHTML = `<style>${styles}</style>
    <div class="title">
      <svg viewBox="0 0 20 24" fill="currentColor" aria-hidden="true">
        <path d="${tally ? 'M0 10h8V2h4v8h8v4h-8v8H8v-8H0Z' :
          memory ? 'M0 3h8v8H0zM12 3h8v8h-8zM0 15h8v8H0zM12 15h8v8h-8z' :
          'M13 0 1 14h7L6 24l13-15h-8Z'}"/>
      </svg>
      ${tally ? 'Pocket Tally' : memory ? 'Echo Tiles' : 'Lumen Relay'}
    </div>
    ${tally ? '' : '<div class="stats"></div>'}
    <div class="hint" role="status"></div>
    ${tally ? '<div class="total" aria-live="polite">Total<b></b></div>' : '<div class="board"></div>'}
    <button type="button" class="action"></button>`
  root.replaceChildren(screen)
  const find = selector => screen.querySelector(selector)
  const hint = find('.hint')
  const action = find('.action')
  const button = parent => {
    const node = document.createElement('button')
    node.type = 'button'
    parent.append(node)
    return node
  }
  let timer
  function cleanup() {
    clearTimeout(timer)
    screen.remove()
  }

  if (tally) {
    let count = read(key)
    const total = find('.total b')
    const undo = button(screen)
    undo.className = 'undo'
    hint.textContent = t('Completed tasks', 'Tareas completadas')
    action.textContent = t('+ Add one', '+ Sumar uno')
    undo.textContent = t('Undo', 'Deshacer')
    function render() {
      total.textContent = count
      total.style.fontSize = Math.min(64, 250 / String(count).length) + 'px'
      undo.disabled = count === 0
      action.disabled = count === 2147483647
    }
    function change(delta) {
      count += delta
      save(key, count)
      render()
    }
    action.onclick = () => change(1)
    undo.onclick = () => change(-1)
    render()
    return cleanup
  }

  const board = find('.board')
  const pads = Array.from({length: memory ? 4 : 9}, (_, i) => {
    const pad = button(board)
    pad.disabled = true
    pad.textContent = memory ? i + 1 : '·'
    return pad
  })
  screen.onkeydown = event => {
    if (event.altKey || event.ctrlKey || event.metaKey || event.repeat) return
    if (/^[1-9]$/.test(event.key)) pads[Number(event.key) - 1]?.click()
  }
  function stat(label, value) {
    const element = document.createElement('span')
    element.textContent = label
    const number = document.createElement('b')
    number.textContent = value
    element.append(number)
    find('.stats').append(element)
    return number
  }
  const score = stat(t('Score', 'Puntos'), 0)
  const progress = memory ? stat(t('Round', 'Ronda'), 1) : stat(t('Time', 'Tiempo'), '20s')
  const best = stat(t('Best', 'Récord'), read(key))
  function point() {
    const value = Number(score.textContent) + 1
    score.textContent = value
    if (value > Number(best.textContent)) {
      best.textContent = value
      save(key, value)
    }
  }
  const play = t('Play', 'Jugar')
  const again = t('Play again', 'Volver a jugar')
  action.textContent = play
  if (memory) {
    board.classList.add('echo')
    hint.textContent = t('Repeat the pattern', 'Repite la secuencia')
    const sequence = []
    let index
    function light(i) {
      pads.forEach((pad, j) => pad.classList.toggle('lit', i === j))
    }
    function nextRound() {
      sequence.push(Math.floor(Math.random() * 4))
      progress.textContent = sequence.length
      hint.textContent = t('Watch closely', 'Observa la secuencia')
      index = 0
      function flash() {
        if (index === sequence.length) {
          index = 0
          hint.textContent = t('Your turn', 'Tu turno')
          pads.forEach(pad => pad.disabled = false)
          return
        }
        light(sequence[index++])
        timer = setTimeout(() => {
          light(null)
          timer = setTimeout(flash, 220)
        }, 520)
      }
      timer = setTimeout(flash, 450)
    }
    pads.forEach((pad, i) => {
      pad.onclick = () => {
        clearTimeout(timer)
        light(i)
        const expected = sequence[index++]
        if (i !== expected) {
          hint.textContent = t('Game over · Expected ', 'Fin · Tocaba el ') + (expected + 1)
          action.textContent = again
        } else if (index === sequence.length) {
          point()
          hint.textContent = t('Correct!', '¡Correcto!')
          timer = setTimeout(() => { light(null); nextRound() }, 500)
        } else {
          timer = setTimeout(() => light(null), 150)
          return
        }
        if (board.contains(document.activeElement)) action.focus({preventScroll: true})
        pads.forEach(p => p.disabled = true)
      }
    })
    action.onclick = () => {
      clearTimeout(timer)
      sequence.length = 0
      light(null)
      score.textContent = 0
      action.textContent = t('Restart', 'Reiniciar')
      pads.forEach(pad => pad.disabled = true)
      nextRound()
    }
    return cleanup
  }

  const instructions = t('Tap the glowing tile', 'Toca la casilla iluminada')
  let target = 4
  let playing = false
  let left = 20000
  let deadline
  function render() {
    pads.forEach((pad, i) => {
      const lit = i === target && (playing || action.textContent === play)
      pad.disabled = !playing
      pad.classList.toggle('lit', lit)
      pad.setAttribute('aria-label', (lit ? t('Target ', 'Objetivo ') : t('Tile ', 'Casilla ')) + (i + 1))
      pad.innerHTML = lit ? `<svg viewBox="0 0 36 36" aria-hidden="true">
        <path fill="currentColor" d="M18 0Q20 16 36 18Q20 20 18 36Q16 20 0 18Q16 16 18 0"/>
        <circle cx="30" cy="6" r="3" fill="currentColor"/></svg>` : '·'
    })
  }
  function tick() {
    left = Math.max(0, deadline - performance.now())
    progress.textContent = Math.ceil(left / 1000) + 's'
    if (left === 0) {
      playing = false
      if (board.contains(document.activeElement)) action.focus({preventScroll: true})
      hint.textContent = t("Time’s up!", '¡Se acabó el tiempo!')
      action.textContent = again
      render()
    }
  }
  function clock() {
    tick()
    if (playing) timer = setTimeout(clock, 100)
  }
  pads.forEach((pad, i) => {
    pad.onclick = () => {
      tick()
      if (!playing || i !== target) return
      point()
      target = (target + 1 + Math.floor(Math.random() * 8)) % 9
      render()
    }
  })
  action.onclick = () => {
    clearTimeout(timer)
    if (playing) {
      tick()
      if (!playing) return
      playing = false
      action.textContent = t('Resume', 'Continuar')
      hint.textContent = t('Paused', 'En pausa')
    } else {
      if (left === 0 || left === 20000) {
        score.textContent = 0
        left = 20000
        target = Math.floor(Math.random() * 9)
      }
      deadline = performance.now() + left
      playing = true
      action.textContent = t('Pause', 'Pausar')
      hint.textContent = instructions
      clock()
    }
    render()
  }
  hint.textContent = instructions
  render()
  return cleanup
}
