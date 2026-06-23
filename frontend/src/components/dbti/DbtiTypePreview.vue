<template>
  <div class="py-5">
    <div class="text-center mb-5">
      <h3 class="fw-black text-dark mb-2">DBTI 유형 미리보기</h3>
      <p class="text-secondary fw-medium" style="font-size: 0.95rem;">검사 전 8가지 개발 성향 유형을 미리 살펴보세요.</p>
    </div>

    <!-- 로딩 스피너 -->
    <div v-if="isLoading" class="text-center py-5">
      <div class="spinner-border text-indigo" role="status">
        <span class="visually-hidden">Loading...</span>
      </div>
    </div>

    <div v-else-if="dbtiTypes.length > 0">
      <!-- 8가지 유형 상단 탭 버튼 영역 -->
      <div class="row row-cols-2 row-cols-md-4 g-3 mb-5">
        <div v-for="typeItem in dbtiTypes" :key="typeItem.code" class="col">
          <button
            type="button"
            class="btn w-100 py-3 rounded-4 border fw-bold type-tab-btn"
            :class="selectedTypeCode === typeItem.code ? 'active-tab' : 'inactive-tab'"
            @click="selectedTypeCode = typeItem.code"
          >
            <div class="fs-5 mb-1">{{ typeItem.code }}</div>
            <div class="fw-medium" style="font-size: 0.85rem;">{{ typeItem.name }}</div>
          </button>
        </div>
      </div>

      <!-- 선택된 유형 상세 설명 카드 영역 (시안 규격 매핑) -->
      <div v-if="activeType" class="card border-0 shadow-sm p-4 p-md-5 rounded-4 bg-white">
        <div class="row align-items-center">
          <div class="col-12 col-md-4 text-center mb-4 mb-md-0">
            <img
              :src="resolveImageUrl(activeType.character_image) || defaultCharacterImg"
              alt="DBTI 유형 캐릭터"
              class="img-fluid mx-auto"
              style="max-width: 240px; height: auto; object-fit: contain;"
            />
          </div>
          
          <div class="col-12 col-md-8">
            <!-- 🎯 시안에 맞게 네임, 코드, 설명 키 매핑 재정립 -->
            <span class="text-indigo fw-bold small">{{ activeType.name }}</span>
            <h2 class="fw-black text-dark my-1">{{ activeType.code }}</h2>
            <p class="text-dark-emphasis fw-medium mb-4">{{ activeType.short_description }}</p>
            
            <hr class="my-4 text-light-gray" />

            <!-- 🔷 강점 리스트 -->
            <div v-if="activeType.strengths && activeType.strengths.length > 0" class="mb-4">
              <h6 class="fw-bold text-indigo mb-3 d-flex align-items-center gap-2">
                <img :src="dbti1Img" alt="" style="width: 22px; height: 22px; object-fit: contain;" /> 강점
              </h6>
              <ul class="list-unstyled d-flex flex-column gap-2 mb-0">
                <li v-for="(strength, idx) in activeType.strengths" :key="idx" class="text-dark fw-medium d-flex gap-2" style="font-size: 0.95rem; line-height: 1.6;">
                  <span class="text-indigo fw-bold">•</span> {{ strength }}
                </li>
              </ul>
            </div>

            <!-- 💡 추천 프로젝트 태그 (recommended_keywords) -->
            <div v-if="activeType.recommended_keywords && activeType.recommended_keywords.length > 0">
              <h6 class="fw-bold text-indigo mb-3 d-flex align-items-center gap-2">
                <img :src="dbti2Img" alt="" style="width: 22px; height: 22px; object-fit: contain;" /> 추천 프로젝트
              </h6>
              <div class="d-flex flex-wrap gap-2">
                <span
                  v-for="(project, idx) in activeType.recommended_keywords"
                  :key="idx"
                  class="badge badge-indigo-solid fw-bold rounded-pill px-3 py-2"
                  style="font-size: 0.85rem;"
                >
                  # {{ project }}
                </span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import axios from 'axios'

import defaultCharacterImg from '@/assets/images/dbti/DbtiTypeCharacter.png'
import dbti1Img from '@/assets/images/dbti/dbti1.png'
import dbti2Img from '@/assets/images/dbti/dbti2.png'

const API_BASE_URL = 'http://localhost:8000'

const resolveImageUrl = (path) => {
  if (!path) return null
  return path.startsWith('http') ? path : `${API_BASE_URL}${path}`
}

const dbtiTypes = ref([])
const selectedTypeCode = ref('SFV')
const isLoading = ref(true)

onMounted(async () => {
  try {
    const response = await axios.get('http://localhost:8000/api/v1/dbti/types/')
    dbtiTypes.value = response.data
    
    if (dbtiTypes.value.length > 0) {
      selectedTypeCode.value = dbtiTypes.value[0].code
    }
  } catch (error) {
    console.error('DBTI 유형 목록 로드 실패:', error)
  } finally {
    isLoading.value = false
  }
})

const activeType = computed(() => {
  return dbtiTypes.value.find(t => t.code === selectedTypeCode.value)
})
</script>