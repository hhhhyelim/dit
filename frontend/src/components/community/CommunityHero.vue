<template>
  <section class="community-hero">
    <h1>{{ title }}</h1>
    <p>{{ description }}</p>
  </section>
</template>

<script setup>
defineProps({
  title: {
    type: String,
    required: true,
  },
  description: {
    type: String,
    required: true,
  },
})
</script>