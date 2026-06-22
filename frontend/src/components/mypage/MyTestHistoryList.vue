<template>
  <section class="test-history-card">
    <ul
      v-if="history.results.length > 0"
      class="history-list"
    >
      <li
        v-for="(item, index) in history.results"
        :key="item.id"
        class="history-item"
      >
        <span class="history-date">{{ formatDate(item.created_at) }}</span>

        <span
          class="history-badge"
          :style="{ backgroundColor: badgeColor(item.code) }"
        >
          {{ item.code }}
        </span>

        <span class="history-desc">{{ item.short_description }}</span>

        <RouterLink
          :to="`/dbti/result/${item.id}`"
          class="history-action-btn"
          :class="index === 0 ? 'primary' : 'secondary'"
        >
          {{ index === 0 ? '결과 보기' : '다시 보기' }}
        </RouterLink>
      </li>
    </ul>

    <div
      v-else
      class="history-empty"
    >
      <p>아직 DBTI 검사 기록이 없어요.</p>
      <RouterLink
        to="/dbti"
        class="history-action-btn primary"
      >
        DBTI 검사 시작하기
      </RouterLink>
    </div>
  </section>
</template>

<script setup>
import { RouterLink } from 'vue-router'

defineProps({
  history: {
    type: Object,
    required: true,
  },
})

const BADGE_COLORS = {
  SFV: '#cfc3fc',
  SFL: '#f5e6a3',
  SDV: '#a3e6d4',
  SDL: '#b8d0f5',
  TFV: '#f5c2c2',
  TFL: '#c2d6f5',
  TDV: '#d6c2f5',
  TDL: '#c2f5d6',
}

const badgeColor = function (code) {
  return BADGE_COLORS[code] || '#e8e8ef'
}

const formatDate = function (createdAt) {
  return createdAt.slice(0, 10).replaceAll('-', '.')
}
</script>
