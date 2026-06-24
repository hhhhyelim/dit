import axios from 'axios'

const API_URL = 'http://127.0.0.1:8000/api/v1/projects'

const getAuthHeader = function () {
  const token = localStorage.getItem('token') || sessionStorage.getItem('token')

  return {
    Authorization: `Token ${token}`,
  }
}

export const getSavedProjects = function () {
  return axios.get(`${API_URL}/saved/`, {
    headers: {
      ...getAuthHeader(),
    },
  })
}

export const saveRecommendedProject = function (recommendedProjectId) {
  return axios.post(
    `${API_URL}/saved/`,
    {
      recommended_project_id: recommendedProjectId,
    },
    {
      headers: {
        ...getAuthHeader(),
      },
    }
  )
}

export const deleteSavedProject = function (savedProjectId) {
  return axios.delete(`${API_URL}/saved/${savedProjectId}/`, {
    headers: {
      ...getAuthHeader(),
    },
  })
}
