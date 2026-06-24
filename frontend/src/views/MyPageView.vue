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
          :latest-dbti="latestDbti"
          @open-edit="openEditModal"
        />

        <MyDbtiBanner
          :latest-dbti="latestDbti"
          :saved-projects="savedProjects"
          @open-project-detail="openProjectDetail"
        />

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

    <ProjectDetailModal
      v-if="isDetailModalOpen && selectedProject"
      :project="selectedProject"
      @close="closeProjectDetail"
    />
  </main>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'
import axios from 'axios'
import { useAuthStore } from '@/stores/auth'
import { getSavedProjects } from '@/api/projects'

import MyPageSidebar from '@/components/mypage/MyPageSidebar.vue'
import MyProfileSummary from '@/components/mypage/MyProfileSummary.vue'
import MyDbtiBanner from '@/components/mypage/MyDbtiBanner.vue'
import MyInfoSummary from '@/components/mypage/MyInfoSummary.vue'
import MyProfileEditModal from '@/components/mypage/MyProfileEditModal.vue'
import ProjectDetailModal from '@/components/project/ProjectDetailModal.vue'

const LATEST_DBTI_URL = 'http://127.0.0.1:8000/api/v1/dbti/results/latest/'
const LATEST_DBTI_STORAGE_KEY = 'mypage_latest_dbti'
const SAVED_PROJECTS_STORAGE_KEY = 'mypage_saved_projects_preview'

const authStore = useAuthStore()

const getAuthStorage = function () {
  if (localStorage.getItem('token')) {
    return localStorage
  }

  if (sessionStorage.getItem('token')) {
    return sessionStorage
  }

  return localStorage
}

const readStoredJson = function (key) {
  try {
    const value = getAuthStorage().getItem(key)
    return value ? JSON.parse(value) : null
  } catch (error) {
    localStorage.removeItem(key)
    sessionStorage.removeItem(key)
    return null
  }
}

const saveStoredJson = function (key, value) {
  getAuthStorage().setItem(key, JSON.stringify(value))
}

const isEditModalOpen = ref(false)
const isDetailModalOpen = ref(false)
const latestDbti = ref(readStoredJson(LATEST_DBTI_STORAGE_KEY))
const savedProjects = ref((readStoredJson(SAVED_PROJECTS_STORAGE_KEY) || []).slice(0, 3))
const selectedProject = ref(null)

const getLatestDbti = function () {
  axios({
    method: 'get',
    url: LATEST_DBTI_URL,
    headers: {
      Authorization: `Token ${authStore.token}`,
    },
    })
    .then((res) => {
      latestDbti.value = res.data
      saveStoredJson(LATEST_DBTI_STORAGE_KEY, res.data)
    })
    .catch(() => {
      latestDbti.value = null
      localStorage.removeItem(LATEST_DBTI_STORAGE_KEY)
      sessionStorage.removeItem(LATEST_DBTI_STORAGE_KEY)
    })
}

const fetchSavedProjects = async () => {
  try {
    const res = await getSavedProjects()
    const previewProjects = res.data.slice(0, 3)
    savedProjects.value = previewProjects
    saveStoredJson(SAVED_PROJECTS_STORAGE_KEY, previewProjects)
  } catch (error) {
    savedProjects.value = []
    localStorage.removeItem(SAVED_PROJECTS_STORAGE_KEY)
    sessionStorage.removeItem(SAVED_PROJECTS_STORAGE_KEY)
  }
}

onMounted(() => {
  authStore.getMyPage()
  getLatestDbti()
  fetchSavedProjects()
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

const openProjectDetail = function (project) {
  selectedProject.value = {
    ...project,
    reason: project.portfolio_point || project.reason,
    detail: project.detail || {},
  }
  isDetailModalOpen.value = true
}

const closeProjectDetail = function () {
  selectedProject.value = null
  isDetailModalOpen.value = false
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
