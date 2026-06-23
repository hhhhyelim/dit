<template>
  <article class="recommend-project-card" :class="{ 'is-saved': isSaved }">
    <div v-if="isSaved" class="saved-badge">♥ 찜한 프로젝트</div>

    <div class="card-top">
      <span>{{ project.category || '추천 프로젝트' }}</span>
    </div>

    <h3>{{ project.title }}</h3>

    <p>{{ project.summary }}</p>

    <div class="project-skill-list">
      <span
        v-for="skill in project.skills"
        :key="skill"
        :style="{ background: getSkillColor(skill).bg, color: getSkillColor(skill).color }"
      >
        {{ skill }}
      </span>
    </div>

    <div class="project-meta">
      <div>
        <span>난이도</span>
        <strong>{{ project.difficulty }}</strong>
      </div>
      <div>
        <span>예상 기간</span>
        <strong>{{ project.expected_period }}</strong>
      </div>
    </div>

    <div class="project-card-actions">
      <button
        type="button"
        class="outline-btn"
        @click="emit('open-detail', project)"
      >
        자세히 보기
      </button>

      <button
        type="button"
        class="apply-btn"
        :class="{ saved: isSaved }"
        :disabled="isSaving"
        @click="emit('save-project', project)"
      >
        {{ saveButtonText }}
      </button>
    </div>
  </article>
</template>

<script setup>
import { computed } from 'vue'
import { getSkillColor } from '@/utils/skillColors'

const props = defineProps({
  project: {
    type: Object,
    required: true,
  },
  isSaved: {
    type: Boolean,
    default: false,
  },
  isSaving: {
    type: Boolean,
    default: false,
  },
})

const emit = defineEmits(['open-detail', 'save-project'])

const saveButtonText = computed(() => {
  if (props.isSaving) return '저장 중'
  if (props.isSaved) return '✓ 찜 완료'
  return '찜하기'
})
</script>
