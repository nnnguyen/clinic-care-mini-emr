<template>
  <div class="text-center space-y-8 py-12">
    <h1 class="text-4xl font-extrabold text-gray-900 tracking-tight sm:text-6xl">
      ClinicCare Mini EMR
    </h1>
    <p class="mt-6 text-lg leading-8 text-gray-600 max-w-2xl mx-auto">
      Streamlined consultation and diagnosis management for healthcare providers.
    </p>
    <div class="flex items-center justify-center gap-x-6 mt-10">
      <NuxtLink 
        to="/consultations/new" 
        class="rounded-md bg-indigo-600 px-3.5 py-2.5 text-sm font-semibold text-white shadow-sm hover:bg-indigo-500 focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-indigo-600"
      >
        New Consultation
      </NuxtLink>
      <NuxtLink to="/consultations" class="text-sm font-semibold leading-6 text-gray-900">
        View Past Consultations <span aria-hidden="true">→</span>
      </NuxtLink>
    </div>
    
    <div class="mt-16 grid grid-cols-1 gap-8 sm:grid-cols-3">
      <div class="bg-white p-6 rounded-lg shadow-sm border border-gray-100">
        <h3 class="text-lg font-bold text-gray-900 mb-2">ICD-10 Search</h3>
        <p class="text-gray-600 text-sm">Quickly find diagnosis codes with our integrated ICD-10 database.</p>
        <NuxtLink to="/search" class="mt-4 inline-block text-indigo-600 hover:text-indigo-500 text-sm font-medium">Try Search →</NuxtLink>
      </div>
      <div class="bg-white p-6 rounded-lg shadow-sm border border-gray-100">
        <h3 class="text-lg font-bold text-gray-900 mb-2">Patient Records</h3>
        <p class="text-gray-600 text-sm">Maintain detailed history of patient consultations and diagnoses.</p>
      </div>
      <div class="bg-white p-6 rounded-lg shadow-sm border border-gray-100">
        <h3 class="text-lg font-bold text-gray-900 mb-2">Secure Login</h3>
        <p class="text-gray-600 text-sm">Protected access for doctors with JWT-based authentication.</p>
        <NuxtLink v-if="!authStore.isAuthenticated" to="/login" class="mt-4 inline-block text-indigo-600 hover:text-indigo-500 text-sm font-medium">Doctor Login →</NuxtLink>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
const authStore = useAuthStore()
</script>
