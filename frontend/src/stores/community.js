import { ref } from 'vue'
import { defineStore } from 'pinia'
import axios from 'axios'
import { useAuthStore } from '@/stores/auth'

export const useCommunityStore = defineStore('community', () => {
  const API_URL = 'http://127.0.0.1:8000/api/v1/community'

  const categories = ref([])
  const posts = ref([])
  const postDetail = ref(null)
  const postsError = ref(false)

  const currentPage = ref(1)
  const totalPages = ref(1)
  const hasNext = ref(false)
  const postCount = ref(0)

  const getCategories = function () {
    return axios({
      method: 'get',
      url: `${API_URL}/categories/`,
    })
      .then((res) => {
        categories.value = res.data
      })
      .catch((err) => {
        console.log(err)
      })
  }

  const getPosts = function (category = 'all', page = 1, isMore = false, search = '') {
    postsError.value = false

    return axios({
      method: 'get',
      url: `${API_URL}/posts/`,
      params: {
        category,
        page,
        page_size: 5,
        ...(search ? { search } : {}),
      },
    })
      .then((res) => {
        if (isMore) {
          posts.value = [...posts.value, ...res.data.results]
        } else {
          posts.value = res.data.results
        }

        currentPage.value = res.data.current_page
        totalPages.value = res.data.total_pages
        hasNext.value = res.data.has_next
        postCount.value = res.data.count
      })
      .catch((err) => {
        console.log(err)
        postsError.value = true
      })
  }

  const getMorePosts = function (category = 'all', search = '') {
    if (!hasNext.value) return

    return getPosts(category, currentPage.value + 1, true, search)
  }

  const getPostDetail = function (postId) {
    return axios({
      method: 'get',
      url: `${API_URL}/posts/${postId}/`,
    })
      .then((res) => {
        postDetail.value = res.data
      })
      .catch((err) => {
        console.log(err)
      })
  }

  const createPost = function (postData) {
    const authStore = useAuthStore()

    return axios({
      method: 'post',
      url: `${API_URL}/posts/`,
      data: postData,
      headers: {
        Authorization: `Token ${authStore.token}`,
      },
    })
      .then((res) => {
        return res.data
      })
      .catch((err) => {
        console.log(err)
        return null
      })
  }

  const updatePost = function (postId, postData) {
    const authStore = useAuthStore()

    return axios({
      method: 'patch',
      url: `${API_URL}/posts/${postId}/`,
      data: postData,
      headers: {
        Authorization: `Token ${authStore.token}`,
      },
    })
      .then((res) => {
        postDetail.value = res.data
        return true
      })
      .catch((err) => {
        console.log(err)
        return false
      })
  }

  const deletePost = function (postId) {
    const authStore = useAuthStore()

    return axios({
      method: 'delete',
      url: `${API_URL}/posts/${postId}/`,
      headers: {
        Authorization: `Token ${authStore.token}`,
      },
    })
      .then(() => {
        return true
      })
      .catch((err) => {
        console.log(err)
        return false
      })
  }

  const createComment = function (postId, commentData) {
    const authStore = useAuthStore()

    return axios({
      method: 'post',
      url: `${API_URL}/posts/${postId}/comments/`,
      data: commentData,
      headers: {
        Authorization: `Token ${authStore.token}`,
      },
    })
      .then(() => {
        return true
      })
      .catch((err) => {
        console.log(err)
        return false
      })
  }

  const deleteComment = function (commentId) {
  const authStore = useAuthStore()

  return axios({
    method: 'delete',
    url: `${API_URL}/comments/${commentId}/`,
    headers: {
      Authorization: `Token ${authStore.token}`,
    },
  })
    .then(() => {
      return true
    })
    .catch((err) => {
      console.log(err)
      return false
    })
}

  const resetPostDetail = function () {
    postDetail.value = null
  }

  return {
    categories,
    posts,
    postDetail,
    postsError,
    currentPage,
    totalPages,
    hasNext,
    postCount,
    getCategories,
    getPosts,
    getMorePosts,
    getPostDetail,
    createPost,
    updatePost,
    deletePost,
    createComment,
    deleteComment,
    resetPostDetail,
  }
})