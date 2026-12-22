// Android: reading body is 17sp at the default step (iOS is 18pt).
const SIZES = [15, 16, 17, 19, 22];
const TITLES = [28, 30, 32, 35, 38];
const SIZE_NAMES = ['Extra small', 'Small', 'Medium', 'Large', 'Extra large'];
const READ = "'Newsreader', Georgia, serif";
const UI = "'Poppins', system-ui, sans-serif";
const SYS = "'Roboto', system-ui, sans-serif";
const PAIRS = [/*PAIRS*/];

function bool(v) { return v === true || v === 'true'; }

// Android 14+ grows small text more than large text when the phone's font size goes up.
const FS_FROM = [8, 10, 12, 14, 18, 20, 24, 30, 100];
const FS_TO = {
  1.3: [10.4, 13, 15.6, 18.8, 21.6, 23.6, 26.4, 30, 100],
  1.5: [12, 15, 18, 22, 24, 26, 28, 30, 100],
  2: [16, 20, 24, 26, 30, 34, 36, 38, 100],
};
function scaleFont(s, k) {
  const to = FS_TO[k];
  if (!to) return s;
  if (s <= 8) return s * to[0] / 8;
  for (let i = 1; i < FS_FROM.length; i++) {
    if (s <= FS_FROM[i]) return to[i - 1] + (to[i] - to[i - 1]) * (s - FS_FROM[i - 1]) / (FS_FROM[i] - FS_FROM[i - 1]);
  }
  return s;
}

function theme(dark, ink) {
  const t = !dark ? {
    bg: '#F3F1EC', fade: 'rgba(243,241,236,0)', sheet: '#EAE7E0', ink: '#24221F', muted: '#66625B', sage: '#4A5E50', outline: '#7E7A72', hair: '#D8D4CB', pill: '#D0D9CE',
    scrim: 'rgba(36,34,31,0.28)', cardEdge: '#D8D4CB', onAcc: '#F3F1EC', snackBg: '#2E2C28', snackInk: '#F3F1EC', snackAct: '#A3B8A7',
    sysBg: '#F1F1F3', sysInk: '#1B1B1F', sysInk2: '#55555C', sysSep: '#D6D6DA', sysTile: '#DFDFE4',
  } : {
    bg: '#151514', fade: 'rgba(21,21,20,0)', sheet: '#1F1F1D', ink: '#E7E3DC', muted: '#A29E96', sage: '#A3B8A7', outline: '#73706A', hair: '#2E2D2A', pill: '#36423A',
    scrim: 'rgba(0,0,0,0.5)', cardEdge: 'transparent', onAcc: '#151514', snackBg: '#E7E3DC', snackInk: '#24221F', snackAct: '#4A5E50',
    sysBg: '#26262A', sysInk: '#E5E5EA', sysInk2: '#B0B0B8', sysSep: '#3D3D43', sysTile: '#3B3B41',
  };
  t.acc = ink ? t.ink : t.sage;
  if (ink) { t.pill = dark ? '#3A3936' : '#DCD8CF'; t.snackAct = t.snackInk; }
  return t;
}

/*DEVO*/
class Component extends DCLogic {
  v(k, d) { const s = this.state || {}; return s[k] !== undefined ? s[k] : d; }

  componentDidUpdate(prev) {
    const keys = ['screen', 'date', 'from', 'sheet', 'state', 'reminder', 'textStep', 'spacing', 'bars', 'scroll', 'peek'];
    if (keys.some((k) => prev[k] !== this.props[k])) {
      const reset = {};
      ['tab', 'welcome', 'ro', 'sheet', 'step', 'spacing', 'rem', 'st', 'visited', 'min', 'snack', 'pk', 'tp', 'leave', 'sy'].forEach((k) => { reset[k] = undefined; });
      this.setState(reset);
    }
  }

  applyScroll(el) {
    const want = this.props.scroll;
    if (!el || !want) return;
    this._quietUntil = Date.now() + 2500;
    const top = this.props.bars === 'min' ? 60 : 108;
    const go = () => {
      if (want === 'prayer' || want === 'readings') {
        const a = el.querySelector('[data-anchor="' + want + '"]');
        if (a) el.scrollTop = a.offsetTop - top + (want === 'prayer' ? 36 : -20);
      } else {
        el.scrollTop = Number(want) || 0;
      }
    };
    go();
    setTimeout(go, 400);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(go);
  }

  // Both bars hide when reading down and return when scrolling up.
  scrolled(key, e, extra) {
    const y = e.currentTarget.scrollTop;
    this._ly = this._ly || {};
    const last = this._ly[key] || 0;
    this._ly[key] = y;
    const quiet = (this._quietUntil && Date.now() < this._quietUntil) || this.v('sheet', this.props.sheet || 'none') !== 'none';
    const cur = this.v('min', this.props.bars === 'min');
    let min = cur;
    if (!quiet) {
      if (y > last + 6 && y > 140) min = true;
      else if (y < last - 6 || y < 60) min = false;
    }
    const patch = { ...extra(y) };
    if (min !== cur) patch.min = min;
    if (Object.keys(patch).some((k) => patch[k] !== this.v(k, undefined))) this.setState(patch);
  }

  renderVals() {
    const P = this.props;
    const screen0 = P.screen || 'today';
    const from0 = P.from || 'past';
    const date0 = Number(P.date || TODAY);
    const welcome = this.v('welcome', screen0 === 'welcome');
    const tab = this.v('tab', screen0 === 'reader' ? from0 : (screen0 === 'welcome' ? 'today' : screen0));
    const ro = this.v('ro', screen0 === 'reader' ? { [from0]: date0 } : {});
    const sheet = this.v('sheet', P.sheet || 'none');
    const st = this.v('st', P.state || 'normal');
    const rem = this.v('rem', P.reminder || 'off');
    const granted = this.v('granted', P.reminder === 'on');
    const snackOn = this.v('snack', P.reminder === 'denied');
    const step = this.v('step', Math.min(5, Math.max(1, Number(P.textStep || 3))));
    const spacing = this.v('spacing', P.spacing === 'airy' ? 'airy' : 'comfortable');
    const appearance = this.v('appearance', 'system');
    const dark = appearance === 'system' ? bool(P.dark) : appearance === 'dark';
    const t = theme(dark, P.accent === 'ink');
    const time = this.v('time', { h: 7, m: 0, pm: false });
    const visited = this.v('visited', { [tab]: true });
    const min = this.v('min', P.bars === 'min');

    const readerDay = tab !== 'settings' ? ro[tab] : undefined;
    const inReader = !welcome && !!readerDay;
    const view = welcome ? 'welcome' : (tab === 'settings' ? 'settings' : (inReader ? 'reader' : tab));

    // text sizes
    const K = Number(P.fontScale || 1);
    const sc = (s) => scaleFont(s, K);
    const f = spacing === 'airy' ? 1.8 : 1.6;
    const body = sc(SIZES[step - 1]);
    const verse = sc(SIZES[step - 1] + 2);
    const title = sc(TITLES[step - 1]);
    const r1 = (n) => Math.round(n * 10) / 10;
    const fs = { body: r1(body), bodyLh: Math.round(body * f), verse: r1(verse), verseLh: Math.round(verse * (f - 0.1)), title: r1(title), titleLh: Math.round(title * 1.18) };
    const u = {};
    PAIRS.forEach(([s, l]) => { u['f' + s] = r1(sc(s)); u['l' + s + 'x' + l] = Math.round(l * sc(s) / s); });
    u.barT = Math.min(26, r1(sc(22))); u.barTl = Math.round(u.barT * 1.28); // the full title is on the page, so the bar's copy grows less
    u.dateCol = Math.round(50 * sc(11) / 11);
    u.dateInset = 24 + u.dateCol + 18;
    u.snackY = 24 + Math.max(64, 48 + u.l12x16) + 12;
    const stack = K >= 1.5;

    const set = (o) => this.setState(o);
    const mark = (k) => ({ ...visited, [k]: true });
    const openReader = (day, from) => set({ ro: { ...ro, [from]: day }, tab: from, sheet: 'none', visited: mark(from), readerY: false, min: false, snack: false });

    const week = [];
    for (let d = 13; d <= 19; d++) {
      const sel = d === TODAY;
      const fut = d > TODAY;
      week.push({
        letter: WD[wdOf(d)].slice(0, 1), num: d, aria: (sel ? 'Today, ' : '') + WDL[wdOf(d)] + ' ' + d + ' December',
        cur: sel ? 'date' : 'false', disabled: fut, opacity: fut ? 0.45 : 1, cursor: fut ? 'default' : 'pointer',
        weight: sel ? 500 : 300, color: sel ? t.acc : t.ink, dot: sel ? t.acc : 'transparent',
        pick: () => { if (!fut && !sel) openReader(d, 'today'); },
      });
    }

    const past = [];
    for (let d = TODAY; d >= 1; d--) {
      const dv = d === TODAY ? REAL : { title: PH[d][0], ref: PH[d][1] };
      past.push({ day: d, wd: d === TODAY ? 'TODAY' : WD[wdOf(d)], title: dv.title, ref: dv.ref + ' · KJV', dateColor: d === TODAY ? t.acc : t.muted, open: () => openReader(d, 'past') });
    }

    const curDay = inReader ? readerDay : TODAY;
    const month = [];
    for (let i = 0; i < 35; i++) {
      const d = i - 1;
      if (d < 1 || d > 31) { month.push({ show: false }); continue; }
      const has = d <= TODAY;
      const sel = d === curDay;
      month.push({
        show: true, label: d, aria: (has ? '' : 'No devotional yet, ') + 'December ' + d, cur: sel ? 'date' : 'false', disabled: !has,
        weight: sel ? 500 : 300, color: sel ? t.acc : t.ink, ring: sel ? t.acc : 'transparent', opacity: has ? 1 : 0.4, cursor: has ? 'pointer' : 'default',
        pick: () => {
          if (!has) return;
          const where = tab === 'settings' ? 'past' : tab;
          if (d === TODAY && where === 'today') set({ sheet: 'none', ro: { ...ro, today: undefined } });
          else openReader(d, where);
        },
      });
    }

    // Material segmented buttons
    const line = '1px solid ' + t.outline;
    const opt = (on, i, stacked, label, pick) => ({
      label, on, aria: on ? 'true' : 'false', weight: on ? 500 : 400, bg: on ? t.pill : 'transparent', color: on ? t.acc : t.ink,
      bl: i && !stacked ? line : '0', bt: i && stacked ? line : '0', pick,
    });
    const steps = SIZE_NAMES.map((name, i) => ({ ...opt(i + 1 === step, i, false, name, () => set({ step: i + 1 })), px: [14, 16, 19, 22, 26][i] }));
    const appear = [['system', 'System'], ['light', 'Light'], ['dark', 'Dark']].map(([k, label], i) => opt(k === appearance, i, stack, label, () => set({ appearance: k })));
    const spacingOpts = [['comfortable', 'Comfortable'], ['airy', 'Airy']].map(([k, label], i) => opt(k === spacing, i, stack, label, () => set({ spacing: k })));

    // Material time picker
    const tp0 = this.v('tp', { ...time, mode: 'h' });
    const onHour = tp0.mode === 'h';
    const nums = [];
    for (let i = 0; i < 12; i++) {
      const a = i * Math.PI / 6;
      const val = onHour ? (i === 0 ? 12 : i) : i * 5;
      const on = onHour ? tp0.h === val : tp0.m === val;
      nums.push({
        label: onHour ? String(val) : String(val).padStart(2, '0'), aria: onHour ? val + " o'clock" : val + ' minutes', on: on ? 'true' : 'false',
        x: Math.round(104 + 100 * Math.sin(a)), y: Math.round(104 - 100 * Math.cos(a)), bg: on ? t.acc : 'transparent', color: on ? t.onAcc : t.ink,
        pick: () => set({ tp: onHour ? { ...tp0, h: val, mode: 'm' } : { ...tp0, m: val } }),
      });
    }
    const pickBox = (on) => ({ bg: on ? t.pill : t.bg, ink: on ? t.acc : t.ink });
    const hb = pickBox(onHour), mb = pickBox(!onHour);
    const tp = {
      nums, hand: 'rotate(' + (onHour ? (tp0.h % 12) * 30 : tp0.m * 6) + 'deg)',
      hText: String(tp0.h), mText: String(tp0.m).padStart(2, '0'), hBg: hb.bg, hInk: hb.ink, mBg: mb.bg, mInk: mb.ink,
      hAria: onHour ? 'true' : 'false', mAria: onHour ? 'false' : 'true',
      hMode: () => set({ tp: { ...tp0, mode: 'h' } }), mMode: () => set({ tp: { ...tp0, mode: 'm' } }),
      amBg: tp0.pm ? 'transparent' : t.pill, amInk: tp0.pm ? t.ink : t.acc, pmBg: tp0.pm ? t.pill : 'transparent', pmInk: tp0.pm ? t.acc : t.ink,
      amAria: tp0.pm ? 'false' : 'true', pmAria: tp0.pm ? 'true' : 'false',
      amPick: () => set({ tp: { ...tp0, pm: false } }), pmPick: () => set({ tp: { ...tp0, pm: true } }),
    };
    const timeLabel = time.h + ':' + String(time.m).padStart(2, '0') + '\u00a0' + (time.pm ? 'PM' : 'AM');

    const tabState = (k) => { const on = tab === k; return { cur: on ? 'page' : 'false', pill: on ? t.pill : 'transparent', color: on ? t.acc : t.ink, weight: on ? 500 : 400 }; };
    const goTab = (k) => () => {
      if (tab === k && ro[k]) set({ ro: { ...ro, [k]: undefined }, min: false });
      else set({ tab: k, visited: mark(k), min: false, snack: false });
    };

    // closing a sheet or dialog; leaving the reminder steps early turns the switch back off
    const closeSheet = () => set({ sheet: 'none', sy: 0, tp: undefined, ...(rem === 'pending' ? { rem: 'off' } : {}) });
    const remShowTime = rem === 'pending' || rem === 'on';

    // system back gesture with the predictive peek
    const pk = this.v('pk', Number(P.peek || 0));
    const side = this.v('side', 'l');
    const leave = this.v('leave', false);
    const drag = this.v('drag', false);
    const peekReader = inReader && sheet === 'none' && (pk > 0 || leave);
    const canBack = !welcome && sheet !== 'alert' && (sheet !== 'none' || inReader || tab !== 'today');
    const popReader = () => ({ ro: { ...ro, [tab]: undefined }, min: false });
    const doBack = () => {
      if (sheet !== 'none') { closeSheet(); return; }
      if (inReader) { set({ ...popReader(), pk: 0, leave: false, drag: false }); return; }
      set({ tab: 'today', visited: mark('today'), min: false, snack: false });
    };
    const eDown = (which) => (e) => {
      const r = e.currentTarget.getBoundingClientRect();
      const k = r.width / 20;
      this._edge = { x: e.clientX, k, top: r.top - 112 * k, side: which };
      try { e.currentTarget.setPointerCapture(e.pointerId); } catch (_) { /* older browsers */ }
      set({ side: which, drag: true, pkY: Math.round((e.clientY - this._edge.top) / k) });
    };
    const eMove = (e) => {
      const g = this._edge;
      if (!g) return;
      const d = (e.clientX - g.x) * (g.side === 'l' ? 1 : -1) / g.k;
      set({ pk: Math.max(0, Math.min(1, d / 200)), pkY: Math.round((e.clientY - g.top) / g.k) });
    };
    const eEnd = (commit) => () => {
      if (!this._edge) return;
      this._edge = null;
      if (!commit || this.v('pk', 0) < 0.3) { set({ pk: 0, drag: false }); return; }
      if (sheet === 'none' && inReader) {
        set({ pk: 1, leave: true, drag: false });
        setTimeout(() => this.setState((s) => (s.leave ? { ...popReader(), pk: 0, leave: false } : {})), 230);
      } else {
        set({ pk: 0, drag: false });
        doBack();
      }
    };
    const dir = side === 'l' ? 1 : -1;

    // dragging a sheet down by its handle
    const sy = this.v('sy', 0);
    const hEnd = () => {
      const g = this._sheetDrag;
      if (!g) return;
      this._sheetDrag = null;
      if (this.v('sy', 0) > 90) closeSheet(); else set({ sy: 0, sdrag: false });
    };

    const hidden = min && (view === 'today' || view === 'reader');
    const show = (b) => (b ? 'visible' : 'hidden');
    return {
      t, fs, u, tp, fRead: READ, fUi: UI, fSys: SYS,
      isWelcome: welcome, showTabs: !welcome,
      mToday: !welcome && (view === 'today' || !!visited.today || (inReader && tab === 'today')), dToday: show(view === 'today' || (peekReader && tab === 'today')),
      mPast: !welcome && (view === 'past' || !!visited.past || (inReader && tab === 'past')), dPast: show(view === 'past' || (peekReader && tab === 'past')),
      mReader: view === 'reader', mSettings: !welcome && (view === 'settings' || !!visited.settings), dSettings: show(view === 'settings'),
      td: devo(TODAY), rd: devo(readerDay || TODAY), todayCaps: 'FRIDAY, DECEMBER 18',
      todayNormal: st === 'normal' || st === 'offline', isOffline: st === 'offline', isEmpty: st === 'empty', isError: st === 'error',
      week, past, month, dow: ['S', 'M', 'T', 'W', 'T', 'F', 'S'], steps, appear, spacingOpts,
      seg2: stack ? 'minmax(0, 1fr)' : 'repeat(2, minmax(0, 1fr))', seg3: stack ? 'minmax(0, 1fr)' : 'repeat(3, minmax(0, 1fr))', timeLabel,
      tab_today: tabState('today'), tab_past: tabState('past'), tab_settings: tabState('settings'),
      go_today: goTab('today'), go_past: goTab('past'), go_settings: goTab('settings'),
      barMove: hidden ? 'translateY(-101%)' : 'none', navMove: hidden ? 'translateY(101%)' : 'none', navVis: hidden ? 'hidden' : 'visible', fadeOp: hidden && !peekReader ? 1 : 0,
      sizeName: SIZE_NAMES[step - 1], spacingName: spacing === 'airy' ? 'Airy' : 'Comfortable',
      appearanceName: appearance === 'system' ? 'System' : (appearance === 'dark' ? 'Dark' : 'Light'),
      remShowTime, remDenied: rem === 'denied' && !snackOn, remNote: rem !== 'denied' || snackOn, remAria: remShowTime ? 'true' : 'false',
      sw: remShowTime ? { track: t.acc, border: t.acc, knob: t.onAcc, size: 24, left: 22, top: 2 } : { track: 'transparent', border: t.outline, knob: t.outline, size: 16, left: 6, top: 6 },
      snackOn, snackDone: () => set({ snack: false }),
      sAa: sheet === 'aa', sMonth: sheet === 'month', sShareP: sheet === 'sharePreview', sShareS: sheet === 'shareSheet', sPre: sheet === 'pre', sTime: sheet === 'time', sAlert: sheet === 'alert',
      todayHair: this.v('todayY', false) ? t.hair : 'transparent',
      pastHair: this.v('pastY', false) ? t.hair : 'transparent', pastTitleOp: this.v('pastY', false) ? 1 : 0,
      readerHair: this.v('readerY', false) ? t.hair : 'transparent', readerTitleOp: this.v('readerY', false) ? 1 : 0,
      setHair: this.v('setY', false) ? t.hair : 'transparent', setTitleOp: this.v('setY', false) ? 1 : 0,
      // peek values
      canBack, peeking: pk > 0 && !leave, eDownL: eDown('l'), eDownR: eDown('r'), eMove, eUp: eEnd(true), eCancel: eEnd(false),
      pkLeft: side === 'l' ? '10px' : 'auto', pkRight: side === 'l' ? 'auto' : '10px', pkY: this.v('pkY', 520), pkOp: Math.min(1, pk * 3),
      peekShade: peekReader ? (leave ? 0 : 0.22 * (1 - pk * 0.6)) : 0,
      rMove: peekReader ? 'translateX(' + Math.round(dir * Math.max(0, 412 * pk * 0.07 - 8 * pk)) + 'px) scale(' + (1 - pk * 0.14).toFixed(3) + ')' : 'none',
      rOp: leave ? 0 : 1, rRadius: peekReader ? 32 : 0, rShadow: peekReader ? '0 16px 48px rgba(0,0,0,0.28)' : 'none',
      rTrans: drag ? 'none' : 'transform 220ms ease-out, opacity 220ms ease-out',
      sheetMove: 'translateY(' + Math.round(sy) + 'px)', sheetTrans: this.v('sdrag', false) ? 'none' : 'transform 220ms ease-out',
      hDown: (e) => {
        this._sheetDrag = { y: e.clientY, k: e.currentTarget.getBoundingClientRect().width / 412 };
        this._dragged = false;
        try { e.currentTarget.setPointerCapture(e.pointerId); } catch (_) { /* older browsers */ }
      },
      hMove: (e) => {
        const g = this._sheetDrag;
        if (!g) return;
        const d = Math.max(0, (e.clientY - g.y) / g.k);
        if (d > 4) this._dragged = true;
        if (this._dragged) set({ sy: d, sdrag: true });
      },
      hUp: hEnd, handleTap: () => { if (this._dragged) { this._dragged = false; return; } closeSheet(); },
      begin: () => set({ welcome: false, tab: 'today', visited: mark('today') }),
      goPast: () => set({ tab: 'past', visited: mark('past'), min: false }),
      back: doBack, closeSheet,
      openAa: () => set({ sheet: 'aa', sy: 0, sdrag: false }), openMonth: () => set({ sheet: 'month', sy: 0, sdrag: false }), openShare: () => set({ sheet: 'sharePreview', sy: 0, sdrag: false }),
      shareNow: () => set({ sheet: 'shareSheet', sy: 0, sdrag: false }),
      openYesterday: () => openReader(TODAY - 1, 'today'), retry: () => set({ st: 'normal' }),
      // reminder: time first, then why, then Android's own question (same order as iOS)
      toggleReminder: () => { if (remShowTime) set({ rem: 'off', snack: false }); else set({ rem: 'pending', sheet: 'time', tp: { ...time, mode: 'h' }, snack: false }); },
      openTime: () => set({ sheet: 'time', tp: { ...time, mode: 'h' } }),
      timeOk: () => {
        const next = { time: { h: tp0.h, m: tp0.m, pm: tp0.pm }, tp: undefined };
        if (rem === 'on') set({ ...next, sheet: 'none' });
        else if (granted) set({ ...next, sheet: 'none', rem: 'on' });
        else set({ ...next, sheet: 'pre', sy: 0, sdrag: false });
      },
      preContinue: () => set({ sheet: 'alert' }),
      allow: () => set({ sheet: 'none', rem: 'on', granted: true, snack: false }),
      deny: () => set({ sheet: 'none', rem: 'denied', snack: true }),
      setTodayEl: (el) => { if (el && el !== this._todayEl) { this._todayEl = el; this.applyScroll(el); } },
      setReaderEl: (el) => {
        if (!el) return;
        const key = tab + ':' + readerDay;
        if (el !== this._readerEl || key !== this._readerKey) {
          const first = !this._readerEl;
          this._readerEl = el; this._readerKey = key;
          if (first) this.applyScroll(el); else el.scrollTop = 0;
        }
      },
      setPastEl: (el) => { if (el && el !== this._pastEl) { this._pastEl = el; if (tab === 'past' && !inReader) this.applyScroll(el); } },
      setSetEl: (el) => { if (el && el !== this._setEl) { this._setEl = el; this.applyScroll(el); } },
      onTodayScroll: (e) => this.scrolled('today', e, (y) => ({ todayY: y > 8 })),
      onReaderScroll: (e) => this.scrolled('reader', e, (y) => ({ readerY: y > 90 })),
      onPastScroll: (e) => { const y = e.currentTarget.scrollTop > 40; if (y !== this.v('pastY', false)) set({ pastY: y }); },
      onSetScroll: (e) => { const y = e.currentTarget.scrollTop > 40; if (y !== this.v('setY', false)) set({ setY: y }); },
    };
  }
}
