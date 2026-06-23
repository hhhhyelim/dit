<template>
  <section class="project-summary-bar">
    <div
      v-for="item in items"
      :key="item.label"
      class="summary-item"
    >
      <div
        class="summary-icon"
        :style="{ background: item.bg, color: item.color }"
      >
        {{ item.icon }}
      </div>
      <div class="summary-text">
        <span>{{ item.label }}</span>
        <strong>{{ item.value }}</strong>
      </div>
    </div>
  </section>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  summary: {
    type: Object,
    required: true,
  },
})

const items = computed(() => [
  { icon: '🧬', label: 'DBTI 유형', value: props.summary.dbti, bg: '#f3eeff', color: '#7b56d9' },
  { icon: '💼', label: '희망 직무', value: props.summary.job, bg: '#eaf2ff', color: '#3b6fd6' },
  { icon: '🎓', label: '전공', value: props.summary.major, bg: '#eafaf1', color: '#1f9d63' },
  { icon: '🛠', label: '사용 기술', value: props.summary.skill, bg: '#fff6e3', color: '#c9881b' },
])
</script>
