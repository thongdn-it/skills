export type Item = { id: number; name: string };
export const items: Item[] = [
  { id: 1, name: 'Apple' }, { id: 2, name: 'Pear' }, { id: 3, name: 'Apricot' },
];

export function filterItems(query: string): Item[] {
  const term = query.trim().toLowerCase();
  return items.filter(item => item.name.toLowerCase().includes(term));
}

export function parseItems(value: unknown): Item[] {
  if (!Array.isArray(value) || !value.every((item: unknown) =>
    typeof item === 'object' && item !== null &&
    'id' in item && typeof item.id === 'number' &&
    'name' in item && typeof item.name === 'string'
  )) throw new Error('Invalid item response');
  return value as Item[];
}

export async function fetchItems(query: string, signal?: AbortSignal): Promise<Item[]> {
  const response = await fetch('/api/items?q=' + encodeURIComponent(query), { signal });
  if (!response.ok) throw new Error('Request failed');
  return parseItems(await response.json());
}
