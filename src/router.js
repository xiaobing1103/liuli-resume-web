import { createRouter, createWebHistory } from 'vue-router'
import ResumeHome from './ResumeHome.vue'
import ProjectDetail from './ProjectDetail.vue'
import projects from './projects.json'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    { path: '/', name: 'home', component: ResumeHome },
    {
      path: '/projects/:id/',
      name: 'project',
      component: ProjectDetail,
      props: route => ({ project: projects.find(project => project.id === route.params.id) }),
    },
  ],
  scrollBehavior(to, from, savedPosition) {
    if (savedPosition) return savedPosition
    if (to.path === from.path && to.hash === from.hash && from.name) return false
    if (to.hash) return { el: to.hash, top: 84 }
    return { top: 0, behavior: 'instant' }
  },
})

router.afterEach(to => {
  const project = projects.find(project => project.id === to.params.id)
  document.title = project ? project.title + ' · 刘立的项目案例' : '刘立 · 高级前端开发工程师'
})

export default router
