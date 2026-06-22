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
        title="글쓰기"
        description="자유롭게 질문하고, 경험을 나누며 함께 성장해요."
      />

      <CommunityPostForm
        :categories="communityStore.categories"
        submit-label="작성하기"
        @submit-post="submitPost"
        @cancel="goList"
      />
    </section>
  </main>
</template>

<script setup>
import { onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useCommunityStore } from '@/stores/community'

import CommunityHero from '@/components/community/CommunityHero.vue'
import CommunityPostForm from '@/components/community/CommunityPostForm.vue'

const router = useRouter()
const communityStore = useCommunityStore()

onMounted(() => {
  communityStore.getCategories()
})

const submitPost = function (postData) {
  communityStore.createPost(postData).then((createdPost) => {
    if (createdPost) {
      alert('게시글이 등록되었습니다.')
      router.push({
        name: 'community-detail',
        params: {
          postId: createdPost.id,
        },
      })
    } else {
      alert('게시글 등록에 실패했습니다.')
    }
  })
}

const goList = function () {
  router.push({ name: 'community' })
}
</script>