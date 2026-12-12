// Offline checks for docs/app.js helpers. Run: node tests/test_app.js
const fs = require('fs'), vm = require('vm'), assert = require('assert');
const el = () => ({innerHTML: '', textContent: ''});
const ctx = {document: {querySelector: el, querySelectorAll: () => []}, fetch: () => Promise.reject(new Error('offline')),
  localStorage: {getItem: () => null, setItem() {}}, location: {hash: ''}, window: {addEventListener() {}}, console};
vm.createContext(ctx);
vm.runInContext(fs.readFileSync(__dirname + '/../docs/app.js', 'utf8') +
  '\nglobalThis.T = {rankHits, callIds, docsNote, kindNote, set: (c, l) => { C = c; L = l; }};', ctx);
const {T} = ctx;
const prof = {'apac.x.new': {from: ['ap-northeast-2'], scope: 'apac', to: ['ap-northeast-1', 'ap-northeast-2', 'ap-south-1'],
  to_by_from: {'ap-northeast-2': ['ap-northeast-1', 'ap-northeast-2']}}};
const ms = {
  'x.old': {id: 'x.old', name: 'Sonnet old', status: 'LEGACY', released: '2026-01-01', regions: {'ap-northeast-2': ['ON_DEMAND']}},
  'x.far': {id: 'x.far', name: 'Sonnet far', status: 'ACTIVE', released: '2026-11-01', regions: {'us-east-1': ['ON_DEMAND']}},
  'x.mid': {id: 'x.mid', name: 'Sonnet mid', status: 'ACTIVE', released: '2026-06-01', regions: {'ap-northeast-2': ['ON_DEMAND']}},
  'x.new': {id: 'x.new', name: 'Sonnet new', status: 'ACTIVE', released: '2026-10-01', regions: {}, profiles: ['apac.x.new']},
};
T.set({models: ms, profiles: prof, regions: ['ap-northeast-2', 'us-east-1']}, {'x.mid': [{regions: ['ap-northeast-2'], legacy: '2026-10-27', eol: '2027-04-27'}]});
assert.deepStrictEqual(T.rankHits(Object.values(ms), 'ap-northeast-2').map(m => m.id), ['x.new', 'x.far', 'x.mid', 'x.old']);
const ids = T.callIds(ms['x.new'], 'ap-northeast-2');
assert.deepStrictEqual(ids[0].to, ['ap-northeast-1', 'ap-northeast-2']);
assert.match(T.kindNote(ids[0]), /stays inside ap-northeast-1, ap-northeast-2\./);
assert.match(T.docsNote(ms['x.mid'], 'ap-northeast-2'), /Legacy in ap-northeast-2 since 2026-10-27.*API still reports it as active/);
assert.strictEqual(T.docsNote(ms['x.mid'], 'us-east-1'), '');
assert.strictEqual(T.docsNote({...ms['x.mid'], status: 'LEGACY', eol: '2027-04-27T08:00:00Z'}, 'ap-northeast-2'), '');
console.log('app.js: ok');
