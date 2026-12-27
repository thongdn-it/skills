// One controller per placement. Invalidate on consent, route or foreground changes.
export function createAdPlacement({ adapter, placement, allowed }) {
  let generation = 0, busy = false, cached = null, pending = null;
  const release = ad => { if (ad) adapter.dispose(ad); };
  function invalidate() {
    generation++;
    pending = null;
    const ad = cached;
    cached = null;
    release(ad);
  }
  function preload() {
    if (!allowed()) return Promise.resolve(false);
    if (cached) return Promise.resolve(true);
    if (pending) return pending;
    const current = generation;
    const task = Promise.resolve().then(() => {
      if (current !== generation || !allowed()) return null;
      return adapter.load(placement);
    }).then(ad => {
      if (current !== generation || !allowed()) { release(ad); return false; }
      cached = ad || null;
      return Boolean(cached);
    }).finally(() => { if (pending === task) pending = null; });
    pending = task;
    return task;
  }
  async function show(context, canShow, onError) {
    if (busy || !allowed() || !canShow(context)) return 'skipped';
    busy = true;
    const current = generation;
    let ad;
    try {
      const ready = await preload();
      if (current !== generation || !allowed() || !canShow(context)) {
        if (current === generation) invalidate();
        return 'skipped';
      }
      if (!ready) return 'no-fill';
      ad = cached;
      cached = null;
      if (!ad) return 'skipped';
      await adapter.show(ad, context);
      return 'shown';
    } catch (error) {
      onError?.(error);
      return 'error';
    } finally {
      try { release(ad); } finally { busy = false; }
    }
  }
  return { preload, show, invalidate, isReady: () => Boolean(cached) && allowed() };
}
