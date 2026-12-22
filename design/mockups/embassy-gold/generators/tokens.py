import os
HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.join(HERE, '..', 'project') + '/'
exec(open(HERE + '/boards.py').read().split('BOARDS = []')[0])
P = "'Poppins', system-ui, sans-serif"; E = "'Epilogue', system-ui, sans-serif"; L = "'Literata', Georgia, serif"
CSS = """.tk{border-collapse:separate;border-spacing:0;overflow:clip;border-radius:16px;background:#FAF7F0}
.tk th,.tk td{border-bottom:1px solid #E4DDCE;padding:12px 16px;text-align:left;vertical-align:middle}
.tk tbody tr:last-child td,.tk tbody tr:last-child th{border-bottom:0}"""
def sw(hexv, ratio, dark=False):
    return '<span style="display: flex; align-items: center; gap: 10px"><span style="flex: 0 0 auto; width: 22px; height: 22px; border-radius: 6px; background: %s; box-shadow: inset 0 0 0 1px rgba(26,23,18,0.15)"></span><span style="font-family: ui-monospace, Menlo, monospace; font-size: 13px; color: #1A1712">%s</span><span style="font-size: 13px; color: #5C5446">%s</span></span>' % (hexv, hexv, ratio)
rows = [
 ('Background', '#FAF7F0', '', '#121110', '', 'Page, behind everything'),
 ('Surface', '#F3EEE3', '', '#1D1B18', '', 'Key verse card, settings groups'),
 ('Surface 2', '#E9E2D4', '', '#2A2722', '', 'Segment tracks, time pill'),
 ('Ink', '#1A1712', '16.7:1', '#EEE9DF', '15.6:1', 'Titles and reading text'),
 ('Ink 2', '#5C5446', '7.0:1', '#B8B0A1', '8.8:1', 'Dates, series, captions'),
 ('Ink 3', '#736B5C', '4.9:1', '#958D7E', '5.7:1', 'Weekday letters, chevrons'),
 ('Hairline', '#E4DDCE', '', '#322E28', '', 'Dividers instead of boxes'),
 ('Gold', '#FFD700', 'fill only', '#FFD700', '13.5:1', 'Today, key verse tab, main button'),
 ('Deep gold', '#7A5C00', '5.8:1', '#FFD700', '13.5:1', 'Gold text on light, selected tab'),
 ('Text on gold', '#1A1712', '12.7:1', '#1A1712', '12.7:1', 'Labels on gold buttons'),
]
trs = '\n'.join('<tr><th scope="row" style="font-weight: 600; color: #1A1712">%s</th><td>%s</td><td>%s</td><td style="color: #4A443A">%s</td></tr>' % (n, sw(a, ra), sw(b, rb), u) for n, a, ra, b, rb, u in rows)
colour = """<table class="tk" style="width: 100%%; font-family: %s; font-size: 14px; line-height: 20px">
<thead><tr><th scope="col" style="width: 18%%; font-size: 12px; letter-spacing: 0.08em; color: #5C5446">TOKEN</th><th scope="col" style="width: 27%%; font-size: 12px; letter-spacing: 0.08em; color: #5C5446">LIGHT</th><th scope="col" style="width: 27%%; font-size: 12px; letter-spacing: 0.08em; color: #5C5446">DARK</th><th scope="col" style="width: 28%%; font-size: 12px; letter-spacing: 0.08em; color: #5C5446">USED FOR</th></tr></thead>
<tbody>
%s
</tbody>
</table>""" % (P, trs)
trows = [
 ('Large title', 'Epilogue 600', '32 / 38', 'Past devotionals, Settings'),
 ('Greeting', 'Epilogue 600', '30 / 36', 'Good morning on Today'),
 ('Devotional title', 'Epilogue 600', '28 / 34', 'Grows 24 to 34 with text size'),
 ('Key verse, blessing', 'Literata 400', '19 / 28', 'Grows with text size'),
 ('Reading body', 'Literata 400', '17 / 26', 'Sizes 15, 16, 17, 20, 23'),
 ('UI text', 'Poppins 400 to 600', '16, 15, 13', 'Rows, buttons, dates'),
 ('Section label', 'Poppins 600', '11, spaced capitals', 'KEY VERSE, READINGS'),
 ('Tab label', 'Poppins 500 to 600', '11', 'Today, Past, Settings'),
]
ttrs = '\n'.join('<tr><th scope="row" style="font-weight: 600; color: #1A1712">%s</th><td>%s</td><td>%s</td><td style="color: #4A443A">%s</td></tr>' % r for r in trows)
type_t = """<table class="tk" style="width: 100%%; font-family: %s; font-size: 14px; line-height: 20px; color: #1A1712">
<thead><tr><th scope="col" style="width: 24%%; font-size: 12px; letter-spacing: 0.08em; color: #5C5446">ROLE</th><th scope="col" style="width: 24%%; font-size: 12px; letter-spacing: 0.08em; color: #5C5446">FONT</th><th scope="col" style="width: 20%%; font-size: 12px; letter-spacing: 0.08em; color: #5C5446">SIZE / LINE (PT)</th><th scope="col" style="width: 32%%; font-size: 12px; letter-spacing: 0.08em; color: #5C5446">NOTES</th></tr></thead>
<tbody>
%s
</tbody>
</table>""" % (P, ttrs)
def ul(items):
    return '<ul style="margin: 0; padding-left: 20px; display: flex; flex-direction: column; gap: 8px">' + ''.join('<li>%s</li>' % i for i in items) + '</ul>'
H3 = '<h3 style="margin: 0 0 12px; font-family: %s; font-size: 22px; line-height: 28px; font-weight: 600; color: #1A1712">%%s</h3>' % E
right = '<div style="flex: 0 0 520px; display: flex; flex-direction: column; gap: 36px; font-family: %s; font-size: 15px; line-height: 23px; color: #3D372D">' % P + \
 '<section>' + H3 % 'Assumptions' + ul([
  'Key verse in KJV, as we decided. The content file still holds NKJV.',
  'Body text defaults to Literata, a free serif made for long reading on screens. Poppins is one tweak away.',
  "Gold <code>#FFD700</code> is a first pass from the church site's code. Confirm with site captures and the logo.",
  'The greeting is fixed to Good morning for the mockup. The app would follow the time of day.',
  "Readings show as plain labels, not buttons, because the beta has no Bible reader.",
  "Today counts as the Reader for today's date, so Share and Aa sit on both.",
  'Shared card: a square image with the title and verse 2 only, so it fits. Image or link is still open.',
  'Reminder defaults to 7:00 AM. Version shows 0.1 (beta).',
  "Status bar, share sheet and permission box are the iPhone's own, drawn as stand-ins. Icons are drawn fresh, not copied.",
 ]) + '</section>' + \
 '<section>' + H3 % 'Placeholders' + ul([
  'Titles for 1 to 17 December. Their verses are real KJV text.',
  'The Selah wordmark, until the church logo arrives.',
  'App names in the share sheet.',
 ]) + '</section>' + \
 '<section>' + H3 % 'Not built yet' + ul([
  'The reminder notification on the lock screen.',
  'App icon and launch screen.',
  'Edge-swipe back. The back button works.',
  'iPad and landscape.',
  'Android, which is the next prompt.',
 ]) + '</section></div>'
left = """<div style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 36px">
<section>""" + H3 % 'Colour' + colour + """<p style="margin: 10px 0 0; font-family: %s; font-size: 13px; line-height: 19px; color: #4A443A">Ratios are text against the background (WCAG AA needs 4.5:1). Gold on paper is only 1.3:1, so on light it is used as a fill with dark text and a thin deep-gold ring.</p></section>
<section>""" % P + H3 % 'Type' + type_t + """</section>
<section>""" + H3 % 'Space and shape' + """<div style="font-family: %s; font-size: 15px; line-height: 23px; color: #3D372D">""" % P + ul([
  '8 pt grid, with 4 pt for tight pairs. 20 pt side margins.',
  'Corners: 16 for cards, full pill for buttons and chips. Sheets use the iPhone default.',
  'Hairlines instead of boxes. Touch targets at least 44 by 44 pt.',
  'Phone canvas: iPhone 17 Pro, 402 by 874 pt.',
 ]) + """</div></section>
</div>"""
board = """<div style="width: 1440px; height: 1720px; box-sizing: border-box; padding: 64px; background: #ECE8E0; display: flex; flex-direction: column; gap: 40px">
<header style="display: flex; flex-direction: column; gap: 8px">
<h2 style="margin: 0; font-family: %s; font-size: 40px; line-height: 48px; font-weight: 600; letter-spacing: -0.015em; color: #1A1712">Colours, type and notes</h2>
<p style="margin: 0; font-family: %s; font-size: 18px; line-height: 27px; color: #4A443A">The values both apps would build from if the Pastor picks Embassy Gold.</p>
</header>
<div style="display: flex; gap: 56px; align-items: flex-start">%s%s</div>
</div>""" % (E, P, left, right)
open(PROJ + 'Tokens.dc.html', 'w').write(HEAD % ('Colours, type and notes', CSS) + board + TAIL % (1440, 1720))

import json
boards = json.load(open(HERE + '/boards.json'))
B = {
 'Main.dc.html': {'x': 0, 'y': 0, 'w': 1440, 'h': 874, 'title': 'Cover'},
 'Prototype.dc.html': {'x': 1520, 'y': 0, 'w': 402, 'h': 874, 'title': 'Live prototype (press Play)', 'is_interactive': True, 'radius': 56},
 'FlowMap.dc.html': {'x': 0, 'y': 994, 'w': 1840, 'h': 1220, 'title': 'Flow map'},
}
order = ['Main.dc.html', 'Prototype.dc.html', 'FlowMap.dc.html']
y = 994 + 1220 + 120
for f, title, w, h in boards:
    B[f] = {'x': 0, 'y': y, 'w': w, 'h': h, 'title': title}
    order.append(f); y += h + 120
B['Tokens.dc.html'] = {'x': 0, 'y': y, 'w': 1440, 'h': 1720, 'title': 'Colours, type and notes'}
order.append('Tokens.dc.html')
canvas = {'v': 3, 'createdOnFiles': {'v': 1, 'at': '2026-12-19T05:20:00Z'}, 'title': 'Selah – Embassy Gold – iOS', 'launch': {'view': 'canvas'}, 'pages': [], 'boards': B, 'order': order, 'notes': {}, 'designSystems': []}
json.dump(canvas, open(PROJ + 'canvas.json', 'w'), indent=1)
print(order)
