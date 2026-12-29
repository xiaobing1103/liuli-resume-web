<script setup>
import { computed } from 'vue'
import { ArrowLeft, ArrowRight, ArrowUpRight, ChevronRight, Download, Layers3, ScanLine } from '@lucide/vue'
import { useRoute } from 'vue-router'
import projects from './projects.json'
import caseStudies from './case-studies'
import caseArchitecture from './case-architecture'

const props = defineProps({ project: Object })
const pdfUrl = import.meta.env.RESUME_PDF_URL
const route = useRoute()
const study = computed(() => props.project && caseStudies[props.project.id])
const implementation = computed(() => props.project && caseArchitecture[props.project.id])
const demo = computed(() => props.project?.links.find(link => link.primary))
const flowImage = computed(() => import.meta.env.BASE_URL + 'flows/' + props.project?.id)
const flowAlt = computed(() => implementation.value?.flow.map(([title, body]) => title + '，' + body).join(' → '))
const query = computed(() => typeof route.query.category === 'string' ? { category: route.query.category } : {})
const backLink = computed(() => ({ name: 'home', hash: '#projects', query: query.value }))
const adjacent = computed(() => {
  const scope = query.value.category
  const subset = projects.some(project => project.id === props.project?.id && project.category === scope)
    ? projects.filter(project => project.category === scope)
    : projects
  const index = subset.findIndex(project => project.id === props.project?.id)
  return [
    { project: subset[index - 1], direction: 'previous' },
    { project: subset[index + 1], direction: 'next' },
  ].filter(item => item.project)
})
const sections = [
  ['contribution', '项目背景与我的职责'],
  ['architecture', '架构搭建'],
  ['workflow', '项目流程图'],
  ['modules', '功能模块与实现'],
  ['process', '开发流程'],
  ['decisions', '开发思路与方案选择'],
  ['challenges', '技术难点与解决方式'],
  ['delivery', '交付与体验'],
]
</script>

<template>
  <main v-if="project && study && implementation" class="shell case-page">
    <nav class="case-breadcrumb" aria-label="当前位置">
      <RouterLink :to="backLink"><ArrowLeft :size="16" /> 项目作品</RouterLink>
      <ChevronRight :size="14" aria-hidden="true" />
      <span aria-current="page">{{ project.area }}</span>
    </nav>

    <header class="case-hero">
      <div class="case-hero-body">
        <div class="case-label"><Layers3 :size="16" /> {{ project.area }}<span class="case-scope">{{ implementation.scope }}</span></div>
        <h1>{{ project.title }}</h1>
        <p class="case-purpose">{{ project.purpose }}</p>
        <ul class="tags" aria-label="技术栈"><li v-for="tech in project.stack" :key="tech">{{ tech }}</li></ul>
      </div>
      <div class="case-actions">
        <a v-if="demo" class="button primary" :href="demo.url" target="_blank" rel="noopener noreferrer">
          {{ demo.label }} <ArrowUpRight :size="16" />
        </a>
        <a v-if="pdfUrl" class="button secondary" :href="pdfUrl" target="_blank" rel="noopener noreferrer"><Download :size="17" /> PDF 简历</a>
      </div>
    </header>

    <div class="case-layout">
      <aside class="case-aside">
        <nav class="case-contents" aria-label="案例目录">
          <p>案例目录</p>
          <ul>
            <li v-for="[id, label] in sections" :key="id">
              <RouterLink :to="{ hash: '#' + id, query }" custom v-slot="{ href, navigate }">
                <a :href="href" :aria-current="route.hash === '#' + id ? 'location' : undefined" @click="navigate">{{ label }}</a>
              </RouterLink>
            </li>
          </ul>
        </nav>
      </aside>

      <div class="case-main">
        <section id="contribution" class="case-section" aria-labelledby="contribution-title">
          <h2 id="contribution-title">项目背景与我的职责</h2>
          <p>{{ study.context }}</p>
          <div class="case-role"><h3>我负责的部分</h3><p>{{ study.contribution }}</p></div>
        </section>

        <section id="architecture" class="case-section" aria-labelledby="architecture-title">
          <h2 id="architecture-title">架构搭建</h2>
          <p>{{ implementation.foundation }}</p>
          <dl class="case-layers">
            <div v-for="[layer, description] in implementation.layers" :key="layer">
              <dt>{{ layer }}</dt><dd>{{ description }}</dd>
            </div>
          </dl>
        </section>

        <section id="workflow" class="case-section" aria-labelledby="workflow-title">
          <div class="case-section-heading">
            <h2 id="workflow-title">项目流程图</h2>
            <a class="flow-download" :href="flowImage + '.png'" target="_blank" rel="noopener noreferrer"><ScanLine :size="15" /> 查看原图</a>
          </div>
          <figure class="case-flow">
            <picture>
              <source media="(max-width: 650px)" :srcset="flowImage + '-mobile.png'">
              <img :src="flowImage + '.png'" :alt="flowAlt" width="1240" height="380" decoding="async">
            </picture>
            <figcaption>{{ implementation.captions }}</figcaption>
          </figure>
        </section>

        <section id="modules" class="case-section" aria-labelledby="modules-title">
          <div class="case-section-heading">
            <h2 id="modules-title">功能模块与实现</h2>
            <span class="case-module-count">{{ implementation.modules.length }} 个模块</span>
          </div>
          <ul class="case-modules">
            <li v-for="[name, description] in implementation.modules" :key="name">
              <h3>{{ name }}</h3><p>{{ description }}</p>
            </li>
          </ul>
        </section>

        <section id="process" class="case-section" aria-labelledby="process-title">
          <h2 id="process-title">开发流程</h2>
          <ol class="case-steps">
            <li v-for="[title, body] in study.process" :key="title">
              <h3>{{ title }}</h3>
              <p>{{ body }}</p>
            </li>
          </ol>
        </section>

        <section id="decisions" class="case-section" aria-labelledby="decisions-title">
          <h2 id="decisions-title">开发思路与方案选择</h2>
          <div class="case-cards">
            <article v-for="[title, body] in study.decisions" :key="title">
              <h3>{{ title }}</h3><p>{{ body }}</p>
            </article>
          </div>
        </section>

        <section id="challenges" class="case-section" aria-labelledby="challenges-title">
          <h2 id="challenges-title">技术难点与解决方式</h2>
          <div class="case-cards">
            <article v-for="[title, body] in study.challenges" :key="title">
              <h3>{{ title }}</h3><p>{{ body }}</p>
            </article>
          </div>
        </section>

        <section id="delivery" class="case-section" aria-labelledby="delivery-title">
          <h2 id="delivery-title">交付与体验</h2>
          <p>{{ study.outcome }}</p>
          <div v-if="project.links.length" class="case-links">
            <a v-for="link in project.links" :key="link.url" class="button secondary" :href="link.url" target="_blank" rel="noopener noreferrer">
              {{ link.label }} <ArrowUpRight :size="15" />
            </a>
          </div>
          <p v-if="project.note" class="case-note">{{ project.note }}</p>
        </section>

        <nav class="case-pagination" aria-label="浏览其他项目">
          <RouterLink v-for="item in adjacent" :key="item.project.id"
            :to="{ name: 'project', params: { id: item.project.id }, query }"
            :class="{ 'case-next': item.direction === 'next' }"
          >
            <span>{{ item.direction === 'previous' ? '上一篇' : '下一篇' }}</span>
            <strong><ArrowLeft v-if="item.direction === 'previous'" :size="16" /> {{ item.project.title }} <ArrowRight v-if="item.direction === 'next'" :size="16" /></strong>
          </RouterLink>
        </nav>
      </div>
    </div>
  </main>

  <main v-else class="shell case-page case-fallback">
    <h1>找不到该项目</h1>
    <RouterLink class="button secondary" :to="backLink"><ArrowLeft :size="16" /> 返回项目列表</RouterLink>
  </main>
</template>
