/*CONTENT*/const SIZES = [14, 15, 16, 19, 22];
const TITLES = [26, 27, 28, 31, 34];
const SIZE_NAMES = ['Extra small', 'Small', 'Medium', 'Large', 'Extra large'];
const NUN = "'Nunito Sans', system-ui, sans-serif";
const POP = "'Poppins', system-ui, sans-serif";
/*HDR*/const SUN = {
  morning: { top: '150px', bottom: 'auto', right: 40, size: 60 },
  afternoon: { top: '76px', bottom: 'auto', right: 74, size: 52 },
  evening: { top: 'auto', bottom: '18px', right: 118, size: 58 },
};
/*GREET*/// Android's system font size: small text grows more than large text, so big titles don't overflow.
const SP_IN = [8, 10, 12, 14, 18, 20, 24, 30, 100];
const SP_OUT = {
  '115%': [9.2, 11.5, 13.8, 16.4, 19.8, 21.8, 25.2, 30, 100],
  '130%': [10.4, 13, 15.6, 18.8, 21.6, 23.6, 26.4, 30, 100],
  '150%': [12, 15, 18, 22, 24, 26, 28, 30, 100],
  '180%': [14.4, 18, 21.6, 24.4, 27.6, 30.8, 32.8, 34.8, 100],
  '200%': [16, 20, 24, 26, 30, 34, 36, 38, 100],
};
function sp(n, scale) {
  const out = SP_OUT[scale];
  if (!out) return n;
  let i = 1;
  while (i < SP_IN.length - 1 && n > SP_IN[i]) i++;
  const k = (n - SP_IN[i - 1]) / (SP_IN[i] - SP_IN[i - 1]);
  return Math.round((out[i - 1] + k * (out[i] - out[i - 1])) * 10) / 10;
}
const SP_USED = /*SP*/;

function bool(v) { return v === true || v === 'true'; }

/*THEME*//*DEVO*/class Component extends DCLogic {
  v(k, d) { const s = this.state || {}; return s[k] !== undefined ? s[k] : d; }

  componentDidUpdate(prev) {
    const keys = ['screen', 'date', 'sheet', 'state', 'reminder', 'textStep', 'done', 'anchor', 'offer', 'peek', 'snack'];
    if (keys.some((k) => prev[k] !== this.props[k])) {
      const clear = {};
      Object.keys(this.state || {}).forEach((k) => { clear[k] = undefined; });
      this.setState(clear);
    }
  }

  topIn(a, el) {
    let y = 0; let n = a;
    while (n && n !== el) { y += n.offsetTop; n = n.offsetParent; }
    return y;
  }

  // Opens the page at one part. Stops correcting as soon as the reader scrolls by hand.
  scrollTo(el, anchor) {
    let set = null;
    const go = () => {
      if (set !== null && Math.abs(el.scrollTop - set) > 2) return;
      if (anchor === 'end') el.scrollTop = el.scrollHeight;
      else if (/^[0-9]+$/.test(String(anchor))) el.scrollTop = Number(anchor);
      else {
        const a = el.querySelector('[data-anchor="' + anchor + '"]');
        if (a) el.scrollTop = Math.max(0, this.topIn(a, el) - 124);
      }
      set = el.scrollTop; this._lastTop = set;
    };
    go();
    [120, 500, 1500].forEach((ms) => setTimeout(go, ms));
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(go);
  }

  // A part ticks once it has been on screen, so jumping to Prayer doesn't tick the parts above it.
  checkTicks(el) {
    if (!el || !this._readIsToday) return;
    const top = el.scrollTop;
    const lo = Math.min(this._lastTop === undefined ? top : this._lastTop, top) + 112;
    const hi = top + el.clientHeight - 88;
    this._lastTop = top;
    const ticks = this.v('ticks', this._ticks0 || {});
    const q = (k) => el.querySelector('[data-anchor="' + k + '"]');
    const seen = (y) => y > lo && y < hi;
    const next = { ...ticks };
    const v = q('verse'); if (v && seen(this.topIn(v, el) + v.offsetHeight / 2)) next.verse = true;
    const r = q('readings'); if (r && seen(this.topIn(r, el))) next.devo = true;
    const p = q('prayer'); if (p && seen(this.topIn(p, el) + p.offsetHeight)) next.prayer = true;
    if (next.verse !== ticks.verse || next.devo !== ticks.devo || next.prayer !== ticks.prayer) this.setState({ ticks: next });
  }

  renderVals() {
    const P = this.props;
    const set = (o) => this.setState(o);
    const screen0 = P.screen || 'today';
    const date0 = Number(P.date || TODAY);
    const tod = SUN[P.tod] ? P.tod : 'morning';
    const scale = P.fontScale || '100%';
    const welcome = this.v('welcome', screen0 === 'welcome');
    const complete = this.v('complete', screen0 === 'complete');
    const tab = this.v('tab', screen0 === 'reader' ? 'past' : (['past', 'settings'].includes(screen0) ? screen0 : 'today'));
    const ro = this.v('ro', screen0 === 'reader' ? { past: date0 } : (screen0 === 'read' ? { today: TODAY } : {}));
    const anchorReq = this.v('anchorReq', { key: 'p', anchor: P.anchor || P.scroll || '' });
    const sheet = this.v('sheet', P.sheet || 'none');
    const st = this.v('st', P.state || 'normal');
    const rem = this.v('rem', P.reminder || 'off');
    const snack = this.v('snack', bool(P.snack));
    const step = this.v('step', Math.min(5, Math.max(1, Number(P.textStep || 3))));
    const appearance = this.v('appearance', 'system');
    const dark = appearance === 'system' ? bool(P.dark) : appearance === 'dark';
    const t = theme(dark);
    const time = this.v('time', { h: 6, m: 30, pm: false });
    const visited = this.v('visited', { [tab]: true });
    const done0 = P.done || 'none';
    this._ticks0 = done0 === 'all' ? { verse: true, devo: true, prayer: true } : (done0 === 'some' ? { verse: true } : {});
    const ticks = this.v('ticks', this._ticks0);
    const offer = this.v('offer', P.offer || 'ask');

    const readerDay = tab !== 'settings' ? ro[tab] : undefined;
    const inReader = !welcome && !complete && !!readerDay;
    const view = welcome ? 'welcome' : (complete ? 'complete' : (tab === 'settings' ? 'settings' : (inReader ? 'reader' : tab)));
    this._readIsToday = inReader && readerDay === TODAY;

    const z = {};
    SP_USED.forEach((n) => { z['f' + n] = sp(n, scale); });
    z.day = Math.max(52, Math.ceil(z.f11 * 1.18 + z.f20 * 1.1 + 18));
    z.num = Math.max(28, Math.ceil(z.f13 * 1.7));
    z.app = scale === '100%' ? 80 : 120;
    const roomy = ['100%', '115%', '130%'].includes(scale);
    const lift = roomy ? 0 : 150;
    z.wSun = 300 - lift; z.wFade = 380 - lift; z.wTop = 484 - lift;
    const body = sp(SIZES[step - 1], scale);
    const fs = { body, verse: sp(SIZES[step - 1] + 1, scale), bless: sp(SIZES[step - 1] + 3, scale), title: sp(TITLES[step - 1], scale), numTop: Math.round((body * 1.55 - z.num) / 2) };
    const navH = Math.round(Math.max(64, 32 + 2 + z.f12 * 1.33 + 12)) + 24;

    const mark = (k) => ({ ...visited, [k]: true });
    const openReader = (day, from, anchor) => set({ ro: { ...ro, [from]: day }, tab: from, sheet: 'none', snack: false, visited: mark(from), readY: false, anchorReq: { key: String(Date.now()), anchor: anchor || '' } });

    const week = [];
    for (let d = 13; d <= 19; d++) {
      const sel = d === TODAY;
      const fut = d > TODAY;
      week.push({
        letter: WD[wdOf(d)][0], num: d, aria: (sel ? 'Today, ' : '') + WDL[wdOf(d)] + ' ' + d + ' December',
        disabled: fut, opacity: fut ? 0.45 : 1, cursor: fut ? 'default' : 'pointer', weight: sel ? 800 : 600,
        bg: sel ? '#FFD700' : 'transparent', color: sel ? '#2B2420' : t.ink,
        glow: sel ? '0 0 0 4px rgba(255,215,0,0.22), 0 4px 14px rgba(255,190,0,0.35)' : 'none',
        pick: () => { if (!fut) openReader(d, 'today'); },
      });
    }

    const path = [['verse', 'Key verse', '1 min'], ['devo', 'Devotional', '4 min'], ['prayer', 'Prayer', '2 min']].map(([k, label, tm], i) => {
      const on = !!ticks[k];
      return {
        label, time: tm, isVerse: k === 'verse', isDevo: k === 'devo', isPrayer: k === 'prayer', aria: label + ', about ' + tm + (on ? ', done' : ''),
        checked: on ? 'true' : 'false', tickAria: label + ' done',
        divider: i === 0 ? '0' : '1px solid ' + t.hair,
        ring: on ? '0' : '1.5px solid ' + t.outline, fill: on ? t.tick : 'transparent',
        checkOp: on ? 1 : 0, checkScale: on ? 1 : 0.4,
        toggle: () => set({ ticks: { ...ticks, [k]: !on } }),
        open: () => { set({ ticks: { ...ticks, [k]: true } }); openReader(TODAY, 'today', k); },
      };
    });
    const nDone = ['verse', 'devo', 'prayer'].filter((k) => ticks[k]).length;
    const allDone = nDone === 3;
    const nextKey = !ticks.verse ? 'verse' : (!ticks.devo ? 'devo' : 'prayer');

    const past = [];
    for (let d = TODAY; d >= 1; d--) {
      const isT = d === TODAY;
      const dv = isT ? REAL : { title: PH[d][0], ref: PH[d][1] };
      const read = isT ? allDone : !!READ[d];
      past.push({
        day: d, wd: WD[wdOf(d)], title: dv.title, ref: dv.ref + ' · KJV', todayEnd: isT && roomy, todayBelow: isT && !roomy, read: read && !(isT && roomy), chev: !read && !(isT && roomy),
        aria: WDL[wdOf(d)] + ' ' + d + ' December: ' + dv.title + (isT ? ', today' : '') + (read ? ', read' : ''),
        circleBg: isT ? '#FFD700' : t.goldTint, circleInk: isT ? '#2B2420' : t.ink, circleInk2: isT ? '#2B2420' : t.ink2,
        open: () => openReader(d, 'past'),
      });
    }

    const curDay = inReader ? readerDay : TODAY;
    const month = [];
    for (let i = 0; i < 35; i++) {
      const d = i - 1;
      if (d < 1 || d > 31) { month.push({ show: false }); continue; }
      const has = d <= TODAY;
      const sel = d === curDay;
      month.push({
        show: true, label: d, aria: (has ? '' : 'No devotional yet, ') + 'December ' + d, disabled: !has,
        weight: sel ? 800 : 600, bg: sel ? '#FFD700' : 'transparent', color: sel ? '#2B2420' : t.ink,
        glow: sel ? '0 0 0 3px rgba(255,215,0,0.22)' : 'none', opacity: has ? 1 : 0.4, cursor: has ? 'pointer' : 'default',
        dot: has && !sel ? t.accent : 'transparent',
        pick: () => {
          if (!has) return;
          const where = tab === 'settings' ? 'past' : tab;
          if (d === TODAY && where === 'today') set({ sheet: 'none', ro: { ...ro, today: undefined } });
          else openReader(d, where);
        },
      });
    }

    // Connected button group: the chosen segment is a full pill, the rest keep small inner corners.
    const seg = (on, i, n) => ({
      aria: on ? 'true' : 'false', bg: on ? t.accent : t.segOff, color: on ? t.onAccent : t.ink,
      radius: on ? '24px' : [i === 0 ? '24px' : '8px', i === n - 1 ? '24px' : '8px', i === n - 1 ? '24px' : '8px', i === 0 ? '24px' : '8px'].join(' '),
    });
    const steps = SIZES.map((_, i) => ({ name: SIZE_NAMES[i], glyph: [14, 16, 19, 23, 28][i], ...seg(i + 1 === step, i, 5), pick: () => set({ step: i + 1 }) }));
    const appear = [['system', 'System'], ['light', 'Dawn'], ['dark', 'Dusk']].map(([k, label], i) => ({ label, ...seg(k === appearance, i, 3), pick: () => set({ appearance: k }) }));

    const pad = (n) => String(n).padStart(2, '0');
    const timeLabel = time.h + ':' + pad(time.m) + ' ' + (time.pm ? 'PM' : 'AM');
    const d = this.v('draft', { ...time, mode: 'h' });
    const dset = (o) => set({ draft: { ...d, ...o } });
    const hourMode = d.mode === 'h';
    const at = hourMode ? d.h % 12 : d.m / 5;
    const tp = {
      hh: String(d.h), mm: pad(d.m), hhAria: 'Hour, ' + d.h, mmAria: 'Minute, ' + d.m, hhOn: hourMode ? 'true' : 'false', mmOn: hourMode ? 'false' : 'true',
      hhPick: () => dset({ mode: 'h' }), mmPick: () => dset({ mode: 'm' }),
      hhBg: hourMode ? t.navPill : t.track, mmBg: hourMode ? t.track : t.navPill, hhInk: t.ink, mmInk: t.ink,
      amOn: d.pm ? 'false' : 'true', pmOn: d.pm ? 'true' : 'false', am: () => dset({ pm: false }), pm: () => dset({ pm: true }),
      amBg: d.pm ? 'transparent' : t.navPill, pmBg: d.pm ? t.navPill : 'transparent', amInk: t.ink, pmInk: t.ink,
      angle: at * 30, dialAria: hourMode ? 'Hour' : 'Minute',
      dial: Array.from({ length: 12 }, (_, i) => {
        const a = i * Math.PI / 6;
        const on = i === at;
        const n = hourMode ? (i || 12) : i * 5;
        return {
          label: hourMode ? String(n) : pad(n), aria: n + (hourMode ? " o'clock" : ' minutes'), on: on ? 'true' : 'false',
          x: Math.round(104 + 100 * Math.sin(a)), y: Math.round(104 - 100 * Math.cos(a)),
          bg: on ? t.accent : 'transparent', ink: on ? t.onAccent : t.ink,
          pick: () => dset(hourMode ? { h: n, mode: 'm' } : { m: n }),
        };
      }),
      ok: () => set({ time: { h: d.h, m: d.m, pm: d.pm }, sheet: 'none', draft: undefined }),
    };

    const tabState = (k) => {
      const on = tab === k;
      return { cur: on ? 'page' : 'false', bg: on ? t.navPill : 'transparent', color: on ? t.accent : t.ink2, weight: on ? 800 : 600, fill: on ? 'currentColor' : 'none', line: on ? t.navPill : 'currentColor', knob: on ? 'currentColor' : t.nav };
    };
    const goTab = (k) => () => {
      if (tab === k && ro[k]) set({ ro: { ...ro, [k]: undefined } });
      else set({ tab: k, visited: mark(k), snack: false });
    };

    const closeSheet = () => set({ sheet: 'none', draft: undefined, sheetDrop: 0 });
    const finishDone = () => set({ complete: false, tab: 'today', ro: { ...ro, today: undefined }, visited: mark('today'), snack: false });
    const back = () => set({ ro: { ...ro, [tab]: undefined }, visited: mark(tab) });
    const goBack = () => {
      if (sheet !== 'none') closeSheet();
      else if (view === 'complete') finishDone();
      else if (view === 'reader') back();
      else if (tab !== 'today') set({ tab: 'today', visited: mark('today'), snack: false });
    };

    // System back gesture. The Reader shrinks under the finger and the page behind it peeks out.
    const g = this.v('g', P.peek ? { p: Number(P.peek), side: 'left', y: 430, still: true } : null);
    const unit = (e) => e.currentTarget.parentElement.getBoundingClientRect();
    const edgeStart = (side) => (e) => {
      const box = unit(e); const k = box.width / 412;
      try { e.currentTarget.setPointerCapture(e.pointerId); } catch (err) { /* a lost pointer just cancels */ }
      this._edge = { x: e.clientX, k, side };
      set({ g: { p: 0, side, y: (e.clientY - box.top) / k } });
    };
    const edgeEnd = (commit) => () => {
      if (!this._edge) return;
      this._edge = null;
      const p = this._p || 0; this._p = 0;
      set({ g: null });
      if (commit && p > 0.35) goBack();
    };
    const peeking = !!g && view === 'reader' && sheet === 'none';
    const pp = peeking ? g.p : 0;
    const dir = g && g.side === 'right' ? -1 : 1;
    const peek = { x: Math.round(21 * pp * dir), s: 1 - 0.14 * pp, r: pp ? 32 : 0, dim: 0.75, shadow: pp ? '0 10px 40px rgba(0,0,0,0.28)' : 'none', tr: g ? 'none' : 'transform 260ms cubic-bezier(.2,.9,.3,1.1), border-radius 260ms' };

    const remOn = rem === 'on';
    const deny = () => {
      if (this.v('alertFrom', 'settings') === 'offer') set({ sheet: 'none', rem: 'denied', offer: 'no', snack: true });
      else set({ sheet: 'none', rem: 'denied', snack: true });
    };
    const behind = (k) => !welcome && tab === k && (view === k || peeking);
    const visible = (k) => (behind(k) ? 'visible' : 'hidden');
    const showTabs = !welcome && view !== 'complete';
    return {
      t, z, fs, fUi: P.font === 'Poppins' ? POP : NUN,
      hdrBg: HDR[dark ? 'dark' : 'light'][tod], sun: SUN[tod], greeting: GREET[tod], clock: CLOCK[tod],
      handle: sheet === 'shareSheet' ? t.sysInk : t.ink,
      isWelcome: welcome, isComplete: view === 'complete', showTabs, navPad: navH + 24,
      mToday: !welcome && (tab === 'today' || !!visited.today), visToday: visible('today'),
      mPast: !welcome && (tab === 'past' || !!visited.past), visPast: visible('past'),
      mSettings: !welcome && (tab === 'settings' || !!visited.settings), visSettings: visible('settings'),
      mReader: view === 'reader', peeking, peek,
      canBack: !welcome && (view !== 'today' || sheet !== 'none'),
      edge_left: edgeStart('left'), edge_right: edgeStart('right'),
      edgeMove: (e) => {
        if (!this._edge) return;
        const { x, k, side } = this._edge;
        const dx = (e.clientX - x) / k * (side === 'left' ? 1 : -1);
        this._p = Math.min(1, Math.max(0, dx / 140));
        const box = unit(e);
        set({ g: { p: this._p, side, y: (e.clientY - box.top) / k } });
      },
      edgeUp: edgeEnd(true), edgeCancel: edgeEnd(false),
      arrowOn: !!g && g.p > 0.05, arrow: { side: g ? g.side : 'left', x: g ? Math.round(-30 + 38 * Math.min(1, g.p * 1.6)) : 0, y: g ? Math.round(Math.min(780, Math.max(120, g.y - 22))) : 0 },
      rd: devo(readerDay || TODAY), sc: shareCard(readerDay || TODAY), showFinish: this._readIsToday,
      backAria: tab === 'past' ? 'Back to Past' : 'Back to Today',
      blessBg: dark ? 'linear-gradient(165deg, #2A2540 0%, #3B2A3A 100%)' : 'linear-gradient(165deg, #FFF1E6 0%, #FDE3DC 60%, #F1ECF8 100%)',
      todayNormal: st === 'normal' || st === 'offline', isOffline: st === 'offline', isEmpty: st === 'empty', isError: st === 'error',
      week, path, allDone, notAllDone: !allDone, startLabel: nDone === 0 ? "Read today's devotional" : 'Continue reading',
      past, month, dow: ['S', 'M', 'T', 'W', 'T', 'F', 'S'], steps, appear, tp,
      timeLabel, isAm: !time.pm, isPm: time.pm,
      timeIconBg: time.pm ? 'rgba(120,110,180,0.16)' : 'rgba(255,215,0,0.28)', timeIconInk: time.pm ? (dark ? '#C9C2F0' : '#4E4690') : (dark ? '#FFD700' : '#8A6A00'),
      tab_today: tabState('today'), tab_past: tabState('past'), tab_settings: tabState('settings'),
      go_today: goTab('today'), go_past: goTab('past'), go_settings: goTab('settings'),
      sizeName: SIZE_NAMES[step - 1], appearanceName: appearance === 'system' ? 'System' : (appearance === 'dark' ? 'Dusk' : 'Dawn'),
      remOn, remAria: remOn ? 'true' : 'false',
      sw: remOn ? { track: t.accent, line: t.accent, left: 22, size: 24, mt: -12, knob: t.onAccent === '#FFFFFF' ? '#FFFFFF' : '#1B1A24' } : { track: t.swOff, line: t.outline, left: 6, size: 16, mt: -8, knob: t.ink2 },
      offerAsk: offer === 'ask', offerSet: offer === 'set',
      snackOn: snack && (view === 'settings' || view === 'complete'), snackBottom: showTabs ? navH + 12 : 36, snackClose: () => set({ snack: false }),
      sAa: sheet === 'aa', sMonth: sheet === 'month', sShareP: sheet === 'sharePreview', sShareS: sheet === 'shareSheet', sPre: sheet === 'pre', sAlert: sheet === 'alert', sTime: sheet === 'time',
      todayBarOp: this.v('todayY', false) ? 1 : 0,
      pastBarOp: this.v('pastY', false) ? 1 : 0, pastBarBg: this.v('pastY', false) ? t.barTint : t.bgClear,
      setBarOp: this.v('setY', false) ? 1 : 0, setBarBg: this.v('setY', false) ? t.barTint : t.bgClear,
      readTitleOp: this.v('readY', false) ? 1 : 0, readBarBg: this.v('readY', false) ? t.barTint : t.bgClear,
      begin: () => set({ welcome: false, tab: 'today', visited: mark('today') }),
      goPast: () => set({ tab: 'past', visited: mark('past') }), back,
      startReading: () => openReader(TODAY, 'today', allDone ? 'top' : nextKey),
      finish: () => set({ complete: true, ticks: { verse: true, devo: true, prayer: true }, ro: { ...ro, [tab]: undefined } }),
      done: finishDone,
      offerNo: () => set({ offer: 'no' }), offerYes: () => set({ sheet: 'alert', alertFrom: 'offer' }),
      openAa: () => set({ sheet: 'aa' }), openMonth: () => set({ sheet: 'month' }), openShare: () => set({ sheet: 'sharePreview' }), openTime: () => set({ sheet: 'time', draft: { ...time, mode: 'h' } }),
      shareNow: () => set({ sheet: 'shareSheet' }), closeSheet,
      sheetDrop: this.v('sheetDrop', 0),
      dragDown: (e) => { try { e.currentTarget.setPointerCapture(e.pointerId); } catch (err) { /* a lost pointer just cancels */ } this._drag = { y: e.clientY, k: e.currentTarget.getBoundingClientRect().width / 412 }; },
      dragMove: (e) => { if (this._drag) set({ sheetDrop: -Math.max(0, Math.round((e.clientY - this._drag.y) / this._drag.k)) }); },
      dragUp: () => { if (!this._drag) return; this._drag = null; if (this.v('sheetDrop', 0) < -80) closeSheet(); else set({ sheetDrop: 0 }); },
      openYesterday: () => openReader(TODAY - 1, 'today'), retry: () => set({ st: 'normal' }),
      toggleReminder: () => { if (remOn) set({ rem: 'off' }); else set({ sheet: 'pre', snack: false }); },
      preContinue: () => set({ sheet: 'alert', alertFrom: 'settings' }),
      allow: () => { if (this.v('alertFrom', 'settings') === 'offer') set({ sheet: 'none', rem: 'on', offer: 'set' }); else set({ sheet: 'time', rem: 'on', draft: { ...time, mode: 'h' } }); },
      deny,
      setTodayEl: (el) => { if (el && el !== this._todayEl) { this._todayEl = el; if (P.scroll && screen0 === 'today') this.scrollTo(el, P.scroll); } },
      setPastEl: (el) => { if (el && el !== this._pastEl) { this._pastEl = el; if (P.scroll && screen0 === 'past') this.scrollTo(el, P.scroll); } },
      setSetEl: (el) => { if (el && el !== this._setEl) { this._setEl = el; if (P.scroll && screen0 === 'settings') this.scrollTo(el, P.scroll); } },
      setReadEl: (el) => {
        if (!el) return;
        const key = tab + ':' + readerDay + ':' + anchorReq.key;
        if (el !== this._readEl || key !== this._readKey) {
          this._readEl = el; this._readKey = key;
          el.scrollTop = 0; this._lastTop = 0;
          if (anchorReq.anchor && anchorReq.anchor !== 'top') this.scrollTo(el, anchorReq.anchor);
          setTimeout(() => { if (this._readEl === el && this._readKey === key) this.checkTicks(el); }, 650);
        }
      },
      onTodayScroll: (e) => { const y = e.currentTarget.scrollTop > 10; if (y !== this.v('todayY', false)) set({ todayY: y }); },
      onPastScroll: (e) => { const y = e.currentTarget.scrollTop > 44; if (y !== this.v('pastY', false)) set({ pastY: y }); },
      onSetScroll: (e) => { const y = e.currentTarget.scrollTop > 44; if (y !== this.v('setY', false)) set({ setY: y }); },
      onReadScroll: (e) => { const el = e.currentTarget; const y = el.scrollTop > 60; if (y !== this.v('readY', false)) set({ readY: y }); this.checkTicks(el); },
    };
  }
}
