<template>
  <main class="project-page">
    <section v-if="authStore.mypage" class="project-container">
      <!-- HERO -->
      <section class="project-hero">
        <div class="project-hero-text">
          <span class="project-hero-badge">✨ AI 프로젝트 추천</span>
          <h1>디티와 <span class="project-hero-accent">프로젝트</span> 찾기</h1>
          <p>Diti가 DBTI와 프로필을 분석해서 나에게 딱 맞는 프로젝트를 추천해드려요</p>
        </div>
        <img :src="dittiIcon" alt="Diti" class="project-hero-character" />
      </section>

      <!-- SUMMARY -->
      <ProjectSummaryBar :summary="userSummary" />

      <!-- CHAT -->
      <section class="project-chat-layout">
        <RecommendationChatBox
          :messages="messages"
          :is-loading="isLoading"
          :quick-options="quickOptions"
          @send-message="submitMessage"
          @select-option="selectOption"
          @reset-session="resetSession"
        />

        <ProjectSideCard @send-example="submitMessage" />
      </section>

      <!-- RESULT -->
      <section class="project-result-section">
        <div class="result-title-row">
          <div>
            <span class="result-badge">{{ resultBadgeText }}</span>
            <h2>추천 프로젝트</h2>
          </div>
          <RouterLink
            to="/mypage/saved"
            class="saved-project-shortcut"
          >
            저장한 프로젝트 보기
          </RouterLink>
        </div>

        <div class="project-card-list">
          <ProjectCard
            v-for="project in recommendProjects"
            :key="project.id"
            :project="project"
            :is-saved="savedRecommendationIds.includes(project.id)"
            :is-saving="savingRecommendationIds.includes(project.id)"
            @open-detail="openProjectDetail"
            @save-project="saveProject"
          />
        </div>

        <div
          v-if="recommendProjects.length > 0"
          class="project-refresh-row"
        >
          <button
            type="button"
            class="refresh-recommend-btn"
            :disabled="isLoading"
            @click="requestMoreRecommendations"
          >
            다른 프로젝트 추천받기
          </button>
        </div>
      </section>

      <!-- REASON -->
      <ProjectReasonBox
        :reason-text="recommendationReason"
        :projects="recommendProjects"
      />
    </section>

    <section v-else class="project-loading">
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
import { computed, onMounted, ref, watch } from 'vue'
import { RouterLink } from 'vue-router'
import axios from 'axios'
import { useAuthStore } from '@/stores/auth'
import dittiIcon from '@/assets/images/common/diti_icon.png'

import ProjectSummaryBar from '@/components/project/ProjectSummaryBar.vue'
import ProjectSideCard from '@/components/project/ProjectSideCard.vue'
import ProjectCard from '@/components/project/ProjectCard.vue'
import ProjectReasonBox from '@/components/project/ProjectReasonBox.vue'
import RecommendationChatBox from '@/components/recommendations/RecommendationChatBox.vue'
import ProjectDetailModal from '@/components/project/ProjectDetailModal.vue'

import {
  createRecommendationSession,
  sendRecommendationMessage,
} from '@/api/recommendations'
import { saveRecommendedProject } from '@/api/projects'

const LATEST_DBTI_URL = 'http://127.0.0.1:8000/api/v1/dbti/results/latest/'
const RECOMMENDATION_STATE_KEY = 'dit_project_recommendation_state'

const authStore = useAuthStore()

/* ================= STATE ================= */
const sessionId = ref(null)
const isLoading = ref(false)
const messages = ref([])
const recommendProjects = ref([])
const quickOptions = ref([])
const latestDbti = ref(null)
const latestDbtiLoaded = ref(false)
const lastRecommendationContext = ref('')
const recommendationReason = ref('')
const selectedProject = ref(null)
const isDetailModalOpen = ref(false)
const savedRecommendationIds = ref([])
const savingRecommendationIds = ref([])
const savedDbtiResultId = ref(null)
const savedProfileSnapshot = ref('')

const restoreRecommendationState = () => {
  const savedState = sessionStorage.getItem(RECOMMENDATION_STATE_KEY)
  if (!savedState) return

  try {
    const parsed = JSON.parse(savedState)

    sessionId.value = parsed.sessionId || null
    messages.value = parsed.messages || []
    recommendProjects.value = parsed.recommendProjects || []
    quickOptions.value = parsed.quickOptions || []
    lastRecommendationContext.value = parsed.lastRecommendationContext || ''
    recommendationReason.value = parsed.recommendationReason || ''
    savedRecommendationIds.value = parsed.savedRecommendationIds || []
    savedDbtiResultId.value = parsed.dbtiResultId ?? null
    savedProfileSnapshot.value = parsed.profileSnapshot || ''
  } catch (error) {
    sessionStorage.removeItem(RECOMMENDATION_STATE_KEY)
  }
}

const saveRecommendationState = () => {
  sessionStorage.setItem(
    RECOMMENDATION_STATE_KEY,
    JSON.stringify({
      sessionId: sessionId.value,
      messages: messages.value,
      recommendProjects: recommendProjects.value,
      quickOptions: quickOptions.value,
      lastRecommendationContext: lastRecommendationContext.value,
      recommendationReason: recommendationReason.value,
      savedRecommendationIds: savedRecommendationIds.value,
      dbtiResultId: latestDbti.value?.id ?? null,
      profileSnapshot: savedProfileSnapshot.value,
    })
  )
}

restoreRecommendationState()

const profile = computed(() => authStore.mypage?.profile || {})

const skillList = computed(() =>
  profile.value.skills
    ? profile.value.skills.split(',').filter((skill) => skill.trim())
    : []
)

const dbtiCode = computed(() => latestDbti.value?.code || '')

/* ================= CHAT LOGIC ================= */
const addBotMessage = (msg) => {
  messages.value.push({
    id: Date.now() + Math.random(),
    sender: 'bot',
    message: msg,
  })
}

const addUserMessage = (msg) => {
  messages.value.push({
    id: Date.now() + Math.random(),
    sender: 'user',
    message: msg,
  })
}

/* ================= USER ================= */
const getLatestDbti = async () => {
  if (!authStore.token) {
    latestDbti.value = null
    latestDbtiLoaded.value = true
    return
  }

  try {
    const res = await axios.get(LATEST_DBTI_URL, {
      headers: {
        Authorization: `Token ${authStore.token}`,
      },
    })
    latestDbti.value = res.data
  } catch (error) {
    latestDbti.value = null
  } finally {
    latestDbtiLoaded.value = true
  }
}

const buildProfileSnapshot = () => JSON.stringify({
  desired_job: profile.value.desired_job || '',
  major: profile.value.major || '',
  skills: profile.value.skills || '',
})

const showWelcomeMessage = () => {
  const dbti = dbtiCode.value || '미입력'
  const nickname = authStore.mypage?.nickname || '사용자'

  savedProfileSnapshot.value = buildProfileSnapshot()

  addBotMessage(
    `${nickname}님에게 맞는 프로젝트를 찾아볼게요 😊\n\n` +
    `현재 프로필은 이렇게 확인했어요.\n` +
    `• DBTI: ${dbti}\n` +
    `• 희망 직무: ${profile.value.desired_job || '미입력'}\n` +
    `• 전공: ${profile.value.major || '미입력'}\n` +
    `• 보유 기술: ${skillList.value.length > 0 ? skillList.value.join(', ') : '미입력'}\n\n` +
    `아래 조건을 선택하거나, 만들고 싶은 아이디어를 바로 입력해주세요.`
  )

  quickOptions.value = [
    {
      group: '프로젝트 종류',
      options: [
        { label: '웹앱', value: '웹앱' },
        { label: '모바일앱', value: '모바일앱' },
        { label: 'AI 서비스', value: 'AI 서비스' },
        { label: '데이터 분석', value: '데이터 분석' },
        { label: '기타', value: '기타' },
      ],
    },
    {
      group: '예상 기간',
      options: [
        { label: '1주', value: '1주' },
        { label: '2주', value: '2주' },
        { label: '1개월', value: '1개월' },
        { label: '2개월 이상', value: '2개월 이상' },
      ],
    },
    {
      group: '목적',
      options: [
        { label: '포트폴리오용', value: '포트폴리오용' },
        { label: '실서비스용', value: '실서비스용' },
      ],
    },
    {
      group: '난이도',
      options: [
        { label: '쉬움', value: '쉬움' },
        { label: '보통', value: '보통' },
        { label: '어려움', value: '어려움' },
      ],
    },
  ]
}

const clearRecommendationState = () => {
  sessionId.value = null
  messages.value = []
  recommendProjects.value = []
  quickOptions.value = []
  lastRecommendationContext.value = ''
  recommendationReason.value = ''
  sessionStorage.removeItem(RECOMMENDATION_STATE_KEY)
}

const resetSession = () => {
  if (!window.confirm('대화를 새로 시작할까요? 지금까지의 채팅 내용이 사라져요.')) return

  clearRecommendationState()
  showWelcomeMessage()
}

onMounted(async () => {
  if (authStore.isLogin && !authStore.mypage) {
    authStore.getMyPage()
  }

  if (authStore.isLogin) {
    await getLatestDbti()
  }
})

watch(
  [() => authStore.mypage, latestDbtiLoaded],
  ([mypage, isLoaded]) => {
    if (!mypage || !isLoaded) return

    const currentDbtiId = latestDbti.value?.id ?? null
    const dbtiChanged = currentDbtiId !== savedDbtiResultId.value
    const profileChanged = savedProfileSnapshot.value !== '' &&
      buildProfileSnapshot() !== savedProfileSnapshot.value

    if ((dbtiChanged || profileChanged) && messages.value.length > 0) {
      clearRecommendationState()
    }

    savedDbtiResultId.value = currentDbtiId

    if (messages.value.length === 0) {
      showWelcomeMessage()
    }
  },
  { immediate: true }
)

watch(
  [
    sessionId,
    messages,
    recommendProjects,
    quickOptions,
    lastRecommendationContext,
    recommendationReason,
    savedRecommendationIds,
  ],
  saveRecommendationState,
  { deep: true }
)

const resultBadgeText = computed(() => {
  if (isLoading.value) {
    return '추천 프로젝트 찾는 중'
  }

  if (recommendProjects.value.length > 0) {
    return '추천 결과가 도착했어요!'
  }

  return '추천 결과가 없습니다.'
})

const userSummary = computed(() => {
  return {
    dbti: dbtiCode.value || 'DBTI',
    job: profile.value.desired_job || '-',
    major: profile.value.major || '-',
    skill: `${skillList.value.length}개`,
  }
})

const submitMessage = async (message) => {
  const text = message.trim()
  if (!text || isLoading.value) return

  lastRecommendationContext.value = text

  addUserMessage(text)
  quickOptions.value = []
  await sendToAI(text)
}

const selectOption = async (option) => {
  if (isLoading.value) return

  lastRecommendationContext.value = option.label

  addUserMessage(option.label)
  quickOptions.value = []
  await sendToAI(option.label)
}

const requestMoreRecommendations = async () => {
  if (isLoading.value) return

  const excludedTitles = recommendProjects.value
    .map((project) => project.title)
    .filter(Boolean)
    .join(', ')

  const message = excludedTitles
    ? `지금까지 추천한 프로젝트(${excludedTitles})와 겹치지 않게 다른 프로젝트를 3개 추천해줘.`
    : '다른 프로젝트를 3개 추천해줘.'

  lastRecommendationContext.value = '다른 프로젝트 추천'

  addUserMessage('다른 프로젝트 추천받기')
  quickOptions.value = []
  await sendToAI(message)
}

/* ================= API ================= */
const createSessionIfNeeded = async () => {
  if (sessionId.value) return

  const res = await createRecommendationSession({})
  sessionId.value = res.data.id
}

const buildMessageWithProfile = (text) => {
  const dbti = dbtiCode.value || '검사 결과 없음'

  return `[사용자 프로필]
DBTI: ${dbti}
희망 직무: ${profile.value.desired_job || '미입력'}
전공: ${profile.value.major || '미입력'}
보유 기술: ${skillList.value.join(', ') || '미입력'}

[사용자 메시지]
${text}`
}

const sendToAI = async (text) => {
  isLoading.value = true

  try {
    await createSessionIfNeeded()

    const messageWithProfile = buildMessageWithProfile(text)
    const res = await sendRecommendationMessage(sessionId.value, messageWithProfile)
    const data = res.data

    recommendationReason.value = data.message.recommendation_reason || ''

    messages.value.push({
      id: Date.now() + Math.random(),
      sender: 'bot',
      message: data.message.message,
    })

    if (data.message.quick_options && data.message.quick_options.length > 0) {
      quickOptions.value = data.message.quick_options.map((opt) =>
        typeof opt === 'string'
          ? { label: opt, value: opt }
          : opt
      )
    } else {
      quickOptions.value = []
    }

    if (data.projects && data.projects.length > 0) {
      recommendProjects.value = data.projects
    }
  } catch (error) {
    addBotMessage('죄송해요, 오류가 발생했어요. 다시 시도해주세요.')
  } finally {
    isLoading.value = false
  }
}
  const openProjectDetail = (project) => {
    selectedProject.value = project
    isDetailModalOpen.value = true
  }

  const closeProjectDetail = () => {
    selectedProject.value = null
    isDetailModalOpen.value = false
  }

const saveProjectLegacy = async (project) => {
  if (!project?.id) return
  if (savedRecommendationIds.value.includes(project.id)) return
  if (savingRecommendationIds.value.includes(project.id)) return

  savingRecommendationIds.value.push(project.id)

  try {
    await saveRecommendedProject(project.id)
    savedRecommendationIds.value.push(project.id)
    addBotMessage(`"${project.title}" 프로젝트를 마이페이지에 저장했어요.`)
  } catch (error) {
    addBotMessage('프로젝트 저장 중 오류가 발생했어요. 다시 시도해주세요.')
  } finally {
    savingRecommendationIds.value = savingRecommendationIds.value.filter(
      (id) => id !== project.id
    )
  }
}

const saveProjectWithMessages = async (project) => {
  if (!project?.id) return
  if (savingRecommendationIds.value.includes(project.id)) return

  savingRecommendationIds.value.push(project.id)

  try {
    const res = await saveRecommendedProject(project.id)

    if (res.data.saved) {
      if (!savedRecommendationIds.value.includes(project.id)) {
        savedRecommendationIds.value.push(project.id)
      }
      addBotMessage(`"${project.title}" 프로젝트를 마이페이지에 저장했어요.`)
    } else {
      savedRecommendationIds.value = savedRecommendationIds.value.filter(
        (id) => id !== project.id
      )
      addBotMessage(`"${project.title}" 프로젝트 찜을 취소했어요.`)
    }
  } catch (error) {
    addBotMessage('프로젝트 저장 상태를 변경하는 중 오류가 발생했어요. 다시 시도해주세요.')
  } finally {
    savingRecommendationIds.value = savingRecommendationIds.value.filter(
      (id) => id !== project.id
    )
  }
}

const saveProject = async (project) => {
  if (!project?.id) return
  if (savingRecommendationIds.value.includes(project.id)) return

  savingRecommendationIds.value.push(project.id)

  try {
    const res = await saveRecommendedProject(project.id)

    if (res.data.saved) {
      if (!savedRecommendationIds.value.includes(project.id)) {
        savedRecommendationIds.value.push(project.id)
      }
    } else {
      savedRecommendationIds.value = savedRecommendationIds.value.filter(
        (id) => id !== project.id
      )
    }
  } catch (error) {
    console.error('Failed to toggle saved project:', error)
  } finally {
    savingRecommendationIds.value = savingRecommendationIds.value.filter(
      (id) => id !== project.id
    )
  }
}
</script>
