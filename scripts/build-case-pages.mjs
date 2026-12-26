import { access, mkdir, readFile, writeFile } from 'node:fs/promises'
import caseStudies from '../src/case-studies.js'
import architecture from '../src/case-architecture.js'

const projects = JSON.parse(await readFile(new URL('../src/projects.json', import.meta.url), 'utf8'))
const index = new URL('../dist/index.html', import.meta.url)
const markup = await readFile(index, 'utf8')
const escapeHtml = value => value.replace(/[&<>"']/g, char => ({
  '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;',
})[char])

for (const project of projects) {
  const details = architecture[project.id]
  if (!/^[a-z0-9-]+$/.test(project.id) || !caseStudies[project.id] || !details?.modules.length || details.flow.length !== 6) {
    throw new Error('Invalid project case: ' + project.id)
  }
  for (const suffix of ['', '-mobile']) {
    await access(new URL('flows/' + project.id + suffix + '.png', index))
  }
  const directory = new URL('projects/' + project.id + '/', index)
  const page = markup
    .replace(/<title>.*?<\/title>/, () => '<title>' + escapeHtml(project.title) + ' · 刘立的项目案例</title>')
    .replace(/(<meta name="description" content=")[^"]*/, (_, start) => start + escapeHtml(project.purpose))
  await mkdir(directory, { recursive: true })
  await writeFile(new URL('index.html', directory), page)
}

console.log('Generated ' + projects.length + ' direct-access case study routes.')

