import assert from 'node:assert/strict'
import { execFileSync } from 'node:child_process'
import { mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { test } from 'node:test'
import { fileURLToPath, pathToFileURL } from 'node:url'

const measure = fileURLToPath(new URL('./measure.mjs', import.meta.url))

test('site leaves consent and ordinary actions alone and measures both resting layouts', (t) => {
  const dir = mkdtempSync(join(tmpdir(), 'taste-site-'))
  t.after(() => rmSync(dir, { recursive: true, force: true }))
  const file = join(dir, 'reference.html')
  writeFileSync(file, `<!doctype html>
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <style>
      :root { --accent: #7854b9 }
      h1 { font-size: 36px }
      button { background: var(--accent); border-radius: 13px; transition: background-color 175ms }
      button:hover { background: #52307c }
      @media (max-width: 600px) {
        :root { --accent: #7744bb }
        h1 { font-size: 23px }
        button { border-radius: 8px }
      }
    </style>
    <h1>Voorstel nog open</h1>
    <button>Akkoord met voorstel</button>
    <aside>Cookies <button>Accept</button></aside>
    <script>
      document.onclick = () => document.querySelector('h1').textContent = 'Clicked'
      document.querySelector('button').onmouseenter = () => sessionStorage.hovered = 'yes'
      if (sessionStorage.hovered) document.documentElement.style.setProperty('--accent', '#000000')
    </script>`)
  execFileSync(process.execPath, [measure, 'site', pathToFileURL(file).href, dir], { timeout: 60000 })
  for (const [suffix, width, size, radius, color] of [
    ['', 1440, 36, 13, '#7854b9'],
    ['-phone', 390, 23, 8, '#7744bb'],
  ]) {
    const data = JSON.parse(readFileSync(join(dir, 'digest' + suffix + '.json')))
    assert.equal(data.viewport, width)
    assert.ok(data.type.find(row => row.sample === 'Voorstel nog open')?.value.includes(size + 'px/'))
    assert.equal(data.radius[0].value, radius + 'px')
    assert.deepEqual(data.vars, ['--accent: ' + color])
    assert.equal(data.fill[0].value, color)
  }
  assert.notDeepEqual(readFileSync(join(dir, 'hover-1-rest.png')), readFileSync(join(dir, 'hover-1-hover.png')))
})

test('pick reads the requested pixel even where its neighbours differ', (t) => {
  const dir = mkdtempSync(join(tmpdir(), 'taste-pick-'))
  t.after(() => rmSync(dir, { recursive: true, force: true }))
  const file = join(dir, 'dot.png')
  // A single red pixel in the middle of a white 3×3 PNG.
  writeFileSync(file, 'iVBORw0KGgoAAAANSUhEUgAAAAMAAAADCAIAAADZSiLoAAAAHElEQVQI1zXGsQEAMAzDINz/f1amMrEKeLD9FQ5dOAUDtd1IuwAAAABJRU5ErkJggg==', 'base64')
  const result = execFileSync(process.execPath, [measure, 'pick', file, '1,1', '2,2'], { encoding: 'utf8' })
  assert.match(result, /1,1  #ff0000/)
  assert.match(result, /2,2  #ffffff/)
})
