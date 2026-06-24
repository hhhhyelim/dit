<template>
  <main class="community-page">
    <section class="community-container">
      <CommunityHero
        title="커뮤니티"
        description="개발자들과 자유롭게 소통하고, 지식과 경험을 나눠보세요."
      />

      <div class="community-layout">
        <aside class="community-sidebar">
          <div class="community-search">
            <img :src="searchIcon" alt="" class="search-icon" />
            <input
              v-model="searchQuery"
              type="text"
              placeholder="제목, 내용, 작성자를 검색해보세요."
              @input="handleSearchInput"
            />
          </div>

          <CommunityCategoryTabs
            :categories="communityStore.categories"
            :selected-category="selectedCategory"
            @change-category="changeCategory"
          />
        </aside>

        <section class="community-board">
          <div class="board-header">
            <div class="board-header-info">
              <h2>최신글</h2>
              <span class="board-count">
                <template v-if="searchQuery">검색 결과 {{ communityStore.postCount }}개</template>
                <template v-else>전체 {{ communityStore.postCount }}개</template>
              </span>
            </div>

            <button
              type="button"
              class="write-btn"
              @click="goCreate"
            >
              <img :src="writeIcon" alt="" class="write-btn-icon" />
              글쓰기
            </button>
          </div>

          <div
            v-if="communityStore.postsError"
            class="empty-post"
          >
            게시글을 불러오지 못했어요.
            <button
              type="button"
              class="more-post-btn"
              @click="retryGetPosts"
            >
              재시도
            </button>
          </div>

          <div
            v-else-if="searchQuery && communityStore.posts.length === 0"
            class="empty-post"
          >
            <img :src="noSearchIcon" alt="" class="empty-post-icon" />
            '{{ searchQuery }}'에 대한 검색 결과가 없어요.
          </div>

          <CommunityPostList
            v-else
            :posts="communityStore.posts"
          />

          <button
            v-if="!communityStore.postsError && communityStore.hasNext"
            type="button"
            class="more-post-btn"
            @click="loadMorePosts"
          >
            더보기
          </button>

          <p
            v-else-if="!communityStore.postsError && communityStore.posts.length > 0"
            class="post-end-message"
          >
            모든 게시글을 불러왔어요.
          </p>
        </section>
      </div>
    </section>
  </main>
</template>

<script setup>
import { onMounted, onUnmounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import { useCommunityStore } from '@/stores/community'
import { useAuthStore } from '@/stores/auth'

import CommunityHero from '@/components/community/CommunityHero.vue'
import CommunityCategoryTabs from '@/components/community/CommunityCategoryTabs.vue'
import CommunityPostList from '@/components/community/CommunityPostList.vue'

import writeIcon from '@/assets/images/community/community1.png'
import searchIcon from '@/assets/images/community/search.png'
import noSearchIcon from '@/assets/images/community/noSearch.png'

const router = useRouter()
const communityStore = useCommunityStore()
const authStore = useAuthStore()

const selectedCategory = ref('all')
const searchQuery = ref('')

let searchDebounceTimer = null

onMounted(() => {
  communityStore.getCategories()
  communityStore.getPosts(selectedCategory.value, 1, false)
})

onUnmounted(() => {
  clearTimeout(searchDebounceTimer)
})

const changeCategory = function (categorySlug) {
  selectedCategory.value = categorySlug
  communityStore.getPosts(categorySlug, 1, false, searchQuery.value.trim())
}

const loadMorePosts = function () {
  communityStore.getMorePosts(selectedCategory.value, searchQuery.value.trim())
}

const retryGetPosts = function () {
  communityStore.getPosts(selectedCategory.value, 1, false, searchQuery.value.trim())
}

const handleSearchInput = function () {
  clearTimeout(searchDebounceTimer)

  searchDebounceTimer = setTimeout(() => {
    communityStore.getPosts(selectedCategory.value, 1, false, searchQuery.value.trim())
  }, 300)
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