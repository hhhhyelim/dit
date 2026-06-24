<template>
  <section class="project-reason-box">
    <div class="reason-icon">
      🎯
    </div>

    <div>
      <h2>{{ reasonTitle }}</h2>

      <p v-if="reasonText" class="reason-text">
        {{ reasonText }}
      </p>

      <p v-else>
        프로젝트를 추천받으면, Diti가 DBTI와 프로필을 바탕으로 왜 추천했는지 정리해드릴게요.
      </p>
    </div>
  </section>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  reasonText: {
    type: String,
    default: '',
  },
  projects: {
    type: Array,
    default: () => [],
  },
})

const reasonTitle = computed(() =>
  props.projects.length > 0 ? '이런 이유로 추천했어요' : '프로젝트를 추천 받아보세요!'
)
</script>
