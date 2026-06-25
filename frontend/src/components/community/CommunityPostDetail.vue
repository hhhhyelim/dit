<template>
  <article class="community-detail-card">
    <div class="detail-category">
      {{ post.category_name }}
    </div>

    <div class="detail-title-row">
      <h1>{{ post.title }}</h1>

      <div
        v-if="isAuthor"
        class="detail-more-wrap"
      >
        <button
          type="button"
          class="detail-more-btn"
          @click="toggleMenu"
        >
          ⋮
        </button>

        <div
          v-if="isMenuOpen"
          class="detail-dropdown"
        >
          <button
            type="button"
            @click="onEdit"
          >
            <span>✎</span>
            수정하기
          </button>

          <button
            type="button"
            class="danger"
            @click="onDelete"
          >
            <span>🗑</span>
            삭제하기
          </button>
        </div>
      </div>
    </div>

    <div class="detail-author">
      <div class="detail-avatar">
        <img
          v-if="authorProfileImage"
          :src="authorProfileImage"
          alt="작성자 프로필 이미지"
        >

        <span v-else>
          {{ authorInitial }}
        </span>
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
import { computed, ref } from 'vue'
import { useAuthStore } from '@/stores/auth'

import profile1Img from '@/assets/images/profile/profile1.png'
import profile2Img from '@/assets/images/profile/profile2.png'
import profile3Img from '@/assets/images/profile/profile3.png'
import profile4Img from '@/assets/images/profile/profile4.png'

const props = defineProps({
  post: {
    type: Object,
    required: true,
  },
})

const emit = defineEmits(['edit-post', 'delete-post'])

const authStore = useAuthStore()

const isMenuOpen = ref(false)

const profileImages = {
  profile1: profile1Img,
  profile2: profile2Img,
  profile3: profile3Img,
  profile4: profile4Img,
}

const isAuthor = computed(() => {
  return authStore.user?.id === props.post.user_id
})

const authorProfileImage = computed(() => {
  return profileImages[props.post.user_profile_image] || ''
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

const toggleMenu = function () {
  isMenuOpen.value = !isMenuOpen.value
}

const onEdit = function () {
  isMenuOpen.value = false
  emit('edit-post')
}

const onDelete = function () {
  isMenuOpen.value = false
  emit('delete-post')
}
</script>
