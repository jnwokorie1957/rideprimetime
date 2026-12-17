const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const { test } = require('node:test');

function planner() {
  const elements = {};
  const document = { getElementById: id => elements[id] ??= {
    addEventListener(type, handler) { this[type] = handler; },
    focus() { this.focused = true; },
    setAttribute(key, value) { this[key] = value; },
    validity: { valid: true }, value: '', step: id.endsWith('-count') ? '1' : '0.01',
  } };
  document.getElementById('round-count').value = '1';
  document.getElementById('single-count').value = '0';
  vm.runInNewContext(fs.readFileSync('public/assets/ride-cost.js', 'utf8'), { document });
  return elements;
}

test('Shows a total only when every requested ride type has a quote', () => {
  const ui = planner();
  assert.equal(ui['ride-budget'].hidden, false);
  assert.equal(ui['round-price'].value, '');
  ui['round-count'].value = '2';
  ui['single-count'].value = '1';
  ui['round-price'].value = '100.25';
  ui['ride-budget'].input();
  assert.equal(ui['ride-count'].textContent, '5 one-way rides in total');
  assert.doesNotMatch(ui['ride-total'].textContent, /\$/);
  ui['single-price'].value = '50.50';
  ui['ride-budget'].input();
  assert.match(ui['ride-total'].textContent, /\$251\.00\b/);
  ui['round-count'].value = '0';
  ui['ride-budget'].input();
  assert.equal(ui['ride-count'].textContent, '1 one-way ride in total');
  assert.match(ui['ride-total'].textContent, /\$50\.50\b/);
  ui['single-count'].value = '0';
  ui['ride-budget'].input();
  assert.doesNotMatch(ui['ride-total'].textContent, /\$/);
});

test('Hides invalid totals, resets prices and restores keyboard focus', () => {
  const ui = planner();
  ui['single-count'].validity.valid = false;
  ui['round-price'].value = '20.05';
  ui['single-price'].value = '13.99';
  ui['ride-budget'].input();
  assert.equal(ui['single-count']['aria-invalid'], 'true');
  assert.equal(ui['ride-count'].textContent, 'Check your entries');
  ui['single-count'].validity.valid = true;
  ui['reset-rides'].click();
  assert.equal(ui['single-count']['aria-invalid'], 'false');
  assert.equal(ui['round-price'].value + ui['single-price'].value, '');
  assert.equal(ui['round-count'].focused, true);
  assert.equal(ui['ride-count'].textContent, '2 one-way rides in total');
});
