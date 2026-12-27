import test from 'node:test';
import assert from 'node:assert/strict';
import { mountSlot } from '../skills/ads-audit/assets/templates/web/slot.mjs';

test('slot cleans up after navigation', async () => {
  let removed = false, released = false;
  globalThis.document = { createElement: () => ({
    style: {}, setAttribute() {}, remove() { removed = true; }
  }) };
  const cleanup = mountSlot({ append() {} }, {
    allowed: () => true, load: async () => () => { released = true; }
  });
  await new Promise(resolve => setTimeout(resolve, 0));
  cleanup();
  assert.equal(removed, true);
  assert.equal(released, true);
  delete globalThis.document;
});

test('denied slot does not load', () => {
  let loaded = false;
  const cleanup = mountSlot({}, { allowed: () => false, load: () => { loaded = true; } });
  cleanup();
  assert.equal(loaded, false);
});

test('replacing a slot aborts its pending load', async () => {
  let signal, finish, disposed = false, removed = 0;
  globalThis.document = { createElement: () => ({
    style: {}, setAttribute() {}, remove() { removed++; }
  }) };
  const container = { append() {} };
  mountSlot(container, { allowed: () => true, load: (_, s) => {
    signal = s; return new Promise(resolve => { finish = resolve; });
  } });
  await new Promise(resolve => setTimeout(resolve, 0));
  const cleanup = mountSlot(container, { allowed: () => false, load: () => {} });
  assert.equal(signal.aborted, true);
  finish(() => { disposed = true; });
  await new Promise(resolve => setTimeout(resolve, 0));
  assert.equal(disposed, true);
  assert.equal(removed, 1);
  cleanup();
  delete globalThis.document;
});

test('throwing release still removes the slot and clears its registration', async () => {
  let removed = 0;
  globalThis.document = { createElement: () => ({
    style: {}, setAttribute() {}, remove() { removed++; }
  }) };
  const container = { append() {} };
  const cleanup = mountSlot(container, { allowed: () => true,
    load: async () => () => { throw Error('release failed'); } });
  await new Promise(resolve => setTimeout(resolve, 0));
  assert.throws(cleanup, /release failed/);
  assert.equal(removed, 1);
  const next = mountSlot(container, { allowed: () => true, load: async () => ({}) });
  await new Promise(resolve => setTimeout(resolve, 0));
  assert.equal(removed, 2);
  next();
  delete globalThis.document;
});
