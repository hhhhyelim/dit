import { ref, computed } from 'vue'
import { defineStore } from 'pinia'
import axios from 'axios'
import { useRouter } from 'vue-router'

export const useAuthStore = defineStore('auth', () => {
  const ACCOUNT_API_URL = 'http://127.0.0.1:8000/api/v1/accounts'
  const MYPAGE_API_URL = 'http://127.0.0.1:8000/api/v1/mypage'

  const router = useRouter()
  const STORAGE_KEYS = [
    'token',
    'user',
    'mypage',
    'mypage_latest_dbti',
    'mypage_saved_projects_preview',
  ]

  const getStoredToken = function () {
    return localStorage.getItem('token') || sessionStorage.getItem('token')
  }

  const getAuthStorage = function () {
    if (localStorage.getItem('token')) {
      return localStorage
    }

    if (sessionStorage.getItem('token')) {
      return sessionStorage
    }

    return localStorage
  }

  const clearStoredAuth = function () {
    STORAGE_KEYS.forEach((key) => {
      localStorage.removeItem(key)
      sessionStorage.removeItem(key)
    })
  }

  const readStoredJson = function (key) {
    try {
      const value = getAuthStorage().getItem(key)
      return value ? JSON.parse(value) : null
    } catch (error) {
      localStorage.removeItem(key)
      sessionStorage.removeItem(key)
      return null
    }
  }

  const saveStoredJson = function (key, value) {
    getAuthStorage().setItem(key, JSON.stringify(value))
  }

  const token = ref(getStoredToken())
  const user = ref(readStoredJson('user'))
  const mypage = ref(readStoredJson('mypage'))

  const isLogin = computed(() => {
    return token.value !== null
  })

  const clearAuth = function () {
    token.value = null
    user.value = null
    mypage.value = null
    clearStoredAuth()
  }

  const saveLoginState = function ({ authToken, authUser, keepLogin = true }) {
    const storage = keepLogin ? localStorage : sessionStorage

    clearStoredAuth()

    token.value = authToken
    user.value = authUser

    storage.setItem('token', authToken)
    storage.setItem('user', JSON.stringify(authUser))
  }

  const signup = function (signupData) {
    axios({
      method: 'post',
      url: `${ACCOUNT_API_URL}/signup/`,
      data: signupData,
    })
      .then((res) => {
        saveLoginState({
          authToken: res.data.token,
          authUser: res.data.user,
          keepLogin: true,
        })

        router.push('/')
      })
      .catch(() => {
        alert('회원가입에 실패했습니다.')
      })
  }

  const checkEmail = function (email) {
    return axios({
      method: 'get',
      url: `${ACCOUNT_API_URL}/check-email/`,
      params: { email },
    }).then((res) => res.data)
  }

  const checkNickname = function (nickname) {
    return axios({
      method: 'get',
      url: `${ACCOUNT_API_URL}/check-nickname/`,
      params: { nickname },
    }).then((res) => res.data)
  }

  const login = function (loginData) {
    const { keepLogin, ...credentials } = loginData

    return axios({
      method: 'post',
      url: `${ACCOUNT_API_URL}/login/`,
      data: credentials,
    })
      .then((res) => {
        saveLoginState({
          authToken: res.data.token,
          authUser: res.data.user,
          keepLogin,
        })

        router.push('/')

        return { success: true }
      })
      .catch((err) => {
        return {
          success: false,
          message: err.response?.data?.message || '이메일 또는 비밀번호가 올바르지 않습니다.',
        }
      })
  }

  const logout = function () {
    axios({
      method: 'post',
      url: `${ACCOUNT_API_URL}/logout/`,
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
      url: `${ACCOUNT_API_URL}/me/`,
      headers: {
        Authorization: `Token ${token.value}`,
      },
      })
      .then((res) => {
        user.value = res.data
        saveStoredJson('user', res.data)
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
      url: `${MYPAGE_API_URL}/profile/`,
      headers: {
        Authorization: `Token ${token.value}`,
      },
      })
      .then((res) => {
        mypage.value = res.data
        saveStoredJson('mypage', res.data)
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
      url: `${MYPAGE_API_URL}/profile/`,
      data: updateData,
      headers: {
        Authorization: `Token ${token.value}`,
      },
    })
      .then((res) => {
        mypage.value = res.data.user
        saveStoredJson('mypage', res.data.user)

        user.value = {
          id: res.data.user.id,
          email: res.data.user.email,
          nickname: res.data.user.nickname,
        }
        saveStoredJson('user', user.value)

        return true
      })
      .catch(() => {
        return false
      })
  }

  const changePassword = function (passwordData) {
    if (!token.value) {
      router.push('/login')
      return Promise.resolve({
        success: false,
        message: '로그인 후 이용할 수 있어요.',
      })
    }

    return axios({
      method: 'post',
      url: `${ACCOUNT_API_URL}/password/`,
      data: passwordData,
      headers: {
        Authorization: `Token ${token.value}`,
      },
    })
      .then((res) => {
        return {
          success: true,
          message: res.data.message || '비밀번호가 변경되었습니다.',
        }
      })
      .catch((err) => {
        const data = err.response?.data

        return {
          success: false,
          errors: data,
          message: data?.detail || data?.message || '비밀번호 변경에 실패했습니다.',
        }
      })
  }

  const deleteAccount = function (deleteData) {
    if (!token.value) {
      router.push('/login')
      return Promise.resolve({
        success: false,
        message: '로그인 후 이용할 수 있어요.',
      })
    }

    return axios({
      method: 'delete',
      url: `${ACCOUNT_API_URL}/account/`,
      data: deleteData,
      headers: {
        Authorization: `Token ${token.value}`,
      },
    })
      .then((res) => {
        clearAuth()
        router.push('/login')

        return {
          success: true,
          message: res.data.message || '계정이 삭제되었습니다.',
        }
      })
      .catch((err) => {
        const data = err.response?.data

        return {
          success: false,
          errors: data,
          message: data?.detail || data?.message || '계정 삭제에 실패했습니다.',
        }
      })
  }

  return {
    token,
    user,
    mypage,
    isLogin,
    signup,
    checkEmail,
    checkNickname,
    login,
    logout,
    getUserInfo,
    getMyPage,
    updateMyPage,
    changePassword,
    deleteAccount,
  }
})
