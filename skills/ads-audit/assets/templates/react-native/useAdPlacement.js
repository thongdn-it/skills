import { useCallback, useEffect, useMemo, useRef, useState } from 'react';
import { createAdPlacement } from './placementController.mjs';

// Keep adapter and allowed stable. Change allowed on consent/route changes.
export function useAdPlacement({ adapter, allowed, placement, active }) {
  const controller = useMemo(() => createAdPlacement({
    adapter, placement, allowed: () => active && allowed()
  }), [adapter, placement, allowed, active]);
  const [ready, setReady] = useState(false);
  const mounted = useRef(false);
  const current = useRef(controller);
  current.current = controller;
  useEffect(() => {
    mounted.current = true;
    setReady(false);
    let live = true;
    if (active) controller.preload().then(value => { if (live) setReady(value); }).catch(() => {});
    return () => { live = false; mounted.current = false; controller.invalidate(); };
  }, [controller, active]);
  const show = useCallback(async (context, canShow, onError) => {
    const result = await controller.show(context, canShow, onError);
    if (mounted.current && current.current === controller) setReady(controller.isReady());
    return result;
  }, [controller]);
  return { ready, show, invalidate: controller.invalidate };
}

// For non-hook callers retain a controller and invalidate it when eligibility changes.
export { createAdPlacement };

export async function showPlacement({ controller, context, canShow, onError }) {
  return controller.show(context, canShow, onError);
}
