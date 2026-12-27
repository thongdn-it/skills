// Mount only after the caller has checked consent and route eligibility.
export function mountSlot(container, { load, allowed, reserveHeight = 250 }) {
  if (!allowed()) return () => {};
  const slot = document.createElement('aside');
  slot.setAttribute('aria-label', 'Advertisement');
  slot.style.minHeight = `${reserveHeight}px`;
  container.append(slot);
  let active = true;
  Promise.resolve().then(() => {
    if (active && allowed()) return load(slot);
  }).then(cleanup => {
    if (typeof cleanup === 'function') {
      if (active && allowed()) release = cleanup;
      else cleanup();
    }
    if (!allowed()) slot.remove();
  }).catch(() => slot.remove());
  let release = () => {};
  return () => { active = false; release(); slot.remove(); };
}
