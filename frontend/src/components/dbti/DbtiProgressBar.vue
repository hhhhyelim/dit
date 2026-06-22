<template>
  <div class="w-100 max-w-xl mx-auto mb-4 px-2">
    <div class="progress" style="height: 8px; background-color: #eef1f8; border-radius: 4px;">
      <div 
        class="progress-bar bg-indigo" 
        role="progressbar" 
        :style="{ width: progressPercent + '%' }"
        :aria-valuenow="progressPercent" 
        aria-valuemin="0" 
        aria-valuemax="100"
      ></div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  current: {
    type: Number,
    required: true
  },
  total: {
    type: Number,
    required: true
  }
})

// 진행률 퍼센트 자동 계산식
const progressPercent = computed(() => {
  if (props.total === 0) return 0
  return Math.round((props.current / props.total) * 100)
})
</script>

<style scoped>
.bg-indigo {
  background-color: #5c4eff !important;
  transition: width 0.3s ease-in-out;
}
.max-w-xl {
  max-width: 860px;
}
</style>