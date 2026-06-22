<template>
  <div class="text-center py-5">
    <h1 class="fw-black text-dark mb-2">나의 개발 성향을 알아봐요</h1>
    <p class="text-muted font-medium mb-4">내 개발 성향을 알고 나면 잘 맞는 프로젝트 주제를 만날 수 있어요.</p>
    
    <div class="my-4">
      <img 
        :src="dbtiCharacterImg" 
        alt="DBTI 캐릭터" 
        class="img-fluid mx-auto" 
        style="width: 450px; height: 450px; object-fit: contain;"
      />
    </div>

    <!-- 🎯 RouterLink 대신 일반 버튼으로 변경하고 클릭 이벤트를 바인딩합니다 -->
    <button 
      class="btn btn-indigo rounded-pill px-5 py-2 fw-bold fs-5 shadow-sm mt-3"
      @click="startTest"
    >
      테스트 시작하기
    </button>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import dbtiCharacterImg from '@/assets/images/dbti/DbtiCharacter.png'

const router = useRouter()
const authStore = useAuthStore()

// 🎯 테스트 시작하기 버튼 클릭 시 로그인 검증 분기
const startTest = () => {
  if (authStore.isLogin) {
    // 1. 로그인 상태라면 진짜 테스트 주소인 dbti-exam 으로 진입!
    router.push({ name: 'dbti-exam' })
  } else {
    // 2. 비로그인 상태라면 시안과 일치하게 얼럿을 띄우고 로그인으로 튕겨내기
    alert('로그인이 필요합니다.')
    router.push({ name: 'login' })
  }
}
</script>

<style scoped>
.btn-indigo {
  background-color: #5c4eff !important;
  color: #ffffff !important;
  letter-spacing: -0.02em;
  transition: all 0.2s ease-in-out;
}
.btn-indigo:hover {
  background-color: #493cd9 !important;
  transform: translateY(-2px);
}
.border-indigo {
  border-color: #5c4eff !important;
}
</style>