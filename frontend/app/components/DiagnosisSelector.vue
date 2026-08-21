<template>
  <div class="space-y-4">
    <div class="relative">
      <input
        v-model="searchQuery"
        type="text"
        placeholder="Search ICD-10 code or description..."
        class="block w-full rounded-md border-0 py-3 px-4 text-gray-900 shadow-sm ring-1 ring-inset ring-gray-300 placeholder:text-gray-400 focus:ring-2 focus:ring-inset focus:ring-indigo-600 sm:text-sm sm:leading-6"
        @input="debouncedSearch"
      />
      <div v-if="loading" class="absolute right-4 top-3">
        <span class="animate-spin h-5 w-5 border-2 border-indigo-500 border-t-transparent rounded-full inline-block"></span>
      </div>
    </div>

    <div v-if="results.length > 0" class="max-h-60 overflow-y-auto border rounded-md divide-y shadow-md bg-white">
      <div
        v-for="diag in results"
        :key="diag.id"
        class="p-4 hover:bg-gray-50 cursor-pointer flex justify-between items-center transition-colors"
        @click="select(diag)"
      >
        <div class="flex items-center">
          <span class="font-bold text-indigo-600 mr-3 px-2 py-0.5 bg-indigo-50 rounded">{{ diag.code }}</span>
          <span class="text-sm text-gray-700">{{ diag.description }}</span>
        </div>
        <button v-if="!isSelected(diag)" class="text-xs bg-indigo-600 text-white px-3 py-1.5 rounded-md font-medium hover:bg-indigo-700">Add</button>
      </div>
    </div>

    <div v-if="modelValue.length > 0" class="mt-6">
      <h4 class="text-sm font-semibold text-gray-700 mb-3">Selected Diagnoses:</h4>
      <div class="flex flex-wrap gap-3">
        <span
          v-for="diag in modelValue"
          :key="diag.id"
          class="inline-flex items-center rounded-md bg-indigo-100 px-3 py-1.5 text-xs font-semibold text-indigo-700 ring-1 ring-inset ring-indigo-700/10"
        >
          {{ diag.code }}
          <button type="button" class="ml-2 text-indigo-400 hover:text-indigo-600 text-lg leading-none" @click="remove(diag)">
            &times;
          </button>
        </span>
      </div>
    </div>
  </div>
</template>

<script setup>
const props = defineProps(['modelValue'])
const emit = defineEmits(['update:modelValue'])
const { getDiagnoses } = useApi()

const searchQuery = ref('')
const results = ref([])
const loading = ref(false)
let debounceTimer = null

const debouncedSearch = () => {
  clearTimeout(debounceTimer)
  if (searchQuery.value.length < 1) {
    results.value = []
    loading.value = false
    return
  }
  loading.value = true
  debounceTimer = setTimeout(async () => {
    try {
      results.value = await getDiagnoses(searchQuery.value)
    } finally {
      loading.value = false
    }
  }, 300)
}

const isSelected = (diag) => props.modelValue.some(d => d.id === diag.id)

const select = (diag) => {
  if (!isSelected(diag)) {
    emit('update:modelValue', [...props.modelValue, diag])
  }
}

const remove = (diag) => {
  emit('update:modelValue', props.modelValue.filter(d => d.id !== diag.id))
}
</script>
