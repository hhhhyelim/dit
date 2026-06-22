<template>
  <section class="community-tabs">
    <button
      type="button"
      :class="{ active: selectedCategory === 'all' }"
      @click="$emit('change-category', 'all')"
    >
      <span>⌘</span>
      전체
    </button>

    <button
      v-for="category in categories"
      :key="category.id"
      type="button"
      :class="{ active: selectedCategory === category.slug }"
      @click="$emit('change-category', category.slug)"
    >
      <span>{{ getCategoryIcon(category.slug) }}</span>
      {{ category.name }}
    </button>
  </section>
</template>

<script setup>
defineProps({
  categories: {
    type: Array,
    default: () => [],
  },
  selectedCategory: {
    type: String,
    default: 'all',
  },
})

defineEmits(['change-category'])

const getCategoryIcon = function (slug) {
  const icons = {
    free: '💬',
    question: '👥',
    project: '📣',
    info: '📄',
  }

  return icons[slug] || '💬'
}
</script>