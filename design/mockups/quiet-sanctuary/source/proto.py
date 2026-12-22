#!/usr/bin/env python3
# Generates project/Prototype.dc.html for the Quiet Sanctuary canvas.
import os, sys
OUT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin="">\n'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,300;0,6..72,400;0,6..72,500;0,6..72,600;1,6..72,300;1,6..72,400&amp;family=Poppins:wght@400;500;600&amp;display=swap">')

BR = "border: 0; background: transparent; padding: 0; margin: 0; font: inherit; color: inherit; cursor: pointer; text-align: inherit;"
GLASS = ("width: 44px; height: 44px; border-radius: 22px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; "
         "background: {{t.glass}}; border: 0.5px solid {{t.glassBorder}}; box-shadow: {{t.glassShadow}}; backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px); color: {{t.ink}};")
LABEL = "margin: 0; font-family: {{fUi}}; font-size: 11px; line-height: 16px; font-weight: 500; letter-spacing: 0.16em; color: {{t.muted}};"

def svg(d, size=22, sw=1.5, extra=''):
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{extra}<path d="{d}"/></svg>')

I_SHARE = svg("M12 14.5V3.5M8 7.5l4-4 4 4M8.5 10H7a2 2 0 0 0-2 2v7a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-7a2 2 0 0 0-2-2h-1.5")
I_BACK = svg("M15 4.5L7.5 12l7.5 7.5", 22, 1.8)
I_CAL = svg("M3.5 6.5a2 2 0 0 1 2-2h13a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2h-13a2 2 0 0 1-2-2zM3.5 9.5h17M8 2.5v4M16 2.5v4")
I_CLOSE = svg("M6.5 6.5l11 11M17.5 6.5l-11 11", 18, 1.8)
I_TODAY = svg("M12 6.5C10.2 5.2 7.7 4.5 4.5 4.5v13c3.2 0 5.7.7 7.5 2 1.8-1.3 4.3-2 7.5-2v-13c-3.2 0-5.7.7-7.5 2zM12 6.5v13", 24)
I_PAST = svg("M4.5 12a7.5 7.5 0 1 0 2.2-5.3M4.5 4v3.5H8M12 8v4.3l2.8 1.7", 24)
I_SET = svg("M4 7h9M17 7h3M4 17h3M11 17h9", 24, 1.5, '<circle cx="15" cy="7" r="2"/><circle cx="9" cy="17" r="2"/>')
I_BELL = svg("M6 16.5V11a6 6 0 0 1 12 0v5.5l1.5 2h-15zM10 20.5a2 2 0 0 0 4 0", 28, 1.3)
I_OFF = svg("M3 3l18 18M8.5 13.5a5 5 0 0 1 7 0M5 10a10 10 0 0 1 4-2.3M14.5 7.6A10 10 0 0 1 19 10M12 17.5h.01", 16, 1.6)

def bar(left, center_text, center_op, right, hair):
    return f'''<div style="position: absolute; left: 0; right: 0; top: 0; height: 104px; z-index: 10; background: {{{{t.bar}}}}; backdrop-filter: blur(18px); -webkit-backdrop-filter: blur(18px); border-bottom: 1px solid {hair}; transition: border-color 220ms ease-out">
<div style="position: absolute; left: 16px; right: 16px; top: 54px; height: 44px; display: flex; align-items: center; justify-content: space-between">
<div style="display: flex; gap: 8px; align-items: center; min-width: 100px">{left}</div>
<div style="flex: 1; min-width: 0; text-align: center; padding: 0 4px"><span style="display: block; overflow: hidden; white-space: nowrap; text-overflow: ellipsis; font-family: {{{{fRead}}}}; font-size: 17px; font-weight: 400; color: {{{{t.ink}}}}; opacity: {center_op}; transition: opacity 220ms ease-out">{center_text}</span></div>
<div style="display: flex; gap: 8px; align-items: center; min-width: 100px; justify-content: flex-end">{right}</div>
</div>
</div>'''

AA_BTN = f'<button aria-label="Text and appearance" onClick="{{{{openAa}}}}" style="{BR} {GLASS} font-family: {{{{fRead}}}}; font-size: 18px; font-weight: 400">Aa</button>'
SHARE_BTN = f'<button aria-label="Share" onClick="{{{{openShare}}}}" style="{BR} {GLASS}">{I_SHARE}</button>'
CAL_BTN = f'<button aria-label="Choose a date" onClick="{{{{openMonth}}}}" style="{BR} {GLASS}">{I_CAL}</button>'
BACK_BTN = f'<button aria-label="Back" onClick="{{{{back}}}}" style="{BR} {GLASS}">{I_BACK}</button>'
WORDMARK = '<span style="display: inline-flex; align-items: flex-start; gap: 3px; padding-left: 8px"><span style="font-family: {{fRead}}; font-size: 24px; line-height: 28px; font-weight: 400; letter-spacing: 0.01em; color: {{t.ink}}">Selah</span><span aria-hidden="true" style="width: 6px; height: 6px; border-radius: 3px; margin-top: 6px; background: #FFD700"></span></span>'

def para_parts(p):
    return (f'<sc-for list="{{{{blk.parts}}}}" as="pt" hint-placeholder-count="1"><sc-if value="{{{{pt.b}}}}" hint-placeholder-val="{{{{ false }}}}"><b style="font-weight: 600">{{{{pt.t}}}}</b></sc-if>'
            f'<sc-if value="{{{{pt.r}}}}" hint-placeholder-val="{{{{ true }}}}">{{{{pt.t}}}}</sc-if></sc-for>')

def devotional(x):
    body = f"font-family: {{{{fRead}}}}; font-size: {{{{fs.body}}}}px; line-height: {{{{fs.bodyLh}}}}px; color: {{{{t.ink}}}}"
    return f'''<div style="padding: 0 24px">
<h1 style="margin: 0; font-family: {{{{fRead}}}}; font-weight: 300; font-size: {{{{fs.title}}}}px; line-height: {{{{fs.titleLh}}}}px; letter-spacing: -0.012em; color: {{{{t.ink}}}}">{{{{{x}.title}}}}</h1>
<p style="{LABEL} margin-top: 12px">GOD'S EMBASSY | DAILY DEVOTIONAL</p>
<section aria-label="Key verse" style="margin-top: 44px; display: flex; flex-direction: column; align-items: center; text-align: center">
<p style="{LABEL}">KEY VERSE</p>
<p style="margin: 16px 0 0; max-width: 334px; font-family: {{{{fRead}}}}; font-style: italic; font-weight: 400; font-size: {{{{fs.verse}}}}px; line-height: {{{{fs.verseLh}}}}px; color: {{{{t.ink}}}}">{{{{{x}.verse}}}}</p>
<p style="{LABEL} margin-top: 16px">{{{{{x}.refCaps}}}}</p>
</section>
<sc-if value="{{{{{x}.full}}}}" hint-placeholder-val="{{{{ true }}}}">
<div style="margin-top: 48px; padding-top: 40px; border-top: 1px solid {{{{t.hair}}}}">
<sc-for list="{{{{{x}.blocks}}}}" as="blk" hint-placeholder-count="6">
<sc-if value="{{{{blk.isP}}}}" hint-placeholder-val="{{{{ true }}}}"><p style="margin: {{{{blk.mt}}}}px 0 0; {body}">{para_parts('p')}</p></sc-if>
<sc-if value="{{{{blk.isLi}}}}" hint-placeholder-val="{{{{ false }}}}"><div style="margin-top: 16px; display: flex; gap: 12px"><span style="flex: 0 0 auto; min-width: 18px; font-family: {{{{fRead}}}}; font-size: {{{{fs.body}}}}px; line-height: {{{{fs.bodyLh}}}}px; color: {{{{t.muted}}}}">{{{{blk.n}}}}.</span><p style="margin: 0; {body}">{para_parts('li')}</p></div></sc-if>
</sc-for>
</div>
<div data-anchor="readings" style="margin-top: 48px; padding-top: 40px; border-top: 1px solid {{{{t.hair}}}}">
<p style="{LABEL}">READINGS</p>
<p style="margin: 12px 0 0; {body}">{{{{{x}.readLine}}}}</p>
</div>
<section data-anchor="prayer" aria-label="Prayer" style="margin-top: 48px; padding-top: 56px; border-top: 1px solid {{{{t.hair}}}}; display: flex; flex-direction: column; align-items: center; text-align: center">
<p style="{LABEL}">PRAYER</p>
<ol style="margin: 40px 0 0; padding: 0; list-style: none; max-width: 320px; display: flex; flex-direction: column; gap: 44px">
<sc-for list="{{{{{x}.prayer}}}}" as="pp" hint-placeholder-count="5"><li style="display: flex; flex-direction: column; align-items: center; gap: 10px"><span style="font-family: {{{{fUi}}}}; font-size: 11px; line-height: 14px; font-weight: 500; letter-spacing: 0.16em; color: {{{{t.muted}}}}">{{{{pp.n}}}}</span><span style="font-family: {{{{fRead}}}}; font-size: {{{{fs.prayer}}}}px; line-height: {{{{fs.prayerLh}}}}px; color: {{{{t.ink}}}}">{{{{pp.t}}}}</span></li></sc-for>
</ol>
</section>
<div style="margin-top: 64px; padding-top: 56px; border-top: 1px solid {{{{t.hair}}}}; display: flex; flex-direction: column; align-items: center; text-align: center">
<p style="margin: 0; max-width: 320px; font-family: {{{{fRead}}}}; font-style: italic; font-size: {{{{fs.verse}}}}px; line-height: {{{{fs.verseLh}}}}px; color: {{{{t.ink}}}}">{{{{{x}.blessing}}}}</p>
<p style="margin: 32px 0 0; font-family: {{{{fRead}}}}; font-size: 18px; line-height: 24px; color: {{{{t.ink}}}}">Pastor Bod</p>
<p style="{LABEL} margin-top: 6px">GOD'S EMBASSY</p>
</div>
</sc-if>
<sc-if value="{{{{{x}.placeholder}}}}" hint-placeholder-val="{{{{ false }}}}">
<p style="margin: 48px 0 0; padding-top: 24px; border-top: 1px solid {{{{t.hair}}}}; font-family: {{{{fUi}}}}; font-size: 13px; line-height: 20px; color: {{{{t.muted}}}}">Placeholder for the mockup. This date's full devotional, readings and prayer points will come from the church's archive.</p>
</sc-if>
<div style="height: 150px"></div>
</div>'''

def sheet_head(title):
    return (f'<div aria-hidden="true" style="position: absolute; top: 7px; left: 50%; margin-left: -18px; width: 36px; height: 5px; border-radius: 3px; background: {{{{t.outline}}}}; opacity: 0.6"></div>'
            f'<div style="display: flex; align-items: center; justify-content: space-between; padding: 18px 14px 0 24px"><h2 style="margin: 0; font-family: {{{{fRead}}}}; font-size: 22px; line-height: 28px; font-weight: 400; color: {{{{t.ink}}}}">{title}</h2>'
            f'<button aria-label="Close" onClick="{{{{closeSheet}}}}" style="{BR} {GLASS}">{I_CLOSE}</button></div>')

SCRIM = f'<button aria-label="Close" onClick="{{{{closeSheet}}}}" style="{BR} position: absolute; inset: 0; width: 100%; height: 100%; background: {{{{t.scrim}}}}"></button>'

def seg(listname, var, cols):
    return (f'<div role="radiogroup" aria-label="{var}" style="margin: 12px 16px 0; padding: 3px; border-radius: 12px; border: 1px solid {{{{t.hair}}}}; display: grid; grid-template-columns: repeat({cols}, minmax(0, 1fr)); gap: 3px">'
            f'<sc-for list="{{{{{listname}}}}}" as="o" hint-placeholder-count="{cols}"><button role="radio" aria-checked="{{{{o.aria}}}}" onClick="{{{{o.pick}}}}" style="{BR} height: 40px; border-radius: 9px; box-sizing: border-box; border: 1px solid {{{{o.border}}}}; background: {{{{o.bg}}}}; font-family: {{{{fUi}}}}; font-size: 14px; font-weight: {{{{o.weight}}}}; color: {{{{o.color}}}}; text-align: center; transition: background 220ms ease-out">{{{{o.label}}}}</button></sc-for></div>')

ROW = "width: 100%; min-height: 56px; padding: 0 24px; box-sizing: border-box; display: flex; align-items: center; justify-content: space-between; gap: 12px"
ROWLBL = "font-family: {{fRead}}; font-size: 18px; line-height: 24px; color: {{t.ink}}"
ROWVAL = "font-family: {{fUi}}; font-size: 14px; color: {{t.muted}}"
CHEV = svg("M9.5 5.5L16 12l-6.5 6.5", 14, 2)
HAIR_IN = '<div style="margin-left: 24px; height: 1px; background: {{t.hair}}"></div>'
HAIR = '<div style="height: 1px; background: {{t.hair}}"></div>'

def setrow(label, val):
    return f'<button onClick="{{{{openAa}}}}" style="{BR} {ROW}"><span style="{ROWLBL}">{label}</span><span style="display: flex; align-items: center; gap: 8px; {ROWVAL}">{val}<span style="color: {{{{t.muted}}}}">{CHEV}</span></span></button>'

def tabbtn(key, name, icon):
    return (f'<button aria-label="{name}" aria-current="{{{{tab_{key}.cur}}}}" onClick="{{{{go_{key}}}}}" style="{BR} flex: 1; height: 54px; border-radius: 27px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px; background: {{{{tab_{key}.bg}}}}; color: {{{{tab_{key}.color}}}}; transition: background 220ms ease-out">'
            f'{icon}<span style="font-family: {{{{fUi}}}}; font-size: 10px; line-height: 13px; font-weight: {{{{tab_{key}.weight}}}}">{name}</span></button>')

def wheelcol(lst, label, blank=False):
    dis = ' disabled="{{w.blank}}"' if blank else ''
    return (f'<div role="group" aria-label="{label}" style="position: relative; width: 70px; display: flex; flex-direction: column">'
            f'<sc-for list="{{{{{lst}}}}}" as="w" hint-placeholder-count="5"><button aria-label="{{{{w.aria}}}}"{dis} onClick="{{{{w.pick}}}}" style="{BR} height: 38px; font-family: {{{{fSys}}}}; font-size: {{{{w.size}}}}px; font-weight: {{{{w.weight}}}}; color: {{{{w.color}}}}; text-align: center">{{{{w.label}}}}</button></sc-for></div>')

TODAY = f'''<sc-if value="{{{{mToday}}}}" hint-placeholder-val="{{{{ true }}}}">
<div style="position: absolute; inset: 0; visibility: {{{{dToday}}}}">
{bar(WORDMARK, '', '0', AA_BTN + SHARE_BTN, '{{todayHair}}')}
<div ref="{{{{setTodayEl}}}}" onScroll="{{{{onTodayScroll}}}}" style="position: absolute; inset: 0; overflow-y: auto; padding-top: 104px; box-sizing: border-box">
<sc-if value="{{{{isOffline}}}}" hint-placeholder-val="{{{{ false }}}}">
<div role="status" style="margin: 0 24px; padding: 12px 0; border-bottom: 1px solid {{{{t.hair}}}}; display: flex; gap: 10px; align-items: center; color: {{{{t.muted}}}}">{I_OFF}<span style="font-family: {{{{fUi}}}}; font-size: 12px; line-height: 18px">Offline. Everything saved on this phone still opens.</span></div>
</sc-if>
<p style="{LABEL} padding: 12px 24px 0">{{{{todayCaps}}}}</p>
<div role="group" aria-label="This week" style="margin: 14px 12px 0; display: grid; grid-template-columns: repeat(7, minmax(0, 1fr))">
<sc-for list="{{{{week}}}}" as="d" hint-placeholder-count="7"><button aria-label="{{{{d.aria}}}}" aria-current="{{{{d.cur}}}}" disabled="{{{{d.disabled}}}}" onClick="{{{{d.pick}}}}" style="{BR} min-height: 64px; display: flex; flex-direction: column; align-items: center; gap: 4px; padding: 4px 0; opacity: {{{{d.opacity}}}}; cursor: {{{{d.cursor}}}}"><span style="font-family: {{{{fUi}}}}; font-size: 10px; line-height: 14px; font-weight: 500; letter-spacing: 0.12em; color: {{{{t.muted}}}}">{{{{d.letter}}}}</span><span style="font-family: {{{{fRead}}}}; font-size: 19px; line-height: 26px; font-weight: {{{{d.weight}}}}; color: {{{{d.color}}}}">{{{{d.num}}}}</span><span style="width: 5px; height: 5px; border-radius: 3px; background: {{{{d.dot}}}}"></span></button></sc-for>
</div>
<div style="margin: 16px 24px 40px; height: 1px; background: {{{{t.hair}}}}"></div>
<sc-if value="{{{{todayNormal}}}}" hint-placeholder-val="{{{{ true }}}}">
{devotional('td')}
</sc-if>
<sc-if value="{{{{isEmpty}}}}" hint-placeholder-val="{{{{ false }}}}">
<div style="padding: 72px 36px 0; display: flex; flex-direction: column; align-items: center; text-align: center">
<p style="{LABEL}">FRIDAY, DECEMBER 18</p>
<p style="margin: 20px 0 0; font-family: {{{{fRead}}}}; font-size: 28px; line-height: 34px; font-weight: 300; color: {{{{t.ink}}}}">Today's devotional isn't here yet</p>
<p style="margin: 16px 0 0; max-width: 300px; font-family: {{{{fRead}}}}; font-size: 17px; line-height: 27px; color: {{{{t.muted}}}}">It will appear here as soon as it is published. Yesterday's is ready to read.</p>
<button onClick="{{{{openYesterday}}}}" style="{BR} margin-top: 32px; height: 48px; padding: 0 24px; border-radius: 12px; box-sizing: border-box; border: 1px solid {{{{t.acc}}}}; font-family: {{{{fUi}}}}; font-size: 15px; font-weight: 500; color: {{{{t.acc}}}}">Read yesterday's devotional</button>
</div>
</sc-if>
<sc-if value="{{{{isError}}}}" hint-placeholder-val="{{{{ false }}}}">
<div style="padding: 72px 36px 0; display: flex; flex-direction: column; align-items: center; text-align: center">
<p style="margin: 0; font-family: {{{{fRead}}}}; font-size: 28px; line-height: 34px; font-weight: 300; color: {{{{t.ink}}}}">We couldn't get new devotionals</p>
<p style="margin: 16px 0 0; max-width: 300px; font-family: {{{{fRead}}}}; font-size: 17px; line-height: 27px; color: {{{{t.muted}}}}">Check your connection and try again. Everything saved on this phone still opens.</p>
<button onClick="{{{{retry}}}}" style="{BR} margin-top: 32px; height: 50px; padding: 0 32px; border-radius: 12px; background: {{{{t.acc}}}}; color: {{{{t.onAcc}}}}; font-family: {{{{fUi}}}}; font-size: 15px; font-weight: 500">Try again</button>
<button onClick="{{{{goPast}}}}" style="{BR} margin-top: 8px; height: 44px; padding: 0 16px; font-family: {{{{fUi}}}}; font-size: 15px; font-weight: 500; color: {{{{t.acc}}}}">Read past devotionals</button>
</div>
</sc-if>
</div>
</div>
</sc-if>'''

PAST = f'''<sc-if value="{{{{mPast}}}}" hint-placeholder-val="{{{{ false }}}}">
<div style="position: absolute; inset: 0; visibility: {{{{dPast}}}}">
{bar('', 'Past', '{{pastTitleOp}}', CAL_BTN, '{{pastHair}}')}
<div onScroll="{{{{onPastScroll}}}}" style="position: absolute; inset: 0; overflow-y: auto; padding-top: 104px; box-sizing: border-box">
<h1 style="margin: 0; padding: 4px 24px 0; font-family: {{{{fRead}}}}; font-size: 36px; line-height: 42px; font-weight: 300; letter-spacing: -0.01em; color: {{{{t.ink}}}}">Past</h1>
<div style="position: sticky; top: 0; z-index: 2; background: {{{{t.bg}}}}; padding: 28px 24px 10px; border-bottom: 1px solid {{{{t.hair}}}}">
<p style="{LABEL}">DECEMBER 2026</p>
</div>
<div role="list">
<sc-for list="{{{{past}}}}" as="row" hint-placeholder-count="8"><div role="listitem"><button onClick="{{{{row.open}}}}" style="{BR} width: 100%; min-height: 76px; padding: 14px 24px; box-sizing: border-box; display: flex; align-items: baseline; gap: 18px; text-align: left">
<span style="flex: 0 0 44px; display: flex; flex-direction: column"><span style="font-family: {{{{fUi}}}}; font-size: 10px; line-height: 14px; font-weight: 500; letter-spacing: 0.14em; color: {{{{row.dateColor}}}}">{{{{row.wd}}}}</span><span style="font-family: {{{{fRead}}}}; font-size: 22px; line-height: 28px; font-weight: 300; color: {{{{row.dateColor}}}}">{{{{row.day}}}}</span></span>
<span style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 4px; padding-top: 12px"><span style="font-family: {{{{fRead}}}}; font-size: 19px; line-height: 25px; color: {{{{t.ink}}}}">{{{{row.title}}}}</span><span style="font-family: {{{{fUi}}}}; font-size: 12px; line-height: 17px; color: {{{{t.muted}}}}">{{{{row.ref}}}}</span></span>
</button><div style="margin-left: 86px; height: 1px; background: {{{{t.hair}}}}"></div></div></sc-for>
</div>
<p style="margin: 28px 24px 0; text-align: center; font-family: {{{{fUi}}}}; font-size: 12px; line-height: 18px; color: {{{{t.muted}}}}">All 18 devotionals are saved on this phone.</p>
<div style="height: 150px"></div>
</div>
</div>
</sc-if>'''

READER = f'''<sc-if value="{{{{mReader}}}}" hint-placeholder-val="{{{{ false }}}}">
<div style="position: absolute; inset: 0">
{bar(BACK_BTN, '{{rd.title}}', '{{readerTitleOp}}', AA_BTN + SHARE_BTN, '{{readerHair}}')}
<div ref="{{{{setReaderEl}}}}" onScroll="{{{{onReaderScroll}}}}" style="position: absolute; inset: 0; overflow-y: auto; padding-top: 104px; box-sizing: border-box">
<p style="{LABEL} padding: 20px 24px 24px">{{{{rd.dateCaps}}}}</p>
{devotional('rd')}
</div>
</div>
</sc-if>'''

SETTINGS = f'''<sc-if value="{{{{mSettings}}}}" hint-placeholder-val="{{{{ false }}}}">
<div style="position: absolute; inset: 0; visibility: {{{{dSettings}}}}">
{bar('', 'Settings', '{{setTitleOp}}', '', '{{setHair}}')}
<div ref="{{{{setSetEl}}}}" onScroll="{{{{onSetScroll}}}}" style="position: absolute; inset: 0; overflow-y: auto; padding-top: 104px; box-sizing: border-box">
<h1 style="margin: 0; padding: 4px 24px 0; font-family: {{{{fRead}}}}; font-size: 36px; line-height: 42px; font-weight: 300; letter-spacing: -0.01em; color: {{{{t.ink}}}}">Settings</h1>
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
<div style="{ROW}"><span id="rem-label" style="{ROWLBL}">Daily reminder</span>
<button role="switch" aria-checked="{{{{remAria}}}}" aria-labelledby="rem-label" onClick="{{{{toggleReminder}}}}" style="{BR} position: relative; flex: 0 0 auto; width: 51px; height: 31px; border-radius: 16px; background: {{{{swTrack}}}}; transition: background 220ms ease-out"><span style="position: absolute; top: 2px; left: {{{{swLeft}}}}px; width: 27px; height: 27px; border-radius: 14px; background: #FFFFFF; box-shadow: 0 2px 6px rgba(0,0,0,0.22); transition: left 220ms ease-out"></span></button></div>
<sc-if value="{{{{remShowTime}}}}" hint-placeholder-val="{{{{ false }}}}">
{HAIR_IN}
<div style="{ROW}"><span style="{ROWLBL}">Time</span>
<button aria-expanded="{{{{wheelAria}}}}" onClick="{{{{toggleWheel}}}}" style="{BR} height: 36px; padding: 0 14px; border-radius: 10px; border: 1px solid {{{{wheelBorder}}}}; font-family: {{{{fUi}}}}; font-size: 15px; font-weight: 500; color: {{{{wheelTextColor}}}}">{{{{timeLabel}}}}</button></div>
<sc-if value="{{{{wheelOpen}}}}" hint-placeholder-val="{{{{ false }}}}">
<div style="position: relative; height: 190px; margin: 0 24px 8px; display: flex; justify-content: center; gap: 4px">
<div aria-hidden="true" style="position: absolute; left: 0; right: 0; top: 77px; height: 36px; border-radius: 10px; background: {{{{t.surface}}}}"></div>
{wheelcol('hourRows', 'Hour')}{wheelcol('minRows', 'Minute')}{wheelcol('apRows', 'AM or PM', True)}
</div>
</sc-if>
<sc-if value="{{{{remPending}}}}" hint-placeholder-val="{{{{ false }}}}">
<div style="padding: 4px 24px 18px"><button onClick="{{{{askPermission}}}}" style="{BR} width: 100%; height: 48px; border-radius: 12px; background: {{{{t.acc}}}}; color: {{{{t.onAcc}}}}; font-family: {{{{fUi}}}}; font-size: 15px; font-weight: 500; text-align: center">Set reminder for {{{{timeLabel}}}}</button></div>
</sc-if>
</sc-if>
{HAIR}
<sc-if value="{{{{remDenied}}}}" hint-placeholder-val="{{{{ false }}}}">
<p style="margin: 10px 24px 0; font-family: {{{{fUi}}}}; font-size: 12px; line-height: 18px; color: {{{{t.muted}}}}">Notifications are off for Selah, so the reminder can't sound. To allow them, open your iPhone's Settings, then Notifications, then Selah.</p>
</sc-if>
<sc-if value="{{{{remNote}}}}" hint-placeholder-val="{{{{ true }}}}">
<p style="margin: 10px 24px 0; font-family: {{{{fUi}}}}; font-size: 12px; line-height: 18px; color: {{{{t.muted}}}}">One quiet reminder a day, set on this phone. It works without a connection.</p>
</sc-if>
<p style="{LABEL} padding: 40px 24px 10px">ABOUT</p>
{HAIR}
<div style="{ROW}"><span style="{ROWLBL}">Church</span><span style="{ROWVAL}">God's Embassy</span></div>
{HAIR_IN}
<div style="{ROW}"><span style="{ROWLBL}">Version</span><span style="{ROWVAL}">0.1 (beta)</span></div>
{HAIR}
<p style="margin: 10px 24px 0; font-family: {{{{fUi}}}}; font-size: 12px; line-height: 18px; color: {{{{t.muted}}}}">After the first sync, every devotional is saved on this phone, so you can read without a connection.</p>
<div style="margin-top: 48px; display: flex; flex-direction: column; align-items: center">
<span style="display: inline-flex; align-items: flex-start; gap: 3px"><span style="font-family: {{{{fRead}}}}; font-size: 20px; line-height: 24px; color: {{{{t.muted}}}}">Selah</span><span aria-hidden="true" style="width: 5px; height: 5px; border-radius: 3px; margin-top: 5px; background: #FFD700"></span></span>
<p style="margin: 4px 0 0; font-family: {{{{fUi}}}}; font-size: 11px; color: {{{{t.muted}}}}">A daily devotional from God's Embassy</p>
</div>
<div style="height: 150px"></div>
</div>
</div>
</sc-if>'''

TABS = f'''<sc-if value="{{{{showTabs}}}}" hint-placeholder-val="{{{{ true }}}}">
<div aria-hidden="true" style="position: absolute; left: 0; right: 0; bottom: 0; height: 110px; z-index: 15; pointer-events: none; background: linear-gradient(to bottom, {{{{t.fade}}}}, {{{{t.bg}}}} 78%); opacity: {{{{fadeOp}}}}; transition: opacity 220ms ease-out"></div>
<sc-if value="{{{{tabsFull}}}}" hint-placeholder-val="{{{{ true }}}}">
<nav aria-label="Tabs" style="position: absolute; left: 24px; right: 24px; bottom: 24px; height: 62px; z-index: 20; border-radius: 31px; padding: 4px; box-sizing: border-box; display: flex; gap: 2px; background: {{{{t.glass}}}}; border: 0.5px solid {{{{t.glassBorder}}}}; box-shadow: {{{{t.tabShadow}}}}; backdrop-filter: blur(20px) saturate(1.3); -webkit-backdrop-filter: blur(20px) saturate(1.3)">
{tabbtn('today', 'Today', I_TODAY)}{tabbtn('past', 'Past', I_PAST)}{tabbtn('settings', 'Settings', I_SET)}
</nav>
</sc-if>
<sc-if value="{{{{tabsMin}}}}" hint-placeholder-val="{{{{ false }}}}">
<button aria-label="Show tabs" onClick="{{{{expandTabs}}}}" style="{BR} position: absolute; left: 24px; bottom: 28px; z-index: 20; width: 54px; height: 54px; border-radius: 27px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; background: {{{{t.glass}}}}; border: 0.5px solid {{{{t.glassBorder}}}}; box-shadow: {{{{t.tabShadow}}}}; backdrop-filter: blur(20px) saturate(1.3); -webkit-backdrop-filter: blur(20px) saturate(1.3); color: {{{{t.acc}}}}">
<sc-if value="{{{{minIsToday}}}}" hint-placeholder-val="{{{{ true }}}}">{I_TODAY}</sc-if><sc-if value="{{{{minIsPast}}}}" hint-placeholder-val="{{{{ false }}}}">{I_PAST}</sc-if>
</button>
</sc-if>
</sc-if>'''

WELCOME = f'''<sc-if value="{{{{isWelcome}}}}" hint-placeholder-val="{{{{ false }}}}">
<div style="position: absolute; inset: 0; z-index: 40; background: {{{{t.bg}}}}; display: flex; flex-direction: column; align-items: center; padding: 0 32px 48px; box-sizing: border-box; text-align: center">
<div style="flex: 1"></div>
<span style="display: inline-flex; align-items: flex-start; gap: 6px; padding-left: 12px"><span style="font-family: {{{{fRead}}}}; font-size: 68px; line-height: 76px; font-weight: 300; letter-spacing: -0.01em; color: {{{{t.ink}}}}">Selah</span><span aria-hidden="true" style="width: 10px; height: 10px; border-radius: 5px; margin-top: 16px; background: #FFD700"></span></span>
<p style="{LABEL} margin-top: 14px">GOD'S EMBASSY</p>
<div aria-hidden="true" style="margin-top: 40px; width: 32px; height: 1px; background: {{{{t.outline}}}}"></div>
<p style="margin: 40px 0 0; max-width: 300px; font-family: {{{{fRead}}}}; font-style: italic; font-size: 21px; line-height: 32px; color: {{{{t.ink}}}}">A few quiet minutes with God's word, every morning.</p>
<div style="flex: 1.4"></div>
<p role="status" style="margin: 0 0 16px; font-family: {{{{fUi}}}}; font-size: 12px; color: {{{{t.muted}}}}">Today's devotional is ready</p>
<button onClick="{{{{begin}}}}" style="{BR} width: 100%; height: 52px; border-radius: 12px; background: {{{{t.acc}}}}; color: {{{{t.onAcc}}}}; font-family: {{{{fUi}}}}; font-size: 16px; font-weight: 500; text-align: center">Begin</button>
</div>
</sc-if>'''

AA = f'''<sc-if value="{{{{sAa}}}}" hint-placeholder-val="{{{{ false }}}}">
<div style="position: absolute; inset: 0; z-index: 50">{SCRIM}
<div role="dialog" aria-label="Text and appearance" style="position: absolute; left: 8px; right: 8px; bottom: 8px; border-radius: 40px; background: {{{{t.sheet}}}}; box-shadow: 0 -10px 40px rgba(0,0,0,0.16); padding-bottom: 30px">
{sheet_head('Text and appearance')}
<p style="{LABEL} padding: 22px 24px 0">TEXT SIZE</p>
<div style="margin: 8px 16px 0; display: flex; align-items: center; gap: 2px">
<span aria-hidden="true" style="width: 30px; text-align: center; font-family: {{{{fRead}}}}; font-size: 15px; color: {{{{t.muted}}}}">A</span>
<div role="radiogroup" aria-label="Text size" style="position: relative; flex: 1; display: flex; justify-content: space-between">
<div aria-hidden="true" style="position: absolute; left: 22px; right: 22px; top: 22px; height: 1px; background: {{{{t.outline}}}}"></div>
<sc-for list="{{{{steps}}}}" as="st" hint-placeholder-count="5"><button role="radio" aria-checked="{{{{st.aria}}}}" aria-label="{{{{st.name}}}}" onClick="{{{{st.pick}}}}" style="{BR} position: relative; width: 44px; height: 44px; display: flex; align-items: center; justify-content: center"><span style="width: {{{{st.dot}}}}px; height: {{{{st.dot}}}}px; border-radius: 50%; box-sizing: border-box; background: {{{{st.bg}}}}; border: {{{{st.border}}}}; transition: all 220ms ease-out"></span></button></sc-for>
</div>
<span aria-hidden="true" style="width: 30px; text-align: center; font-family: {{{{fRead}}}}; font-size: 27px; color: {{{{t.ink}}}}">A</span>
</div>
<p style="margin: 12px 24px 0; font-family: {{{{fRead}}}}; font-size: {{{{fs.body}}}}px; line-height: {{{{fs.bodyLh}}}}px; color: {{{{t.ink}}}}">Now after the death of Moses the servant of the LORD it came to pass…</p>
<p style="{LABEL} padding: 24px 24px 0">LINE SPACING</p>
{seg('spacingOpts', 'Line spacing', 2)}
<p style="{LABEL} padding: 24px 24px 0">APPEARANCE</p>
{seg('appear', 'Appearance', 3)}
</div>
</div>
</sc-if>'''

MONTH = f'''<sc-if value="{{{{sMonth}}}}" hint-placeholder-val="{{{{ false }}}}">
<div style="position: absolute; inset: 0; z-index: 50">{SCRIM}
<div role="dialog" aria-label="Choose a date" style="position: absolute; left: 8px; right: 8px; bottom: 8px; border-radius: 40px; background: {{{{t.sheet}}}}; box-shadow: 0 -10px 40px rgba(0,0,0,0.16); padding-bottom: 28px">
{sheet_head('December 2026')}
<div style="margin: 18px 16px 0; display: grid; grid-template-columns: repeat(7, minmax(0, 1fr))">
<sc-for list="{{{{dow}}}}" as="w" hint-placeholder-count="7"><span style="text-align: center; font-family: {{{{fUi}}}}; font-size: 10px; font-weight: 500; letter-spacing: 0.12em; color: {{{{t.muted}}}}; padding-bottom: 8px">{{{{w}}}}</span></sc-for>
<sc-for list="{{{{month}}}}" as="c" hint-placeholder-count="35"><div style="height: 48px; display: flex; align-items: center; justify-content: center"><sc-if value="{{{{c.show}}}}" hint-placeholder-val="{{{{ true }}}}"><button aria-label="{{{{c.aria}}}}" aria-current="{{{{c.cur}}}}" disabled="{{{{c.disabled}}}}" onClick="{{{{c.pick}}}}" style="{BR} width: 44px; height: 44px; border-radius: 22px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; font-family: {{{{fRead}}}}; font-size: 18px; font-weight: {{{{c.weight}}}}; color: {{{{c.color}}}}; border: 1px solid {{{{c.ring}}}}; opacity: {{{{c.opacity}}}}; cursor: {{{{c.cursor}}}}">{{{{c.label}}}}</button></sc-if></div></sc-for>
</div>
<p style="margin: 12px 24px 0; font-family: {{{{fUi}}}}; font-size: 12px; line-height: 18px; color: {{{{t.muted}}}}">Every date up to today has a devotional, saved for offline reading.</p>
</div>
</div>
</sc-if>'''

SHAREP = f'''<sc-if value="{{{{sShareP}}}}" hint-placeholder-val="{{{{ false }}}}">
<div style="position: absolute; inset: 0; z-index: 50">{SCRIM}
<div role="dialog" aria-label="Share preview" style="position: absolute; left: 0; right: 0; top: 62px; bottom: 0; border-radius: 40px 40px 0 0; background: {{{{t.sheet}}}}; box-shadow: 0 -10px 40px rgba(0,0,0,0.16); display: flex; flex-direction: column">
{sheet_head('Share')}
<p style="margin: 6px 24px 0; font-family: {{{{fUi}}}}; font-size: 13px; line-height: 19px; color: {{{{t.muted}}}}">This is what people will receive.</p>
<div style="flex: 1"></div>
<div style="width: 318px; height: 318px; margin: 0 auto; background: #F3F1EC; border: 1px solid {{{{t.cardEdge}}}}; box-sizing: border-box; padding: 34px 32px 26px; display: flex; flex-direction: column; align-items: center; text-align: center; box-shadow: 0 14px 34px rgba(0,0,0,0.14)">
<p style="margin: 0; font-family: {{{{fUi}}}}; font-size: 9px; line-height: 12px; font-weight: 500; letter-spacing: 0.18em; color: #66625B">18 DECEMBER 2026</p>
<div style="flex: 1"></div>
<p style="margin: 0; font-family: {{{{fRead}}}}; font-style: italic; font-size: 17px; line-height: 26px; color: #24221F">“Moses my servant is dead; now therefore arise, go over this Jordan, thou, and all this people, unto the land which I do give to them, even to the children of Israel.”</p>
<p style="margin: 16px 0 0; font-family: {{{{fUi}}}}; font-size: 9px; line-height: 12px; font-weight: 500; letter-spacing: 0.18em; color: #66625B">JOSHUA 1:2 · KJV</p>
<div style="flex: 1"></div>
<span style="display: inline-flex; align-items: flex-start; gap: 2px; padding-left: 6px"><span style="font-family: {{{{fRead}}}}; font-size: 15px; line-height: 18px; color: #24221F">Selah</span><span aria-hidden="true" style="width: 4px; height: 4px; border-radius: 2px; margin-top: 4px; background: #FFD700"></span></span>
</div>
<p style="margin: 22px 32px 0; text-align: center; font-family: {{{{fUi}}}}; font-size: 12px; line-height: 18px; color: {{{{t.muted}}}}">Shared as a square image of the key verse.</p>
<div style="flex: 1"></div>
<div style="padding: 0 24px 44px">
<button onClick="{{{{shareNow}}}}" style="{BR} width: 100%; height: 52px; border-radius: 12px; background: {{{{t.acc}}}}; color: {{{{t.onAcc}}}}; display: flex; align-items: center; justify-content: center; gap: 10px; font-family: {{{{fUi}}}}; font-size: 16px; font-weight: 500">{I_SHARE}Share</button>
</div>
</div>
</div>
</sc-if>'''

def app_tile(label, d, sw=1.7):
    return (f'<button onClick="{{{{closeSheet}}}}" style="{BR} display: flex; flex-direction: column; align-items: center; gap: 6px; width: 72px"><span style="width: 60px; height: 60px; border-radius: 16px; background: {{{{t.sysTile}}}}; display: flex; align-items: center; justify-content: center; color: {{{{t.sysInk}}}}">'
            f'{svg(d, 26, sw)}</span><span style="font-size: 11px; color: {{{{t.sysInk}}}}">{label}</span></button>')

SHARES = f'''<sc-if value="{{{{sShareS}}}}" hint-placeholder-val="{{{{ false }}}}">
<div style="position: absolute; inset: 0; z-index: 50">{SCRIM}
<div role="dialog" aria-label="Share sheet" style="position: absolute; left: 8px; right: 8px; bottom: 8px; border-radius: 40px; background: {{{{t.sysBg}}}}; box-shadow: 0 -10px 40px rgba(0,0,0,0.2); padding: 18px 0 30px; font-family: {{{{fSys}}}}; color: {{{{t.sysInk}}}}">
<div aria-hidden="true" style="position: absolute; top: 7px; left: 50%; margin-left: -18px; width: 36px; height: 5px; border-radius: 3px; background: {{{{t.sysInk2}}}}; opacity: 0.45"></div>
<div style="display: flex; align-items: center; gap: 12px; padding: 8px 14px 14px 20px">
<div style="width: 52px; height: 52px; border-radius: 10px; background: #F3F1EC; border: 1px solid #D8D4CB; box-sizing: border-box; display: flex; align-items: center; justify-content: center; font-family: {{{{fRead}}}}; font-style: italic; font-size: 13px; color: #24221F">Selah</div>
<div style="flex: 1; min-width: 0"><p style="margin: 0; font-size: 15px; font-weight: 600">Joshua 1:2, from Selah</p><p style="margin: 2px 0 0; font-size: 13px; color: {{{{t.sysInk2}}}}">PNG image</p></div>
<button aria-label="Close" onClick="{{{{closeSheet}}}}" style="{BR} width: 36px; height: 36px; border-radius: 18px; background: {{{{t.sysFill}}}}; display: flex; align-items: center; justify-content: center; color: {{{{t.sysInk2}}}}">{svg("M6 6l12 12M18 6L6 18", 18, 2.2)}</button>
</div>
<div style="height: 1px; background: {{{{t.sysSep}}}}"></div>
<div style="display: flex; justify-content: space-around; padding: 18px 12px 16px">
{app_tile('Messages', 'M4 11.5c0-4 3.6-7 8-7s8 3 8 7-3.6 7-8 7c-1 0-2-.1-2.9-.4L5 19.5l1.2-3.4C4.8 14.8 4 13.2 4 11.5z')}{app_tile('Mail', 'M3.5 6.5h17v11h-17zM3.5 7l8.5 6.5L20.5 7')}{app_tile('Notes', 'M6 3.5h12v17H6zM9 8h6M9 12h6M9 16h4')}{app_tile('More', 'M6 12h.01M12 12h.01M18 12h.01', 2.6)}
</div>
<div style="margin: 0 16px; border-radius: 14px; background: {{{{t.sysCard}}}}; overflow: hidden">
<button onClick="{{{{closeSheet}}}}" style="{BR} width: 100%; height: 48px; padding: 0 16px; display: flex; align-items: center; justify-content: space-between; font-size: 16px; color: {{{{t.sysInk}}}}"><span>Copy</span>{svg("M8 8h12v12H8zM16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2", 20, 1.7)}</button>
<div style="margin-left: 16px; height: 1px; background: {{{{t.sysSep}}}}"></div>
<button onClick="{{{{closeSheet}}}}" style="{BR} width: 100%; height: 48px; padding: 0 16px; display: flex; align-items: center; justify-content: space-between; font-size: 16px; color: {{{{t.sysInk}}}}"><span>Save Image</span>{svg("M12 4v11M7.5 10.5L12 15l4.5-4.5M5 19.5h14", 20, 1.7)}</button>
</div>
</div>
</div>
</sc-if>'''

PRE = f'''<sc-if value="{{{{sPre}}}}" hint-placeholder-val="{{{{ false }}}}">
<div style="position: absolute; inset: 0; z-index: 50"><button aria-label="Close" onClick="{{{{notNow}}}}" style="{BR} position: absolute; inset: 0; width: 100%; height: 100%; background: {{{{t.scrim}}}}"></button>
<div role="dialog" aria-label="Daily reminder" style="position: absolute; left: 0; right: 0; top: 62px; bottom: 0; border-radius: 40px 40px 0 0; background: {{{{t.sheet}}}}; display: flex; flex-direction: column; align-items: center; text-align: center; padding: 0 32px 44px; box-sizing: border-box">
<div aria-hidden="true" style="position: absolute; top: 7px; left: 50%; margin-left: -18px; width: 36px; height: 5px; border-radius: 3px; background: {{{{t.outline}}}}; opacity: 0.6"></div>
<div style="flex: 1"></div>
<span style="color: {{{{t.acc}}}}">{I_BELL}</span>
<h2 style="margin: 28px 0 0; font-family: {{{{fRead}}}}; font-size: 30px; line-height: 36px; font-weight: 300; color: {{{{t.ink}}}}">A quiet reminder each day</h2>
<p style="margin: 16px 0 0; max-width: 310px; font-family: {{{{fRead}}}}; font-size: 18px; line-height: 28px; color: {{{{t.ink}}}}">Selah will remind you once a day, at {{{{timeLabel}}}}, to read the devotional. You can change the time or turn it off in Settings.</p>
<p style="margin: 18px 0 0; max-width: 300px; font-family: {{{{fUi}}}}; font-size: 12px; line-height: 18px; color: {{{{t.muted}}}}">Next, your iPhone will ask to allow notifications.</p>
<div style="flex: 1.3"></div>
<button onClick="{{{{preContinue}}}}" style="{BR} width: 100%; height: 52px; border-radius: 12px; background: {{{{t.acc}}}}; color: {{{{t.onAcc}}}}; font-family: {{{{fUi}}}}; font-size: 16px; font-weight: 500; text-align: center">Continue</button>
<button onClick="{{{{notNow}}}}" style="{BR} margin-top: 6px; width: 100%; height: 48px; font-family: {{{{fUi}}}}; font-size: 15px; font-weight: 500; color: {{{{t.acc}}}}; text-align: center">Not now</button>
</div>
</div>
</sc-if>'''

ALERT = f'''<sc-if value="{{{{sAlert}}}}" hint-placeholder-val="{{{{ false }}}}">
<div style="position: absolute; inset: 0; z-index: 60; background: rgba(0,0,0,0.28); display: flex; align-items: center; justify-content: center; font-family: {{{{fSys}}}}">
<div role="alertdialog" aria-label="Allow notifications" style="width: 300px; border-radius: 34px; background: {{{{t.alertBg}}}}; backdrop-filter: blur(30px); -webkit-backdrop-filter: blur(30px); box-shadow: 0 20px 50px rgba(0,0,0,0.25); padding: 22px 16px 16px; box-sizing: border-box; text-align: center; color: {{{{t.sysInk}}}}">
<p style="margin: 0 8px; font-size: 17px; line-height: 22px; font-weight: 600">“Selah” Would Like to Send You Notifications</p>
<p style="margin: 8px 8px 0; font-size: 14px; line-height: 19px">Notifications may include alerts, sounds and icon badges. These can be configured in Settings.</p>
<div style="margin-top: 18px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px">
<button onClick="{{{{deny}}}}" style="{BR} height: 48px; border-radius: 24px; background: {{{{t.sysFill}}}}; font-size: 17px; font-weight: 500; color: {{{{t.sysInk}}}}; text-align: center">Don't Allow</button>
<button onClick="{{{{allow}}}}" style="{BR} height: 48px; border-radius: 24px; background: {{{{t.sysFill}}}}; font-size: 17px; font-weight: 600; color: {{{{t.sysBlue}}}}; text-align: center">Allow</button>
</div>
</div>
</div>
</sc-if>'''

STATUS = '''<div aria-hidden="true" style="position: absolute; left: 0; right: 0; top: 0; height: 54px; z-index: 80; pointer-events: none; color: {{statusInk}}">
<span style="position: absolute; left: 50px; top: 17px; font-family: {{fSys}}; font-size: 17px; font-weight: 600; letter-spacing: -0.01em">9:41</span>
<div style="position: absolute; left: 138px; top: 11px; width: 126px; height: 37px; border-radius: 19px; background: #000000"></div>
<div style="position: absolute; right: 32px; top: 21px; display: flex; gap: 6px; align-items: center">
<svg width="18" height="12" viewBox="0 0 18 12" aria-hidden="true"><rect x="0" y="8" width="3" height="4" rx="1" fill="currentColor"/><rect x="5" y="5.5" width="3" height="6.5" rx="1" fill="currentColor"/><rect x="10" y="3" width="3" height="9" rx="1" fill="currentColor"/><rect x="15" y="0" width="3" height="12" rx="1" fill="currentColor"/></svg>
<svg width="17" height="12" viewBox="0 0 17 12" aria-hidden="true"><path d="M8.5 11.5l2.4-2.6a3.4 3.4 0 0 0-4.8 0z" fill="currentColor"/><path d="M3.9 6.6a6.5 6.5 0 0 1 9.2 0M1.3 3.9a10.3 10.3 0 0 1 14.4 0" stroke="currentColor" stroke-width="1.6" fill="none" stroke-linecap="round"/></svg>
<svg width="27" height="13" viewBox="0 0 27 13" aria-hidden="true"><rect x="0.5" y="0.5" width="23" height="12" rx="3.8" fill="none" stroke="currentColor" opacity="0.4"/><rect x="2" y="2" width="20" height="9" rx="2.5" fill="currentColor"/><path d="M25 4.5v4a2 2 0 0 0 0-4z" fill="currentColor" opacity="0.45"/></svg>
</div>
</div>
<div aria-hidden="true" style="position: absolute; left: 50%; bottom: 8px; margin-left: -70px; width: 140px; height: 5px; border-radius: 3px; z-index: 90; background: {{homeBar}}"></div>'''

PROPS = ('{"dark":{"editor":"boolean","default":false,"section":"Look"},'
         '"textStep":{"editor":"range","min":1,"max":5,"step":1,"default":3,"section":"Look"},'
         '"spacing":{"editor":"enum","options":["comfortable","airy"],"default":"comfortable","section":"Look"},'
         '"accent":{"editor":"enum","options":["sage","ink"],"default":"sage","section":"Look"},'
         '"screen":{"editor":"enum","options":["welcome","today","past","reader","settings"],"default":"today","section":"Start"},'
         '"state":{"editor":"enum","options":["normal","offline","empty","error"],"default":"normal","section":"Start"},'
         '"sheet":{"editor":null},"date":{"editor":null},"from":{"editor":null},"reminder":{"editor":null},"wheel":{"editor":null},'
         '"scroll":{"editor":null},"tabs":{"editor":null},"$preview":{"width":402,"height":874}}')

JS = open(f'{HERE}/proto.js').read()

html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Selah prototype, Quiet Sanctuary, iOS</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{FONTS}
<style>
body{{margin:0}}
*{{scrollbar-width:none}}
*::-webkit-scrollbar{{display:none}}
@media (prefers-reduced-motion: reduce){{*{{transition:none !important}}}}
</style>
</helmet>
<div style="position: relative; width: 402px; height: 874px; overflow: hidden; background: {{{{t.bg}}}}; color: {{{{t.ink}}}}; font-family: {{{{fUi}}}}; -webkit-font-smoothing: antialiased; transition: background 220ms ease-out">
{TODAY}
{PAST}
{READER}
{SETTINGS}
{TABS}
{WELCOME}
{AA}
{MONTH}
{SHAREP}
{SHARES}
{PRE}
{ALERT}
{STATUS}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{PROPS}'>
{JS}
</script>
</body>
</html>
'''
open(OUT, 'w').write(html)
print(len(html))
