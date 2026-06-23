<template>
  <div ref="cardRef" class="card border-0 shadow-sm p-4 p-md-5 rounded-5 bg-white mb-5 position-relative">

    <div v-if="!isSaving" class="position-absolute top-0 end-0 mt-4 me-4">
      <button
        type="button"
        class="btn btn-outline-secondary rounded-pill px-3 py-2 btn-sm d-flex align-items-center gap-2 font-medium"
        @click="handleSave"
      >
        <span>💾</span> 저장하기
      </button>
    </div>

    <div class="row align-items-center mt-3 mt-md-0">
      <div class="col-12 col-md-4 text-center mb-4 mb-md-0">
        <img
          :src="resolveImageUrl(resultData.character_image) || defaultCharacterImg"
          alt="DBTI 유형 캐릭터"
          class="img-fluid mx-auto result-avatar-img"
        />
      </div>
      
      <div class="col-12 col-md-8">
        <span class="text-indigo fw-bold fs-6">{{ resultData.name }}</span>
        <h1 class="fw-black text-dark display-5 my-1">{{ resultData.code }}</h1>
        <p class="text-secondary fw-medium fs-5 mb-4">{{ resultData.description }}</p>
        
        <hr class="my-4 opacity-50" />

        <div class="mb-4">
          <h5 class="fw-bold text-dark mb-3">✦ 강점</h5>
          <ul class="list-unstyled d-flex flex-column gap-2 mb-0">
            <li v-for="(strength, idx) in resultData.strengths" :key="idx" class="text-secondary fw-medium d-flex gap-2">
              <span class="text-indigo">•</span> {{ strength }}
            </li>
          </ul>
        </div>

        <div>
          <h5 class="fw-bold text-dark mb-3">💡 추천 프로젝트</h5>
          <div class="d-flex flex-wrap gap-2">
            <span 
              v-for="(project, idx) in resultData.projects" 
              :key="idx"
              class="badge bg-indigo-light text-indigo rounded-pill px-3 py-2 border border-indigo-subtle fw-semibold"
            >
              # {{ project }}
            </span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, nextTick } from 'vue'
import html2canvas from 'html2canvas'
import defaultCharacterImg from '@/assets/images/dbti/DbtiTypeCharacter.png'

const API_BASE_URL = 'http://localhost:8000'

const resolveImageUrl = (path) => {
  if (!path) return null
  return path.startsWith('http') ? path : `${API_BASE_URL}${path}`
}

const props = defineProps({
  resultData: {
    type: Object,
    required: true
  }
})

const cardRef = ref(null)
const isSaving = ref(false)

const handleSave = async () => {
  isSaving.value = true
  await nextTick()

  try {
    const canvas = await html2canvas(cardRef.value, {
      backgroundColor: '#ffffff',
      scale: 2,
      useCORS: true
    })

    const link = document.createElement('a')
    link.href = canvas.toDataURL('image/png')
    link.download = `DBTI_${props.resultData.code}.png`
    link.click()
  } catch (error) {
    console.error('카드 이미지 저장 실패:', error)
    alert('이미지 저장에 실패했어요. 다시 시도해주세요.')
  } finally {
    isSaving.value = false
  }
}
</script>