<template>
  <div class="space-y-4">
    <div class="relative">
      <input
        v-model="searchQuery"
        type="text"
        placeholder="Search ICD-10 code or description..."
        class="block w-full rounded-md border-0 py-1.5 text-gray-900 shadow-sm ring-1 ring-inset ring-gray-300 placeholder:text-gray-400 focus:ring-2 focus:ring-inset focus:ring-indigo-600 sm:text-sm sm:leading-6"
        @input="debouncedSearch"
      />
      <div v-if="loading" class="absolute right-3 top-2">
        <span class="animate-spin h-4 w-4 border-2 border-indigo-500 border-t-transparent rounded-full inline-block"></span>
      </div>
    </div>

    <div v-if="results.length > 0" class="max-h-60 overflow-y-auto border rounded-md divide-y shadow-sm bg-white">
      <div
        v-for="diag in results"
        :key="diag.id"
        class="p-2 hover:bg-gray-50 cursor-pointer flex justify-between items-center"
        @click="select(diag)"
      >
        <div>
          <span class="font-bold text-indigo-600 mr-2">{{ diag.code }}</span>
          <span class="text-sm text-gray-700">{{ diag.description }}</span>
        </div>
        <button v-if="!isSelected(diag)" class="text-xs bg-indigo-50 text-indigo-700 px-2 py-1 rounded">Add</button>
      </div>
    </div>

    <div v-if="modelValue.length > 0" class="mt-4">
      <h4 class="text-sm font-medium text-gray-700 mb-2">Selected Diagnoses:</h4>
      <div class="flex flex-wrap gap-2">
        <span
          v-for="diag in modelValue"
          :key="diag.id"
          class="inline-flex items-center rounded-md bg-indigo-100 px-2 py-1 text-xs font-medium text-indigo-700 ring-1 ring-inset ring-indigo-700/10"
        >
          {{ diag.code }}
          <button type="button" class="ml-1 text-indigo-400 hover:text-indigo-600" @click="remove(diag)">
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
  if (searchQuery.value.length < 2) {
    results.value = []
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
