import { ref, computed } from 'vue'
import { defineStore } from 'pinia'
import axios from 'axios'
import { useRouter } from 'vue-router'

export const useAuthStore = defineStore('auth', () => {
  const API_URL = 'http://127.0.0.1:8000/api/v1/accounts'

  const router = useRouter()

  const token = ref(localStorage.getItem('token'))
  const user = ref(null)
  const mypage = ref(null)

  const isLogin = computed(() => {
    return token.value !== null
  })

  const clearAuth = function () {
    token.value = null
    user.value = null
    mypage.value = null
    localStorage.removeItem('token')
  }

  const signup = function (signupData) {
    axios({
      method: 'post',
      url: `${API_URL}/signup/`,
      data: signupData,
    })
      .then((res) => {
        token.value = res.data.token
        user.value = res.data.user

        localStorage.setItem('token', res.data.token)

        router.push('/')
      })
      .catch(() => {
        alert('회원가입에 실패했습니다.')
      })
  }

  const login = function (loginData) {
    axios({
      method: 'post',
      url: `${API_URL}/login/`,
      data: loginData,
    })
      .then((res) => {
        token.value = res.data.token
        user.value = res.data.user

        localStorage.setItem('token', res.data.token)

        router.push('/')
      })
      .catch(() => {
        alert('로그인에 실패했습니다.')
      })
  }

  const logout = function () {
    axios({
      method: 'post',
      url: `${API_URL}/logout/`,
      headers: {
        Authorization: `Token ${token.value}`,
      },
    })
      .then(() => {
        clearAuth()
        router.push('/login')
      })
      .catch(() => {
        clearAuth()
        router.push('/login')
      })
  }

  const getUserInfo = function () {
    if (!token.value) {
      return
    }

    axios({
      method: 'get',
      url: `${API_URL}/me/`,
      headers: {
        Authorization: `Token ${token.value}`,
      },
    })
      .then((res) => {
        user.value = res.data
      })
      .catch(() => {
        clearAuth()
      })
  }

  const getMyPage = function () {
    if (!token.value) {
      router.push('/login')
      return
    }

    axios({
      method: 'get',
      url: `${API_URL}/mypage/`,
      headers: {
        Authorization: `Token ${token.value}`,
      },
    })
      .then((res) => {
        mypage.value = res.data
      })
      .catch(() => {
        clearAuth()
        router.push('/login')
      })
  }

  const updateMyPage = function (updateData) {
    if (!token.value) {
        router.push('/login')
        return Promise.resolve(false)
    }

    return axios({
        method: 'patch',
        url: `${API_URL}/mypage/`,
        data: updateData,
        headers: {
        Authorization: `Token ${token.value}`,
        },
    })
        .then((res) => {
        mypage.value = res.data.user

        user.value = {
            id: res.data.user.id,
            email: res.data.user.email,
            nickname: res.data.user.nickname,
        }

        return true
        })
        .catch(() => {
        return false
        })
    }

  return {
    token,
    user,
    mypage,
    isLogin,
    signup,
    login,
    logout,
    getUserInfo,
    getMyPage,
    updateMyPage,
  }
})