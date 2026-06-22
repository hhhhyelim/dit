<template>
  <aside class="mypage-sidebar">
    <div class="sidebar-title">
      <h1>마이페이지</h1>
      <p>나의 정보와 활동을 한눈에 확인하세요</p>
    </div>

    <nav class="sidebar-menu">
      <RouterLink
        :to="{ name: 'mypage' }"
        :class="{ active: route.name === 'mypage' }"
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
        :to="{ name: 'mypage-tests' }"
        :class="{ active: route.name === 'mypage-tests' }"
      >
        검사 기록
      </RouterLink>
      <a
        href="#"
        @click.prevent="onClickSettings"
      >
        계정 설정
      </a>
    </nav>
  </aside>
</template>

<script setup>
import { RouterLink, useRoute } from 'vue-router'

const route = useRoute()

const onClickSettings = function () {
  alert('계정 설정 기능은 개발 중입니다. 곧 만나요!')
}
</script>