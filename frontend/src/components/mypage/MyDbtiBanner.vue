<template>
  <section class="dbti-banner">
    <div class="dbti-character">
      {{ bannerIcon }}
    </div>

    <div
      class="dbti-content"
      :class="{ 'has-saved-projects': latestDbti && hasSavedProjects }"
    >
      <template v-if="latestDbti && hasSavedProjects">
        <div class="dbti-saved-copy">
          <h2>최근 저장한 프로젝트</h2>
          <p>
            {{ latestDbti.code }} 유형에 맞춰 저장해둔 프로젝트예요. 이어서 확인하거나 더 추천받아보세요.
          </p>

          <div class="dbti-actions">
            <RouterLink to="/mypage/saved" class="primary-btn">
              저장 프로젝트 보기
            </RouterLink>
            <RouterLink to="/projects" class="secondary-btn">
              더 추천받기
            </RouterLink>
          </div>
        </div>

        <div class="dbti-project-preview">
          <ul class="dbti-project-list">
            <li
              v-for="item in visibleSavedProjects"
              :key="item.id"
            >
              <button
                type="button"
                @click="$emit('open-project-detail', item.project)"
              >
                {{ item.project.title }}
              </button>
            </li>
          </ul>
        </div>
      </template>

      <template v-else-if="latestDbti">
        <h2>아직 프로젝트 추천을 받지 않았어요</h2>
        <p>
          나의 DBTI는 {{ latestDbti.code }}예요. {{ latestDbti.name }} 유형에 맞는 프로젝트를 추천받아보세요.
        </p>

        <div class="dbti-actions">
          <RouterLink to="/projects" class="primary-btn">
            프로젝트 추천받기
          </RouterLink>
          <RouterLink to="/dbti/exam" class="secondary-btn">
            다시 검사하기
          </RouterLink>
        </div>
      </template>

      <template v-else>
        <h2>아직 DBTI 검사를 진행하지 않았어요</h2>
        <p>
          DBTI 검사를 통해 나의 성향을 파악하고, 프로젝트를 추천받아 보세요!
        </p>

        <div class="dbti-actions">
          <RouterLink to="/dbti/exam" class="primary-btn">
            DBTI 검사 시작하기
          </RouterLink>
        </div>
      </template>
    </div>
  </section>
</template>

<script setup>
import { computed } from 'vue'
import { RouterLink } from 'vue-router'

const props = defineProps({
  latestDbti: {
    type: Object,
    default: null,
  },
  savedProjects: {
    type: Array,
    default: () => [],
  },
})

defineEmits(['open-project-detail'])

const hasSavedProjects = computed(() => props.savedProjects.length > 0)

const visibleSavedProjects = computed(() => props.savedProjects.slice(0, 3))

const bannerIcon = computed(() => {
  if (!props.latestDbti) return '👋'
  if (hasSavedProjects.value) return '🗂️'
  return '🎯'
})
</script>
