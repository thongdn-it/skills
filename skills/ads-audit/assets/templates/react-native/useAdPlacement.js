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
