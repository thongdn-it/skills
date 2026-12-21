import { filterItems } from '../../../../../shared/items';
import { hasRequiredConfig } from '../../../../../shared/config';

export const dynamic = 'force-dynamic';
export function GET(request: Request) {
  if (!hasRequiredConfig()) {
    return Response.json({ error: 'Fixture configuration missing' }, { status: 503 });
  }
  const query = new URL(request.url).searchParams.get('q') ?? '';
  return Response.json(filterItems(query), { headers: { 'Cache-Control': 'no-store' } });
}
