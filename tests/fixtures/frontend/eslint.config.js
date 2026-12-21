import js from '@eslint/js';
import ts from 'typescript-eslint';

export default ts.config(
  { ignores: ['**/node_modules/**', '**/.next/**', '**/dist/**', '**/playwright-report/**', '**/test-results/**', '**/next-env.d.ts'] },
  js.configs.recommended,
  ...ts.configs.recommended,
);
