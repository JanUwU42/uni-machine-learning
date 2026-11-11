// Erzeugt die Screenshots des ausgeführten Notebooks (Teil d) für die Ausarbeitung.
// Aufruf (im Ordner praesentation/):  node screenshots.mjs
import { chromium } from 'playwright-chromium'
import { fileURLToPath } from 'node:url'
import path from 'node:path'

const hier = path.dirname(fileURLToPath(import.meta.url))
const html = path.join(hier, '..', 'ergebnisse', 'betrug_vorhersage.html')
const ziel = path.join(hier, '..', 'ausarbeitung', 'screenshots')
const gruppen = [[0, 4], [5, 8], [9, 12]]

const browser = await chromium.launch()
const seite = await browser.newPage({ viewport: { width: 1120, height: 900 }, deviceScaleFactor: 2 })
await seite.goto('file://' + html)
await seite.waitForTimeout(1500)
const zellen = await seite.locator('.jp-Cell').all()
console.log('Zellen:', zellen.length)
for (const [i, [von, bis]] of gruppen.entries()) {
  const a = await zellen[von].boundingBox()
  const b = await zellen[bis].boundingBox()
  await seite.screenshot({
    path: path.join(ziel, `d_notebook_${i + 1}.png`), fullPage: true,
    clip: { x: 0, y: a.y - 6, width: 1120, height: b.y + b.height - a.y + 12 },
  })
}

// Größer lesbare Ausschnitte für die Präsentation
const folie = await browser.newPage({ viewport: { width: 880, height: 900 }, deviceScaleFactor: 2 })
await folie.goto('file://' + html)
await folie.waitForTimeout(1500)
const fz = await folie.locator('.jp-Cell').all()
for (const [i, [von, bis]] of [[7, 8], [9, 10]].entries()) {
  const a = await fz[von].boundingBox()
  const b = await fz[bis].boundingBox()
  await folie.screenshot({
    path: path.join(hier, 'public', 'bilder', `folie_notebook_${i + 1}.png`), fullPage: true,
    clip: { x: 0, y: a.y - 6, width: 880, height: b.y + b.height - a.y + 12 },
  })
}
await browser.close()
