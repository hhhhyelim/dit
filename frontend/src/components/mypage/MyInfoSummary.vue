<template>
  <section class="my-info-card">
    <div class="my-info-title">
      <div>
        <h3>
          <span>{{ nickname }}</span>님의 기본 정보
        </h3>
        <p>입력하신 정보를 바탕으로 맞춤 추천을 제공해요</p>
      </div>
    </div>

    <div class="info-grid">
      <div class="info-item">
        <span>전공</span>
        <strong>{{ profile.major || '-' }}</strong>
      </div>

      <div class="info-item">
        <span>희망 직무</span>
        <strong>{{ profile.desired_job || '-' }}</strong>
      </div>

      <div class="info-item">
        <span>사용 기술</span>

        <div class="info-skill-list" v-if="skillList.length">
          <span
            v-for="skill in skillList"
            :key="skill"
          >
            {{ skill }}
          </span>
        </div>

        <strong v-else>-</strong>
      </div>
    </div>

    <button
      type="button"
      class="small-edit-btn"
      @click="$emit('open-edit')"
    >
      정보 수정하기
    </button>
  </section>
</template>

<script setup>
import { computed } from 'vue'
import { useAuthStore } from '@/stores/auth'

defineEmits(['open-edit'])

const props = defineProps({
  profile: {
    type: Object,
    default: () => ({}),
  },
})

const authStore = useAuthStore()

const nickname = computed(() => {
  return authStore.mypage?.nickname || '사용자'
})

const skillList = computed(() => {
  if (!props.profile.skills) {
    return []
  }

  return props.profile.skills
    .split(',')
    .filter((skill) => skill)
})
</script>