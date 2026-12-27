import test from 'node:test';
import assert from 'node:assert/strict';
import { createPlacement } from '../skills/ads-audit/assets/templates/lifecycle.mjs';

test('denial, cooldown and disposal', async () => {
  let enabled = false, time = 0, disposed = 0;
  const p = createPlacement({ allowed: () => enabled, now: () => time, cooldownMs: 100,
    adapter: { load: async () => ({}), show: async () => {}, dispose: () => disposed++ } });
  assert.equal(await p.show({}), 'skipped');
  enabled = true;
  assert.equal(await p.show({}), 'shown');
  assert.equal(await p.show({}), 'skipped');
  time = 100;
  assert.equal(await p.show({}), 'shown');
  assert.equal(disposed, 2);
});

test('invalidate pending load', async () => {
  let finish, shown = false;
  const p = createPlacement({ allowed: () => true,
    adapter: { load: () => new Promise(r => finish = r),
      show: async () => { shown = true; }, dispose: () => {} } });
  const pending = p.show({});
  p.invalidate();
  finish({});
  assert.equal(await pending, 'skipped');
  assert.equal(shown, false);
});

test('no fill and errors do not leave placement busy', async () => {
  let attempt = 0;
  const p = createPlacement({ allowed: () => true,
    adapter: { load: async () => {
      if (++attempt === 1) return null;
      if (attempt === 2) throw new Error('offline');
      return {};
    }, show: async () => { throw new Error('show failed'); }, dispose() {} } });
  assert.equal(await p.show({}), 'no-fill');
  assert.equal(await p.show({}), 'error');
  assert.equal(await p.show({}), 'error');
  assert.equal(await p.show({}), 'error');
});

test('consent withdrawn while loading prevents display', async () => {
  let allowed = true, finish, shown = false;
  const p = createPlacement({ allowed: () => allowed,
    adapter: { load: () => new Promise(r => finish = r),
      show: async () => { shown = true; }, dispose() {} } });
  const pending = p.show({});
  allowed = false;
  finish({});
  assert.equal(await pending, 'skipped');
  assert.equal(shown, false);
});
