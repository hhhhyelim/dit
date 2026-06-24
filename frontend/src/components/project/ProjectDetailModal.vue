<template>
  <div class="project-detail-backdrop" @click.self="$emit('close')">
    <section class="project-detail-modal" role="dialog" aria-modal="true">
      <header class="project-detail-header">
        <div>
          <span class="project-detail-category">{{ project.category || '프로젝트' }}</span>
          <h2>{{ project.title }}</h2>
        </div>

        <button type="button" class="modal-close-btn" aria-label="닫기" @click="$emit('close')">
          ✕
        </button>
      </header>

      <div class="project-detail-body">
        <p class="project-detail-lead">
          {{ project.summary }}
        </p>

        <div class="project-detail-meta">
          <div>
            <span>🔥 난이도</span>
            <strong>{{ project.difficulty }}</strong>
          </div>

          <div>
            <span>⏱ 예상 기간</span>
            <strong>{{ project.expected_period }}</strong>
          </div>

          <div>
            <span>🏆 추천 순위</span>
            <strong>{{ project.rank || '-' }}</strong>
          </div>
        </div>

        <section
          v-if="detail.target_users || detail.problem"
          class="project-detail-section"
        >
          <h3>👤 누구를 위한 프로젝트인가요?</h3>
          <p v-if="detail.target_users">{{ detail.target_users }}</p>
          <p v-if="detail.problem">{{ detail.problem }}</p>
        </section>

        <section
          v-if="hasItems(detail.core_features)"
          class="project-detail-section"
        >
          <h3>✨ 핵심 기능</h3>
          <ul class="project-detail-list">
            <li
              v-for="feature in detail.core_features"
              :key="feature"
            >
              {{ feature }}
            </li>
          </ul>
        </section>

        <section
          v-if="hasItems(detail.user_flow)"
          class="project-detail-section"
        >
          <h3>🔄 사용자 흐름</h3>
          <ol class="project-detail-steps">
            <li
              v-for="step in detail.user_flow"
              :key="step"
            >
              {{ step }}
            </li>
          </ol>
        </section>

        <section
          v-if="detail.data_flow"
          class="project-detail-section"
        >
          <h3>📊 데이터 흐름</h3>
          <p>{{ detail.data_flow }}</p>
        </section>

        <section class="project-detail-section project-detail-highlight">
          <h3>💡 구현 포인트</h3>
          <p>{{ project.reason || project.portfolio_point || '추천 이유를 불러오지 못했어요.' }}</p>
        </section>

        <section
          v-if="hasItems(detail.portfolio_points)"
          class="project-detail-section"
        >
          <h3>💼 포트폴리오에서 어필할 점</h3>
          <ul class="project-detail-list">
            <li
              v-for="point in detail.portfolio_points"
              :key="point"
            >
              {{ point }}
            </li>
          </ul>
        </section>

        <section
          v-if="hasItems(detail.extension_ideas)"
          class="project-detail-section"
        >
          <h3>🚀 확장 아이디어</h3>
          <ul class="project-detail-list">
            <li
              v-for="idea in detail.extension_ideas"
              :key="idea"
            >
              {{ idea }}
            </li>
          </ul>
        </section>

        <section class="project-detail-section">
          <h3>🛠 추천 기술 스택</h3>
          <div class="project-detail-skills">
            <span
              v-for="skill in project.skills"
              :key="skill"
              :style="{ background: getSkillColor(skill).bg, color: getSkillColor(skill).color }"
            >
              {{ skill }}
            </span>
          </div>
        </section>
      </div>
    </section>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { getSkillColor } from '@/utils/skillColors'

const props = defineProps({
  project: {
    type: Object,
    required: true,
  },
})

defineEmits(['close'])

const detail = computed(() => props.project.detail || {})

const hasItems = (items) => Array.isArray(items) && items.length > 0
</script>
