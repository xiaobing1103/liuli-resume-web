<script setup>
import { ArrowUpRight, Braces, CodeXml } from '@lucide/vue'
</script>

<template>
  <header class="site-header">
    <div class="shell nav">
      <RouterLink class="brand" :to="{ name: 'home' }" aria-label="刘立，返回页首">
        <span class="brand-mark"><Braces :size="19" /></span>
        <span>刘立<span class="brand-dot">.</span></span>
      </RouterLink>
      <nav class="nav-links" aria-label="页面导航">
        <RouterLink :to="{ name: 'home', hash: '#projects' }">项目作品</RouterLink>
        <RouterLink :to="{ name: 'home', hash: '#experience' }">工作经历</RouterLink>
        <RouterLink :to="{ name: 'home', hash: '#skills' }">技术能力</RouterLink>
      </nav>
      <a class="profile-link" href="https://github.com/xiaobing1103" target="_blank" rel="noopener noreferrer" aria-label="刘立的 GitHub">
        <CodeXml :size="17" /><span>GitHub</span><ArrowUpRight class="nav-arrow" :size="13" />
      </a>
    </div>
  </header>
  <RouterView />
  <footer class="site-footer">
    <div class="shell footer-inner">
      <span>刘立 · 高级前端开发工程师</span>
      <a href="https://github.com/Resaizu/portfolio" target="_blank" rel="noopener noreferrer">开源样式 Resaizu <ArrowUpRight :size="13" /></a>
    </div>
  </footer>
</template>
