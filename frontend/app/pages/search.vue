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
      <div v-else-if="searchQuery.length > 0" class="px-6 py-10 text-center text-gray-500">
        No consultations found for "{{ searchQuery }}".
      </div>
      <div v-else class="px-6 py-10 text-center text-gray-400">
        Start typing to search...
      </div>
    </div>

    <!-- Pagination Controls -->
    <div v-if="totalItems > 0" class="mt-8 flex items-center justify-between border-t border-gray-200 bg-white px-4 py-3 sm:px-6 rounded-md shadow-sm">
      <div class="flex flex-1 justify-between sm:hidden">
        <button @click="prevPage" :disabled="currentPage === 1" class="relative inline-flex items-center rounded-md border border-gray-300 bg-white px-4 py-2 text-sm font-medium text-gray-700 hover:bg-gray-50 disabled:opacity-50">Previous</button>
        <button @click="nextPage" :disabled="currentPage === totalPages" class="relative ml-3 inline-flex items-center rounded-md border border-gray-300 bg-white px-4 py-2 text-sm font-medium text-gray-700 hover:bg-gray-50 disabled:opacity-50">Next</button>
      </div>
      <div class="hidden sm:flex sm:flex-1 sm:items-center sm:justify-between">
        <div>
          <p class="text-sm text-gray-700">
            Showing
            <span class="font-medium">{{ totalItems > 0 ? (currentPage - 1) * pageSize + 1 : 0 }}</span>
            to
            <span class="font-medium">{{ Math.min(currentPage * pageSize, totalItems) }}</span>
            of
            <span class="font-medium">{{ totalItems }}</span>
            results
          </p>
        </div>
        <div v-if="totalPages > 1">
          <nav class="isolate inline-flex -space-x-px rounded-md shadow-sm" aria-label="Pagination">
            <button @click="prevPage" :disabled="currentPage === 1" class="relative inline-flex items-center rounded-l-md px-2 py-2 text-gray-400 ring-1 ring-inset ring-gray-300 hover:bg-gray-50 focus:z-20 focus:outline-offset-0 disabled:opacity-50">
              <span class="sr-only">Previous</span>
              <svg class="h-5 w-5" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true">
                <path fill-rule="evenodd" d="M12.79 5.23a.75.75 0 01-.02 1.06L8.832 10l3.938 3.71a.75.75 0 11-1.04 1.08l-4.5-4.25a.75.75 0 010-1.08l4.5-4.25a.75.75 0 011.06.02z" clip-rule="evenodd" />
              </svg>
            </button>
            <span class="relative inline-flex items-center px-4 py-2 text-sm font-semibold text-gray-900 ring-1 ring-inset ring-gray-300 focus:outline-offset-0">
              Page {{ currentPage }} of {{ totalPages }}
            </span>
            <button @click="nextPage" :disabled="currentPage === totalPages" class="relative inline-flex items-center rounded-r-md px-2 py-2 text-gray-400 ring-1 ring-inset ring-gray-300 hover:bg-gray-50 focus:z-20 focus:outline-offset-0 disabled:opacity-50">
              <span class="sr-only">Next</span>
              <svg class="h-5 w-5" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true">
                <path fill-rule="evenodd" d="M7.21 14.77a.75.75 0 01.02-1.06L11.168 10 7.23 6.29a.75.75 0 111.04-1.08l4.5 4.25a.75.75 0 010 1.08l4.5 4.25a.75.75 0 01-1.06-.02z" clip-rule="evenodd" />
              </svg>
            </button>
          </nav>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
const { getConsultations } = useApi()
const searchQuery = ref('')
const results = ref([])
const loading = ref(false)
const totalItems = ref(0)
const totalPages = ref(0)
const currentPage = ref(1)
const pageSize = ref(10)

let debounceTimer = null

const performSearch = async () => {
  if (searchQuery.value.length < 1) {
    results.value = []
    loading.value = false
    totalItems.value = 0
    totalPages.value = 0
    return
  }
  
  loading.value = true
  try {
    const response = await getConsultations({
      search: searchQuery.value,
      page: currentPage.value,
      size: pageSize.value
    })
    results.value = response.items
    totalItems.value = response.total
    totalPages.value = response.pages
  } finally {
    loading.value = false
  }
}

const debouncedSearch = () => {
  clearTimeout(debounceTimer)
  currentPage.value = 1 // Reset to first page on new search
  debounceTimer = setTimeout(performSearch, 300)
}

const nextPage = () => {
  if (currentPage.value < totalPages.value) {
    currentPage.value++
    performSearch()
  }
}

const prevPage = () => {
  if (currentPage.value > 1) {
    currentPage.value--
    performSearch()
  }
}

const formatDate = (dateString) => {
  return new Date(dateString).toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'long',
    day: 'numeric'
  })
}
</script>
