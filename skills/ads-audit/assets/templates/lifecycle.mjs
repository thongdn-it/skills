// Reference contract. Integrate network-specific consent and SDK handling.
export function createPlacement({ allowed, adapter, now = Date.now, cooldownMs = 0 }) {
  let lastShown = -Infinity;
  let busy = false;
  let generation = 0;
  return {
    invalidate() { generation++; },
    async show(context) {
      if (busy || !allowed(context) || now() - lastShown < cooldownMs) return "skipped";
      busy = true;
      const current = generation;
      let ad;
      try {
        ad = await adapter.load(context);
        if (!ad) return "no-fill";
        if (current !== generation || !allowed(context)) return "skipped";
        await adapter.show(ad, context);
        lastShown = now();
        return "shown";
      } catch {
        return "error";
      } finally {
        try { if (ad) adapter.dispose(ad); } finally { busy = false; }
      }
    }
  };
}
