<template>
  <main class="mypage-page">
    <section
      v-if="authStore.mypage"
      class="mypage-layout"
    >
      <MyPageSidebar />

      <section class="mypage-main">
        <section class="saved-projects-card">
          <div class="saved-projects-title">
            <h2>저장한 프로젝트</h2>
            <p>찜한 추천 프로젝트를 다시 확인해보세요</p>
          </div>

          <div
            v-if="savedProjects.length > 0"
            class="saved-project-list"
          >
            <article
              v-for="item in savedProjects"
              :key="item.id"
              class="saved-project-item"
            >
              <div class="saved-project-content">
                <span class="saved-project-category">
                  {{ item.project.category || '프로젝트' }}
                </span>

                <div class="saved-project-title-row">
                  <h3>{{ item.project.title }}</h3>

                  <div class="saved-project-actions">
                    <button
                      type="button"
                      class="saved-project-outline-btn"
                      @click="openProjectDetail(item.project)"
                    >
                      자세히 보기
                    </button>

                    <button
                      type="button"
                      class="saved-project-remove-btn"
                      @click="removeSavedProject(item.id)"
                    >
                      찜 취소
                    </button>
                  </div>
                </div>

                <div class="saved-project-body">
                  <div class="saved-project-description-box">
                    <p>{{ item.project.description || item.project.summary }}</p>
                  </div>

                  <div class="saved-project-meta-list">
                    <div class="saved-project-meta-row">
                      <span class="meta-label">난이도</span>
                      <span class="meta-value">{{ item.project.difficulty || '미정' }}</span>
                    </div>
                    <div class="saved-project-meta-row">
                      <span class="meta-label">예상 기간</span>
                      <span class="meta-value">{{ item.project.expected_period || '미정' }}</span>
                    </div>
                    <div class="saved-project-meta-row">
                      <span class="meta-label">사용 기술</span>
                      <span class="meta-value meta-skill-tags">
                        <span
                          v-for="skill in item.project.skills"
                          :key="skill"
                          class="meta-skill-tag"
                        >
                          {{ skill }}
                        </span>
                      </span>
                    </div>
                  </div>
                </div>
              </div>
            </article>
          </div>

          <div
            v-else
            class="saved-project-empty"
          >
            <p>아직 저장한 프로젝트가 없어요.</p>
            <RouterLink to="/projects">
              프로젝트 추천 받기
            </RouterLink>
          </div>
        </section>
      </section>
    </section>

    <section
      v-else
      class="mypage-loading"
    >
      로딩 중...
    </section>

    <ProjectDetailModal
      v-if="isDetailModalOpen && selectedProject"
      :project="selectedProject"
      @close="closeProjectDetail"
    />
  </main>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { RouterLink } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { deleteSavedProject, getSavedProjects } from '@/api/projects'

import MyPageSidebar from '@/components/mypage/MyPageSidebar.vue'
import ProjectDetailModal from '@/components/project/ProjectDetailModal.vue'

const authStore = useAuthStore()

const savedProjects = ref([])
const selectedProject = ref(null)
const isDetailModalOpen = ref(false)

const fetchSavedProjects = async () => {
  try {
    const res = await getSavedProjects()
    savedProjects.value = res.data
  } catch (error) {
    savedProjects.value = []
  }
}

const openProjectDetail = (project) => {
  selectedProject.value = {
    ...project,
    reason: project.portfolio_point,
    detail: project.detail || {},
  }
  isDetailModalOpen.value = true
}

const closeProjectDetail = () => {
  selectedProject.value = null
  isDetailModalOpen.value = false
}

const removeSavedProject = async (savedProjectId) => {
  try {
    await deleteSavedProject(savedProjectId)
    savedProjects.value = savedProjects.value.filter((item) => item.id !== savedProjectId)
  } catch (error) {
    console.error('Failed to remove saved project:', error)
  }
}

onMounted(() => {
  authStore.getMyPage()
  fetchSavedProjects()
})
</script>
