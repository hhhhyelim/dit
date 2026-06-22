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
          <a href="#" class="text-secondary text-decoration-none hover-indigo">고객센터</a>
          <a href="#" class="text-secondary text-decoration-none hover-indigo">이용약관</a>
          <a href="#" class="text-secondary text-decoration-none hover-indigo fw-semibold">개인정보처리방침</a>
        </div>

      </div>
    </div>
  </footer>
</template>

<style scoped>
.text-indigo {
  color: #5c4eff !important;
}

/* 마우스 올렸을 때 은은한 보라색 피드백 */
.hover-indigo:hover {
  color: #5c4eff !important;
  text-decoration: underline !important;
}

.font-inter {
  font-family: 'Inter', sans-serif;
}

.fw-black {
  font-weight: 900 !important;
}
</style>