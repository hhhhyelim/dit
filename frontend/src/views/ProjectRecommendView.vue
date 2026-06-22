<template>
  <main class="project-page">
    <section
      v-if="authStore.mypage"
      class="project-container"
    >
      <div class="project-title-area">
        <h1>디티와 프로젝트 찾기</h1>
        <p>Dit이 나의 DBTI와 프로필을 분석해 딱 맞는 프로젝트 아이디어를 추천해드려요</p>
      </div>

      <ProjectSummaryBar :summary="userSummary" />

      <section class="project-chat-layout">
        <ProjectChatBox />

        <ProjectSideCard />
      </section>

      <section class="project-result-section">
        <div class="result-title-row">
          <div>
            <span class="result-badge">맞춤 프로젝트가 도착했어요!</span>
            <h2>추천 프로젝트</h2>
          </div>

          <button type="button" class="more-btn">
            더보기
          </button>
        </div>

        <div class="project-card-list">
          <ProjectCard
            v-for="project in recommendProjects"
            :key="project.id"
            :project="project"
          />
        </div>
      </section>

      <ProjectReasonBox />
    </section>

    <section
      v-else
      class="project-loading"
    >
      프로젝트 추천 정보를 불러오는 중입니다...
    </section>
  </main>
</template>

<script setup>
import { computed, onMounted } from 'vue'
import { useAuthStore } from '@/stores/auth'

import ProjectSummaryBar from '@/components/project/ProjectSummaryBar.vue'
import ProjectChatBox from '@/components/project/ProjectChatBox.vue'
import ProjectSideCard from '@/components/project/ProjectSideCard.vue'
import ProjectCard from '@/components/project/ProjectCard.vue'
import ProjectReasonBox from '@/components/project/ProjectReasonBox.vue'

const authStore = useAuthStore()

onMounted(() => {
  if (authStore.isLogin && !authStore.mypage) {
    authStore.getMyPage()
  }
})

const userSummary = computed(() => {
  const profile = authStore.mypage?.profile || {}

  const skillList = profile.skills
    ? profile.skills.split(',').filter((skill) => skill)
    : []

  return {
    dbti: 'SFA',
    job: profile.desired_job || '-',
    major: profile.major || '-',
    skill: `${skillList.length}개`,
    level: '보통',
  }
})

const recommendProjects = [
  {
    id: 1,
    dbti: 'SFA',
    title: '팀 일정 공유 서비스',
    description: '팀원들과 일정을 공유하고 프로젝트 일정을 관리하는 웹 서비스',
    field: '백엔드',
    level: '보통',
    period: '2주',
    skills: ['React', 'Spring', 'Docker'],
  },
  {
    id: 2,
    dbti: 'SFA',
    title: '실시간 채팅 서비스',
    description: '사용자 간 실시간 메시지를 주고받는 실시간 커뮤니케이션 서비스',
    field: '백엔드',
    level: '도전',
    period: '1개월',
    skills: ['Vue', 'FastAPI', 'WebSocket'],
  },
  {
    id: 3,
    dbti: 'AAIML',
    title: '뉴스 요약 서비스',
    description: '뉴스 데이터를 요약하고 키워드를 분석하는 AI 기반 서비스',
    field: 'AI/ML',
    level: '보통',
    period: '2주',
    skills: ['Python', 'FastAPI', 'OpenAI'],
  },
]
</script>