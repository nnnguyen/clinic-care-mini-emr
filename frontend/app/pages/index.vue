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
  </div>
</template>
