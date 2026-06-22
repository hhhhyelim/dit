<template>
  <div class="app-layout">
    <TheNavbar />

    <main class="app-main">
      <RouterView />
    </main>

    <Footer />
  </div>
</template>

<script setup>
import { onMounted } from 'vue'
import { RouterView } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

import TheNavbar from '@/components/common/Navbar.vue'
import Footer from '@/components/common/Footer.vue'

const authStore = useAuthStore()

onMounted(() => {
  authStore.getUserInfo()

  if (authStore.isLogin) {
    authStore.getMyPage()
  }
})
</script>

<style>
.app-layout {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}

.app-main {
  flex: 1;
}

.fw-black {
  font-weight: 900 !important;
}
</style>