#!/usr/bin/env python3
# Android presentation boards for the Quiet Sanctuary canvas. Prints board entries as JSON.
import json, sys
OUT = sys.argv[1]
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin="">\n'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,300;0,6..72,400;0,6..72,500;1,6..72,300;1,6..72,400&amp;family=Poppins:wght@400;500;600&amp;display=swap">')
READ = "'Newsreader', Georgia, serif"
UI = "'Poppins', system-ui, sans-serif"
BG, INK, SUB, CAP = '#E6E3DC', '#24221F', '#4F4B44', '#3E3B35'

def page(title, w, h, inner, css=''):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{FONTS}
<style>
body{{margin:0}}
{css}
</style>
</helmet>
{inner}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
  renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''

def imp(props):
    return f'<dc-import name="AndroidPrototype" {props} hint-size="412px,915px"></dc-import>'
def frame(props):
    return f'<div style="width: 412px; height: 915px; border-radius: 40px; overflow: hidden; box-shadow: 0 0 0 10px #1C1B19, 0 28px 60px rgba(28,27,25,0.24)">\n{imp(props)}\n</div>'
def iframe(props):
    return f'<div style="width: 402px; height: 874px; border-radius: 56px; overflow: hidden; box-shadow: 0 0 0 10px #1C1B19, 0 28px 60px rgba(28,27,25,0.24)">\n<dc-import name="Prototype" {props} hint-size="402px,874px"></dc-import>\n</div>'
def phone(props, lead, cap):
    return f'''<figure style="margin: 0; width: 412px; display: flex; flex-direction: column; gap: 28px">
{frame(props)}
<figcaption style="font-family: {UI}; font-size: 15px; line-height: 22px; color: {CAP}"><b style="font-weight: 600; color: {INK}">{lead}</b> {cap}</figcaption>
</figure>'''
def header(heading, desc):
    return f'''<header style="display: flex; flex-direction: column; gap: 10px">
<h2 style="margin: 0; font-family: {READ}; font-size: 44px; line-height: 50px; font-weight: 300; letter-spacing: -0.01em; color: {INK}">{heading}</h2>
<p style="margin: 0; max-width: 940px; font-family: {UI}; font-size: 17px; line-height: 26px; color: {SUB}">{desc}</p>
</header>'''

entries = {}
def add(f, title, w, h, **kw):
    entries[f] = {'w': w, 'h': h, 'title': title, **kw}

H = 1290
def board(f, title, heading, desc, phones):
    w = 128 + len(phones) * 412 + (len(phones) - 1) * 64
    inner = f'''<div style="width: {w}px; height: {H}px; box-sizing: border-box; padding: 64px; background: {BG}; display: flex; flex-direction: column; gap: 48px">
{header(heading, desc)}
<div style="display: flex; gap: 64px; align-items: flex-start">
{chr(10).join(phone(*p) for p in phones)}
</div>
</div>'''
    open(f'{OUT}/{f}', 'w').write(page('Android: ' + title, w, H, inner))
    add(f, 'Android: ' + title, w, H)

# ---------- Cover ----------
def mini(props):
    return f'<div style="width: 314px; height: 697px; border-radius: 32px; overflow: hidden; box-shadow: 0 0 0 8px #1C1B19, 0 30px 70px rgba(28,27,25,0.28)"><div style="width: 412px; height: 915px; transform: scale(0.762); transform-origin: 0 0">{imp(props)}</div></div>'
cover = f'''<div style="position: relative; width: 1440px; height: 915px; box-sizing: border-box; padding: 88px 96px; background: #F3F1EC; display: flex; gap: 72px; align-items: center; overflow: hidden">
<div style="flex: 1; min-width: 0; display: flex; flex-direction: column">
<span style="display: inline-flex; align-items: flex-start; gap: 4px"><span style="font-family: {READ}; font-size: 30px; line-height: 34px; color: {INK}">Selah</span><span aria-hidden="true" style="width: 7px; height: 7px; border-radius: 4px; margin-top: 7px; background: #FFD700"></span></span>
<p style="margin: 40px 0 0; font-family: {UI}; font-size: 13px; line-height: 18px; font-weight: 500; letter-spacing: 0.2em; color: #66625B">THEME 2 OF 3 · ANDROID</p>
<h1 style="margin: 14px 0 0; font-family: {READ}; font-size: 104px; line-height: 108px; font-weight: 300; letter-spacing: -0.02em; color: {INK}">Quiet Sanctuary</h1>
<p style="margin: 28px 0 0; max-width: 560px; font-family: {READ}; font-size: 21px; line-height: 34px; color: #3A3732">The same still place to read, made to feel at home on an Android phone. The words, order and colours match the iPhone version. Only the buttons, bars and pop-ups follow Android's habits.</p>
<div style="margin-top: 36px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px 32px; max-width: 600px; font-family: {UI}; font-size: 15px; line-height: 22px; color: #4F4B44">
<span>1 · Today</span><span>6 · Settings</span>
<span>2 · Prayer and blessing</span><span>7 · Sharing</span>
<span>3 · Past devotionals</span><span>8 · Daily reminder</span>
<span>4 · Reading</span><span>9 · First open and problems</span>
<span>5 · Text and appearance</span><span>10 · Both phones compared</span>
</div>
<p style="margin: 40px 0 0; max-width: 580px; font-family: {UI}; font-size: 13px; line-height: 20px; color: #66625B">Mockups, not the finished app. The 18 December devotional is real; earlier titles are placeholders. "Selah" is a text placeholder until we have the church's logo.</p>
</div>
<div style="flex: 0 0 auto; display: flex; gap: 36px; align-items: flex-start">
<div style="margin-top: 60px">{mini('screen="today"')}</div>
<div>{mini('screen="today" dark="true"')}</div>
</div>
</div>'''
open(f'{OUT}/Android-Main.dc.html', 'w').write(page('Selah - Theme 2 of 3: Quiet Sanctuary - Android', 1440, 915, cover))
add('Android-Main.dc.html', 'Selah - Theme 2 of 3: Quiet Sanctuary - Android', 1440, 915)
add('AndroidPrototype.dc.html', 'Live prototype, Android (press Play)', 412, 915, is_interactive=True, radius=40)

# ---------- Flow map ----------
TW, TH = 165, 366
def cx(i): return 64 + i * 261
R1, R2, R3 = 220, 800, 1380
ARROW = '#5A5650'
aid = [0]
def marker():
    aid[0] += 1
    return aid[0], f'<defs><marker id="am{aid[0]}" orient="auto" markerWidth="6" markerHeight="6" refX="2" refY="2.5" overflow="visible"><path d="M0 0 L5 2.5 L0 5 Z" fill="{ARROW}" stroke="none"/></marker></defs>'
STY = f'overflow: visible; fill: none; stroke: {ARROW}; stroke-width: 1.5; stroke-linecap: round'
def harrow(x1, x2, y, label, below=False):
    k, d = marker()
    left, w = min(x1, x2), abs(x2 - x1)
    path = f'M 0 4 L {w - 4} 4' if x2 > x1 else f'M {w} 4 L 4 4'
    ly = y + 10 if below else y - 26
    return (f'<svg role="img" aria-label="{label}" width="{w}" height="8" viewBox="0 0 {w} 8" style="position: absolute; left: {left}px; top: {y - 4}px; {STY}">{d}<path d="{path}" marker-end="url(#am{k})"/></svg>'
            f'<div style="position: absolute; left: {left - 8}px; top: {ly}px; width: {w + 16}px; text-align: center; font-family: {UI}; font-size: 12px; line-height: 16px; color: {SUB}">{label}</div>')
def varrow(x, y1, y2, label):
    k, d = marker()
    top, h = min(y1, y2), abs(y2 - y1)
    path = f'M 4 0 L 4 {h - 4}' if y2 > y1 else f'M 4 {h} L 4 4'
    return (f'<svg role="img" aria-label="{label}" width="8" height="{h}" viewBox="0 0 8 {h}" style="position: absolute; left: {x - 4}px; top: {top}px; {STY}">{d}<path d="{path}" marker-end="url(#am{k})"/></svg>'
            f'<div style="position: absolute; left: {x + 10}px; top: {top + h // 2 - 9}px; width: 110px; font-family: {UI}; font-size: 12px; line-height: 16px; color: {SUB}">{label}</div>')
def thumb(i, y, props, label, note=''):
    x = cx(i)
    s = (f'<div style="position: absolute; left: {x}px; top: {y}px; width: {TW}px; height: {TH}px; border-radius: 18px; overflow: hidden; box-shadow: 0 0 0 4px #1C1B19, 0 12px 28px rgba(28,27,25,0.2)">'
         f'<div style="width: 412px; height: 915px; transform: scale(0.4); transform-origin: 0 0">{imp(props)}</div></div>'
         f'<div style="position: absolute; left: {x - 20}px; top: {y + TH + 14}px; width: {TW + 40}px; text-align: center; font-family: {READ}; font-size: 17px; line-height: 22px; color: {INK}">{label}</div>')
    if note:
        s += f'<div style="position: absolute; left: {x - 24}px; top: {y + TH + 38}px; width: {TW + 48}px; text-align: center; font-family: {UI}; font-size: 12px; line-height: 16px; color: {SUB}">{note}</div>'
    return s
def hx(i): return cx(i) + TW + 10, cx(i + 1) - 10
mid = TH // 2
def mx(i): return cx(i) + TW // 2
parts = [
    f'<h2 style="position: absolute; left: 64px; top: 56px; margin: 0; font-family: {READ}; font-size: 44px; line-height: 50px; font-weight: 300; color: {INK}">Flow map</h2>',
    f'<p style="position: absolute; left: 64px; top: 116px; margin: 0; width: 1100px; font-family: {UI}; font-size: 17px; line-height: 26px; color: {SUB}">The same path through the app as on iPhone. Today, Past and Settings sit in the bar at the bottom. A swipe in from the edge of the screen always goes back.</p>',
    thumb(0, R1, 'screen="welcome"', 'First open', 'Shown once'),
    thumb(1, R1, 'screen="today"', 'Today'),
    thumb(2, R1, 'screen="past"', 'Past'),
    thumb(3, R1, 'screen="reader" date="17" from="past"', 'Reader'),
    thumb(4, R1, 'screen="today" sheet="sharePreview"', 'Share preview'),
    thumb(5, R1, 'screen="today" sheet="shareSheet"', 'Android share sheet'),
    thumb(2, R2, 'screen="past" sheet="month"', 'Choose a date', 'A date opens in the Reader'),
    thumb(3, R2, 'screen="reader" date="18" from="past" sheet="aa"', 'Text and appearance', 'From Today or the Reader'),
    thumb(1, R3, 'screen="settings"', 'Settings'),
    thumb(2, R3, 'screen="settings" reminder="pending" sheet="time"', 'Reminder time'),
    thumb(3, R3, 'screen="settings" reminder="pending" sheet="pre"', 'Why we ask'),
    thumb(4, R3, 'screen="settings" reminder="pending" sheet="alert"', 'Android permission'),
    thumb(5, R3, 'screen="settings" reminder="on"', 'Reminder on'),
    thumb(4, R2, 'screen="settings" reminder="denied"', 'Reminder stays off', 'A message says how to allow it'),
    harrow(*hx(0), R1 + mid, 'Begin'),
    harrow(*hx(1), R1 + mid - 40, 'Past'),
    harrow(*hx(1)[::-1], R1 + mid + 40, 'Today', True),
    harrow(*hx(2), R1 + mid - 40, 'Tap a day'),
    harrow(*hx(2)[::-1], R1 + mid + 40, 'Swipe back', True),
    harrow(*hx(3), R1 + mid, 'Share'),
    harrow(*hx(4), R1 + mid, 'Share'),
    varrow(mx(2), R1 + TH + 48, R2 - 12, 'Calendar'),
    varrow(mx(3), R1 + TH + 48, R2 - 12, 'Aa'),
    varrow(mx(1), R1 + TH + 48, R3 - 12, 'Settings'),
    varrow(mx(4), R3 - 12, R2 + TH + 64, "Don't allow"),
    harrow(*hx(1), R3 + mid, 'Switch on'),
    harrow(*hx(2), R3 + mid, 'OK'),
    harrow(*hx(3), R3 + mid, 'Continue'),
    harrow(*hx(4), R3 + mid, 'Allow'),
]
FW, FH = cx(5) + TW + 64, R3 + TH + 90
open(f'{OUT}/Android-FlowMap.dc.html', 'w').write(page('Android: Flow map', FW, FH, f'<div style="position: relative; width: {FW}px; height: {FH}px; background: {BG}; overflow: hidden">{"".join(parts)}</div>'))
add('Android-FlowMap.dc.html', 'Android: Flow map', FW, FH)

# ---------- Screens ----------
board('Android-Today.dc.html', 'Today', '1 · Today',
    "The same page as on iPhone: title and key verse first, then the Pastor's message. Space and thin lines do the work, with no cards or boxes.", [
    ('screen="today"', 'Light.', 'The bar at the bottom sits flat on the page. A soft sage pill marks where you are.'),
    ('screen="today" dark="true"', 'Dark.', 'The same page for evening reading. Soft text on charcoal, never pure black.'),
    ('screen="today" scroll="620" bars="min"', 'While reading.', 'Scroll down and both bars slide away, so only the words remain. Scroll up a little and they return.'),
])
board('Android-Prayer.dc.html', 'Prayer and blessing', '2 · Prayer and blessing',
    "The close of each devotional. Each prayer point stands on its own with room to pause, then the blessing and the Pastor's name.", [
    ('screen="today" scroll="prayer" bars="min"', 'Light.', 'One prayer point at a time, centred, with space to stop and pray.'),
    ('screen="today" scroll="prayer" bars="min" dark="true"', 'Dark.', 'The same prayer section at night.'),
    ('screen="today" scroll="99999"', 'The blessing.', "Set apart in italics, signed by Pastor Bod of God's Embassy."),
])
board('Android-Past.dc.html', 'Past devotionals', '3 · Past devotionals',
    'Like the contents page of a book: newest first, grouped by month. Tap any day to read it. Titles before 18 December are placeholders.', [
    ('screen="past"', 'Light.', 'Date on the left, title in the reading font, and the key verse reference beneath.'),
    ('screen="past" dark="true"', 'Dark.', 'Thin lines between days instead of cards.'),
    ('screen="past" scroll="239"', 'Scrolled.', 'The large title folds into a small bar at the top, so more days fit on the screen.'),
    ('screen="past" sheet="month"', 'Choose a date.', 'The calendar slides up from the bottom. Every date up to today can be read offline.'),
])
board('Android-Reader.dc.html', 'Reader', '4 · Reading',
    'Any past day opens in the same layout as Today. Go back with the arrow, or with Android\'s own swipe from the edge of the screen.', [
    ('screen="reader" date="18" from="past"', 'Default size.', 'The arrow at the top left goes back. Aa and Share sit at the top right.'),
    ('screen="reader" date="18" from="past" dark="true" scroll="900" bars="min"', 'While reading, dark.', 'Both bars are hidden, so the words fill the screen.'),
    ('screen="reader" date="17" from="past" peek="1"', 'Swiping back.', 'Partway through the swipe, the page shrinks and the Past list shows behind it. Let go to return, or slide back to stay.'),
    ('screen="reader" date="18" from="past" textStep="5" dark="true"', 'Largest size, dark.', 'The biggest of the five sizes. Nothing is cut off; the page simply gets longer.'),
])
board('Android-TextSize.dc.html', 'Text and appearance', '5 · Text and appearance',
    "Tap Aa to change the text size, line spacing and light or dark. Selah also follows the phone's own font size, up to twice the normal size.", [
    ('screen="reader" date="18" from="past" sheet="aa"', 'Light.', 'Five sizes in one row, with a tick on the one in use and a preview line below.'),
    ('screen="reader" date="18" from="past" sheet="aa" dark="true"', 'Dark.', "The same choices at night. System follows the phone's own setting."),
    ('screen="reader" date="18" from="past" sheet="aa" textStep="4" spacing="airy"', 'Larger and airier.', 'Large text with Airy spacing, for anyone who wants more room between lines.'),
    ('screen="reader" date="18" from="past" fontScale="2"', "Phone's font at 200%.", "If someone has set their whole phone to its largest text, Selah grows with it."),
    ('screen="reader" date="18" from="past" fontScale="2" sheet="aa"', 'The same, in Aa.', 'The choices stack into a list, so every word still fits.'),
])
board('Android-Settings.dc.html', 'Settings', '6 · Settings',
    'A plain list with thin lines, no boxes. Reading choices, the daily reminder and a little about the app. No accounts or sign-in.', [
    ('screen="settings" reminder="on"', 'Light.', 'Each current choice sits under its name, as in Android\'s own settings.'),
    ('screen="settings" reminder="on" dark="true"', 'Dark.', 'The same list at night.'),
    ('screen="settings" reminder="pending" sheet="time"', 'Choosing a time.', "Turning the reminder on opens Android's familiar clock, in Selah's colours."),
    ('screen="settings" reminder="pending" sheet="time" dark="true"', 'Choosing a time, dark.', 'Tap the hour, then the minutes, then OK.'),
])
board('Android-Share.dc.html', 'Share', '7 · Sharing',
    "Share shows exactly what people will receive first: a calm square card with the key verse. Then Android's own share sheet opens.", [
    ('screen="today" sheet="sharePreview"', 'Preview.', 'The key verse in italics on stone-coloured paper, signed Selah.'),
    ('screen="today" sheet="sharePreview" dark="true"', 'Preview, dark.', 'The card stays light in both modes, so it looks the same wherever it is sent.'),
    ('screen="today" sheet="shareSheet"', 'Android share sheet.', 'Messages, Mail and more. This part belongs to the phone; no real contacts are shown.'),
])
board('Android-Reminder.dc.html', 'Reminder permission', '8 · Daily reminder',
    'We explain the reminder before Android asks for permission. If someone says no, nothing breaks: the reminder stays off and we say how to allow it.', [
    ('screen="settings" reminder="pending" sheet="pre"', 'Why we ask.', 'One short message in plain words, with Continue or Not now.'),
    ('screen="settings" reminder="pending" sheet="alert"', "Android's question.", "The phone's own permission box. Allow turns the reminder on."),
    ('screen="settings" reminder="denied"', 'If refused.', 'The switch stays off, and a message at the bottom says how to allow it later.'),
])
board('Android-States.dc.html', 'First open and other states', '9 · First open and problems',
    'The welcome shown once, and what the app says when there is no connection, no devotional yet, or a problem getting new ones.', [
    ('screen="welcome"', 'Welcome.', "Shown once. One line and one button; today's devotional is ready behind it."),
    ('screen="welcome" dark="true"', 'Welcome, dark.', 'The same first screen at night.'),
    ('screen="today" state="offline"', 'Offline.', 'A quiet line at the top. Saved devotionals still open.'),
    ('screen="today" state="empty"', 'Not published yet.', "If today's devotional isn't out yet, yesterday's is one tap away."),
    ('screen="today" state="error"', 'Problem syncing.', 'A plain message and a Try again button. Nothing saved is lost.'),
])

# ---------- Compare ----------
TAG = f"font-family: {UI}; font-size: 13px; line-height: 18px; font-weight: 500; letter-spacing: 0.16em; color: {SUB}"
def pair(title, ip, an, differs, why):
    return f'''<section style="width: 854px; display: flex; flex-direction: column; gap: 24px">
<h3 style="margin: 0; font-family: {READ}; font-size: 30px; line-height: 36px; font-weight: 400; color: {INK}">{title}</h3>
<div style="display: flex; gap: 40px; align-items: flex-start">
<div style="display: flex; flex-direction: column; gap: 22px"><span style="{TAG}">IPHONE</span>{iframe(ip)}</div>
<div style="display: flex; flex-direction: column; gap: 22px"><span style="{TAG}">ANDROID</span>{frame(an)}</div>
</div>
<div style="margin-top: 12px; display: flex; flex-direction: column; gap: 8px; font-family: {UI}; font-size: 16px; line-height: 24px; color: {CAP}"><p style="margin: 0"><b style="font-weight: 600; color: {INK}">What differs.</b> {differs}</p><p style="margin: 0"><b style="font-weight: 600; color: {INK}">Why.</b> {why}</p></div>
</section>'''
CW, CH = 2882, 1430
compare = f'''<div style="width: {CW}px; height: {CH}px; box-sizing: border-box; padding: 64px; background: {BG}; display: flex; flex-direction: column; gap: 44px">
{header('10 · iPhone and Android, side by side', 'The words, order and colours are the same on both. Only the parts that belong to the phone change, so each version feels natural to the person holding it.')}
<div style="display: flex; gap: 96px; align-items: flex-start">
{pair('Today', 'screen="today"', 'screen="today"', 'iPhone floats rounded glass buttons and a glass bar over the page. Android lays a flat bar along the bottom, with a sage pill on the current tab.', "Each follows its own phone's habits. The page between the bars is the same.")}
{pair('Reader', 'screen="reader" date="18" from="past"', 'screen="reader" date="18" from="past"', "iPhone has a round Back button, and its bar shrinks as you read. Android has an arrow and the phone's own back swipe, and both bars hide. Reading text is 18 on iPhone and 17 on Android.", 'People go back the way their phone taught them. Android text usually runs one size smaller.')}
{pair('Settings', 'screen="settings" reminder="on"', 'screen="settings" reminder="on"', "iPhone puts each choice on the right with a small arrow, and uses a scrolling time wheel. Android puts the choice under its name, and uses a clock face.", "Both match the phone's own Settings app, so nothing needs explaining.")}
</div>
</div>'''
open(f'{OUT}/Android-Compare.dc.html', 'w').write(page('iPhone and Android compared', CW, CH, compare))
add('Android-Compare.dc.html', 'iPhone and Android compared', CW, CH)

# ---------- Token changes ----------
def sw(h):
    return f'<span style="display: inline-flex; align-items: center; gap: 8px; margin-right: 14px"><span style="flex: 0 0 auto; width: 18px; height: 18px; border-radius: 4px; background: {h}; box-shadow: inset 0 0 0 1px rgba(36,34,31,0.2)"></span>{h}</span>'
ROWS = [
    ('Reading text', '18 pt, line 1.6', '17 sp, line 1.6', 'Android reading text usually runs one smaller.'),
    ('Text size steps', '16, 17, 18, 20, 23', '15, 16, 17, 19, 22', 'The same five steps, each one smaller.'),
    ('Key verse, prayer, blessing', '20 pt', '19 sp', 'Still the reading size plus 2.'),
    ('Smallest labels', '10 pt (weekdays, tabs)', '11 sp weekdays, 12 sp tabs', "Material's smallest label is 11, and 12 for the bottom bar."),
    ('Small bar title', '17 pt', '22 sp', 'Material size for a small top bar.'),
    ('Outline', sw('#8E8A82') + sw('#6A675F'), sw('#7E7A72') + sw('#73706A'), 'Buttons in a row and the clock sit on the sheet colour, where the iPhone value falls just under 3:1. Now 3.5:1 light, 3.3:1 dark.'),
    ('Selected tint', 'Sage at 11% light, 16% dark', sw('#D0D9CE') + sw('#36423A'), 'A solid sage for the pill and chosen buttons. Icons on it are 4.8:1 light, 5.0:1 dark.'),
    ('Touch targets', '44 by 44 pt', '48 by 48 dp', 'Material minimum.'),
    ('Settings rows', '56 pt, value on the right', '72 dp, value underneath', 'Material two-line list row.'),
    ('Bars', 'Floating glass', 'Flat, page colour, one hairline', 'No tinted bar, so the page stays quiet.'),
    ('Sheets', '40 pt corners, Close button', '28 dp top corners, drag handle', 'Material bottom sheet. Same sheet colour.'),
    ('Message bar (new)', 'None', sw('#2E2C28') + sw('#E7E3DC'), 'Used once, if notifications are refused. The colours swap in dark.'),
]
rows = ''.join(f'<tr><th scope="row" style="font-weight: 600; color: {INK}">{a}</th><td>{b}</td><td style="font-weight: 500; color: {INK}">{c}</td><td style="color: {SUB}">{d}</td></tr>' for a, b, c, d in ROWS)
THS = f'font-size: 11px; font-weight: 500; letter-spacing: 0.14em; color: {SUB}'
def ul(items):
    return '<ul style="margin: 0; padding-left: 20px; display: flex; flex-direction: column; gap: 8px">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
H3 = f'margin: 0 0 12px; font-family: {READ}; font-size: 26px; line-height: 32px; font-weight: 400; color: {INK}'
XH = 1175
tokens = f'''<div style="width: 1440px; height: {XH}px; box-sizing: border-box; padding: 64px; background: {BG}; display: flex; flex-direction: column; gap: 40px">
{header('What changed for Android', 'Everything not listed here is the same as iPhone: every other colour, both fonts, the title sizes, 24 side margins, 12 corners on buttons, the slow 220 ms fades and the gold dot.')}
<table class="atk" style="width: 100%; font-family: {UI}; font-size: 14px; line-height: 20px; color: {CAP}">
<thead><tr><th scope="col" style="width: 18%; {THS}">TOKEN</th><th scope="col" style="width: 23%; {THS}">IPHONE</th><th scope="col" style="width: 25%; {THS}">ANDROID</th><th scope="col" style="width: 34%; {THS}">WHY</th></tr></thead>
<tbody>{rows}</tbody></table>
<div style="display: flex; gap: 48px; font-family: {UI}; font-size: 15px; line-height: 23px; color: {CAP}">
<section style="flex: 1.15"><h3 style="{H3}">Assumptions</h3>{ul([
    'The reminder keeps the iPhone order: choose the time, see why we ask, then the phone asks.',
    'The back swipe from Past or Settings goes to Today.',
    'The two bars should stay put when a screen reader is on.',
    'At very large phone fonts, the title in the small top bar grows less, because the full title is on the page.',
])}</section>
<section style="flex: 1"><h3 style="{H3}">Stand-ins</h3>{ul([
    "The status bar, permission box and share sheet are drawn copies. The real ones come from the phone, in the phone's own colours.",
    'Icons are Material Symbols, outlined and thin (open source, Apache 2.0).',
    "Wallpaper colours are not used. The theme's palette stays fixed.",
])}</section>
<section style="flex: 0.8"><h3 style="{H3}">Not built yet</h3>{ul([
    'Lock-screen notification and app icon.',
    'Tablets, foldables and landscape.',
    'Dragging the clock hand (tapping works).',
])}</section>
</div>
</div>'''
CSS = '.atk{border-collapse:separate;border-spacing:0;overflow:clip}.atk th,.atk td{text-align:left;padding:12px 16px 12px 0;border-bottom:1px solid #CFCBC2;vertical-align:top}.atk thead th{padding-top:0}.atk tbody tr:last-child td,.atk tbody tr:last-child th{border-bottom:0}'
open(f'{OUT}/Android-Tokens.dc.html', 'w').write(page('What changed for Android', 1440, XH, tokens, CSS))
add('Android-Tokens.dc.html', 'What changed for Android', 1440, XH)

# ---------- layout ----------
order = ['Android-Main.dc.html', 'AndroidPrototype.dc.html', 'Android-FlowMap.dc.html'] + [f'Android-{n}.dc.html' for n in ['Today', 'Prayer', 'Past', 'Reader', 'TextSize', 'Settings', 'Share', 'Reminder', 'States', 'Compare', 'Tokens']]
out, y = {}, 915 + 120
for f in order:
    e = entries[f]
    if f == 'Android-Main.dc.html': xy = (0, 0)
    elif f == 'AndroidPrototype.dc.html': xy = (1520, 0)
    else: xy = (0, y); y += e['h'] + 120
    out[f] = {'x': xy[0], 'y': xy[1], 'w': e['w'], 'h': e['h'], 'title': e['title'], **{k: e[k] for k in ('is_interactive', 'radius') if k in e}, 'page': 'android'}
# boards.py has already written the iPhone half of canvas.json; add the Android page to it
c = json.load(open(f'{OUT}/canvas.json'))
boards = {k: dict(v, page='ios') for k, v in c['boards'].items() if not k.startswith('Android')}
boards.update(out)
c.update(pages=[{'id': 'ios', 'name': 'iOS'}, {'id': 'android', 'name': 'Android'}], boards=boards, order=list(boards))
json.dump(c, open(f'{OUT}/canvas.json', 'w'), indent=1, ensure_ascii=False)
print(len(out), y)
