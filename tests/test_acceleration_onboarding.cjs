// Run: node tests/test_acceleration_onboarding.cjs (no dependencies, no sensors).
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const root = path.join(__dirname, '..');
const common = fs.readFileSync(path.join(root, 'src/lab-common.js'), 'utf8');
const page = fs.readFileSync(path.join(root, 'src/acceleration.html'), 'utf8');
const update = common.match(/  function setPlayIcon\(playing\) \{[\s\S]*?\n  \}/)[0];
const button = { children: [], title: '計測開始', attrs: {},
  set innerHTML(value) { this.icon = value; this.children = []; },
  appendChild(value) { this.children.push(value); },
  setAttribute(key, value) { this.attrs[key] = value; } };
const context = { cfg: { playLabels: { start: '開始', pause: '停止' } },
  playBtn: button, PLAY_SVG: 'play', PAUSE_SVG: 'pause',
  document: { createElement: () => ({}) } };
vm.createContext(context);
vm.runInContext(update, context);
for (const [running, icon, label] of [[false, 'play', '開始'], [true, 'pause', '停止'], [false, 'play', '開始']]) {
  context.setPlayIcon(running);
  assert.equal(button.icon, icon);
  assert.equal(button.children.length, 1);
  assert.equal(button.children[0].textContent, label);
  assert.equal(button.attrs['aria-label'], label);
  assert.equal(button.title, label);
}
context.cfg = {};
context.setPlayIcon(true);
assert.equal(button.icon, 'pause');
assert.equal(button.children.length, 0); // Other pages keep their existing icon UI.
let config;
const tourScript = page.match(/createOnboardingTour\(\{[\s\S]*?\n\}\);/)[0];
vm.runInNewContext(tourScript, { createOnboardingTour: value => { config = value; } });
assert.equal(config.key, 'phylab-acc-tour-seen');
assert.equal(config.steps.length, 3);
assert.equal(config.steps[0].element, '#playBtn');
assert.equal(config.steps.at(-1).element, '#missionBtn');
assert.match(config.steps.at(-1).popover.description, /開始/);
assert.ok(config.steps.every(step => [...step.popover.description].length <= 20));
const tour = fs.readFileSync(path.join(root, 'src/tour.js'), 'utf8');
assert.match(tour, /onDestroyed:[\s\S]*localStorage.setItem/);
assert.doesNotMatch(tourScript, /requestPermission|\.click\(|lab\./);
assert.match(page, /playLabels: \{ start: '開始', pause: '停止' \}/);
const generated = fs.readFileSync(path.join(root, 'acceleration.html'), 'utf8');
assert.ok(generated.includes(update));
assert.ok(generated.includes(tourScript));
console.log('PASS: start/pause/resume labels, icon-only compatibility, three-step onboarding, tutorial route, generated output');
