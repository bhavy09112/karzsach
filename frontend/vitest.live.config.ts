import { defineConfig } from 'vitest/config';

// Live contract test against a running backend: VITE_API_BASE=http://localhost:8000 npm run test:live
export default defineConfig({
  test: {
    include: ['src/**/*.live.test.ts'],
    environment: 'node',
    testTimeout: 30000,
  },
});
