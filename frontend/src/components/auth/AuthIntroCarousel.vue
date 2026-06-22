<template>
  <section class="intro-card">
    <div class="character-area">
      <div class="character-circle">
        {{ currentSlide.emoji }}
      </div>
    </div>

    <div class="text-area">
      <h2>{{ currentSlide.title }}</h2>
      <p>{{ currentSlide.description }}</p>
    </div>

    <div class="dots">
    <button
        v-for="(slide, index) in slides"
        :key="slide.id"
        type="button"
        :class="{ active: currentIndex === index }"
        @click="goToSlide(index)"
    ></button>
    </div>
  </section>
</template>

<script setup>
import { computed, ref, onMounted, onUnmounted } from 'vue'

const props = defineProps({
  pageType: {
    type: String,
    default: 'login',
  },
})

const currentIndex = ref(0)
let timerId = null

const loginSlides = [
  {
    id: 1,
    emoji: '💻',
    title: 'Dit과 함께 떠나는 개발 여행',
    description: '나의 성향에 맞는 프로젝트와 함께 성장해보세요.',
  },
  {
    id: 2,
    emoji: '🧭',
    title: '나에게 맞는 프로젝트를 찾아보세요',
    description: 'DBTI로 개발 성향을 분석하고 어울리는 프로젝트를 추천받아요.',
  },
  {
    id: 3,
    emoji: '✨',
    title: '성장 기록을 한눈에',
    description: '저장한 프로젝트와 검사 기록을 마이페이지에서 확인해요.',
  },
]

const signupSlides = [
  {
    id: 1,
    emoji: '👋',
    title: '맞춤형 프로젝트 추천부터 성장 기록 관리까지',
    description: 'Dit이 개발 여정을 함께합니다.',
  },
  {
    id: 2,
    emoji: '🚀',
    title: '포트폴리오로 이어지는 성장',
    description: '추천받은 프로젝트를 저장하고 성장 기록으로 관리해보세요.',
  },
  {
    id: 3,
    emoji: '💡',
    title: '나만의 개발 성향 찾기',
    description: 'DBTI 검사로 나에게 맞는 개발 방식을 알아보세요.',
  },
]

const slides = computed(() => {
  return props.pageType === 'signup' ? signupSlides : loginSlides
})

const currentSlide = computed(() => {
  return slides.value[currentIndex.value]
})

const nextSlide = function () {
  currentIndex.value = (currentIndex.value + 1) % slides.value.length
}

const goToSlide = function (index) {
  currentIndex.value = index
  restartAutoSlide()
}

const startAutoSlide = function () {
  timerId = setInterval(() => {
    nextSlide()
  }, 3000)
}

const stopAutoSlide = function () {
  if (timerId) {
    clearInterval(timerId)
    timerId = null
  }
}

const restartAutoSlide = function () {
  stopAutoSlide()
  startAutoSlide()
}

onMounted(() => {
  startAutoSlide()
})

onUnmounted(() => {
  stopAutoSlide()
})
</script>