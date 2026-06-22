<template>
  <section class="auth-card signup-card">
    <div class="title-area">
      <h1>
        <span>Dit</span> 에 오신 걸 환영해요
      </h1>
      <p class="description">
        간단한 정보를 입력하고 Dit을 시작해보세요
      </p>
    </div>

    <form @submit.prevent="onSignup">
      <div class="form-group">
        <label for="email">이메일</label>
        <input
          id="email"
          v-model.trim="email"
          type="email"
          placeholder="이메일을 입력하세요"
        >
      </div>

      <div class="form-group">
        <label for="nickname">닉네임</label>
        <input
          id="nickname"
          v-model.trim="nickname"
          type="text"
          placeholder="닉네임을 입력하세요"
        >
      </div>

      <div class="form-group">
        <label for="password">비밀번호</label>
        <input
          id="password"
          v-model.trim="password"
          type="password"
          placeholder="비밀번호를 입력하세요"
        >
      </div>

      <div class="form-group">
        <label for="passwordConfirm">비밀번호 확인</label>
        <input
          id="passwordConfirm"
          v-model.trim="passwordConfirm"
          type="password"
          placeholder="비밀번호를 한 번 더 입력하세요"
        >
      </div>

      <label class="terms-check">
        <input
          v-model="agreeTerms"
          type="checkbox"
        >
        <span>이용약관 및 개인정보 처리방침에 동의합니다</span>
      </label>

      <button type="submit" class="submit-btn">
        회원가입
      </button>
    </form>

    <p class="link-text">
      계정이 이미 있으신가요?
      <RouterLink to="/login">로그인</RouterLink>
    </p>
  </section>
</template>

<script setup>
import { ref } from 'vue'
import { RouterLink } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const authStore = useAuthStore()

const email = ref('')
const nickname = ref('')
const password = ref('')
const passwordConfirm = ref('')
const agreeTerms = ref(false)

const onSignup = function () {
  if (
    !email.value ||
    !nickname.value ||
    !password.value ||
    !passwordConfirm.value
  ) {
    alert('모든 항목을 입력해주세요.')
    return
  }

  if (password.value !== passwordConfirm.value) {
    alert('비밀번호가 일치하지 않습니다.')
    return
  }

  if (!agreeTerms.value) {
    alert('이용약관 및 개인정보 처리방침에 동의해주세요.')
    return
  }

  authStore.signup({
    email: email.value,
    nickname: nickname.value,
    password: password.value,
    password_confirm: passwordConfirm.value,
  })
}
</script>