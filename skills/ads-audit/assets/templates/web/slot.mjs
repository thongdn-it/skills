// One slot per container. The SDK callback must honor its AbortSignal.
const mounted = new WeakMap();

export function mountSlot(container, { load, allowed, reserveHeight = 250 }) {
  mounted.get(container)?.();
  if (!allowed()) return () => {};
  const slot = document.createElement('aside');
  slot.setAttribute('aria-label', 'Advertisement');
  slot.style.minHeight = `${reserveHeight}px`;
  container.append(slot);
  const controller = new AbortController();
  let active = true;
  let release = () => {};
  const cleanup = () => {
    if (!active) return;
    active = false;
    controller.abort();
    release();
    slot.remove();
    if (mounted.get(container) === cleanup) mounted.delete(container);
  };
  mounted.set(container, cleanup);
  Promise.resolve().then(() => {
    if (!active || !allowed()) { cleanup(); return; }
    return load(slot, controller.signal);
  }).then(dispose => {
    if (typeof dispose === 'function') {
      if (active && allowed()) release = dispose;
      else dispose();
    }
    if (!allowed() || !dispose) cleanup();
  }).catch(cleanup);
  return cleanup;
}
