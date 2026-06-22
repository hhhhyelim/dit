<template>
  <aside class="mypage-sidebar">
    <div class="sidebar-title">
      <h1>마이페이지</h1>
      <p>나의 정보와 활동을 한눈에 확인하세요</p>
    </div>

    <nav class="sidebar-menu">
      <RouterLink to="/mypage" class="active">
        프로필
      </RouterLink>
      <RouterLink to="/mypage/saved">
        저장한 프로젝트
      </RouterLink>
      <RouterLink to="/mypage/tests">
        검사 기록
      </RouterLink>
      <RouterLink to="/mypage/settings">
        계정 설정
      </RouterLink>
    </nav>
  </aside>
</template>

<script setup>
import { RouterLink } from 'vue-router'
</script>