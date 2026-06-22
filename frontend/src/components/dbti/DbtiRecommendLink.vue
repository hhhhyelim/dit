<template>
  <div class="py-5 mt-4">
    <div class="card border-0 shadow-sm rounded-5 p-4 p-md-5 bg-white link-banner mx-auto max-w-4xl">
      <div class="row align-items-center justify-content-between">
        
        <div class="col-12 col-md-7 mb-4 mb-md-0 text-center text-md-start">
          <span class="text-indigo small fw-bold">추천</span>
          <h4 class="fw-black text-dark my-2 fs-3">DBTI 기반 프로젝트 추천</h4>
          <p class="text-secondary font-medium mb-0 small lh-base">
            프로젝트 주제 정하기 힘들다고요?<br />
            내 개발 성향에 딱 맞는 프로젝트 주제를 찾아봐요.
          </p>
        </div>

        <div class="col-12 col-md-4 text-center">
          <RouterLink 
            :to="{ name: 'projects' }" 
            class="d-block text-decoration-none p-4 rounded-4 text-center shadow-sm action-box text-white"
          >
            <div class="fs-2 mb-2">🃏</div>
            <div class="fw-bold fs-5">프로젝트 추천받기</div>
          </RouterLink>
        </div>

      </div>
    </div>
  </div>
</template>

<script setup>
import { RouterLink } from 'vue-router'
</script>

<style scoped>
.text-indigo { color: #5c4eff !important; }
.max-w-4xl { max-width: 860px; }
.link-banner {
  border: 1px solid #eef1f8 !important;
}
.action-box {
  background: linear-gradient(135deg, #c7c2ff 0%, #a299ff 100%);
  transition: all 0.2s ease-in-out;
}
.action-box:hover {
  transform: scale(1.03);
  background: linear-gradient(135deg, #b8b2ff 0%, #8e83ff 100%);
  box-shadow: 0 10px 25px rgba(92, 78, 255, 0.2) !important;
}
</style>