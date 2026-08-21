<template>
  <div class="space-y-8 py-4">
    <div class="flex justify-between items-center mb-4">
      <h1 class="text-3xl font-bold text-gray-900">Past Consultations</h1>
      <NuxtLink to="/consultations/new" class="bg-indigo-600 text-white px-6 py-3 rounded-md font-semibold hover:bg-indigo-700 shadow-sm transition-all">
        New Consultation
      </NuxtLink>
    </div>

    <div class="bg-white shadow overflow-hidden sm:rounded-md">
      <ul role="list" class="divide-y divide-gray-200">
        <li v-for="consultation in consultations" :key="consultation.id" class="px-8 py-6">
          <div class="flex items-center justify-between">
            <div class="flex flex-col">
              <span class="text-lg font-medium text-indigo-600">{{ consultation.patient.name }}</span>
              <span class="text-sm text-gray-500">{{ formatDate(consultation.created_at) }}</span>
            </div>
            <div class="flex flex-wrap gap-2 max-w-md justify-end">
              <span
                v-for="diag in consultation.diagnoses"
                :key="diag.id"
                class="inline-flex items-center rounded-md bg-gray-100 px-3 py-1 text-xs font-semibold text-gray-600 ring-1 ring-inset ring-gray-500/10"
              >
                {{ diag.code }}
              </span>
            </div>
          </div>
          <div class="mt-2">
            <p class="text-sm text-gray-700 italic">"{{ consultation.notes }}"</p>
          </div>
        </li>
      </ul>
      <div v-if="consultations.length === 0" class="px-6 py-10 text-center text-gray-500">
        No consultations found.
      </div>
    </div>
  </div>
</template>

<script setup>
const { getConsultations } = useApi()
const consultations = ref([])

onMounted(async () => {
  consultations.value = await getConsultations()
})

const formatDate = (dateString) => {
  return new Date(dateString).toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'long',
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit'
  })
}
</script>
