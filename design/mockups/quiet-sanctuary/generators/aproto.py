#!/usr/bin/env python3
# Generates project/AndroidPrototype.dc.html (Quiet Sanctuary, Android).
import sys, re, os
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin="">\n'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,300;0,6..72,400;0,6..72,500;0,6..72,600;1,6..72,300;1,6..72,400&amp;family=Poppins:wght@400;500;600&amp;family=Roboto:wght@400;500&amp;display=swap">')

BR = "border: 0; background: transparent; padding: 0; margin: 0; font: inherit; color: inherit; cursor: pointer; text-align: inherit;"

pairs = set()
def fz(size, lh):
    """Scaled UI text: follows the phone's font scale."""
    pairs.add((size, lh))
    return f"font-size: {{{{u.f{size}}}}}px; line-height: {{{{u.l{size}x{lh}}}}}px;"

LABEL = f"margin: 0; font-family: {{{{fUi}}}}; {fz(11, 16)} font-weight: 500; letter-spacing: 0.16em; color: {{{{t.muted}}}};"

def icon(name, size=24, extra=''):
    d = re.search(r' d="([^"]+)"', open(f'{HERE}/icons/{name}.svg').read()).group(1)
    return f'<svg width="{size}" height="{size}" viewBox="0 -960 960 960" fill="currentColor" aria-hidden="true" style="flex: 0 0 auto; {extra}"><path d="{d}"/></svg>'

IBTN = f"{BR} width: 48px; height: 48px; border-radius: 24px; flex: 0 0 auto; display: flex; align-items: center; justify-content: center; color: {{{{t.ink}}}};"
AA_BTN = f'<button aria-label="Text and appearance" onClick="{{{{openAa}}}}" style="{IBTN} font-family: {{{{fRead}}}}; font-size: 20px; line-height: 24px; font-weight: 400">Aa</button>'
SHARE_BTN = f'<button aria-label="Share" onClick="{{{{openShare}}}}" style="{IBTN}">{icon("share")}</button>'
CAL_BTN = f'<button aria-label="Choose a date" onClick="{{{{openMonth}}}}" style="{IBTN}">{icon("calendar_month")}</button>'
BACK_BTN = f'<button aria-label="Navigate up" onClick="{{{{back}}}}" style="{IBTN}">{icon("arrow_back")}</button>'
WORDMARK = (f'<span style="display: inline-flex; align-items: flex-start; gap: 3px; padding-left: 20px"><span style="font-family: {{{{fRead}}}}; {fz(24, 28)} font-weight: 400; letter-spacing: 0.01em; color: {{{{t.ink}}}}">Selah</span>'
            '<span aria-hidden="true" style="width: 6px; height: 6px; border-radius: 3px; margin-top: 6px; background: #FFD700"></span></span>')

def bar(left, title, title_op, right, hair, move='none'):
    t = ''
    if title:
        t = f'<span style="display: block; overflow: hidden; white-space: nowrap; text-overflow: ellipsis; font-family: {{{{fRead}}}}; font-size: {{{{u.barT}}}}px; line-height: {{{{u.barTl}}}}px; font-weight: 400; color: {{{{t.ink}}}}; opacity: {title_op}; transition: opacity 220ms ease-out">{title}</span>'
    pad = '4px' if left == BACK_BTN else '20px'
    inner = left if left == WORDMARK else f'{left}<div style="flex: 1; min-width: 0; padding-left: {pad}">{t}</div>'
    if left == WORDMARK:
        inner = f'<div style="flex: 1; min-width: 0">{left}</div>'
    return f'''<header style="position: absolute; left: 0; right: 0; top: 0; z-index: 10; padding-top: 44px; background: {{{{t.bg}}}}; border-bottom: 1px solid {hair}; transform: {move}; transition: transform 220ms ease-out, border-color 220ms ease-out">
<div style="min-height: 64px; padding: 0 4px; box-sizing: border-box; display: flex; align-items: center">
{inner}
<div style="display: flex; align-items: center; flex: 0 0 auto">{right}</div>
</div>
</header>'''

def para_parts():
    return ('<sc-for list="{{blk.parts}}" as="pt" hint-placeholder-count="1"><sc-if value="{{pt.b}}" hint-placeholder-val="{{ false }}"><b style="font-weight: 600">{{pt.t}}</b></sc-if>'
            '<sc-if value="{{pt.r}}" hint-placeholder-val="{{ true }}">{{pt.t}}</sc-if></sc-for>')

def devotional(x):
    body = "font-family: {{fRead}}; font-size: {{fs.body}}px; line-height: {{fs.bodyLh}}px; color: {{t.ink}}"
    return f'''<div style="padding: 0 24px">
<h1 style="margin: 0; font-family: {{{{fRead}}}}; font-weight: 300; font-size: {{{{fs.title}}}}px; line-height: {{{{fs.titleLh}}}}px; letter-spacing: -0.012em; color: {{{{t.ink}}}}">{{{{{x}.title}}}}</h1>
<p style="{LABEL} margin-top: 12px">GOD'S EMBASSY | DAILY DEVOTIONAL</p>
<section aria-label="Key verse" style="margin-top: 44px; display: flex; flex-direction: column; align-items: center; text-align: center">
<p style="{LABEL}">KEY VERSE</p>
<p style="margin: 16px 0 0; max-width: 344px; font-family: {{{{fRead}}}}; font-style: italic; font-weight: 400; font-size: {{{{fs.verse}}}}px; line-height: {{{{fs.verseLh}}}}px; color: {{{{t.ink}}}}">{{{{{x}.verse}}}}</p>
<p style="{LABEL} margin-top: 16px">{{{{{x}.refCaps}}}}</p>
</section>
<sc-if value="{{{{{x}.full}}}}" hint-placeholder-val="{{{{ true }}}}">
<div style="margin-top: 48px; padding-top: 40px; border-top: 1px solid {{{{t.hair}}}}">
<sc-for list="{{{{{x}.blocks}}}}" as="blk" hint-placeholder-count="6">
<sc-if value="{{{{blk.isP}}}}" hint-placeholder-val="{{{{ true }}}}"><p style="margin: {{{{blk.mt}}}}px 0 0; {body}">{para_parts()}</p></sc-if>
<sc-if value="{{{{blk.isLi}}}}" hint-placeholder-val="{{{{ false }}}}"><div style="margin-top: 16px; display: flex; gap: 12px"><span style="flex: 0 0 auto; min-width: 18px; font-family: {{{{fRead}}}}; font-size: {{{{fs.body}}}}px; line-height: {{{{fs.bodyLh}}}}px; color: {{{{t.muted}}}}">{{{{blk.n}}}}.</span><p style="margin: 0; {body}">{para_parts()}</p></div></sc-if>
</sc-for>
</div>
<div data-anchor="readings" style="margin-top: 48px; padding-top: 40px; border-top: 1px solid {{{{t.hair}}}}">
<p style="{LABEL}">READINGS</p>
<p style="margin: 12px 0 0; {body}">{{{{{x}.readLine}}}}</p>
</div>
<section data-anchor="prayer" aria-label="Prayer" style="margin-top: 48px; padding-top: 56px; border-top: 1px solid {{{{t.hair}}}}; display: flex; flex-direction: column; align-items: center; text-align: center">
<p style="{LABEL}">PRAYER</p>
<ol style="margin: 40px 0 0; padding: 0; list-style: none; max-width: 320px; display: flex; flex-direction: column; gap: 44px">
<sc-for list="{{{{{x}.prayer}}}}" as="pp" hint-placeholder-count="5"><li style="display: flex; flex-direction: column; align-items: center; gap: 10px"><span style="font-family: {{{{fUi}}}}; {fz(11, 14)} font-weight: 500; letter-spacing: 0.16em; color: {{{{t.muted}}}}">{{{{pp.n}}}}</span><span style="font-family: {{{{fRead}}}}; font-size: {{{{fs.verse}}}}px; line-height: {{{{fs.verseLh}}}}px; color: {{{{t.ink}}}}">{{{{pp.t}}}}</span></li></sc-for>
</ol>
</section>
<div style="margin-top: 64px; padding-top: 56px; border-top: 1px solid {{{{t.hair}}}}; display: flex; flex-direction: column; align-items: center; text-align: center">
<p style="margin: 0; max-width: 320px; font-family: {{{{fRead}}}}; font-style: italic; font-size: {{{{fs.verse}}}}px; line-height: {{{{fs.verseLh}}}}px; color: {{{{t.ink}}}}">{{{{{x}.blessing}}}}</p>
<p style="margin: 32px 0 0; font-family: {{{{fRead}}}}; {fz(18, 24)} color: {{{{t.ink}}}}">Pastor Bod</p>
<p style="{LABEL} margin-top: 6px">GOD'S EMBASSY</p>
</div>
</sc-if>
<sc-if value="{{{{{x}.placeholder}}}}" hint-placeholder-val="{{{{ false }}}}">
<p style="margin: 48px 0 0; padding-top: 24px; border-top: 1px solid {{{{t.hair}}}}; font-family: {{{{fUi}}}}; {fz(13, 20)} color: {{{{t.muted}}}}">Placeholder for the mockup. This date's full devotional, readings and prayer points will come from the church's archive.</p>
</sc-if>
<div style="height: 160px"></div>
</div>'''

SCROLL = 'class="aqs" style="position: absolute; inset: 0; overflow-y: auto; padding-top: 108px; box-sizing: border-box"'
BTN = f"{BR} min-height: 52px; padding: 10px 24px; box-sizing: border-box; border-radius: 12px; background: {{{{t.acc}}}}; color: {{{{t.onAcc}}}}; font-family: {{{{fUi}}}}; {fz(16, 22)} font-weight: 500; text-align: center;"
TBTN = f"{BR} min-height: 48px; padding: 8px 16px; box-sizing: border-box; border-radius: 12px; font-family: {{{{fUi}}}}; {fz(15, 20)} font-weight: 500; color: {{{{t.acc}}}}; text-align: center;"
H28 = f"font-family: {{{{fRead}}}}; {fz(28, 34)} font-weight: 300; text-wrap: balance; color: {{{{t.ink}}}}"
P17 = f"font-family: {{{{fRead}}}}; {fz(17, 27)} color: {{{{t.muted}}}}"

TODAY = f'''<sc-if value="{{{{mToday}}}}" hint-placeholder-val="{{{{ true }}}}">
<div style="position: absolute; inset: 0; z-index: 1; visibility: {{{{dToday}}}}">
{bar(WORDMARK, '', '0', AA_BTN + SHARE_BTN, '{{todayHair}}', '{{barMove}}')}
<div ref="{{{{setTodayEl}}}}" onScroll="{{{{onTodayScroll}}}}" {SCROLL}>
<sc-if value="{{{{isOffline}}}}" hint-placeholder-val="{{{{ false }}}}">
<div role="status" style="margin: 0 24px; padding: 12px 0; border-bottom: 1px solid {{{{t.hair}}}}; display: flex; gap: 10px; align-items: center; color: {{{{t.muted}}}}">{icon('wifi_off', 18)}<span style="font-family: {{{{fUi}}}}; {fz(12, 18)}">Offline. Everything saved on this phone still opens.</span></div>
</sc-if>
<p style="{LABEL} padding: 12px 24px 0">{{{{todayCaps}}}}</p>
<div role="group" aria-label="This week" style="margin: 14px 12px 0; display: grid; grid-template-columns: repeat(7, minmax(0, 1fr))">
<sc-for list="{{{{week}}}}" as="d" hint-placeholder-count="7"><button aria-label="{{{{d.aria}}}}" aria-current="{{{{d.cur}}}}" disabled="{{{{d.disabled}}}}" onClick="{{{{d.pick}}}}" style="{BR} min-height: 64px; display: flex; flex-direction: column; align-items: center; gap: 4px; padding: 4px 0; opacity: {{{{d.opacity}}}}; cursor: {{{{d.cursor}}}}"><span style="font-family: {{{{fUi}}}}; {fz(11, 14)} font-weight: 500; letter-spacing: 0.12em; color: {{{{t.muted}}}}">{{{{d.letter}}}}</span><span style="font-family: {{{{fRead}}}}; {fz(19, 26)} font-weight: {{{{d.weight}}}}; color: {{{{d.color}}}}">{{{{d.num}}}}</span><span style="width: 5px; height: 5px; border-radius: 3px; background: {{{{d.dot}}}}"></span></button></sc-for>
</div>
<div style="margin: 16px 24px 40px; height: 1px; background: {{{{t.hair}}}}"></div>
<sc-if value="{{{{todayNormal}}}}" hint-placeholder-val="{{{{ true }}}}">
{devotional('td')}
</sc-if>
<sc-if value="{{{{isEmpty}}}}" hint-placeholder-val="{{{{ false }}}}">
<div style="padding: 72px 36px 120px; display: flex; flex-direction: column; align-items: center; text-align: center">
<p style="{LABEL}">FRIDAY, DECEMBER 18</p>
<p style="margin: 20px 0 0; {H28}">Today's devotional isn't here yet</p>
<p style="margin: 16px 0 0; max-width: 300px; {P17}">It will appear here as soon as it is published. Yesterday's is ready to read.</p>
<button onClick="{{{{openYesterday}}}}" style="{TBTN} margin-top: 32px; padding: 8px 24px; border: 1px solid {{{{t.acc}}}}">Read yesterday's devotional</button>
</div>
</sc-if>
<sc-if value="{{{{isError}}}}" hint-placeholder-val="{{{{ false }}}}">
<div style="padding: 72px 36px 120px; display: flex; flex-direction: column; align-items: center; text-align: center">
<p style="margin: 0; {H28}">We couldn't get new devotionals</p>
<p style="margin: 16px 0 0; max-width: 300px; {P17}">Check your connection and try again. Everything saved on this phone still opens.</p>
<button onClick="{{{{retry}}}}" style="{BTN} margin-top: 32px; padding: 10px 32px">Try again</button>
<button onClick="{{{{goPast}}}}" style="{TBTN} margin-top: 8px">Read past devotionals</button>
</div>
</sc-if>
</div>
</div>
</sc-if>'''

BIGTITLE = f"margin: 0; padding: 4px 24px 0; font-family: {{{{fRead}}}}; {fz(36, 42)} font-weight: 300; letter-spacing: -0.01em; color: {{{{t.ink}}}}"

PAST = f'''<sc-if value="{{{{mPast}}}}" hint-placeholder-val="{{{{ false }}}}">
<div style="position: absolute; inset: 0; z-index: 1; visibility: {{{{dPast}}}}">
{bar('', 'Past', '{{pastTitleOp}}', CAL_BTN, '{{pastHair}}')}
<div ref="{{{{setPastEl}}}}" onScroll="{{{{onPastScroll}}}}" {SCROLL}>
<h1 style="{BIGTITLE}">Past</h1>
<div style="position: sticky; top: 0; z-index: 2; background: {{{{t.bg}}}}; padding: 28px 24px 10px; border-bottom: 1px solid {{{{t.hair}}}}">
<p style="{LABEL}">DECEMBER 2026</p>
</div>
<div role="list">
<sc-for list="{{{{past}}}}" as="row" hint-placeholder-count="8"><div role="listitem"><button onClick="{{{{row.open}}}}" style="{BR} width: 100%; min-height: 76px; padding: 14px 24px; box-sizing: border-box; display: flex; align-items: baseline; gap: 18px; text-align: left">
<span style="flex: 0 0 {{{{u.dateCol}}}}px; display: flex; flex-direction: column"><span style="font-family: {{{{fUi}}}}; {fz(11, 14)} font-weight: 500; letter-spacing: 0.12em; color: {{{{row.dateColor}}}}">{{{{row.wd}}}}</span><span style="font-family: {{{{fRead}}}}; {fz(22, 28)} font-weight: 300; color: {{{{row.dateColor}}}}">{{{{row.day}}}}</span></span>
<span style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 4px; padding-top: 12px"><span style="font-family: {{{{fRead}}}}; {fz(19, 25)} color: {{{{t.ink}}}}">{{{{row.title}}}}</span><span style="font-family: {{{{fUi}}}}; {fz(12, 17)} color: {{{{t.muted}}}}">{{{{row.ref}}}}</span></span>
</button><div style="margin-left: {{{{u.dateInset}}}}px; height: 1px; background: {{{{t.hair}}}}"></div></div></sc-for>
</div>
<p style="margin: 28px 24px 0; text-align: center; font-family: {{{{fUi}}}}; {fz(12, 18)} color: {{{{t.muted}}}}">All 18 devotionals are saved on this phone.</p>
<div style="height: 130px"></div>
</div>
</div>
</sc-if>'''

READER = f'''<sc-if value="{{{{mReader}}}}" hint-placeholder-val="{{{{ false }}}}">
<div aria-hidden="true" style="position: absolute; inset: 0; z-index: 2; background: #000000; opacity: {{{{peekShade}}}}; pointer-events: none"></div>
<div class="aqf" style="position: absolute; inset: 0; z-index: 3; background: {{{{t.bg}}}}; overflow: hidden; transform-origin: 50% 36%; transform: {{{{rMove}}}}; opacity: {{{{rOp}}}}; border-radius: {{{{rRadius}}}}px; box-shadow: {{{{rShadow}}}}; transition: {{{{rTrans}}}}">
{bar(BACK_BTN, '{{rd.title}}', '{{readerTitleOp}}', AA_BTN + SHARE_BTN, '{{readerHair}}', '{{barMove}}')}
<div ref="{{{{setReaderEl}}}}" onScroll="{{{{onReaderScroll}}}}" {SCROLL}>
<p style="{LABEL} padding: 20px 24px 24px">{{{{rd.dateCaps}}}}</p>
{devotional('rd')}
</div>
</div>
</sc-if>'''

ROW = "width: 100%; min-height: 72px; padding: 12px 24px; box-sizing: border-box; display: flex; align-items: center; justify-content: space-between; gap: 16px"
ROWLBL = f"font-family: {{{{fRead}}}}; {fz(18, 24)} color: {{{{t.ink}}}}"
ROWVAL = f"font-family: {{{{fUi}}}}; {fz(14, 20)} color: {{{{t.muted}}}}"
HAIR_IN = '<div style="margin-left: 24px; height: 1px; background: {{t.hair}}"></div>'
HAIR = '<div style="height: 1px; background: {{t.hair}}"></div>'
NOTE = f"margin: 10px 24px 0; font-family: {{{{fUi}}}}; {fz(12, 18)} color: {{{{t.muted}}}}"

def two(label, val):
    return f'<span style="min-width: 0; display: flex; flex-direction: column; gap: 2px; text-align: left"><span style="{ROWLBL}">{label}</span><span style="{ROWVAL}">{val}</span></span>'
def setrow(label, val, click='openAa'):
    return f'<button onClick="{{{{{click}}}}}" style="{BR} {ROW}">{two(label, val)}</button>'

SWITCH = f'''<span aria-hidden="true" style="position: relative; flex: 0 0 auto; width: 52px; height: 32px; border-radius: 16px; box-sizing: border-box; background: {{{{sw.track}}}}; border: 2px solid {{{{sw.border}}}}; transition: background 220ms ease-out, border-color 220ms ease-out"><span style="position: absolute; top: {{{{sw.top}}}}px; left: {{{{sw.left}}}}px; width: {{{{sw.size}}}}px; height: {{{{sw.size}}}}px; border-radius: 50%; background: {{{{sw.knob}}}}; color: {{{{t.acc}}}}; display: flex; align-items: center; justify-content: center; transition: all 220ms ease-out"><sc-if value="{{{{remShowTime}}}}" hint-placeholder-val="{{{{ false }}}}">{icon('check', 16)}</sc-if></span></span>'''

SETTINGS = f'''<sc-if value="{{{{mSettings}}}}" hint-placeholder-val="{{{{ false }}}}">
<div style="position: absolute; inset: 0; z-index: 1; visibility: {{{{dSettings}}}}">
{bar('', 'Settings', '{{setTitleOp}}', '', '{{setHair}}')}
<div ref="{{{{setSetEl}}}}" onScroll="{{{{onSetScroll}}}}" {SCROLL}>
<h1 style="{BIGTITLE}">Settings</h1>
<p style="{LABEL} padding: 36px 24px 10px">READING</p>
{HAIR}
{setrow('Text size', '{{sizeName}}')}
{HAIR_IN}
{setrow('Line spacing', '{{spacingName}}')}
{HAIR_IN}
{setrow('Appearance', '{{appearanceName}}')}
{HAIR}
<p style="{LABEL} padding: 40px 24px 10px">DAILY REMINDER</p>
{HAIR}
<button role="switch" aria-checked="{{{{remAria}}}}" onClick="{{{{toggleReminder}}}}" style="{BR} {ROW}"><span style="{ROWLBL}">Daily reminder</span>{SWITCH}</button>
<sc-if value="{{{{remShowTime}}}}" hint-placeholder-val="{{{{ false }}}}">
{HAIR_IN}
{setrow('Time', '{{timeLabel}}', 'openTime')}
</sc-if>
{HAIR}
<sc-if value="{{{{remDenied}}}}" hint-placeholder-val="{{{{ false }}}}">
<p style="{NOTE}">Notifications are off for Selah, so the reminder can't sound. To allow them, open your phone's Settings, then Apps, then Selah, then Notifications.</p>
</sc-if>
<sc-if value="{{{{remNote}}}}" hint-placeholder-val="{{{{ true }}}}">
<p style="{NOTE}">One quiet reminder a day, set on this phone. It works without a connection.</p>
</sc-if>
<p style="{LABEL} padding: 40px 24px 10px">ABOUT</p>
{HAIR}
<div style="{ROW}">{two('Church', "God's Embassy")}</div>
{HAIR_IN}
<div style="{ROW}">{two('Version', '0.1 (beta)')}</div>
{HAIR}
<p style="{NOTE}">After the first sync, every devotional is saved on this phone, so you can read without a connection.</p>
<div style="margin-top: 48px; padding: 0 24px; display: flex; flex-direction: column; align-items: center; text-align: center">
<span style="display: inline-flex; align-items: flex-start; gap: 3px"><span style="font-family: {{{{fRead}}}}; {fz(20, 24)} color: {{{{t.muted}}}}">Selah</span><span aria-hidden="true" style="width: 5px; height: 5px; border-radius: 3px; margin-top: 5px; background: #FFD700"></span></span>
<p style="margin: 4px 0 0; font-family: {{{{fUi}}}}; {fz(11, 16)} color: {{{{t.muted}}}}">A daily devotional from God's Embassy</p>
</div>
<div style="height: 130px"></div>
</div>
</div>
</sc-if>'''

def navbtn(key, name, ic):
    return (f'<button aria-label="{name}" aria-current="{{{{tab_{key}.cur}}}}" onClick="{{{{go_{key}}}}}" style="{BR} flex: 1; min-width: 0; min-height: 64px; padding: 6px 0; box-sizing: border-box; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 4px; color: {{{{tab_{key}.color}}}}">'
            f'<span style="width: 56px; height: 32px; border-radius: 16px; display: flex; align-items: center; justify-content: center; background: {{{{tab_{key}.pill}}}}; transition: background 220ms ease-out">{icon(ic)}</span>'
            f'<span style="font-family: {{{{fUi}}}}; {fz(12, 16)} font-weight: {{{{tab_{key}.weight}}}}">{name}</span></button>')

NAV = f'''<sc-if value="{{{{showTabs}}}}" hint-placeholder-val="{{{{ true }}}}">
<div aria-hidden="true" style="position: absolute; left: 0; right: 0; top: 0; height: 68px; z-index: 9; pointer-events: none; background: linear-gradient(to bottom, {{{{t.bg}}}} 55%, {{{{t.fade}}}}); opacity: {{{{fadeOp}}}}; transition: opacity 220ms ease-out"></div>
<div aria-hidden="true" style="position: absolute; left: 0; right: 0; bottom: 0; height: 44px; z-index: 9; pointer-events: none; background: linear-gradient(to top, {{{{t.bg}}}} 20%, {{{{t.fade}}}}); opacity: {{{{fadeOp}}}}; transition: opacity 220ms ease-out"></div>
<nav aria-label="Navigation" style="position: absolute; left: 0; right: 0; bottom: 0; z-index: 20; padding-bottom: 24px; background: {{{{t.bg}}}}; border-top: 1px solid {{{{t.hair}}}}; display: flex; transform: {{{{navMove}}}}; visibility: {{{{navVis}}}}; transition: transform 220ms ease-out, visibility 220ms">
{navbtn('today', 'Today', 'menu_book')}{navbtn('past', 'Past', 'history')}{navbtn('settings', 'Settings', 'tune')}
</nav>
</sc-if>'''

WELCOME = f'''<sc-if value="{{{{isWelcome}}}}" hint-placeholder-val="{{{{ false }}}}">
<div class="aqs" style="position: absolute; inset: 0; z-index: 40; background: {{{{t.bg}}}}; overflow-y: auto; display: flex; flex-direction: column; align-items: center; padding: 64px 32px 56px; box-sizing: border-box; text-align: center">
<div style="flex: 1"></div>
<span style="display: inline-flex; align-items: flex-start; gap: 6px; padding-left: 12px"><span style="font-family: {{{{fRead}}}}; {fz(68, 76)} font-weight: 300; letter-spacing: -0.01em; color: {{{{t.ink}}}}">Selah</span><span aria-hidden="true" style="width: 10px; height: 10px; border-radius: 5px; margin-top: 16px; background: #FFD700"></span></span>
<p style="{LABEL} margin-top: 14px">GOD'S EMBASSY</p>
<div aria-hidden="true" style="flex: 0 0 auto; margin-top: 40px; width: 32px; height: 1px; background: {{{{t.outline}}}}"></div>
<p style="margin: 40px 0 0; max-width: 300px; font-family: {{{{fRead}}}}; font-style: italic; {fz(21, 32)} color: {{{{t.ink}}}}">A few quiet minutes with God's word, every morning.</p>
<div style="flex: 1.4; min-height: 40px"></div>
<p role="status" style="margin: 0 0 16px; font-family: {{{{fUi}}}}; {fz(12, 18)} color: {{{{t.muted}}}}">Today's devotional is ready</p>
<button onClick="{{{{begin}}}}" style="{BTN} width: 100%; flex: 0 0 auto">Begin</button>
</div>
</sc-if>'''

SCRIM = f'<button aria-label="Close" onClick="{{{{closeSheet}}}}" class="aqf" style="{BR} position: absolute; inset: 0; width: 100%; height: 100%; background: {{{{t.scrim}}}}"></button>'
def handle(color='{{t.outline}}'):
    return (f'<button aria-label="Close" onClick="{{{{handleTap}}}}" onPointerDown="{{{{hDown}}}}" onPointerMove="{{{{hMove}}}}" onPointerUp="{{{{hUp}}}}" onPointerCancel="{{{{hUp}}}}" style="{BR} flex: 0 0 auto; width: 100%; height: 48px; display: flex; align-items: flex-start; justify-content: center; touch-action: none; cursor: grab"><span style="margin-top: 20px; width: 32px; height: 4px; border-radius: 2px; background: {color}"></span></button>')
def sheet(flag, label, inner, bg='{{t.sheet}}', head=''):
    return f'''<sc-if value="{{{{{flag}}}}}" hint-placeholder-val="{{{{ false }}}}">
<div style="position: absolute; inset: 0; z-index: 50">{SCRIM}
<div role="dialog" aria-label="{label}" class="aqr" style="position: absolute; left: 0; right: 0; bottom: 0; max-height: 859px; border-radius: 28px 28px 0 0; background: {bg}; display: flex; flex-direction: column; transform: {{{{sheetMove}}}}; transition: {{{{sheetTrans}}}}">
{head or handle()}
<div class="aqs" style="flex: 0 1 auto; min-height: 0; overflow-y: auto; padding-bottom: 48px">
{inner}
</div>
</div>
</div>
</sc-if>'''
def shead(title):
    return f'<h2 style="margin: 0; padding: 0 24px; font-family: {{{{fRead}}}}; {fz(22, 28)} font-weight: 400; color: {{{{t.ink}}}}">{title}</h2>'

def seg(lst, label, cols, glyph=False):
    txt = '<span style="font-family: {{fRead}}; font-size: {{o.px}}px; line-height: 28px">A</span>' if glyph else '{{o.label}}'
    font = '' if glyph else f"font-family: {{{{fUi}}}}; {fz(14, 20)}"
    al = ' aria-label="{{o.label}}"' if glyph else ''
    return (f'<div role="radiogroup" aria-label="{label}" style="margin: 12px 24px 0; border: 1px solid {{{{t.outline}}}}; border-radius: 24px; overflow: hidden; display: grid; grid-template-columns: {cols}">'
            f'<sc-for list="{{{{{lst}}}}}" as="o" hint-placeholder-count="3"><button role="radio" aria-checked="{{{{o.aria}}}}"{al} onClick="{{{{o.pick}}}}" style="{BR} min-width: 0; min-height: 48px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; gap: 6px; border-left: {{{{o.bl}}}}; border-top: {{{{o.bt}}}}; background: {{{{o.bg}}}}; {font} font-weight: {{{{o.weight}}}}; color: {{{{o.color}}}}; transition: background 220ms ease-out">'
            f'<sc-if value="{{{{o.on}}}}" hint-placeholder-val="{{{{ false }}}}">{icon("check", 18)}</sc-if>{txt}</button></sc-for></div>')

AA = sheet('sAa', 'Text and appearance', f'''{shead('Text and appearance')}
<p style="{LABEL} padding: 22px 24px 0">TEXT SIZE</p>
{seg('steps', 'Text size', 'repeat(5, minmax(0, 1fr))', True)}
<p style="margin: 14px 24px 0; font-family: {{{{fRead}}}}; font-size: {{{{fs.body}}}}px; line-height: {{{{fs.bodyLh}}}}px; color: {{{{t.ink}}}}">Now after the death of Moses the servant of the LORD it came to pass…</p>
<p style="{LABEL} padding: 24px 24px 0">LINE SPACING</p>
{seg('spacingOpts', 'Line spacing', '{{seg2}}')}
<p style="{LABEL} padding: 24px 24px 0">APPEARANCE</p>
{seg('appear', 'Appearance', '{{seg3}}')}''')

MONTH = sheet('sMonth', 'Choose a date', f'''{shead('December 2026')}
<div style="margin: 18px 16px 0; display: grid; grid-template-columns: repeat(7, minmax(0, 1fr))">
<sc-for list="{{{{dow}}}}" as="w" hint-placeholder-count="7"><span style="text-align: center; font-family: {{{{fUi}}}}; {fz(11, 16)} font-weight: 500; letter-spacing: 0.12em; color: {{{{t.muted}}}}; padding-bottom: 8px">{{{{w}}}}</span></sc-for>
<sc-for list="{{{{month}}}}" as="c" hint-placeholder-count="35"><div style="height: 52px; display: flex; align-items: center; justify-content: center"><sc-if value="{{{{c.show}}}}" hint-placeholder-val="{{{{ true }}}}"><button aria-label="{{{{c.aria}}}}" aria-current="{{{{c.cur}}}}" disabled="{{{{c.disabled}}}}" onClick="{{{{c.pick}}}}" style="{BR} width: 48px; height: 48px; border-radius: 24px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; font-family: {{{{fRead}}}}; {fz(18, 24)} font-weight: {{{{c.weight}}}}; color: {{{{c.color}}}}; border: 1px solid {{{{c.ring}}}}; opacity: {{{{c.opacity}}}}; cursor: {{{{c.cursor}}}}">{{{{c.label}}}}</button></sc-if></div></sc-for>
</div>
<p style="margin: 12px 24px 0; font-family: {{{{fUi}}}}; {fz(12, 18)} color: {{{{t.muted}}}}">Every date up to today has a devotional, saved for offline reading.</p>''')

# The share card is an image, so its text does not follow the phone's font size.
CARD = '''<div style="flex: 0 0 auto; width: 318px; height: 318px; background: #F3F1EC; border: 1px solid {{t.cardEdge}}; box-sizing: border-box; padding: 34px 32px 26px; display: flex; flex-direction: column; align-items: center; text-align: center; box-shadow: 0 14px 34px rgba(0,0,0,0.14)">
<p style="margin: 0; font-family: {{fUi}}; font-size: 9px; line-height: 12px; font-weight: 500; letter-spacing: 0.18em; color: #66625B">18 DECEMBER 2026</p>
<div style="flex: 1"></div>
<p style="margin: 0; font-family: {{fRead}}; font-style: italic; font-size: 17px; line-height: 26px; color: #24221F">“Moses my servant is dead; now therefore arise, go over this Jordan, thou, and all this people, unto the land which I do give to them, even to the children of Israel.”</p>
<p style="margin: 16px 0 0; font-family: {{fUi}}; font-size: 9px; line-height: 12px; font-weight: 500; letter-spacing: 0.18em; color: #66625B">JOSHUA 1:2 · KJV</p>
<div style="flex: 1"></div>
<span style="display: inline-flex; align-items: flex-start; gap: 2px; padding-left: 6px"><span style="font-family: {{fRead}}; font-size: 15px; line-height: 18px; color: #24221F">Selah</span><span aria-hidden="true" style="width: 4px; height: 4px; border-radius: 2px; margin-top: 4px; background: #FFD700"></span></span>
</div>'''

SHAREP = sheet('sShareP', 'Share preview', f'''{shead('Share')}
<p style="margin: 6px 24px 0; font-family: {{{{fUi}}}}; {fz(13, 19)} color: {{{{t.muted}}}}">This is what people will receive.</p>
<div style="margin-top: 32px; display: flex; justify-content: center">{CARD}</div>
<p style="margin: 28px 32px 0; text-align: center; font-family: {{{{fUi}}}}; {fz(12, 18)} color: {{{{t.muted}}}}">Shared as a square image of the key verse.</p>
<div style="padding: 32px 24px 0">
<button onClick="{{{{shareNow}}}}" style="{BTN} width: 100%; display: flex; align-items: center; justify-content: center; gap: 10px">{icon('share', 20)}Share</button>
</div>''')

def app_tile(label, ic):
    return (f'<button onClick="{{{{closeSheet}}}}" style="{BR} display: flex; flex-direction: column; align-items: center; gap: 8px"><span style="width: 56px; height: 56px; border-radius: 28px; background: {{{{t.sysTile}}}}; display: flex; align-items: center; justify-content: center">'
            f'{icon(ic)}</span><span style="{fz(12, 16)}">{label}</span></button>')
def sys_chip(label, ic):
    return f'<button onClick="{{{{closeSheet}}}}" style="{BR} min-height: 48px; padding: 8px 20px 8px 16px; border-radius: 24px; background: {{{{t.sysTile}}}}; display: flex; align-items: center; gap: 8px; {fz(14, 20)} font-weight: 500">{icon(ic, 20)}{label}</button>'
SHARES = sheet('sShareS', 'Android share sheet', f'''<div style="font-family: {{{{fSys}}}}; color: {{{{t.sysInk}}}}">
<div style="display: flex; align-items: center; gap: 16px; padding: 0 24px">
<div aria-hidden="true" style="flex: 0 0 auto; width: 88px; height: 88px; border-radius: 12px; overflow: hidden; background: #F3F1EC"><div style="width: 318px; height: 318px; transform: scale(0.2768); transform-origin: 0 0">{CARD}</div></div>
<div style="flex: 1; min-width: 0"><p style="margin: 0; {fz(16, 24)} font-weight: 500">Joshua 1:2, from Selah</p><p style="margin: 2px 0 0; {fz(14, 20)} color: {{{{t.sysInk2}}}}">PNG image</p></div>
</div>
<div style="display: flex; flex-wrap: wrap; gap: 8px; padding: 20px 24px 0">{sys_chip('Copy', 'content_copy')}{sys_chip('Save image', 'download')}</div>
<div style="margin: 20px 24px 0; height: 1px; background: {{{{t.sysSep}}}}"></div>
<div style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); padding: 20px 12px 0">{app_tile('Messages', 'chat')}{app_tile('Mail', 'mail')}{app_tile('Notes', 'description')}{app_tile('More', 'more_horiz')}</div>
</div>''', '{{t.sysBg}}', handle('{{t.sysInk2}}'))

PRE = sheet('sPre', 'Daily reminder', f'''<div style="display: flex; flex-direction: column; align-items: center; text-align: center; padding: 20px 32px 0">
<span style="color: {{{{t.acc}}}}">{icon('notifications', 32)}</span>
<h2 style="margin: 24px 0 0; font-family: {{{{fRead}}}}; {fz(30, 36)} font-weight: 300; color: {{{{t.ink}}}}">A quiet reminder each day</h2>
<p style="margin: 16px 0 0; max-width: 320px; font-family: {{{{fRead}}}}; {fz(18, 28)} color: {{{{t.ink}}}}">Selah will remind you once a day, at {{{{timeLabel}}}}, to read the devotional. You can change the time or turn it off in Settings.</p>
<p style="margin: 18px 0 0; max-width: 300px; font-family: {{{{fUi}}}}; {fz(12, 18)} color: {{{{t.muted}}}}">Next, your phone will ask to allow notifications.</p>
<button onClick="{{{{preContinue}}}}" style="{BTN} margin-top: 40px; width: 100%">Continue</button>
<button onClick="{{{{closeSheet}}}}" style="{TBTN} margin-top: 6px; width: 100%">Not now</button>
</div>''')

def tbox(k, label):
    return (f'<button aria-label="{label}" aria-pressed="{{{{tp.{k}Aria}}}}" onClick="{{{{tp.{k}Mode}}}}" style="{BR} width: 96px; height: 80px; border-radius: 12px; display: flex; align-items: center; justify-content: center; background: {{{{tp.{k}Bg}}}}; color: {{{{tp.{k}Ink}}}}; font-family: {{{{fRead}}}}; font-size: 54px; line-height: 64px; padding-top: 8px; font-weight: 300; font-variant-numeric: lining-nums tabular-nums; transition: background 220ms ease-out">{{{{tp.{k}Text}}}}</button>')
def ap(k, name, extra):
    return f'<button role="radio" aria-checked="{{{{tp.{k}Aria}}}}" onClick="{{{{tp.{k}Pick}}}}" style="{BR} width: 100%; height: 50%; box-sizing: border-box; {extra} text-align: center; font-family: {{{{fUi}}}}; font-size: 15px; font-weight: 500; background: {{{{tp.{k}Bg}}}}; color: {{{{tp.{k}Ink}}}}; transition: background 220ms ease-out">{name}</button>'
TIME = f'''<sc-if value="{{{{sTime}}}}" hint-placeholder-val="{{{{ false }}}}">
<div style="position: absolute; inset: 0; z-index: 50; display: flex; align-items: center; justify-content: center">{SCRIM}
<div role="dialog" aria-label="Select time" class="aqf" style="position: relative; width: 328px; box-sizing: border-box; border-radius: 28px; background: {{{{t.sheet}}}}; padding: 24px 24px 20px">
<p style="margin: 0; font-family: {{{{fUi}}}}; {fz(12, 16)} font-weight: 500; color: {{{{t.muted}}}}">Select time</p>
<div style="margin-top: 20px; display: flex; align-items: center; justify-content: space-between">
<div style="display: flex; align-items: center">{tbox('h', 'Hour')}<span aria-hidden="true" style="width: 22px; text-align: center; font-family: {{{{fRead}}}}; font-size: 48px; line-height: 56px; font-weight: 300; color: {{{{t.ink}}}}">:</span>{tbox('m', 'Minute')}</div>
<div role="radiogroup" aria-label="AM or PM" style="width: 54px; height: 98px; box-sizing: border-box; border: 1px solid {{{{t.outline}}}}; border-radius: 12px; overflow: hidden">{ap('am', 'AM', '')}{ap('pm', 'PM', 'border-top: 1px solid {{t.outline}};')}</div>
</div>
<div role="group" aria-label="Clock" style="position: relative; width: 256px; height: 256px; margin: 28px auto 0; border-radius: 50%; background: {{{{t.bg}}}}">
<div aria-hidden="true" style="position: absolute; left: 127px; top: 28px; width: 2px; height: 100px; background: {{{{t.acc}}}}; transform-origin: 1px 100px; transform: {{{{tp.hand}}}}"></div>
<div aria-hidden="true" style="position: absolute; left: 124px; top: 124px; width: 8px; height: 8px; border-radius: 4px; background: {{{{t.acc}}}}"></div>
<sc-for list="{{{{tp.nums}}}}" as="n" hint-placeholder-count="12"><button aria-label="{{{{n.aria}}}}" aria-pressed="{{{{n.on}}}}" onClick="{{{{n.pick}}}}" style="{BR} position: absolute; left: {{{{n.x}}}}px; top: {{{{n.y}}}}px; width: 48px; height: 48px; border-radius: 24px; text-align: center; font-family: {{{{fRead}}}}; font-size: 19px; font-variant-numeric: lining-nums; background: {{{{n.bg}}}}; color: {{{{n.color}}}}">{{{{n.label}}}}</button></sc-for>
</div>
<div style="margin-top: 20px; display: flex; justify-content: flex-end; gap: 4px"><button onClick="{{{{closeSheet}}}}" style="{TBTN}">Cancel</button><button onClick="{{{{timeOk}}}}" style="{TBTN}">OK</button></div>
</div>
</div>
</sc-if>'''

ALERT = f'''<sc-if value="{{{{sAlert}}}}" hint-placeholder-val="{{{{ false }}}}">
<div class="aqf" style="position: absolute; inset: 0; z-index: 60; background: {{{{t.scrim}}}}; display: flex; align-items: center; justify-content: center; font-family: {{{{fSys}}}}">
<div role="alertdialog" aria-label="Allow notifications" style="width: 320px; border-radius: 28px; background: {{{{t.sysBg}}}}; padding: 24px; box-sizing: border-box; display: flex; flex-direction: column; align-items: center; text-align: center; color: {{{{t.sysInk}}}}">
{icon('notifications', 28, 'color: {{t.sysInk2}}')}
<p style="margin: 16px 0 0; {fz(20, 27)} font-weight: 400">Allow <b style="font-weight: 500">Selah</b> to send you notifications?</p>
<button onClick="{{{{allow}}}}" style="{BR} margin-top: 24px; width: 100%; min-height: 56px; border-radius: 20px 20px 6px 6px; background: {{{{t.sysTile}}}}; {fz(16, 24)} font-weight: 500; text-align: center">Allow</button>
<button onClick="{{{{deny}}}}" style="{BR} margin-top: 3px; width: 100%; min-height: 56px; border-radius: 6px 6px 20px 20px; background: {{{{t.sysTile}}}}; {fz(16, 24)} font-weight: 500; text-align: center">Don't allow</button>
</div>
</div>
</sc-if>'''

SNACK = f'''<sc-if value="{{{{snackOn}}}}" hint-placeholder-val="{{{{ false }}}}">
<div role="status" class="aqf" style="position: absolute; left: 16px; right: 16px; bottom: {{{{u.snackY}}}}px; z-index: 25; min-height: 56px; border-radius: 12px; background: {{{{t.snackBg}}}}; box-shadow: 0 6px 18px rgba(0,0,0,0.18); display: flex; flex-wrap: wrap; align-items: center; justify-content: flex-end; padding: 8px 4px 8px 16px; box-sizing: border-box">
<span style="flex: 1 1 200px; padding: 6px 0; font-family: {{{{fUi}}}}; {fz(13, 19)} color: {{{{t.snackInk}}}}">To get the reminder, allow notifications for Selah in your phone's Settings.</span>
<button onClick="{{{{snackDone}}}}" style="{BR} min-height: 48px; padding: 8px 14px; font-family: {{{{fUi}}}}; {fz(14, 20)} font-weight: 500; color: {{{{t.snackAct}}}}">Open Settings</button>
</div>
</sc-if>'''

EDGE = '''<sc-if value="{{canBack}}" hint-placeholder-val="{{ false }}">
<div data-edge="left" aria-hidden="true" onPointerDown="{{eDownL}}" onPointerMove="{{eMove}}" onPointerUp="{{eUp}}" onPointerCancel="{{eCancel}}" style="position: absolute; left: 0; top: 112px; bottom: 90px; width: 20px; z-index: 70; touch-action: none"></div>
<div data-edge="right" aria-hidden="true" onPointerDown="{{eDownR}}" onPointerMove="{{eMove}}" onPointerUp="{{eUp}}" onPointerCancel="{{eCancel}}" style="position: absolute; right: 0; top: 112px; bottom: 90px; width: 20px; z-index: 70; touch-action: none"></div>
</sc-if>
<sc-if value="{{peeking}}" hint-placeholder-val="{{ false }}">
<div aria-hidden="true" style="position: absolute; left: {{pkLeft}}; right: {{pkRight}}; top: {{pkY}}px; margin-top: -24px; width: 48px; height: 48px; border-radius: 24px; z-index: 71; pointer-events: none; display: flex; align-items: center; justify-content: center; background: {{t.sysTile}}; color: {{t.sysInk}}; opacity: {{pkOp}}"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.5 5.5L8 12l6.5 6.5"/></svg></div>
</sc-if>'''

STATUS = '''<div aria-hidden="true" style="position: absolute; left: 0; right: 0; top: 0; height: 44px; z-index: 80; pointer-events: none; color: {{t.ink}}">
<span style="position: absolute; left: 28px; top: 13px; font-family: {{fSys}}; font-size: 14px; line-height: 20px; font-weight: 500">9:30</span>
<div style="position: absolute; left: 194px; top: 11px; width: 24px; height: 24px; border-radius: 12px; background: #000000"></div>
<div style="position: absolute; right: 26px; top: 15px; display: flex; gap: 5px; align-items: center">
<svg width="17" height="16" viewBox="0 0 17 16"><path d="M8.5 14.2L0.8 5.2a11.6 11.6 0 0 1 15.4 0z" fill="currentColor"/></svg>
<svg width="15" height="16" viewBox="0 0 15 16"><path d="M14 1.2v12.6H1.4z" fill="currentColor"/></svg>
<svg width="10" height="16" viewBox="0 0 10 16"><path d="M3.2 1.2h3.6v1.4H8.2a1 1 0 0 1 1 1v9.8a1 1 0 0 1-1 1H1.8a1 1 0 0 1-1-1V3.6a1 1 0 0 1 1-1h1.4z" fill="currentColor"/></svg>
</div>
</div>
<div aria-hidden="true" style="position: absolute; left: 50%; bottom: 9px; margin-left: -54px; width: 108px; height: 4px; border-radius: 2px; z-index: 90; pointer-events: none; background: {{t.ink}}"></div>'''

PROPS = ('{"dark":{"editor":"boolean","default":false,"section":"Look"},'
         '"textStep":{"editor":"range","min":1,"max":5,"step":1,"default":3,"section":"Look"},'
         '"spacing":{"editor":"enum","options":["comfortable","airy"],"default":"comfortable","section":"Look"},'
         '"accent":{"editor":"enum","options":["sage","ink"],"default":"sage","section":"Look"},'
         '"fontScale":{"editor":"enum","options":["1","1.3","1.5","2"],"default":"1","section":"Look"},'
         '"screen":{"editor":"enum","options":["welcome","today","past","reader","settings"],"default":"today","section":"Start"},'
         '"state":{"editor":"enum","options":["normal","offline","empty","error"],"default":"normal","section":"Start"},'
         '"sheet":{"editor":null},"date":{"editor":null},"from":{"editor":null},"reminder":{"editor":null},'
         '"scroll":{"editor":null},"bars":{"editor":null},"peek":{"editor":null},"$preview":{"width":412,"height":915}}')

body_html = '\n'.join([TODAY, PAST, READER, SETTINGS, NAV, SNACK, WELCOME, AA, MONTH, SHAREP, SHARES, PRE, TIME, ALERT, EDGE, STATUS])
src = open(f'{HERE}/proto.js').read()
content = src[:src.index('const SIZES')]          # same words, titles and placeholders as iOS
devo = src[src.index('function devo(day)'):src.index('class Component')]
JS = (content + open(f'{HERE}/aproto.js').read().replace('/*DEVO*/', devo)
      .replace('/*PAIRS*/', ', '.join(f'[{a}, {b}]' for a, b in sorted(pairs))))

html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Selah prototype, Quiet Sanctuary, Android</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{FONTS}
<style>
body{{margin:0}}
.aqs{{scrollbar-width:none}}
.aqs::-webkit-scrollbar{{display:none}}
@keyframes aqFade{{from{{opacity:0}}}}
@keyframes aqRise{{from{{opacity:0;transform:translateY(32px)}}}}
.aqf{{animation:aqFade 220ms ease-out}}
.aqr{{animation:aqRise 220ms ease-out}}
@media (prefers-reduced-motion: reduce){{*{{transition:none !important;animation:none !important}}}}
</style>
</helmet>
<div style="position: relative; width: 412px; height: 915px; overflow: hidden; background: {{{{t.bg}}}}; color: {{{{t.ink}}}}; font-family: {{{{fUi}}}}; -webkit-font-smoothing: antialiased; transition: background 220ms ease-out">
{body_html}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{PROPS}'>
{JS}
</script>
</body>
</html>
'''
open(OUT, 'w').write(html)
print(len(html), sorted(pairs))
