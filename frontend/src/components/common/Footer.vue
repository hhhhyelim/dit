<template>
  <footer class="bg-white border-top py-4 mt-auto font-inter">
    <div class="container-fluid max-w-7xl px-4 sm:px-6 lg:px-8">
      <div class="d-flex flex-column flex-sm-row justify-content-between align-items-center gap-3">
        
        <div class="text-start">
          <div class="fw-black text-indigo fs-4 mb-1">Dit</div>
          <p class="text-muted mb-0" style="font-size: 0.8rem;">
            &copy; 2026 Dit. All rights reserved.
          </p>
        </div>

        <div class="d-flex gap-4" style="font-size: 0.85rem;">
          <button
            type="button"
            class="text-secondary text-decoration-none hover-indigo footer-link-btn"
            @click="activePolicy = 'terms'"
          >
            이용약관
          </button>
          <button
            type="button"
            class="text-secondary text-decoration-none hover-indigo footer-link-btn"
            @click="activePolicy = 'community'"
          >
            커뮤니티 지침
          </button>
          <button
            type="button"
            class="text-secondary text-decoration-none hover-indigo fw-semibold footer-link-btn"
            @click="activePolicy = 'privacy'"
          >
            개인정보처리방침
          </button>
        </div>

      </div>
    </div>

    <PolicyModal
      :type="activePolicy"
      @close="activePolicy = ''"
    />
  </footer>
</template>

<script setup>
import { ref } from 'vue'
import PolicyModal from '@/components/common/PolicyModal.vue'

const activePolicy = ref('')
</script>

<style scoped>
.text-indigo {
  color: #5c4eff !important;
}

/* 마우스 올렸을 때 은은한 보라색 피드백 */
.hover-indigo:hover {
  color: #5c4eff !important;
  text-decoration: underline !important;
}

.fw-black {
  font-weight: 900 !important;
}

.footer-link-btn {
  background: none;
  border: none;
  padding: 0;
  font: inherit;
  cursor: pointer;
}
</style>