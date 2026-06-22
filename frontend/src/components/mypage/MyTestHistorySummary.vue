<template>
  <section class="test-history-card test-history-summary-card">
    <div class="test-history-title">
      <h3>검사 기록</h3>
      <p>지금까지 수행한 DBTI 검사의 기록을 확인하세요</p>
    </div>

    <div class="history-stat-grid">
      <div class="history-stat">
        <span>총 검사 횟수</span>
        <strong class="history-stat-count">{{ history.total_count }}회</strong>
        <p>지속적으로 자신을 탐색해보세요</p>
      </div>

      <div class="history-stat">
        <span>가장 최근 유형</span>
        <strong class="history-stat-code">{{ history.latest_type?.code || '-' }}</strong>
        <p>{{ history.latest_type?.name || '아직 검사 기록이 없어요' }}</p>
      </div>

      <div class="history-stat">
        <span>최근 검사일</span>
        <strong>{{ formattedDate }}</strong>
        <p>{{ relativeCaption }}</p>
      </div>
    </div>
  </section>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  history: {
    type: Object,
    required: true,
  },
})

const formattedDate = computed(() => {
  if (!props.history.latest_test_date) {
    return '-'
  }

  return props.history.latest_test_date.replaceAll('-', '.')
})

const relativeCaption = computed(() => {
  if (!props.history.latest_test_date) {
    return ''
  }

  const today = new Date().toISOString().slice(0, 10)

  return props.history.latest_test_date === today ? '방금' : ''
})
</script>
