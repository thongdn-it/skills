import { useEffect, useRef, useState } from 'react';

// Adapter is supplied by the app and owns SDK-specific callbacks.
export function useAdPlacement({ adapter, allowed, placement, active }) {
  const pending = useRef(0);
  const [ready, setReady] = useState(false);
  useEffect(() => {
    const generation = ++pending.current;
    let ad;
    setReady(false);
    if (active && allowed()) {
      Promise.resolve(adapter.load(placement)).then(result => {
        if (generation !== pending.current || !allowed()) {
          if (result) adapter.dispose(result);
          return;
        }
        ad = result;
        setReady(Boolean(ad));
      }).catch(() => {});
    }
    return () => {
      pending.current++;
      if (ad) adapter.dispose(ad);
    };
  }, [adapter, allowed, placement, active]);
  return ready;
}

// SDK-specific render and show remain in the adapter. Show full-screen formats
// only at approved transitions; use placementPolicy before each show.
export async function showPlacement({ adapter, placement, context, canShow, onError }) {
  if (!canShow(context)) return 'skipped';
  let ad;
  try {
    ad = await adapter.load(placement);
    if (!ad) return 'no-fill';
    if (!canShow(context)) return 'skipped';
    await adapter.show(ad, context);
    return 'shown';
  } catch (error) {
    onError?.(error);
    return 'error';
  } finally {
    if (ad) adapter.dispose(ad);
  }
}
