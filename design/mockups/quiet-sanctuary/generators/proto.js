const TODAY = 18;
const BODY = [
  { p: [['The scripture above is the word of the Lord to Joshua. It was an emotional time for him. He just lost his master, Moses, and God said to him, "Boy, get over it. It is time to move on and go forward!"', 0]] },
  { p: [['The time to go forward does not always look like it; quite often the things happening around you may not be favourable, but you have to take a step. There is a time to act, and a time to pray.', 0]] },
  { p: [['Below are a few things that may stop you from going forward:', 0]] },
  { n: 1, p: [['Overcarefulness.', 1], [' This is analysis-paralysis. I know of people who are just too careful and make little or no progress. Overcarefulness destroys the passion behind a vision. It is the root of fear.', 0]] },
  { n: 2, p: [['Emotions.', 1], [' Many of us are very emotional, especially when we have gone through hard times. It may be a broken relationship or a loss of any kind. God has asked me to tell you to move on, GO FORWARD.', 0]] },
  { n: 3, p: [['Past failures.', 1], [' Learn from them and move forward. Most of the lessons we learn are from past failures.', 0]] },
  { n: 4, p: [['Obstacles.', 1], [' Oftentimes, obstacles are mirages created by Satan. Many of us assess an obstacle from afar without moving towards it.', 0]] },
  { p: [['One of the obstacles the children of Israel faced was the Red Sea. God said to Moses IT IS NOT TIME TO GET SPIRITUAL AND PRAY.', 0]] },
  { p: [['I want you to know that prayer will not do what faith ought to do!', 1]] },
  { p: [['They needed faith to move forward and not prayer.', 0]] },
];
const REAL = {
  title: 'It is time to go forward',
  ref: 'Joshua 1:1–2',
  verse: "Now after the death of Moses the servant of the LORD it came to pass, that the LORD spake unto Joshua the son of Nun, Moses' minister, saying, Moses my servant is dead; now therefore arise, go over this Jordan, thou, and all this people, unto the land which I do give to them, even to the children of Israel.",
  blessing: 'I command the strength of God over you. I see you at the next level. God bless you.',
  prayer: ['Thank God for His word to you today', 'Rebuke everything that has crippled your progress.', 'Ask God for strength and courage', 'Ask Him to restore the passion for your vision', 'Pray for this devotional that it will bless more souls.'],
  readings: ['Genesis 13', 'Joshua 1', 'Mark 4'],
};
// Placeholder titles for Dec 1-17 (mockup only). Verses are KJV.
const PH = {
  17: ['Be strong and of a good courage', 'Joshua 1:9', 'Have not I commanded thee? Be strong and of a good courage; be not afraid, neither be thou dismayed: for the LORD thy God is with thee whithersoever thou goest.'],
  16: ['A way in the wilderness', 'Isaiah 43:19', 'Behold, I will do a new thing; now it shall spring forth; shall ye not know it? I will even make a way in the wilderness, and rivers in the desert.'],
  15: ['Learning to be still', 'Psalm 46:10', 'Be still, and know that I am God: I will be exalted among the heathen, I will be exalted in the earth.'],
  14: ['Strength for this season', 'Philippians 4:13', 'I can do all things through Christ which strengtheneth me.'],
  13: ['Trust that directs your path', 'Proverbs 3:5–6', 'Trust in the LORD with all thine heart; and lean not unto thine own understanding. In all thy ways acknowledge him, and he shall direct thy paths.'],
  12: ['New every morning', 'Lamentations 3:22–23', "It is of the LORD's mercies that we are not consumed, because his compassions fail not. They are new every morning: great is thy faithfulness."],
  11: ['The substance of faith', 'Hebrews 11:1', 'Now faith is the substance of things hoped for, the evidence of things not seen.'],
  10: ['A city set on a hill', 'Matthew 5:14', 'Ye are the light of the world. A city that is set on an hill cannot be hid.'],
  9: ['Ambassadors for Christ', '2 Corinthians 5:20', "Now then we are ambassadors for Christ, as though God did beseech you by us: we pray you in Christ's stead, be ye reconciled to God."],
  8: ['The Lord is my shepherd', 'Psalm 23:1', 'The LORD is my shepherd; I shall not want.'],
  7: ['Wings as eagles', 'Isaiah 40:31', 'But they that wait upon the LORD shall renew their strength; they shall mount up with wings as eagles; they shall run, and not be weary; and they shall walk, and not faint.'],
  6: ['All things for good', 'Romans 8:28', 'And we know that all things work together for good to them that love God, to them who are the called according to his purpose.'],
  5: ['Doers of the word', 'James 1:22', 'But be ye doers of the word, and not hearers only, deceiving your own selves.'],
  4: ['Abide in the vine', 'John 15:5', 'I am the vine, ye are the branches: He that abideth in me, and I in him, the same bringeth forth much fruit: for without me ye can do nothing.'],
  3: ['A lamp unto my feet', 'Psalm 119:105', 'Thy word is a lamp unto my feet, and a light unto my path.'],
  2: ['Walk humbly with thy God', 'Micah 6:8', 'He hath shewed thee, O man, what is good; and what doth the LORD require of thee, but to do justly, and to love mercy, and to walk humbly with thy God?'],
  1: ['This is the day', 'Psalm 118:24', 'This is the day which the LORD hath made; we will rejoice and be glad in it.'],
};
const WD = ['SUN', 'MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT'];
const WDL = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
const wdOf = (d) => (d + 1) % 7; // Dec 1 2026 is a Tuesday
const SIZES = [16, 17, 18, 20, 23];
const TITLES = [28, 30, 32, 35, 38];
const SIZE_NAMES = ['Extra small', 'Small', 'Medium', 'Large', 'Extra large'];
const READ = "'Newsreader', Georgia, serif";
const UI = "'Poppins', system-ui, sans-serif";
const SYS = "-apple-system, BlinkMacSystemFont, 'SF Pro Text', system-ui, sans-serif";

function bool(v) { return v === true || v === 'true'; }

function theme(dark, ink) {
  const t = !dark ? {
    bg: '#F3F1EC', fade: 'rgba(243,241,236,0)', surface: '#EAE7E0', sheet: '#EAE7E0', ink: '#24221F', muted: '#66625B', sage: '#4A5E50', outline: '#8E8A82', hair: '#D8D4CB',
    glass: 'rgba(248,247,243,0.80)', glassBorder: 'rgba(36,34,31,0.10)', glassShadow: '0 2px 10px rgba(36,34,31,0.06)', tabShadow: '0 8px 26px rgba(36,34,31,0.12)',
    bar: 'rgba(243,241,236,0.90)', scrim: 'rgba(36,34,31,0.28)', cardEdge: '#D8D4CB', swOff: 'rgba(120,116,108,0.28)', onAcc: '#F3F1EC',
    sysBg: '#F2F2F7', sysCard: '#FFFFFF', sysInk: '#000000', sysInk2: '#6C6C70', sysSep: 'rgba(60,60,67,0.18)', sysFill: 'rgba(120,120,128,0.14)', sysTile: '#E5E5EA', sysBlue: '#007AFF', alertBg: 'rgba(246,246,248,0.94)',
  } : {
    bg: '#151514', fade: 'rgba(21,21,20,0)', surface: '#1F1F1D', sheet: '#1F1F1D', ink: '#E7E3DC', muted: '#A29E96', sage: '#A3B8A7', outline: '#6A675F', hair: '#2E2D2A',
    glass: 'rgba(40,40,37,0.78)', glassBorder: 'rgba(231,227,220,0.12)', glassShadow: '0 2px 12px rgba(0,0,0,0.35)', tabShadow: '0 8px 26px rgba(0,0,0,0.45)',
    bar: 'rgba(21,21,20,0.90)', scrim: 'rgba(0,0,0,0.5)', cardEdge: 'transparent', swOff: 'rgba(120,120,128,0.36)', onAcc: '#151514',
    sysBg: '#1C1C1E', sysCard: '#2C2C2E', sysInk: '#FFFFFF', sysInk2: '#AEAEB2', sysSep: 'rgba(84,84,88,0.6)', sysFill: 'rgba(120,120,128,0.32)', sysTile: '#3A3A3C', sysBlue: '#0A84FF', alertBg: 'rgba(44,44,46,0.94)',
  };
  t.acc = ink ? t.ink : t.sage;
  t.accSoft = ink ? (dark ? 'rgba(231,227,220,0.10)' : 'rgba(36,34,31,0.07)') : (dark ? 'rgba(163,184,167,0.16)' : 'rgba(74,94,80,0.11)');
  return t;
}

function devo(day) {
  const dateCaps = WDL[wdOf(day)].toUpperCase() + ', DECEMBER ' + day + ', 2026';
  if (day === TODAY) {
    return {
      ...REAL, full: true, placeholder: false, dateCaps,
      refCaps: REAL.ref.toUpperCase() + ' · KJV', readLine: REAL.readings.join('  ·  '),
      blocks: BODY.map((b, i) => ({ isP: !b.n, isLi: !!b.n, n: b.n || 0, mt: i === 0 ? 0 : 20, parts: b.p.map(([t, bold]) => ({ t, b: !!bold, r: !bold })) })),
      prayer: REAL.prayer.map((t, i) => ({ n: String(i + 1), t })),
    };
  }
  const p = PH[day];
  return { title: p[0], ref: p[1], refCaps: p[1].toUpperCase() + ' · KJV', verse: p[2], full: false, placeholder: true, dateCaps, blocks: [], prayer: [], readLine: '', blessing: '' };
}

class Component extends DCLogic {
  v(k, d) { const s = this.state || {}; return s[k] !== undefined ? s[k] : d; }

  componentDidUpdate(prev) {
    const keys = ['screen', 'date', 'from', 'sheet', 'state', 'reminder', 'wheel', 'textStep', 'spacing', 'tabs', 'scroll'];
    if (keys.some((k) => prev[k] !== this.props[k])) {
      this.setState({ tab: undefined, welcome: undefined, ro: undefined, sheet: undefined, step: undefined, spacing: undefined, rem: undefined, wheel: undefined, st: undefined, visited: undefined, min: undefined });
    }
  }

  applyScroll(el) {
    const want = this.props.scroll;
    if (!el || !want) return;
    this._quietUntil = Date.now() + 2500;
    const go = () => {
      if (want === 'prayer' || want === 'readings') {
        const a = el.querySelector('[data-anchor="' + want + '"]');
        if (a) el.scrollTop = a.offsetTop - (want === 'prayer' ? 60 : 130);
      } else {
        el.scrollTop = Number(want) || 0;
      }
    };
    go();
    setTimeout(go, 400);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(go);
  }

  scrolled(key, e, extra) {
    const y = e.currentTarget.scrollTop;
    this._ly = this._ly || {};
    const last = this._ly[key] || 0;
    this._ly[key] = y;
    const quiet = (this._quietUntil && Date.now() < this._quietUntil) || this.v('sheet', this.props.sheet || 'none') !== 'none';
    const cur = this.v('min', this.props.tabs === 'min');
    let min = cur;
    if (!quiet) {
      if (y > last + 6 && y > 140) min = true;
      else if (y < last - 6 || y < 60) min = false;
    }
    const patch = { ...extra(y) };
    if (min !== cur) patch.min = min;
    const changed = Object.keys(patch).some((k) => patch[k] !== this.v(k, undefined));
    if (changed) this.setState(patch);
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
    const wheel = this.v('wheel', bool(P.wheel));
    const step = this.v('step', Math.min(5, Math.max(1, Number(P.textStep || 3))));
    const spacing = this.v('spacing', P.spacing === 'airy' ? 'airy' : 'comfortable');
    const appearance = this.v('appearance', 'system');
    const dark = appearance === 'system' ? bool(P.dark) : appearance === 'dark';
    const t = theme(dark, P.accent === 'ink');
    const time = this.v('time', { h: 7, m: 0, pm: false });
    const visited = this.v('visited', { [tab]: true });
    const min = this.v('min', P.tabs === 'min');

    const readerDay = tab !== 'settings' ? ro[tab] : undefined;
    const inReader = !welcome && !!readerDay;
    const view = welcome ? 'welcome' : (tab === 'settings' ? 'settings' : (inReader ? 'reader' : tab));

    const f = spacing === 'airy' ? 1.8 : 1.6;
    const body = SIZES[step - 1];
    const verse = body + 2;
    const fs = {
      body, bodyLh: Math.round(body * f), verse, verseLh: Math.round(verse * (f - 0.1)), prayer: verse, prayerLh: Math.round(verse * (f - 0.1)),
      title: TITLES[step - 1], titleLh: Math.round(TITLES[step - 1] * 1.18),
    };

    const set = (o) => this.setState(o);
    const mark = (k) => ({ ...visited, [k]: true });
    const openReader = (day, from) => set({ ro: { ...ro, [from]: day }, tab: from, sheet: 'none', visited: mark(from), readerY: false, min: false });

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
      past.push({
        day: d, wd: d === TODAY ? 'TODAY' : WD[wdOf(d)], title: dv.title, ref: dv.ref + ' · KJV',
        dateColor: d === TODAY ? t.acc : t.muted, open: () => openReader(d, 'past'),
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
        show: true, label: d, aria: (has ? '' : 'No devotional yet, ') + 'December ' + d, cur: sel ? 'date' : 'false', disabled: !has,
        weight: sel ? 500 : 300, color: sel ? t.acc : t.ink, ring: sel ? t.acc : 'transparent',
        opacity: has ? 1 : 0.4, cursor: has ? 'pointer' : 'default',
        pick: () => {
          if (!has) return;
          const where = tab === 'settings' ? 'past' : tab;
          if (d === TODAY && where === 'today') set({ sheet: 'none', ro: { ...ro, today: undefined } });
          else openReader(d, where);
        },
      });
    }

    const steps = SIZES.map((_, i) => {
      const on = i + 1 === step;
      return { name: SIZE_NAMES[i], aria: on ? 'true' : 'false', dot: on ? 18 : 9, bg: on ? t.acc : t.sheet, border: on ? '0' : '1px solid ' + t.muted, pick: () => set({ step: i + 1 }) };
    });
    const opt = (on, label, pick) => ({ label, aria: on ? 'true' : 'false', weight: on ? 500 : 400, bg: on ? t.accSoft : 'transparent', border: on ? t.acc : 'transparent', color: on ? t.acc : t.muted, pick });
    const appear = [['system', 'System'], ['light', 'Light'], ['dark', 'Dark']].map(([k, label]) => opt(k === appearance, label, () => set({ appearance: k })));
    const spacingOpts = [['comfortable', 'Comfortable'], ['airy', 'Airy']].map(([k, label]) => opt(k === spacing, label, () => set({ spacing: k })));

    const wrap = (n, lo, hi) => { const r = hi - lo + 1; return ((n - lo) % r + r) % r + lo; };
    const rowStyle = (off) => ({ size: off === 0 ? 21 : 17, weight: off === 0 ? 500 : 400, color: off === 0 ? t.ink : t.muted });
    const hourRows = [-2, -1, 0, 1, 2].map((o) => { const h = wrap(time.h + o, 1, 12); return { label: String(h), aria: h + " o'clock", ...rowStyle(o), pick: () => set({ time: { ...time, h } }) }; });
    const minRows = [-2, -1, 0, 1, 2].map((o) => { const m = wrap(time.m / 5 + o, 0, 11) * 5; return { label: String(m).padStart(2, '0'), aria: m + ' minutes', ...rowStyle(o), pick: () => set({ time: { ...time, m } }) }; });
    const apList = time.pm ? ['', 'AM', 'PM', '', ''] : ['', '', 'AM', 'PM', ''];
    const apRows = apList.map((label, i) => ({ label, blank: !label, aria: label || 'empty', ...rowStyle(i - 2), pick: () => { if (label) set({ time: { ...time, pm: label === 'PM' } }); } }));
    const timeLabel = time.h + ':' + String(time.m).padStart(2, '0') + ' ' + (time.pm ? 'PM' : 'AM');

    const tabState = (k) => {
      const on = tab === k;
      return { cur: on ? 'page' : 'false', bg: on ? t.accSoft : 'transparent', color: on ? t.acc : t.ink, weight: on ? 500 : 400 };
    };
    const goTab = (k) => () => {
      if (tab === k && ro[k]) set({ ro: { ...ro, [k]: undefined }, min: false });
      else set({ tab: k, visited: mark(k), min: false });
    };

    const remShowTime = rem === 'pending' || rem === 'on';
    const reading = view === 'today' || view === 'reader';
    const tabsMin = min && reading;
    const tabState2 = view;
    return {
      t, fs, fRead: READ, fUi: UI, fSys: SYS,
      statusInk: t.ink, homeBar: sheet === 'shareSheet' || sheet === 'alert' ? t.sysInk : t.ink,
      isWelcome: welcome, showTabs: !welcome,
      mToday: !welcome && (view === 'today' || !!visited.today), dToday: view === 'today' ? 'visible' : 'hidden',
      mPast: !welcome && (view === 'past' || !!visited.past || (inReader && tab === 'past')), dPast: view === 'past' ? 'visible' : 'hidden',
      mReader: view === 'reader', mSettings: view === 'settings' || !!visited.settings, dSettings: view === 'settings' ? 'visible' : 'hidden',
      td: devo(TODAY), rd: devo(readerDay || TODAY), todayCaps: 'FRIDAY, DECEMBER 18',
      todayNormal: st === 'normal' || st === 'offline', isOffline: st === 'offline', isEmpty: st === 'empty', isError: st === 'error',
      week, past, month, dow: ['S', 'M', 'T', 'W', 'T', 'F', 'S'], steps, appear, spacingOpts,
      hourRows, minRows, apRows, timeLabel,
      tab_today: tabState('today'), tab_past: tabState('past'), tab_settings: tabState('settings'),
      go_today: goTab('today'), go_past: goTab('past'), go_settings: goTab('settings'),
      tabsFull: !tabsMin, tabsMin, minIsToday: tab === 'today', minIsPast: tab === 'past', fadeOp: tabsMin ? 0 : 1, view: tabState2,
      expandTabs: () => set({ min: false }),
      sizeName: SIZE_NAMES[step - 1], spacingName: spacing === 'airy' ? 'Airy' : 'Comfortable',
      appearanceName: appearance === 'system' ? 'System' : (appearance === 'dark' ? 'Dark' : 'Light'),
      remShowTime, remPending: rem === 'pending', remDenied: rem === 'denied', remNote: rem !== 'denied', remAria: remShowTime ? 'true' : 'false',
      swTrack: remShowTime ? t.acc : t.swOff, swLeft: remShowTime ? 22 : 2,
      wheelOpen: wheel && remShowTime, wheelAria: wheel ? 'true' : 'false', wheelTextColor: wheel ? t.acc : t.ink, wheelBorder: wheel ? t.acc : t.hair,
      sAa: sheet === 'aa', sMonth: sheet === 'month', sShareP: sheet === 'sharePreview', sShareS: sheet === 'shareSheet', sPre: sheet === 'pre', sAlert: sheet === 'alert',
      todayHair: this.v('todayY', false) ? t.hair : 'transparent',
      pastHair: this.v('pastY', false) ? t.hair : 'transparent', pastTitleOp: this.v('pastY', false) ? 1 : 0,
      readerHair: this.v('readerY', false) ? t.hair : 'transparent', readerTitleOp: this.v('readerY', false) ? 1 : 0,
      setHair: this.v('setY', false) ? t.hair : 'transparent', setTitleOp: this.v('setY', false) ? 1 : 0,
      begin: () => set({ welcome: false, tab: 'today', visited: mark('today') }),
      goPast: () => set({ tab: 'past', visited: mark('past'), min: false }),
      back: () => set({ ro: { ...ro, [tab]: undefined }, min: false }),
      openAa: () => set({ sheet: 'aa' }), openMonth: () => set({ sheet: 'month' }), openShare: () => set({ sheet: 'sharePreview' }),
      shareNow: () => set({ sheet: 'shareSheet' }), closeSheet: () => set({ sheet: 'none' }),
      openYesterday: () => openReader(TODAY - 1, 'today'), retry: () => set({ st: 'normal' }),
      toggleReminder: () => { if (remShowTime) set({ rem: 'off', wheel: false }); else set({ rem: 'pending', wheel: true }); },
      toggleWheel: () => set({ wheel: !wheel }),
      askPermission: () => set({ sheet: 'pre' }),
      preContinue: () => set({ sheet: 'alert' }),
      notNow: () => set({ sheet: 'none', rem: 'off', wheel: false }),
      allow: () => set({ sheet: 'none', rem: 'on', wheel: false }),
      deny: () => set({ sheet: 'none', rem: 'denied', wheel: false }),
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
      setSetEl: (el) => { if (el && el !== this._setEl) { this._setEl = el; this.applyScroll(el); } },
      onTodayScroll: (e) => this.scrolled('today', e, (y) => ({ todayY: y > 8 })),
      onReaderScroll: (e) => this.scrolled('reader', e, (y) => ({ readerY: y > 90 })),
      onPastScroll: (e) => { const y = e.currentTarget.scrollTop > 40; if (y !== this.v('pastY', false)) set({ pastY: y }); },
      onSetScroll: (e) => { const y = e.currentTarget.scrollTop > 40; if (y !== this.v('setY', false)) set({ setY: y }); },
    };
  }
}
