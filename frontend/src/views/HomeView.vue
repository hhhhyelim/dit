<template>
  <div class="home-page overflow-hidden">
    
    <HomeBanner />

    <section class="middle-purple-zone position-relative" style="background: linear-gradient(180deg, #FDFCFF 0%, #FAF8FF 50%, #F8F5FF 100%); padding-top: 14rem; padding-bottom: 6rem; margin: 0;">

      <div class="position-absolute start-0 w-100" style="top: -1px; z-index: 1; line-height: 0;">
        <img :src="waveTopImg" class="w-100" style="height: 90px; object-fit: cover;" />
      </div>

      <div class="container position-relative p-4 p-md-5 bg-white rounded-5 shadow-sm border border-light" style="z-index: 2; padding-top: 5.5rem !important; padding-bottom: 5.5rem !important;">
        <HomeFeatures />
        <HomeStats />
      </div>

      <div class="container position-relative mb-5" style="z-index: 2; margin-top: 7rem;">
        <HomeTrends />
      </div>

    </section>

  </div>
</template>

<script setup>
import HomeBanner from '@/components/home/HomeBanner.vue'
import HomeFeatures from '@/components/home/HomeFeatures.vue'
import HomeStats from '@/components/home/HomeStats.vue'
import HomeTrends from '@/components/home/HomeTrends.vue'

import waveTopImg from '@/assets/images/home/wave-top.svg'
</script>
