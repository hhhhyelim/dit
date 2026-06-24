<template>
  <div class="font-inter">
    <div class="home-trend-heading">
      <h2 class="fw-bold text-dark text-center" style="font-size: 2.25rem; margin-bottom: 2rem;">
        요즘 기술 트렌드
      </h2>

      <div class="home-trend-tabs" role="tablist" aria-label="홈 트렌드 차트 선택">
        <button
          v-for="tab in trendTabs"
          :key="tab.key"
          type="button"
          :class="{ active: activeTab === tab.key }"
          :aria-selected="activeTab === tab.key"
          role="tab"
          @click="changeTab(tab.key)"
        >
          <span>{{ tab.icon }}</span>
          {{ tab.label }}
        </button>
      </div>
    </div>

    <div class="home-trend-card bg-white rounded-5 shadow-sm p-4 p-md-5 border border-light">
      <div class="row gx-5 gy-4 align-items-stretch m-0">
        <div class="col-12 p-0">
          <h3 class="h5 fw-bold text-dark mb-1">{{ currentTab.chartTitle }}</h3>
          <p class="text-muted mb-0" style="font-size: 0.8rem;">
            2025 Stack Overflow Developer Survey 기반 {{ currentTab.description }}
          </p>
        </div>

        <div class="col-lg-4 text-start p-0 pe-lg-4 d-flex flex-column">
          <div class="trend-list home-trend-list d-flex flex-column" style="font-size: 0.85rem;">
            <div
              v-for="item in displayData"
              :key="`${activeTab}-${item.id}`"
              class="d-flex justify-content-between align-items-center py-1 border-bottom border-light-purple"
            >
              <div class="d-flex align-items-center gap-2">
                <span
                  class="rounded-circle d-inline-block"
                  :style="{ width: '8px', height: '8px', backgroundColor: getColorByRank(item.rank) }"
                ></span>
                <span class="text-secondary fw-medium">{{ item.name }}</span>
              </div>
              <span class="text-muted fw-semibold">{{ item.usage_rate }}%</span>
            </div>
          </div>
        </div>

        <div class="col-lg-8 p-0 ps-lg-4 d-flex">
          <div class="home-trend-chart d-flex flex-column gap-3 pt-2 w-100">
            <div
              v-for="item in displayData"
              :key="`${activeTab}-bar-${item.id}`"
              class="row align-items-center g-2"
            >
              <div class="col-4 col-md-3 text-end pe-2">
                <span class="fw-bold text-secondary" style="font-size: 0.85rem;">
                  {{ item.name }}
                </span>
              </div>

              <div class="col-6 col-md-8">
                <div class="progress rounded-pill bg-light-purple" style="height: 14px;">
                  <div
                    class="progress-bar rounded-pill transition-width"
                    role="progressbar"
                    :style="{ width: (item.currentWidth || 0) + '%', backgroundColor: getColorByRank(item.rank) }"
                    :aria-valuenow="item.usage_rate"
                    aria-valuemin="0"
                    aria-valuemax="100"
                  ></div>
                </div>
              </div>

              <div class="col-2 col-md-1 text-start ps-2">
                <span class="text-muted fw-semibold" style="font-size: 0.8rem;">
                  {{ item.usage_rate }}%
                </span>
              </div>
            </div>

            <div class="row mt-2" style="font-size: 0.75rem; color: #adb5bd;">
              <div class="offset-4 offset-md-3 col-6 col-md-8 d-flex justify-content-between px-1">
                <span v-for="tick in currentTab.ticks" :key="tick">{{ tick }}</span>
              </div>
              <div class="text-center mt-2 w-100 fw-medium" style="color: #adb5bd;">
                사용률(%)
              </div>
            </div>
          </div>
        </div>
      </div>

      <div v-if="isLoading" class="home-trend-loading">
        <div class="spinner-border text-indigo mb-2" role="status"></div>
        <p class="mb-0">{{ currentTab.loadingText }}</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'
import axios from 'axios'

const trendTabs = [
  {
    key: 'tech',
    label: '기술 트렌드',
    icon: 'Code',
    endpoint: 'http://localhost:8000/api/v1/trends/tech-stacks/',
    chartTitle: '개발 언어 사용 현황 TOP 10',
    description: '개발자들이 가장 많이 사용하는 언어예요.',
    loadingText: '기술 트렌드 데이터를 불러오는 중입니다...',
    ticks: [0, 10, 20, 30, 40, 50, 60, 70],
  },
  {
    key: 'ai',
    label: 'AI 도구',
    icon: 'AI',
    endpoint: 'http://localhost:8000/api/v1/trends/ai-tools/',
    chartTitle: 'AI 도구 사용 현황 TOP 10',
    description: '개발자들이 가장 많이 쓰는 AI 도구예요.',
    loadingText: 'AI 도구 데이터를 불러오는 중입니다...',
    ticks: [0, 20, 40, 60, 80],
  },
  {
    key: 'framework',
    label: '웹 프레임워크',
    icon: 'FW',
    endpoint: 'http://localhost:8000/api/v1/trends/frameworks/',
    chartTitle: '웹 프레임워크 사용 현황 TOP 10',
    description: '개발자들이 가장 많이 사용하는 웹 프레임워크예요.',
    loadingText: '웹 프레임워크 데이터를 불러오는 중입니다...',
    ticks: [0, 10, 20, 30, 40, 50],
  },
  {
    key: 'database',
    label: '데이터베이스',
    icon: 'DB',
    endpoint: 'http://localhost:8000/api/v1/trends/databases/',
    chartTitle: '데이터베이스 사용 현황 TOP 10',
    description: '개발자들이 가장 많이 사용하는 데이터베이스예요.',
    loadingText: '데이터베이스 데이터를 불러오는 중입니다...',
    ticks: [0, 10, 20, 30, 40, 50, 60],
  },
]

const activeTab = ref('tech')
const trendCache = ref({})
const isLoading = ref(false)

const currentTab = computed(() => trendTabs.find(tab => tab.key === activeTab.value) || trendTabs[0])
const displayData = computed(() => trendCache.value[activeTab.value] || [])

const getColorByRank = (rank) => {
  const colors = {
    1: '#a78bfa',
    2: '#818cf8',
    3: '#60a5fa',
    4: '#2dd4bf',
    5: '#34d399',
    6: '#fbbf24',
    7: '#fb923c',
    8: '#f87171',
    9: '#f472b6',
    10: '#cbd5e1',
  }

  return colors[rank] || '#cbd5e1'
}

const animateCurrentBars = () => {
  trendCache.value[activeTab.value] = displayData.value.map(item => ({
    ...item,
    currentWidth: 0,
  }))

  setTimeout(() => {
    trendCache.value[activeTab.value] = displayData.value.map(item => ({
      ...item,
      currentWidth: item.usage_rate,
    }))
  }, 50)
}

const fetchTrendData = async (tabKey) => {
  const targetTab = trendTabs.find(tab => tab.key === tabKey) || trendTabs[0]

  if (trendCache.value[tabKey]) {
    animateCurrentBars()
    return
  }

  isLoading.value = true

  try {
    const response = await axios.get(targetTab.endpoint, {
      params: {
        year: 2025,
        limit: 10,
      },
    })

    trendCache.value[tabKey] = response.data.map(item => ({
      ...item,
      currentWidth: 0,
    }))

    if (activeTab.value === tabKey) {
      animateCurrentBars()
    }
  } catch (error) {
    console.error(`${targetTab.label} 데이터를 받아오는 데 실패했습니다:`, error)
    trendCache.value[tabKey] = []
  } finally {
    isLoading.value = false
  }
}

const changeTab = (tabKey) => {
  if (activeTab.value === tabKey) {
    return
  }

  activeTab.value = tabKey
  fetchTrendData(tabKey)
}

onMounted(() => {
  fetchTrendData(activeTab.value)
})
</script>
