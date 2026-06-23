<template>
  <aside class="project-side-card">
    <div class="side-character">
      <img :src="dittiIcon" alt="Diti" />
    </div>

    <h3>이렇게 시작해보세요</h3>

    <span class="example-label">예시를 눌러서 바로 물어보기</span>
    <div class="example-prompt-list">
      <button
        v-for="prompt in examplePrompts"
        :key="prompt"
        type="button"
        class="example-prompt-chip"
        @click="emit('send-example', prompt)"
      >
        <span>{{ prompt }}</span>
        <span class="chip-arrow">→</span>
      </button>
    </div>

    <p class="side-footer-tip">💬 칩 외에 직접 입력해도 좋아요</p>
  </aside>
</template>

<script setup>
import dittiIcon from '@/assets/images/common/diti_icon.png'

const emit = defineEmits(['send-example'])

const PROMPT_POOL = [
  '금융 서비스 추천해줘',
  '헬스케어 앱 만들고 싶어',
  '1주 안에 끝낼 프로젝트',
  '교육 서비스 만들고 싶어',
  'AI 서비스 만들고 싶어',
  '프론트엔드 포트폴리오 추천해줘',
  '취미 기록 서비스 추천해줘',
  '실서비스용 프로젝트 추천해줘',
]

const shuffle = (list) => [...list].sort(() => Math.random() - 0.5)

const examplePrompts = [...shuffle(PROMPT_POOL).slice(0, 3), '알아서 추천해줘']
</script>