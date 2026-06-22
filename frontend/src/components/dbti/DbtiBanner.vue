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

    <RouterLink 
      :to="{ name: 'dbti-exam' }" 
      class="btn btn-indigo rounded-pill px-5 py-2 fw-bold fs-5 shadow-sm mt-3"
    >
      테스트 시작하기
    </RouterLink>
  </div>
</template>

<script setup>
import { RouterLink } from 'vue-router'
// 🎯 지정해주신 경로의 이미지 자산을 안전하게 임포트합니다.
import dbtiCharacterImg from '@/assets/images/dbti/DbtiCharacter.png'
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