<template>
  <div class="container py-4 py-md-5 weather-page">
    <div class="row justify-content-center">
      <div class="col-12 col-lg-9 col-xl-8">
        <div class="weather-header text-center mb-4">
          <p class="text-uppercase text-primary fw-semibold small mb-2">External API service</p>
          <h1 class="display-6 fw-bold mb-2">Weather Check</h1>
          <p class="text-muted mb-0">Search a city to see its current temperature in Celsius.</p>
        </div>

        <form class="search-panel card shadow-sm border-0 p-3 p-md-4" @submit.prevent="searchByCity">
          <label for="city" class="form-label fw-semibold">City name</label>
          <div class="input-group input-group-lg">
            <input
              id="city"
              v-model="city"
              type="search"
              class="form-control"
              placeholder="e.g. Clayton, AU"
              autocomplete="address-level2"
              :disabled="loading"
            />
            <button class="btn btn-primary px-4" type="submit" :disabled="loading || !city.trim()">
              <span v-if="loading" class="spinner-border spinner-border-sm me-2" aria-hidden="true"></span>
              {{ loading ? 'Searching...' : 'Search' }}
            </button>
          </div>
        </form>

        <div v-if="errorMessage" class="alert alert-danger mt-3" role="alert">
          {{ errorMessage }}
        </div>

        <section v-if="weatherData" class="weather-result card shadow-sm border-0 mt-4" aria-live="polite">
          <div class="card-body p-4 p-md-5">
            <div class="d-flex flex-column flex-sm-row align-items-center justify-content-between gap-3">
              <div>
                <p class="text-muted mb-1">Current weather</p>
                <h2 class="h3 mb-1">{{ weatherData.name }}, {{ weatherData.country }}</h2>
                <p class="text-capitalize text-muted mb-0">{{ weatherData.description }}</p>
              </div>
              <img
                class="weather-icon"
                :src="weatherData.iconUrl"
                :alt="`${weatherData.description} weather icon`"
                width="100"
                height="100"
              />
            </div>

            <div class="temperature-row d-flex align-items-baseline gap-2 mt-4">
              <span class="temperature">{{ weatherData.temperature }}</span>
              <span class="unit">°C</span>
            </div>

            <div class="row g-3 mt-3 weather-details">
              <div class="col-6 col-md-3"><span>Feels like</span><strong>{{ weatherData.feelsLike }} °C</strong></div>
              <div class="col-6 col-md-3"><span>Humidity</span><strong>{{ weatherData.humidity }}%</strong></div>
              <div class="col-6 col-md-3"><span>Wind speed</span><strong>{{ weatherData.windSpeed }} km/h</strong></div>
              <div class="col-6 col-md-3"><span>Data source</span><strong>{{ weatherData.source }}</strong></div>
            </div>
          </div>
        </section>

        <p v-else-if="!loading && !errorMessage" class="text-center text-muted mt-4">
          Enter a city name to load current weather data.
        </p>
      </div>
    </div>
  </div>
</template>

<script setup>
import axios from 'axios'
import { ref } from 'vue'

const city = ref('Clayton, AU')
const loading = ref(false)
const errorMessage = ref('')
const weatherData = ref(null)

const OPENWEATHER_KEY = import.meta.env.VITE_OPENWEATHER_API_KEY

const iconForOpenMeteoCode = (code, isDay = 1) => {
  if (code === 0) return isDay ? '01d' : '01n'
  if ([1, 2].includes(code)) return isDay ? '02d' : '02n'
  if (code === 3) return '04d'
  if ([45, 48].includes(code)) return '50d'
  if ([51, 53, 55, 56, 57].includes(code)) return '09d'
  if ([61, 63, 65, 66, 67, 80, 81, 82].includes(code)) return '10d'
  if ([71, 73, 75, 77, 85, 86].includes(code)) return '13d'
  if ([95, 96, 99].includes(code)) return '11d'
  return '03d'
}

const descriptionForOpenMeteoCode = (code) => {
  const descriptions = {
    0: 'clear sky', 1: 'mainly clear', 2: 'partly cloudy', 3: 'overcast',
    45: 'fog', 48: 'depositing rime fog', 51: 'light drizzle', 53: 'moderate drizzle',
    55: 'dense drizzle', 56: 'freezing drizzle', 57: 'dense freezing drizzle',
    61: 'slight rain', 63: 'moderate rain', 65: 'heavy rain', 66: 'freezing rain',
    67: 'heavy freezing rain', 71: 'slight snow', 73: 'moderate snow', 75: 'heavy snow',
    77: 'snow grains', 80: 'slight rain showers', 81: 'moderate rain showers',
    82: 'violent rain showers', 85: 'slight snow showers', 86: 'heavy snow showers',
    95: 'thunderstorm', 96: 'thunderstorm with hail', 99: 'thunderstorm with heavy hail'
  }
  return descriptions[code] || 'current conditions'
}

async function searchOpenWeather(cityName) {
  const response = await axios.get('https://api.openweathermap.org/data/2.5/weather', {
    params: { q: cityName, units: 'metric', appid: OPENWEATHER_KEY }
  })
  const data = response.data
  const icon = data.weather?.[0]?.icon || '01d'
  return {
    name: data.name,
    country: data.sys?.country || '',
    description: data.weather?.[0]?.description || 'current conditions',
    temperature: Math.round(data.main.temp * 10) / 10,
    feelsLike: Math.round(data.main.feels_like * 10) / 10,
    humidity: data.main.humidity,
    windSpeed: Math.round((data.wind?.speed || 0) * 3.6 * 10) / 10,
    iconUrl: `https://openweathermap.org/img/wn/${icon}@2x.png`,
    source: 'OpenWeatherMap'
  }
}

async function searchOpenMeteo(cityName) {
  const [requestedName, requestedCountry] = cityName.split(',').map((part) => part.trim())
  const locationResponse = await axios.get('https://geocoding-api.open-meteo.com/v1/search', {
    params: {
      name: requestedName,
      count: 10,
      language: 'en',
      format: 'json',
      ...(requestedCountry ? { countryCode: requestedCountry.toUpperCase() } : {})
    }
  })
  const locations = locationResponse.data.results || []
  const location = locations.find((result) => {
    return requestedCountry && result.country_code?.toLowerCase() === requestedCountry.toLowerCase()
  }) || locations[0]
  if (!location) throw new Error('City not found')

  const weatherResponse = await axios.get('https://api.open-meteo.com/v1/forecast', {
    params: {
      latitude: location.latitude,
      longitude: location.longitude,
      current: 'temperature_2m,relative_humidity_2m,apparent_temperature,weather_code,wind_speed_10m,is_day',
      wind_speed_unit: 'kmh',
      timezone: 'auto'
    }
  })
  const current = weatherResponse.data.current
  const icon = iconForOpenMeteoCode(current.weather_code, current.is_day)
  return {
    name: location.name,
    country: location.country_code || location.country || '',
    description: descriptionForOpenMeteoCode(current.weather_code),
    temperature: Math.round(current.temperature_2m * 10) / 10,
    feelsLike: Math.round(current.apparent_temperature * 10) / 10,
    humidity: current.relative_humidity_2m,
    windSpeed: Math.round(current.wind_speed_10m * 10) / 10,
    iconUrl: `https://openweathermap.org/img/wn/${icon}@2x.png`,
    source: 'Open-Meteo'
  }
}

async function searchByCity() {
  const cityName = city.value.trim()
  if (!cityName) return
  loading.value = true
  errorMessage.value = ''
  weatherData.value = null

  try {
    weatherData.value = OPENWEATHER_KEY
      ? await searchOpenWeather(cityName)
      : await searchOpenMeteo(cityName)
  } catch (error) {
    const apiMessage = error.response?.data?.message
    errorMessage.value = apiMessage || 'Unable to load weather for that city. Please check the name and try again.'
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.weather-page { min-height: 70vh; }
.search-panel, .weather-result { border-radius: 0.75rem; }
.weather-icon { object-fit: contain; }
.temperature { font-size: clamp(3.5rem, 10vw, 5rem); line-height: 1; font-weight: 700; color: #0d6efd; }
.unit { font-size: 1.75rem; color: #6c757d; }
.weather-details { border-top: 1px solid #e9ecef; padding-top: 1rem; }
.weather-details div { display: flex; flex-direction: column; gap: 0.2rem; }
.weather-details span { color: #6c757d; font-size: 0.85rem; }
</style>
