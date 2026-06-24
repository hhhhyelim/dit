import axios from 'axios'

const API_URL = 'http://127.0.0.1:8000/api/v1/recommendations'

const getAuthHeader = function () {
  const token = localStorage.getItem('token') || sessionStorage.getItem('token')

  return {
    Authorization: `Token ${token}`,
  }
}

export const getRecommendationSessions = function () {
  return axios.get(`${API_URL}/sessions/`, {
    headers: {
      ...getAuthHeader(),
    },
  })
}

export const createRecommendationSession = function (sessionData = {}) {
  return axios.post(`${API_URL}/sessions/`, sessionData, {
    headers: {
      ...getAuthHeader(),
    },
  })
}

export const getRecommendationSession = function (sessionId) {
  return axios.get(`${API_URL}/sessions/${sessionId}/`, {
    headers: {
      ...getAuthHeader(),
    },
  })
}

export const sendRecommendationMessage = function (sessionId, message) {
  return axios.post(
    `${API_URL}/sessions/${sessionId}/messages/`,
    { message },
    {
      headers: {
        ...getAuthHeader(),
      },
    }
  )
}
