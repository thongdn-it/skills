import { filterItems } from '../shared/items';

type Env = {
  ASSETS: { fetch(request: Request): Promise<Response> };
  FIXTURE_ENABLED?: string;
};

export default {
  async fetch(request: Request, env: Env): Promise<Response> {
    const url = new URL(request.url);
    if (url.pathname === '/api/items') {
      if (env.FIXTURE_ENABLED !== 'true') {
        return Response.json({ error: 'Fixture configuration missing' }, { status: 503 });
      }
      return Response.json(filterItems(url.searchParams.get('q') ?? ''), {
        headers: { 'Cache-Control': 'no-store' },
      });
    }
    return env.ASSETS.fetch(request);
  },
};
