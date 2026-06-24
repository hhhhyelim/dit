<template>
  <div class="px-4 mt-5 pt-5 border-top border-light-purple">
    <h2 class="fw-black text-dark mb-5 text-start font-inter d-flex align-items-center gap-2" style="font-size: 1.75rem; -webkit-text-stroke: 0.8px currentColor;">
      <img 
        :src="logoImg" 
        alt="Dit 로고" 
        style="height: 2.5rem; width: auto; object-fit: contain; margin-top: -0.2rem;" 
      />
      <span>은 이렇게 만들어졌어요</span>
    </h2>
    
    <div class="row g-4 justify-content-center px-2">
      <div class="col-md-4 d-flex align-items-center justify-content-center gap-3" v-for="(stat, idx) in stats" :key="idx">
        <div class="flex-shrink-0 d-flex align-items-center justify-content-center" style="width: 56px;">
          <img :src="stat.icon" :alt="stat.label" style="width: 52px; height: 52px; object-fit: contain;" />
        </div>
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
import { onMounted, reactive } from 'vue'
import axios from 'axios'

// 공통 로고 이미지 파일 import
import logoImg from '@/assets/images/common/Logo.png'
import home4Img from '@/assets/images/home/home4.png'
import home5Img from '@/assets/images/home/home5.png'
import home6Img from '@/assets/images/home/home6.png'

const stats = reactive([
  { icon: home4Img, value: '0+', label: '검사 참여자' },
  { icon: home5Img, value: '0+', label: '추천된 프로젝트' },
  { icon: home6Img, value: '4.8/5', label: '사용자 만족도' }
])

onMounted(async () => {
  try {
    const response = await axios.get('http://localhost:8000/api/v1/home/stats/')
    stats[0].value = `${response.data.test_count.toLocaleString()}+`
    stats[1].value = `${response.data.recommended_project_count.toLocaleString()}+`
  } catch (error) {
    console.error('홈 통계 조회 실패:', error)
  }
})
</script>