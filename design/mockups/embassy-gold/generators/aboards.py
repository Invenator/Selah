import os
HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.join(HERE, '..', 'project') + '/'
import json, re
exec(open(HERE + '/boards.py').read().split('BOARDS = []')[0])
P = "'Poppins', system-ui, sans-serif"; E = "'Epilogue', system-ui, sans-serif"; L = "'Literata', Georgia, serif"
FONTS_EXTRA = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500&amp;family=Material+Symbols+Rounded:opsz,wght,FILL,GRAD@20..48,400,0..1,0&amp;display=block">\n'
def head(title, css=''):
    return (HEAD % (title, css)).replace('<style>', FONTS_EXTRA + '<style>', 1)

def aphone(p, cap_b, cap):
    return """<figure style="margin: 0; width: 412px; display: flex; flex-direction: column; gap: 28px">
<div style="width: 412px; height: 915px; border-radius: 40px; overflow: hidden; box-shadow: 0 0 0 10px #1B1A17, 0 28px 60px rgba(27,26,23,0.28)">
<dc-import name="AndroidPrototype" %s hint-size="412px,915px"></dc-import>
</div>
<figcaption style="font-family: %s; font-size: 15px; line-height: 22px; color: #3D372D"><b style="font-weight: 600; color: #1A1712">%s</b> %s</figcaption>
</figure>""" % (attrs(p), P, cap_b, cap)

OUT = []
def aboard(fname, title, h2, line, phones):
    n = len(phones); W = 128 + n * 412 + (n - 1) * 64; H = 1300
    body = """<div style="width: %dpx; height: %dpx; box-sizing: border-box; padding: 64px; background: #ECE8E0; display: flex; flex-direction: column; gap: 48px">
<header style="display: flex; flex-direction: column; gap: 8px">
<h2 style="margin: 0; font-family: %s; font-size: 40px; line-height: 48px; font-weight: 600; letter-spacing: -0.015em; color: #1A1712">%s</h2>
<p style="margin: 0; max-width: 900px; font-family: %s; font-size: 18px; line-height: 27px; color: #4A443A">%s</p>
</header>
<div style="display: flex; gap: 64px; align-items: flex-start">
%s
</div>
</div>""" % (W, H, E, h2, P, line, '\n'.join(aphone(*p) for p in phones))
    open(PROJ + fname, 'w').write(head(title) + body + TAIL % (W, H))
    OUT.append((fname, title, W, H))

aboard('Android-Today.dc.html', 'Android: Today', '1 · Today', "The same page as on iPhone, word for word. On Android it sits under a Material top app bar, with the navigation bar at the bottom.", [
  ({'screen': 'today'}, 'Light.', 'Aa and Share sit in the top app bar. The active tab gets a gold pill.'),
  ({'screen': 'today', 'dark': 'true'}, 'Dark.', 'In dark mode the pill turns deep gold so it does not glare.'),
  ({'screen': 'today', 'scroll': 'end'}, 'Further down.', "Readings, prayer points, the blessing and Pastor Bod's name. The app bar tints as you scroll."),
])
aboard('Android-Past.dc.html', 'Android: Past devotionals', '2 · Past devotionals', 'A large title that shrinks into the app bar as you scroll. Rows follow Android lists: no arrows on the right. Titles before 18 December are placeholders.', [
  ({'screen': 'past'}, 'Light.', "Date, title and key verse in each row. Today's is marked in gold."),
  ({'screen': 'past', 'dark': 'true'}, 'Dark.', 'Everything here is saved on the phone and opens without a connection.'),
  ({'screen': 'past', 'sheet': 'month'}, 'Calendar.', 'A Material bottom sheet with a drag handle. Dots mark days that have a devotional.'),
])
aboard('Android-Reader.dc.html', 'Android: Reader', '3 · Reader and going back', 'Any devotional opens in the same layout as Today. The up arrow and the system back gesture both return to the list.', [
  ({'screen': 'reader', 'date': '18', 'from': 'past'}, 'Reader.', 'Small app bar with the up arrow, Aa and Share.'),
  ({'screen': 'reader', 'date': '18', 'from': 'past', 'dark': 'true'}, 'Dark.', 'The same reader at night.'),
  ({'screen': 'reader', 'date': '18', 'from': 'past', 'peek': '0.6'}, 'Back gesture.', "Swiping from the edge shrinks the page and shows the list behind, so you can see where you'll land."),
])
aboard('Android-Text.dc.html', 'Android: Text size', '4 · Text size and large fonts', 'Our own five sizes sit on top of the phone\'s font setting. At the phone\'s largest setting (200%) nothing is cut off; pages just get longer.', [
  ({'screen': 'reader', 'date': '18', 'from': 'past', 'textStep': '5'}, 'Largest in-app size.', 'The biggest of our five steps.'),
  ({'screen': 'reader', 'date': '18', 'from': 'past', 'sheet': 'aa', 'dark': 'true', 'textStep': '4'}, 'Text and appearance.', 'Material segmented buttons for the five sizes and for System, Light or Dark.'),
  ({'screen': 'reader', 'date': '18', 'from': 'past', 'fontScale': '2'}, 'Phone font at 200%.', 'Large text grows less than small text, the way Android scales fonts.'),
  ({'screen': 'settings', 'fontScale': '2'}, 'Settings at 200%.', 'Rows grow taller instead of cutting words off.'),
])
aboard('Android-Settings.dc.html', 'Android: Settings', '5 · Settings and daily reminder', 'The same three groups as on iPhone. Values sit under each label, the Android way, in rounded grouped rows.', [
  ({'screen': 'settings', 'reminder': 'on'}, 'Reminder on.', 'A Material switch. Tap Time to choose when it rings.'),
  ({'screen': 'settings', 'dark': 'true'}, 'Dark, reminder off.', 'Section headings in gold, values in grey below each label.'),
  ({'screen': 'settings', 'reminder': 'on', 'sheet': 'time'}, 'Time picker.', "Android's clock-face picker, in the church colours. Tap an hour, then the minutes."),
])
aboard('Android-Share.dc.html', 'Android: Share', '6 · Sharing a devotional', 'The same preview as on iPhone, then Android\'s own share sheet.', [
  ({'screen': 'today', 'sheet': 'sharePreview'}, 'Preview.', 'The square card in black and gold, ready for WhatsApp or Instagram.'),
  ({'screen': 'today', 'sheet': 'sharePreview', 'dark': 'true'}, 'Preview, dark.', 'The card stays the same in light and dark.'),
  ({'screen': 'today', 'sheet': 'shareSheet'}, 'Android share sheet.', "The phone's own sheet. Apps shown are examples."),
])
aboard('Android-Reminder.dc.html', 'Android: Reminder permission', '7 · Turning on the reminder', 'Our short explanation first, then the Android 13+ permission question. If someone says no, a message at the bottom says how to fix it.', [
  ({'screen': 'settings', 'sheet': 'pre'}, 'First, a short why.', 'A bottom sheet shown when the reminder is switched on.'),
  ({'screen': 'settings', 'sheet': 'alert'}, "Android's question.", "The phone's own box. We can't change its words."),
  ({'screen': 'settings', 'reminder': 'denied'}, 'If they say no.', 'The reminder stays off, and a message offers a shortcut to Settings.'),
])
aboard('Android-States.dc.html', 'Android: First open and states', '8 · First open, offline and problems', 'The same messages as on iPhone, drawn edge to edge.', [
  ({'screen': 'welcome'}, 'Welcome.', "Shown on first open while today's devotional downloads."),
  ({'screen': 'welcome', 'dark': 'true'}, 'Welcome, dark.', "Follows the phone's dark mode."),
  ({'screen': 'today', 'state': 'offline'}, 'Offline.', 'A quiet note at the top.'),
  ({'screen': 'today', 'state': 'empty'}, 'Not published yet.', "Offers yesterday's instead."),
  ({'screen': 'today', 'state': 'error', 'dark': 'true'}, 'Could not update.', 'Try again, or read past devotionals.'),
])

# ---- comparison ----
def ios_ph(p):
    return '<div style="width: 402px; height: 874px; border-radius: 56px; overflow: hidden; box-shadow: 0 0 0 10px #1B1A17, 0 24px 50px rgba(27,26,23,0.25)"><dc-import name="Prototype" %s hint-size="402px,874px"></dc-import></div>' % attrs(p)
def and_ph(p):
    return '<div style="width: 412px; height: 915px; border-radius: 40px; overflow: hidden; box-shadow: 0 0 0 10px #1B1A17, 0 24px 50px rgba(27,26,23,0.25)"><dc-import name="AndroidPrototype" %s hint-size="412px,915px"></dc-import></div>' % attrs(p)
def pair(title, p, cap):
    tag = lambda s: '<span style="font-family: %s; font-size: 13px; font-weight: 600; letter-spacing: 0.1em; color: #5C5446">%s</span>' % (P, s)
    return ('<section style="width: 854px; display: flex; flex-direction: column; gap: 20px">'
            '<h3 style="margin: 0; font-family: %s; font-size: 28px; line-height: 34px; font-weight: 600; color: #1A1712">%s</h3>'
            '<div style="display: flex; gap: 40px; align-items: flex-start"><div style="display: flex; flex-direction: column; gap: 14px">%s%s</div><div style="display: flex; flex-direction: column; gap: 14px">%s%s</div></div>'
            '<p style="margin: 8px 0 0; font-family: %s; font-size: 16px; line-height: 24px; color: #3D372D">%s</p></section>') % (E, title, tag('IPHONE'), ios_ph(p), tag('ANDROID'), and_ph(p), P, cap)
CW, CH = 2882, 1420
comp = """<div style="width: %dpx; height: %dpx; box-sizing: border-box; padding: 64px; background: #ECE8E0; display: flex; flex-direction: column; gap: 40px">
<header style="display: flex; flex-direction: column; gap: 8px">
<h2 style="margin: 0; font-family: %s; font-size: 40px; line-height: 48px; font-weight: 600; letter-spacing: -0.015em; color: #1A1712">iPhone and Android, side by side</h2>
<p style="margin: 0; max-width: 1100px; font-family: %s; font-size: 18px; line-height: 27px; color: #4A443A">Words, order and colours are identical. Only the frame around them changes, so each phone feels like it belongs on that phone.</p>
</header>
<div style="display: flex; gap: 96px; align-items: flex-start">%s%s%s</div>
</div>""" % (CW, CH, E, P,
  pair('Today', {'screen': 'today'}, '<b>What differs:</b> iPhone floats round glass buttons over the page and a floating tab bar. Android uses a top app bar and a solid navigation bar with a gold pill. <b>Why:</b> each follows its own platform, so nothing feels foreign.'),
  pair('Reader', {'screen': 'reader', 'date': '18', 'from': 'past'}, '<b>What differs:</b> iPhone has a round back button and an edge swipe. Android has an up arrow and the system back gesture, which peeks at the list. Body text is 17 pt on iPhone and 16 sp on Android. <b>Why:</b> those are each system\'s reading defaults.'),
  pair('Settings', {'screen': 'settings', 'reminder': 'on'}, '<b>What differs:</b> iPhone shows values on the right with arrows and capital headings. Android puts values under each label, uses gold sentence-case headings, a Material switch and a clock-face time picker. <b>Why:</b> people already know these patterns from their phone\'s own Settings.'))
open(PROJ + 'Android-Compare.dc.html', 'w').write(head('iPhone and Android compared') + comp + TAIL % (CW, CH))

# ---- token changes ----
CSS = """.tk{border-collapse:separate;border-spacing:0;overflow:clip;border-radius:16px;background:#FAF7F0}
.tk th,.tk td{border-bottom:1px solid #E4DDCE;padding:12px 16px;text-align:left;vertical-align:top}
.tk tbody tr:last-child td,.tk tbody tr:last-child th{border-bottom:0}"""
rows = [
 ('Reading body', '17 pt, line 1.55', '16 sp, line 1.5', "Android's reading default."),
 ('Text size steps', '15, 16, 17, 20, 23', '14, 15, 16, 19, 22', 'Same five steps, one smaller.'),
 ('Key verse, blessing', '19 pt', '18 sp', 'Still body size plus 2.'),
 ('Large title', '32 pt', '28 sp', 'Material large app bar title.'),
 ('Side margins', '20 pt', '16 dp', 'Material margin on phones.'),
 ('Touch targets', '44 by 44 pt', '48 by 48 dp', 'Material minimum.'),
 ('Gold container, dark (new)', 'none', '#5C4A00, gold icon on it 6.2:1', 'Active tab pill in dark; bright gold glared.'),
 ('Outline (new)', 'hairlines only', '#736B5C light 5.1:1, #958D7E dark 5.2:1', 'Segmented buttons, switch off state and time picker need a visible edge.'),
 ('Navigation bar', 'floating glass', 'solid Surface #F3EEE3 / #1D1B18', 'Material nav bar is a solid surface.'),
 ('App bar on scroll', 'blurred paper', 'tints to Surface', 'Material scroll behaviour.'),
 ('Sheets', 'system default', '28 dp top corners, drag handle', 'Material bottom sheet.'),
 ('Snackbar (new)', 'none', '#2E2B26 with gold action 10:1; inverted in dark', 'Used once, when notifications are refused.'),
]
trs = '\n'.join('<tr><th scope="row" style="font-weight: 600; color: #1A1712">%s</th><td>%s</td><td style="font-weight: 600">%s</td><td style="color: #4A443A">%s</td></tr>' % r for r in rows)
H2 = 1180
tok = """<div style="width: 1440px; height: %dpx; box-sizing: border-box; padding: 64px; background: #ECE8E0; display: flex; flex-direction: column; gap: 32px">
<header style="display: flex; flex-direction: column; gap: 8px">
<h2 style="margin: 0; font-family: %s; font-size: 40px; line-height: 48px; font-weight: 600; letter-spacing: -0.015em; color: #1A1712">Token changes for Android</h2>
<p style="margin: 0; max-width: 1100px; font-family: %s; font-size: 18px; line-height: 27px; color: #4A443A">Everything else is unchanged from iPhone: every colour, all three fonts, the 8 grid, the 16 card corners and the content.</p>
</header>
<table class="tk" style="width: 100%%; font-family: %s; font-size: 15px; line-height: 22px; color: #1A1712">
<thead><tr><th scope="col" style="width: 22%%; font-size: 12px; letter-spacing: 0.08em; color: #5C5446">TOKEN</th><th scope="col" style="width: 20%%; font-size: 12px; letter-spacing: 0.08em; color: #5C5446">IPHONE</th><th scope="col" style="width: 28%%; font-size: 12px; letter-spacing: 0.08em; color: #5C5446">ANDROID</th><th scope="col" style="width: 30%%; font-size: 12px; letter-spacing: 0.08em; color: #5C5446">WHY</th></tr></thead>
<tbody>
%s
</tbody>
</table>
<div style="display: flex; gap: 56px; font-family: %s; font-size: 15px; line-height: 23px; color: #3D372D">
<section style="flex: 1"><h3 style="margin: 0 0 10px; font-family: %s; font-size: 22px; font-weight: 600; color: #1A1712">Kept on purpose</h3><ul style="margin: 0; padding-left: 20px; display: flex; flex-direction: column; gap: 6px"><li>No wallpaper colours. The church palette stays fixed.</li><li>Light-mode gold pill keeps the thin deep-gold ring, as on iPhone.</li><li>Phone canvas: Pixel-class, 412 by 915 dp, edge to edge.</li></ul></section>
<section style="flex: 1"><h3 style="margin: 0 0 10px; font-family: %s; font-size: 22px; font-weight: 600; color: #1A1712">Not built yet</h3><ul style="margin: 0; padding-left: 20px; display: flex; flex-direction: column; gap: 6px"><li>Lock-screen notification and app icon.</li><li>Tablets, foldables and landscape.</li><li>The permission box and share sheet are drawn stand-ins; real ones follow the phone.</li></ul></section>
</div>
</div>""" % (H2, E, P, P, trs, P, E, E)
open(PROJ + 'Android-Tokens.dc.html', 'w').write(head('Token changes for Android', CSS) + tok + TAIL % (1440, H2))

# ---- cover ----
def scaled(p, scale, w, h, radius):
    return ('<div style="width: %dpx; height: %dpx; border-radius: %dpx; overflow: hidden; box-shadow: 0 0 0 8px #2A2722, 0 30px 70px rgba(0,0,0,0.45)"><div style="width: 412px; height: 915px; transform: scale(%s); transform-origin: 0 0"><dc-import name="AndroidPrototype" %s hint-size="412px,915px"></dc-import></div></div>' % (w, h, radius, scale, attrs(p)))
cover = """<div style="position: relative; width: 1440px; height: 900px; box-sizing: border-box; padding: 88px 96px; background: #121110; display: flex; gap: 72px; align-items: center; overflow: hidden">
<div style="flex: 1; min-width: 0; display: flex; flex-direction: column">
<p style="margin: 0; font-family: %(P)s; font-size: 13px; font-weight: 600; letter-spacing: 0.16em; color: #FFD700">GOD'S EMBASSY · DESIGN DIRECTION</p>
<h1 style="margin: 20px 0 0; font-family: %(E)s; font-size: 128px; line-height: 124px; font-weight: 600; letter-spacing: -0.035em; color: #FFD700">Selah</h1>
<p style="margin: 18px 0 0; font-family: %(E)s; font-size: 34px; line-height: 42px; font-weight: 500; color: #EEE9DF">Embassy Gold · Android</p>
<p style="margin: 28px 0 0; max-width: 560px; font-family: %(L)s; font-size: 20px; line-height: 32px; color: #D8D1C3">The same app on Android phones. Same words, same colours, same order; only the buttons and bars change to feel at home on Android.</p>
<div style="margin-top: 36px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px 32px; max-width: 600px; font-family: %(P)s; font-size: 15px; line-height: 22px; color: #B8B0A1">
<span>1 · Today</span><span>5 · Settings</span>
<span>2 · Past devotionals</span><span>6 · Sharing</span>
<span>3 · Reader and going back</span><span>7 · Daily reminder</span>
<span>4 · Text size and large fonts</span><span>8 · First open and problems</span>
</div>
<p style="margin: 40px 0 0; max-width: 560px; font-family: %(P)s; font-size: 13px; line-height: 20px; color: #958D7E">Then iPhone and Android side by side, and the few values Android changes. Mockups, not the finished app.</p>
</div>
<div style="flex: 0 0 auto; display: flex; gap: 36px; align-items: flex-start">
<div style="margin-top: 60px">%(A)s</div>
<div>%(B)s</div>
</div>
</div>""" % dict(P=P, E=E, L=L, A=scaled({'screen': 'today'}, '0.75', 309, 686, 30), B=scaled({'screen': 'today', 'dark': 'true'}, '0.75', 309, 686, 30))
open(PROJ + 'Android-Main.dc.html', 'w').write(head('Selah, Embassy Gold, Android: cover') + cover + TAIL % (1440, 900))

# ---- flow map ----
src = open(HERE + '/extra.py').read()
exec(src[src.index('def arrow('):src.index('def thumb(')])
def athumb(x, y, p, name):
    return ('<div style="position: absolute; left: %dpx; top: %dpx; width: 165px; height: 366px; border-radius: 16px; overflow: hidden; box-shadow: 0 0 0 4px #1B1A17, 0 12px 28px rgba(27,26,23,0.22)"><div style="width: 412px; height: 915px; transform: scale(0.4); transform-origin: 0 0"><dc-import name="AndroidPrototype" %s hint-size="412px,915px"></dc-import></div></div>'
            '<div style="position: absolute; left: %dpx; top: %dpx; width: 165px; text-align: center; font-family: %s; font-size: 15px; line-height: 22px; font-weight: 600; color: #1A1712">%s</div>') % (x, y, attrs(p), x, y + 380, P, name)
y1, y2 = 200, 790
X = [64, 325, 586, 847, 1108, 1369, 1630]
arrows = [
  arrow(1, 229, 383, 95, True, 'right', aria='From First open to Today, after Begin'),
  arrow(2, 490, 322, 95, True, 'right', aria='From Today to Past devotionals, by the Past tab'),
  arrow(3, 491, 444, 95, True, 'left', aria='From Past devotionals back to Today, by the Today tab'),
  arrow(4, 751, 322, 95, True, 'right', aria='From Past devotionals to Reader, by tapping a day'),
  arrow(5, 752, 444, 95, True, 'left', aria='From Reader back to Past devotionals, by the back gesture'),
  arrow(6, 1012, 383, 95, True, 'right', aria='From Reader to Share preview, by Share'),
  arrow(7, 1273, 383, 95, True, 'right', aria="From Share preview to Android's share sheet, by Share"),
  arrow(0, 407, 614, 359, False, 'down', head=False),
  arrow(8, 407, 973, 178, True, 'right', aria='From Today to Text and appearance, by Aa'),
  arrow(0, 929, 614, 359, False, 'down', head=False),
  arrow(9, 752, 973, 177, True, 'left', aria='From Reader to Text and appearance, by Aa'),
  arrow(10, 1273, 973, 95, True, 'right', aria='From Settings to the reminder explanation, by switching the reminder on'),
  arrow(11, 1534, 973, 95, True, 'right', aria="From the reminder explanation to Android's permission question, by Continue"),
]
labels = [
  label(253, 355, 56, 'Begin'), label(502, 294, 72, 'Past tab'), label(502, 456, 72, 'Today tab'),
  label(763, 294, 72, 'Tap a day'), label(759, 456, 80, 'Back<br>gesture'), label(1032, 355, 56, 'Share'), label(1293, 355, 56, 'Share'),
  label(450, 945, 96, 'Aa button'), label(790, 945, 96, 'Aa button'), label(1285, 929, 72, 'Reminder<br>on'), label(1545, 945, 72, 'Continue'),
]
thumbs = [
  athumb(X[0], y1, {'screen': 'welcome'}, 'First open'), athumb(X[1], y1, {'screen': 'today'}, 'Today'),
  athumb(X[2], y1, {'screen': 'past'}, 'Past devotionals'), athumb(X[3], y1, {'screen': 'reader', 'date': '18', 'from': 'past'}, 'Reader'),
  athumb(X[4], y1, {'screen': 'today', 'sheet': 'sharePreview'}, 'Share preview'), athumb(X[5], y1, {'screen': 'today', 'sheet': 'shareSheet'}, 'Android share sheet'),
  athumb(X[2], y2, {'screen': 'reader', 'date': '18', 'from': 'past', 'sheet': 'aa'}, 'Text and appearance'),
  athumb(X[4], y2, {'screen': 'settings'}, 'Settings'), athumb(X[5], y2, {'screen': 'settings', 'sheet': 'pre'}, 'Reminder, why'),
  athumb(X[6], y2, {'screen': 'settings', 'sheet': 'alert'}, 'Android permission'),
]
FW, FH = 1880, 1300
flow = ('<div style="position: relative; width: %dpx; height: %dpx; background: #ECE8E0; overflow: hidden">' % (FW, FH) + ''.join(arrows) +
  '<h2 style="position: absolute; left: 64px; top: 56px; margin: 0; font-family: %s; font-size: 40px; line-height: 48px; font-weight: 600; letter-spacing: -0.015em; color: #1A1712">Flow map, Android</h2>' % E +
  '<p style="position: absolute; left: 64px; top: 112px; margin: 0; width: 1200px; font-family: %s; font-size: 18px; line-height: 27px; color: #4A443A">The same flow as on iPhone. Today, Past and Settings sit in the navigation bar; the system back gesture works everywhere.</p>' % P +
  ''.join(thumbs) + ''.join(labels) +
  '<p style="position: absolute; left: 1630px; top: 1210px; margin: 0; width: 200px; font-family: %s; font-size: 12px; line-height: 17px; color: #4A443A">Allow: reminder on. Don\'t allow: it stays off, with a message.</p>' % P + '</div>')
open(PROJ + 'Android-FlowMap.dc.html', 'w').write(head('Flow map, Android') + flow + TAIL % (FW, FH))

# ---- canvas.json ----
c = json.load(open(PROJ + 'canvas.json'))
c['title'] = 'Selah – Embassy Gold'
c['pages'] = [{'id': 'ios', 'name': 'iOS'}, {'id': 'android', 'name': 'Android'}]
for k in list(c['boards']):
    c['boards'][k].setdefault('page', 'ios')
B = c['boards']
B['Android-Main.dc.html'] = {'x': 0, 'y': 0, 'w': 1440, 'h': 900, 'title': 'Cover, Android', 'page': 'android'}
B['AndroidPrototype.dc.html'] = {'x': 1520, 'y': 0, 'w': 412, 'h': 915, 'title': 'Live prototype, Android (press Play)', 'is_interactive': True, 'radius': 40, 'page': 'android'}
B['Android-FlowMap.dc.html'] = {'x': 0, 'y': 1035, 'w': FW, 'h': FH, 'title': 'Flow map, Android', 'page': 'android'}
order_add = ['Android-Main.dc.html', 'AndroidPrototype.dc.html', 'Android-FlowMap.dc.html']
y = 1035 + FH + 120
for f, title, w, h in OUT:
    B[f] = {'x': 0, 'y': y, 'w': w, 'h': h, 'title': title, 'page': 'android'}; order_add.append(f); y += h + 120
B['Android-Compare.dc.html'] = {'x': 0, 'y': y, 'w': CW, 'h': CH, 'title': 'iPhone and Android compared', 'page': 'android'}; order_add.append('Android-Compare.dc.html'); y += CH + 120
B['Android-Tokens.dc.html'] = {'x': 0, 'y': y, 'w': 1440, 'h': H2, 'title': 'Token changes for Android', 'page': 'android'}; order_add.append('Android-Tokens.dc.html')
c['order'] = [o for o in c['order'] if o not in order_add] + order_add
json.dump(c, open(PROJ + 'canvas.json', 'w'), indent=1, ensure_ascii=False)
print([o for o in order_add])
