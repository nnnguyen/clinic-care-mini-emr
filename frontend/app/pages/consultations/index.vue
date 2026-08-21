<template>
  <div class="space-y-8 py-4">
    <div class="flex justify-between items-center mb-4">
      <h1 class="text-3xl font-bold text-gray-900">Past Consultations</h1>
      <NuxtLink to="/consultations/new" class="bg-indigo-600 text-white px-6 py-3 rounded-md font-semibold hover:bg-indigo-700 shadow-sm transition-all">
        New Consultation
      </NuxtLink>
    </div>

    <!-- Sorting Controls -->
    <div class="bg-white p-6 rounded-lg shadow-sm border border-gray-100 flex flex-wrap gap-4 items-center">
      <span class="text-sm font-medium text-gray-700">Sort by:</span>
      <select v-model="sortBy" @change="handleSortChange" class="rounded-md border-gray-300 py-2 pl-3 pr-10 text-sm focus:border-indigo-500 focus:outline-none focus:ring-indigo-500">
        <option value="date">Date</option>
        <option value="name">Patient Name</option>
        <option value="code">Diagnosis Code</option>
      </select>
      <select v-model="sortOrder" @change="handleSortChange" class="rounded-md border-gray-300 py-2 pl-3 pr-10 text-sm focus:border-indigo-500 focus:outline-none focus:ring-indigo-500">
        <option value="desc">Descending</option>
        <option value="asc">Ascending</option>
      </select>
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

    <!-- Pagination Controls -->
    <div v-if="totalItems > 0" class="flex items-center justify-between border-t border-gray-200 bg-white px-4 py-3 sm:px-6 rounded-md shadow-sm">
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
const consultations = ref([])
const totalItems = ref(0)
const totalPages = ref(0)
const currentPage = ref(1)
const pageSize = ref(10)
const sortBy = ref('date')
const sortOrder = ref('desc')

const fetchData = async () => {
  const response = await getConsultations({
    page: currentPage.value,
    size: pageSize.value,
    sort_by: sortBy.value,
    sort_order: sortOrder.value
  })
  consultations.value = response.items
  totalItems.value = response.total
  totalPages.value = response.pages
}

const handleSortChange = () => {
  currentPage.value = 1
  fetchData()
}

const nextPage = () => {
  if (currentPage.value < totalPages.value) {
    currentPage.value++
    fetchData()
  }
}

const prevPage = () => {
  if (currentPage.value > 1) {
    currentPage.value--
    fetchData()
  }
}

onMounted(() => {
  fetchData()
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
