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
      💬 {{ post.comment_count }}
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
</script>