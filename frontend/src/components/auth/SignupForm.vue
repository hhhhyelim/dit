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
        <p v-if="emailMessage" class="field-message" :class="emailValid ? 'success' : 'error'">
          {{ emailMessage }}
        </p>
      </div>

      <div class="form-group">
        <label for="nickname">닉네임</label>
        <input
          id="nickname"
          v-model.trim="nickname"
          type="text"
          placeholder="닉네임을 입력하세요"
        >
        <p v-if="nicknameMessage" class="field-message" :class="nicknameValid ? 'success' : 'error'">
          {{ nicknameMessage }}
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

      <div class="form-group">
        <label for="passwordConfirm">비밀번호 확인</label>
        <input
          id="passwordConfirm"
          v-model.trim="passwordConfirm"
          type="password"
          placeholder="비밀번호를 한 번 더 입력하세요"
        >
        <p v-if="passwordConfirmMessage" class="field-message error">
          {{ passwordConfirmMessage }}
        </p>
      </div>

      <label class="terms-check">
        <input
          v-model="agreeTerms"
          type="checkbox"
        >
        <span>이용약관 및 개인정보 처리방침에 동의합니다</span>
      </label>
      <p v-if="!agreeTerms" class="field-message error terms-message">
        약관에 동의해야 가입할 수 있어요.
      </p>

      <button type="submit" class="submit-btn" :disabled="!canSubmit">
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
import { ref, computed, watch } from 'vue'
import { RouterLink } from 'vue-router'
import { useAuthStore } from '@/stores/auth'

const authStore = useAuthStore()

const email = ref('')
const nickname = ref('')
const password = ref('')
const passwordConfirm = ref('')
const agreeTerms = ref(false)

const emailMessage = ref('')
const emailValid = ref(false)
const nicknameMessage = ref('')
const nicknameValid = ref(false)
const passwordMessage = ref('')
const passwordValid = ref(false)
const passwordConfirmMessage = ref('')

const isValidEmailFormat = (value) => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value)

const isPasswordStrong = (value) =>
  value.length >= 8 &&
  /[A-Za-z]/.test(value) &&
  /\d/.test(value) &&
  /[^A-Za-z0-9]/.test(value)

let emailCheckTimer = null

watch(email, (value) => {
  clearTimeout(emailCheckTimer)
  emailValid.value = false

  if (!value) {
    emailMessage.value = '이메일을 입력해주세요.'
    return
  }

  if (!isValidEmailFormat(value)) {
    emailMessage.value = '올바른 이메일 형식으로 입력해주세요.'
    return
  }

  emailCheckTimer = setTimeout(() => {
    authStore.checkEmail(value)
      .then(({ available, message }) => {
        emailValid.value = available
        emailMessage.value = message
      })
      .catch(() => {
        emailMessage.value = ''
      })
  }, 400)
})

let nicknameCheckTimer = null

watch(nickname, (value) => {
  clearTimeout(nicknameCheckTimer)
  nicknameValid.value = false

  if (!value) {
    nicknameMessage.value = '닉네임을 입력해주세요.'
    return
  }

  if (value.length > 20) {
    nicknameMessage.value = '닉네임은 20자 이내로 입력해주세요.'
    return
  }

  nicknameCheckTimer = setTimeout(() => {
    authStore.checkNickname(value)
      .then(({ available, message }) => {
        nicknameValid.value = available
        nicknameMessage.value = message
      })
      .catch(() => {
        nicknameMessage.value = ''
      })
  }, 400)
})

watch(password, (value) => {
  if (!value) {
    passwordMessage.value = '비밀번호를 입력해주세요.'
    passwordValid.value = false
    return
  }

  if (!isPasswordStrong(value)) {
    passwordMessage.value = '8자 이상, 영문/숫자/특수문자를 포함해주세요.'
    passwordValid.value = false
    return
  }

  passwordMessage.value = ''
  passwordValid.value = true
})

watch([password, passwordConfirm], ([pw, pwConfirm]) => {
  if (!pwConfirm) {
    passwordConfirmMessage.value = ''
    return
  }

  passwordConfirmMessage.value = pw === pwConfirm ? '' : '비밀번호가 일치하지 않습니다.'
})

const canSubmit = computed(() => {
  return (
    emailValid.value &&
    nicknameValid.value &&
    passwordValid.value &&
    passwordConfirm.value !== '' &&
    password.value === passwordConfirm.value &&
    agreeTerms.value
  )
})

const onSignup = function () {
  if (!email.value) {
    emailMessage.value = '이메일을 입력해주세요.'
  } else if (!isValidEmailFormat(email.value)) {
    emailMessage.value = '올바른 이메일 형식으로 입력해주세요.'
  }

  if (!nickname.value) {
    nicknameMessage.value = '닉네임을 입력해주세요.'
  } else if (nickname.value.length > 20) {
    nicknameMessage.value = '닉네임은 20자 이내로 입력해주세요.'
  }

  if (!password.value) {
    passwordMessage.value = '비밀번호를 입력해주세요.'
  } else if (!isPasswordStrong(password.value)) {
    passwordMessage.value = '8자 이상, 영문/숫자/특수문자를 포함해주세요.'
  }

  if (password.value !== passwordConfirm.value) {
    passwordConfirmMessage.value = '비밀번호가 일치하지 않습니다.'
  }

  if (!canSubmit.value) {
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