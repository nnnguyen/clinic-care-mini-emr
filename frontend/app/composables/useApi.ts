export const useApi = () => {
  const config = useRuntimeConfig()
  const apiBase = config.public.apiBase

  const fetch = async (url: string, options: any = {}) => {
    return await $fetch(`${apiBase}${url}`, {
      ...options,
      headers: {
        'Content-Type': 'application/json',
        ...options.headers,
      },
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
