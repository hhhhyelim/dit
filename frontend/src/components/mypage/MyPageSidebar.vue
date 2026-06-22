<template>
  <aside class="mypage-sidebar">
    <div class="sidebar-title">
      <h1>마이페이지</h1>
      <p>나의 정보와 활동을 한눈에 확인하세요</p>
    </div>

    <nav class="sidebar-menu">
      <RouterLink
        to="/mypage"
        :class="{ active: route.path === '/mypage' }"
      >
        프로필
      </RouterLink>
      <RouterLink
        to="/mypage/saved"
        :class="{ active: route.path === '/mypage/saved' }"
      >
        저장한 프로젝트
      </RouterLink>
      <RouterLink
        to="/mypage/tests"
        :class="{ active: route.path === '/mypage/tests' }"
      >
        검사 기록
      </RouterLink>
      <RouterLink
        to="/mypage/settings"
        :class="{ active: route.path === '/mypage/settings' }"
      >
        계정 설정
      </RouterLink>
    </nav>
  </aside>
</template>

<script setup>
import { RouterLink, useRoute } from 'vue-router'

const route = useRoute()
</script>