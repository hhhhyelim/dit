import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'
import LoginView from '../views/LoginView.vue'
import SignupView from '../views/SignupView.vue'
import MyPageView from '@/views/MyPageView.vue'
import ProjectRecommendView from '@/views/ProjectRecommendView.vue'

const routes = [
  { path: '/', name: 'home', component: HomeView },
  { path: '/login', name: 'login', component: LoginView },
  { path: '/signup', name: 'signup', component: SignupView },
  { path: '/mypage', name: 'mypage', component: MyPageView },
  {
    path: '/projects',
    name: 'projects',
    component: ProjectRecommendView,
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router