/* Bedrock Model Explorer. Plain JS, no build step.
   Data: data/catalog.json (Bedrock control-plane snapshot, rebuilt hourly), data/history.json
   (region changes replayed from the data commits), data/notes.json (measured behaviour),
   data/probes.json, data/lifecycle.json and data/quotas.json (AWS default quotas).
   View state lives in the URL hash, so a bookmark or shared link reopens the same view. Pins live in
   localStorage and only enter the URL through "Copy board link". */
const $ = s => document.querySelector(s);
const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;'}[c]));
const DAY = 864e5, NOW = Date.now();
let C, H, P = null, N = {}, L = {}, Q = {}, S = {region: 'us-east-1', tab: 'models', chips: new Set(), model: null, pins: [], also: [], shared: false};
const TABS = ['models', 'params', 'regions', 'new', 'lifecycle'], MAX_PINS = 50;
const has = (o, key) => Object.prototype.hasOwnProperty.call(o, key);
const store = {  // blocked storage (private mode, policy) must not break the page
  get(key) { try { return localStorage.getItem(key); } catch { return null; } },
  set(key, v) { try { localStorage.setItem(key, v); } catch { /* the board still works until reload */ } },
};

const CHIPS = [
  ['mine', 'In my region', m => avail(m, S.region) !== 'no'],
  ['vision', 'Image input', m => m.input.includes('IMAGE')],
  ['pdf', 'Documents', m => m.documents.length > 0],
  ['caching', 'Prompt caching', m => m.prompt_caching],
  ['reasoning', 'Reasoning effort', m => !!m.reasoning_field],
  ['openai', 'OpenAI-compatible API', m => m.openai_chat || m.openai_responses],
  ['batch', 'Batch', m => m.batch],
  ['long', '64k+ output', m => (m.max_tokens || 0) >= 65536],
  ['new', 'Released in 90 days', m => m.released && NOW - Date.parse(m.released) < 90 * DAY],
  ['legacy', 'Legacy', m => m.status === 'LEGACY'],
];

const fmtDate = s => s ? new Date(s).toISOString().slice(0, 10) : '—';
const daysTo = s => s ? Math.ceil((Date.parse(s) - NOW) / DAY) : null;
const k = n => n == null ? '—' : n >= 1000 ? Math.round(n / 1000) + 'k' : String(n);

/* ---------- how can this model be called from region r? ---------- */
function callIds(m, r) {
  const out = [];
  if ((m.regions[r] || []).includes('ON_DEMAND')) out.push({id: m.id, kind: 'bare', to: [r]});
  for (const pid of m.profiles || []) {
    const p = C.profiles[pid];
    if (p && p.from.includes(r)) out.push({id: pid, kind: p.scope === 'global' ? 'global' : 'geo', scope: p.scope, to: (p.to_by_from || {})[r] || p.to});
  }
  const rank = {bare: 0, geo: 1, global: 2};
  return out.sort((a, b) => rank[a.kind] - rank[b.kind]);
}
function avail(m, r) {
  const ids = callIds(m, r);
  return !ids.length ? 'no' : ids[0].kind === 'bare' ? 'od' : 'ip';
}
const callableFrom = m => C.regions.filter(r => callIds(m, r).length);
const pill = a => a === 'od' ? '<span class="pill od">On-demand</span>' : a === 'ip' ? '<span class="pill ip">Profile only</span>' : '<span class="pill">Not offered</span>';
const kindNote = x => x.kind === 'bare' ? 'Runs in this region only.'
  : x.kind === 'global' ? 'Global profile: can route to any commercial AWS Region. Most capacity, data may leave your geography.'
  : `${x.scope.toUpperCase()} profile: stays inside ${x.to.join(', ')}.`;

/* AWS docs lifecycle table (data/lifecycle.json): often marks a model Legacy in a region before the API does */
const docsFor = (m, r) => (L[m.id] || []).find(d => d.regions.includes(r));
function docsNote(m, r) {
  const d = docsFor(m, r);
  if (!d || m.status === 'LEGACY' && (m.eol || '').slice(0, 10) === d.eol) return '';  // API already says the same
  const left = daysTo(d.eol);
  return `AWS docs list this model as Legacy in ${esc(r)}${d.legacy ? ' since ' + d.legacy : ''}${d.eol ? `, end of life ${d.eol} (${left < 0 ? 'passed' : left + ' days'})` : ''}.${m.status !== 'LEGACY' ? ' The API still reports it as active.' : ''}`;
}

/* When does m stop working in region r? AWS docs dates are per region; the API date is the fallback. Null: nothing announced. */
function lifeIn(m, r) {
  const d = docsFor(m, r), day = x => x ? x.slice(0, 10) : null;
  if (d) return {legacy: d.legacy, extended: d.extended, eol: d.eol, src: m.status === 'LEGACY' ? 'API and AWS docs' : 'AWS docs, API still says active'};
  return m.status === 'LEGACY' || m.eol ? {legacy: day(m.legacy), extended: day(m.extended), eol: day(m.eol), src: 'API'} : null;
}
/* The same dates grouped by region set. `open`: regions that offer the model and have no announced date. */
function lifeGroups(m) {
  const groups = new Map(), open = [], offered = callableFrom(m);
  for (const r of C.regions) {
    const l = lifeIn(m, r);
    if (!l || !(offered.includes(r) || docsFor(m, r))) { if (offered.includes(r)) open.push(r); continue; }
    const key = [l.legacy, l.extended, l.eol, l.src].join('|');
    groups.has(key) ? groups.get(key).regions.push(r) : groups.set(key, {...l, regions: [r]});
  }
  return {groups: [...groups.values()], open};
}
const isLegacy = l => !!l && !(l.legacy && daysTo(l.legacy) > 0);
const LEGACY_WARNING = 'A Legacy model can stop answering before its end date if you have not called it recently. AWS docs say after 15 days without use; the runtime error text says 30. Check test suites and standby systems that run rarely.';

const QUOTA_NOTE = 'AWS defaults for the bedrock-runtime endpoint. Your account can have lower or higher limits; confirm them in the Service Quotas console.';

/* AWS default quota for the call path of id row x ({kind: bare|geo|global}) */
const short = n => n >= 1e6 ? +(n / 1e6).toFixed(1) + 'M' : n >= 1e3 ? +(n / 1e3).toFixed(1) + 'k' : String(n);
function quotaText(m, r, kind) {
  const q = ((Q[m.id] || {})[r] || {})[kind === 'bare' ? 'in' : kind];
  return q ? [q.tpm != null && `${short(q.tpm)} tokens/min`, q.rpm != null && `${short(q.rpm)} requests/min`].filter(Boolean) : [];
}

/* ---------- view state in the URL ---------- */
// [URL name, control, default]. Each table has its own names, so filters in one tab never leak into another.
const BIND = [['q', '#search', ''], ['provider', '#provider', ''], ['accepts-provider', '#p-provider', ''],
  ['map-provider', '#map-provider', ''], ['map-legacy', '#map-legacy', ''], ['days', '#new-window', '90'],
  ['ends-provider', '#life-provider', ''], ['ends-here', '#life-here', ''], ['ended', '#life-ended', '']];
const readControl = el => el.type === 'checkbox' ? (el.checked ? '1' : '') : el.value;
function writeControl(el, v, def) {
  if (el.type === 'checkbox') { el.checked = v === '1'; return; }
  el.value = v;
  if (el.value !== v) el.value = def;  // unknown option in the link
}
function buildHash(st, vals) {
  const h = new URLSearchParams({region: st.region});
  if (st.tab && st.tab !== 'models') h.set('tab', st.tab);
  for (const [name, , def] of BIND) if (vals[name] && vals[name] !== def) h.set(name, vals[name]);
  if (st.chips && st.chips.size) h.set('f', [...st.chips].join(','));
  if (st.model) h.set('model', st.model);
  if (st.shared) { h.set('pins', st.pins.join(',')); if (st.also.length) h.set('also', st.also.join(',')); }
  return '#' + h.toString().replace(/%2C/g, ',').replace(/%3A/g, ':');
}
/* Pins from a link or storage are untrusted: strings only, no duplicates, bounded. Unknown IDs stay, so a delisted model is reported and not silently dropped. */
function cleanBoard(pins, also) {
  const ids = x => [...new Set((Array.isArray(x) ? x : []).filter(v => typeof v === 'string' && /^[\w.:-]{3,120}$/.test(v)))];
  return {pins: ids(pins).slice(0, MAX_PINS), also: ids(also).filter(r => C.regions.includes(r))};
}
function savedBoard() {
  let b = {};
  try { b = JSON.parse(store.get('bedrock-board')) || {}; } catch { /* corrupt value: start empty */ }
  return cleanBoard(b.pins, b.also);
}
let hashTimer;
function saveView() {  // debounced: Safari throws after 100 replaceState calls in 30 s
  clearTimeout(hashTimer);
  hashTimer = setTimeout(() => history.replaceState(null, '', location.pathname + location.search + buildHash(S, Object.fromEntries(BIND.map(([n, sel]) => [n, readControl($(sel))])))), 200);
}
function saveBoard() {
  if (S.shared) saveView(); else store.set('bedrock-board', JSON.stringify({pins: S.pins, also: S.also}));
}
const modelLink = (id, label) => `<a class="mlink" href="${esc(buildHash({region: S.region, model: id}, {}))}" data-model="${esc(id)}">${label}</a>`;
const star = m => { const on = S.pins.includes(m.id); return `<button class="star" data-pin="${esc(m.id)}" aria-pressed="${on}" aria-label="Pin ${esc(m.name)}" title="${on ? 'Unpin' : 'Pin to my board'}">${on ? '★' : '☆'}</button>`; };

/* ---------- facts derived from the API (no guessing) ---------- */
function gotchas(m) {
  const g = [];
  if (m.profile_only) g.push(['info', 'Only inference profiles list this model; ListFoundationModels does not, so its capabilities are not published here.']);
  const dn = docsNote(m, S.region);
  if (dn) g.push(['warn', dn]);
  if (!C.regions.some(r => (m.regions[r] || []).includes('ON_DEMAND')))
    g.push(['warn', `The bare ID <code>${esc(m.id)}</code> has no on-demand throughput in any tracked region. Call an inference profile ID instead.`]);
  if (m.no_sampling) g.push(['warn', 'Bedrock marks sampling parameters as hidden for this model (temperature / top_p). Leave them unset unless the measured notes say otherwise.']);
  if (m.reasoning_field) g.push(['info', `Reasoning effort (API schema field <code>${esc(m.reasoning_field)}</code>): ${m.reasoning_levels.map(esc).join(', ')}.`]);
  if (m.max_tokens) g.push(['info', `Max output ${m.max_tokens.toLocaleString()} tokens${m.default_max_tokens ? `, default ${m.default_max_tokens.toLocaleString()}` : ''}.`]);
  if (m.system_role === false) g.push(['warn', 'No system role in Converse.']);
  if (m.status === 'LEGACY' && !docsFor(m, S.region)) g.push(['warn', `Legacy. ${m.eol ? `End of life ${fmtDate(m.eol)} (${daysTo(m.eol)} days).` : ''}`]);
  return g;
}

function snippet(m, id, r) {
  return `import boto3

client = boto3.client("bedrock-runtime", region_name="${r}")
resp = client.converse(
    modelId="${id}",
    messages=[{"role": "user", "content": [{"text": "Hello"}]}],
    inferenceConfig={"maxTokens": 1024},
)
print(resp["output"]["message"]["content"][0]["text"])`;
}

/* ---------- views ---------- */
function strip() {
  const ms = Object.values(C.models), act = ms.filter(m => m.status !== 'LEGACY' && callableFrom(m).length);
  const fresh = act.filter(m => m.released && NOW - Date.parse(m.released) < 30 * DAY);
  const mine = act.filter(m => avail(m, S.region) !== 'no');
  const ending = ms.filter(m => { const l = lifeIn(m, S.region), d = l && daysTo(l.eol); return d != null && d >= 0 && d <= 90 && avail(m, S.region) !== 'no'; });
  $('#strip').innerHTML = [
    [act.length, `active models from ${new Set(act.map(m => m.provider)).size} providers`, {}, {}],
    [mine.length, `callable from ${S.region}`, {chips: new Set(['mine'])}, {}],
    [fresh.length, 'released in the last 30 days', {tab: 'new'}, {days: '30'}],
    [ending.length, `end within 90 days in ${S.region}`, {tab: 'lifecycle'}, {'ends-here': '1'}],
  ].map(([n, label, st, vals]) => `<a data-jump href="${esc(buildHash({region: S.region, shared: S.shared, pins: S.pins, also: S.also, ...st}, vals))}"><b>${n}</b> ${label}</a>`).join('');
}

/* ---------- my board ---------- */
function suggested() {  // newest text model of the five providers that released most recently
  const seen = new Set();
  return Object.values(C.models).filter(m => m.status !== 'LEGACY' && m.output.includes('TEXT') && avail(m, S.region) !== 'no')
    .sort((a, b) => (b.released || '').localeCompare(a.released || '')).filter(m => !seen.has(m.provider) && seen.add(m.provider)).slice(0, 5).map(m => m.id);
}
const SPAN = 365;  // days shown on the rail
function rail(l) {
  const at = d => d == null ? SPAN : Math.max(0, Math.min(SPAN, d));
  const eol = at(l && daysTo(l.eol)), ext = Math.min(eol, at(l && daysTo(l.extended))), leg = Math.min(ext, l ? at(l.legacy ? daysTo(l.legacy) : 0) : SPAN);
  const seg = (c, a, b) => b > a ? `<i class="${c}" style="left:${(a / SPAN * 100).toFixed(1)}%;width:${((b - a) / SPAN * 100).toFixed(1)}%"></i>` : '';
  return `<span class="rail" aria-hidden="true">${seg('r-act', 0, leg)}${seg('r-leg', leg, ext)}${seg('r-ext', ext, eol)}${l && l.eol && eol < SPAN ? `<i class="r-end" style="left:${(eol / SPAN * 100).toFixed(1)}%"></i>` : ''}</span>`;
}
function lifeText(l) {
  if (!l) return 'No end date announced';
  const d = daysTo(l.eol);
  if (d == null) return 'Legacy, end date not announced';
  if (d < 0) return `<b class="bad">Ended ${l.eol}</b>`;
  const phase = !isLegacy(l) ? `Legacy from ${l.legacy}` : l.extended && daysTo(l.extended) <= 0 ? 'Extended access, price may be higher' : 'Legacy now';
  return `<b class="${d <= 90 ? 'bad' : ''}">${d} days left</b>, ends ${l.eol}<br>${phase}`;
}
const PSHORT = {system: 'system prompt', temperature: 'temperature', top_p: 'topP', stop_sequences: 'stopSequences', tool_auto: 'tools', tool_forced: 'forced tool', cache_point: 'cachePoint', prefill: 'prefill'};
function rejects(m) {
  const r = P && P.models[m.id];
  if (!r || r.baseline) return '<span class="sub">Not tested</span>';
  return P.probes.filter(p => r.results[p] && !r.results[p][0]).map(p => esc(PSHORT[p] || p)).join(', ') || 'Nothing we tested';
}
function boardRows(ids, regs) {
  const end = id => !has(C.models, id) ? '0' : regs.map(r => lifeIn(C.models[id], r)?.eol || '9').sort()[0];
  return ids.map((id, i) => [id, i]).sort((a, b) => end(a[0]).localeCompare(end(b[0])) || a[1] - b[1]).map(([id]) => {  // what ends first is on top
    if (!has(C.models, id)) return `<tbody role="rowgroup"><tr role="row"><th role="rowheader" scope="row"><span class="who">${star({id, name: id})}<span><b class="mono">${esc(id)}</b></span></span></th>
      <td role="cell" colspan="5" class="gone"><b class="bad">Not listed by Bedrock</b> in any region we check. ${(L[id] || [])[0]?.eol ? `AWS docs give its end of life as ${esc(L[id][0].eol)}.` : 'Calls to this ID probably fail.'}</td></tr></tbody>`;
    const m = C.models[id];
    return '<tbody role="rowgroup">' + regs.map((r, i) => {
      const x = callIds(m, r)[0], l = lifeIn(m, r), q = x ? quotaText(m, r, x.kind) : [];
      return `<tr role="row">${i ? '' : `<th role="rowheader" scope="rowgroup" rowspan="${regs.length}"><span class="who">${star(m)}<span>${modelLink(m.id, esc(m.name))}<small>${esc(m.provider)}</small></span></span></th>`}
        <td role="cell" class="b-reg">${r}</td>
        ${x ? `<td role="cell" class="b-id"><span class="idline"><code>${esc(x.id)}</code><button class="copy" data-copy="${esc(x.id)}" aria-label="Copy ${esc(x.id)}">Copy</button></span><small>${x.kind === 'bare' ? 'Runs in this region' : x.kind === 'global' ? 'May run in any commercial region' : `Stays in ${x.scope.toUpperCase()} regions`}</small></td>
        <td role="cell" class="b-life">${rail(l)}<small>${lifeText(l)}</small></td>
        <td role="cell" class="b-quota" data-label="Default quota">${q.join('<br>') || '<span class="sub">No data</span>'}</td>
        <td role="cell" data-label="Rejects">${rejects(m)}</td>`
        : `<td role="cell" colspan="4" class="gone">Not offered here. Callable from ${callableFrom(m).length} other regions; open the model to see them.</td>`}</tr>`;
    }).join('') + '</tbody>';
  }).join('');
}
function board() {
  const own = S.pins.length > 0, ids = own ? S.pins : S.shared ? [] : suggested(), regs = [...new Set([S.region, ...S.also])];
  $('#b-title').textContent = S.shared ? 'Shared board' : 'My board';
  $('#b-lead').innerHTML = S.shared ? `This link carries its own list. The board saved in this browser is unchanged. <button class="btn" data-act="save">Save as my board</button> <button class="btn" data-act="mine">Back to my board</button>`
    : own ? 'Saved in this browser. What ends first is on top.'
    : `Suggested: the newest model from five providers. Press ☆ on any model to build your own board. <button class="btn" data-act="keep">Pin these ${ids.length}</button>`;
  $('#b-share').hidden = !own;
  $('#b-regs').innerHTML = S.also.filter(r => r !== S.region).map(r => `<button class="chip" data-unregion="${r}" aria-label="Remove ${r} from the board">${r} ✕</button>`).join('');
  $('#b-add').innerHTML = '<option value="">Add a region</option>' + C.regions.filter(r => !regs.includes(r)).map(r => `<option>${r}</option>`).join('');
  $('#board').innerHTML = ids.length ? `<table class="board" role="table"><thead role="rowgroup"><tr role="row"><th role="columnheader" scope="col">Model</th><th role="columnheader" scope="col">Call from</th><th role="columnheader" scope="col">Model ID to call</th>
    <th role="columnheader" scope="col" class="b-life">Next 12 months<span class="ticks" aria-hidden="true"><i>now</i><i>3</i><i>6</i><i>9</i><i>12</i></span></th><th role="columnheader" scope="col">Default quota</th><th role="columnheader" scope="col">Rejects in Converse</th></tr></thead>${boardRows(ids, regs)}</table>` : '<p class="sub">This link has no models in it.</p>';
  const anyLegacy = ids.some(id => has(C.models, id) && regs.some(r => { const l = lifeIn(C.models[id], r); return isLegacy(l) && !(daysTo(l.eol) < 0) && avail(C.models[id], r) !== 'no'; }));
  $('#b-warn').hidden = !anyLegacy;
  $('#b-warn').textContent = LEGACY_WARNING;
}
function syncStars() {  // update in place, so keyboard focus and scroll stay where they are
  document.querySelectorAll('[data-pin]').forEach(b => { const on = S.pins.includes(b.dataset.pin); b.setAttribute('aria-pressed', on); b.textContent = on ? '★' : '☆'; b.title = on ? 'Unpin' : 'Pin to my board'; });
}
const say = t => { $('#say').textContent = t; };
function setPins(pins, msg) {
  if (pins.length > MAX_PINS) { say(`A board holds ${MAX_PINS} models. Unpin one first.`); return; }
  const inBoard = $('#board').contains(document.activeElement), key = document.activeElement?.dataset?.pin;
  S.pins = pins; saveBoard(); board(); strip(); syncStars(); say(msg);
  if (inBoard) ([...document.querySelectorAll('#board [data-pin]')].find(b => b.dataset.pin === key) || $('#b-title')).focus();
}

function quick() {
  $('#q-region-label').textContent = S.region;
  const q = $('#q-model').value.trim().toLowerCase(), box = $('#q-answer');
  if (!q) { box.innerHTML = ''; return; }
  const m = Object.values(C.models).find(x => x.name?.toLowerCase() === q || x.id.toLowerCase() === q)
    || rankHits(Object.values(C.models).filter(x => (x.name + ' ' + x.id).toLowerCase().includes(q)), S.region)[0];
  if (!m) { box.innerHTML = '<p class="sub">No model matches that.</p>'; return; }
  box.innerHTML = `<p class="who">${star(m)}<span>${modelLink(m.id, esc(m.name))} <span class="sub">${esc(m.provider)}</span></span></p>` + (docsNote(m, S.region) ? `<ul class="notes"><li>${docsNote(m, S.region)}</li></ul>` : '') + idList(m, S.region, true);
}

// active before legacy, callable here before not, then newest release
function rankHits(ms, r) {
  const score = m => (m.status === 'LEGACY' || docsFor(m, r) ? 2 : 0) + (callIds(m, r).length ? 0 : 1);
  return ms.sort((a, b) => score(a) - score(b) || (b.released || '').localeCompare(a.released || ''));
}

function idList(m, r, withNotes) {
  const ids = callIds(m, r);
  if (!ids.length) {
    const where = callableFrom(m);
    return `<p>Not callable from <b>${r}</b>.${where.length ? ` Callable from: ${where.map(x => `<a href="#" data-region="${x}">${x}</a>`).join(', ')}.` : ''}</p>`;
  }
  return '<div class="ids">' + ids.map((x, i) => `<div class="id-row${i === 0 ? ' best' : ''}">
      <span class="mono">${esc(x.id)}</span><button class="copy" data-copy="${esc(x.id)}">Copy</button>
      <small>${i === 0 ? '<b>Use this</b> · ' : ''}${kindNote(x)}</small></div>`).join('') + '</div>'
    + (withNotes ? notesBlock(m, true) : '');
}

function notesBlock(m, compact) {
  let n = N[m.id];
  if (n && n.same_as) n = {...N[n.same_as], measured: n.measured, same_as: n.same_as};
  const g = gotchas(m);
  let html = '';
  if (g.length && !compact) html += '<ul class="notes">' + g.map(([c, t]) => `<li class="${c === 'info' ? 'info' : ''}">${t}</li>`).join('') + '</ul>';
  if (n && n.rows) {
    const rows = compact ? n.rows.filter(r => r[0] === 'no').slice(0, 4) : n.rows;
    html += `<h3>${compact ? 'Measured on Bedrock' : 'Deeper notes'}${n.measured ? ' · ' + n.measured : ''}${n.same_as ? ` (same results as ${esc(n.same_as)})` : ''}</h3><ul class="notes">`
      + rows.map(([s, what, detail]) => `<li class="${s === 'no' ? '' : 'info'}"><b>${s === 'no' ? 'Rejected' : s === 'ok' ? 'Works' : 'Note'}:</b> ${esc(what)}${detail ? ` — <span class="sub">${esc(detail)}</span>` : ''}</li>`).join('')
      + '</ul>' + (compact && n.rows.length > rows.length ? `<p class="sub">${modelLink(m.id, `${n.rows.length - rows.length} more measured rows`)}</p>` : '');
  } else if (compact && g.some(x => x[0] === 'warn')) {
    html += '<ul class="notes">' + g.filter(x => x[0] === 'warn').map(([, t]) => `<li>${t}</li>`).join('') + '</ul>';
  }
  return html;
}

function feats(m) {
  const f = [];
  if (m.input.includes('IMAGE')) f.push('image');
  if (m.documents.length) f.push('docs');
  if (m.input.includes('VIDEO') || m.videos.length) f.push('video');
  if (m.prompt_caching) f.push('caching');
  if (m.reasoning_field) f.push('reasoning');
  if (m.openai_chat || m.openai_responses) f.push('OpenAI API');
  if (m.batch) f.push('batch');
  if (!m.input.includes('TEXT') || !m.output.includes('TEXT')) f.push(m.output.join('+').toLowerCase());
  return '<div class="feat">' + f.map(x => `<span class="pill">${esc(x)}</span>`).join('') + '</div>';
}

function modelsTab() {
  const q = $('#search').value.trim().toLowerCase(), prov = $('#provider').value;
  const tests = CHIPS.filter(c => S.chips.has(c[0])).map(c => c[2]);
  let ms = Object.values(C.models).filter(m =>
    (!q || (m.name + ' ' + m.id).toLowerCase().includes(q)) && (!prov || m.provider === prov)
    && tests.every(t => t(m)) && (S.chips.has('legacy') || m.status !== 'LEGACY') && callableFrom(m).length);
  ms.sort((a, b) => (b.released || '').localeCompare(a.released || '') || a.name.localeCompare(b.name));
  const hidden = Object.values(C.models).filter(m => !callableFrom(m).length).length;
  $('#count').textContent = `${ms.length} models, availability and end dates for ${S.region}. ${hidden} variants with no on-demand or profile access (provisioned throughput only) are hidden.`;
  $('#models').innerHTML = `<thead><tr><th><span class="vh">Pin</span></th><th>Model</th><th>Provider</th><th>Released</th><th>${S.region}</th><th class="num">Max output</th><th>Supports</th></tr></thead><tbody>`
    + ms.map(m => `<tr data-model="${esc(m.id)}"><td class="pin">${star(m)}</td><td>${modelLink(m.id, esc(m.name))}${lifeIn(m, S.region)?.eol ? ` <span class="pill legacy">Ends ${lifeIn(m, S.region).eol}</span>` : m.released && NOW - Date.parse(m.released) < 30 * DAY ? ' <span class="pill new">New</span>' : ''}<span class="mono">${esc(m.id)}</span></td>
      <td>${esc(m.provider)}</td><td class="num">${fmtDate(m.released)}</td><td>${pill(avail(m, S.region))}</td><td class="num">${k(m.max_tokens)}</td><td>${feats(m)}</td></tr>`).join('') + '</tbody>';
}

const PLABEL = {system: 'system prompt', temperature: 'temperature 0.5', top_p: 'topP 0.9', stop_sequences: 'stopSequences', tool_auto: 'tools (auto)', tool_forced: 'forced tool (any)', cache_point: 'cachePoint', prefill: 'assistant prefill'};
function paramsTab() {
  if (!P) { $('#params').innerHTML = '<tbody><tr><td>No measurements yet.</td></tr></tbody>'; return; }
  const prov = $('#p-provider').value;
  const rows = Object.entries(P.models).map(([id, r]) => [C.models[id], r]).filter(([m]) => m && (!prov || m.provider === prov))
    .sort(([a], [b]) => a.provider.localeCompare(b.provider) || (b.released || '').localeCompare(a.released || ''));
  const ans = rows.filter(([, r]) => !r.baseline);
  $('#p-sub').textContent = `One Converse request per cell, maxTokens 16, ${P.region}, measured ${P.measured_at.replace('T', ' ')}. ${ans.length} of ${rows.length} models answered; the rest need model access or a Marketplace agreement on the probing account. Not rejected means the API returned no error, not that the setting had an effect.`;
  let html = `<thead><tr><th>Model</th>${P.probes.map(p => `<th class="reg">${PLABEL[p] || p}</th>`).join('')}</tr></thead><tbody>`, last = '';
  for (const [m, r] of rows) {
    if (m.provider !== last) { html += `<tr class="prov"><td colspan="${P.probes.length + 1}">${esc(m.provider)}</td></tr>`; last = m.provider; }
    html += `<tr><td class="name" title="called as ${esc(r.via)}">${modelLink(m.id, esc(m.name))}</td>` + (r.baseline
      ? `<td class="na" colspan="${P.probes.length}" title="${esc(r.baseline)}">not measured: ${esc(r.baseline.slice(0, 70))}</td>`
      : P.probes.map(p => { const [ok, err] = r.results[p] || [null, '']; return `<td><span class="cell ${ok ? 'od' : 'bad'}" title="${esc(m.name)} · ${esc(PLABEL[p] || p)}: ${ok ? 'not rejected' : esc(err)}">${ok ? '✓' : '✕'}</span></td>`; }).join('')) + '</tr>';
  }
  $('#params').innerHTML = html + '</tbody>';
}

function probeBlock(m) {
  const r = P && P.models[m.id];
  if (!r || r.baseline) return '';
  const bad = P.probes.filter(p => !r.results[p][0]);
  return `<h3>Measured ${P.measured_at.slice(0, 10)} · ${esc(r.via)} in ${P.region}</h3><ul class="notes">` +
    P.probes.map(p => { const [ok, err] = r.results[p]; return `<li class="${ok ? 'info' : ''}"><b>${ok ? 'Not rejected' : 'Rejected'}:</b> ${PLABEL[p]}${ok ? '' : ` — <span class="sub">${esc(err)}</span>`}</li>`; }).join('') + '</ul>';
}

function mapTab() {
  const prov = $('#map-provider').value, legacy = $('#map-legacy').checked;
  const ms = Object.values(C.models).filter(m => (!prov || m.provider === prov) && (legacy || m.status !== 'LEGACY') && callableFrom(m).length)
    .sort((a, b) => a.provider.localeCompare(b.provider) || (b.released || '').localeCompare(a.released || ''));
  const regs = C.regions;
  const counts = regs.map(r => ms.filter(m => avail(m, r) !== 'no').length);
  let html = `<thead><tr><th>Model</th>${regs.map((r, i) => `<th class="reg${r === S.region ? ' mine' : ''}" title="${counts[i]} models">${r} · ${counts[i]}</th>`).join('')}</tr></thead><tbody>`;
  let last = '';
  for (const m of ms) {
    if (m.provider !== last) { html += `<tr class="prov"><td colspan="${regs.length + 1}">${esc(m.provider)}</td></tr>`; last = m.provider; }
    html += `<tr><td class="name" title="${esc(m.id)}">${modelLink(m.id, esc(m.name))}</td>` + regs.map(r => {
      const a = avail(m, r);
      return `<td class="${r === S.region ? 'mine' : ''}"><span class="cell ${a}" title="${esc(m.name)} in ${r}: ${a === 'od' ? 'on-demand' : a === 'ip' ? 'inference profile only' : 'not offered'}">${a === 'od' ? '●' : a === 'ip' ? '◐' : ''}</span></td>`;
    }).join('') + '</tr>';
  }
  $('#map').innerHTML = html + '</tbody>';
}

function feedTab() {
  const win = +$('#new-window').value * DAY, items = [];
  for (const m of Object.values(C.models))
    if (m.released && NOW - Date.parse(m.released) < win) items.push({t: m.released, kind: 'launch', m});
  const flap = new Set(), lastSeen = {};
  for (const e of H.events) for (const [r, sign] of [...e.added.map(r => [r, 1]), ...e.removed.map(r => [r, -1])]) {
    const key = e.model + '|' + r, p = lastSeen[key];
    if (p && p.sign !== sign && Date.parse(e.t) - Date.parse(p.t) < 3 * DAY) { flap.add(p.t + key); flap.add(e.t + key); delete lastSeen[key]; }
    else lastSeen[key] = {t: e.t, sign};
  }
  for (const e0 of H.events) {
    const e = {...e0, added: e0.added.filter(r => !flap.has(e0.t + e0.model + '|' + r)), removed: e0.removed.filter(r => !flap.has(e0.t + e0.model + '|' + r))};
    if (!e.added.length && !e.removed.length) continue;
    if (NOW - Date.parse(e.t) > win) continue;
    const m = C.models[e.model];
    if (m && m.status === 'LEGACY') continue;
    items.push({t: e.t, kind: 'regions', e, m});
  }
  items.sort((a, b) => b.t.localeCompare(a.t));
  $('#feed').innerHTML = items.map(x => {
    const name = x.m ? esc(x.m.name) : esc(x.e.model), id = x.m ? x.m.id : x.e.model;
    if (x.kind === 'launch') return `<li><time>${fmtDate(x.t)}</time><div class="what"><span class="pill new">Released</span> ${modelLink(id, name)} <span class="sub">${esc(x.m.provider)}</span>
      <div class="regs">Callable from ${callableFrom(x.m).length} of ${C.regions.length} tracked regions · ${S.region}: ${pill(avail(x.m, S.region))}</div></div></li>`;
    const a = x.e.added, r = x.e.removed;
    return `<li><time>${fmtDate(x.t)}</time><div class="what">${a.length ? `<span class="pill od">+${a.length} region${a.length > 1 ? 's' : ''}</span>` : ''} ${r.length ? `<span class="pill legacy">−${r.length}</span>` : ''} ${x.m ? modelLink(id, name) : `<b>${name}</b>`}
      <div class="regs">${a.length ? 'Listed in ' + a.join(', ') : ''}${a.length && r.length ? ' · ' : ''}${r.length ? 'No longer listed in ' + r.join(', ') : ''}</div></div></li>`;
  }).join('') || '<li><span></span><span class="sub">Nothing in this window.</span></li>';
}

function whereText(regions, m) {
  const offered = m ? callableFrom(m) : [];
  if (offered.length && offered.every(r => regions.includes(r))) return `All ${offered.length} regions that offer it`;
  return regions.length <= 3 ? regions.join(', ') : `<details><summary>${regions.length} regions</summary>${regions.join(', ')}</details>`;
}
function lifeTab() {
  const prov = $('#life-provider').value, here = $('#life-here').checked, ended = $('#life-ended').checked, rows = [];
  for (const m of Object.values(C.models)) {
    if (prov && m.provider !== prov) continue;
    const {groups, open} = lifeGroups(m);
    for (const g of groups) rows.push({m, id: m.id, g, open: groups.length && open.length ? open : null});
  }
  if (!prov) for (const [id, ds] of Object.entries(L)) if (!has(C.models, id))  // gone from the API, still in the docs table
    for (const d of ds) { const regions = d.regions.filter(r => C.regions.includes(r)); if (regions.length) rows.push({m: null, id, g: {...d, regions, src: 'AWS docs, gone from the API'}}); }
  const inScope = rows.filter(x => !here || x.g.regions.includes(S.region)), past = x => x.g.eol && daysTo(x.g.eol) < 0;
  const next = inScope.filter(x => !past(x)).sort((a, b) => (a.g.eol || '9').localeCompare(b.g.eol || '9')), gone = inScope.filter(past).sort((a, b) => b.g.eol.localeCompare(a.g.eol));
  $('#life-count').textContent = `${new Set(next.map(x => x.id)).size} models with an end date ahead${here ? ' in ' + S.region : ''}. ${new Set(gone.map(x => x.id)).size} already ended${ended ? ', listed last' : ', hidden'}.`;
  $('#life-warn').textContent = LEGACY_WARNING;
  $('#life').innerHTML = `<thead><tr><th><span class="vh">Pin</span></th><th>Model</th><th>Where</th><th class="num">Legacy since</th><th class="num">Extended access from</th><th class="num">End of life</th><th class="num">Days left</th><th>Source</th></tr></thead><tbody>`
    + (ended ? [...next, ...gone] : next).map(({m, id, g, open}) => { const d = daysTo(g.eol);
      return `<tr><td class="pin">${m ? star(m) : ''}</td><td>${m ? modelLink(id, esc(m.name)) : ''}<span class="mono">${esc(id)}</span></td>
      <td class="where">${whereText(g.regions, m)}${open ? `<small>No end date announced in ${open.join(', ')}</small>` : ''}</td>
      <td class="num">${fmtDate(g.legacy)}</td><td class="num">${fmtDate(g.extended)}</td><td class="num">${fmtDate(g.eol)}</td>
      <td class="num"><span class="days ${d != null && d <= 90 ? 'soon' : ''}">${d == null ? '—' : d < 0 ? 'ended' : d}</span></td><td>${g.src}</td></tr>`; }).join('') + '</tbody>';
}

function detail(id) {
  const m = C.models[id];
  if (!m) return;
  S.model = id;
  $('#d-title').textContent = m.name;
  $('#d-pin').innerHTML = star(m);
  $('#d-sub').innerHTML = `<span class="mono">${esc(m.id)}</span> · ${esc(m.provider)}${m.family ? ' · ' + esc(m.family) : ''} · released ${fmtDate(m.released)} ${m.status === 'LEGACY' ? '<span class="pill legacy">Legacy</span>' : ''}`;
  const first = {};
  for (const e of H.events) if (e.model === id) for (const r of e.added) first[r] = first[r] || e.t;
  const ids = callIds(m, S.region), life = lifeGroups(m);
  const kv = [['Input', m.input.join(', ').toLowerCase()], ['Output', m.output.join(', ').toLowerCase()], ['Max output', m.max_tokens ? m.max_tokens.toLocaleString() : '—'],
    ['Images', m.images.join(', ') || '—'], ['Documents', m.documents.join(', ') || '—'], ['Streaming', m.streaming ? 'yes' : 'no'],
    ['Prompt caching', m.prompt_caching ? 'yes' : 'no'], ['Count tokens API', m.count_tokens ? 'yes' : 'no'], ['Batch', m.batch ? 'yes' : 'no'],
    ['Guardrails', m.guardrails ? 'yes' : 'no'], ['OpenAI Chat / Responses', `${m.openai_chat ? 'yes' : 'no'} / ${m.openai_responses ? 'yes' : 'no'}`],
    ['Fine-tuning', m.customization.join(', ').toLowerCase() || 'no']];
  $('#d-body').innerHTML = `
    <h3>Call it from <select id="d-region">${C.regions.map(r => `<option${r === S.region ? ' selected' : ''}>${r}</option>`).join('')}</select></h3>
    <div id="d-ids">${idList(m, S.region, false)}</div>
    ${ids.length && (m.converse || m.profile_only) ? `<h3>Python (boto3)</h3><div class="snip"><button class="copy" data-copy-pre="1">Copy</button><pre id="d-snip">${esc(snippet(m, ids[0].id, S.region))}</pre></div>` : ''}
    ${ids.length ? `<h3>Default quotas in ${S.region}</h3><div class="kv">${ids.map(x => `<div><span>${x.kind === 'bare' ? 'Bare ID' : x.kind === 'global' ? 'Global profile' : esc(x.scope.toUpperCase()) + ' profile'}</span><b>${quotaText(m, S.region, x.kind).join('<br>') || 'No data'}</b></div>`).join('')}</div><p class="sub">${QUOTA_NOTE}</p>` : ''}
    ${probeBlock(m)}
    ${notesBlock(m, false)}
    ${m.profile_only ? '' : `<h3>Capabilities (from the Bedrock API)</h3><div class="kv">${kv.map(([a, b]) => `<div><span>${a}</span><b>${esc(b)}</b></div>`).join('')}</div>`}
    <h3>Regions</h3><div class="reg-grid">${C.regions.map(r => { const a = avail(m, r);
      return `<div class="${r === S.region ? 'mine' : ''}"><span>${r}</span><span title="${first[r] ? 'first listed ' + fmtDate(first[r]) : ''}">${a === 'od' ? '● on-demand' : a === 'ip' ? '◐ profile' : '—'}</span></div>`; }).join('')}</div>
    ${life.groups.length ? `<h3>End of life by region</h3><ul class="notes">${life.groups.map(g => `<li><b>${g.eol ? (daysTo(g.eol) < 0 ? 'Ended ' : 'Ends ') + g.eol : 'End date not announced'}</b> in ${g.regions.join(', ')}. Legacy since ${fmtDate(g.legacy)}, extended access from ${fmtDate(g.extended)} (${g.src}).</li>`).join('')}${life.open.length ? `<li class="info">No end date announced in ${life.open.join(', ')}.</li>` : ''}</ul><p class="sub">${LEGACY_WARNING}</p>` : ''}
    <p class="sub">Permalink: <a href="${esc(buildHash({region: S.region, model: m.id}, {}))}">${esc(m.id)} in ${S.region}</a></p>`;
  $('#d-region').onchange = e => { setRegion(e.target.value); detail(id); };
  const dlg = $('#detail');
  if (!dlg.open) dlg.showModal();
}

/* ---------- wiring ---------- */
function render() {
  strip(); board(); quick();
  ({models: modelsTab, params: paramsTab, regions: mapTab, new: feedTab, lifecycle: lifeTab})[S.tab]();
  document.querySelectorAll('.tabs button').forEach(b => { const on = b.dataset.tab === S.tab; b.setAttribute('aria-selected', on); b.tabIndex = on ? 0 : -1; });
  document.querySelectorAll('.tab').forEach(t => t.hidden = t.id !== 'tab-' + S.tab);
  document.querySelectorAll('[data-chip]').forEach(b => b.setAttribute('aria-pressed', S.chips.has(b.dataset.chip)));
}
function setRegion(r) {
  if (!C.regions.includes(r)) return;
  S.region = r; $('#region').value = r; store.set('bedrock-region', r); render(); saveView();
}
function setTab(t) { S.tab = t; render(); saveView(); }
function readHash() {  // the hash is the whole view: anything it leaves out goes back to its default
  clearTimeout(hashTimer);
  const h = new URLSearchParams(location.hash.slice(1)), saved = store.get('bedrock-region'), list = n => (h.get(n) || '').split(',');
  S.region = [h.get('region'), saved, 'us-east-1', C.regions[0]].find(r => C.regions.includes(r));  // a link's region is not saved as yours
  $('#region').value = S.region;
  S.tab = TABS.includes(h.get('tab')) ? h.get('tab') : 'models';
  for (const [name, sel, def] of BIND) writeControl($(sel), h.get(name) ?? def, def);
  S.chips = new Set(list('f').filter(x => CHIPS.some(c => c[0] === x)));
  const mine = savedBoard(), linked = cleanBoard(list('pins'), list('also'));
  S.shared = h.has('pins') && JSON.stringify(linked) !== JSON.stringify(mine);
  Object.assign(S, S.shared ? linked : mine);
  S.model = has(C.models, h.get('model') || '') ? h.get('model') : null;
  render();
  if (S.model) detail(S.model); else if ($('#detail').open) $('#detail').close();
}
async function copy(text, button) {
  try { await navigator.clipboard.writeText(text); } catch { say('Copy failed. Select the text and copy it by hand.'); button.textContent = 'Copy failed'; return; }
  say('Copied'); const old = button.dataset.label || (button.dataset.label = button.textContent);
  button.textContent = 'Copied'; setTimeout(() => { button.textContent = old; }, 1200);
}

async function main() {
  const get = u => fetch(u).then(r => r.ok ? r.json() : null).catch(() => null);
  const [cat, hist, notes, probes, life, quotas] = await Promise.all([get('data/catalog.json'), get('data/history.json'), get('data/notes.json'), get('data/probes.json'), get('data/lifecycle.json'), get('data/quotas.json')]);
  if (!cat) { document.querySelector('main').innerHTML = '<p>Could not load data/catalog.json.</p>'; return; }
  C = cat; H = hist || {events: []}; N = notes || {}; P = probes; L = (life || {}).models || {}; Q = (quotas || {}).models || {};
  for (const [id, m] of Object.entries(C.models)) {
    m.id = id;
    const v = id.match(/:(\d+k|\d+m|mm)$/i);  // context-length / provisioned variants share the display name
    if (v) m.name += ` (${v[1]})`;
  }
  const nSkip = Object.keys(C.skipped_regions || {}).length, stale = Object.keys(C.stale || {});
  $('#freshness').textContent = `Checked hourly; last change ${C.generated_at.replace('T', ' ').replace('Z', ' UTC')}, from ${C.regions.length} of ${C.regions.length + nSkip} tracked regions` +
    (stale.length ? ` · ${stale.join(', ')} did not answer, showing the last good data` : '') +
    (Object.keys(C.skipped_regions || {}).length ? ` · not covered: ${Object.keys(C.skipped_regions).join(', ')}` : '');

  $('#region').innerHTML = C.regions.map(r => `<option>${r}</option>`).join('');
  $('#b-note').textContent = `${QUOTA_NOTE} Rejected parameters were tested with one request each from ${P ? `${P.region} on ${P.measured_at.slice(0, 10)}` : 'one region'}.`;
  const provs = [...new Set(Object.values(C.models).map(m => m.provider))].sort();
  for (const sel of ['#provider', '#map-provider', '#p-provider', '#life-provider']) $(sel).innerHTML += provs.map(p => `<option>${esc(p)}</option>`).join('');
  $('#model-list').innerHTML = Object.values(C.models).filter(m => m.status !== 'LEGACY').map(m => `<option value="${esc(m.name)}">${esc(m.id)}</option>`).join('');
  $('#chips').innerHTML = CHIPS.map(([id, label]) => `<button class="chip" data-chip="${id}" aria-pressed="false">${label}</button>`).join('');

  $('#region').onchange = e => setRegion(e.target.value);
  $('#q-model').oninput = quick;
  for (const [, sel] of BIND) $(sel).oninput = () => { ({models: modelsTab, params: paramsTab, regions: mapTab, new: feedTab, lifecycle: lifeTab})[S.tab](); saveView(); };
  $('#b-add').onchange = e => { if (e.target.value) { S.also = [...S.also, e.target.value]; saveBoard(); board(); $('#b-add').focus(); } };
  $('#d-close').onclick = () => $('#detail').close();
  $('#detail').addEventListener('close', () => { S.model = null; saveView(); });
  $('.tabs').onkeydown = e => {
    const step = {ArrowRight: 1, ArrowLeft: -1}[e.key];
    if (!step) return;
    e.preventDefault(); setTab(TABS[(TABS.indexOf(S.tab) + step + TABS.length) % TABS.length]); $(`[data-tab="${S.tab}"]`).focus();
  };
  const acts = {
    keep: () => setPins(suggested(), 'Pinned'),
    save: () => { S.shared = false; saveBoard(); render(); saveView(); say('Saved as my board'); $('#b-title').focus(); },
    mine: () => { S.shared = false; Object.assign(S, savedBoard()); render(); saveView(); $('#b-title').focus(); },
    share: t => copy(location.origin + location.pathname + buildHash({region: S.region, shared: true, pins: S.pins, also: S.also}, {}), t),
  };
  document.addEventListener('click', e => {
    const t = e.target.closest('[data-pin],[data-act],[data-unregion],[data-jump],[data-tab],[data-chip],[data-model],[data-copy],[data-copy-pre],[data-region],summary,a');
    if (!t || (t.tagName === 'A' && (e.metaKey || e.ctrlKey || e.shiftKey))) return;  // open in a new tab works on every link
    const d = t.dataset;
    if (d.pin) { const on = S.pins.includes(d.pin), name = has(C.models, d.pin) ? C.models[d.pin].name : d.pin; setPins(on ? S.pins.filter(x => x !== d.pin) : [...S.pins, d.pin], `${on ? 'Unpinned' : 'Pinned'} ${name}`); }
    else if (d.act) acts[d.act](t);
    else if (d.unregion) { S.also = S.also.filter(r => r !== d.unregion); saveBoard(); board(); $('#b-add').focus(); }
    else if (d.jump != null) $('.tabs').scrollIntoView({block: 'start'});  // the link itself changes the hash
    else if (d.tab) setTab(d.tab);
    else if (d.chip) { S.chips.has(d.chip) ? S.chips.delete(d.chip) : S.chips.add(d.chip); t.setAttribute('aria-pressed', S.chips.has(d.chip)); modelsTab(); saveView(); }
    else if (d.model) { e.preventDefault(); detail(d.model); saveView(); }
    else if (d.region) { e.preventDefault(); setRegion(d.region); }
    else if (d.copy || d.copyPre) copy(d.copy || $('#d-snip').textContent, t);
  });
  window.addEventListener('storage', e => { if (e.key === 'bedrock-board' && !S.shared) { Object.assign(S, savedBoard()); board(); syncStars(); } });  // another tab changed the board
  window.addEventListener('hashchange', readHash);
  readHash();
}
main();
