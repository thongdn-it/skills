// App-owned policy. Supply approved limits and current consent on every call.
export function canShow({ format, consent, foreground, route, launch,
  lastFullscreen, now, cooldownMs, sessionCount, sessionLimit, optedIn }) {
  if (!consent || !foreground || route === 'exam') return false;
  if (format === 'rewarded' && !optedIn) return false;
  if (format === 'app-open' && (launch === 'notification' || launch === 'cold')) return false;
  if (['interstitial', 'app-open', 'rewarded'].includes(format)) {
    return sessionCount < sessionLimit && now - lastFullscreen >= cooldownMs;
  }
  return ['banner', 'native'].includes(format);
}

// Persist receipt IDs with the reward transaction in the app's backend.
export function grantOnce(receipt, seen, grant) {
  if (!receipt || seen.has(receipt)) return false;
  seen.add(receipt);
  try { grant(receipt); } catch (error) { seen.delete(receipt); throw error; }
  return true;
}
