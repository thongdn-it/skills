'use client';
import { useEffect, useState } from 'react';
import { fetchItems, type Item } from './items';
import './style.css';

export function FilterPanel() {
  const [query, setQuery] = useState('');
  const [attempt, retry] = useState(0);
  const [state, setState] = useState<
    { kind: 'loading' } | { kind: 'error' } | { kind: 'ready'; items: Item[] }
  >({ kind: 'loading' });

  useEffect(() => {
    const controller = new AbortController();
    let current = true;
    setState({ kind: 'loading' });
    fetchItems(query, controller.signal).then(
      items => { if (current) setState({ kind: 'ready', items }); },
      () => { if (current) setState({ kind: 'error' }); },
    );
    return () => { current = false; controller.abort(); };
  }, [query, attempt]);

  return <main>
    <h1>Fruit directory</h1>
    <label htmlFor="filter">Filter fruit</label>
    <input id="filter" value={query} onChange={event => {
      setState({ kind: 'loading' }); setQuery(event.target.value);
    }} />
    <section aria-label="Results" aria-live="polite" aria-busy={state.kind === 'loading'}>
      {state.kind === 'loading' && <p>Loading…</p>}
      {state.kind === 'error' && <><p role="alert">Could not load fruit.</p>
        <button onClick={() => retry(n => n + 1)}>Retry</button></>}
      {state.kind === 'ready' && (state.items.length
        ? <ul>{state.items.map(item => <li key={item.id}>{item.name}</li>)}</ul>
        : <p>No results</p>)}
    </section>
  </main>;
}
