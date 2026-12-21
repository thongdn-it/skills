import { defineConfig } from '@playwright/test';
export default defineConfig({
  testDir: './tests',
  testMatch: '**/*.spec.ts',
  use: { browserName: 'chromium', trace: 'retain-on-failure' },
  projects: [
    { name: 'react', use: { baseURL: 'http://127.0.0.1:4173' } },
    { name: 'next', use: { baseURL: 'http://127.0.0.1:4174' } },
  ],
  webServer: [
    { command: 'npm run dev:react', url: 'http://127.0.0.1:4173', reuseExistingServer: false, timeout: 120000 },
    { command: 'npm run dev:next', url: 'http://127.0.0.1:4174', reuseExistingServer: false, timeout: 120000 },
  ],
});
