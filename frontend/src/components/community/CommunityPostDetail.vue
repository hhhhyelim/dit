<template>
  <article class="community-detail-card">
    <div class="detail-category">
      {{ post.category_name }}
    </div>

    <div class="detail-title-row">
      <h1>{{ post.title }}</h1>

      <div class="detail-menu">
        <button
          v-if="isAuthor"
          type="button"
          @click="$emit('edit-post')"
        >
          수정하기
        </button>

        <button
          v-if="isAuthor"
          type="button"
          class="danger"
          @click="$emit('delete-post')"
        >
          삭제하기
        </button>
      </div>
    </div>

    <div class="detail-author">
      <div class="detail-avatar">
        {{ authorInitial }}
      </div>

      <div>
        <strong>{{ post.user_nickname }}</strong>
        <p>{{ formattedDate }}</p>
      </div>
    </div>

    <div class="detail-content">
      {{ post.content }}
    </div>
  </article>
</template>

<script setup>
import { computed } from 'vue'
import { useAuthStore } from '@/stores/auth'

const props = defineProps({
  post: {
    type: Object,
    required: true,
  },
})

defineEmits(['edit-post', 'delete-post'])

const authStore = useAuthStore()

const isAuthor = computed(() => {
  return authStore.user?.id === props.post.user_id
})

const authorInitial = computed(() => {
  return props.post.user_nickname?.slice(0, 1) || 'D'
})

const formattedDate = computed(() => {
  if (!props.post.created_at) {
    return ''
  }

  return props.post.created_at.slice(0, 16).replace('T', ' ')
})
</script>