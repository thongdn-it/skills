import { defineConfig } from 'vite';
import { filterItems } from './shared/items.ts';

export default defineConfig({
  plugins: [{
    name: 'fixture-api',
    configureServer(server) {
      server.middlewares.use((req, res, next) => {
        const url = new URL(req.url ?? '/', 'http://localhost');
        if (url.pathname !== '/api/items') return next();
        res.setHeader('Content-Type', 'application/json');
        res.end(JSON.stringify(filterItems(url.searchParams.get('q') ?? '')));
      });
    },
  }],
  server: { fs: { allow: [process.cwd()] } },
});
