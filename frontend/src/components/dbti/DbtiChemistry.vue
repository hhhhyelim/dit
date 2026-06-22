<template>
  <div class="py-4">
    <h3 class="text-center fw-black text-dark mb-5">다른 DBTI 유형과 궁합</h3>

    <div v-if="matchData" class="d-flex flex-column gap-4 max-w-4xl mx-auto">
      
      <div v-if="matchData.good" class="card border-0 shadow-sm p-4 rounded-4 bg-white custom-chem-card">
        <div class="d-flex justify-content-between align-items-start mb-2">
          <div>
            <span class="text-muted small fw-medium">{{ matchData.good.name }}</span>
            <h4 class="fw-black text-dark mb-1">{{ matchData.good.code }}</h4>
          </div>
          <span class="fs-2">👍</span>
        </div>
        <p class="text-secondary small fw-medium mb-0 lh-base mt-2">
          {{ matchData.good.description }}
        </p>
      </div>

      <div v-if="matchData.caution" class="card border-0 shadow-sm p-4 rounded-4 bg-white custom-chem-card">
        <div class="d-flex justify-content-between align-items-start mb-2">
          <div>
            <span class="text-muted small fw-medium">{{ matchData.caution.name }}</span>
            <h4 class="fw-black text-dark mb-1">{{ matchData.caution.code }}</h4>
          </div>
          <span class="fs-2">👎</span>
        </div>
        <p class="text-secondary small fw-medium mb-0 lh-base mt-2">
          {{ matchData.caution.description }}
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

<style scoped>
.custom-chem-card { border-left: 5px solid #5c4eff !important; transition: transform 0.2s; }
.custom-chem-card:nth-child(2) { border-left: 5px solid #ef4444 !important; }
.custom-chem-card:hover { transform: translateX(4px); }
.max-w-4xl { max-width: 860px; }
</style>