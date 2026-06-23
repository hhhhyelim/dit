<template>
  <article
    class="post-item"
    @click="goDetail"
  >
    <div
      class="post-icon"
      :class="post.category_slug"
    >
      {{ getCategoryIcon(post.category_slug) }}
    </div>

    <div class="post-content">
      <h3>{{ post.title }}</h3>

      <div class="post-meta">
        <span
            class="post-category"
            :class="post.category_slug"
        >
          {{ post.category_name }}
        </span>

        <span class="post-author">
          👤 {{ post.user_nickname }}
        </span>
      </div>
    </div>

    <div class="post-comment">
      <span class="post-date">{{ formatRelativeTime(post.created_at) }}</span>
      <span class="post-comment-count">💬 {{ post.comment_count }}</span>
    </div>
  </article>
</template>

<script setup>
import { useRouter } from 'vue-router'

const props = defineProps({
  post: {
    type: Object,
    required: true,
  },
})

const router = useRouter()

const goDetail = function () {
  router.push({
    name: 'community-detail',
    params: {
      postId: props.post.id,
    },
  })
}

const getCategoryIcon = function (slug) {
  const icons = {
    free: '💬',
    question: '👥',
    project: '📣',
    info: '📄',
  }

  return icons[slug] || '💬'
}

const formatRelativeTime = function (dateString) {
  if (!dateString) return ''

  const diffSeconds = Math.floor((Date.now() - new Date(dateString).getTime()) / 1000)

  if (diffSeconds < 60) return '방금 전'
  if (diffSeconds < 3600) return `${Math.floor(diffSeconds / 60)}분 전`
  if (diffSeconds < 86400) return `${Math.floor(diffSeconds / 3600)}시간 전`
  if (diffSeconds < 2592000) return `${Math.floor(diffSeconds / 86400)}일 전`

  return new Date(dateString).toISOString().slice(0, 10)
}
</script>