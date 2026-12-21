import { afterAll, afterEach, beforeAll, describe, expect, it, vi } from 'vitest';
import { http, HttpResponse } from 'msw';
import { setupServer } from 'msw/node';
import { fetchItems, filterItems, parseItems } from '../shared/items';

const server = setupServer(
  http.get('http://localhost/api/items', ({ request }) =>
    HttpResponse.json(filterItems(new URL(request.url).searchParams.get('q') ?? ''))),
);
const nativeFetch = globalThis.fetch;
beforeAll(() => {
  server.listen();
  const intercepted = globalThis.fetch;
  vi.stubGlobal('fetch', (input: RequestInfo | URL, init?: RequestInit) =>
    intercepted(typeof input === 'string' ? new URL(input, 'http://localhost') : input, init));
});
afterEach(() => server.resetHandlers());
afterAll(() => { server.close(); vi.unstubAllGlobals(); globalThis.fetch = nativeFetch; });

describe('filter and API', () => {
  it('handles empty, trimmed, mixed case and unmatched input', () => {
    expect(filterItems('')).toHaveLength(3);
    expect(filterItems('  APp  ').map(i => i.name)).toEqual(['Apple']);
    expect(filterItems('missing')).toEqual([]);
  });
  it('loads filtered data through the API', async () => {
    await expect(fetchItems('pear')).resolves.toEqual([{ id: 2, name: 'Pear' }]);
  });
  it('reports failure and succeeds on retry', async () => {
    server.use(http.get('http://localhost/api/items', () => new HttpResponse(null, { status: 503 })));
    await expect(fetchItems('apple')).rejects.toThrow('Request failed');
    server.resetHandlers();
    await expect(fetchItems('apple')).resolves.toHaveLength(1);
  });
  it('rejects malformed responses', () => {
    expect(() => parseItems([{ id: '1', name: 'Apple' }])).toThrow();
    expect(() => parseItems(null)).toThrow();
  });
});
