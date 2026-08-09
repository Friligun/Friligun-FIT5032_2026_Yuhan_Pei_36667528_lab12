import { fileURLToPath, URL } from 'node:url'

import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import vueDevTools from 'vite-plugin-vue-devtools'

// https://vitejs.dev/config/
const repositoryBase = '/Friligun-FIT5032_2026_Yuhan_Pei_36667528_lab12/'

export default defineConfig(({ mode }) => ({
  // GitHub Pages hosts this project under the repository name, while local
  // development and Cloudflare use the site root.
  base: mode === 'production' ? repositoryBase : '/',
  plugins: [vue(), vueDevTools()],
  resolve: {
    alias: {
      '@': fileURLToPath(new URL('./src', import.meta.url))
    }
  }
}))
