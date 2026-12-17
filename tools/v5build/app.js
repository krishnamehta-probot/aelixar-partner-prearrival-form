(() => {
'use strict';

/* One script for both designs. <html data-design="blue|apple"> picks the step tracker. */
const DESIGN = document.documentElement.dataset.design;
const STEPS = ['about', 'arrival', 'review'];
const META = { about: { title: 'About you' }, arrival: { title: 'Your arrival' }, review: { title: 'Review' } };
const SERVICE_NAME = { student_gic: 'Student GIC', chequing_account: 'Canadian chequing account', chequing_and_gic: 'Student GIC + chequing account' };
const DRAFT_KEY = 'aelixar-prearrival-v5-draft';

const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
const esc = (s) => String(s ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const icon = (id) => `<svg class="i" aria-hidden="true"><use href="#i-${id}"/></svg>`;
const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;
const debounce = (fn, ms) => { let t; return (...a) => { clearTimeout(t); t = setTimeout(() => fn(...a), ms); }; };
const isoDay = (d) => { const x = new Date(d); x.setMinutes(x.getMinutes() - x.getTimezoneOffset()); return x.toISOString().slice(0, 10); };
const params = new URLSearchParams(location.search);

const form = $('#application');
const sections = Object.fromEntries($$('.step').map((s) => [s.dataset.step, s]));
const btnNext = $('#btn-next'), btnBack = $('#btn-back');
const notice = $('[data-notice]');
const remember = $('#remember'), savedEl = $('#saved');
let step = 'about';
let reached = new Set(['about']);

/* arrival: from today, up to 12 months ahead */
const arrivalInput = $('#f-arrival');
const maxDay = new Date(); maxDay.setFullYear(maxDay.getFullYear() + 1);
arrivalInput.min = isoDay(new Date()); arrivalInput.max = isoDay(maxDay);

/* ── fields ──────────────────────────────────────────────────────────── */
let errSeq = 0;
$$('.field', form).forEach((field) => {
  const p = document.createElement('p');
  p.className = 'error'; p.id = `err-${++errSeq}`; p.hidden = true;
  p.innerHTML = `${icon('alert')}<span></span>`;
  field.appendChild(p);
});

/* labels sit inside the text fields: in the middle while empty, small at the top once filled */
$$('.field', form).forEach((field) => {
  if (field.matches('fieldset') || !$(':scope > .label', field) || !$(':scope > .control', field)) return;
  field.classList.add('float');
  if ($(':scope > input[type="date"]', field)) field.classList.add('is-date');
});
const controlOf = (field) => $('input:not([type="hidden"]), select, textarea', field);
function syncFloat(field) {
  const c = controlOf(field);
  field.classList.toggle('is-empty', !!c && !c.value);
  if (DESIGN === 'blue') {
    const typed = !!c && c.tagName === 'INPUT' && c.type !== 'date';
    field.classList.toggle('is-ok', typed && !!c.value.trim() && !c.disabled && !checkField(field));
  }
}
const syncFloats = () => $$('.field.float').forEach(syncFloat);
function fitLabels() {
  $$('.field.float').forEach((f) => {
    if (!f.offsetParent) return;
    const l = $(':scope > .label', f);
    f.classList.remove('is-long', 'is-2line');
    f.classList.add('measure-rest');
    const rests = l.scrollWidth <= l.clientWidth + 1;
    f.classList.replace('measure-rest', 'measure-raise');
    const oneLine = l.scrollWidth <= l.clientWidth + 1;
    f.classList.remove('measure-raise');
    f.classList.toggle('is-long', !rests);
    f.classList.toggle('is-2line', !oneLine);
  });
}

function val(name) {
  const els = $$(`[name="${name}"]`, form);
  if (!els.length) return '';
  if (els[0].type === 'radio') return (els.find((e) => e.checked) || {}).value || '';
  if (els[0].type === 'checkbox') return els[0].checked ? els[0].value : '';
  return els[0].value.trim();
}

function applyConditions() {
  $$('[data-show-if]', form).forEach((w) => {
    const rule = w.dataset.showIf, at = rule.indexOf('=');
    w.hidden = !rule.slice(at + 1).split('|').includes(val(rule.slice(0, at)));
    $$('input, select, textarea', w).forEach((c) => { c.disabled = w.hidden; });
    if (w.hidden) setFieldError(w, '');
  });
  fitLabels();
}

function syncChecked() {
  $$('.choice, .check').forEach((el) => { const i = $('input', el); el.classList.toggle('is-checked', !!i && i.checked); });
}

/* ── validation (the V5 rules and messages) ─────────────────────────── */
function checkField(field) {
  if (field.closest('[hidden]')) return '';
  const radios = $$('input[type="radio"]', field);
  if (radios.length) return field.hasAttribute('data-required') && !radios.some((r) => r.checked) ? (field.dataset.msg || 'Select an answer.') : '';
  const cb = $('input[type="checkbox"]', field);
  if (cb) return cb.required && !cb.checked ? 'Required' : '';
  const c = controlOf(field);
  if (!c || c.disabled) return '';
  const v = c.value.trim();
  if (c.required && !v) return c.dataset.msg || 'Answer this question.';
  if (!v) return '';
  if (c.type === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)) return c.dataset.msg;
  if (c.hasAttribute('data-phone') && v.replace(/\D/g, '').length < 8) return c.dataset.msg;
  return '';
}

function setFieldError(field, msg) {
  const err = $(':scope > .error', field);
  field.classList.toggle('is-invalid', !!msg);
  const show = !!msg && !field.hasAttribute('data-quiet') && msg !== true;
  if (err) { err.hidden = !show; $('span', err).textContent = show ? msg : ''; }
  $$('input, select, textarea', field).forEach((c) => {
    if (msg) c.setAttribute('aria-invalid', 'true'); else c.removeAttribute('aria-invalid');
    if (show && err) c.setAttribute('aria-describedby', err.id); else if (c.getAttribute('aria-describedby') === err?.id) c.removeAttribute('aria-describedby');
  });
}

function showNotice(msg) {
  notice.hidden = !msg;
  $('span', notice).textContent = msg || '';
}

function validate(id) {
  const sec = sections[id];
  const bad = [];
  let msg = '';
  $$('.field', sec).forEach((f) => { const m = checkField(f); setFieldError(f, m); if (m) bad.push(f); });
  const fieldOf = (name) => $(`[name="${name}"]`, sec)?.closest('.field');
  if (id === 'about') {
    const age = val('is_14_or_older'), self = val('applying_for_self');
    if (!age || !self) msg = 'Please answer the two eligibility questions.';
    else if (age !== 'Yes' || self !== 'Yes') {
      msg = 'This application route currently requires applicants aged 14 or older who are applying for themselves. Please contact our team for other situations.';
      if (age !== 'Yes') { setFieldError(fieldOf('is_14_or_older'), true); bad.push(fieldOf('is_14_or_older')); }
      if (self !== 'Yes') { setFieldError(fieldOf('applying_for_self'), true); bad.push(fieldOf('applying_for_self')); }
    }
    if (val('bmo_service_radio') !== 'chequing_account' && val('immigration_status') !== 'Student') {
      msg = 'The Student GIC route is intended for international students. Please select international student or choose chequing only.';
      if (val('immigration_status')) { setFieldError(fieldOf('immigration_status'), true); bad.push(fieldOf('immigration_status')); }
    }
  }
  if (id === 'arrival') {
    const a = val('expected_arrival');
    if (a) {
      const d = new Date(a + 'T12:00:00'), today = new Date(), max = new Date();
      max.setFullYear(max.getFullYear() + 1);
      if (Number.isNaN(d.getTime()) || d < new Date(today.toDateString()) || d > max) {
        msg = 'For this pre-arrival route, choose an expected arrival date within the next 12 months.';
        setFieldError(fieldOf('expected_arrival'), true); bad.push(fieldOf('expected_arrival'));
      }
    }
  }
  if (id === 'review' && bad.length) msg = 'Please accept the required consent and acknowledgement.';
  const ok = !bad.length && !msg;
  if (!ok && !msg) msg = 'Please check the highlighted fields before continuing.';
  showNotice(ok ? '' : msg);
  if (!ok) {
    const first = bad[0];
    const target = first && $('input:not(:disabled), select:not(:disabled), textarea', first);
    if (target) { target.focus({ preventScroll: true }); first.scrollIntoView({ block: 'center', behavior: reduceMotion ? 'auto' : 'smooth' }); }
    else notice.scrollIntoView({ block: 'center', behavior: reduceMotion ? 'auto' : 'smooth' });
  }
  return ok;
}

/* the notice goes once every highlighted answer in the step is fixed */
function refreshNotice() {
  if (notice.hidden || !sections[step]) return;
  if (!$$('.field.is-invalid', sections[step]).length) showNotice('');
}

/* ── review ──────────────────────────────────────────────────────────── */
function longDate(v) {
  if (!v) return '';
  return new Date(v + 'T12:00:00').toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' });
}
function buildReview() {
  const groups = [
    ['Your services', 'about', [['Banking service', SERVICE_NAME[val('bmo_service_radio')] || '']]],
    ['Your details', 'about', [['Name', [val('first_name'), val('last_name')].filter(Boolean).join(' ')], ['Email', val('email')], ['Phone', val('phone_number')], ['Current country', val('current_country')]]],
    ['Your arrival', 'arrival', [['Destination', [val('city_in_canada'), val('province_territory')].filter(Boolean).join(', ')], ['Expected arrival', longDate(val('expected_arrival'))]]]
  ];
  $('#review-summary').innerHTML = groups.map(([title, go, rows]) => `<div class="sum-group"><div class="sum-head"><h3>${esc(title)}</h3>
    <button type="button" class="sum-edit" data-goto="${go}" aria-label="Edit ${esc(title.toLowerCase())}">Edit</button></div>
    <dl class="sum-list">${rows.map(([k, v]) => `<div class="sum-row"><dt>${esc(k)}</dt><dd class="${v ? '' : 'empty'}">${v ? esc(v) : '—'}</dd></div>`).join('')}</dl></div>`).join('');
}

/* ── step tracker ────────────────────────────────────────────────────── */
function renderSteppers() {
  const done = step === 'done';
  const cur = done ? STEPS.length : STEPS.indexOf(step);
  const html = STEPS.map((id, i) => {
    const cls = i < cur ? 'is-done' : i === cur ? 'is-current' : 'is-todo';
    const can = !done && reached.has(id) && i !== cur;
    const num = `<span class="st-num">${i < cur ? icon('check') : i + 1}</span>`;
    const attrs = `type="button" class="st-btn" data-goto="${id}" ${can ? '' : 'disabled'} ${i === cur ? 'aria-current="step"' : ''}`;
    if (DESIGN === 'blue') {
      return `<li class="st ${cls}"><button ${attrs} aria-label="${esc(`Step ${i + 1}: ${META[id].title}${i < cur ? ', done' : ''}`)}">${num}<span class="st-title">${esc(META[id].title)}</span></button></li>`;
    }
    return `<li class="st ${cls}"><button ${attrs}>${num}<span class="st-title">${esc(META[id].title)}${i < cur ? '<span class="sr-only">, done</span>' : ''}</span>${can && i < cur ? '<span class="st-edit" aria-hidden="true">Edit</span>' : ''}</button></li>`;
  }).join('');
  $$('[data-stepper]').forEach((ol) => { ol.innerHTML = html; });
  if (DESIGN === 'blue') {
    const ol = $('[data-stepper]'), now = $('.st.is-current', ol);
    if (now) ol.scrollLeft = now.offsetLeft - (ol.clientWidth - now.offsetWidth) / 2;
  } else {
    $('[data-pct-bar]').style.width = `${done ? 100 : Math.round(((cur + 1) / STEPS.length) * 100)}%`;
    $('[data-mprog-count]').textContent = done ? 'Finished' : `Step ${cur + 1} of ${STEPS.length}`;
  }
}
const mToggle = $('[data-mprog-toggle]'), mList = $('#mprog-list');
function closeStepList() { if (mList) { mList.hidden = true; mToggle.setAttribute('aria-expanded', 'false'); } }
if (mToggle) mToggle.addEventListener('click', () => { const open = mList.hidden; mList.hidden = !open; mToggle.setAttribute('aria-expanded', String(open)); });

/* ── step display ────────────────────────────────────────────────────── */
function setMeta() {
  $$('[data-meta]').forEach((e) => {
    const i = STEPS.indexOf(e.closest('.step').dataset.step);
    e.innerHTML = `<span class="tag">Canada newcomer services</span><span class="count">Step ${i + 1} of ${STEPS.length}</span>`;
  });
}

function scrollToForm() {
  const a = $$('[data-scroll-anchor]').find((el) => el.offsetParent);
  if (!a) return;
  const top = a.getBoundingClientRect().top;
  const offset = DESIGN === 'apple' ? 66 : 12;
  if (top < offset) window.scrollTo({ top: Math.max(0, top + scrollY - offset), behavior: reduceMotion ? 'auto' : 'smooth' });
}

function showStep(id, { focus = true } = {}) {
  step = id;
  document.documentElement.dataset.at = id;
  if (id !== 'done') reached.add(id);
  const done = id === 'done';
  $$('.step').forEach((s) => s.classList.toggle('is-active', s.dataset.step === id));
  $('[data-actions]').hidden = done;
  $('[data-draftbar]').hidden = done;
  showNotice('');
  applyConditions();
  setMeta();
  if (id === 'review') buildReview();
  btnBack.hidden = STEPS.indexOf(id) <= 0;
  $('[data-next-label]').textContent = id === 'review' ? 'Finish preview' : 'Continue';
  renderSteppers();
  closeStepList();
  if (focus) {
    scrollToForm();
    const h = $('.step-title', sections[id]);
    if (h) h.focus({ preventScroll: true });
  }
  $('[data-announce]').textContent = done ? 'The new journey is ready.' : `Step ${STEPS.indexOf(id) + 1} of ${STEPS.length}: ${META[id].title}`;
  if (!done && focus) saveDraft();
}

function next() {
  if (!validate(step)) return;
  const i = STEPS.indexOf(step);
  if (i === STEPS.length - 1) return finish();
  showStep(STEPS[i + 1]);
}
function back() {
  const i = STEPS.indexOf(step);
  if (i > 0) showStep(STEPS[i - 1]);
}

function finish() {
  clearDraft();
  showStep('done');
  burst();
}

function restart() {
  form.reset();
  clearDraft();
  savedEl.textContent = '';
  reached = new Set(['about']);
  $$('.field', form).forEach((f) => setFieldError(f, ''));
  syncChecked();
  syncFloats();
  showStep('about');
}

/* a short burst of logo-coloured confetti (blue design only) */
function burst() {
  const box = $('.confetti');
  if (!box || reduceMotion) return;
  const colours = ['#1362A6', '#237FC2', '#479DD6', '#0A2C4E', '#A6BFC3'];
  box.innerHTML = Array.from({ length: 34 }, (_, k) => {
    const a = (Math.PI * 2 * k) / 34 + Math.random() * 0.4;
    const d = 110 + Math.random() * 150;
    return `<i style="--x:${Math.round(Math.cos(a) * d)}px;--y:${Math.round(Math.sin(a) * d - 40)}px;--r:${Math.round(Math.random() * 540 - 270)}deg;background:${colours[k % 5]};animation-delay:${(Math.random() * 0.12).toFixed(2)}s"></i>`;
  }).join('');
}

/* ── draft: only when asked for, on this device, for 7 days (as in V5) ── */
const draftFields = () => $$('input[name], select[name]', form).filter((el) => el.type !== 'checkbox');
function saveDraft() {
  if (!remember.checked) return;
  try {
    const data = draftFields().map((el) => ({ name: el.name, value: el.value, radio: el.type === 'radio', checked: el.checked }));
    localStorage.setItem(DRAFT_KEY, JSON.stringify({ data, step: STEPS.includes(step) ? step : 'about', reached: [...reached], expiry: Date.now() + 7 * 86400000 }));
    savedEl.textContent = 'Draft saved on this device';
  } catch (e) { savedEl.textContent = 'Draft storage unavailable'; }
}
function clearDraft() {
  try { localStorage.removeItem(DRAFT_KEY); } catch (e) {}
  remember.checked = false;
  savedEl.textContent = 'Draft deleted';
}
function restoreDraft() {
  try {
    const d = JSON.parse(localStorage.getItem(DRAFT_KEY) || 'null');
    if (d && d.expiry > Date.now()) {
      draftFields().forEach((el) => {
        const v = d.data.find((x) => x.name === el.name && (!x.radio || x.value === el.value));
        if (v) { if (v.radio) el.checked = v.checked; else el.value = v.value; }
      });
      step = STEPS.includes(d.step) ? d.step : 'about';
      reached = new Set(d.reached || [step]);
      remember.checked = true;
      savedEl.textContent = 'Saved draft restored';
      return true;
    }
    if (d) localStorage.removeItem(DRAFT_KEY);
  } catch (e) {}
  return false;
}
const saveSoon = debounce(saveDraft, 300);

/* ── events ──────────────────────────────────────────────────────────── */
remember.addEventListener('change', () => { remember.checked ? saveDraft() : clearDraft(); });
$('#clearDraft').addEventListener('click', clearDraft);

form.addEventListener('change', (e) => {
  const ff = e.target.closest('.field.float'); if (ff) syncFloat(ff);
  syncChecked();
  applyConditions();
  const field = e.target.closest('.field');
  if (field && field.classList.contains('is-invalid')) setFieldError(field, checkField(field));
  refreshNotice();
  saveSoon();
});
form.addEventListener('input', (e) => {
  const ff = e.target.closest('.field.float'); if (ff) syncFloat(ff);
  const field = e.target.closest('.field');
  if (field && field.classList.contains('is-invalid') && !checkField(field)) setFieldError(field, '');
  refreshNotice();
  saveSoon();
});
document.addEventListener('click', (e) => {
  const go = e.target.closest('[data-goto]');
  if (go && !go.disabled) { e.preventDefault(); showStep(go.dataset.goto); return; }
  if (e.target.closest('[data-restart]')) restart();
});
btnNext.addEventListener('click', next);
btnBack.addEventListener('click', back);
/* Enter in a text field moves on instead of submitting a half-filled form */
form.addEventListener('keydown', (e) => {
  if (e.key !== 'Enter' || e.isComposing) return;
  if (e.target.matches('input:not([type="checkbox"]):not([type="radio"])')) { e.preventDefault(); next(); }
});
form.addEventListener('submit', (e) => e.preventDefault());

/* ── demo hooks for screenshots: ?fill=1&step=<about|arrival|review|done>&status=<value>&product=<value> ── */
function demoFill() {
  const set = (id, v) => { const el = document.getElementById(id); if (el) el.value = v; };
  const radio = (name, v) => { const r = $$(`[name="${name}"]`, form).find((x) => x.value === v); if (r) r.checked = true; };
  const inDays = (n) => { const d = new Date(); d.setDate(d.getDate() + n); return isoDay(d); };
  if (params.get('product')) radio('bmo_service_radio', params.get('product'));
  set('f-first', 'Aarav'); set('f-last', 'Sharma'); set('f-email', 'aarav.sharma@example.com'); set('f-phone', '+91 98765 43210');
  set('f-country', 'India'); set('f-status', params.get('status') || 'Student');
  radio('is_14_or_older', 'Yes'); radio('applying_for_self', 'Yes');
  set('f-arrival', inDays(120)); set('f-province', 'Ontario'); set('f-city', 'Toronto');
  set('f-school', 'University of Toronto'); radio('has_admission_letter', 'Yes'); set('f-employer', 'Shopify');
  radio('has_valid_passport', 'Yes'); radio('existing_bmo_relationship', 'No'); radio('initial_funds', 'Yes');
}

/* ── boot ────────────────────────────────────────────────────────────── */
const restored = !params.has('step') && restoreDraft();
if (params.get('fill')) demoFill();
applyConditions();
syncChecked();
syncFloats();
addEventListener('resize', debounce(fitLabels, 120));
if (document.fonts) document.fonts.ready.then(fitLabels);
let start = restored ? step : 'about';
const asked = params.get('step');
if (asked && (STEPS.includes(asked) || asked === 'done')) {
  start = asked;
  (asked === 'done' ? STEPS : STEPS.slice(0, STEPS.indexOf(asked) + 1)).forEach((s) => reached.add(s));
}
showStep(start, { focus: false });
if (start === 'done') burst();
})();
