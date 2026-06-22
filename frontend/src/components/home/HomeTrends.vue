<template>
  <div class="font-inter">
    <!-- 대제목 영역 -->
    <h2 class="fw-black text-dark mb-5 text-center" style="font-size: 2.25rem;">
      요즘 기술 트렌드
    </h2>

    <!-- 데이터 로딩 중 화면 -->
    <div v-if="loading" class="bg-white rounded-5 shadow-sm p-5 border border-light text-center text-muted">
      <div class="spinner-border text-indigo mb-2" role="status"></div>
      <p class="mb-0">트렌드 데이터를 불러오는 중입니다...</p>
    </div>

    <!-- 실제 차트 레이아웃 박스 -->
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
                <!-- 🎯 핵심 변경 포인트: :style 부분에 item.currentWidth 변수 바인딩 적용 -->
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
              <!-- 🎯 타이포 숫자도 가변값에 연동되게 하거나 최종 퍼센트로 유지 가능 (여기선 최종 수치 고정) -->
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
    
    // 🎯 1. 먼저 가져온 트렌드 데이터 리스트들의 초기 상태 폭(currentWidth)을 모두 0으로 심어줍니다.
    trendData.value = response.data.map(item => ({
      ...item,
      currentWidth: 0
    }))
    
    // 🎯 2. 로딩 창을 걷어내고 돔(DOM) 구조가 완전히 생성된 순간 브라우저가 렌더링하도록 대기합니다.
    loading.value = false
    
    // 🎯 3. 아주 찰나의 순간(50ms) 뒤에 원래 나와야 하는 수치(usage_rate)로 덮어씌워 0 -> 최종값 애니메이션을 발동시킵니다.
    setTimeout(() => {
      trendData.value = trendData.value.map(item => ({
        ...item,
        currentWidth: item.usage_rate
      }))
    }, 50)

  } catch (error) {
    console.error('트렌드 데이터를 받아오는 데 실패했습니다:', error)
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

/* 🎯 애니메이션 지속 속도 조율 (1.2초 동안 가속/감속 효과가 세련되게 먹히도록 cubic-bezier 조정) */
.transition-width { 
  transition: width 1.2s cubic-bezier(0.25, 1, 0.5, 1) !important; 
}
</style>