<template>
  <div class="font-inter">
    <!-- 🎯 [체크 포인트] 대제목은 상단 박스들처럼 카드 밖으로 꺼내서 시원하게 배치합니다 -->
    <h2 class="fw-black text-dark mb-5 text-center" style="font-size: 2.25rem;">
      요즘 기술 트렌드
    </h2>

    <!-- 데이터 로딩 중 화면 -->
    <div v-if="loading" class="bg-white rounded-5 shadow-sm p-5 border border-light text-center text-muted">
      <div class="spinner-border text-indigo mb-2" role="status"></div>
      <p class="mb-0">트렌드 데이터를 불러오는 중입니다...</p>
    </div>

    <!-- 
      🎯 [핵심 변경 포인트] 
      글자를 제외한 실제 차트 콘텐츠 레이아웃(row) 부분만 
      상단 카드와 가로폭 및 패딩(p-4 p-md-5)이 똑같은 화이트 카드 박스로 감싸줍니다!
    -->
    <div 
      v-else 
      class="bg-white rounded-5 shadow-sm p-4 p-md-5 border border-light row g-5 align-items-start m-0"
    >
      
      <!-- 좌측: 리스트 요약 영역 (너비 4) -->
      <div class="col-lg-4 text-start p-0 pe-lg-4">
        <h3 class="h5 fw-bold text-dark mb-1">개발 언어 사용 현황 TOP 10</h3>
        <p class="text-muted mb-4" style="font-size: 0.8rem;">
          2025 Stack Overflow Developer Survey 기반<br />개발자들이 가장 많이 사용하는 언어예요.
        </p>

        <div class="trend-list d-flex flex-column gap-2" style="font-size: 0.85rem;">
          <div 
            v-for="item in trendData" 
            :key="item.id" 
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

      <!-- 우측: 수평 막대 그래프 영역 (너비 8) -->
      <div class="col-lg-8 p-0 ps-lg-4">
        <div class="d-flex flex-column gap-3 pt-2">
          <div 
            v-for="item in trendData" 
            :key="item.id" 
            class="row align-items-center g-2"
          >
            <div class="col-3 col-md-2 text-end pe-2">
              <span class="fw-bold text-secondary" style="font-size: 0.85rem;">
                {{ item.name }}
              </span>
            </div>
            
            <div class="col-7 col-md-9">
              <div class="progress rounded-pill bg-light-purple" style="height: 14px;">
                <div 
                  class="progress-bar rounded-pill transition-width" 
                  role="progressbar" 
                  :style="{ width: item.usage_rate + '%', backgroundColor: getColorByRank(item.rank) }"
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
          
          <!-- X축 수치 가이드 -->
          <div class="row mt-2" style="font-size: 0.75rem; color: #adb5bd;">
            <div class="offset-3 offset-md-2 col-7 col-md-9 d-flex justify-content-between px-1">
              <span>0</span><span>10</span><span>20</span><span>30</span><span>40</span><span>50</span><span>60</span><span>70</span>
            </div>
            <div class="text-center mt-2 w-100 fw-medium" style="color: #adb5bd;">
              사용률 (%)
            </div>
          </div>
        </div>
      </div>

    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const trendData = ref([])
const loading = ref(true)

const getColorByRank = (rank) => {
  const colors = {
    1: '#a78bfa', 2: '#818cf8', 3: '#60a5fa', 4: '#2dd4bf', 5: '#34d399',
    6: '#fbbf24', 7: '#fb923c', 8: '#f87171', 9: '#f472b6', 10: '#cbd5e1'
  }
  return colors[rank] || '#cbd5e1'
}

onMounted(async () => {
  try {
    const response = await axios.get('http://localhost:8000/api/v1/trends/tech-stacks/', {
      params: {
        year: 2025,
        limit: 10
      }
    })
    trendData.value = response.data
  } catch (error) {
    console.error('트렌드 데이터를 받아오는 데 실패했습니다:', error)
  } finally {
    loading.value = false
  }
})
</script>

<style scoped>
.fw-black { font-weight: 900 !important; }
.rounded-5 { border-radius: 2rem !important; }
.bg-indigo { background-color: #5c4eff !important; }
.bg-light-purple { background-color: #f3f0ff !important; }
.border-light-purple { border-color: #f1eeff !important; }
.transition-width { transition: width 1s cubic-bezier(0.4, 0, 0.2, 1); }
</style>