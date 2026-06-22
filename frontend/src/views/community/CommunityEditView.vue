<template>
  <main class="community-page">
    <section class="community-container">
      <button
        type="button"
        class="community-home-btn"
        @click="goList"
      >
        ← 커뮤니티 홈으로
      </button>

      <CommunityHero
        title="게시글 수정"
        description="작성한 내용을 다시 다듬어보세요."
      />

      <section
        v-if="communityStore.postDetail"
      >
        <CommunityPostForm
          :categories="communityStore.categories"
          :initial-post="communityStore.postDetail"
          submit-label="수정하기"
          @submit-post="submitEdit"
          @cancel="goDetail"
        />
      </section>

      <section
        v-else
        class="community-loading"
      >
        게시글 정보를 불러오는 중입니다...
      </section>
    </section>
  </main>
</template>

<script setup>
import { onMounted, onBeforeUnmount } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useCommunityStore } from '@/stores/community'

import CommunityHero from '@/components/community/CommunityHero.vue'
import CommunityPostForm from '@/components/community/CommunityPostForm.vue'

const route = useRoute()
const router = useRouter()
const communityStore = useCommunityStore()

const postId = route.params.postId

onMounted(() => {
  communityStore.getCategories()
  communityStore.getPostDetail(postId)
})

onBeforeUnmount(() => {
  communityStore.resetPostDetail()
})

const submitEdit = function (postData) {
  communityStore.updatePost(postId, postData).then((isSuccess) => {
    if (isSuccess) {
      alert('게시글이 수정되었습니다.')

      router.push({
        name: 'community-detail',
        params: {
          postId,
        },
      })
    } else {
      alert('게시글 수정에 실패했습니다.')
    }
  })
}

const goDetail = function () {
  router.push({
    name: 'community-detail',
    params: {
      postId,
    },
  })
}

const goList = function () {
  router.push({ name: 'community' })
}
</script>