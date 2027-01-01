// Offline checks for docs/app.js helpers. Run: node tests/test_app.js
const fs = require('fs'), vm = require('vm'), assert = require('assert');
const el = () => ({innerHTML: '', textContent: ''});
const ctx = {document: {querySelector: el, querySelectorAll: () => []}, fetch: () => Promise.reject(new Error('offline')),
  localStorage: {getItem: () => null, setItem() {}}, location: {hash: ''}, window: {addEventListener() {}}, console};
ctx.URLSearchParams = URLSearchParams;
vm.createContext(ctx);
vm.runInContext(fs.readFileSync(__dirname + '/../docs/app.js', 'utf8') +
  '\nglobalThis.T = {rankHits, callIds, docsNote, kindNote, lifeIn, lifeGroups, isLegacy, quotaText, buildHash, cleanBoard, boardRows, set: (c, l, q) => { C = c; L = l; Q = q || {}; }};', ctx);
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

// end dates are per region: announced in one region, open in another, API date only as the fallback
const eq = (a, b) => assert.deepStrictEqual(JSON.parse(JSON.stringify(a)), b);
const two = {id: 'x.two', name: 'Two', provider: 'X', status: 'ACTIVE', regions: {'ap-northeast-2': ['ON_DEMAND'], 'us-east-1': ['ON_DEMAND']}};
const api = {...two, id: 'x.api', status: 'LEGACY', legacy: '2026-01-01T00:00:00Z', eol: '2099-07-01T00:00:00Z'};
T.set({models: {'x.two': two, 'x.api': api}, profiles: {}, regions: ['ap-northeast-2', 'us-east-1']},
  {'x.two': [{regions: ['ap-northeast-2', 'us-gov-west-1'], legacy: '2026-01-01', extended: null, eol: '2099-01-01'}]},
  {'x.two': {'us-east-1': {in: {tpm: 2500000, rpm: 500}, global: {tpm: 10000000}}}});
assert.strictEqual(T.lifeIn(two, 'us-east-1'), null);
assert.strictEqual(T.lifeIn(two, 'ap-northeast-2').eol, '2099-01-01');
eq(T.lifeGroups(two), {groups: [{legacy: '2026-01-01', extended: null, eol: '2099-01-01', src: 'AWS docs, API still says active', regions: ['ap-northeast-2']}], open: ['us-east-1']});
eq(T.lifeGroups(api).groups.map(g => [g.eol, g.src, g.regions]), [['2099-07-01', 'API', ['ap-northeast-2', 'us-east-1']]]);
assert.strictEqual(T.isLegacy({legacy: '2099-01-01', eol: '2099-09-01'}), false);
// quotas follow the call path of the ID shown
eq(T.quotaText(two, 'us-east-1', 'bare'), ['2.5M tokens/min', '500 requests/min']);
eq(T.quotaText(two, 'us-east-1', 'global'), ['10M tokens/min']);
eq(T.quotaText(two, 'ap-northeast-2', 'bare'), []);
// URL state: defaults stay out, own pins never leak into the URL, a shared board does carry them
assert.strictEqual(T.buildHash({region: 'us-east-1', tab: 'models', pins: ['a.b:0'], also: []}, {days: '90', q: ''}), '#region=us-east-1');
assert.strictEqual(T.buildHash({region: 'us-east-1', tab: 'new', chips: new Set(['mine', 'pdf']), shared: true, pins: ['a.b:0', 'c.d'], also: ['eu-west-1']}, {days: '30', q: 'a b&c'}),
  '#region=us-east-1&tab=new&q=a+b%26c&days=30&f=mine,pdf&pins=a.b:0,c.d&also=eu-west-1');
// links are untrusted input
eq(T.cleanBoard(['x.two', 'x.two', '<img src=x>', '', 7, 'gone.model-v1:0'], ['us-east-1', 'nowhere']), {pins: ['x.two', 'gone.model-v1:0'], also: ['us-east-1']});
assert.strictEqual(T.cleanBoard(Array.from({length: 80}, (_, i) => 'x.m' + i), null).pins.length, 50);
eq(T.cleanBoard('oops', {}), {pins: [], also: []});
// what ends first is on top, and a delisted pin is reported
const html = T.boardRows(['x.two', 'gone.model-v1:0'], ['ap-northeast-2']);
assert.ok(html.indexOf('gone.model-v1:0') < html.indexOf('x.two') && /Not listed by Bedrock/.test(html));
console.log('app.js: ok');
