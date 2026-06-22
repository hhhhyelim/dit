<template>
  <div class="px-4 py-2">
    <!-- 
      [변경 핵심]
      d-flex와 align-items-center를 주어 로고 이미지와 "에서 할 수 있는 것" 텍스트가 
      수직 중앙 정렬로 완벽하게 한 줄에 배치되도록 구현했습니다.
    -->
    <h2 class="fw-black text-dark mb-5 text-start font-inter d-flex align-items-center gap-2" style="font-size: 2.25rem;">
      <img 
        :src="logoImg" 
        alt="Dit 로고" 
        style="height: 2.5rem; width: auto; object-fit: contain; margin-top: -0.2rem;" 
      />
      <span>에서 할 수 있는 것</span>
    </h2>
    
    <!-- 3개 기능 카드 배열 영역 -->
    <div class="row g-4 justify-content-center">
      <div class="col-md-4" v-for="(feature, idx) in features" :key="idx">
        <div class="card h-100 border-0 bg-light-purple-gradient rounded-4 p-4 text-center feature-card transition-all">
          <div class="icon-box bg-white rounded-4 shadow-sm mx-auto mb-4 d-flex align-items-center justify-content-center" style="width: 76px; height: 76px;">
            <span class="fs-2">{{ feature.icon }}</span>
          </div>
          <h3 class="h5 fw-bold text-dark font-inter mb-3">{{ feature.title }}</h3>
          <!-- [문구 보정] image_201f25.png 시안 속 한글 자구와 1:1 매핑 완료 -->
          <p class="text-secondary font-inter px-1 mb-0" style="font-size: 0.825rem; line-height: 1.6; word-break: keep-all; color: #6c757d !important;">
            {{ feature.desc }}
          </p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import logoImg from '@/assets/images/common/Logo.png'

// image_201f25.png 시안 데이터 기준 설명 문구 정밀 수정
const features = [
  { icon: '📋', title: '개발 성향 분석', desc: 'DBTI 검사를 통해 나의 개발 성향과 강점, 선호도를 분석해요.' },
  { icon: '💻', title: '맞춤 프로젝트 추천', desc: '나의 성향에 맞는 프로젝트를 추천받고 성장해요.' },
  { icon: '💡', title: '포트폴리오 아이디어', desc: '실력 향상은 물론, 포트폴리오로도 활용할 수 있어요.'}
]
</script>

<style scoped>
.bg-light-purple-gradient { background: linear-gradient(180deg, #faf9ff 0%, #f3efff 100%); }
.feature-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 10px 25px rgba(92, 78, 255, 0.06) !important;
}
.font-inter {
  font-family: 'Inter', sans-serif;
}
.fw-black {
  font-weight: 900 !important;
}
</style>