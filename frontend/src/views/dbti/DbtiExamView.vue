<template>
  <div class="bg-light-blue min-vh-100 d-flex flex-column justify-content-center font-inter py-5">
    <div class="container max-w-5xl">
      
      <div v-if="isLoading" class="text-center py-5">
        <div class="spinner-border text-indigo" role="status">
          <span class="visually-hidden">Loading...</span>
        </div>
        <p class="text-secondary mt-3 font-medium">질문지를 불러오고 있어요...</p>
      </div>

      <div v-else-if="questions.length > 0">
        <DbtiProgressBar :current="currentIndex" :total="questions.length" />
        <DbtiExamCard 
          :question="currentQuestion" 
          :currentIndex="currentIndex" 
          @select="handleSelectAnswer"
          @back="handleGoBack"
        />
      </div>

    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import { useRouter } from 'vue-router'
import axios from 'axios'

import DbtiProgressBar from '@/components/dbti/DbtiProgressBar.vue'
import DbtiExamCard from '@/components/dbti/DbtiExamCard.vue'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()
const questions = ref([])
const currentIndex = ref(0)
const answers = ref([])
const isLoading = ref(true)

const currentQuestion = computed(() => {
  return questions.value[currentIndex.value] || {}
})

// 🎯 새로고침/창 닫기 시 진행 중인 검사가 초기화될 수 있음을 브라우저 기본 확인창으로 안내
const handleBeforeUnload = (event) => {
  event.preventDefault()
  event.returnValue = ''
}

onMounted(() => {
  window.addEventListener('beforeunload', handleBeforeUnload)
})

onUnmounted(() => {
  window.removeEventListener('beforeunload', handleBeforeUnload)
})

onMounted(async () => {
  try {
    const response = await axios.get('http://localhost:8000/api/v1/dbti/questions/')
    questions.value = response.data
  } catch (error) {
    print("질문 로드 실패:", error)
  } finally {
    isLoading.value = false
  }
})

const handleSelectAnswer = async (optionId) => {
  // 백엔드 명세가 원하는 형태로 배열 인덱스마다 객체를 차곡차곡 쌓아줍니다.
  answers.value[currentIndex.value] = {
    question_id: currentQuestion.value.id,
    option_id: optionId  // 🎯 오타 방지를 위해 언더바 스네이크 케이스로 명확히 바인딩!
  }

  if (currentIndex.value < questions.value.length - 1) {
    currentIndex.value++
  } else {
    isLoading.value = true
    try {
      // 🎯 백엔드가 요구하는 오피셜 JSON 규격(question_id, option_id)과 100% 동기화 전송
      const response = await axios.post(
        'http://localhost:8000/api/v1/dbti/results/',
        { answers: answers.value },
        authStore.token
          ? { headers: { Authorization: `Token ${authStore.token}` } }
          : {}
      )
      
      // 정상적으로 201 응답이 오면 반환된 result_id를 물고 결과 화면으로 대시!
      router.push({ name: 'dbti-result', params: { id: response.data.result_id } })
    } catch (error) {
      console.error('결과 생성 API 통신 실패:', error)
    } finally {
      isLoading.value = false
    }
  }
}
const handleGoBack = () => {
  if (currentIndex.value > 0) {
    currentIndex.value--
  }
}
</script>