<template>
  <section class="dbti-banner">
    <div class="dbti-character">
      {{ latestDbti ? '🎉' : '👋' }}
    </div>

    <div class="dbti-content">
      <h2 v-if="latestDbti">
        나의 DBTI는 {{ latestDbti.code }}예요
      </h2>
      <h2 v-else>
        아직 DBTI 검사를 진행하지 않았어요
      </h2>

      <p v-if="latestDbti">
        {{ latestDbti.name }} 유형이에요. 다시 검사해서 성향 변화를 확인해보세요!
      </p>
      <p v-else>
        DBTI 검사를 통해 나의 성향을 파악하고,
        프로젝트를 추천받아 보세요!
      </p>

      <div class="dbti-actions">
        <RouterLink to="/dbti/exam" class="primary-btn">
          {{ latestDbti ? '다시 검사하기' : 'DBTI 검사 시작하기' }}
        </RouterLink>
        <RouterLink
          v-if="latestDbti"
          to="/projects"
          class="secondary-btn"
        >
          프로젝트 추천받기
        </RouterLink>
      </div>
    </div>
  </section>
</template>

<script setup>
import { RouterLink } from 'vue-router'

defineProps({
  latestDbti: {
    type: Object,
    default: null,
  },
})
</script>