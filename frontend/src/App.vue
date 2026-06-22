<template>
  <div class="d-flex flex-column min-vh-100">
    <TheNavbar />
    
    <main class="flex-grow-1">
      <RouterView />
    </main>

    <Footer />
  </div>
</template>

<script setup>
import { onMounted } from 'vue'
import { RouterView } from 'vue-router'
// 팀원분이 구현한 로그인 인증 상태 관리 스토어
import { useAuthStore } from '@/stores/auth'

// 컴포넌트 임포트 경로
import TheNavbar from './components/common/Navbar.vue';
import Footer from './components/common/Footer.vue';

const authStore = useAuthStore()

// 앱 마운트 시 유저 세션 정보 체크 로직 실행
onMounted(() => {
  authStore.getUserInfo()
})
</script>


<style>
/* scoped를 붙이지 않은 일반 <style> 태그는 프로젝트 전체에 영향을 미칩니다.
   다른 스타일은 일절 건드리지 않고, 오직 'font-family'만 Inter로 덮어씁니다. */
body, 
#app, 
.navbar, 
.btn, 
h1, h2, h3, h4, h5, h6, p, span, a, input, button, select, textarea {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif !important;
}

.fw-black {
  font-weight: 900 !important;
}
</style>
