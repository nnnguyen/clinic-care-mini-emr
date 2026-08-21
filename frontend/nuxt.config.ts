// https://nuxt.com/docs/api/configuration/nuxt-config
export default defineNuxtConfig({
  devtools: { enabled: true },
  modules: [
    '@nuxtjs/tailwindcss',
    '@pinia/nuxt',
  ],
  srcDir: 'app/',
  runtimeConfig: {
    public: {
      apiBase: '' // Default to empty, will be overridden by NUXT_PUBLIC_API_BASE
    }
  }
})
