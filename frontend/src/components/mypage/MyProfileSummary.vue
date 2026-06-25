<template>
  <section class="profile-summary-card">
    
    <div class="profile-main-info">
      <div class="profile-character">
        <img
          v-if="selectedProfileImage"
          :src="selectedProfileImage"
          alt="프로필 이미지"
        >
        <span v-else>{{ nicknameInitial }}</span>
      </div>

      <div class="profile-user">
        <div class="name-row">
          <h2>{{ mypage?.nickname || '닉네임' }}</h2>
          <button
            type="button"
            class="edit-icon-btn"
            @click="$emit('open-edit')"
          >
            <img
              :src="editIconImg"
              alt="프로필 수정"
            >
          </button>
        </div>

        <p class="profile-email">
          {{ mypage?.email || 'dit@example.com' }}
        </p>

        <p class="profile-bio">
          {{ mypage?.profile?.bio || '아직 한 줄 소개가 없어요.' }}
        </p>

        <div class="dbti-type-row">
          <span class="dbti-type-label">Dbti 유형</span>
          <span
            class="dbti-badge"
            :class="{ 'dbti-badge-active': latestDbti }"
          >
            {{ latestDbti ? latestDbti.code : '아직 결과 없음' }}
          </span>
        </div>
      </div>
    </div>

    <div class="profile-stats-group">
      <div class="profile-stat divider-right">
        <span>최근 검사일</span>
        <strong>{{ formattedTestDate }}</strong>
      </div>

      <div class="profile-stat">
        <span>관심 기술</span>
        <strong class="highlight-count">
          {{ skillCount }}<span class="unit">개</span>
        </strong>
      </div>
    </div>

  </section>
</template>

<script setup>
import { computed } from 'vue'

import profile1Img from '@/assets/images/profile/profile1.png'
import profile2Img from '@/assets/images/profile/profile2.png'
import profile3Img from '@/assets/images/profile/profile3.png'
import profile4Img from '@/assets/images/profile/profile4.png'
import editIconImg from '@/assets/images/profile/MyProfileEdit.png'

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
  latestDbti: {
    type: Object,
    default: null,
  },
})

const formattedTestDate = computed(() => {
  if (!props.latestDbti?.created_at) {
    return '-'
  }
  return props.latestDbti.created_at.slice(0, 10).replaceAll('-', '.')
})

const profileImages = {
  profile1: profile1Img,
  profile2: profile2Img,
  profile3: profile3Img,
  profile4: profile4Img,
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
