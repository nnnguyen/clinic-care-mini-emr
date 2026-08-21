import { defineStore } from 'pinia'

export const useAuthStore = defineStore('auth', () => {
  const token = ref<string | null>(null)
  const doctorName = ref<string | null>(null)
  const isAuthenticated = computed(() => !!token.value)

  function setToken(newToken: string, name?: string) {
    token.value = newToken
    doctorName.value = name || null
    if (import.meta.client) {
      localStorage.setItem('token', newToken)
      if (name) {
        localStorage.setItem('doctorName', name)
      } else {
        localStorage.removeItem('doctorName')
      }
    }
  }

  function logout() {
    token.value = null
    doctorName.value = null
    if (import.meta.client) {
      localStorage.removeItem('token')
      localStorage.removeItem('doctorName')
    }
    navigateTo('/login')
  }

  function init() {
    if (import.meta.client) {
      const savedToken = localStorage.getItem('token')
      const savedName = localStorage.getItem('doctorName')
      if (savedToken) {
        token.value = savedToken
        doctorName.value = savedName
      }
    }
  }

  return { token, doctorName, isAuthenticated, setToken, logout, init }
})
