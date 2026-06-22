<template>
  <div class="card border-0 shadow-sm p-4 p-md-5 rounded-5 bg-white main-exam-card mx-auto">
    
    <div class="text-center mb-2">
      <span class="text-secondary fw-bold fs-5">
        질문 {{ String(currentIndex + 1).padStart(2, '0') }}
      </span>
    </div>

    <div class="text-center mb-5">
      <h2 class="fw-black text-dark exam-title">
        {{ question.question_text }}
      </h2>
    </div>

    <div v-if="question.options && question.options.length >= 2" class="row row-cols-1 row-cols-md-2 g-4 mb-5 justify-content-center">
      
      <div class="col">
        <button 
          type="button" 
          class="btn w-100 h-100 p-4 p-lg-5 rounded-4 border bg-white text-center selection-card transform-hover"
          @click="emitAnswer(question.options[0].id)"
        >
          <h3 class="fw-black text-indigo mb-3 card-type-title">
            {{ question.options[0].option_text }}
          </h3>
          <p class="text-dark fw-medium mb-0 card-type-desc">
            {{ question.options[0].description }}
          </p>
        </button>
      </div>

      <div class="col">
        <button 
          type="button" 
          class="btn w-100 h-100 p-4 p-lg-5 rounded-4 border bg-white text-center selection-card transform-hover"
          @click="emitAnswer(question.options[1].id)"
        >
          <h3 class="fw-black text-indigo mb-3 card-type-title">
            {{ question.options[1].option_text }}
          </h3>
          <p class="text-dark fw-medium mb-0 card-type-desc">
            {{ question.options[1].description }}
          </p>
        </button>
      </div>

    </div>

    <div class="d-flex flex-column flex-sm-row justify-content-between align-items-center gap-3 border-top pt-4">
      <div>
        <button 
          v-if="currentIndex > 0"
          type="button" 
          class="btn d-flex align-items-center gap-2 text-secondary fw-semibold border-0 p-0 back-btn"
          @click="$emit('back')"
        >
          <span>←</span> 이전 질문 보기
        </button>
        <div v-else style="width: 1px; height: 1px;"></div>
      </div>
      <div class="text-muted small fw-medium">
        답변을 선택하면 자동으로 다음으로 이동합니다.
      </div>
    </div>

  </div>
</template>

<script setup>
const props = defineProps({
  question: {
    type: Object,
    required: true
  },
  currentIndex: {
    type: Number,
    required: true
  }
})

const emit = defineEmits(['select', 'back'])

// 🎯 명세서에 맞게 선택한 option_id를 부모에게 쏩니다.
const emitAnswer = (optionId) => {
  emit('select', optionId)
}
</script>

<style scoped>
.main-exam-card { max-width: 860px; border-radius: 2.5rem !important; }
.exam-title { font-size: 2rem; letter-spacing: -0.03em; }
.selection-card {
  border-color: #eef1f8 !important;
  box-shadow: 0 4px 12px rgba(92, 78, 255, 0.03) !important;
  border-radius: 1.5rem !important;
  transition: all 0.25s ease-in-out;
}
.selection-card:hover {
  border-color: #5c4eff !important;
  background-color: #fcfcff !important;
  box-shadow: 0 8px 24px rgba(92, 78, 255, 0.08) !important;
}
.card-type-title { color: #5c4eff !important; font-size: 1.6rem; }
.card-type-desc { font-size: 1.1rem; color: #4b5563 !important; }
.back-btn { transition: color 0.2s; }
.back-btn:hover { color: #5c4eff !important; }
.text-indigo { color: #5c4eff !important; }
</style>