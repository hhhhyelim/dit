<template>
  <div class="bg-light-blue min-vh-100 font-inter py-5">
    <div class="container max-w-5xl">
      
      <div v-if="isLoading" class="text-center py-5">
        <div class="spinner-border text-indigo" role="status">
          <span class="visually-hidden">Loading...</span>
        </div>
        <p class="text-secondary mt-3 font-medium">나의 개발 성향을 분석하고 있어요...</p>
      </div>

      <div v-else-if="currentType">
        <h2 class="text-center fw-black text-dark mb-5">검사 결과</h2>
        
        <DbtiReportCard :resultData="currentType" @save="handleSaveResult" />
        
        <DbtiChemistry :matchData="compatibilitiesData" />
        <DbtiRecommendLink />
      </div>

    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import axios from 'axios'

import DbtiReportCard from '@/components/dbti/DbtiReportCard.vue'
import DbtiChemistry from '@/components/dbti/DbtiChemistry.vue'
import DbtiRecommendLink from '@/components/dbti/DbtiRecommendLink.vue'

const route = useRoute()
const isLoading = ref(true)

const currentType = ref(null)
const compatibilitiesData = ref(null)

onMounted(async () => {
  const resultId = route.params.id
  try {
    // 🎯 백엔드 결과 상세조회 API 호출연동
    const response = await axios.get(`http://localhost:8000/api/v1/dbti/results/${resultId}/`)
    
    // 명세서 구조 맵핑 분할 저장
    currentType.value = {
      code: response.data.code,
      name: response.data.name,
      description: response.data.description,
      strengths: response.data.strengths,
      projects: response.data.recommended_keywords, // API 규격의 recommended_keywords 매핑
      character_image: response.data.character_image
    }
    
    // 명세서 규격 키 바인딩 저장
    compatibilitiesData.value = response.data.compatibilities
  } catch (error) {
    console.error('결과 리포트 연동 에러:', error)
  } finally {
    isLoading.value = false
  }
})

const handleSaveResult = () => {
  alert('검사 결과가 마이페이지 기록에 성공적으로 저장되었습니다! 💾')
}
</script>

<style scoped>
.bg-light-blue { background-color: #f7f9ff; }
.max-w-5xl { max-width: 1024px; }
</style>