<template>
  <div class="post-list">
    <CommunityPostItem
      v-for="post in posts"
      :key="post.id"
      :post="post"
    />

    <div
      v-if="posts.length === 0"
      class="empty-post"
    >
      아직 게시글이 없습니다.
    </div>
  </div>
</template>

<script setup>
import CommunityPostItem from '@/components/community/CommunityPostItem.vue'

defineProps({
  posts: {
    type: Array,
    default: () => [],
  },
})
</script>