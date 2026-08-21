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
    getConsultations: (params: { search?: string, page?: number, size?: number, sort_by?: string, sort_order?: string } = {}) => {
      const query = new URLSearchParams()
      if (params.search) query.append('search', params.search)
      if (params.page) query.append('page', params.page.toString())
      if (params.size) query.append('size', params.size.toString())
      if (params.sort_by) query.append('sort_by', params.sort_by)
      if (params.sort_order) query.append('sort_order', params.sort_order)
      
      return fetch(`/consultations/?${query.toString()}`)
    },
    createConsultation: (data: any) => fetch('/consultations/', {
      method: 'POST',
      body: data,
    }),
  }
}
