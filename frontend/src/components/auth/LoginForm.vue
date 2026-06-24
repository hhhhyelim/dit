<template>
  <section class="auth-card login-card">
    <div class="title-area">
      <h1>만나서 반가워요</h1>
      <p class="description">
        로그인 후 나에게 맞는 프로젝트를 찾아보세요
      </p>
    </div>

    <form @submit.prevent="onLogin">
      <div class="form-group">
        <label for="email">이메일</label>
        <input
            id="email"
            v-model.trim="email"
            type="email"
            placeholder="이메일을 입력하세요"
        >
        <p v-if="emailMessage" class="field-message error">
          {{ emailMessage }}
        </p>
      </div>

      <div class="form-group">
        <label for="password">비밀번호</label>
        <input
          id="password"
          v-model.trim="password"
          type="password"
          placeholder="비밀번호를 입력하세요"
        >
        <p v-if="passwordMessage" class="field-message error">
          {{ passwordMessage }}
        </p>
      </div>

      <div class="login-options">
        <label class="keep-login">
          <input
            v-model="keepLogin"
            type="checkbox"
          >
          <span>로그인 상태 유지</span>
        </label>

        <button
          type="button"
          class="find-password"
          @click="onFindPassword"
        >
          비밀번호 찾기
        </button>
      </div>

      <p v-if="loginError" class="field-message error">
        {{ loginError }}
      </p>

      <button type="submit" class="submit-btn">
        로그인
      </button>
    </form>

    <p class="link-text">
      계정이 없으신가요?
      <RouterLink to="/signup">회원가입</RouterLink>
    </p>
  </section>
</template>

<script setup>
import { ref, watch } from 'vue'
import { RouterLink } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const authStore = useAuthStore()

const email = ref('')
const password = ref('')
const keepLogin = ref(true)

const emailMessage = ref('')
const passwordMessage = ref('')
const loginError = ref('')

watch(email, () => {
  emailMessage.value = ''
  loginError.value = ''
})

watch(password, () => {
  passwordMessage.value = ''
  loginError.value = ''
})

const onLogin = async function () {
  if (!email.value) {
    emailMessage.value = '이메일을 입력해주세요.'
  }

  if (!password.value) {
    passwordMessage.value = '비밀번호를 입력해주세요.'
  }

  if (!email.value || !password.value) {
    return
  }

  const result = await authStore.login({
    email: email.value,
    password: password.value,
    keepLogin: keepLogin.value,
  })

  if (!result.success) {
    loginError.value = result.message
  }
}

const onFindPassword = function () {
  alert('비밀번호 찾기 기능은 추후 구현 예정입니다.')
}
</script>
