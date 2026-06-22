<template>
  <div class="bg-light-blue min-vh-100 font-inter py-4">
    <div class="container max-w-7xl">
      
      <DbtiBanner />


      <DbtiFeatures />


      <DbtiTypePreview />

    </div>
  </div>
</template>

<script setup>
// 분리 가공한 컴포넌트 3총사 임포트
import DbtiBanner from '@/components/dbti/DbtiBanner.vue'
import DbtiFeatures from '@/components/dbti/DbtiFeatures.vue'
import DbtiTypePreview from '@/components/dbti/DbtiTypePreview.vue'
</script>

<style scoped>
/* 디티 메인 전체 컨테이너 전용 배경조율 가이드 */
.bg-light-blue {
  background-color: #f7f9ff;
}
.max-w-7xl {
  max-width: 1280px;
}
</style>