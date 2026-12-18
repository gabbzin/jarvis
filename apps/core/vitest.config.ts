import swc from 'unplugin-swc';
import { defineConfig } from 'vitest/config';

// SWC compila os decorators do Nest (com metadata) nos testes.
export default defineConfig({
  test: {
    include: ['src/**/*.test.ts', 'test/**/*.test.ts'],
  },
  plugins: [swc.vite({ module: { type: 'es6' } })],
});
