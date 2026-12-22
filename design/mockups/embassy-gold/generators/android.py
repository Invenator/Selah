import os
HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.join(HERE, '..', 'project') + '/'
import re
src = open(HERE + '/proto.py').read()
exec(src.split('STATUS = """')[0])   # BTN, LABEL, ICON, devotional()

def ms(name, size=24, fill='0', color=None, extra=''):
    col = (' color: %s;' % color) if color else ''
    return ('<span aria-hidden="true" style="font-family: \'Material Symbols Rounded\'; font-weight: normal; font-style: normal; font-size:%dpx; line-height:1; letter-spacing: normal; text-transform: none; display: inline-block; white-space: nowrap; direction: ltr; font-feature-settings: \'liga\'; -webkit-font-smoothing: antialiased; font-variation-settings: \'FILL\' %s, \'wght\' 400, \'GRAD\' 0, \'opsz\' 24;%s%s">%s</span>' % (size, fill, col, extra, name))

def ibtn(label, handler, inner):
    return '<button aria-label="%s" onClick="{{%s}}" style="%s width: 48px; height: 48px; border-radius: 24px; display: flex; align-items: center; justify-content: center; color: {{t.ink}}">%s</button>' % (label, handler, BTN, inner)

AA = ibtn('Text and appearance', 'openAa', '<span style="font-family: {{fBodySerif}}; font-size:18px; font-weight: 600">Aa</span>')
SHARE = ibtn('Share', 'openShare', ms('share'))
CAL = ibtn('Choose a date', 'openMonth', ms('calendar_month'))
UP = ibtn('Navigate up', 'back', ms('arrow_back'))

def topbar(bg, left, title, op, actions):
    return ('<div style="position: absolute; left: 0; right: 0; top: 0; z-index: 10; padding-top: 44px; background: {{%s}}; transition: background 200ms">'
            '<div style="min-height: 64px; padding: 0 4px; display: flex; align-items: center; gap: 4px">%s'
            '<div style="flex: 1; min-width: 0; padding-left: %s; opacity: {{%s}}; transition: opacity 160ms"><span style="display: block; overflow: hidden; white-space: nowrap; text-overflow: ellipsis; font-family: {{fDisp}}; font-size: 22px; line-height: 28px; font-weight: 600; color: {{t.ink}}">%s</span></div>'
            '<div style="display: flex; align-items: center">%s</div></div></div>') % (bg, left, '4px' if left else '12px', op, title, actions)

DEV_T = devotional('td')
DEV_R = devotional('rd')

TODAY = """
<sc-if value="{{mToday}}" hint-placeholder-val="{{ true }}">
<div style="position: absolute; inset: 0; z-index: 1; display: {{dToday}}">
""" + topbar('todayBar', '', 'Selah', 'one', AA + SHARE) + """
<div ref="{{setTodayEl}}" onScroll="{{onTodayScroll}}" style="position: absolute; inset: 0; overflow-y: auto; padding-top: 108px; box-sizing: border-box">
<sc-if value="{{isOffline}}" hint-placeholder-val="{{ false }}">
<div role="status" style="margin: 4px 16px 8px; padding: 10px 14px; border-radius: 12px; background: {{t.surface}}; display: flex; gap: 10px; align-items: center; color: {{t.ink2}}">""" + ms('wifi_off', 20) + """<span style="font-family: {{fUi}}; font-size: 13px; line-height: 18px">You're offline. Saved devotionals still open.</span></div>
</sc-if>
<div style="padding: 4px 16px 0">
<p style="margin: 0; font-family: {{fDisp}}; font-size: 30px; line-height: 36px; font-weight: 600; letter-spacing: -0.015em; color: {{t.ink}}">Good morning</p>
<div style="display: flex; align-items: center; justify-content: space-between; margin-top: 2px">
<p style="margin: 0; font-family: {{fUi}}; font-size: 15px; line-height: 20px; color: {{t.ink2}}">Friday, December 18</p>
<div style="margin-right: -12px">""" + CAL + """</div>
</div>
</div>
<div role="group" aria-label="This week" style="margin: 4px 8px 0; display: grid; grid-template-columns: repeat(7, minmax(0, 1fr))">
<sc-for list="{{week}}" as="d" hint-placeholder-count="7"><button aria-label="{{d.aria}}" disabled="{{d.disabled}}" onClick="{{d.pick}}" style=\"""" + BTN + """ min-height: 64px; display: flex; flex-direction: column; align-items: center; gap: 6px; padding: 4px 0; opacity: {{d.opacity}}; cursor: {{d.cursor}}"><span style="font-family: {{fUi}}; font-size: 11px; line-height: 14px; font-weight: 600; letter-spacing: 0.06em; color: {{t.ink3}}">{{d.letter}}</span><span style="min-width: 40px; height: 40px; border-radius: 20px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; font-family: {{fUi}}; font-size: 16px; font-weight: {{d.weight}}; background: {{d.bg}}; color: {{d.color}}; border: {{d.border}}">{{d.num}}</span></button></sc-for>
</div>
<div style="margin: 16px 16px 24px; height: 1px; background: {{t.hair}}"></div>
<sc-if value="{{todayNormal}}" hint-placeholder-val="{{ true }}">
""" + DEV_T.replace('padding: 0 20px', 'padding: 0 16px', 1) + """
</sc-if>
<sc-if value="{{isEmpty}}" hint-placeholder-val="{{ false }}">
<div style="margin: 24px 16px 0; padding: 32px 24px; border-radius: 16px; background: {{t.surface}}; display: flex; flex-direction: column; align-items: center; text-align: center">
""" + ms('wb_twilight', 32, color='{{t.goldText}}') + """
<p style="margin: 14px 0 0; font-family: {{fDisp}}; font-size: 21px; line-height: 27px; font-weight: 600; color: {{t.ink}}">Today's devotional isn't here yet</p>
<p style="margin: 8px 0 0; font-family: {{fUi}}; font-size: 14px; line-height: 21px; color: {{t.ink2}}">It will appear here as soon as it's published. Yesterday's is ready to read.</p>
<button onClick="{{openYesterday}}" style=\"""" + BTN + """ margin-top: 20px; min-height: 48px; padding: 10px 24px; border-radius: 24px; box-sizing: border-box; background: {{t.gold}}; color: {{t.onGold}}; border: {{t.ring}}; font-family: {{fUi}}; font-size: 15px; line-height: 20px; font-weight: 600">Read yesterday's devotional</button>
</div>
</sc-if>
<sc-if value="{{isError}}" hint-placeholder-val="{{ false }}">
<div style="margin: 24px 16px 0; padding: 32px 24px; border-radius: 16px; background: {{t.surface}}; display: flex; flex-direction: column; align-items: center; text-align: center">
""" + ms('error', 32, color='{{t.ink2}}') + """
<p style="margin: 14px 0 0; font-family: {{fDisp}}; font-size: 21px; line-height: 27px; font-weight: 600; color: {{t.ink}}">We couldn't get new devotionals</p>
<p style="margin: 8px 0 0; font-family: {{fUi}}; font-size: 14px; line-height: 21px; color: {{t.ink2}}">Check your connection and try again. Everything saved on this phone still opens.</p>
<button onClick="{{retry}}" style=\"""" + BTN + """ margin-top: 20px; min-height: 48px; padding: 10px 28px; border-radius: 24px; box-sizing: border-box; background: {{t.gold}}; color: {{t.onGold}}; border: {{t.ring}}; font-family: {{fUi}}; font-size: 15px; line-height: 20px; font-weight: 600">Try again</button>
<button onClick="{{goPast}}" style=\"""" + BTN + """ margin-top: 6px; min-height: 48px; padding: 0 16px; font-family: {{fUi}}; font-size: 15px; line-height: 20px; font-weight: 600; color: {{t.goldText}}">Read past devotionals</button>
</div>
<div style="height: 140px"></div>
</sc-if>
</div>
</div>
</sc-if>
"""

PAST = """
<sc-if value="{{mPast}}" hint-placeholder-val="{{ false }}">
<div style="position: absolute; inset: 0; z-index: 1; display: {{dPast}}; background: {{t.bg}}">
""" + topbar('pastBar', '', 'Past devotionals', 'pastTitleOp', CAL) + """
<div onScroll="{{onPastScroll}}" style="position: absolute; inset: 0; overflow-y: auto; padding-top: 108px; box-sizing: border-box">
<h1 style="margin: 0; padding: 24px 16px 12px; font-family: {{fDisp}}; font-size: 28px; line-height: 36px; font-weight: 600; letter-spacing: -0.01em; color: {{t.ink}}">Past devotionals</h1>
<div style="position: sticky; top: 0; z-index: 2; background: {{t.bg}}; padding: 12px 16px 8px">
<p style="__LABEL__">DECEMBER 2026</p>
</div>
<div role="list">
<sc-for list="{{past}}" as="row" hint-placeholder-count="8"><div role="listitem"><button onClick="{{row.open}}" style=\"""" + BTN + """ width: 100%; min-height: 72px; padding: 10px 16px; box-sizing: border-box; display: flex; align-items: center; gap: 16px; text-align: left"><span style="flex: 0 0 40px; display: flex; flex-direction: column; align-items: center"><span style="font-family: {{fDisp}}; font-size: 22px; line-height: 26px; font-weight: 600; color: {{row.numColor}}">{{row.day}}</span><span style="font-family: {{fUi}}; font-size: 11px; line-height: 14px; font-weight: 600; letter-spacing: 0.06em; color: {{t.ink3}}">{{row.wd}}</span></span><span style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 2px"><span style="display: flex; align-items: center; gap: 8px; flex-wrap: wrap"><span style="font-family: {{fUi}}; font-size: 16px; line-height: 22px; font-weight: 500; color: {{t.ink}}">{{row.title}}</span><sc-if value="{{row.isToday}}" hint-placeholder-val="{{ false }}"><span style="flex: 0 0 auto; min-height: 20px; padding: 0 8px; border-radius: 10px; box-sizing: border-box; display: inline-flex; align-items: center; background: {{t.gold}}; border: {{t.ring}}; font-family: {{fUi}}; font-size: 11px; line-height: 16px; font-weight: 600; color: {{t.onGold}}">Today</span></sc-if></span><span style="font-family: {{fUi}}; font-size: 14px; line-height: 20px; color: {{t.ink2}}">{{row.ref}}</span></span></button></div></sc-for>
</div>
<p style="margin: 20px 16px 0; display: flex; gap: 8px; align-items: center; justify-content: center; font-family: {{fUi}}; font-size: 13px; line-height: 18px; color: {{t.ink2}}">""" + ms('check_circle', 18, color='{{t.goldText}}') + """All 18 devotionals are saved on this phone.</p>
<div style="height: 140px"></div>
</div>
</div>
</sc-if>
"""

READER = """
<sc-if value="{{mReader}}" hint-placeholder-val="{{ false }}">
<div style="position: absolute; inset: 0; z-index: 5; background: {{t.bg}}; overflow: hidden; transform: {{rTransform}}; transform-origin: 50% 50%; border-radius: {{rRadius}}px; box-shadow: {{rShadow}}; transition: {{rTransition}}">
""" + topbar('readerBar', UP, '{{rd.title}}', 'readerTitleOp', AA + SHARE) + """
<div ref="{{setReaderEl}}" onScroll="{{onReaderScroll}}" style="position: absolute; inset: 0; overflow-y: auto; padding-top: 116px; box-sizing: border-box">
<p style="__LABEL__ padding: 0 16px 10px; color: {{t.ink2}}">{{rd.dateLabel}}</p>
""" + DEV_R.replace('padding: 0 20px', 'padding: 0 16px', 1) + """
</div>
<div aria-hidden="true" onPointerDown="{{edgeDown}}" onPointerMove="{{edgeMove}}" onPointerUp="{{edgeUp}}" onPointerCancel="{{edgeUp}}" style="position: absolute; left: 0; top: 108px; bottom: 88px; width: 24px; z-index: 12; touch-action: none"></div>
</div>
</sc-if>
"""

def item(pos, headline, supporting, handler=None, trailing='', extra_attr=''):
    radius = {'first': '24px 24px 4px 4px', 'mid': '4px', 'last': '4px 4px 24px 24px', 'only': '24px'}.get(pos, pos)
    inner = ('<span style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 2px; text-align: left">'
             '<span style="font-family: {{fUi}}; font-size: 16px; line-height: 24px; color: {{t.ink}}">%s</span>'
             '<span style="font-family: {{fUi}}; font-size: 14px; line-height: 20px; color: {{t.ink2}}">%s</span></span>%s') % (headline, supporting, trailing)
    style = 'width: 100%%; min-height: 72px; padding: 12px 16px; box-sizing: border-box; display: flex; align-items: center; gap: 16px; border-radius: %s; background: {{t.surface}}' % radius
    if handler:
        return '<button %s onClick="{{%s}}" style="%s %s">%s</button>' % (extra_attr, handler, BTN, style, inner)
    return '<div style="%s">%s</div>' % (style, inner)

SWITCH = ('<span style="flex: 0 0 auto; position: relative; width: 52px; height: 32px; border-radius: 16px; box-sizing: border-box; background: {{swTrack}}; border: 2px solid {{swBorder}}; transition: background 180ms">'
          '<span style="position: absolute; top: 50%; left: {{swLeft}}px; width: {{swSize}}px; height: {{swSize}}px; margin-top: {{swOff}}px; border-radius: 50%; background: {{swKnob}}; display: flex; align-items: center; justify-content: center; transition: all 180ms">'
          '<sc-if value="{{remOn}}" hint-placeholder-val="{{ false }}">' + ms('check', 16, color='{{swCheck}}') + '</sc-if></span></span>')

SEC = lambda txt, top: '<p style="margin: 0; padding: %dpx 32px 8px; font-family: {{fUi}}; font-size: 14px; line-height: 20px; font-weight: 600; color: {{t.goldText}}">%s</p>' % (top, txt)

SETTINGS = """
<sc-if value="{{mSettings}}" hint-placeholder-val="{{ false }}">
<div style="position: absolute; inset: 0; z-index: 1; display: {{dSettings}}">
""" + topbar('setBar', '', 'Settings', 'setTitleOp', '') + """
<div onScroll="{{onSetScroll}}" style="position: absolute; inset: 0; overflow-y: auto; padding-top: 108px; box-sizing: border-box">
<h1 style="margin: 0; padding: 24px 16px 4px; font-family: {{fDisp}}; font-size: 28px; line-height: 36px; font-weight: 600; letter-spacing: -0.01em; color: {{t.ink}}">Settings</h1>
""" + SEC('Reading', 20) + """
<div style="margin: 0 16px; display: flex; flex-direction: column; gap: 2px">
""" + item('first', 'Text size', '{{sizeName}}', 'openAa') + item('last', 'Appearance', '{{appearanceName}}', 'openAa') + """
</div>
""" + SEC('Daily reminder', 24) + """
<div style="margin: 0 16px; display: flex; flex-direction: column; gap: 2px">
""" + item('{{remRadius}}', 'Daily reminder', 'One gentle reminder a day, set on this phone. It works without a connection.', 'toggleReminder', SWITCH, 'role="switch" aria-checked="{{remAria}}"') + """
<sc-if value="{{remOn}}" hint-placeholder-val="{{ false }}">
""" + item('last', 'Time', '{{timeLabel}}', 'openTime') + """
</sc-if>
</div>
""" + SEC('About', 24) + """
<div style="margin: 0 16px; display: flex; flex-direction: column; gap: 2px">
""" + item('first', 'Church', "God's Embassy") + item('last', 'Version', '0.1 (beta)') + """
</div>
<p style="margin: 10px 32px 0; font-family: {{fUi}}; font-size: 13px; line-height: 19px; color: {{t.ink2}}">After the first sync, every devotional is saved on this phone, so you can read without a connection.</p>
<div style="margin-top: 36px; text-align: center">
<p style="margin: 0; font-family: {{fDisp}}; font-size: 20px; line-height: 26px; font-weight: 600; color: {{t.ink3}}">Selah</p>
<p style="margin: 2px 0 0; font-family: {{fUi}}; font-size: 12px; line-height: 16px; color: {{t.ink3}}">A daily devotional from God's Embassy</p>
</div>
<div style="height: 140px"></div>
</div>
</div>
</sc-if>
"""
# item() with '{{X}}' pos isn't in dict: patch

WELCOME = """
<sc-if value="{{isWelcome}}" hint-placeholder-val="{{ false }}">
<div style="position: absolute; inset: 0; z-index: 40; background: {{t.bg}}; display: flex; flex-direction: column; align-items: center; padding: 150px 24px 48px; box-sizing: border-box; text-align: center; overflow-y: auto">
<span style="color: {{t.goldText}}">""" + ICON['diamond'] + """</span>
<p style="margin: 22px 0 0; font-family: {{fDisp}}; font-size: 64px; line-height: 68px; font-weight: 600; letter-spacing: -0.03em; color: {{t.ink}}">Selah</p>
<p style="__LABEL__ margin-top: 12px; color: {{t.goldText}}">GOD'S EMBASSY</p>
<p style="margin: 28px 0 0; max-width: 300px; font-family: {{fBody}}; font-size: 20px; line-height: 30px; color: {{t.ink}}">A daily devotional from God's Embassy, ready each morning.</p>
<div style="margin-top: 36px; display: flex; flex-direction: column; gap: 14px; align-items: flex-start; text-align: left">
<p style="margin: 0; display: flex; gap: 12px; align-items: center; font-family: {{fUi}}; font-size: 15px; line-height: 22px; color: {{t.ink2}}">""" + ms('check', 20, color='{{t.goldText}}') + """Today's devotional, every day</p>
<p style="margin: 0; display: flex; gap: 12px; align-items: center; font-family: {{fUi}}; font-size: 15px; line-height: 22px; color: {{t.ink2}}">""" + ms('check', 20, color='{{t.goldText}}') + """Reads without a connection</p>
<p style="margin: 0; display: flex; gap: 12px; align-items: center; font-family: {{fUi}}; font-size: 15px; line-height: 22px; color: {{t.ink2}}">""" + ms('check', 20, color='{{t.goldText}}') + """A gentle daily reminder, if you want one</p>
</div>
<div style="flex: 1; min-height: 24px"></div>
<p role="status" style="margin: 0 0 14px; font-family: {{fUi}}; font-size: 13px; line-height: 18px; color: {{t.ink2}}">Today's devotional is ready</p>
<button onClick="{{begin}}" style=\"""" + BTN + """ width: 100%; min-height: 56px; border-radius: 28px; box-sizing: border-box; background: {{t.gold}}; color: {{t.onGold}}; border: {{t.ring}}; font-family: {{fUi}}; font-size: 16px; line-height: 22px; font-weight: 600; text-align: center">Begin</button>
</div>
</sc-if>
"""

def navitem(key, label, icon):
    return ('<button aria-label="%s" aria-current="{{tab_%s.cur}}" onClick="{{go_%s}}" style="%s flex: 1; min-height: 64px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 4px; padding: 6px 0">'
            '<span style="width: 56px; height: 32px; border-radius: 16px; box-sizing: border-box; display: flex; align-items: center; justify-content: center; background: {{tab_%s.ind}}; border: {{tab_%s.ring}}; color: {{tab_%s.icon}}">'
            '<span aria-hidden="true" style="font-family: \'Material Symbols Rounded\'; font-size:24px; line-height:1; font-feature-settings: \'liga\'; -webkit-font-smoothing: antialiased; font-variation-settings: \'FILL\' {{tab_%s.fill}}, \'wght\' 400, \'GRAD\' 0, \'opsz\' 24">%s</span></span>'
            '<span style="font-family: {{fUi}}; font-size: 12px; line-height: 16px; font-weight: {{tab_%s.weight}}; color: {{tab_%s.label}}">%s</span></button>') % (label, key, key, BTN, key, key, key, key, icon, key, key, label)

NAV = """
<sc-if value="{{showTabs}}" hint-placeholder-val="{{ true }}">
<nav aria-label="Navigation" style="position: absolute; left: 0; right: 0; bottom: 0; z-index: 20; padding-bottom: 24px; background: {{t.navBg}}; display: flex">
""" + navitem('today', 'Today', 'wb_twilight') + navitem('past', 'Past', 'auto_stories') + navitem('settings', 'Settings', 'settings') + """
</nav>
</sc-if>
"""

SCRIM = '<div style="position: absolute; inset: 0; z-index: 50"><button aria-label="Close" onClick="{{closeSheet}}" style="' + BTN + ' position: absolute; inset: 0; width: 100%; height: 100%; background: {{t.scrim}}"></button>'
HANDLE = '<div aria-hidden="true" style="width: 32px; height: 4px; border-radius: 2px; margin: 16px auto 0; background: {{t.ink3}}; opacity: 0.5"></div>'
def sheet(label, inner, top=None, bg='{{t.sheet}}', extra=''):
    pos = ('top: %dpx; ' % top) if top else ''
    return (SCRIM + '<div role="dialog" aria-label="%s" style="position: absolute; left: 0; right: 0; %sbottom: 0; border-radius: 28px 28px 0 0; background: %s; padding-bottom: 40px; display: flex; flex-direction: column; overflow-y: auto; %s">' % (label, pos, bg, extra)
            + HANDLE + inner + '</div></div>')
STITLE = lambda txt: '<h2 style="margin: 16px 24px 0; font-family: {{fDisp}}; font-size: 22px; line-height: 28px; font-weight: 600; color: {{t.ink}}">%s</h2>' % txt

AA_S = """<sc-if value="{{sAa}}" hint-placeholder-val="{{ false }}">""" + sheet('Text and appearance', STITLE('Text and appearance') + """
<p style="__LABEL__ padding: 20px 24px 0; color: {{t.ink2}}">TEXT SIZE</p>
<div role="radiogroup" aria-label="Text size" style="margin: 10px 24px 0; display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); border: 1px solid {{t.outline}}; border-radius: 24px; overflow: hidden">
<sc-for list="{{segSizes}}" as="sg" hint-placeholder-count="5"><button role="radio" aria-checked="{{sg.aria}}" aria-label="{{sg.name}}" onClick="{{sg.pick}}" style=\"""" + BTN + """ min-height: 48px; display: flex; align-items: center; justify-content: center; background: {{sg.bg}}; border-left: {{sg.divider}}; font-family: {{fBodySerif}}; font-size:{{sg.px}}px; font-weight: 600; color: {{sg.color}}">A</button></sc-for>
</div>
<p style="margin: 14px 24px 0; font-family: {{fBody}}; font-size: {{fs.body}}px; line-height: {{fs.bodyLh}}px; color: {{t.ink}}">Now after the death of Moses the servant of the LORD it came to pass…</p>
<p style="__LABEL__ padding: 22px 24px 0; color: {{t.ink2}}">APPEARANCE</p>
<div role="radiogroup" aria-label="Appearance" style="margin: 10px 24px 0; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); border: 1px solid {{t.outline}}; border-radius: 24px; overflow: hidden">
<sc-for list="{{appear}}" as="ap" hint-placeholder-count="3"><button role="radio" aria-checked="{{ap.aria}}" onClick="{{ap.pick}}" style=\"""" + BTN + """ min-height: 48px; display: flex; align-items: center; justify-content: center; gap: 6px; background: {{ap.segBg}}; border-left: {{ap.divider}}; font-family: {{fUi}}; font-size: 14px; line-height: 20px; font-weight: {{ap.weight}}; color: {{ap.segInk}}"><sc-if value="{{ap.on}}" hint-placeholder-val="{{ false }}">""" + ms('check', 18) + """</sc-if>{{ap.label}}</button></sc-for>
</div>""") + "</sc-if>"

MONTH_S = """<sc-if value="{{sMonth}}" hint-placeholder-val="{{ false }}">""" + sheet('Choose a date', STITLE('December 2026') + """
<div style="margin: 14px 16px 0; display: grid; grid-template-columns: repeat(7, minmax(0, 1fr))">
<sc-for list="{{dow}}" as="w" hint-placeholder-count="7"><span style="text-align: center; font-family: {{fUi}}; font-size: 12px; line-height: 16px; font-weight: 600; color: {{t.ink3}}; padding-bottom: 6px">{{w}}</span></sc-for>
<sc-for list="{{month}}" as="c" hint-placeholder-count="35"><div style="height: 52px; display: flex; align-items: center; justify-content: center"><sc-if value="{{c.show}}" hint-placeholder-val="{{ true }}"><button aria-label="{{c.aria}}" disabled="{{c.disabled}}" onClick="{{c.pick}}" style=\"""" + BTN + """ width: 48px; height: 48px; border-radius: 24px; box-sizing: border-box; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px; font-family: {{fUi}}; font-size:16px; font-weight: {{c.weight}}; background: {{c.bg}}; color: {{c.color}}; border: {{c.border}}; opacity: {{c.opacity}}; cursor: {{c.cursor}}">{{c.label}}<span style="width: 4px; height: 4px; border-radius: 2px; background: {{c.dot}}"></span></button></sc-if></div></sc-for>
</div>
<p style="margin: 10px 24px 0; font-family: {{fUi}}; font-size: 13px; line-height: 18px; color: {{t.ink2}}">Dates with a dot have a devotional. All of them read offline.</p>""") + "</sc-if>"

CARD = SHARE_CARD_SRC = re.search(r'SHARE_CARD = """(.*?)"""', src, re.S).group(1)
CARD = CARD.replace('font-size: ', 'font-size:').replace('line-height: ', 'line-height:').replace('{{fBodySerif}}', '{{fBodySerif}}')
SHAREP_S = """<sc-if value="{{sShareP}}" hint-placeholder-val="{{ false }}">""" + sheet('Share preview', STITLE('Share') + """
<p style="margin: 4px 24px 0; font-family: {{fUi}}; font-size: 14px; line-height: 20px; color: {{t.ink2}}">This is what people will receive.</p>
<div style="flex: 1; min-height: 16px"></div>
""" + CARD + """
<p style="margin: 20px 32px 0; text-align: center; font-family: {{fUi}}; font-size: 13px; line-height: 19px; color: {{t.ink2}}">Shared as a square image with the title and key verse.</p>
<div style="flex: 1; min-height: 16px"></div>
<div style="padding: 0 24px">
<button onClick="{{shareNow}}" style=\"""" + BTN + """ width: 100%; min-height: 56px; border-radius: 28px; box-sizing: border-box; background: {{t.gold}}; color: {{t.onGold}}; border: {{t.ring}}; display: flex; align-items: center; justify-content: center; gap: 10px; font-family: {{fUi}}; font-size: 16px; line-height: 22px; font-weight: 600">""" + ms('share', 20) + """Share</button>
</div>""", top=64) + "</sc-if>"

def app(icon, label):
    return ('<button onClick="{{closeSheet}}" style="%s display: flex; flex-direction: column; align-items: center; gap: 8px; width: 80px"><span style="width: 56px; height: 56px; border-radius: 28px; background: {{t.sysTile}}; display: flex; align-items: center; justify-content: center; color: {{t.sysInk}}">%s</span><span style="font-family: {{fSys}}; font-size:12px; color: {{t.sysInk}}">%s</span></button>') % (BTN, ms(icon), label)
def chip(icon, label):
    return ('<button onClick="{{closeSheet}}" style="%s min-height: 36px; padding: 0 14px; border-radius: 18px; border: 1px solid {{t.sysOutline}}; display: inline-flex; align-items: center; gap: 6px; font-family: {{fSys}}; font-size:14px; color: {{t.sysInk}}">%s%s</button>') % (BTN, ms(icon, 18), label)
SHARES_S = """<sc-if value="{{sShareS}}" hint-placeholder-val="{{ false }}">""" + sheet('Share with', """
<div style="padding: 20px 24px 0; display: flex; flex-direction: column; align-items: center; gap: 12px; font-family: {{fSys}}; color: {{t.sysInk}}">
<p style="margin: 0; font-size:14px; color: {{t.sysInk2}}">Sharing image</p>
<div style="width: 112px; height: 112px; border-radius: 12px; background: #12110E; display: flex; align-items: center; justify-content: center; font-family: {{fDisp}}; font-size:20px; font-weight: 600; color: #FFD700">Selah</div>
<p style="margin: 0; font-size:14px">It is time to go forward</p>
<div style="display: flex; gap: 8px">""" + chip('content_copy', 'Copy') + chip('edit', 'Edit') + """</div>
</div>
<div style="margin: 20px 0 0; height: 1px; background: {{t.sysOutline}}; opacity: 0.5"></div>
<div style="padding: 20px 8px 0; display: flex; justify-content: space-around">""" + app('chat', 'Messages') + app('mail', 'Email') + app('sticky_note_2', 'Notes') + app('folder', 'Files') + """</div>""", bg='{{t.sysSheet}}') + "</sc-if>"

PRE_S = """<sc-if value="{{sPre}}" hint-placeholder-val="{{ false }}">""" + sheet('Daily reminder', """
<div style="flex: 1; min-height: 16px"></div>
<div style="display: flex; flex-direction: column; align-items: center; text-align: center; padding: 0 24px">
<div style="width: 76px; height: 76px; border-radius: 38px; box-sizing: border-box; background: {{t.gold}}; border: {{t.ring}}; display: flex; align-items: center; justify-content: center; color: #1A1712">""" + ms('notifications', 32) + """</div>
<h2 style="margin: 24px 0 0; font-family: {{fDisp}}; font-size: 28px; line-height: 34px; font-weight: 600; color: {{t.ink}}">A gentle daily reminder</h2>
<p style="margin: 12px 0 0; max-width: 320px; font-family: {{fUi}}; font-size: 15px; line-height: 23px; color: {{t.ink2}}">Pick a time, and Selah will remind you once a day to read the devotional. You can change it or turn it off in Settings.</p>
<p style="margin: 14px 0 0; max-width: 320px; font-family: {{fUi}}; font-size: 13px; line-height: 19px; color: {{t.ink2}}">Next, your phone will ask to allow notifications.</p>
</div>
<div style="flex: 1.3; min-height: 24px"></div>
<div style="padding: 0 24px">
<button onClick="{{preContinue}}" style=\"""" + BTN + """ width: 100%; min-height: 56px; border-radius: 28px; box-sizing: border-box; background: {{t.gold}}; color: {{t.onGold}}; border: {{t.ring}}; font-family: {{fUi}}; font-size: 16px; line-height: 22px; font-weight: 600; text-align: center">Continue</button>
<button onClick="{{closeSheet}}" style=\"""" + BTN + """ margin-top: 8px; width: 100%; min-height: 48px; font-family: {{fUi}}; font-size: 16px; line-height: 22px; font-weight: 600; color: {{t.goldText}}; text-align: center">Not now</button>
</div>""", top=120) + "</sc-if>"

PERM = """
<sc-if value="{{sAlert}}" hint-placeholder-val="{{ false }}">
<div style="position: absolute; inset: 0; z-index: 60; background: rgba(0,0,0,0.32); display: flex; align-items: center; justify-content: center; font-family: {{fSys}}">
<div role="alertdialog" aria-label="Allow notifications" style="width: 312px; border-radius: 28px; background: {{t.sysDialog}}; padding: 24px; box-sizing: border-box; text-align: center; color: {{t.sysInk}}">
<span style="color: {{t.sysPrimary}}">""" + ms('notifications', 26) + """</span>
<p style="margin: 14px 0 0; font-size:22px; line-height:28px">Allow <b style="font-weight: 600">Selah</b> to send you notifications?</p>
<div style="margin-top: 24px; display: flex; flex-direction: column; gap: 6px">
<button onClick="{{allow}}" style=\"""" + BTN + """ min-height: 48px; border-radius: 24px; background: {{t.sysBtn}}; font-size:15px; font-weight: 500; color: {{t.sysPrimary}}; text-align: center">Allow</button>
<button onClick="{{deny}}" style=\"""" + BTN + """ min-height: 48px; border-radius: 24px; background: {{t.sysBtn}}; font-size:15px; font-weight: 500; color: {{t.sysPrimary}}; text-align: center">Don't allow</button>
</div>
</div>
</div>
</sc-if>
"""

def dial_btn():
    return ('<sc-for list="{{tp.nums}}" as="n" hint-placeholder-count="12"><button aria-label="{{n.aria}}" onClick="{{n.pick}}" style="%s position: absolute; left: {{n.left}}px; top: {{n.top}}px; width: 48px; height: 48px; border-radius: 24px; display: flex; align-items: center; justify-content: center; font-family: {{fUi}}; font-size:16px; font-weight: {{n.weight}}; color: {{n.color}}">{{n.label}}</button></sc-for>') % BTN

TIME = """
<sc-if value="{{sTime}}" hint-placeholder-val="{{ false }}">
<div style="position: absolute; inset: 0; z-index: 60; display: flex; align-items: center; justify-content: center">
<button aria-label="Cancel" onClick="{{tpCancel}}" style=\"""" + BTN + """ position: absolute; inset: 0; width: 100%; height: 100%; background: {{t.scrim}}"></button>
<div role="dialog" aria-label="Select time" style="position: relative; width: 328px; border-radius: 28px; background: {{t.dialog}}; padding: 24px; box-sizing: border-box">
<p style="margin: 0; font-family: {{fUi}}; font-size:12px; font-weight: 500; color: {{t.ink2}}">Select time</p>
<div style="margin-top: 20px; display: flex; align-items: center; gap: 6px">
<button aria-label="Hour" onClick="{{tp.modeHour}}" style=\"""" + BTN + """ width: 96px; height: 80px; border-radius: 8px; box-sizing: border-box; background: {{tp.hBg}}; border: {{tp.hRing}}; display: flex; align-items: center; justify-content: center; font-family: {{fDisp}}; font-size:46px; font-weight: 500; color: {{tp.hInk}}">{{tp.hText}}</button>
<span aria-hidden="true" style="font-family: {{fDisp}}; font-size:46px; color: {{t.ink}}">:</span>
<button aria-label="Minute" onClick="{{tp.modeMin}}" style=\"""" + BTN + """ width: 96px; height: 80px; border-radius: 8px; box-sizing: border-box; background: {{tp.mBg}}; border: {{tp.mRing}}; display: flex; align-items: center; justify-content: center; font-family: {{fDisp}}; font-size:46px; font-weight: 500; color: {{tp.mInk}}">{{tp.mText}}</button>
<div role="radiogroup" aria-label="AM or PM" style="margin-left: 6px; width: 52px; height: 80px; border-radius: 8px; border: 1px solid {{t.outline}}; overflow: hidden; display: flex; flex-direction: column">
<button role="radio" aria-checked="{{tp.amAria}}" onClick="{{tp.setAM}}" style=\"""" + BTN + """ flex: 1; background: {{tp.amBg}}; font-family: {{fUi}}; font-size:14px; font-weight: 600; color: {{tp.amInk}}; text-align: center">AM</button>
<button role="radio" aria-checked="{{tp.pmAria}}" onClick="{{tp.setPM}}" style=\"""" + BTN + """ flex: 1; border-top: 1px solid {{t.outline}}; background: {{tp.pmBg}}; font-family: {{fUi}}; font-size:14px; font-weight: 600; color: {{tp.pmInk}}; text-align: center">PM</button>
</div>
</div>
<div style="position: relative; width: 256px; height: 256px; margin: 32px auto 0; border-radius: 128px; background: {{t.surface2}}">
<div aria-hidden="true" style="position: absolute; left: 127px; top: 28px; width: 2px; height: 100px; background: {{t.dialHand}}; transform-origin: 50% 100%; transform: rotate({{tp.deg}}deg)"></div>
<div aria-hidden="true" style="position: absolute; left: {{tp.selLeft}}px; top: {{tp.selTop}}px; width: 48px; height: 48px; border-radius: 24px; box-sizing: border-box; background: {{t.gold}}; border: {{t.ring}}"></div>
<div aria-hidden="true" style="position: absolute; left: 124px; top: 124px; width: 8px; height: 8px; border-radius: 4px; background: {{t.dialHand}}"></div>
""" + dial_btn() + """
</div>
<div style="margin-top: 24px; display: flex; justify-content: flex-end; gap: 8px">
<button onClick="{{tpCancel}}" style=\"""" + BTN + """ min-height: 48px; padding: 0 12px; border-radius: 24px; font-family: {{fUi}}; font-size:14px; font-weight: 600; color: {{t.goldText}}">Cancel</button>
<button onClick="{{tpOk}}" style=\"""" + BTN + """ min-height: 48px; padding: 0 12px; border-radius: 24px; font-family: {{fUi}}; font-size:14px; font-weight: 600; color: {{t.goldText}}">OK</button>
</div>
</div>
</div>
</sc-if>
"""

SNACK = """
<sc-if value="{{snackOn}}" hint-placeholder-val="{{ false }}">
<div role="status" style="position: absolute; left: 12px; right: 12px; bottom: 100px; z-index: 45; min-height: 48px; border-radius: 8px; background: {{t.snackBg}}; box-shadow: 0 4px 12px rgba(0,0,0,0.2); display: flex; align-items: center; gap: 4px; padding: 6px 4px 6px 16px; box-sizing: border-box">
<span style="flex: 1; font-family: {{fUi}}; font-size: 14px; line-height: 20px; color: {{t.snackInk}}">Notifications are off. Allow them in your phone's Settings to get the reminder.</span>
<button onClick="{{snackDismiss}}" style=\"""" + BTN + """ min-height: 48px; padding: 0 12px; font-family: {{fUi}}; font-size: 14px; line-height: 20px; font-weight: 600; color: {{t.snackAction}}">Settings</button>
</div>
</sc-if>
"""

STATUS = """
<div aria-hidden="true" style="position: absolute; left: 0; right: 0; top: 0; height: 44px; z-index: 80; pointer-events: none; color: {{statusInk}}">
<span style="position: absolute; left: 24px; top: 13px; font-family: {{fSys}}; font-size:14px; font-weight: 500">9:41</span>
<div style="position: absolute; left: 50%; top: 11px; margin-left: -11px; width: 22px; height: 22px; border-radius: 11px; background: #000000"></div>
<div style="position: absolute; right: 18px; top: 12px; display: flex; gap: 2px; align-items: center">""" + ms('wifi', 18, '1') + ms('signal_cellular_4_bar', 18, '1') + ms('battery_full', 18, '1', extra=' transform: rotate(90deg);') + """</div>
</div>
"""

SCRIPT = open(HERE + '/android.js').read()

PROPS = ('{"dark":{"editor":"boolean","default":false,"section":"Look"},'
 '"textStep":{"editor":"range","min":1,"max":5,"step":1,"default":3,"section":"Look"},'
 '"fontScale":{"editor":"enum","options":["1","1.3","1.5","2"],"default":"1","section":"Look"},'
 '"bodyFont":{"editor":"enum","options":["serif","sans"],"default":"serif","section":"Look"},'
 '"gold":{"editor":"enum","options":["accent","more"],"default":"accent","section":"Look"},'
 '"screen":{"editor":"enum","options":["welcome","today","past","reader","settings"],"default":"today","section":"Start"},'
 '"state":{"editor":"enum","options":["normal","offline","empty","error"],"default":"normal","section":"Start"},'
 '"sheet":{"editor":null},"date":{"editor":null},"from":{"editor":null},"reminder":{"editor":null},"scroll":{"editor":null},"peek":{"editor":null},'
 '"$preview":{"width":412,"height":915}}')

BODY = TODAY + PAST + READER + SETTINGS + NAV + SNACK + WELCOME + AA_S + MONTH_S + SHAREP_S + SHARES_S + PRE_S + PERM + TIME + STATUS
BODY = BODY.replace('__LABEL__', LABEL).replace('__DIAMOND__', ICON['diamond'])
# make literal type sizes follow the system font scale
sizes = sorted({int(x) for x in re.findall(r'font-size: (\d+)px', BODY)})
lines = sorted({int(x) for x in re.findall(r'line-height: (\d+)px', BODY)})
BODY = re.sub(r'font-size: (\d+)px', r'font-size: {{u.f\1}}px', BODY)
BODY = re.sub(r'line-height: (\d+)px', r'line-height: {{u.l\1}}px', BODY)
SCRIPT = SCRIPT.replace('/*UF*/', 'const UF = %s; const UL = %s;' % (sizes, lines))

HTML = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Selah prototype, Android</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin="">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Epilogue:wght@500;600;700&amp;family=Literata:ital,opsz,wght@0,7..72,400;0,7..72,600;1,7..72,400&amp;family=Poppins:wght@400;500;600&amp;family=Roboto:wght@400;500&amp;family=Material+Symbols+Rounded:opsz,wght,FILL,GRAD@20..48,400,0..1,0&amp;display=block">
<style>
body{margin:0}
</style>
</helmet>
<div style="position: relative; width: 412px; height: 915px; overflow: hidden; background: {{backdrop}}; color: {{t.ink}}; font-family: {{fUi}}; -webkit-font-smoothing: antialiased">
""" + BODY + """
<div aria-hidden="true" style="position: absolute; left: 50%; bottom: 10px; margin-left: -54px; width: 108px; height: 4px; border-radius: 2px; z-index: 90; background: {{t.ink}}; opacity: 0.9"></div>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='""" + PROPS + """'>
""" + SCRIPT + """
</script>
</body>
</html>
"""
open(PROJ + 'AndroidPrototype.dc.html', 'w').write(HTML)
print(len(HTML), sizes, lines)
