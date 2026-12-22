import os
HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.join(HERE, '..', 'project') + '/'
BTN = "border: 0; background: transparent; padding: 0; margin: 0; font: inherit; color: inherit; cursor: pointer; text-align: inherit;"
GLASS = "width: 44px; height: 44px; border-radius: 22px; display: flex; align-items: center; justify-content: center; background: {{t.glass}}; border: 0.5px solid {{t.glassBorder}}; box-shadow: {{t.glassShadow}}; backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px); color: {{t.ink}};"
LABEL = "margin: 0; font-family: {{fUi}}; font-size: 11px; line-height: 14px; font-weight: 600; letter-spacing: 0.12em; color: {{t.label}};"

ICON = {
 'share': '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 15V3.5"/><path d="M8 7l4-4 4 4"/><path d="M8.5 10H7a2 2 0 0 0-2 2v7a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-7a2 2 0 0 0-2-2h-1.5"/></svg>',
 'cal': '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15.5" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg>',
 'back': '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 4.5L7.5 12l7.5 7.5"/></svg>',
 'close': '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>',
 'chev': '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 4.5l7.5 7.5L9 19.5"/></svg>',
 'check': '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4.5 12.5l5 5L19.5 7"/></svg>',
 'bell': '<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 16.5V11a6 6 0 0 1 12 0v5.5l1.5 2h-15z"/><path d="M10 20.5a2 2 0 0 0 4 0"/></svg>',
 'wifioff': '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 3l18 18"/><path d="M8.5 13.5a5 5 0 0 1 7 0M5 10a10 10 0 0 1 4-2.3M14.5 7.6A10 10 0 0 1 19 10"/><circle cx="12" cy="17.5" r="1" fill="currentColor"/></svg>',
 'alert': '<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7.5v5.5"/><circle cx="12" cy="16.5" r="0.6" fill="currentColor"/></svg>',
 'sunrise': '<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 18h18M6.5 18a5.5 5.5 0 0 1 11 0"/><path d="M12 6.5V9M4.6 10.6l1.7 1.3M19.4 10.6l-1.7 1.3"/></svg>',
 'diamond': '<svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><path d="M6 0L12 6 6 12 0 6z" fill="currentColor"/></svg>',
}

def devotional(X):
    s = """
<div style="padding: 0 20px">
<h1 style="margin: 0; font-family: {{fDisp}}; font-weight: 600; font-size: {{fs.title}}px; line-height: {{fs.titleLh}}px; letter-spacing: -0.01em; color: {{t.ink}}">{{@X.title}}</h1>
<p style="margin: 8px 0 0; font-family: {{fUi}}; font-size: 13px; line-height: 18px; color: {{t.ink2}}">God's Embassy | Daily Devotional</p>
<section aria-label="Key verse" style="margin-top: 20px; background: {{t.verseBg}}; border-radius: 16px; padding: 18px 20px 20px">
<div style="width: 28px; height: 4px; border-radius: 2px; background: {{t.gold}}"></div>
<p style="__LABEL__ margin-top: 12px">KEY VERSE</p>
<p style="margin: 8px 0 0; font-family: {{fBody}}; font-size: {{fs.verse}}px; line-height: {{fs.verseLh}}px; color: {{t.ink}}">{{@X.verse}}</p>
<p style="margin: 12px 0 0; font-family: {{fUi}}; font-size: 13px; line-height: 18px; font-weight: 600; color: {{t.goldText}}">{{@X.ref}} · KJV</p>
</section>
<sc-if value="{{@X.full}}" hint-placeholder-val="{{ true }}">
<div style="margin-top: 8px">
<sc-for list="{{@X.blocks}}" as="blk" hint-placeholder-count="6">
<sc-if value="{{blk.isP}}" hint-placeholder-val="{{ true }}"><p style="margin: 18px 0 0; font-family: {{fBody}}; font-size: {{fs.body}}px; line-height: {{fs.bodyLh}}px; color: {{t.ink}}"><sc-for list="{{blk.parts}}" as="pt" hint-placeholder-count="1"><sc-if value="{{pt.b}}" hint-placeholder-val="{{ false }}"><b style="font-weight: 600">{{pt.t}}</b></sc-if><sc-if value="{{pt.r}}" hint-placeholder-val="{{ true }}">{{pt.t}}</sc-if></sc-for></p></sc-if>
<sc-if value="{{blk.isLi}}" hint-placeholder-val="{{ false }}"><div style="margin-top: 14px; display: flex; gap: 10px"><span style="flex: 0 0 auto; min-width: 20px; font-family: {{fDisp}}; font-weight: 600; font-size: {{fs.body}}px; line-height: {{fs.bodyLh}}px; color: {{t.num}}">{{blk.n}}.</span><p style="margin: 0; font-family: {{fBody}}; font-size: {{fs.body}}px; line-height: {{fs.bodyLh}}px; color: {{t.ink}}"><sc-for list="{{blk.parts}}" as="pt" hint-placeholder-count="2"><sc-if value="{{pt.b}}" hint-placeholder-val="{{ false }}"><b style="font-weight: 600">{{pt.t}}</b></sc-if><sc-if value="{{pt.r}}" hint-placeholder-val="{{ true }}">{{pt.t}}</sc-if></sc-for></p></div></sc-if>
</sc-for>
</div>
<div data-anchor="readings" style="margin-top: 36px; padding-top: 24px; border-top: 1px solid {{t.hair}}">
<p style="__LABEL__">READINGS</p>
<div style="margin-top: 12px; display: flex; flex-wrap: wrap; gap: 8px">
<sc-for list="{{@X.readings}}" as="rdg" hint-placeholder-count="3"><span style="display: inline-flex; align-items: center; height: 36px; padding: 0 16px; border-radius: 18px; border: 1px solid {{t.chipBorder}}; background: {{t.chipBg}}; font-family: {{fUi}}; font-size: 14px; font-weight: 500; color: {{t.ink}}">{{rdg}}</span></sc-for>
</div>
</div>
<div style="margin-top: 32px">
<p style="__LABEL__">PRAYER POINTS</p>
<ol style="margin: 6px 0 0; padding: 0; list-style: none">
<sc-for list="{{@X.prayer}}" as="pp" hint-placeholder-count="5"><li style="margin-top: 12px; display: flex; gap: 12px; align-items: flex-start"><span style="flex: 0 0 auto; width: 26px; height: 26px; margin-top: {{fs.numTop}}px; border-radius: 13px; border: 1px solid {{t.chipBorder}}; display: flex; align-items: center; justify-content: center; font-family: {{fUi}}; font-size: 12px; font-weight: 600; color: {{t.num}}">{{pp.n}}</span><span style="font-family: {{fBody}}; font-size: {{fs.body}}px; line-height: {{fs.bodyLh}}px; color: {{t.ink}}">{{pp.t}}</span></li></sc-for>
</ol>
</div>
<div style="margin-top: 44px; display: flex; flex-direction: column; align-items: center; text-align: center">
<span style="color: {{t.goldText}}">__DIAMOND__</span>
<p style="__LABEL__ margin-top: 14px">BLESSING</p>
<p style="margin: 10px 0 0; max-width: 320px; font-family: {{fBody}}; font-style: italic; font-size: {{fs.verse}}px; line-height: {{fs.verseLh}}px; color: {{t.ink}}">{{@X.blessing}}</p>
<p style="margin: 28px 0 0; font-family: {{fDisp}}; font-size: 17px; line-height: 22px; font-weight: 600; color: {{t.ink}}">Pastor Bod</p>
<p style="margin: 2px 0 0; font-family: {{fUi}}; font-size: 13px; line-height: 18px; color: {{t.ink2}}">God's Embassy</p>
</div>
</sc-if>
<sc-if value="{{@X.placeholder}}" hint-placeholder-val="{{ false }}">
<p style="margin: 24px 0 0; padding: 16px 18px; border-radius: 16px; border: 1px dashed {{t.chipBorder}}; font-family: {{fUi}}; font-size: 13px; line-height: 20px; color: {{t.ink2}}">Placeholder for the mockup. This date's full devotional, readings and prayer points will come from the church's archive.</p>
</sc-if>
<div style="height: 140px"></div>
</div>
"""
    return s.replace('@X', X)

STATUS = """
<div aria-hidden="true" style="position: absolute; left: 0; right: 0; top: 0; height: 54px; z-index: 80; pointer-events: none; color: {{t.ink}}">
<span style="position: absolute; left: 50px; top: 17px; font-family: {{fSys}}; font-size: 17px; font-weight: 600; letter-spacing: -0.01em">9:41</span>
<div style="position: absolute; left: 138px; top: 11px; width: 126px; height: 37px; border-radius: 19px; background: #000000"></div>
<div style="position: absolute; right: 32px; top: 21px; display: flex; gap: 6px; align-items: center">
<svg width="18" height="12" viewBox="0 0 18 12" aria-hidden="true"><rect x="0" y="8" width="3" height="4" rx="1" fill="currentColor"/><rect x="5" y="5.5" width="3" height="6.5" rx="1" fill="currentColor"/><rect x="10" y="3" width="3" height="9" rx="1" fill="currentColor"/><rect x="15" y="0" width="3" height="12" rx="1" fill="currentColor"/></svg>
<svg width="17" height="12" viewBox="0 0 17 12" aria-hidden="true"><path d="M8.5 11.5l2.4-2.6a3.4 3.4 0 0 0-4.8 0z" fill="currentColor"/><path d="M3.9 6.6a6.5 6.5 0 0 1 9.2 0M1.3 3.9a10.3 10.3 0 0 1 14.4 0" stroke="currentColor" stroke-width="1.6" fill="none" stroke-linecap="round"/></svg>
<svg width="27" height="13" viewBox="0 0 27 13" aria-hidden="true"><rect x="0.5" y="0.5" width="23" height="12" rx="3.8" fill="none" stroke="currentColor" opacity="0.4"/><rect x="2" y="2" width="20" height="9" rx="2.5" fill="currentColor"/><path d="M25 4.5v4a2 2 0 0 0 0-4z" fill="currentColor" opacity="0.45"/></svg>
</div>
</div>
"""

def topbar(left, center, right):
    return """
<div style="position: absolute; left: 0; right: 0; top: 0; height: 106px; z-index: 10; background: {{t.bar}}; backdrop-filter: blur(18px); -webkit-backdrop-filter: blur(18px)">
<div style="position: absolute; left: 16px; right: 16px; top: 56px; height: 44px; display: flex; align-items: center; justify-content: space-between">
<div style="display: flex; gap: 10px; align-items: center; min-width: 98px">""" + left + """</div>
<div style="flex: 1; min-width: 0; text-align: center; padding: 0 6px">""" + center + """</div>
<div style="display: flex; gap: 10px; align-items: center; min-width: 98px; justify-content: flex-end">""" + right + """</div>
</div>
</div>"""

AA_BTN = '<button aria-label="Text and appearance" onClick="{{openAa}}" style="' + BTN + GLASS + ' font-family: {{fBodySerif}}; font-size: 17px; font-weight: 600">Aa</button>'
SHARE_BTN = '<button aria-label="Share" onClick="{{openShare}}" style="' + BTN + GLASS + '">' + ICON['share'] + '</button>'
CAL_BTN = '<button aria-label="Choose a date" onClick="{{openMonth}}" style="' + BTN + GLASS + '">' + ICON['cal'] + '</button>'
BACK_BTN = '<button aria-label="Back" onClick="{{back}}" style="' + BTN + GLASS + '">' + ICON['back'] + '</button>'

def inline_title(text, flag):
    return '<span style="display: block; overflow: hidden; white-space: nowrap; text-overflow: ellipsis; font-family: {{fUi}}; font-size: 16px; font-weight: 600; color: {{t.ink}}; opacity: {{' + flag + '}}; transition: opacity 160ms">' + text + '</span>'

TODAY = """
<sc-if value="{{mToday}}" hint-placeholder-val="{{ true }}">
<div style="position: absolute; inset: 0; display: {{dToday}}">
""" + topbar('<span style="font-family: {{fDisp}}; font-size: 22px; font-weight: 600; letter-spacing: -0.01em; color: {{t.ink}}">Selah</span>', '', AA_BTN + SHARE_BTN) + """
<div ref="{{setTodayEl}}" style="position: absolute; inset: 0; overflow-y: auto; padding-top: 106px; box-sizing: border-box">
<sc-if value="{{isOffline}}" hint-placeholder-val="{{ false }}">
<div role="status" style="margin: 4px 20px 8px; padding: 10px 14px; border-radius: 12px; background: {{t.surface}}; display: flex; gap: 10px; align-items: center; color: {{t.ink2}}">""" + ICON['wifioff'] + """<span style="font-family: {{fUi}}; font-size: 13px; line-height: 18px">You're offline. Saved devotionals still open.</span></div>
</sc-if>
<div style="padding: 6px 20px 0">
<p style="margin: 0; font-family: {{fDisp}}; font-size: 30px; line-height: 36px; font-weight: 600; letter-spacing: -0.015em; color: {{t.ink}}">Good morning</p>
<div style="display: flex; align-items: center; justify-content: space-between; margin-top: 2px">
<p style="margin: 0; font-family: {{fUi}}; font-size: 15px; line-height: 20px; color: {{t.ink2}}">Friday, December 18</p>
<button aria-label="Choose a date" onClick="{{openMonth}}" style=\"""" + BTN + """ width: 44px; height: 44px; margin-right: -10px; display: flex; align-items: center; justify-content: center; color: {{t.ink}}">""" + ICON['cal'] + """</button>
</div>
</div>
<div role="group" aria-label="This week" style="margin: 6px 12px 0; display: grid; grid-template-columns: repeat(7, minmax(0, 1fr))">
<sc-for list="{{week}}" as="d" hint-placeholder-count="7"><button aria-label="{{d.aria}}" disabled="{{d.disabled}}" onClick="{{d.pick}}" style=\"""" + BTN + """ display: flex; flex-direction: column; align-items: center; gap: 6px; padding: 4px 0; opacity: {{d.opacity}}; cursor: {{d.cursor}}"><span style="font-family: {{fUi}}; font-size: 11px; font-weight: 600; letter-spacing: 0.06em; color: {{t.ink3}}">{{d.letter}}</span><span style="width: 40px; height: 40px; border-radius: 20px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; font-family: {{fUi}}; font-size: 16px; font-weight: {{d.weight}}; background: {{d.bg}}; color: {{d.color}}; border: {{d.border}}">{{d.num}}</span></button></sc-for>
</div>
<div style="margin: 18px 20px 24px; height: 1px; background: {{t.hair}}"></div>
<sc-if value="{{todayNormal}}" hint-placeholder-val="{{ true }}">
""" + devotional('td') + """
</sc-if>
<sc-if value="{{isEmpty}}" hint-placeholder-val="{{ false }}">
<div style="margin: 24px 20px 0; padding: 32px 24px; border-radius: 16px; background: {{t.surface}}; display: flex; flex-direction: column; align-items: center; text-align: center">
<span style="color: {{t.goldText}}">""" + ICON['sunrise'] + """</span>
<p style="margin: 14px 0 0; font-family: {{fDisp}}; font-size: 21px; line-height: 27px; font-weight: 600; color: {{t.ink}}">Today's devotional isn't here yet</p>
<p style="margin: 8px 0 0; font-family: {{fUi}}; font-size: 14px; line-height: 21px; color: {{t.ink2}}">It will appear here as soon as it's published. Yesterday's is ready to read.</p>
<button onClick="{{openYesterday}}" style=\"""" + BTN + """ margin-top: 20px; height: 48px; padding: 0 24px; border-radius: 24px; box-sizing: border-box; background: {{t.gold}}; color: {{t.onGold}}; border: {{t.ring}}; font-family: {{fUi}}; font-size: 15px; font-weight: 600">Read yesterday's devotional</button>
</div>
</sc-if>
<sc-if value="{{isError}}" hint-placeholder-val="{{ false }}">
<div style="margin: 24px 20px 0; padding: 32px 24px; border-radius: 16px; background: {{t.surface}}; display: flex; flex-direction: column; align-items: center; text-align: center">
<span style="color: {{t.ink2}}">""" + ICON['alert'] + """</span>
<p style="margin: 14px 0 0; font-family: {{fDisp}}; font-size: 21px; line-height: 27px; font-weight: 600; color: {{t.ink}}">We couldn't get new devotionals</p>
<p style="margin: 8px 0 0; font-family: {{fUi}}; font-size: 14px; line-height: 21px; color: {{t.ink2}}">Check your connection and try again. Everything saved on this phone still opens.</p>
<button onClick="{{retry}}" style=\"""" + BTN + """ margin-top: 20px; height: 48px; padding: 0 28px; border-radius: 24px; box-sizing: border-box; background: {{t.gold}}; color: {{t.onGold}}; border: {{t.ring}}; font-family: {{fUi}}; font-size: 15px; font-weight: 600">Try again</button>
<button onClick="{{goPast}}" style=\"""" + BTN + """ margin-top: 6px; height: 44px; padding: 0 16px; font-family: {{fUi}}; font-size: 15px; font-weight: 600; color: {{t.goldText}}">Read past devotionals</button>
</div>
<div style="height: 140px"></div>
</sc-if>
</div>
</div>
</sc-if>
"""

PAST = """
<sc-if value="{{mPast}}" hint-placeholder-val="{{ false }}">
<div style="position: absolute; inset: 0; display: {{dPast}}">
""" + topbar('', inline_title('Past devotionals', 'pastTitleOp'), CAL_BTN) + """
<div onScroll="{{onPastScroll}}" style="position: absolute; inset: 0; overflow-y: auto; padding-top: 106px; box-sizing: border-box">
<h1 style="margin: 0; padding: 0 20px 8px; font-family: {{fDisp}}; font-size: 32px; line-height: 38px; font-weight: 600; letter-spacing: -0.015em; color: {{t.ink}}">Past devotionals</h1>
<div style="position: sticky; top: 0; z-index: 2; background: {{t.bg}}; padding: 14px 20px 8px">
<p style="__LABEL__">DECEMBER 2026</p>
</div>
<div role="list">
<sc-for list="{{past}}" as="row" hint-placeholder-count="8"><div role="listitem"><button onClick="{{row.open}}" style=\"""" + BTN + """ width: 100%; min-height: 72px; padding: 12px 16px 12px 20px; box-sizing: border-box; display: flex; align-items: center; gap: 16px; text-align: left"><span style="flex: 0 0 40px; display: flex; flex-direction: column; align-items: center"><span style="font-family: {{fDisp}}; font-size: 22px; line-height: 26px; font-weight: 600; color: {{row.numColor}}">{{row.day}}</span><span style="font-family: {{fUi}}; font-size: 11px; line-height: 14px; font-weight: 600; letter-spacing: 0.06em; color: {{t.ink3}}">{{row.wd}}</span></span><span style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 2px; padding: 4px 0"><span style="display: flex; align-items: center; gap: 8px"><span style="font-family: {{fUi}}; font-size: 16px; line-height: 22px; font-weight: 500; color: {{t.ink}}">{{row.title}}</span><sc-if value="{{row.isToday}}" hint-placeholder-val="{{ false }}"><span style="flex: 0 0 auto; height: 20px; padding: 0 8px; border-radius: 10px; box-sizing: border-box; display: inline-flex; align-items: center; background: {{t.gold}}; border: {{t.ring}}; font-family: {{fUi}}; font-size: 11px; font-weight: 600; color: {{t.onGold}}">Today</span></sc-if></span><span style="font-family: {{fUi}}; font-size: 13px; line-height: 18px; color: {{t.ink2}}">{{row.ref}}</span></span><span style="color: {{t.ink3}}">""" + ICON['chev'] + """</span></button><div style="margin-left: 76px; height: 1px; background: {{t.hair}}"></div></div></sc-for>
</div>
<p style="margin: 20px 20px 0; display: flex; gap: 8px; align-items: center; justify-content: center; font-family: {{fUi}}; font-size: 13px; line-height: 18px; color: {{t.ink2}}"><span style="color: {{t.goldText}}">""" + ICON['check'] + """</span>All 18 devotionals are saved on this phone.</p>
<div style="height: 140px"></div>
</div>
</div>
</sc-if>
"""

READER = """
<sc-if value="{{mReader}}" hint-placeholder-val="{{ false }}">
<div style="position: absolute; inset: 0">
""" + topbar(BACK_BTN, inline_title('{{rd.title}}', 'readerTitleOp'), AA_BTN + SHARE_BTN) + """
<div ref="{{setReaderEl}}" onScroll="{{onReaderScroll}}" style="position: absolute; inset: 0; overflow-y: auto; padding-top: 112px; box-sizing: border-box">
<p style="__LABEL__ padding: 0 20px 10px; color: {{t.ink2}}">{{rd.dateLabel}}</p>
""" + devotional('rd') + """
</div>
</div>
</sc-if>
"""

def group_row(inner, last=False):
    return inner

SETTINGS = """
<sc-if value="{{mSettings}}" hint-placeholder-val="{{ false }}">
<div style="position: absolute; inset: 0; display: {{dSettings}}">
""" + topbar('', inline_title('Settings', 'setTitleOp'), '') + """
<div onScroll="{{onSetScroll}}" style="position: absolute; inset: 0; overflow-y: auto; padding-top: 106px; box-sizing: border-box">
<h1 style="margin: 0; padding: 0 20px; font-family: {{fDisp}}; font-size: 32px; line-height: 38px; font-weight: 600; letter-spacing: -0.015em; color: {{t.ink}}">Settings</h1>
<p style="__LABEL__ padding: 26px 36px 8px; color: {{t.ink2}}">READING</p>
<div style="margin: 0 20px; border-radius: 16px; background: {{t.surface}}; overflow: hidden">
<button onClick="{{openAa}}" style=\"""" + BTN + """ width: 100%; min-height: 52px; padding: 0 16px; box-sizing: border-box; display: flex; align-items: center; justify-content: space-between; font-family: {{fUi}}; font-size: 16px; color: {{t.ink}}"><span>Text size</span><span style="display: flex; align-items: center; gap: 8px; color: {{t.ink2}}">{{sizeName}}<span style="color: {{t.ink3}}">""" + ICON['chev'] + """</span></span></button>
<div style="margin-left: 16px; height: 1px; background: {{t.hair}}"></div>
<button onClick="{{openAa}}" style=\"""" + BTN + """ width: 100%; min-height: 52px; padding: 0 16px; box-sizing: border-box; display: flex; align-items: center; justify-content: space-between; font-family: {{fUi}}; font-size: 16px; color: {{t.ink}}"><span>Appearance</span><span style="display: flex; align-items: center; gap: 8px; color: {{t.ink2}}">{{appearanceName}}<span style="color: {{t.ink3}}">""" + ICON['chev'] + """</span></span></button>
</div>
<p style="__LABEL__ padding: 28px 36px 8px; color: {{t.ink2}}">DAILY REMINDER</p>
<div style="margin: 0 20px; border-radius: 16px; background: {{t.surface}}; overflow: hidden">
<div style="min-height: 52px; padding: 0 16px; display: flex; align-items: center; justify-content: space-between">
<span id="rem-label" style="font-family: {{fUi}}; font-size: 16px; color: {{t.ink}}">Daily reminder</span>
<button role="switch" aria-checked="{{remAria}}" aria-labelledby="rem-label" onClick="{{toggleReminder}}" style=\"""" + BTN + """ position: relative; width: 51px; height: 31px; border-radius: 16px; background: {{swTrack}}; transition: background 180ms"><span style="position: absolute; top: 2px; left: {{swLeft}}px; width: 27px; height: 27px; border-radius: 14px; background: {{swKnob}}; box-shadow: 0 2px 6px rgba(0,0,0,0.22); transition: left 180ms"></span></button>
</div>
<sc-if value="{{remOn}}" hint-placeholder-val="{{ false }}">
<div style="margin-left: 16px; height: 1px; background: {{t.hair}}"></div>
<div style="min-height: 52px; padding: 0 16px; display: flex; align-items: center; justify-content: space-between">
<span style="font-family: {{fUi}}; font-size: 16px; color: {{t.ink}}">Time</span>
<button aria-expanded="{{wheelAria}}" onClick="{{toggleWheel}}" style=\"""" + BTN + """ height: 36px; padding: 0 14px; border-radius: 18px; background: {{t.surface2}}; font-family: {{fUi}}; font-size: 16px; font-weight: 500; color: {{wheelTextColor}}">{{timeLabel}}</button>
</div>
<sc-if value="{{wheelOpen}}" hint-placeholder-val="{{ false }}">
<div style="position: relative; height: 190px; margin: 0 16px 8px; display: flex; justify-content: center; gap: 4px">
<div aria-hidden="true" style="position: absolute; left: 0; right: 0; top: 77px; height: 36px; border-radius: 10px; background: {{t.surface2}}"></div>
<div role="group" aria-label="Hour" style="position: relative; width: 70px; display: flex; flex-direction: column">
<sc-for list="{{hourRows}}" as="w" hint-placeholder-count="5"><button aria-label="{{w.aria}}" onClick="{{w.pick}}" style=\"""" + BTN + """ height: 38px; font-family: {{fUi}}; font-size: {{w.size}}px; font-weight: {{w.weight}}; color: {{w.color}}; text-align: center">{{w.label}}</button></sc-for>
</div>
<div role="group" aria-label="Minute" style="position: relative; width: 70px; display: flex; flex-direction: column">
<sc-for list="{{minRows}}" as="w" hint-placeholder-count="5"><button aria-label="{{w.aria}}" onClick="{{w.pick}}" style=\"""" + BTN + """ height: 38px; font-family: {{fUi}}; font-size: {{w.size}}px; font-weight: {{w.weight}}; color: {{w.color}}; text-align: center">{{w.label}}</button></sc-for>
</div>
<div role="group" aria-label="AM or PM" style="position: relative; width: 70px; display: flex; flex-direction: column">
<sc-for list="{{apRows}}" as="w" hint-placeholder-count="5"><button aria-label="{{w.aria}}" disabled="{{w.blank}}" onClick="{{w.pick}}" style=\"""" + BTN + """ height: 38px; font-family: {{fUi}}; font-size: {{w.size}}px; font-weight: {{w.weight}}; color: {{w.color}}; text-align: center">{{w.label}}</button></sc-for>
</div>
</div>
</sc-if>
</sc-if>
</div>
<sc-if value="{{remDenied}}" hint-placeholder-val="{{ false }}">
<p style="margin: 8px 36px 0; font-family: {{fUi}}; font-size: 13px; line-height: 19px; color: {{t.ink2}}">Notifications are off for Selah, so the reminder can't ring. To turn it on, go to your iPhone's Settings, then Notifications, then Selah.</p>
</sc-if>
<sc-if value="{{remNote}}" hint-placeholder-val="{{ true }}">
<p style="margin: 8px 36px 0; font-family: {{fUi}}; font-size: 13px; line-height: 19px; color: {{t.ink2}}">One gentle reminder a day, set on this phone. It works without a connection.</p>
</sc-if>
<p style="__LABEL__ padding: 28px 36px 8px; color: {{t.ink2}}">ABOUT</p>
<div style="margin: 0 20px; border-radius: 16px; background: {{t.surface}}; overflow: hidden">
<div style="min-height: 52px; padding: 0 16px; display: flex; align-items: center; justify-content: space-between; font-family: {{fUi}}; font-size: 16px; color: {{t.ink}}"><span>Church</span><span style="color: {{t.ink2}}">God's Embassy</span></div>
<div style="margin-left: 16px; height: 1px; background: {{t.hair}}"></div>
<div style="min-height: 52px; padding: 0 16px; display: flex; align-items: center; justify-content: space-between; font-family: {{fUi}}; font-size: 16px; color: {{t.ink}}"><span>Version</span><span style="color: {{t.ink2}}">0.1 (beta)</span></div>
</div>
<p style="margin: 8px 36px 0; font-family: {{fUi}}; font-size: 13px; line-height: 19px; color: {{t.ink2}}">After the first sync, every devotional is saved on this phone, so you can read without a connection.</p>
<div style="margin-top: 36px; text-align: center">
<p style="margin: 0; font-family: {{fDisp}}; font-size: 20px; font-weight: 600; color: {{t.ink3}}">Selah</p>
<p style="margin: 2px 0 0; font-family: {{fUi}}; font-size: 12px; color: {{t.ink3}}">A daily devotional from God's Embassy</p>
</div>
<div style="height: 140px"></div>
</div>
</div>
</sc-if>
"""

WELCOME = """
<sc-if value="{{isWelcome}}" hint-placeholder-val="{{ false }}">
<div style="position: absolute; inset: 0; z-index: 40; background: {{t.bg}}; display: flex; flex-direction: column; align-items: center; padding: 150px 32px 48px; box-sizing: border-box; text-align: center">
<span style="color: {{t.goldText}}">""" + ICON['diamond'] + """</span>
<p style="margin: 22px 0 0; font-family: {{fDisp}}; font-size: 64px; line-height: 68px; font-weight: 600; letter-spacing: -0.03em; color: {{t.ink}}">Selah</p>
<p style="__LABEL__ margin-top: 12px; color: {{t.goldText}}">GOD'S EMBASSY</p>
<p style="margin: 28px 0 0; max-width: 300px; font-family: {{fBody}}; font-size: 20px; line-height: 30px; color: {{t.ink}}">A daily devotional from God's Embassy, ready each morning.</p>
<div style="margin-top: 36px; display: flex; flex-direction: column; gap: 14px; align-items: flex-start">
<p style="margin: 0; display: flex; gap: 12px; align-items: center; font-family: {{fUi}}; font-size: 15px; color: {{t.ink2}}"><span style="color: {{t.goldText}}">""" + ICON['check'] + """</span>Today's devotional, every day</p>
<p style="margin: 0; display: flex; gap: 12px; align-items: center; font-family: {{fUi}}; font-size: 15px; color: {{t.ink2}}"><span style="color: {{t.goldText}}">""" + ICON['check'] + """</span>Reads without a connection</p>
<p style="margin: 0; display: flex; gap: 12px; align-items: center; font-family: {{fUi}}; font-size: 15px; color: {{t.ink2}}"><span style="color: {{t.goldText}}">""" + ICON['check'] + """</span>A gentle daily reminder, if you want one</p>
</div>
<div style="flex: 1"></div>
<p role="status" style="margin: 0 0 14px; font-family: {{fUi}}; font-size: 13px; color: {{t.ink2}}">Today's devotional is ready</p>
<button onClick="{{begin}}" style=\"""" + BTN + """ width: 100%; height: 54px; border-radius: 27px; box-sizing: border-box; background: {{t.gold}}; color: {{t.onGold}}; border: {{t.ring}}; font-family: {{fUi}}; font-size: 17px; font-weight: 600; text-align: center">Begin</button>
</div>
</sc-if>
"""

def tab(key, label, icon):
    return ('<button aria-label="' + label + '" aria-current="{{tab_' + key + '.cur}}" onClick="{{go_' + key + '}}" style="' + BTN +
      ' flex: 1; height: 54px; border-radius: 27px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px; background: {{tab_' + key + '.bg}}; color: {{tab_' + key + '.color}}">' + icon +
      '<span style="font-family: {{fUi}}; font-size: 11px; line-height: 13px; font-weight: {{tab_' + key + '.weight}}">' + label + '</span></button>')

TAB_TODAY_ICON = '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 18.5h18M6.5 18.5a5.5 5.5 0 0 1 11 0"/><path d="M12 5v3M4.6 9.6l2 1.5M19.4 9.6l-2 1.5"/></svg>'
TAB_PAST_ICON = '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4.5h10.5a3 3 0 0 1 3 3v12H8a3 3 0 0 1-3-3z"/><path d="M5 16.5a3 3 0 0 1 3-3h10.5M9 8.5h6"/></svg>'
TAB_SET_ICON = '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 7h10M18 7h2M4 17h2M10 17h10"/><circle cx="16" cy="7" r="2"/><circle cx="8" cy="17" r="2"/></svg>'

TABBAR = """
<sc-if value="{{showTabs}}" hint-placeholder-val="{{ true }}">
<div aria-hidden="true" style="position: absolute; left: 0; right: 0; bottom: 0; height: 128px; z-index: 15; pointer-events: none; background: linear-gradient(to bottom, {{t.fade}}, {{t.bg}} 72%)"></div>
<nav aria-label="Tabs" style="position: absolute; left: 22px; right: 22px; bottom: 24px; height: 62px; z-index: 20; border-radius: 31px; padding: 4px; box-sizing: border-box; display: flex; gap: 2px; background: {{t.glass}}; border: 0.5px solid {{t.glassBorder}}; box-shadow: {{t.tabShadow}}; backdrop-filter: blur(20px) saturate(1.4); -webkit-backdrop-filter: blur(20px) saturate(1.4)">
""" + tab('today', 'Today', TAB_TODAY_ICON) + tab('past', 'Past', TAB_PAST_ICON) + tab('settings', 'Settings', TAB_SET_ICON) + """
</nav>
</sc-if>
"""

SHEET_OPEN = '<div style="position: absolute; inset: 0; z-index: 50"><button aria-label="Close" onClick="{{closeSheet}}" style="' + BTN + ' position: absolute; inset: 0; width: 100%; height: 100%; background: {{t.scrim}}"></button>'
GRABBER = '<div aria-hidden="true" style="position: absolute; top: 7px; left: 50%; margin-left: -18px; width: 36px; height: 5px; border-radius: 3px; background: {{t.ink3}}; opacity: 0.45"></div>'
CLOSE_BTN = '<button aria-label="Close" onClick="{{closeSheet}}" style="' + BTN + GLASS.replace('{{t.glass}}', '{{t.surface2}}').replace('box-shadow: {{t.glassShadow}};', '') + '">' + ICON['close'] + '</button>'

def sheet_head(title):
    return ('<div style="display: flex; align-items: center; justify-content: space-between; padding: 14px 14px 0 24px"><h2 style="margin: 0; font-family: {{fUi}}; font-size: 17px; font-weight: 600; color: {{t.ink}}">' + title + '</h2>' + CLOSE_BTN + '</div>')

AA = """
<sc-if value="{{sAa}}" hint-placeholder-val="{{ false }}">
""" + SHEET_OPEN + """
<div role="dialog" aria-label="Text and appearance" style="position: absolute; left: 8px; right: 8px; bottom: 8px; border-radius: 40px; background: {{t.sheet}}; box-shadow: 0 -10px 40px rgba(0,0,0,0.18); padding-bottom: 34px">
""" + GRABBER + sheet_head('Text and appearance') + """
<p style="__LABEL__ padding: 18px 24px 0; color: {{t.ink2}}">TEXT SIZE</p>
<div style="margin: 10px 16px 0; display: flex; align-items: center; gap: 4px">
<span aria-hidden="true" style="width: 32px; text-align: center; font-family: {{fBodySerif}}; font-size: 14px; color: {{t.ink2}}">A</span>
<div role="radiogroup" aria-label="Text size" style="position: relative; flex: 1; display: flex; justify-content: space-between">
<div aria-hidden="true" style="position: absolute; left: 22px; right: 22px; top: 21px; height: 2px; border-radius: 1px; background: {{t.hair}}"></div>
<sc-for list="{{steps}}" as="st" hint-placeholder-count="5"><button role="radio" aria-checked="{{st.aria}}" aria-label="{{st.name}}" onClick="{{st.pick}}" style=\"""" + BTN + """ position: relative; width: 44px; height: 44px; display: flex; align-items: center; justify-content: center"><span style="width: {{st.dot}}px; height: {{st.dot}}px; border-radius: 50%; box-sizing: border-box; background: {{st.bg}}; border: {{st.border}}"></span></button></sc-for>
</div>
<span aria-hidden="true" style="width: 32px; text-align: center; font-family: {{fBodySerif}}; font-size: 24px; color: {{t.ink}}">A</span>
</div>
<p style="margin: 10px 24px 0; font-family: {{fBody}}; font-size: {{fs.body}}px; line-height: {{fs.bodyLh}}px; color: {{t.ink}}">Now after the death of Moses the servant of the LORD it came to pass…</p>
<p style="__LABEL__ padding: 22px 24px 0; color: {{t.ink2}}">APPEARANCE</p>
<div role="radiogroup" aria-label="Appearance" style="margin: 10px 16px 0; padding: 3px; border-radius: 22px; background: {{t.surface2}}; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 2px">
<sc-for list="{{appear}}" as="ap" hint-placeholder-count="3"><button role="radio" aria-checked="{{ap.aria}}" onClick="{{ap.pick}}" style=\"""" + BTN + """ height: 40px; border-radius: 19px; background: {{ap.bg}}; box-shadow: {{ap.shadow}}; font-family: {{fUi}}; font-size: 14px; font-weight: {{ap.weight}}; color: {{t.ink}}; text-align: center">{{ap.label}}</button></sc-for>
</div>
</div>
</div>
</sc-if>
"""

MONTH = """
<sc-if value="{{sMonth}}" hint-placeholder-val="{{ false }}">
""" + SHEET_OPEN + """
<div role="dialog" aria-label="Choose a date" style="position: absolute; left: 8px; right: 8px; bottom: 8px; border-radius: 40px; background: {{t.sheet}}; box-shadow: 0 -10px 40px rgba(0,0,0,0.18); padding-bottom: 30px">
""" + GRABBER + sheet_head('December 2026') + """
<div style="margin: 14px 16px 0; display: grid; grid-template-columns: repeat(7, minmax(0, 1fr))">
<sc-for list="{{dow}}" as="w" hint-placeholder-count="7"><span style="text-align: center; font-family: {{fUi}}; font-size: 11px; font-weight: 600; letter-spacing: 0.06em; color: {{t.ink3}}; padding-bottom: 6px">{{w}}</span></sc-for>
<sc-for list="{{month}}" as="c" hint-placeholder-count="35"><div style="height: 48px; display: flex; align-items: center; justify-content: center"><sc-if value="{{c.show}}" hint-placeholder-val="{{ true }}"><button aria-label="{{c.aria}}" disabled="{{c.disabled}}" onClick="{{c.pick}}" style=\"""" + BTN + """ width: 44px; height: 44px; border-radius: 22px; box-sizing: border-box; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px; font-family: {{fUi}}; font-size: 16px; font-weight: {{c.weight}}; background: {{c.bg}}; color: {{c.color}}; border: {{c.border}}; opacity: {{c.opacity}}; cursor: {{c.cursor}}">{{c.label}}<span style="width: 4px; height: 4px; border-radius: 2px; background: {{c.dot}}"></span></button></sc-if></div></sc-for>
</div>
<p style="margin: 10px 24px 0; font-family: {{fUi}}; font-size: 13px; line-height: 18px; color: {{t.ink2}}">Dates with a dot have a devotional. All of them read offline.</p>
</div>
</div>
</sc-if>
"""

SHARE_CARD = """
<div style="width: {{cardSize}}px; height: {{cardSize}}px; margin: 0 auto; border-radius: 20px; background: #12110E; position: relative; box-sizing: border-box; padding: 32px 30px; display: flex; flex-direction: column; box-shadow: 0 12px 30px rgba(0,0,0,0.18)">
<div aria-hidden="true" style="position: absolute; inset: 12px; border-radius: 12px; border: 1px solid rgba(255,215,0,0.45)"></div>
<div style="display: flex; justify-content: space-between; align-items: baseline">
<span style="font-family: {{fDisp}}; font-size: 22px; font-weight: 600; color: #FFD700; letter-spacing: -0.01em">Selah</span>
<span style="font-family: {{fUi}}; font-size: 10px; font-weight: 600; letter-spacing: 0.12em; color: #B8B0A1">18 DECEMBER 2026</span>
</div>
<p style="margin: 22px 0 0; font-family: {{fDisp}}; font-size: 23px; line-height: 28px; font-weight: 600; color: #F4EFE5">It is time to go forward</p>
<p style="margin: 12px 0 0; font-family: {{fBodySerif}}; font-style: italic; font-size: 13px; line-height: 19px; color: #E6DFD1">“Moses my servant is dead; now therefore arise, go over this Jordan, thou, and all this people, unto the land which I do give to them, even to the children of Israel.”</p>
<p style="margin: 10px 0 0; font-family: {{fUi}}; font-size: 11px; font-weight: 600; letter-spacing: 0.1em; color: #FFD700">JOSHUA 1:2 · KJV</p>
<div style="flex: 1"></div>
<p style="margin: 0; font-family: {{fUi}}; font-size: 10px; font-weight: 600; letter-spacing: 0.12em; color: #958D7E">GOD'S EMBASSY · DAILY DEVOTIONAL</p>
</div>
"""

SHAREP = """
<sc-if value="{{sShareP}}" hint-placeholder-val="{{ false }}">
""" + SHEET_OPEN + """
<div role="dialog" aria-label="Share preview" style="position: absolute; left: 0; right: 0; top: 64px; bottom: 0; border-radius: 40px 40px 0 0; background: {{t.sheet}}; box-shadow: 0 -10px 40px rgba(0,0,0,0.18); display: flex; flex-direction: column">
""" + GRABBER + sheet_head('Share') + """
<p style="margin: 4px 24px 0; font-family: {{fUi}}; font-size: 14px; line-height: 20px; color: {{t.ink2}}">This is what people will receive.</p>
<div style="flex: 1"></div>
""" + SHARE_CARD + """
<p style="margin: 20px 32px 0; text-align: center; font-family: {{fUi}}; font-size: 13px; line-height: 19px; color: {{t.ink2}}">Shared as a square image with the title and key verse.</p>
<div style="flex: 1"></div>
<div style="padding: 0 20px 44px">
<button onClick="{{shareNow}}" style=\"""" + BTN + """ width: 100%; height: 54px; border-radius: 27px; box-sizing: border-box; background: {{t.gold}}; color: {{t.onGold}}; border: {{t.ring}}; display: flex; align-items: center; justify-content: center; gap: 10px; font-family: {{fUi}}; font-size: 17px; font-weight: 600">""" + ICON['share'] + """Share</button>
</div>
</div>
</div>
</sc-if>
"""

SHARES = """
<sc-if value="{{sShareS}}" hint-placeholder-val="{{ false }}">
""" + SHEET_OPEN + """
<div role="dialog" aria-label="Share sheet" style="position: absolute; left: 8px; right: 8px; bottom: 8px; border-radius: 40px; background: {{t.sysBg}}; box-shadow: 0 -10px 40px rgba(0,0,0,0.2); padding: 18px 0 34px; font-family: {{fSys}}; color: {{t.sysInk}}">
""" + GRABBER + """
<div style="display: flex; align-items: center; gap: 12px; padding: 8px 14px 14px 20px">
<div style="width: 52px; height: 52px; border-radius: 10px; background: #12110E; display: flex; align-items: center; justify-content: center; font-family: {{fDisp}}; font-size: 13px; font-weight: 600; color: #FFD700">Selah</div>
<div style="flex: 1; min-width: 0"><p style="margin: 0; font-size: 15px; font-weight: 600">It is time to go forward</p><p style="margin: 2px 0 0; font-size: 13px; color: {{t.sysInk2}}">PNG image</p></div>
<button aria-label="Close" onClick="{{closeSheet}}" style=\"""" + BTN + """ width: 36px; height: 36px; border-radius: 18px; background: {{t.sysFill}}; display: flex; align-items: center; justify-content: center; color: {{t.sysInk2}}">""" + ICON['close'] + """</button>
</div>
<div style="height: 1px; background: {{t.sysSep}}"></div>
<div style="display: flex; justify-content: space-around; padding: 18px 12px 16px">
<button onClick="{{closeSheet}}" style=\"""" + BTN + """ display: flex; flex-direction: column; align-items: center; gap: 6px; width: 72px"><span style="width: 60px; height: 60px; border-radius: 16px; background: {{t.sysTile}}; display: flex; align-items: center; justify-content: center; color: {{t.sysInk}}"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 11.5c0-4 3.6-7 8-7s8 3 8 7-3.6 7-8 7c-1 0-2-.1-2.9-.4L5 19.5l1.2-3.4C4.8 14.8 4 13.2 4 11.5z"/></svg></span><span style="font-size: 11px; color: {{t.sysInk}}">Messages</span></button><button onClick="{{closeSheet}}" style=\"""" + BTN + """ display: flex; flex-direction: column; align-items: center; gap: 6px; width: 72px"><span style="width: 60px; height: 60px; border-radius: 16px; background: {{t.sysTile}}; display: flex; align-items: center; justify-content: center; color: {{t.sysInk}}"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3.5 6.5h17v11h-17zM3.5 7l8.5 6.5L20.5 7"/></svg></span><span style="font-size: 11px; color: {{t.sysInk}}">Mail</span></button><button onClick="{{closeSheet}}" style=\"""" + BTN + """ display: flex; flex-direction: column; align-items: center; gap: 6px; width: 72px"><span style="width: 60px; height: 60px; border-radius: 16px; background: {{t.sysTile}}; display: flex; align-items: center; justify-content: center; color: {{t.sysInk}}"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 3.5h12v17H6zM9 8h6M9 12h6M9 16h4"/></svg></span><span style="font-size: 11px; color: {{t.sysInk}}">Notes</span></button><button onClick="{{closeSheet}}" style=\"""" + BTN + """ display: flex; flex-direction: column; align-items: center; gap: 6px; width: 72px"><span style="width: 60px; height: 60px; border-radius: 16px; background: {{t.sysTile}}; display: flex; align-items: center; justify-content: center; color: {{t.sysInk}}"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 12h.01M12 12h.01M18 12h.01"/></svg></span><span style="font-size: 11px; color: {{t.sysInk}}">More</span></button>
</div>
<div style="margin: 0 16px; border-radius: 14px; background: {{t.sysCard}}; overflow: hidden">
<button onClick="{{closeSheet}}" style=\"""" + BTN + """ width: 100%; height: 48px; padding: 0 16px; display: flex; align-items: center; justify-content: space-between; font-size: 16px; color: {{t.sysInk}}"><span>Copy</span><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2"/></svg></button>
<div style="margin-left: 16px; height: 1px; background: {{t.sysSep}}"></div>
<button onClick="{{closeSheet}}" style=\"""" + BTN + """ width: 100%; height: 48px; padding: 0 16px; display: flex; align-items: center; justify-content: space-between; font-size: 16px; color: {{t.sysInk}}"><span>Save Image</span><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11M7.5 10.5L12 15l4.5-4.5M5 19.5h14"/></svg></button>
</div>
</div>
</div>
</sc-if>
"""

PRE = """
<sc-if value="{{sPre}}" hint-placeholder-val="{{ false }}">
""" + SHEET_OPEN + """
<div role="dialog" aria-label="Daily reminder" style="position: absolute; left: 0; right: 0; top: 64px; bottom: 0; border-radius: 40px 40px 0 0; background: {{t.sheet}}; display: flex; flex-direction: column; align-items: center; text-align: center; padding: 0 28px 44px; box-sizing: border-box">
""" + GRABBER + """
<div style="flex: 1"></div>
<div style="width: 76px; height: 76px; border-radius: 38px; box-sizing: border-box; background: {{t.gold}}; border: {{t.ring}}; display: flex; align-items: center; justify-content: center; color: #1A1712">""" + ICON['bell'] + """</div>
<h2 style="margin: 24px 0 0; font-family: {{fDisp}}; font-size: 28px; line-height: 34px; font-weight: 600; color: {{t.ink}}">A gentle daily reminder</h2>
<p style="margin: 12px 0 0; max-width: 310px; font-family: {{fUi}}; font-size: 15px; line-height: 23px; color: {{t.ink2}}">Pick a time, and Selah will remind you once a day to read the devotional. You can change it or turn it off in Settings.</p>
<p style="margin: 14px 0 0; max-width: 310px; font-family: {{fUi}}; font-size: 13px; line-height: 19px; color: {{t.ink2}}">Next, your iPhone will ask to allow notifications.</p>
<div style="flex: 1.3"></div>
<button onClick="{{preContinue}}" style=\"""" + BTN + """ width: 100%; height: 54px; border-radius: 27px; box-sizing: border-box; background: {{t.gold}}; color: {{t.onGold}}; border: {{t.ring}}; font-family: {{fUi}}; font-size: 17px; font-weight: 600; text-align: center">Continue</button>
<button onClick="{{closeSheet}}" style=\"""" + BTN + """ margin-top: 8px; width: 100%; height: 48px; font-family: {{fUi}}; font-size: 16px; font-weight: 600; color: {{t.goldText}}; text-align: center">Not now</button>
</div>
</div>
</sc-if>
"""

ALERT = """
<sc-if value="{{sAlert}}" hint-placeholder-val="{{ false }}">
<div style="position: absolute; inset: 0; z-index: 60; background: rgba(0,0,0,0.28); display: flex; align-items: center; justify-content: center; font-family: {{fSys}}">
<div role="alertdialog" aria-label="Allow notifications" style="width: 300px; border-radius: 34px; background: {{t.alertBg}}; backdrop-filter: blur(30px); -webkit-backdrop-filter: blur(30px); box-shadow: 0 20px 50px rgba(0,0,0,0.25); padding: 22px 16px 16px; box-sizing: border-box; text-align: center; color: {{t.sysInk}}">
<p style="margin: 0 8px; font-size: 17px; line-height: 22px; font-weight: 600">“Selah” Would Like to Send You Notifications</p>
<p style="margin: 8px 8px 0; font-size: 14px; line-height: 19px">Notifications may include alerts, sounds and icon badges. These can be configured in Settings.</p>
<div style="margin-top: 18px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px">
<button onClick="{{deny}}" style=\"""" + BTN + """ height: 48px; border-radius: 24px; background: {{t.sysFill}}; font-size: 17px; font-weight: 500; color: {{t.sysInk}}; text-align: center">Don't Allow</button>
<button onClick="{{allow}}" style=\"""" + BTN + """ height: 48px; border-radius: 24px; background: {{t.sysFill}}; font-size: 17px; font-weight: 600; color: {{t.sysBlue}}; text-align: center">Allow</button>
</div>
</div>
</div>
</sc-if>
"""

SCRIPT = open(HERE + '/proto.js').read()

PROPS = ('{"dark":{"editor":"boolean","default":false,"section":"Look"},'
 '"textStep":{"editor":"range","min":1,"max":5,"step":1,"default":3,"section":"Look"},'
 '"bodyFont":{"editor":"enum","options":["serif","sans"],"default":"serif","section":"Look"},'
 '"gold":{"editor":"enum","options":["accent","more"],"default":"accent","section":"Look"},'
 '"screen":{"editor":"enum","options":["welcome","today","past","reader","settings"],"default":"today","section":"Start"},'
 '"state":{"editor":"enum","options":["normal","offline","empty","error"],"default":"normal","section":"Start"},'
 '"sheet":{"editor":null},"date":{"editor":null},"from":{"editor":null},"reminder":{"editor":null},"wheel":{"editor":null},"scroll":{"editor":null},'
 '"$preview":{"width":402,"height":874}}')

HTML = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Selah prototype, iOS</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin="">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Epilogue:wght@500;600;700&amp;family=Literata:ital,opsz,wght@0,7..72,400;0,7..72,600;1,7..72,400&amp;family=Poppins:wght@400;500;600&amp;display=swap">
<style>
body{margin:0}
</style>
</helmet>
<div style="position: relative; width: 402px; height: 874px; overflow: hidden; background: {{t.bg}}; color: {{t.ink}}; font-family: {{fUi}}; -webkit-font-smoothing: antialiased">
""" + TODAY + PAST + READER + SETTINGS + TABBAR + WELCOME + AA + MONTH + SHAREP + SHARES + PRE + ALERT + STATUS + """
<div aria-hidden="true" style="position: absolute; left: 50%; bottom: 8px; margin-left: -70px; width: 140px; height: 5px; border-radius: 3px; z-index: 90; background: {{homeBar}}"></div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='""" + PROPS + """'>
""" + SCRIPT + """
</script>
</body>
</html>
"""
HTML = HTML.replace('__LABEL__', LABEL).replace('__DIAMOND__', ICON['diamond'])
open(PROJ + 'Prototype.dc.html', 'w').write(HTML)
print(len(HTML))
