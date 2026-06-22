<template>
  <section class="community-form-card">
    <form @submit.prevent="onSubmit">
      <div class="form-row">
        <label>카테고리 선택</label>

        <div class="category-select-list">
          <button
            v-for="category in categories"
            :key="category.id"
            type="button"
            :class="{ active: form.category_id === category.id }"
            @click="form.category_id = category.id"
          >
            <span>{{ getCategoryIcon(category.slug) }}</span>
            {{ category.name }}
          </button>
        </div>
      </div>

      <div class="form-row">
        <label for="title">제목</label>

        <input
          id="title"
          v-model.trim="form.title"
          type="text"
          maxlength="100"
          placeholder="제목을 입력해주세요."
        >

        <span class="form-count">
          {{ form.title.length }}/100
        </span>
      </div>

      <div class="form-row">
        <label for="content">내용</label>

        <textarea
          id="content"
          v-model.trim="form.content"
          maxlength="5000"
          placeholder="내용을 입력해주세요."
        ></textarea>

        <span class="form-count">
          {{ form.content.length }}/5000
        </span>
      </div>

      <div class="form-actions">
        <button
          type="button"
          class="cancel-btn"
          @click="$emit('cancel')"
        >
          취소
        </button>

        <button
          type="submit"
          class="submit-btn"
        >
          {{ submitLabel }}
        </button>
      </div>
    </form>
  </section>
</template>

<script setup>
import { reactive, watch } from 'vue'

const props = defineProps({
  categories: {
    type: Array,
    default: () => [],
  },
  initialPost: {
    type: Object,
    default: null,
  },
  submitLabel: {
    type: String,
    default: '작성하기',
  },
})

const emit = defineEmits(['submit-post', 'cancel'])

const form = reactive({
  category_id: null,
  title: '',
  content: '',
})

watch(
  () => props.categories,
  (newCategories) => {
    if (!form.category_id && newCategories.length > 0) {
      form.category_id = newCategories[0].id
    }
  },
  { immediate: true }
)

watch(
  () => props.initialPost,
  (newPost) => {
    if (!newPost) return

    form.category_id = newPost.category_id
    form.title = newPost.title
    form.content = newPost.content
  },
  { immediate: true }
)

const onSubmit = function () {
  if (!form.category_id) {
    alert('카테고리를 선택해주세요.')
    return
  }

  if (!form.title) {
    alert('제목을 입력해주세요.')
    return
  }

  if (!form.content) {
    alert('내용을 입력해주세요.')
    return
  }

  emit('submit-post', {
    category_id: form.category_id,
    title: form.title,
    content: form.content,
  })
}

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