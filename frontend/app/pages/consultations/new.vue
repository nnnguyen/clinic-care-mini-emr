<template>
  <div class="max-w-2xl mx-auto bg-white p-10 rounded-lg shadow mt-8">
    <h1 class="text-3xl font-bold mb-8 text-gray-900">New Consultation</h1>
    
    <form @submit.prevent="submit" class="space-y-6">
      <div>
        <label class="block text-sm font-semibold text-gray-700 mb-2">Patient Name</label>
        <input 
          v-model="form.patient_name" 
          type="text" 
          required
          placeholder="Enter patient name"
          class="mt-1 block w-full rounded-md border-gray-300 px-4 py-3 shadow-sm focus:border-indigo-500 focus:ring-indigo-500 sm:text-sm"
        />
      </div>

      <div>
        <label class="block text-sm font-semibold text-gray-700 mb-2">Diagnoses</label>
        <DiagnosisSelector v-model="form.selectedDiagnoses" />
      </div>

      <div>
        <label class="block text-sm font-semibold text-gray-700 mb-2">Notes</label>
        <textarea 
          v-model="form.notes" 
          rows="5"
          placeholder="Enter consultation notes here..."
          class="mt-1 block w-full rounded-md border-gray-300 px-4 py-3 shadow-sm focus:border-indigo-500 focus:ring-indigo-500 sm:text-sm"
        ></textarea>
      </div>

      <div class="flex justify-end pt-4">
        <button 
          type="submit" 
          :disabled="loading"
          class="inline-flex justify-center py-3 px-6 border border-transparent shadow-sm text-sm font-semibold rounded-md text-white bg-indigo-600 hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500 disabled:opacity-50"
        >
          {{ loading ? 'Saving...' : 'Create Consultation' }}
        </button>
      </div>
    </form>
  </div>
</template>

<script setup>
const { createConsultation } = useApi()
const router = useRouter()

const form = ref({
  patient_name: '',
  notes: '',
  selectedDiagnoses: []
})
const loading = ref(false)

const submit = async () => {
  loading.value = true
  try {
    const payload = {
      patient_name: form.value.patient_name,
      doctor_id: 1, // Placeholder
      notes: form.value.notes,
      diagnosis_ids: form.value.selectedDiagnoses.map(d => d.id)
    }
    await createConsultation(payload)
    router.push('/consultations')
  } catch (err) {
    alert('Error creating consultation')
  } finally {
    loading.value = false
  }
}
</script>
