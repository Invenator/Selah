#!/usr/bin/env python3
# Generates the presentation boards and canvas.json for the Quiet Sanctuary canvas.
import json, sys
OUT = sys.argv[1]

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin="">\n'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,300;0,6..72,400;0,6..72,500;1,6..72,300;1,6..72,400&amp;family=Poppins:wght@400;500;600&amp;display=swap">')
READ = "'Newsreader', Georgia, serif"
UI = "'Poppins', system-ui, sans-serif"
BG = '#E6E3DC'
INK = '#24221F'
SUB = '#4F4B44'
CAP = '#3E3B35'

def page(title, w, h, inner, extra_css=''):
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
{extra_css}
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
    return f'<dc-import name="Prototype" {props} hint-size="402px,874px"></dc-import>'

def phone(props, lead, cap):
    return f'''<figure style="margin: 0; width: 402px; display: flex; flex-direction: column; gap: 28px">
<div style="width: 402px; height: 874px; border-radius: 56px; overflow: hidden; box-shadow: 0 0 0 10px #1C1B19, 0 28px 60px rgba(28,27,25,0.24)">
{imp(props)}
</div>
<figcaption style="font-family: {UI}; font-size: 15px; line-height: 22px; color: {CAP}"><b style="font-weight: 600; color: {INK}">{lead}</b> {cap}</figcaption>
</figure>'''

H = 1260
def board(fname, title, heading, desc, phones):
    n = len(phones)
    w = 128 + n * 402 + (n - 1) * 64
    inner = f'''<div style="width: {w}px; height: {H}px; box-sizing: border-box; padding: 64px; background: {BG}; display: flex; flex-direction: column; gap: 48px">
<header style="display: flex; flex-direction: column; gap: 10px">
<h2 style="margin: 0; font-family: {READ}; font-size: 44px; line-height: 50px; font-weight: 300; letter-spacing: -0.01em; color: {INK}">{heading}</h2>
<p style="margin: 0; max-width: 920px; font-family: {UI}; font-size: 17px; line-height: 26px; color: {SUB}">{desc}</p>
</header>
<div style="display: flex; gap: 64px; align-items: flex-start">
{chr(10).join(phone(*p) for p in phones)}
</div>
</div>'''
    open(f'{OUT}/{fname}', 'w').write(page(title, w, H, inner))
    return w, H

boards = []  # (file, title, w, h, extra)

# ---------- Cover ----------
def mini(props):
    return f'<div style="width: 314px; height: 682px; border-radius: 44px; overflow: hidden; box-shadow: 0 0 0 8px #1C1B19, 0 30px 70px rgba(28,27,25,0.28)"><div style="width: 402px; height: 874px; transform: scale(0.78); transform-origin: 0 0">{imp(props)}</div></div>'

cover = f'''<div style="position: relative; width: 1440px; height: 874px; box-sizing: border-box; padding: 88px 96px; background: #F3F1EC; display: flex; gap: 72px; align-items: center; overflow: hidden">
<div style="flex: 1; min-width: 0; display: flex; flex-direction: column">
<span style="display: inline-flex; align-items: flex-start; gap: 4px"><span style="font-family: {READ}; font-size: 30px; line-height: 34px; color: {INK}">Selah</span><span aria-hidden="true" style="width: 7px; height: 7px; border-radius: 4px; margin-top: 7px; background: #FFD700"></span></span>
<p style="margin: 40px 0 0; font-family: {UI}; font-size: 13px; line-height: 18px; font-weight: 500; letter-spacing: 0.2em; color: #66625B">THEME 2 OF 3 · iOS</p>
<h1 style="margin: 14px 0 0; font-family: {READ}; font-size: 104px; line-height: 108px; font-weight: 300; letter-spacing: -0.02em; color: {INK}">Quiet Sanctuary</h1>
<p style="margin: 28px 0 0; max-width: 560px; font-family: {READ}; font-size: 21px; line-height: 34px; color: #3A3732">A still place to read, like a well-made prayer book. Stone-coloured paper, a gentle serif, almost no colour and no boxes. The screen steps back so the Pastor's words come forward.</p>
<div style="margin-top: 36px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px 32px; max-width: 600px; font-family: {UI}; font-size: 15px; line-height: 22px; color: #4F4B44">
<span>1 · Today</span><span>6 · Settings</span>
<span>2 · Prayer and blessing</span><span>7 · Sharing</span>
<span>3 · Past devotionals</span><span>8 · Daily reminder</span>
<span>4 · Reading and text size</span><span>9 · First open and problems</span>
<span>5 · Text and appearance</span><span>Flow map and colours</span>
</div>
<p style="margin: 40px 0 0; max-width: 580px; font-family: {UI}; font-size: 13px; line-height: 20px; color: #66625B">Mockups, not the finished app. The 18 December devotional is real; earlier titles are placeholders. "Selah" is a text placeholder until we have the church's logo.</p>
</div>
<div style="flex: 0 0 auto; display: flex; gap: 36px; align-items: flex-start">
<div style="margin-top: 60px">{mini('screen="today"')}</div>
<div>{mini('screen="today" dark="true"')}</div>
</div>
</div>'''
open(f'{OUT}/Main.dc.html', 'w').write(page('Selah, Quiet Sanctuary, iOS: cover', 1440, 874, cover))

# ---------- Flow map ----------
TW, TH = 161, 350
def cx(i): return 64 + i * 257
R1, R2, R3 = 220, 780, 1340
ARROW = '#5A5650'
aid = [0]
def harrow(x1, x2, y, label, ly=None):
    aid[0] += 1
    left, right = min(x1, x2), max(x1, x2)
    w = right - left
    path = f'M 0 4 L {w - 4} 4' if x2 > x1 else f'M {w} 4 L 4 4'
    s = (f'<svg role="img" aria-label="{label}" width="{w}" height="8" viewBox="0 0 {w} 8" style="position: absolute; left: {left}px; top: {y - 4}px; overflow: visible; fill: none; stroke: {ARROW}; stroke-width: 1.5; stroke-linecap: round">'
         f'<defs><marker id="m{aid[0]}" orient="auto" markerWidth="6" markerHeight="6" refX="2" refY="2.5" overflow="visible"><path d="M0 0 L5 2.5 L0 5 Z" fill="{ARROW}" stroke="none"/></marker></defs>'
         f'<path d="{path}" marker-end="url(#m{aid[0]})"/></svg>')
    ly = y - 26 if ly is None else ly
    s += f'<div style="position: absolute; left: {left - 10}px; top: {ly}px; width: {w + 20}px; text-align: center; font-family: {UI}; font-size: 12px; line-height: 16px; color: {SUB}">{label}</div>'
    return s

def varrow(x, y1, y2, label):
    aid[0] += 1
    h = y2 - y1
    s = (f'<svg role="img" aria-label="{label}" width="8" height="{h}" viewBox="0 0 8 {h}" style="position: absolute; left: {x - 4}px; top: {y1}px; overflow: visible; fill: none; stroke: {ARROW}; stroke-width: 1.5; stroke-linecap: round">'
         f'<defs><marker id="m{aid[0]}" orient="auto" markerWidth="6" markerHeight="6" refX="2" refY="2.5" overflow="visible"><path d="M0 0 L5 2.5 L0 5 Z" fill="{ARROW}" stroke="none"/></marker></defs>'
         f'<path d="M 4 0 L 4 {h - 4}" marker-end="url(#m{aid[0]})"/></svg>')
    s += f'<div style="position: absolute; left: {x + 10}px; top: {y1 + h // 2 - 9}px; width: 110px; font-family: {UI}; font-size: 12px; line-height: 16px; color: {SUB}">{label}</div>'
    return s

def thumb(i, y, props, label, note=''):
    x = cx(i)
    s = (f'<div style="position: absolute; left: {x}px; top: {y}px; width: {TW}px; height: {TH}px; border-radius: 24px; overflow: hidden; box-shadow: 0 0 0 4px #1C1B19, 0 12px 28px rgba(28,27,25,0.2)">'
         f'<div style="width: 402px; height: 874px; transform: scale(0.4); transform-origin: 0 0">{imp(props)}</div></div>'
         f'<div style="position: absolute; left: {x - 20}px; top: {y + TH + 14}px; width: {TW + 40}px; text-align: center; font-family: {READ}; font-size: 17px; line-height: 22px; color: {INK}">{label}</div>')
    if note:
        s += f'<div style="position: absolute; left: {x - 20}px; top: {y + TH + 38}px; width: {TW + 40}px; text-align: center; font-family: {UI}; font-size: 12px; line-height: 16px; color: {SUB}">{note}</div>'
    return s

parts = [
    f'<h2 style="position: absolute; left: 64px; top: 56px; margin: 0; font-family: {READ}; font-size: 44px; line-height: 50px; font-weight: 300; color: {INK}">Flow map</h2>',
    f'<p style="position: absolute; left: 64px; top: 116px; margin: 0; width: 1100px; font-family: {UI}; font-size: 17px; line-height: 26px; color: {SUB}">How the screens connect. Today, Past and Settings are the three tabs at the bottom, so you can move between them from anywhere.</p>',
    thumb(0, R1, 'screen="welcome"', 'First open', 'Shown once'),
    thumb(1, R1, 'screen="today"', 'Today'),
    thumb(2, R1, 'screen="past"', 'Past'),
    thumb(3, R1, 'screen="reader" date="17" from="past"', 'Reader'),
    thumb(4, R1, 'screen="today" sheet="sharePreview"', 'Share preview'),
    thumb(5, R1, 'screen="today" sheet="shareSheet"', 'iPhone share sheet'),
    thumb(2, R2, 'screen="past" sheet="month"', 'Choose a date', 'A date opens in the Reader'),
    thumb(3, R2, 'screen="reader" date="18" from="past" sheet="aa"', 'Text and appearance', 'From Today or the Reader'),
    thumb(1, R3, 'screen="settings"', 'Settings'),
    thumb(2, R3, 'screen="settings" reminder="pending" wheel="true" scroll="190"', 'Reminder time'),
    thumb(3, R3, 'screen="settings" reminder="pending" wheel="true" sheet="pre"', 'Why we ask'),
    thumb(4, R3, 'screen="settings" reminder="pending" sheet="alert"', 'iPhone permission'),
    thumb(5, R3, 'screen="settings" reminder="on"', 'Reminder on', 'Refuse: it stays off, with a note'),
]
def hx(i): return cx(i) + TW + 10, cx(i + 1) - 10
mid = TH // 2
parts += [
    harrow(*hx(0), R1 + mid, 'Begin'),
    harrow(*hx(1), R1 + mid - 40, 'Past tab'),
    harrow(hx(1)[1], hx(1)[0], R1 + mid + 40, 'Today tab', R1 + mid + 50),
    harrow(*hx(2), R1 + mid, 'Tap a day'),
    harrow(*hx(3), R1 + mid, 'Share'),
    harrow(*hx(4), R1 + mid, 'Share'),
    varrow(cx(2) + TW // 2, R1 + TH + 48, R2 - 12, 'Calendar'),
    varrow(cx(3) + TW // 2, R1 + TH + 48, R2 - 12, 'Aa'),
    varrow(cx(1) + TW // 2, R1 + TH + 48, R3 - 12, 'Settings tab'),
    harrow(*hx(1), R3 + mid, 'Switch on'),
    harrow(*hx(2), R3 + mid, 'Set reminder'),
    harrow(*hx(3), R3 + mid, 'Continue'),
    harrow(*hx(4), R3 + mid, 'Allow'),
]
FW, FH = 1840, 1820
flow = f'<div style="position: relative; width: {FW}px; height: {FH}px; background: {BG}; overflow: hidden">{"".join(parts)}</div>'
open(f'{OUT}/FlowMap.dc.html', 'w').write(page('Flow map', FW, FH, flow))

# ---------- Screen boards ----------
B = []
B.append(('Today.dc.html', 'Today', board('Today.dc.html', 'Today', '1 · Today',
    "What everyone sees on opening the app. The title and key verse come first, then the Pastor's message. No cards or boxes: space and thin lines do the work.", [
    ('screen="today"', 'Light.', "Selah with the church's gold dot, the date and this week. Today is marked by a small green dot."),
    ('screen="today" dark="true"', 'Dark.', 'The same page for evening reading. Soft text on charcoal, never pure black.'),
    ('screen="today" scroll="1400"', 'Further down.', "The Pastor's message in an easy serif, then the day's readings as one quiet line."),
])))
B.append(('Prayer.dc.html', 'Prayer and blessing', board('Prayer.dc.html', 'Prayer and blessing', '2 · Prayer and blessing',
    'The close of each devotional. Each prayer point stands on its own with room to pause, then the blessing and the Pastor\'s name.', [
    ('screen="today" scroll="prayer"', 'Light.', 'One prayer point at a time, centred, with space to stop and pray.'),
    ('screen="today" scroll="prayer" dark="true"', 'Dark.', 'The same prayer section at night.'),
    ('screen="today" scroll="99999"', 'The blessing.', 'Set apart in italics, signed by Pastor Bod of God\'s Embassy.'),
])))
B.append(('Past.dc.html', 'Past devotionals', board('Past.dc.html', 'Past devotionals', '3 · Past devotionals',
    'Like the contents page of a book: newest first, grouped by month. Tap any day to read it. Titles before 18 December are placeholders.', [
    ('screen="past"', 'Light.', 'Date on the left, title in the reading font, and the key verse reference beneath.'),
    ('screen="past" dark="true"', 'Dark.', 'Thin lines between days instead of cards.'),
    ('screen="past" sheet="month"', 'Choose a date.', 'The calendar button opens the month. Every date up to today can be read offline.'),
])))
B.append(('Reader.dc.html', 'Reader and text size', board('Reader.dc.html', 'Reader and text size', '4 · Reading and text size',
    'Any past day opens in the same layout as Today. While you read, the tab bar shrinks away; scroll up a little and it comes back.', [
    ('screen="reader" date="18" from="past"', 'Default size.', 'Opened from Past, with Back at the top left. Aa and Share sit at the top right.'),
    ('screen="reader" date="18" from="past" textStep="5"', 'Largest size.', 'The biggest of five sizes. Nothing is cut off; the page simply gets longer.'),
    ('screen="reader" date="18" from="past" dark="true" scroll="1500" tabs="min"', 'While reading.', 'The tab bar shrinks to one small button, so only the words remain.'),
    ('screen="reader" date="18" from="past" textStep="5" dark="true"', 'Largest, dark.', 'Large text at night, still calm and easy to read.'),
])))
B.append(('TextSize.dc.html', 'Text and appearance', board('TextSize.dc.html', 'Text and appearance', '5 · Text and appearance',
    'Tap Aa to change the text size, line spacing and light or dark. The page behind changes as you tap, with a gentle fade.', [
    ('screen="reader" date="18" from="past" sheet="aa"', 'Light.', 'Five text sizes between a small and a large A, with a preview line.'),
    ('screen="reader" date="18" from="past" sheet="aa" dark="true"', 'Dark.', 'The same choices at night. System follows the phone\'s own setting.'),
    ('screen="reader" date="18" from="past" sheet="aa" textStep="4" spacing="airy"', 'Larger and airier.', 'Large text with Airy spacing, for anyone who wants more room between lines.'),
])))
B.append(('Settings.dc.html', 'Settings', board('Settings.dc.html', 'Settings', '6 · Settings',
    'A plain list with thin lines, no boxes. Reading choices, the daily reminder and a little about the app. No accounts or sign-in.', [
    ('screen="settings" reminder="on"', 'Light.', 'Current choices sit on the right in grey. The reminder is on for 7:00 AM.'),
    ('screen="settings" reminder="on" dark="true"', 'Dark.', 'The same list at night.'),
    ('screen="settings" reminder="pending" wheel="true" scroll="190"', 'Choosing a time.', 'Turning the reminder on shows the time wheel first, then one button to set it.'),
])))
B.append(('Share.dc.html', 'Share', board('Share.dc.html', 'Share', '7 · Sharing',
    'Share shows exactly what people will receive first: a calm square card with the key verse. Then the iPhone\'s own share sheet opens.', [
    ('screen="today" sheet="sharePreview"', 'Preview.', 'The key verse in italics on stone-coloured paper, signed Selah.'),
    ('screen="today" sheet="sharePreview" dark="true"', 'Preview, dark.', 'The card stays light in both modes, so it looks the same wherever it is sent.'),
    ('screen="today" sheet="shareSheet"', 'iPhone share sheet.', 'Messages, Mail and more. This part belongs to the iPhone; no real contacts are shown.'),
])))
B.append(('Reminder.dc.html', 'Reminder permission', board('Reminder.dc.html', 'Reminder permission', '8 · Daily reminder',
    'We explain the reminder before the iPhone asks for permission. If someone says no, nothing breaks: the reminder stays off and we say how to allow it.', [
    ('screen="settings" reminder="pending" wheel="true" sheet="pre"', 'Why we ask.', 'One short page in plain words, with Continue or Not now.'),
    ('screen="settings" reminder="pending" sheet="alert"', "The iPhone's question.", "The phone's own permission box. Allow turns the reminder on."),
    ('screen="settings" reminder="denied"', 'If refused.', 'The switch stays off, and a short note says where to allow notifications.'),
])))
B.append(('States.dc.html', 'First open and other states', board('States.dc.html', 'First open and other states', '9 · First open and problems',
    'The welcome shown once, and what the app says when there is no connection, no devotional yet, or a problem getting new ones.', [
    ('screen="welcome"', 'Welcome.', 'Shown once. One line and one button; today\'s devotional is ready behind it.'),
    ('screen="welcome" dark="true"', 'Welcome, dark.', 'The same first screen at night.'),
    ('screen="today" state="offline"', 'Offline.', 'A quiet line at the top. Saved devotionals still open.'),
    ('screen="today" state="empty"', 'Not published yet.', "If today's devotional isn't out yet, yesterday's is one tap away."),
    ('screen="today" state="error"', 'Problem syncing.', 'A plain message and a Try again button. Nothing saved is lost.'),
])))

# ---------- Tokens ----------
def sw(hexv, ratio=''):
    return (f'<span style="display: flex; align-items: center; gap: 10px"><span style="flex: 0 0 auto; width: 22px; height: 22px; border-radius: 4px; background: {hexv}; box-shadow: inset 0 0 0 1px rgba(36,34,31,0.16)"></span>'
            f'<span style="font-family: ui-monospace, Menlo, monospace; font-size: 13px; color: {INK}">{hexv}</span><span style="font-size: 13px; color: {SUB}">{ratio}</span></span>')
COLS = [
    ('Background', '#F3F1EC', '', '#151514', '', 'Page, behind everything'),
    ('Surface', '#EAE7E0', '', '#1F1F1D', '', 'Sheets only'),
    ('Text', '#24221F', '14.1:1', '#E7E3DC', '14.3:1', 'Titles and reading'),
    ('Muted', '#66625B', '5.4:1', '#A29E96', '6.9:1', 'Dates, labels, values'),
    ('Accent (sage)', '#4A5E50', '6.2:1', '#A3B8A7', '8.7:1', 'Today, selected states, buttons'),
    ('Outline', '#8E8A82', '3.05:1', '#6A675F', '3.2:1', 'Control edges, size track'),
    ('Hairline', '#D8D4CB', '', '#2E2D2A', '', 'Dividers (decoration only)'),
    ('Text on accent', '#F3F1EC', '6.2:1', '#151514', '8.7:1', 'Button labels'),
    ('Gold dot', '#FFD700', 'decor', '#FFD700', 'decor', 'Beside the Selah wordmark only'),
]
crow = ''.join(f'<tr><th scope="row" style="font-weight: 600; color: {INK}">{a}</th><td>{sw(b, c)}</td><td>{sw(d, e)}</td><td style="color: {SUB}">{f}</td></tr>' for a, b, c, d, e, f in COLS)
TYPE = [
    ('Large title', 'Newsreader 300', '36 / 42', 'Past, Settings'),
    ('Devotional title', 'Newsreader 300', '32 / 38', 'Grows 28 to 38 with text size'),
    ('Key verse, prayer, blessing', 'Newsreader 400, italic for verse', '20 / 30', 'Key verse centred like an epigraph'),
    ('Reading body', 'Newsreader 400', '18 / 29', 'Sizes 16, 17, 18, 20, 23. Airy: 1.8'),
    ('Settings rows', 'Newsreader 400', '18 / 24', 'Values in Poppins 14, muted'),
    ('Section labels', 'Poppins 500', '11, capitals', 'Letter spacing 0.16em'),
    ('Dates, notes', 'Poppins 400', '12 to 14', ''),
    ('Buttons, tabs', 'Poppins 500', '15 to 16; tabs 10', ''),
    ('Wordmark', 'Newsreader 400', '24', 'Gold dot, 6 pt'),
]
trow = ''.join(f'<tr><th scope="row" style="font-weight: 600; color: {INK}">{a}</th><td>{b}</td><td>{c}</td><td style="color: {SUB}">{d}</td></tr>' for a, b, c, d in TYPE)
def ul(items):
    return '<ul style="margin: 0; padding-left: 20px; display: flex; flex-direction: column; gap: 8px">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'
H3 = f'margin: 0 0 12px; font-family: {READ}; font-size: 26px; line-height: 32px; font-weight: 400; color: {INK}'
TH = f'font-size: 11px; font-weight: 500; letter-spacing: 0.14em; color: {SUB}'
tokens_inner = f'''<div style="width: 1440px; height: 1550px; box-sizing: border-box; padding: 64px; background: {BG}; display: flex; flex-direction: column; gap: 40px">
<header style="display: flex; flex-direction: column; gap: 10px">
<h2 style="margin: 0; font-family: {READ}; font-size: 44px; line-height: 50px; font-weight: 300; color: {INK}">Colours, type and notes</h2>
<p style="margin: 0; font-family: {UI}; font-size: 17px; line-height: 26px; color: {SUB}">The values both apps would build from if the Pastor picks Quiet Sanctuary. Final values: none of the proposed colours needed changing.</p>
</header>
<div style="display: flex; gap: 56px; align-items: flex-start">
<div style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 36px">
<section><h3 style="{H3}">Colour</h3><table class="tk" style="width: 100%; font-family: {UI}; font-size: 14px; line-height: 20px">
<thead><tr><th scope="col" style="width: 20%; {TH}">TOKEN</th><th scope="col" style="width: 26%; {TH}">LIGHT</th><th scope="col" style="width: 26%; {TH}">DARK</th><th scope="col" style="width: 28%; {TH}">USED FOR</th></tr></thead>
<tbody>{crow}</tbody></table>
<p style="margin: 10px 0 0; font-family: {UI}; font-size: 13px; line-height: 19px; color: {SUB}">Ratios are against the background (WCAG AA: 4.5:1 for text, 3:1 for large text and controls). Muted on the sheet surface is 4.9:1 light and 6.2:1 dark. The gold dot is 1.2:1 on stone, so it is decoration only and never carries meaning.</p></section>
<section><h3 style="{H3}">Type</h3><table class="tk" style="width: 100%; font-family: {UI}; font-size: 14px; line-height: 20px; color: {INK}">
<thead><tr><th scope="col" style="width: 26%; {TH}">ROLE</th><th scope="col" style="width: 28%; {TH}">FONT</th><th scope="col" style="width: 16%; {TH}">SIZE / LINE (PT)</th><th scope="col" style="width: 30%; {TH}">NOTES</th></tr></thead>
<tbody>{trow}</tbody></table></section>
<section><h3 style="{H3}">Space, shape and motion</h3><div style="font-family: {UI}; font-size: 15px; line-height: 23px; color: {CAP}">{ul([
    '8 pt grid. 24 pt side margins. 40 to 56 pt between sections. Rows at least 56 pt tall.',
    'No cards or boxes. Hairlines (0.5 pt on the phone) between sections and rows.',
    'Corners: 12 pt on buttons. Sheets use the iPhone\'s own rounded sheet shape.',
    'Touch targets at least 44 by 44 pt. Phone canvas: iPhone 17 Pro, 402 by 874 pt.',
    'Motion: slow fades of about 220 ms, easing out. Nothing bounces. With Reduce Motion on, changes are instant.',
])}</div></section>
</div>
<div style="flex: 0 0 520px; display: flex; flex-direction: column; gap: 36px; font-family: {UI}; font-size: 15px; line-height: 23px; color: {CAP}">
<section><h3 style="{H3}">Assumptions</h3>{ul([
    'Key verse in KJV, as decided. The content file still holds NKJV.',
    'Newsreader (free, OFL) for all reading. Poppins for small UI text. Epilogue, the other church font, is not used here.',
    'At 18 pt with 24 pt margins a line holds about 40 characters. The 55 to 65 asked for is a tablet measure.',
    'Line spacing (Comfortable or Airy) is new. The ui-flows spec needs one line for it if this theme is chosen.',
    'Prayer is a section of the devotional, not a separate screen.',
    'Reminder: choose the time, see why we ask, then the iPhone\'s permission box. Default 7:00 AM.',
    'Share card: the key verse (verse 2 only, so the square stays calm), the date and Selah.',
    'Readings are plain text, not links, because the beta has no Bible reader.',
    'The status bar, share sheet and permission box are stand-ins for the iPhone\'s own. Icons are drawn fresh.',
])}</section>
<section><h3 style="{H3}">Placeholders</h3>{ul([
    'Titles and verses for 1 to 17 December are invented for the mockup. Their verses are real KJV text.',
    'Version 0.1 (beta). The Selah wordmark stands in until the church logo arrives.',
])}</section>
<section><h3 style="{H3}">Not built yet</h3>{ul([
    'Lock-screen notification and the app icon.',
    'Edge-swipe back (the Back button works).',
    'iPad version of this theme.',
])}</section>
</div>
</div>
</div>'''
TCSS = '.tk{border-collapse:collapse}.tk th,.tk td{text-align:left;padding:10px 12px 10px 0;border-bottom:1px solid #CFCBC2;vertical-align:middle}.tk thead th{padding-top:0}.tk tbody tr:last-child td,.tk tbody tr:last-child th{border-bottom:0}'
open(f'{OUT}/Tokens.dc.html', 'w').write(page('Colours, type and notes', 1440, 1550, tokens_inner, TCSS))

# ---------- canvas.json ----------
bo = {
    'Main.dc.html': {'x': 0, 'y': 0, 'w': 1440, 'h': 874, 'title': 'Cover'},
    'Prototype.dc.html': {'x': 1520, 'y': 0, 'w': 402, 'h': 874, 'title': 'Live prototype (press Play)', 'is_interactive': True, 'radius': 56},
    'FlowMap.dc.html': {'x': 0, 'y': 994, 'w': FW, 'h': FH, 'title': 'Flow map'},
}
y = 994 + FH + 120
order = ['Main.dc.html', 'Prototype.dc.html', 'FlowMap.dc.html']
for f, t, (w, h) in B:
    bo[f] = {'x': 0, 'y': y, 'w': w, 'h': h, 'title': t}
    order.append(f)
    y += h + 120
bo['Tokens.dc.html'] = {'x': 0, 'y': y, 'w': 1440, 'h': 1550, 'title': 'Colours, type and notes'}
order.append('Tokens.dc.html')
canvas = {'v': 3, 'createdOnFiles': {'v': 1, 'at': '2026-12-19T06:14:01Z'},
          'title': 'Selah – Quiet Sanctuary', 'launch': {'view': 'canvas'}, 'pages': [], 'boards': bo, 'order': order, 'notes': {}, 'designSystems': []}
json.dump(canvas, open(f'{OUT}/canvas.json', 'w'), indent=1, ensure_ascii=False)
print(order)
