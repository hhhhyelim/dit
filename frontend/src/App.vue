<template>
  <header class="header">
    <RouterLink to="/" class="logo">Dit</RouterLink>

    <nav class="nav-menu">
      <RouterLink to="/">홈</RouterLink>
      <RouterLink to="/login" v-if="!authStore.isLogin">로그인</RouterLink>
      <RouterLink to="/signup" v-if="!authStore.isLogin">회원가입</RouterLink>

      <template v-if="authStore.isLogin">
        <span class="nickname">
          {{ authStore.user?.nickname }}님
        </span>
        <button type="button" @click="authStore.logout">
          로그아웃
        </button>
      </template>
    </nav>
  </header>

  <RouterView />
</template>

<script setup>
import { onMounted } from 'vue'
import { RouterLink, RouterView } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const authStore = useAuthStore()

onMounted(() => {
  authStore.getUserInfo()
})
</script>