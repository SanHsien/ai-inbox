const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const html = fs.readFileSync(path.join(__dirname, '../assets/ai-video-workflow-advisor/index.html'), 'utf8');
const source = html.match(/<script id="rules">([\s\S]*?)<\/script>/)[1];
const { questions, routes, choose, readSettings } = vm.runInNewContext(
  source + '\n({questions, routes, choose, readSettings})', {URLSearchParams}
);

test('Every route is reachable and every field affects a decision', () => {
  let cases = [{}];
  for (const [key, , options] of questions) {
    cases = cases.flatMap(item => Object.keys(options).map(value => ({...item, [key]:value})));
  }
  assert.equal(cases.length, 96);
  const reached = new Set();
  for (const item of cases) {
    const [route, reason] = choose(item);
    assert.ok(reason && routes[route]);
    if (item.p === 'timeline') assert.equal(route, 'nle');
    assert.deepEqual({...readSettings(new URLSearchParams(item))}, item);
    reached.add(route);
  }
  assert.deepEqual(reached, new Set(['auto','ffmpeg','react','html','nle','hybrid']));
  for (const [key, , options] of questions) {
    assert.ok(cases.some(item => Object.keys(options).some(value =>
      choose({...item,[key]:value})[0] !== choose(item)[0])), key);
  }
});

test('Reject duplicate keys, inherited properties and markup', () => {
  assert.deepEqual({...readSettings('?t=mix&t=talk&f=constructor&n=__proto__&p=%3Csvg%3E')},
    {t:'talk', f:'editor', n:'one', p:'video'});
});
