
import axios from 'axios'

const API = axios.create({
  baseURL: 'http://127.0.0.1:8000/api/',
})

API.interceptors.request.use((config) => {
  const token = localStorage.getItem('access_token')

  const isAuthEndpoint =
    config.url?.startsWith('token/') ||
    config.url?.startsWith('accounts/register/')

  if (token && !isAuthEndpoint) {
    config.headers.Authorization = `Bearer ${token}`
  }

  return config
})

API.interceptors.response.use(
  (response) => response,
  async (error) => {
    const originalRequest = error.config

    if (
      error.response?.status === 401 &&
      originalRequest &&
      !originalRequest._retry &&
      !originalRequest.url?.startsWith('token/')
    ) {
      originalRequest._retry = true

      const refreshToken = localStorage.getItem('refresh_token')

      if (!refreshToken) {
        localStorage.removeItem('access_token')
        localStorage.removeItem('refresh_token')
        window.location.reload()
        return Promise.reject(error)
      }

      try {
        const response = await axios.post(
          'http://127.0.0.1:8000/api/token/refresh/',
          { refresh: refreshToken }
        )

        const newAccessToken = response.data.access

        localStorage.setItem('access_token', newAccessToken)

        if (response.data.refresh) {
          localStorage.setItem('refresh_token', response.data.refresh)
        }

        originalRequest.headers.Authorization =
          `Bearer ${newAccessToken}`

        return API(originalRequest)
      } catch (refreshError) {
        localStorage.removeItem('access_token')
        localStorage.removeItem('refresh_token')
        window.location.reload()
        return Promise.reject(refreshError)
      }
    }

    return Promise.reject(error)
  }
)

export default API
