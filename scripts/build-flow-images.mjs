import { mkdir, readFile } from 'node:fs/promises'
import { fileURLToPath } from 'node:url'
import { chromium } from 'playwright'
import architecture from '../src/case-architecture.js'

const projects = JSON.parse(await readFile(new URL('../src/projects.json', import.meta.url), 'utf8'))
const selected = process.argv.slice(2)
const targets = selected.length ? projects.filter(project => selected.includes(project.id)) : projects
if (selected.some(id => !targets.some(project => project.id === id))) throw new Error('未找到指定的项目')
const output = new URL('../public/flows/', import.meta.url)
await mkdir(output, { recursive: true })

const escapeHtml = value => value.replace(/[&<>"']/g, char => ({
  '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;',
})[char])

function diagram(project, data, mobile) {
  const nodes = data.flow.map(([title, description], index) => `
    <li style="grid-area:${String.fromCharCode(97 + index)}">
      <span class="number">${index + 1}</span>
      <div><strong>${escapeHtml(title)}</strong><p>${escapeHtml(description)}</p></div>
    </li>`).join('')
  return `<!doctype html>
<html lang="zh-CN">
<meta charset="utf-8">
<style>
  * { box-sizing: border-box; }
  html, body { padding: 0; margin: 0; }
  body { background: #101728; font-family: "Microsoft YaHei UI", "PingFang SC", "Noto Sans CJK SC", sans-serif; }
  main {
    padding: ${mobile ? '30px 26px' : '34px 42px'}; color: #f6f9ff;
    background: radial-gradient(ellipse at 85% 7%, #32235e, transparent 65%), linear-gradient(155deg, #14243a, #101728 70%);
  }
  header { display: flex; flex-wrap: wrap; align-items: baseline; gap: 10px 16px; margin-bottom: ${mobile ? '26px' : '28px'}; }
  h1 { font-size: ${mobile ? '35px' : '36px'}; line-height: 1.3; margin: 0; }
  header span { color: #a1f5f7; font-size: ${mobile ? '21px' : '19px'}; }
  .flow { position: relative; }
  ol {
    display: grid; position: relative; padding: 0; margin: 0; list-style: none;
    grid-template-columns: repeat(${mobile ? '2' : '3'}, minmax(0, 1fr));
    grid-template-areas: ${mobile ? '"a b" "d c" "e f"' : '"a b c" "f e d"'};
    gap: ${mobile ? '36px 36px' : '42px 54px'};
  }
  li {
    display: flex; gap: ${mobile ? '11px' : '14px'};
    padding: ${mobile ? '15px 13px' : '19px 16px'};
    min-height: ${mobile ? '114px' : '104px'};
    border: 1px solid #4c6281; border-radius: 14px;
    background: #192943;
  }
  li:nth-child(6) { background: #18333c; border-color: #59aaac; }
  .number {
    display: grid; place-items: center; flex: 0 0 ${mobile ? '28px' : '34px'};
    height: ${mobile ? '28px' : '34px'}; border-radius: 7px; font-weight: 750;
    color: #a3fbff; border: 1px solid #5295aa; background: #173b52;
    font-size: ${mobile ? '18px' : '20px'};
  }
  li > div { min-width: 0; }
  li strong { display: block; font-size: ${mobile ? '26px' : '26px'}; line-height: 1.25; }
  li p { margin: 7px 0 0; line-height: 1.42; font-size: ${mobile ? '21px' : '19px'}; color: #d3e1f7; }
  .connector { position: absolute; z-index: 1; background: #80dce8; transform-origin: left center; height: 2px; }
  .connector::after { content: ""; position: absolute; right: -1px; top: -4px; width: 0; height: 0; border: 5px solid transparent; border-left: 8px solid #80dce8; border-right: 0; }
</style>
<main>
  <header><h1>${escapeHtml(project.title)}</h1><span>项目流程</span></header>
  <div class="flow"><ol>${nodes}</ol></div>
</main>
</html>`
}

async function connectSteps(page) {
  await page.evaluate(() => {
    const flow = document.querySelector('.flow')
    const bounds = flow.getBoundingClientRect()
    const boxes = [...flow.querySelectorAll('li')].map(node => node.getBoundingClientRect())
    const centerX = r => (r.left + r.right) / 2
    const centerY = r => (r.top + r.bottom) / 2
    for (let index = 0; index < boxes.length - 1; index++) {
      const start = boxes[index]
      const end = boxes[index + 1]
      const dx = Math.sign(centerX(end) - centerX(start))
      const dy = Math.sign(centerY(end) - centerY(start))
      const horizontal = centerY(end) === centerY(start)
      const gap = 6
      const x1 = horizontal ? (dx > 0 ? start.right + gap : start.left - gap) : centerX(start)
      const x2 = horizontal ? (dx > 0 ? end.left - gap : end.right + gap) : centerX(end)
      const y1 = horizontal ? centerY(start) : (dy > 0 ? start.bottom + gap : start.top - gap)
      const y2 = horizontal ? centerY(end) : (dy > 0 ? end.top - gap : end.bottom + gap)
      const line = document.createElement('span')
      line.className = 'connector'
      line.style.left = (x1 - bounds.left) + 'px'
      line.style.top = (y1 - bounds.top) + 'px'
      line.style.width = Math.hypot(x2 - x1, y2 - y1) + 'px'
      line.style.transform = 'rotate(' + Math.atan2(y2 - y1, x2 - x1) + 'rad)'
      flow.append(line)
    }
  })
}

const browser = await chromium.launch({ channel: process.env.FLOW_BROWSER_CHANNEL || undefined })
try {
  for (const [mobile, width, suffix] of [[false, 1240, ''], [true, 660, '-mobile']]) {
    const page = await browser.newPage({ viewport: { width, height: 800 }, deviceScaleFactor: 1, locale: 'zh-CN' })
    for (const project of targets) {
      const data = architecture[project.id]
      if (!data || data.flow.length !== 6) throw new Error('Flow requires six steps: ' + project.id)
      await page.setContent(diagram(project, data, mobile))
      await page.evaluate(() => document.fonts.ready)
      await connectSteps(page)
      const file = new URL(project.id + suffix + '.png', output)
      await page.locator('main').screenshot({ path: fileURLToPath(file) })
    }
    await page.close()
  }
  console.log('Generated ' + targets.length * 2 + ' flow images for desktop and mobile.')
} finally {
  await browser.close()
}

