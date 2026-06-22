import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'
import LoginView from '../views/LoginView.vue'
import SignupView from '../views/SignupView.vue'
import MyPageView from '@/views/MyPageView.vue'
import ProjectRecommendView from '@/views/ProjectRecommendView.vue'

// DBTI 관련 View 컴포넌트 임포트
import DbtiMainView from '../views/DbtiMainView.vue'
import DbtiExamView from '../views/DbtiExamView.vue'
import DbtiResultView from '../views/DbtiResultView.vue'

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

  { path: '/dbti', name: 'dbti-main', component: DbtiMainView }, // DBTI 홈 화면
  { path: '/dbti/exam', name: 'dbti-exam', component: DbtiExamView }, // 질문지 진행 화면
  { path: '/dbti/result/:id', name: 'dbti-result', component: DbtiResultView }, // 결과 디테일 화면
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router