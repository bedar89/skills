import { Script } from 'node:vm'
import { test } from 'node:test'
import assert from 'node:assert/strict'
import { execFileSync } from 'node:child_process'
import { mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { tmpdir } from 'node:os'
import { join } from 'node:path'
import { fileURLToPath } from 'node:url'

test('portable overview embeds images, preserves gaps and treats screen names as data', t => {
  const dir = mkdtempSync(join(tmpdir(), 'screens-'))
  t.after(() => rmSync(dir, { recursive: true, force: true }))
  const file = join(dir, 'screens.json')
  const output = join(dir, 'overview.html')
  const run = () => execFileSync(process.execPath, [fileURLToPath(new URL('./overview.mjs', import.meta.url)), file, output], { stdio: 'pipe' })
  const image = 'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg=='
  writeFileSync(join(dir, 'one.png'), image, 'base64')
  const screen = { name: '</script><img>', group: 'Shop', shots: ['one.png'] }
  const save = () => writeFileSync(file, JSON.stringify({ title: 'Review', context: 'Fixture', variants: ['Phone', 'Wide'], screens: [screen] }))
  save()
  assert.throws(run, /one shot or null/)
  screen.shots.push(null)
  save()
  run()
  const html = readFileSync(output, 'utf8')
  new Script(html.split('<script>')[1].split('</script>')[0])
  assert.ok(html.includes('data:image/png;base64,' + image))
  assert.ok(html.includes(',null]'))
  assert.ok(!html.includes(screen.name))
  assert.ok(!html.includes('one.png'))
  assert.throws(run, /EEXIST/)
})
