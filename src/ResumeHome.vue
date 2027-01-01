<script setup>
import { computed } from 'vue'
import {
  ArrowDown, ArrowDownToLine, ArrowUpRight, BookOpen, Box, Braces, BriefcaseBusiness,
  Database, Gamepad2, GraduationCap, Layers3, LayoutDashboard, MapPin,
  Monitor, ShieldCheck, ShoppingBag, Smartphone, Sparkles, Terminal, Users, Workflow,
} from '@lucide/vue'
import { useRoute, useRouter } from 'vue-router'
import profile from './profile.json'
import projects from './projects.json'
import caseArchitecture from './case-architecture'

const pdfUrl = import.meta.env.RESUME_PDF_URL
const filters = [
  ['all', '全部项目'],
  ['tekmark', 'TekMark'],
  ['work', '过往项目'],
  ['personal', '个人项目'],
  ['tools', '工具与脚本'],
]
const glyphs = {
  shopping: ShoppingBag, mobile: Smartphone, team: Users, layout: LayoutDashboard,
  layers: Layers3, sparkles: Sparkles, shield: ShieldCheck, box: Box, monitor: Monitor,
  book: BookOpen, gamepad: Gamepad2, workflow: Workflow, terminal: Terminal, database: Database,
}
const groups = [
  { name: '前端架构', icon: Braces, terms: ['TypeScript', 'React', 'Vue 2 / 3', 'Angular', '状态管理', '动态路由'] },
  { name: '跨端与图形', icon: Layers3, terms: ['Expo / React Native', 'uni-app', 'Electron', 'Shopify Liquid', 'Canvas / Konva', 'Three.js / WebGL 2'] },
  { name: '构建与交付', icon: Workflow, terms: ['Vite', 'Webpack', 'qiankun', 'Playwright', 'Docker', 'Jenkins', 'Nginx'] },
  { name: '服务与工具', icon: Terminal, terms: ['Node.js', 'SQLite', 'Spring Boot', 'MySQL', 'Python', 'Kotlin'] },
]
const positions = [
  { dates: '2025.11–2027.01.31', company: '广州天码汇科有限公司', role: '高级前端开发工程师' },
  { dates: '2023.10–2025.11', company: '中山市域方科技有限公司', role: '高级前端开发工程师' },
  { dates: '2023.02–2023.06', company: '广州红帆科技有限公司', role: '中级前端开发工程师（短期项目）' },
  { dates: '2020.12–2022.11', company: '和合信诺大数据有限公司', role: '中级前端开发工程师' },
  { dates: '2019.03–2020.11', company: '长沙神漫文化有限公司', role: '初级前端开发工程师' },
]
const route = useRoute()
const router = useRouter()
const active = computed(() => filters.some(([key]) => key === route.query.category) ? route.query.category : 'all')
const visible = computed(() => active.value === 'all' ? projects : projects.filter(project => project.category === active.value))
const categoryQuery = computed(() => active.value === 'all' ? {} : { category: active.value })

function filter(key) {
  router.replace({ name: 'home', hash: route.hash, query: key === 'all' ? {} : { category: key } })
}
</script>

<template>
  <main id="top" class="shell">
    <section class="hero" aria-labelledby="name">
      <div class="hero-copy">
        <p class="hero-label">
          <MapPin :size="15" /> 广州 <span></span> 已离职 <span></span> 联系方式 {{ profile.contact }}
        </p>
        <h1 id="name">刘立<span>.</span></h1>
        <h2>高级前端开发工程师</h2>
        <p class="intro">2019 年起从事前端开发，交付企业后台、移动应用和电商项目。专注跨框架组件复用、复杂业务流程与前端工程化。</p>
        <div class="hero-actions">
          <RouterLink class="button primary" :to="{ name: 'home', hash: '#projects', query: categoryQuery }">查看项目 <ArrowDown :size="17" /></RouterLink>
          <a v-if="pdfUrl" class="button secondary" :href="pdfUrl" target="_blank" rel="noopener noreferrer">
            <ArrowDownToLine :size="17" /> PDF 简历
          </a>
        </div>
      </div>

      <aside class="hero-visual" aria-label="最近工作经历与技术栈">
        <div class="orbit orbit-one" aria-hidden="true"></div>
        <div class="orbit orbit-two" aria-hidden="true"></div>
        <div class="orbit orbit-three" aria-hidden="true"></div>
        <div class="stack-panel">
          <div class="stack-window">
            <span class="stack-window-dots" aria-hidden="true"><i></i><i></i><i></i></span>
            <span>技术栈</span>
            <Terminal :size="16" />
          </div>
          <div class="stack-body">
            <div class="stack-role"><BriefcaseBusiness :size="17" /><span>{{ positions[0].company }}</span></div>
            <p>{{ positions[0].dates }}</p>
            <div class="stack-lines">
              <div><span>前端</span><strong>TypeScript · React · Vue</strong></div>
              <div><span>跨端</span><strong>Expo · uni-app · Electron</strong></div>
              <div><span>交付</span><strong>Vite · Playwright · Docker</strong></div>
            </div>
          </div>
        </div>
      </aside>
    </section>

    <section id="projects" class="section projects" aria-labelledby="projects-title">
      <div class="section-heading">
        <div>
          <h2 id="projects-title">项目<span>作品</span></h2>
          <p>企业产品、个人应用与开发工具</p>
        </div>
        <span class="result-count" aria-live="polite"><strong>{{ visible.length }}</strong> 个项目</span>
      </div>
      <div class="filters" role="group" aria-label="筛选项目">
        <button v-for="[key, label] in filters" :key="key" type="button" :aria-pressed="active === key" @click="filter(key)">{{ label }}</button>
      </div>
      <div class="project-grid">
        <RouterLink
          v-for="project in visible" :key="project.id" class="project-card" :data-category="project.category"
          :aria-label="'阅读项目案例：' + project.title"
          :to="{ name: 'project', params: { id: project.id }, query: categoryQuery }"
        >
          <div class="project-top">
            <span class="project-icon"><component :is="glyphs[project.icon]" :size="21" /></span>
            <span class="project-area">{{ caseArchitecture[project.id].scope }}</span>
          </div>
          <h3>{{ project.title }}</h3>
          <p class="project-purpose">{{ project.purpose }}</p>
          <ul class="tags" aria-label="技术栈"><li v-for="tech in project.stack" :key="tech">{{ tech }}</li></ul>
          <span class="project-open">查看完整案例 <ArrowUpRight :size="17" /></span>
        </RouterLink>
      </div>
    </section>

    <section id="experience" class="section experience" aria-labelledby="experience-title">
      <div class="section-heading"><div><h2 id="experience-title">工作<span>经历</span></h2></div></div>
      <div class="experience-layout">
        <ol class="timeline">
          <li v-for="job in positions" :key="job.company">
            <span class="job-dates">{{ job.dates }}</span>
            <div><h3>{{ job.company }}</h3><p>{{ job.role }}</p></div>
          </li>
        </ol>
        <aside class="education">
          <GraduationCap :size="24" />
          <h3>教育经历</h3>
          <strong>湖南网络工程职业学院</strong>
          <p>专科</p>
          <strong>深圳大学</strong>
          <p>视觉传达设计本科</p>
          <p class="language">日语 N2 相当</p>
        </aside>
      </div>
    </section>

    <section id="skills" class="section skills" aria-labelledby="skills-title">
      <div class="section-heading"><div><h2 id="skills-title">技术<span>能力</span></h2></div></div>
      <div class="skill-grid">
        <article v-for="group in groups" :key="group.name" class="skill-card">
          <component :is="group.icon" :size="21" />
          <h3>{{ group.name }}</h3>
          <ul class="tags"><li v-for="term in group.terms" :key="term">{{ term }}</li></ul>
        </article>
      </div>
    </section>
  </main>
</template>
