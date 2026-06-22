<template>
  <div class="px-4 mt-5 pt-5 border-top border-light-purple">
    <h2 class="fw-black text-dark mb-5 text-start font-inter d-flex align-items-center gap-2" style="font-size: 2.25rem;">
      <img 
        :src="logoImg" 
        alt="Dit 로고" 
        style="height: 2.5rem; width: auto; object-fit: contain; margin-top: -0.2rem;" 
      />
      <span>은 이렇게 만들어졌어요</span>
    </h2>
    
    <div class="row g-4 text-start justify-content-between px-2">
      <div class="col-md-4 d-flex align-items-center gap-3" v-for="(stat, idx) in stats" :key="idx">
        <div class="fs-1 flex-shrink-0" style="width: 48px; text-align: center;">{{ stat.icon }}</div>
        <div>
          <h4 class="fw-bold text-indigo mb-1 font-inter" style="font-size: 1.75rem; tracking: -0.5px;">
            {{ stat.value }}
          </h4>
          <p class="text-secondary font-inter mb-0 fw-medium" style="font-size: 0.85rem; color: #6c757d !important;">
            {{ stat.label }}
          </p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
// 공통 로고 이미지 파일 import
import logoImg from '@/assets/images/common/Logo.png'

const stats = [
  { icon: '🤖', value: '12,345+', label: '검사 참여자' },
  { icon: '📂', value: '8,765+', label: '추천된 프로젝트' },
  { icon: '📝', value: '4.8/5', label: '사용자 만족도' }
]
</script>

<style scoped>
.text-indigo { color: #5c4eff !important; }
.border-light-purple { border-color: #f1eeff !important; }
.font-inter { font-family: 'Inter', sans-serif; }
.fw-black { font-weight: 900 !important; }
</style>