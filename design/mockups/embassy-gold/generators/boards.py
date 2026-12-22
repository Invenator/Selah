import os
HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.join(HERE, '..', 'project') + '/'
import json
HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>%s</title>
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
%s
</style>
</helmet>
"""
TAIL = """
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":%d,"height":%d}}'>
class Component extends DCLogic {
  renderVals() { return {}; }
}
</script>
</body>
</html>
"""
def attrs(p):
    import re
    return ' '.join('%s="%s"' % (re.sub(r'([A-Z])', lambda m: '-' + m.group(1).lower(), k), v) for k, v in p.items())

def phone(p, cap_b, cap):
    return """<figure style="margin: 0; width: 402px; display: flex; flex-direction: column; gap: 28px">
<div style="width: 402px; height: 874px; border-radius: 56px; overflow: hidden; box-shadow: 0 0 0 10px #1B1A17, 0 28px 60px rgba(27,26,23,0.28)">
<dc-import name="Prototype" %s hint-size="402px,874px"></dc-import>
</div>
<figcaption style="font-family: 'Poppins', system-ui, sans-serif; font-size: 15px; line-height: 22px; color: #3D372D"><b style="font-weight: 600; color: #1A1712">%s</b> %s</figcaption>
</figure>""" % (attrs(p), cap_b, cap)

BOARDS = []
def board(fname, title, h2, line, phones):
    n = len(phones)
    W = 128 + n * 402 + (n - 1) * 64
    H = 1260
    body = """<div style="width: %dpx; height: %dpx; box-sizing: border-box; padding: 64px; background: #ECE8E0; display: flex; flex-direction: column; gap: 48px">
<header style="display: flex; flex-direction: column; gap: 8px">
<h2 style="margin: 0; font-family: 'Epilogue', system-ui, sans-serif; font-size: 40px; line-height: 48px; font-weight: 600; letter-spacing: -0.015em; color: #1A1712">%s</h2>
<p style="margin: 0; max-width: 900px; font-family: 'Poppins', system-ui, sans-serif; font-size: 18px; line-height: 27px; color: #4A443A">%s</p>
</header>
<div style="display: flex; gap: 64px; align-items: flex-start">
%s
</div>
</div>""" % (W, H, h2, line, '\n'.join(phone(*p) for p in phones))
    open(PROJ + fname, 'w').write(HEAD % (title, '') + body + TAIL % (W, H))
    BOARDS.append((fname, title, W, H))

board('Today.dc.html', 'Today', '1 · Today', "What everyone sees when they open the app. Today's title and key verse come first, then the Pastor's message, the readings, prayer points and the blessing.", [
  ({'screen': 'today'}, 'Light.', "Gold marks today in the week strip and the key verse. Aa changes text size; the share button sends the devotional."),
  ({'screen': 'today', 'dark': 'true'}, 'Dark.', 'The same page for evening reading. Soft white text on near-black, easy on the eyes.'),
  ({'screen': 'today', 'scroll': 'end'}, 'Further down.', "Readings are references only, then numbered prayer points, the blessing and Pastor Bod's name."),
])
board('Past.dc.html', 'Past devotionals', '2 · Past devotionals', 'Every earlier devotional, newest first, grouped by month. Tap one to read it. Titles before 18 December are placeholders for this mockup.', [
  ({'screen': 'past'}, 'Light.', "Each row shows the date, the title and the key verse. Today's is marked in gold."),
  ({'screen': 'past', 'dark': 'true'}, 'Dark.', 'The list in dark mode. Everything here is saved on the phone and opens without a connection.'),
  ({'screen': 'past', 'sheet': 'month'}, 'Calendar.', 'The calendar button jumps straight to any date. Dots mark days that have a devotional.'),
])
board('Reader.dc.html', 'Reader and text size', '3 · Reading and text size', 'Any devotional opens in the same layout as Today. The Aa button sets the text size and light or dark, and the app remembers it.', [
  ({'screen': 'reader', 'date': '18', 'from': 'past'}, 'Reader, normal size.', 'Opened from the Past list. Back returns to the same place in the list.'),
  ({'screen': 'reader', 'date': '18', 'from': 'past', 'dark': 'true'}, 'Dark.', 'The same reader at night.'),
  ({'screen': 'reader', 'date': '18', 'from': 'past', 'textStep': '5'}, 'Largest text.', 'The biggest of the five sizes. Nothing is cut off; the page simply grows longer.'),
  ({'screen': 'reader', 'date': '18', 'from': 'past', 'sheet': 'aa', 'dark': 'true', 'textStep': '4'}, 'Text and appearance.', 'Five text sizes from small A to large A, with a live preview, and System, Light or Dark.'),
])
board('Settings.dc.html', 'Settings', '4 · Settings and daily reminder', 'Only what the beta needs: reading comfort, one daily reminder and a few words about the church. No accounts and nothing to sign in to.', [
  ({'screen': 'settings', 'reminder': 'on', 'wheel': 'true'}, 'Reminder on.', 'Turn the reminder on, then pick the time on the wheel. It is set on the phone and works offline.'),
  ({'screen': 'settings', 'dark': 'true'}, 'Dark, reminder off.', 'Current choices show on the right of each row, so nothing is hidden.'),
])
board('Share.dc.html', 'Share', '5 · Sharing a devotional', 'The share button first shows exactly what people will receive: a square image in the church colours. Then the phone\'s own share sheet opens.', [
  ({'screen': 'today', 'sheet': 'sharePreview'}, 'Preview.', 'A square card with the title and key verse, in black and gold, ready for WhatsApp or Instagram.'),
  ({'screen': 'today', 'sheet': 'sharePreview', 'dark': 'true'}, 'Preview, dark.', 'The card itself stays the same in light and dark mode.'),
  ({'screen': 'today', 'sheet': 'shareSheet'}, "iPhone's share sheet.", 'The standard iPhone sheet takes over from here. Apps shown are examples.'),
])
board('Reminder.dc.html', 'Reminder permission', '6 · Turning on the reminder', 'The app explains the reminder before the iPhone asks for permission, and says what to do if someone taps Don\'t Allow.', [
  ({'screen': 'settings', 'sheet': 'pre'}, 'First, a short why.', 'Shown once when the reminder is switched on, before the iPhone question.'),
  ({'screen': 'settings', 'sheet': 'alert'}, "The iPhone's question.", 'This box is the iPhone\'s own. We can\'t change its words.'),
  ({'screen': 'settings', 'reminder': 'denied'}, 'If they say no.', 'The reminder stays off, and a plain note explains how to allow it later.'),
])
board('States.dc.html', 'First open and other states', '7 · First open, offline and problems', 'The welcome shows once. The other screens cover days when something is missing, so nobody meets a blank page.', [
  ({'screen': 'welcome'}, 'Welcome.', "Shown on first open while today's devotional downloads in the background."),
  ({'screen': 'welcome', 'dark': 'true'}, 'Welcome, dark.', 'Follows the phone\'s dark mode from the very first screen.'),
  ({'screen': 'today', 'state': 'offline'}, 'Offline.', 'A quiet note at the top. Everything saved still opens.'),
  ({'screen': 'today', 'state': 'empty'}, 'Not published yet.', "If today's devotional isn't out yet, offer yesterday's instead."),
  ({'screen': 'today', 'state': 'error', 'dark': 'true'}, 'Could not update.', 'A calm message, a Try again button and a way into past devotionals.'),
])
json.dump(BOARDS, open(HERE + '/boards.json', 'w'))
print(BOARDS)
