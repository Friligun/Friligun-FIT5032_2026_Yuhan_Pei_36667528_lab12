<template>
  <div class="container py-4 py-md-5 api-page">
    <div class="text-center mb-4">
      <p class="text-uppercase text-primary fw-semibold small mb-2">Local API service</p>
      <h1 class="display-6 fw-bold mb-2">Count Book API</h1>
      <p class="text-muted mb-0">Author and book statistics returned as JSON.</p>
    </div>

    <div v-if="loading" class="text-center py-5" role="status">
      <div class="spinner-border text-primary" aria-hidden="true"></div>
      <p class="text-muted mt-3 mb-0">Loading API response...</p>
    </div>

    <div v-else-if="errorMessage" class="alert alert-danger" role="alert">{{ errorMessage }}</div>

    <template v-else-if="apiResponse">
      <div class="row g-3 mb-4">
        <div class="col-6 col-md-3">
          <div class="stat-card card border-0 shadow-sm h-100"><div class="card-body"><span>Authors</span><strong>{{ apiResponse.data.authorsCount }}</strong></div></div>
        </div>
        <div class="col-6 col-md-3">
          <div class="stat-card card border-0 shadow-sm h-100"><div class="card-body"><span>Total books</span><strong>{{ apiResponse.data.totalBooks }}</strong></div></div>
        </div>
        <div class="col-12 col-md-6">
          <div class="stat-card card border-0 shadow-sm h-100"><div class="card-body"><span>Endpoint status</span><strong class="text-success">{{ apiResponse.success ? 'Success' : 'Error' }}</strong></div></div>
        </div>
      </div>

      <div class="card border-0 shadow-sm">
        <div class="card-header bg-white d-flex justify-content-between align-items-center">
          <span class="fw-semibold">GetAllBookAPI response</span>
          <button type="button" class="btn btn-outline-primary btn-sm" @click="getApiData">Refresh</button>
        </div>
        <div class="card-body p-0">
          <pre class="json-response mb-0">{{ JSON.stringify(apiResponse, null, 2) }}</pre>
        </div>
      </div>
    </template>
  </div>
</template>

<script setup>
import axios from 'axios'
import { onMounted, ref } from 'vue'

const loading = ref(false)
const errorMessage = ref('')
const apiResponse = ref(null)
const authorsUrl = new URL('../assets/json/authors.json', import.meta.url).href

async function getApiData() {
  loading.value = true
  errorMessage.value = ''
  try {
    const response = await axios.get(authorsUrl)
    const authors = response.data
    apiResponse.value = {
      success: true,
      data: {
        authorsCount: authors.length,
        totalBooks: authors.reduce((total, author) => total + author.famousWorks.length, 0),
        authors: authors.map((author) => ({
          name: author.name,
          bookCount: author.famousWorks.length,
          famousWorks: author.famousWorks
        }))
      },
      timestamp: new Date().toISOString()
    }
  } catch (error) {
    apiResponse.value = null
    errorMessage.value = 'The JSON API could not be loaded. Please refresh and try again.'
  } finally {
    loading.value = false
  }
}

onMounted(getApiData)
</script>

<style scoped>
.api-page { min-height: 70vh; }
.stat-card { border-radius: 0.75rem; }
.stat-card .card-body { display: flex; flex-direction: column; gap: 0.35rem; }
.stat-card span { color: #6c757d; font-size: 0.9rem; }
.stat-card strong { font-size: 1.8rem; color: #0d6efd; }
.json-response { padding: 1.25rem; overflow-x: auto; background: #f8f9fa; color: #212529; font-size: 0.9rem; line-height: 1.55; min-height: 20rem; }
</style>
