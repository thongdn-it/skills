import { filterItems } from '../../../../../shared/items';
export function GET(request: Request) {
  const query = new URL(request.url).searchParams.get('q') ?? '';
  return Response.json(filterItems(query), { headers: { 'Cache-Control': 'no-store' } });
}
