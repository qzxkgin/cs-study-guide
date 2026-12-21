import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [react()],
  server: {
    host: '127.0.0.1',
    port: 5173,
    watch: {
      // 编辑器原子写入会生成 .xxx.tmpdir 临时目录，chokidar 监听其上会 EBUSY 崩溃
      usePolling: true,
      interval: 300,
      ignored: ['**/node_modules/**', '**/.*.tmpdir/**', '**/*.tmp'],
    },
    proxy: {
      '/api': 'http://127.0.0.1:8000',
    },
  },
})
