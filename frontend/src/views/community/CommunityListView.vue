<template>
  <main class="community-page">
    <section class="community-container">
      <CommunityHero
        title="커뮤니티"
        description="개발자들과 자유롭게 소통하고, 지식과 경험을 나눠보세요."
      />

      <CommunityCategoryTabs
        :categories="communityStore.categories"
        :selected-category="selectedCategory"
        @change-category="changeCategory"
      />

      <section class="community-board">
        <div class="board-header">
          <h2>최신글</h2>

          <button
            type="button"
            class="write-btn"
            @click="goCreate"
          >
            글쓰기
          </button>
        </div>

        <CommunityPostList
          :posts="communityStore.posts"
        />

        <button
          type="button"
          class="more-post-btn"
        >
          더보기
        </button>
      </section>
    </section>
  </main>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import { useCommunityStore } from '@/stores/community'
import { useAuthStore } from '@/stores/auth'

import CommunityHero from '@/components/community/CommunityHero.vue'
import CommunityCategoryTabs from '@/components/community/CommunityCategoryTabs.vue'
import CommunityPostList from '@/components/community/CommunityPostList.vue'

const router = useRouter()
const communityStore = useCommunityStore()
const authStore = useAuthStore()

const selectedCategory = ref('all')

onMounted(() => {
  communityStore.getCategories()
  communityStore.getPosts()
})

const changeCategory = function (categorySlug) {
  selectedCategory.value = categorySlug
  communityStore.getPosts(categorySlug)
}

const goCreate = function () {
  if (!authStore.isLogin) {
    alert('로그인이 필요합니다.')
    router.push({ name: 'login' })
    return
  }

  router.push({ name: 'community-create' })
}
</script>