import { createRouter, createWebHistory, START_LOCATION } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import HomeView from '../views/HomeView.vue'
import LoginView from '../views/LoginView.vue'
import SignupView from '../views/SignupView.vue'

import MyPageView from '@/views/MyPageView.vue'
import MyPageTestsView from '@/views/MyPageTestsView.vue'
import MyPageSavedProjectsView from '@/views/MyPageSavedProjectsView.vue'
import MyPageAccountSettingsView from '@/views/MyPageAccountSettingsView.vue'

import ProjectRecommendView from '@/views/ProjectRecommendView.vue'
import CommunityListView from '@/views/community/CommunityListView.vue'
import CommunityDetailView from '@/views/community/CommunityDetailView.vue'
import CommunityCreateView from '@/views/community/CommunityCreateView.vue'
import CommunityEditView from '@/views/community/CommunityEditView.vue'

// DBTI 관련 View 컴포넌트 임포트
import DbtiMainView from '@/views/dbti/DbtiMainView.vue'
import DbtiExamView from '@/views/dbti/DbtiExamView.vue'
import DbtiResultView from '@/views/dbti/DbtiResultView.vue'

const routes = [
  { path: '/', name: 'home', component: HomeView },
  { path: '/login', name: 'login', component: LoginView },
  { path: '/signup', name: 'signup', component: SignupView },
  
  // mypage
  { path: '/mypage', name: 'mypage', component: MyPageView },
  { path: '/mypage/saved', name: 'mypage-saved', component: MyPageSavedProjectsView },
  { path: '/mypage/tests', name: 'mypage-tests', component: MyPageTestsView },
  { path: '/mypage/settings', name: 'mypage-settings', component: MyPageAccountSettingsView },

  
  {
    path: '/projects',
    name: 'projects',
    component: ProjectRecommendView,
  },

  // dbti
  { path: '/dbti', name: 'dbti-main', component: DbtiMainView }, // DBTI 홈 화면
  { path: '/dbti/exam', name: 'dbti-exam', component: DbtiExamView }, // 질문지 진행 화면
  { path: '/dbti/result/:id', name: 'dbti-result', component: DbtiResultView }, // 결과 디테일 화면
  
  // 커뮤니티
  {
    path: '/community',
    name: 'community',
    component: CommunityListView,
  },
  {
    path: '/community/:postId',
    name: 'community-detail',
    component: CommunityDetailView,
  },
  {
    path: '/community/create',
    name: 'community-create',
    component: CommunityCreateView,
  },
  {
  path: '/community/:postId/edit',
  name: 'community-edit',
  component: CommunityEditView,
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

router.beforeEach((to, from) => {
  if (to.name === 'login' || to.name === 'signup') {
    const authStore = useAuthStore()

    if (authStore.isLogin) {
      alert('이미 로그인되어 있어요.')
      return { name: 'home' }
    }
  }

  if (to.name === 'dbti-exam' || to.name === 'dbti-result' || to.name === 'projects') {
    const authStore = useAuthStore()

    if (!authStore.isLogin) {
      alert('로그인 후 이용할 수 있어요.')
      return { name: 'login' }
    }
  }

  // 결과 페이지는 검사 완료/마이페이지 이동 등 앱 내부 라우팅을 통해서만 접근 가능
  // (주소창 직접 입력, 새로고침, 외부 링크 등 직접 진입은 차단)
  if (to.name === 'dbti-result' && from === START_LOCATION) {
    alert('잘못된 접근이에요.')
    return { name: 'dbti-main' }
  }
})

router.afterEach((to, from) => {
  if (from !== START_LOCATION) {
    window.scrollTo(0, 0)
  }
})

export default router
