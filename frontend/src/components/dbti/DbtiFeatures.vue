<template>
  <div class="py-5">
    <h3 class="text-center fw-black text-dark mb-5">무엇을 알 수 있나요?</h3>
    
    <div class="row g-4 justify-content-center">
      <div class="col-12 col-md-4">
        <div class="card h-100 border-0 shadow-sm p-4 text-center rounded-4 custom-card">
          <div class="icon-wrapper mx-auto mb-3">
            <img :src="icon1" alt="개발 성향 분석 아이콘" class="img-fluid" />
          </div>
          <h5 class="fw-bold text-dark mb-2">개발 성향 분석</h5>
          <p class="text-secondary small mb-0">DBTI 검사를 통해 나의 개발 성향과 강점, 선호도를 분석해요.</p>
        </div>
      </div>

      <div class="col-12 col-md-4">
        <div class="card h-100 border-0 shadow-sm p-4 text-center rounded-4 custom-card">
          <div class="icon-wrapper mx-auto mb-3">
            <img :src="icon2" alt="잘 맞는 친구 아이콘" class="img-fluid" />
          </div>
          <h5 class="fw-bold text-dark mb-2">잘 맞는 친구</h5>
          <p class="text-secondary small mb-0">나의 성향에 맞는 프로젝트를 추천받고 성장해요.</p>
        </div>
      </div>

      <div class="col-12 col-md-4">
        <div class="card h-100 border-0 shadow-sm p-4 text-center rounded-4 custom-card">
          <div class="icon-wrapper mx-auto mb-3">
            <img :src="icon3" alt="맞춤 프로젝트 추천 아이콘" class="img-fluid" />
          </div>
          <h5 class="fw-bold text-dark mb-2">맞춤 프로젝트 추천</h5>
          <p class="text-secondary small mb-0">나의 성향에 맞는 프로젝트를 추천받고 성장해요.</p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
// 🎯 dbti 폴더 내부의 세 가지 피처 아이콘 자산을 안전하게 수입합니다.
import icon1 from '@/assets/images/dbti/FeatureIcon1.png'
import icon2 from '@/assets/images/dbti/FeatureIcon2.png'
import icon3 from '@/assets/images/dbti/FeatureIcon3.png'
</script>

<style scoped>
.custom-card {
  background-color: #ffffff;
  transition: transform 0.2s;
}
.custom-card:hover {
  transform: translateY(-5px);
}
/* 🎯 이미지가 래퍼 박스 밖으로 튀어나가지 않고 꽉 차게 피팅되도록 스타일을 조율합니다. */
.icon-wrapper {
  width: 56px;
  height: 56px;
  display: flex;
  align-items: center;
  justify-content: center;
}
.icon-wrapper img {
  width: 100%;
  height: 100%;
  object-fit: contain;
}
</style>