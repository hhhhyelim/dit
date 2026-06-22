<template>
  <main class="mypage-page">
    <section
      v-if="authStore.mypage"
      class="mypage-layout"
    >
      <MyPageSidebar />

      <section class="mypage-main">
        <MyTestHistorySummary :history="history" />
        <MyTestHistoryList :history="history" />
      </section>
    </section>

    <section
      v-else
      class="mypage-loading"
    >
      마이페이지 정보를 불러오는 중입니다...
    </section>
  </main>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import axios from 'axios'
import { useAuthStore } from '@/stores/auth'

import MyPageSidebar from '@/components/mypage/MyPageSidebar.vue'
import MyTestHistorySummary from '@/components/mypage/MyTestHistorySummary.vue'
import MyTestHistoryList from '@/components/mypage/MyTestHistoryList.vue'

const API_URL = 'http://127.0.0.1:8000/api/v1/mypage/dbti-results/'

const authStore = useAuthStore()

const history = ref({
  total_count: 0,
  latest_type: null,
  latest_test_date: null,
  results: [],
})

const getTestHistory = function () {
  axios({
    method: 'get',
    url: API_URL,
    headers: {
      Authorization: `Token ${authStore.token}`,
    },
  })
    .then((res) => {
      history.value = res.data
    })
    .catch(() => {
      history.value = { total_count: 0, latest_type: null, latest_test_date: null, results: [] }
    })
}

onMounted(() => {
  authStore.getMyPage()
  getTestHistory()
})
</script>
