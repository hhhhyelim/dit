<template>
  <main class="auth-page">
    <section class="auth-layout login-layout">
      <div class="form-area">
        <LoginForm />
      </div>

      <div class="intro-area">
        <AuthIntroCarousel page-type="login" />
      </div>
    </section>
  </main>
</template>

<script setup>
import LoginForm from '@/components/auth/LoginForm.vue'
import AuthIntroCarousel from '@/components/auth/AuthIntroCarousel.vue'
</script>