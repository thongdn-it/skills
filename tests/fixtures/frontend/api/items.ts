import type { IncomingMessage, ServerResponse } from 'node:http';
import { filterItems } from '../shared/items';

export default function handler(request: IncomingMessage, response: ServerResponse) {
  response.setHeader('Content-Type', 'application/json');
  response.setHeader('Cache-Control', 'no-store');
  if (process.env.FIXTURE_ENABLED !== 'true') {
    response.statusCode = 503;
    response.end(JSON.stringify({ error: 'Fixture configuration missing' }));
    return;
  }
  const query = new URL(request.url ?? '/', 'http://localhost').searchParams.get('q') ?? '';
  response.end(JSON.stringify(filterItems(query)));
}
