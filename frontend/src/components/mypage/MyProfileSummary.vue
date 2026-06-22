<template>
  <section class="profile-summary-card">
    <div class="profile-character">
      <img
        v-if="selectedProfileImage"
        :src="selectedProfileImage"
        alt="프로필 이미지"
      >

      <span v-else>
        {{ nicknameInitial }}
      </span>
    </div>

    <div class="profile-user">
      <div class="name-row">
        <h2>{{ mypage?.nickname || '닉네임' }}</h2>

        <button
          type="button"
          class="edit-icon-btn"
          @click="$emit('open-edit')"
        >
          ✎
        </button>
      </div>

      <p class="profile-email">
        {{ mypage?.email || 'dit@example.com' }}
      </p>

      <p class="profile-bio">
        {{ mypage?.profile?.bio || '아직 한 줄 소개가 없어요.' }}
      </p>

      <span class="dbti-badge">
        아직 결과 없음
      </span>
    </div>

    <div class="profile-stat">
      <span>최근 검사일</span>
      <strong>-</strong>
    </div>

    <div class="profile-stat">
      <span>관심 기술</span>
      <strong>{{ skillCount }}개</strong>
    </div>
  </section>
</template>

<script setup>
import { computed } from 'vue'

import profile1Img from '@/assets/images/profile/profile1.png'
import profile2Img from '@/assets/images/profile/profile2.png'

defineEmits(['open-edit'])

const props = defineProps({
  mypage: {
    type: Object,
    default: null,
  },
  nicknameInitial: {
    type: String,
    default: 'D',
  },
})

const profileImages = {
  profile1: profile1Img,
  profile2: profile2Img,
}

const selectedProfileImage = computed(() => {
  const imageKey = props.mypage?.profile?.profile_image

  return profileImages[imageKey] || ''
})

const skillCount = computed(() => {
  if (!props.mypage?.profile?.skills) {
    return 0
  }

  return props.mypage.profile.skills
    .split(',')
    .filter((skill) => skill)
    .length
})
</script>