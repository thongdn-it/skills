import test from 'node:test';
import assert from 'node:assert/strict';
import { createAdPlacement } from '../skills/ads-audit/assets/templates/react-native/placementController.mjs';

test('preloaded ad is shown once without a second load', async () => {
  let loads = 0, shows = 0, disposals = 0;
  const ad = {};
  const controller = createAdPlacement({ placement: 'test', allowed: () => true,
    adapter: { load: async () => { loads++; return ad; },
      show: async value => { assert.equal(value, ad); shows++; },
      dispose: value => { assert.equal(value, ad); disposals++; } } });
  assert.equal(await controller.preload(), true);
  assert.equal(await controller.show({}, () => true), 'shown');
  controller.invalidate();
  assert.deepEqual([loads, shows, disposals], [1, 1, 1]);
});

test('double taps and invalidated in-flight loads cannot show', async () => {
  let finish, allowed = true, shows = 0, disposals = 0;
  const controller = createAdPlacement({ placement: 'test', allowed: () => allowed,
    adapter: { load: () => new Promise(resolve => { finish = resolve; }),
      show: async () => { shows++; }, dispose: () => { disposals++; } } });
  const first = controller.show({}, () => true);
  await Promise.resolve();
  assert.equal(await controller.show({}, () => true), 'skipped');
  allowed = false;
  controller.invalidate();
  finish({});
  assert.equal(await first, 'skipped');
  assert.deepEqual([shows, disposals], [0, 1]);
});

test('show rechecks eligibility and releases after errors', async () => {
  let eligible = true, disposals = 0;
  const controller = createAdPlacement({ placement: 'test', allowed: () => true,
    adapter: { load: async () => ({}), show: async () => { throw Error('failed'); },
      dispose: () => { disposals++; } } });
  await controller.preload();
  eligible = false;
  assert.equal(await controller.show({}, () => eligible), 'skipped');
  eligible = true;
  assert.equal(await controller.show({}, () => eligible), 'error');
  assert.equal(await controller.show({}, () => eligible), 'error');
  assert.equal(disposals, 2);
});
