<template>
  <article class="comment-item">
    <div class="comment-avatar">
      <img
        v-if="commentProfileImage"
        :src="commentProfileImage"
        alt="댓글 작성자 프로필 이미지"
      >

      <span v-else>
        {{ commentInitial }}
      </span>
    </div>

    <div class="comment-body">
      <div class="comment-top">
        <div>
          <strong>{{ comment.user_nickname }}</strong>
          <span>{{ formattedDate }}</span>
        </div>

        <button
          v-if="isAuthor"
          type="button"
          @click="$emit('delete-comment')"
        >
          삭제
        </button>
      </div>

      <p>{{ comment.content }}</p>
    </div>
  </article>
</template>

<script setup>
import { computed } from 'vue'
import { useAuthStore } from '@/stores/auth'

import profile1Img from '@/assets/images/profile/profile1.png'
import profile2Img from '@/assets/images/profile/profile2.png'
import profile3Img from '@/assets/images/profile/profile3.png'
import profile4Img from '@/assets/images/profile/profile4.png'

const props = defineProps({
  comment: {
    type: Object,
    required: true,
  },
})

defineEmits(['delete-comment'])

const authStore = useAuthStore()

const profileImages = {
  profile1: profile1Img,
  profile2: profile2Img,
  profile3: profile3Img,
  profile4: profile4Img,
}

const isAuthor = computed(() => {
  return authStore.user?.id === props.comment.user_id
})

const commentProfileImage = computed(() => {
  return profileImages[props.comment.user_profile_image] || ''
})

const commentInitial = computed(() => {
  return props.comment.user_nickname?.slice(0, 1) || 'D'
})

const formattedDate = computed(() => {
  if (!props.comment.created_at) {
    return ''
  }

  const createdTime = new Date(props.comment.created_at)
  const now = new Date()

  const diffMs = now - createdTime
  const diffSeconds = Math.floor(diffMs / 1000)
  const diffMinutes = Math.floor(diffSeconds / 60)
  const diffHours = Math.floor(diffMinutes / 60)
  const diffDays = Math.floor(diffHours / 24)

  if (diffSeconds < 60) {
    return '방금 전'
  }

  if (diffMinutes < 60) {
    return `${diffMinutes}분 전`
  }

  if (diffHours < 24) {
    return `${diffHours}시간 전`
  }

  if (diffDays < 7) {
    return `${diffDays}일 전`
  }

  return props.comment.created_at.slice(0, 16).replace('T', ' ')
})
</script>
