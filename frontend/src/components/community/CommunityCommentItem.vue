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

  return props.comment.created_at.slice(0, 16).replace('T', ' ')
})
</script>