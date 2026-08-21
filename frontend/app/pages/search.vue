<template>
  <div class="space-y-8 py-4">
    <h1 class="text-3xl font-bold text-gray-900">Search Consultations</h1>
    
    <div class="relative max-w-2xl">
      <input
        v-model="searchQuery"
        type="text"
        placeholder="Search by patient name or diagnosis code..."
        class="block w-full rounded-md border-0 py-4 px-5 text-gray-900 shadow-sm ring-1 ring-inset ring-gray-300 placeholder:text-gray-400 focus:ring-2 focus:ring-inset focus:ring-indigo-600 sm:text-base sm:leading-6"
        @input="debouncedSearch"
      />
      <div v-if="loading" class="absolute right-4 top-4">
        <span class="animate-spin h-5 w-5 border-2 border-indigo-500 border-t-transparent rounded-full inline-block"></span>
      </div>
    </div>

    <div class="bg-white shadow overflow-hidden sm:rounded-md">
      <ul v-if="results.length > 0" role="list" class="divide-y divide-gray-200">
        <li v-for="consultation in results" :key="consultation.id" class="px-8 py-6">
          <div class="flex items-center justify-between">
            <div class="flex flex-col">
              <span class="text-lg font-medium text-indigo-600">{{ consultation.patient.name }}</span>
              <span class="text-sm text-gray-500">{{ formatDate(consultation.created_at) }}</span>
            </div>
            <div class="flex flex-wrap gap-1 max-w-md justify-end">
              <span
                v-for="diag in consultation.diagnoses"
                :key="diag.id"
                class="inline-flex items-center rounded-md bg-gray-100 px-2 py-0.5 text-xs font-medium text-gray-600 ring-1 ring-inset ring-gray-500/10"
              >
                {{ diag.code }}
              </span>
            </div>
          </div>
          <div class="mt-2 text-sm text-gray-700 italic">
            {{ consultation.notes }}
          </div>
        </li>
      </ul>
      <div v-else-if="searchQuery.length > 1" class="px-6 py-10 text-center text-gray-500">
        No consultations found for "{{ searchQuery }}".
      </div>
      <div v-else class="px-6 py-10 text-center text-gray-400">
        Start typing to search...
      </div>
    </div>
  </div>
</template>

<script setup>
const { getConsultations } = useApi()
const searchQuery = ref('')
const results = ref([])
const loading = ref(false)
let debounceTimer = null

const debouncedSearch = () => {
  clearTimeout(debounceTimer)
  if (searchQuery.value.length < 2) {
    results.value = []
    loading.value = false
    return
  }
  loading.value = true
  debounceTimer = setTimeout(async () => {
    try {
      results.value = await getConsultations(searchQuery.value)
    } finally {
      loading.value = false
    }
  }, 300)
}

const formatDate = (dateString) => {
  return new Date(dateString).toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'long',
    day: 'numeric'
  })
}
</script>
