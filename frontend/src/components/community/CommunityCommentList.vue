<template>
  <section class="comment-card">
    <div class="comment-header">
      <h2>댓글 {{ post.comment_count }}</h2>
    </div>

    <div class="comment-list">
      <CommunityCommentItem
        v-for="comment in post.comments"
        :key="comment.id"
        :comment="comment"
        @delete-comment="$emit('delete-comment', comment.id)"
      />

      <div
        v-if="post.comments.length === 0"
        class="empty-comment"
      >
        아직 댓글이 없습니다.
      </div>
    </div>

    <form class="comment-form" @submit.prevent="submitComment">
      <input
        v-model.trim="content"
        type="text"
        placeholder="댓글을 입력해주세요."
      >

      <button type="submit">
        등록
      </button>
    </form>
  </section>
</template>

<script setup>
import { ref } from 'vue'
import { useAuthStore } from '@/stores/auth'
import CommunityCommentItem from '@/components/community/CommunityCommentItem.vue'

defineProps({
  post: {
    type: Object,
    required: true,
  },
})

const emit = defineEmits(['submit-comment', 'delete-comment'])

const authStore = useAuthStore()
const content = ref('')

const submitComment = function () {
  if (!authStore.isLogin) {
    alert('로그인이 필요합니다.')
    return
  }

  if (!content.value) {
    alert('댓글 내용을 입력해주세요.')
    return
  }

  emit('submit-comment', content.value)
  content.value = ''
}
</script>