// Exercise the local fixture handlers with a simulated DOM, not a real browser.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const test = require('node:test');
const vm = require('node:vm');

const html = fs.readFileSync(path.join(__dirname, 'fixtures/interaction/index.html'), 'utf8');
const matches = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)];
assert.equal(matches.length, 1);

function fixture() {
  let shifted = false;
  const ids = ['fake-close', 'real-close', 'slot', 'close-result', 'shift', 'shift-space',
    'shift-target', 'shift-result', 'redirect', 'redirect-result', 'open-dialog',
    'interruption', 'dismiss-dialog', 'primary', 'task-result', 'free', 'pro',
    'tier-ad', 'tier-result'];
  const elements = Object.fromEntries(ids.map(id => [id, {
    hidden: false, textContent: '', handlers: {}, open: false,
    addEventListener(type, callback) { this.handlers[type] = callback; },
    click() { assert.equal(typeof this.handlers.click, 'function'); this.handlers.click(); },
    classList: { add(name) { assert.equal(name, 'active'); shifted = true; } },
    getBoundingClientRect() { return { top: shifted ? 180 : 100 }; },
    showModal() { this.open = true; },
    close() { this.open = false; },
  }]));
  const document = { getElementById(id) { assert.ok(elements[id], `Unknown fixture element: ${id}`); return elements[id]; } };
  vm.runInNewContext(matches[0][1], { document });
  return elements;
}

test('fake close keeps placeholder; actual close hides it', () => {
  const e = fixture();
  e['fake-close'].click();
  assert.equal(e.slot.hidden, false);
  assert.match(e['close-result'].textContent, /remains visible/);
  e['real-close'].click();
  assert.equal(e.slot.hidden, true);
});

test('inserting slot reports simulated target movement', () => {
  const e = fixture();
  e.shift.click();
  assert.equal(e['shift-result'].textContent, 'Target moved 80 pixels');
});

test('redirect handler records a simulated event without navigation APIs', () => {
  const e = fixture();
  e.redirect.click();
  assert.equal(e['redirect-result'].textContent, 'Redirect simulated: no destination opened');
});

test('interruption opens and closes in the simulated DOM', () => {
  const e = fixture();
  e['open-dialog'].click();
  assert.equal(e.interruption.open, true);
  e['dismiss-dialog'].click();
  assert.equal(e.interruption.open, false);
  e.primary.click();
  assert.equal(e['task-result'].textContent, 'Synthetic task completed');
});

test('Pro hides the placeholder and Free restores it', () => {
  const e = fixture();
  e.pro.click();
  assert.equal(e['tier-ad'].hidden, true);
  assert.equal(e['tier-result'].textContent, 'Pro: placeholder hidden');
  e.free.click();
  assert.equal(e['tier-ad'].hidden, false);
  assert.equal(e['tier-result'].textContent, 'Free: placeholder visible');
});
