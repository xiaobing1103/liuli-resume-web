import { existsSync } from 'node:fs'
import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

const pagesBase = process.env.PAGES_BASE_PATH
const pdfUrl = pagesBase && !existsSync('public/resume.pdf')
  ? ''
  : (pagesBase || '/') + 'resume.pdf'

export default defineConfig({
  base: pagesBase || '/resume/',
  define: { 'import.meta.env.RESUME_PDF_URL': JSON.stringify(pdfUrl) },
  plugins: [vue()],
})
