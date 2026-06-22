<template>
  <main class="mypage-page">
    <section
      v-if="authStore.mypage"
      class="mypage-layout"
    >
      <MyPageSidebar />

      <section class="mypage-main">
        <MyProfileSummary
          :mypage="authStore.mypage"
          :nickname-initial="nicknameInitial"
          @open-edit="openEditModal"
        />

        <MyDbtiBanner />

        <MyInfoSummary
          :profile="profile"
          @open-edit="openEditModal"
        />
      </section>
    </section>

    <section
      v-else
      class="mypage-loading"
    >
      마이페이지 정보를 불러오는 중입니다...
    </section>

    <MyProfileEditModal
      v-if="isEditModalOpen && authStore.mypage"
      :mypage="authStore.mypage"
      @close="closeEditModal"
      @save="onSaveProfile"
    />
  </main>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'
import { useAuthStore } from '@/stores/auth'

import MyPageSidebar from '@/components/mypage/MyPageSidebar.vue'
import MyProfileSummary from '@/components/mypage/MyProfileSummary.vue'
import MyDbtiBanner from '@/components/mypage/MyDbtiBanner.vue'
import MyInfoSummary from '@/components/mypage/MyInfoSummary.vue'
import MyProfileEditModal from '@/components/mypage/MyProfileEditModal.vue'

const authStore = useAuthStore()

const isEditModalOpen = ref(false)

onMounted(() => {
  authStore.getMyPage()
})

const profile = computed(() => {
  return authStore.mypage?.profile || {}
})

const nicknameInitial = computed(() => {
  return authStore.mypage?.nickname?.slice(0, 1) || 'D'
})

const openEditModal = function () {
  isEditModalOpen.value = true
}

const closeEditModal = function () {
  isEditModalOpen.value = false
}

const onSaveProfile = function (updateData) {
  authStore.updateMyPage(updateData).then((isSuccess) => {
    if (isSuccess) {
      alert('프로필 정보가 수정되었습니다.')
      closeEditModal()
    } else {
      alert('프로필 정보 수정에 실패했습니다.')
    }
  })
}
</script>