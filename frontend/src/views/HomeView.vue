<template>
  <div class="home-page overflow-hidden pb-5 bg-white">
    
    <HomeBanner />

    <section class="middle-purple-zone position-relative" style="background-color: #F0EAFF; padding-top: 6rem; padding-bottom: 7rem; margin: 0;">
      
      <div class="position-absolute start-0 w-100" style="top: -1px; z-index: 1; line-height: 0;">
        <img :src="waveTopImg" class="w-100" style="height: 90px; object-fit: cover;" />
      </div>

      <div class="container position-relative p-4 p-md-5 bg-white rounded-5 shadow-sm border border-light" style="z-index: 2;">
        <HomeFeatures />
        <HomeStats />
      </div>

      <div class="position-absolute start-0 w-100" style="bottom: -1px; z-index: 1; line-height: 0;">
        <img :src="waveBottomImg" class="w-100" style="height: 90px; object-fit: cover;" />
      </div>

    </section>

    <section class="container my-5">
      <HomeTrends />
    </section>

  </div>
</template>

<script setup>
import HomeBanner from '@/components/home/HomeBanner.vue'
import HomeFeatures from '@/components/home/HomeFeatures.vue'
import HomeStats from '@/components/home/HomeStats.vue'
import HomeTrends from '@/components/home/HomeTrends.vue'

import waveTopImg from '@/assets/images/home/wave-top.svg'
import waveBottomImg from '@/assets/images/home/wave-bottom.svg'
</script>

<style scoped>
.home-page {
  font-family: 'Inter';
}
.rounded-5 {
  border-radius: 2rem !important;
}
.border-light {
  border-color: #f3efff !important;
}
</style>