<template>
  <main class="community-detail-page">
    <section class="community-detail-container">
      <button
        type="button"
        class="community-home-btn"
        @click="goList"
      >
        ← 커뮤니티 홈으로
      </button>

      <section
        v-if="communityStore.postDetail"
        class="detail-section"
      >
        <CommunityPostDetail
          :post="communityStore.postDetail"
          @edit-post="editPost"
          @delete-post="deletePost"
        />

        <CommunityCommentList
          :post="communityStore.postDetail"
          @submit-comment="submitComment"
          @delete-comment="deleteComment"
        />
      </section>

      <section
        v-else
        class="community-loading"
      >
        게시글을 불러오는 중입니다...
      </section>
    </section>
  </main>
</template>

<script setup>
import { onMounted, onBeforeUnmount } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useCommunityStore } from '@/stores/community'

import CommunityPostDetail from '@/components/community/CommunityPostDetail.vue'
import CommunityCommentList from '@/components/community/CommunityCommentList.vue'

const route = useRoute()
const router = useRouter()
const communityStore = useCommunityStore()

const postId = route.params.postId

onMounted(() => {
  communityStore.getPostDetail(postId)
})

onBeforeUnmount(() => {
  communityStore.resetPostDetail()
})

const goList = function () {
  router.push({ name: 'community' })
}

const editPost = function () {
  router.push({
    name: 'community-edit',
    params: {
      postId,
    },
  })
}

const deletePost = function () {
  const isConfirmed = confirm('게시글을 삭제하시겠습니까?')

  if (!isConfirmed) return

  communityStore.deletePost(postId).then((isSuccess) => {
    if (isSuccess) {
      alert('게시글이 삭제되었습니다.')
      router.push({ name: 'community' })
    } else {
      alert('게시글 삭제에 실패했습니다.')
    }
  })
}

const submitComment = function (content) {
  communityStore.createComment(postId, { content }).then((isSuccess) => {
    if (isSuccess) {
      communityStore.getPostDetail(postId)
    } else {
      alert('댓글 등록에 실패했습니다.')
    }
  })
}

const deleteComment = function (commentId) {
  const isConfirmed = confirm('댓글을 삭제하시겠습니까?')

  if (!isConfirmed) return

  communityStore.deleteComment(postId, commentId).then((isSuccess) => {
    if (isSuccess) {
      communityStore.getPostDetail(postId)
    } else {
      alert('댓글 삭제에 실패했습니다.')
    }
  })
}
</script>