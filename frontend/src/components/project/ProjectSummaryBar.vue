<template>
  <section class="project-summary-bar">
    <div
      v-for="item in items"
      :key="item.label"
      class="summary-item"
    >
      <span>{{ item.label }}</span>
      <strong>{{ item.value }}</strong>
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
  { label: 'DBTI 유형', value: props.summary.dbti },
  { label: '희망 직무', value: props.summary.job },
  { label: '전공', value: props.summary.major },
  { label: '사용 기술', value: props.summary.skill },
])
</script>
