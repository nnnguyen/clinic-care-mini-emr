export const useApi = () => {
  const config = useRuntimeConfig()
  const apiBase = config.public.apiBase

  const fetch = async (url: string, options: any = {}) => {
    const headers: Record<string, string> = { ...options.headers }
    
    // Only set application/json if not multipart/form-data
    if (!headers['Content-Type'] && !(options.body instanceof FormData)) {
      headers['Content-Type'] = 'application/json'
    } else if (headers['Content-Type'] === 'multipart/form-data') {
      // Let the browser/fetch set the boundary
      delete headers['Content-Type']
    }

    return await $fetch(`${apiBase}${url}`, {
      ...options,
      headers
    })
  }

  return {
    fetch,
    getDiagnoses: (search?: string) => fetch(`/diagnosis/?search=${search || ''}`),
    getConsultations: (search?: string) => fetch(`/consultations/?search=${search || ''}`),
    createConsultation: (data: any) => fetch('/consultations/', {
      method: 'POST',
      body: data,
    }),
  }
}
