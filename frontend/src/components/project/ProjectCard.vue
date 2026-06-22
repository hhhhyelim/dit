<template>
  <article class="recommend-project-card">
    <div class="card-top">
      <span>{{ project.dbti }}</span>
    </div>

    <h3>{{ project.title }}</h3>

    <p>{{ project.description }}</p>

    <div class="project-skill-list">
      <span
        v-for="skill in project.skills"
        :key="skill"
      >
        {{ skill }}
      </span>
    </div>

    <div class="project-meta">
      <div>
        <span>난이도</span>
        <strong>{{ project.level }}</strong>
      </div>

      <div>
        <span>예상 기간</span>
        <strong>{{ project.period }}</strong>
      </div>
    </div>

    <div class="project-card-actions">
      <button type="button" class="outline-btn">
        자세히 보기
      </button>

      <button type="button" class="apply-btn">
        찜하기
      </button>
    </div>
  </article>
</template>

<script setup>
defineProps({
  project: {
    type: Object,
    required: true,
  },
})
</script>