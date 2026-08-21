import { defineStore } from 'pinia'

export const useAuthStore = defineStore('auth', () => {
  const token = ref(null)
  const isAuthenticated = computed(() => !!token.value)

  function setToken(newToken) {
    token.value = newToken
    if (process.client) {
      localStorage.setItem('token', newToken)
    }
  }

  function logout() {
    token.value = null
    if (process.client) {
      localStorage.removeItem('token')
    }
    navigateTo('/login')
  }

  function init() {
    if (process.client) {
      const savedToken = localStorage.getItem('token')
      if (savedToken) {
        token.value = savedToken
      }
    }
  }

  return { token, isAuthenticated, setToken, logout, init }
})
