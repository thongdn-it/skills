import test from 'node:test';
import assert from 'node:assert/strict';
import { canShow, grantOnce } from '../skills/ads-audit/assets/templates/react-native/placementPolicy.js';

test('protect task and notification launches', () => {
  const state = { consent: true, foreground: true, route: 'home', launch: 'notification',
    now: 1000, lastFullscreen: 0, cooldownMs: 100, sessionCount: 0, sessionLimit: 2 };
  assert.equal(canShow({ ...state, format: 'app-open' }), false);
  assert.equal(canShow({ ...state, format: 'interstitial', route: 'exam' }), false);
  assert.equal(canShow({ ...state, format: 'rewarded', optedIn: false }), false);
  assert.equal(canShow({ ...state, format: 'banner' }), true);
});
test('reward receipt is applied once', () => {
  const seen = new Set();
  let count = 0;
  grantOnce('receipt', seen, () => count++);
  grantOnce('receipt', seen, () => count++);
  assert.equal(count, 1);
});
