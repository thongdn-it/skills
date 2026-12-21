import { filterItems } from '../../shared/items';

export function onRequestGet(context: { request: Request; env: { FIXTURE_ENABLED?: string } }) {
  if (context.env.FIXTURE_ENABLED !== 'true') {
    return Response.json({ error: 'Fixture configuration missing' }, { status: 503 });
  }
  const query = new URL(context.request.url).searchParams.get('q') ?? '';
  return Response.json(filterItems(query), { headers: { 'Cache-Control': 'no-store' } });
}
