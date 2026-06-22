<template>
  <section class="project-summary-bar">
    <div class="summary-item">
      <span>DBTI 유형</span>
      <strong>{{ summary.dbti }}</strong>
    </div>

    <div class="summary-item">
      <span>희망 직무</span>
      <strong>{{ summary.job }}</strong>
    </div>

    <div class="summary-item">
      <span>전공</span>
      <strong>{{ summary.major }}</strong>
    </div>

    <div class="summary-item">
      <span>사용 기술</span>
      <strong>{{ summary.skill }}</strong>
    </div>

    <div class="summary-item">
      <span>선호 난이도</span>
      <strong>{{ summary.level }}</strong>
    </div>
  </section>
</template>

<script setup>
defineProps({
  summary: {
    type: Object,
    required: true,
  },
})
</script>