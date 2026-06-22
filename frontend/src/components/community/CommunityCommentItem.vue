<template>
  <article class="comment-item">
    <div class="comment-avatar">
      {{ commentInitial }}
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

const props = defineProps({
  comment: {
    type: Object,
    required: true,
  },
})

defineEmits(['delete-comment'])

const authStore = useAuthStore()

const isAuthor = computed(() => {
  return authStore.user?.id === props.comment.user_id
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