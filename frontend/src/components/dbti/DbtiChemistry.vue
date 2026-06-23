<template>
  <div class="py-4">
    <h3 class="text-center fw-black text-dark mb-5">다른 DBTI 유형과 궁합</h3>

    <div v-if="matchData" class="d-flex flex-column gap-4 max-w-4xl mx-auto">
      
      <div v-if="matchData.GOOD" class="card border-0 shadow-sm p-4 rounded-4 bg-white custom-chem-card">
        <div class="d-flex justify-content-between align-items-start mb-2">
          <div>
            <span class="text-muted small fw-medium">{{ matchData.GOOD.name }}</span>
            <h4 class="fw-black text-dark mb-1">{{ matchData.GOOD.code }}</h4>
          </div>
          <span class="fs-2">👍</span>
        </div>
        <p class="text-secondary small fw-medium mb-0 lh-base mt-2">
          {{ matchData.GOOD.description }}
        </p>
      </div>

      <div v-if="matchData.BAD" class="card border-0 shadow-sm p-4 rounded-4 bg-white custom-chem-card">
        <div class="d-flex justify-content-between align-items-start mb-2">
          <div>
            <span class="text-muted small fw-medium">{{ matchData.BAD.name }}</span>
            <h4 class="fw-black text-dark mb-1">{{ matchData.BAD.code }}</h4>
          </div>
          <span class="fs-2">👎</span>
        </div>
        <p class="text-secondary small fw-medium mb-0 lh-base mt-2">
          {{ matchData.BAD.description }}
        </p>
      </div>

    </div>
  </div>
</template>

<script setup>
defineProps({
  matchData: {
    type: Object,
    required: true
  }
})
</script>