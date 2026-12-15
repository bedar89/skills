import { readFileSync, writeFileSync } from 'node:fs'
import { dirname, resolve } from 'node:path'

const [, , input, output] = process.argv
if (!input || !output) throw new Error('Usage: node overview.mjs screens.json overview.html')
const { title, context, variants, screens } = JSON.parse(readFileSync(input, 'utf8'))
const unique = values => new Set(values).size === values.length
const label = value => typeof value === 'string' && value.trim()
if (!label(title) || !label(context) || !Array.isArray(variants) || !variants.length ||
    !variants.every(label) || !unique(variants) || !Array.isArray(screens) || !screens.length ||
    !unique(screens.map(s => s.name))) throw new Error('Provide title, context, unique variants and uniquely named screens.')

for (const screen of screens) {
  const { name, group, shots } = screen
  if (!label(group) || !label(name) || !Array.isArray(shots) || shots.length !== variants.length)
    throw new Error('Expected name, group and one shot or null per variant for ' + name)
  screen.shots = shots.map(file => {
    if (file === null) return null
    const png = readFileSync(resolve(dirname(input), file))
    if (png.subarray(0, 8).toString('hex') !== '89504e470d0a1a0a') throw new Error('Expected PNG: ' + file)
    return 'data:image/png;base64,' + png.toString('base64')
  })
}
const data = { title, context, variants, screens: screens.map(({ name, group, shots, note }) => ({ name, group, shots, note })) }
const html = readFileSync(new URL('./overview.html', import.meta.url), 'utf8')
writeFileSync(output, html.replace('/*DATA*/', () => JSON.stringify(data).replaceAll('<', '\\u003c')), { flag: 'wx' })
