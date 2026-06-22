<template>
  <main class="auth-page">
    <section class="auth-layout signup-layout">
      <div class="form-area">
        <SignupForm />
      </div>

      <div class="intro-area">
        <AuthIntroCarousel page-type="signup" />
      </div>
    </section>
  </main>
</template>

<script setup>
import SignupForm from '@/components/auth/SignupForm.vue'
import AuthIntroCarousel from '@/components/auth/AuthIntroCarousel.vue'
</script>