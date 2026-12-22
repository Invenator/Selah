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
const wdOf = (d) => (d + 1) % 7; // Dec 1 2026 is a Tuesday (2)
const SIZES = [14, 15, 16, 19, 22];
/*UF*/
const T2 = [[8, 16], [10, 20], [12, 24], [14, 26], [18, 30], [20, 34], [24, 36], [30, 38], [100, 100]];
const T15 = [[8, 12], [10, 15], [12, 18], [14, 22], [18, 24], [20, 26], [24, 28], [30, 30], [100, 100]];
function lerpT(T, s) { if (s <= T[0][0]) return s * T[0][1] / T[0][0]; for (let i = 1; i < T.length; i++) { if (s <= T[i][0]) { const [a, fa] = T[i - 1], [b, fb] = T[i]; return fa + (fb - fa) * (s - a) / (b - a); } } return s; }
function scaleFont(s, k) { if (k <= 1.3) return s * k; if (k <= 1.5) { const w = (k - 1.3) / 0.2; return s * 1.3 * (1 - w) + lerpT(T15, s) * w; } const w = Math.min(1, (k - 1.5) / 0.5); return lerpT(T15, s) * (1 - w) + lerpT(T2, s) * w; }
const TITLES = [24, 26, 28, 31, 34];
const SIZE_NAMES = ['Extra small', 'Small', 'Medium', 'Large', 'Extra large'];
const DISP = "'Epilogue', system-ui, sans-serif";
const UI = "'Poppins', system-ui, sans-serif";
const SERIF = "'Literata', Georgia, serif";
const SYS = "'Roboto', system-ui, sans-serif";
const APPS = [
  { label: 'Messages', icon: 'M4 11.5c0-4 3.6-7 8-7s8 3 8 7-3.6 7-8 7c-1 0-2-.1-2.9-.4L5 19.5l1.2-3.4C4.8 14.8 4 13.2 4 11.5z' },
  { label: 'Mail', icon: 'M3.5 6.5h17v11h-17zM3.5 7l8.5 6.5L20.5 7' },
  { label: 'Notes', icon: 'M6 3.5h12v17H6zM9 8h6M9 12h6M9 16h4' },
  { label: 'More', icon: 'M6 12h.01M12 12h.01M18 12h.01' },
];

function bool(v) { return v === true || v === 'true'; }

function theme(dark, more) {
  if (!dark) return {
    bg: '#FAF7F0', fade: 'rgba(250,247,240,0)', surface: '#F3EEE3', surface2: '#E9E2D4', ink: '#1A1712', ink2: '#5C5446', ink3: '#736B5C', hair: '#E4DDCE',
    gold: '#FFD700', goldText: '#7A5C00', onGold: '#1A1712', ring: '1px solid #7A5C00',
    glass: 'rgba(253,251,246,0.78)', glassBorder: 'rgba(26,23,18,0.10)', glassShadow: '0 2px 10px rgba(26,23,18,0.08)', tabShadow: '0 8px 28px rgba(26,23,18,0.14)',
    bar: 'rgba(250,247,240,0.86)', scrim: 'rgba(26,23,18,0.30)', sheet: '#FDFBF6',
    verseBg: more ? '#FFF3BF' : '#F3EEE3', label: more ? '#7A5C00' : '#5C5446', num: more ? '#7A5C00' : '#5C5446',
    chipBorder: more ? '#C9A42A' : '#D9D1C0', chipBg: more ? 'rgba(255,215,0,0.16)' : 'transparent',
    tabSel: 'rgba(26,23,18,0.07)', swOn: '#1A1712', swKnobOn: '#FFD700', swOff: '#D8D0BF',
    sysBg: '#F2F2F7', sysCard: '#FFFFFF', sysInk: '#000000', sysInk2: '#6C6C70', sysSep: 'rgba(60,60,67,0.18)', sysFill: 'rgba(120,120,128,0.14)', sysTile: '#E5E5EA', sysBlue: '#007AFF', alertBg: 'rgba(246,246,248,0.94)',
  };
  return {
    bg: '#121110', fade: 'rgba(18,17,16,0)', surface: '#1D1B18', surface2: '#2A2722', ink: '#EEE9DF', ink2: '#B8B0A1', ink3: '#958D7E', hair: '#322E28',
    gold: '#FFD700', goldText: '#FFD700', onGold: '#1A1712', ring: '1px solid transparent',
    glass: 'rgba(38,36,32,0.74)', glassBorder: 'rgba(238,233,223,0.12)', glassShadow: '0 2px 12px rgba(0,0,0,0.35)', tabShadow: '0 8px 28px rgba(0,0,0,0.45)',
    bar: 'rgba(18,17,16,0.86)', scrim: 'rgba(0,0,0,0.5)', sheet: '#1D1B18',
    verseBg: more ? '#2B2510' : '#1D1B18', label: more ? '#FFD700' : '#B8B0A1', num: more ? '#FFD700' : '#B8B0A1',
    chipBorder: more ? 'rgba(255,215,0,0.55)' : '#3A362F', chipBg: more ? 'rgba(255,215,0,0.10)' : 'transparent',
    tabSel: 'rgba(238,233,223,0.10)', swOn: '#FFD700', swKnobOn: '#1A1712', swOff: '#3A3630',
    sysBg: '#1C1C1E', sysCard: '#2C2C2E', sysInk: '#FFFFFF', sysInk2: '#AEAEB2', sysSep: 'rgba(84,84,88,0.6)', sysFill: 'rgba(120,120,128,0.32)', sysTile: '#3A3A3C', sysBlue: '#0A84FF', alertBg: 'rgba(44,44,46,0.94)',
  };
}

function devo(day) {
  const dl = WDL[wdOf(day)].toUpperCase() + ', DECEMBER ' + day + ', 2026';
  if (day === TODAY) {
    return {
      ...REAL, full: true, placeholder: false, dateLabel: dl,
      blocks: BODY.map((b) => ({ isP: !b.n, isLi: !!b.n, n: b.n || 0, parts: b.p.map(([t, bold]) => ({ t, b: !!bold, r: !bold })) })),
      prayer: REAL.prayer.map((t, i) => ({ n: i + 1, t })),
    };
  }
  const p = PH[day];
  return { title: p[0], ref: p[1], verse: p[2], full: false, placeholder: true, dateLabel: dl, blocks: [], prayer: [], readings: [], blessing: '' };
}

class Component extends DCLogic {
  v(k, d) { const s = this.state || {}; return s[k] !== undefined ? s[k] : d; }

  componentDidUpdate(prev) {
    const keys = ['screen', 'date', 'from', 'sheet', 'state', 'reminder', 'peek', 'textStep'];
    if (keys.some((k) => prev[k] !== this.props[k])) {
      this.setState({ tab: undefined, welcome: undefined, ro: undefined, sheet: undefined, step: undefined, rem: undefined, wheel: undefined, st: undefined, visited: undefined, snack: undefined, pk: undefined, tp: undefined });
    }
  }

  applyScroll(el) {
    const want = this.props.scroll;
    if (!el || !want) return;
    const go = () => {
      if (want === 'end') {
        const a = el.querySelector('[data-anchor="readings"]');
        if (a) el.scrollTop = a.offsetTop - 120;
      } else {
        el.scrollTop = Number(want) || 0;
      }
    };
    go();
    setTimeout(go, 400);
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(go);
  }

  baseVals() {
    const P = this.props;
    const screen0 = P.screen || 'today';
    const from0 = P.from || 'past';
    const date0 = Number(P.date || TODAY);
    const welcome = this.v('welcome', screen0 === 'welcome');
    const tab = this.v('tab', screen0 === 'reader' ? from0 : (screen0 === 'welcome' ? 'today' : screen0));
    const ro = this.v('ro', screen0 === 'reader' ? { [from0]: date0 } : {});
    const sheet = this.v('sheet', P.sheet || 'none');
    const st = this.v('st', P.state || 'normal');
    const rem0 = P.reminder || 'off';
    const rem = this.v('rem', rem0);
    const wheel = this.v('wheel', bool(P.wheel));
    const step = this.v('step', Math.min(5, Math.max(1, Number(P.textStep || 3))));
    const appearance = this.v('appearance', 'system');
    const dark = appearance === 'system' ? bool(P.dark) : appearance === 'dark';
    const more = P.gold === 'more';
    const serif = (P.bodyFont || 'serif') !== 'sans';
    const t = theme(dark, more);
    const time = this.v('time', { h: 7, m: 0, pm: false });
    const visited = this.v('visited', { [tab]: true });

    const readerDay = tab !== 'settings' ? ro[tab] : undefined;
    const inReader = !welcome && !!readerDay;
    const view = welcome ? 'welcome' : (tab === 'settings' ? 'settings' : (inReader ? 'reader' : tab));

    const K = Number(P.fontScale || 1);
    const SC = (s) => Math.round(scaleFont(s, K));
    const body = SC(SIZES[step - 1]);
    const verse = SC(SIZES[step - 1] + 2);
    const fs = {
      body, bodyLh: Math.round(body * 1.5), verse, verseLh: Math.round(verse * 1.5),
      title: SC(TITLES[step - 1]), titleLh: Math.round(SC(TITLES[step - 1]) * 1.2), numTop: Math.round((body * 1.5 - 26) / 2),
    };
    const u = {};
    UF.forEach((n) => { u['f' + n] = SC(n); });
    UL.forEach((n) => { const f = n / 1.4; u['l' + n] = Math.round(n * scaleFont(f, K) / f); });

    const set = (o) => this.setState(o);
    const mark = (k) => ({ ...visited, [k]: true });
    const openReader = (day, from) => set({ ro: { ...ro, [from]: day }, tab: from, sheet: 'none', visited: mark(from), readerY: false });

    const week = [];
    for (let d = 13; d <= 19; d++) {
      const sel = d === TODAY;
      const fut = d > TODAY;
      week.push({
        letter: WD[wdOf(d)][0], num: d, aria: (sel ? 'Today, ' : '') + WDL[wdOf(d)] + ' ' + d + ' December',
        disabled: fut, opacity: fut ? 0.4 : 1, cursor: fut ? 'default' : 'pointer', weight: sel ? 600 : 500,
        bg: sel ? t.gold : 'transparent', color: sel ? t.onGold : t.ink, border: sel ? t.ring : '1px solid transparent',
        pick: () => { if (!fut && !sel) openReader(d, 'today'); },
      });
    }

    const past = [];
    for (let d = TODAY; d >= 1; d--) {
      const dv = d === TODAY ? REAL : { title: PH[d][0], ref: PH[d][1] };
      past.push({
        day: d, wd: WD[wdOf(d)], title: dv.title, ref: dv.ref + ' · KJV', isToday: d === TODAY,
        numColor: d === TODAY ? t.goldText : t.ink, open: () => openReader(d, 'past'),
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
        weight: sel ? 600 : 500, bg: sel ? t.gold : 'transparent', color: sel ? t.onGold : t.ink,
        border: sel ? t.ring : '1px solid transparent', opacity: has ? 1 : 0.35, cursor: has ? 'pointer' : 'default',
        dot: has && !sel ? t.goldText : 'transparent',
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
      return { name: SIZE_NAMES[i], aria: on ? 'true' : 'false', dot: on ? 22 : 10, bg: on ? t.gold : t.ink3, border: on ? t.ring : '0', pick: () => set({ step: i + 1 }) };
    });
    const appear = [['system', 'System'], ['light', 'Light'], ['dark', 'Dark']].map(([k, label]) => {
      const on = k === appearance;
      return { label, aria: on ? 'true' : 'false', weight: on ? 600 : 500, bg: on ? t.sheet : 'transparent', shadow: on ? '0 1px 4px rgba(0,0,0,0.12)' : 'none', pick: () => set({ appearance: k }) };
    });

    const wrap = (n, lo, hi) => { const r = hi - lo + 1; return ((n - lo) % r + r) % r + lo; };
    const rowStyle = (off) => ({ size: off === 0 ? 21 : 17, weight: off === 0 ? 600 : 400, color: off === 0 ? t.ink : t.ink3 });
    const hourRows = [-2, -1, 0, 1, 2].map((o) => { const h = wrap(time.h + o, 1, 12); return { label: String(h), aria: h + ' o\'clock', ...rowStyle(o), pick: () => set({ time: { ...time, h } }) }; });
    const minRows = [-2, -1, 0, 1, 2].map((o) => { const m = wrap(time.m / 5 + o, 0, 11) * 5; return { label: String(m).padStart(2, '0'), aria: m + ' minutes', ...rowStyle(o), pick: () => set({ time: { ...time, m } }) }; });
    const apList = time.pm ? ['', 'AM', 'PM', '', ''] : ['', '', 'AM', 'PM', ''];
    const apRows = apList.map((label, i) => ({ label, blank: !label, aria: label || 'empty', ...rowStyle(i - 2), pick: () => { if (label) set({ time: { ...time, pm: label === 'PM' } }); } }));
    const timeLabel = time.h + ':' + String(time.m).padStart(2, '0') + ' ' + (time.pm ? 'PM' : 'AM');

    const tabState = (k) => {
      const on = tab === k;
      return { cur: on ? 'page' : 'false', bg: on ? t.tabSel : 'transparent', color: on ? t.goldText : t.ink, weight: on ? 600 : 500 };
    };
    const goTab = (k) => () => {
      if (tab === k && ro[k]) set({ ro: { ...ro, [k]: undefined } });
      else set({ tab: k, visited: mark(k) });
    };

    const remOn = rem === 'on';
    this._ctx = { t, set, ro, tab, inReader, readerDay, time, rem, sheet, visited, mark, step, appearance, K };
    return {
      u, t, fs, fDisp: DISP, fUi: UI, fSys: SYS, fBody: serif ? SERIF : UI, fBodySerif: SERIF,
      homeBar: sheet === 'shareSheet' || sheet === 'alert' ? t.sysInk : t.ink,
      isWelcome: welcome, showTabs: !welcome,
      mToday: !welcome && (view === 'today' || !!visited.today), dToday: view === 'today' ? 'block' : 'none',
      mPast: !welcome && (view === 'past' || !!visited.past || (inReader && tab === 'past')), dPast: view === 'past' ? 'block' : 'none',
      mReader: view === 'reader', mSettings: view === 'settings' || !!visited.settings, dSettings: view === 'settings' ? 'block' : 'none',
      td: devo(TODAY), rd: devo(readerDay || TODAY),
      todayNormal: st === 'normal' || st === 'offline', isOffline: st === 'offline', isEmpty: st === 'empty', isError: st === 'error',
      week, past, month, dow: ['S', 'M', 'T', 'W', 'T', 'F', 'S'], steps, appear, 
      hourRows, minRows, apRows, timeLabel, cardSize: 330,
      tab_today: tabState('today'), tab_past: tabState('past'), tab_settings: tabState('settings'),
      go_today: goTab('today'), go_past: goTab('past'), go_settings: goTab('settings'),
      sizeName: SIZE_NAMES[step - 1], appearanceName: appearance === 'system' ? 'System' : (appearance === 'dark' ? 'Dark' : 'Light'),
      remOn, remDenied: rem === 'denied', remNote: rem !== 'denied', remAria: remOn ? 'true' : 'false',
      swTrack: remOn ? t.swOn : t.swOff, swKnob: remOn ? t.swKnobOn : '#FFFFFF', swLeft: remOn ? 22 : 2,
      wheelOpen: wheel, wheelAria: wheel ? 'true' : 'false', wheelTextColor: wheel ? t.goldText : t.ink,
      sAa: sheet === 'aa', sMonth: sheet === 'month', sShareP: sheet === 'sharePreview', sShareS: sheet === 'shareSheet', sPre: sheet === 'pre', sAlert: sheet === 'alert',
      pastTitleOp: this.v('pastY', false) ? 1 : 0, readerTitleOp: this.v('readerY', false) ? 1 : 0, setTitleOp: this.v('setY', false) ? 1 : 0,
      begin: () => set({ welcome: false, tab: 'today', visited: mark('today') }),
      goPast: () => set({ tab: 'past', visited: mark('past') }),
      back: () => set({ ro: { ...ro, [tab]: undefined } }),
      openAa: () => set({ sheet: 'aa' }), openMonth: () => set({ sheet: 'month' }), openShare: () => set({ sheet: 'sharePreview' }),
      shareNow: () => set({ sheet: 'shareSheet' }), closeSheet: () => set({ sheet: 'none' }),
      openYesterday: () => openReader(TODAY - 1, 'today'), retry: () => set({ st: 'normal' }),
      toggleReminder: () => { if (remOn) set({ rem: 'off', wheel: false }); else set({ sheet: 'pre' }); },
      preContinue: () => set({ sheet: 'alert' }),
      allow: () => set({ sheet: 'none', rem: 'on', wheel: true }),
      deny: () => set({ sheet: 'none', rem: 'denied', wheel: false }),
      toggleWheel: () => set({ wheel: !wheel }),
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
      onPastScroll: (e) => { const y = e.currentTarget.scrollTop > 40; if (y !== this.v('pastY', false)) set({ pastY: y }); },
      onReaderScroll: (e) => { const y = e.currentTarget.scrollTop > 70; if (y !== this.v('readerY', false)) set({ readerY: y }); },
      onSetScroll: (e) => { const y = e.currentTarget.scrollTop > 40; if (y !== this.v('setY', false)) set({ setY: y }); },
    };
  }

  renderVals() {
    const b = this.baseVals();
    const P = this.props;
    const { t: t0, set, ro, tab, inReader, readerDay, time, rem, sheet, mark, step } = this._ctx;
    const dark = t0.bg === '#121110';
    const t = Object.assign({}, t0, dark ? {
      navBg: '#1D1B18', indicator: '#5C4A00', indRing: '1px solid transparent', onIndicator: '#FFD700', barScrolled: '#1D1B18', sheet: '#1D1B18', dialog: '#2A2722',
      outline: '#958D7E', dialHand: '#FFD700', snackBg: '#EEE9DF', snackInk: '#1A1712', snackAction: '#7A5C00', scrim: 'rgba(0,0,0,0.5)',
      sysDialog: '#2B2B2F', sysPrimary: '#A8C7FA', sysInk: '#E4E2E6', sysInk2: '#C6C5D0', sysBtn: 'rgba(168,199,250,0.14)', sysSheet: '#1F1F23', sysTile: '#33333A', sysOutline: '#8F8F99',
    } : {
      navBg: '#F3EEE3', indicator: '#FFD700', indRing: '1px solid #7A5C00', onIndicator: '#1A1712', barScrolled: '#F3EEE3', sheet: '#FDFBF6', dialog: '#F3EEE3',
      outline: '#736B5C', dialHand: '#7A5C00', snackBg: '#2E2B26', snackInk: '#F3EEE3', snackAction: '#FFD700', scrim: 'rgba(26,23,18,0.32)',
      sysDialog: '#EEEEF0', sysPrimary: '#0B57D0', sysInk: '#1B1B1F', sysInk2: '#46464F', sysBtn: 'rgba(11,87,208,0.10)', sysSheet: '#F3F3F6', sysTile: '#E3E3E8', sysOutline: '#767680',
    });
    const tabA = (k) => {
      const on = tab === k;
      return { cur: on ? 'page' : 'false', ind: on ? t.indicator : 'transparent', ring: on ? t.indRing : '1px solid transparent', icon: on ? t.onIndicator : t.ink2, fill: on ? 1 : 0, label: on ? t.ink : t.ink2, weight: on ? 600 : 500 };
    };
    const segSizes = [12, 14, 16, 19, 22].map((px, i) => {
      const on = i + 1 === step;
      return { px, name: b.steps[i].name, aria: on ? 'true' : 'false', bg: on ? t.gold : 'transparent', color: on ? t.onGold : t.ink, divider: i ? '1px solid ' + t.outline : '0', pick: b.steps[i].pick };
    });
    const appear = b.appear.map((a, i) => ({ ...a, on: a.aria === 'true', segBg: a.aria === 'true' ? t.gold : 'transparent', segInk: a.aria === 'true' ? t.onGold : t.ink, divider: i ? '1px solid ' + t.outline : '0' }));

    // predictive back
    const pk = this.v('pk', Number(P.peek || 0));
    const from = tab;
    const showUnder = inReader && pk > 0;
    const reduce = typeof matchMedia === 'function' && matchMedia('(prefers-reduced-motion: reduce)').matches;
    const rTransform = pk > 0 ? 'translateX(' + Math.round(pk * 40) + 'px) scale(' + (1 - pk * 0.12).toFixed(3) + ')' : 'none';
    const edge = {
      edgeDown: (e) => { this._edge = { x: e.clientX, w: e.currentTarget.getBoundingClientRect().width / 24 * 412 }; try { e.currentTarget.setPointerCapture(e.pointerId); } catch (_) {} },
      edgeMove: (e) => { if (!this._edge) return; const p = Math.max(0, Math.min(1, (e.clientX - this._edge.x) / (this._edge.w * 0.6))); set({ pk: p, dragging: true }); },
      edgeUp: () => { if (!this._edge) return; const p = this.v('pk', 0); this._edge = null; if (p > 0.35) set({ pk: 0, dragging: false, ro: { ...ro, [tab]: undefined } }); else set({ pk: 0, dragging: false }); },
    };

    // time picker
    const tp0 = this.v('tp', { ...time, mode: 'hour' });
    const isHour = tp0.mode === 'hour';
    const nums = [];
    for (let i = 0; i < 12; i++) {
      const a = i * Math.PI / 6;
      const val = isHour ? (i === 0 ? 12 : i) : i * 5;
      const sel = isHour ? tp0.h === val : tp0.m === val;
      nums.push({
        label: isHour ? String(val) : String(val).padStart(2, '0'), aria: isHour ? val + ' o\'clock' : val + ' minutes',
        left: Math.round(128 + 100 * Math.sin(a) - 24), top: Math.round(128 - 100 * Math.cos(a) - 24),
        color: sel ? t.onGold : t.ink, weight: sel ? 600 : 400,
        pick: () => set({ tp: isHour ? { ...tp0, h: val, mode: 'minute' } : { ...tp0, m: val } }),
      });
    }
    const selIdx = isHour ? tp0.h % 12 : tp0.m / 5;
    const tp = {
      nums, deg: selIdx * 30, selLeft: nums[selIdx].left, selTop: nums[selIdx].top,
      hText: String(tp0.h).padStart(2, '0'), mText: String(tp0.m).padStart(2, '0'),
      hBg: isHour ? t.gold : t.surface2, hRing: isHour ? t.ring : '1px solid transparent', hInk: isHour ? t.onGold : t.ink,
      mBg: !isHour ? t.gold : t.surface2, mRing: !isHour ? t.ring : '1px solid transparent', mInk: !isHour ? t.onGold : t.ink,
      amBg: tp0.pm ? 'transparent' : t.gold, amInk: tp0.pm ? t.ink2 : t.onGold, pmBg: tp0.pm ? t.gold : 'transparent', pmInk: tp0.pm ? t.onGold : t.ink2,
      amAria: tp0.pm ? 'false' : 'true', pmAria: tp0.pm ? 'true' : 'false',
      modeHour: () => set({ tp: { ...tp0, mode: 'hour' } }), modeMin: () => set({ tp: { ...tp0, mode: 'minute' } }),
      setAM: () => set({ tp: { ...tp0, pm: false } }), setPM: () => set({ tp: { ...tp0, pm: true } }),
    };
    const remOn = rem === 'on';
    const snackOn = this.v('snack', P.reminder === 'denied');
    const scrolled = (k) => this.v(k, false) ? t.barScrolled : t.bg;
    const dialogUp = sheet === 'alert' || sheet === 'time' || sheet !== 'none';
    return {
      ...b, ...edge, t, tp, segSizes, appear,
      tab_today: tabA('today'), tab_past: tabA('past'), tab_settings: tabA('settings'),
      backdrop: showUnder ? '#000000' : t.bg,
      dToday: b.dToday === 'block' || (showUnder && from === 'today') ? 'block' : 'none',
      dPast: b.dPast === 'block' || (showUnder && from === 'past') ? 'block' : 'none',
      rTransform, rRadius: Math.round(pk * 32), rShadow: pk > 0 ? '0 12px 40px rgba(0,0,0,0.35)' : 'none',
      rTransition: this.v('dragging', false) || reduce ? 'none' : 'transform 200ms, border-radius 200ms',
      statusInk: sheet === 'shareSheet' ? t.sysInk : t.ink,
      todayBar: scrolled('todayY'), pastBar: scrolled('pastY'), setBar: scrolled('setY'), readerBar: scrolled('readerY'), one: 1,
      onTodayScroll: (e) => { const y = e.currentTarget.scrollTop > 8; if (y !== this.v('todayY', false)) set({ todayY: y }); },
      sTime: sheet === 'time',
      openTime: () => set({ sheet: 'time', tp: { ...time, mode: 'hour' } }),
      tpCancel: () => set({ sheet: 'none' }),
      tpOk: () => set({ sheet: 'none', time: { h: tp0.h, m: tp0.m, pm: tp0.pm } }),
      remRadius: remOn ? '24px 24px 4px 4px' : '24px',
      swTrack: remOn ? t.swOn : 'transparent', swBorder: remOn ? t.swOn : t.outline, swKnob: remOn ? t.swKnobOn : t.outline,
      swSize: remOn ? 24 : 16, swLeft: remOn ? 22 : 6, swOff: remOn ? -12 : -8, swCheck: remOn ? t.swOn : 'transparent',
      snackOn, snackDismiss: () => set({ snack: false }),
      deny: () => set({ sheet: 'none', rem: 'off', snack: true }),
      allow: () => set({ sheet: 'none', rem: 'on', snack: false }),
      toggleReminder: () => { if (remOn) set({ rem: 'off' }); else set({ sheet: 'pre', snack: false }); },
    };
  }
}
