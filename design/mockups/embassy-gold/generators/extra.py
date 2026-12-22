import os
HERE = os.path.dirname(os.path.abspath(__file__))
PROJ = os.path.join(HERE, '..', 'project') + '/'
import json, re
exec(open(HERE + '/boards.py').read().split('BOARDS = []')[0])
P = "'Poppins', system-ui, sans-serif"; E = "'Epilogue', system-ui, sans-serif"; L = "'Literata', Georgia, serif"

def scaled(p, scale, w, h, radius, bezel):
    return ("""<div style="width: %dpx; height: %dpx; border-radius: %dpx; overflow: hidden; box-shadow: 0 0 0 %dpx #2A2722, 0 30px 70px rgba(0,0,0,0.45)"><div style="width: 402px; height: 874px; transform: scale(%s); transform-origin: 0 0"><dc-import name="Prototype" %s hint-size="402px,874px"></dc-import></div></div>"""
            % (w, h, radius, bezel, scale, attrs(p)))

# ---------- Cover ----------
cover = """<div style="position: relative; width: 1440px; height: 874px; box-sizing: border-box; padding: 88px 96px; background: #121110; display: flex; gap: 72px; align-items: center; overflow: hidden">
<div style="flex: 1; min-width: 0; display: flex; flex-direction: column">
<p style="margin: 0; font-family: %(P)s; font-size: 13px; font-weight: 600; letter-spacing: 0.16em; color: #FFD700">GOD'S EMBASSY · DESIGN DIRECTION</p>
<h1 style="margin: 20px 0 0; font-family: %(E)s; font-size: 128px; line-height: 124px; font-weight: 600; letter-spacing: -0.035em; color: #FFD700">Selah</h1>
<p style="margin: 18px 0 0; font-family: %(E)s; font-size: 34px; line-height: 42px; font-weight: 500; color: #EEE9DF">Embassy Gold · iOS</p>
<p style="margin: 28px 0 0; max-width: 560px; font-family: %(L)s; font-size: 20px; line-height: 32px; color: #D8D1C3">A first look at the church's daily devotional app on iPhone: what you see each morning, how to find past devotionals, how to make the text bigger and how to share one. This is one of three possible looks.</p>
<div style="margin-top: 36px; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px 32px; max-width: 600px; font-family: %(P)s; font-size: 15px; line-height: 22px; color: #B8B0A1">
<span>1 · Today</span><span>5 · Sharing</span>
<span>2 · Past devotionals</span><span>6 · Daily reminder</span>
<span>3 · Reading and text size</span><span>7 · First open and problems</span>
<span>4 · Settings</span><span>Flow map and colours</span>
</div>
<p style="margin: 40px 0 0; max-width: 560px; font-family: %(P)s; font-size: 13px; line-height: 20px; color: #958D7E">Mockups, not the finished app. The 18 December devotional is real; earlier titles are placeholders. The Selah name is a text placeholder until we have the church's logo.</p>
</div>
<div style="flex: 0 0 auto; display: flex; gap: 36px; align-items: flex-start">
<div style="margin-top: 60px">%(A)s</div>
<div>%(B)s</div>
</div>
</div>""" % dict(P=P, E=E, L=L, A=scaled({'screen': 'today'}, '0.78', 314, 682, 44, 8), B=scaled({'screen': 'today', 'dark': 'true'}, '0.78', 314, 682, 44, 8))
open(PROJ + 'Main.dc.html', 'w').write(HEAD % ('Selah, Embassy Gold, iOS: cover', '') + cover + TAIL % (1440, 874))

# ---------- Flow map ----------
def arrow(i, x, y, n, horiz, toward, head=True, aria='', color='#5C5446'):
    # toward: 'right'|'left'|'down'|'up'
    h = 4 if head else 0
    defs = ('<defs><marker id="dc-arrow-head-filled-%d" orient="auto" markerWidth="5" markerHeight="5" refX="2" refY="2" overflow="visible"><path d="M0 0 L4 2 L0 4 Z" fill="%s" stroke="none" style="stroke: none; fill: %s; fill: context-stroke"/></marker></defs>' % (i, color, color)) if head else ''
    me = ' marker-end="url(#dc-arrow-head-filled-%d)"' % i if head else ''
    a11y = ('role="img" aria-label="%s"' % aria) if aria else 'aria-hidden="true"'
    if horiz:
        d = 'M 0 4 L %d 4' % (n - h) if toward == 'right' else 'M %d 4 L %d 4' % (n, h)
        return '<svg %s width="%d" height="8" viewBox="0 0 %d 8" preserveAspectRatio="none" style="position: absolute; left: %dpx; top: %dpx; width: %dpx; height: 8px; overflow: visible; fill: none; stroke: %s; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round">%s<path d="%s"%s></path></svg>' % (a11y, n, n, x, y - 4, n, color, defs, d, me)
    d = 'M 4 0 L 4 %d' % (n - h) if toward == 'down' else 'M 4 %d L 4 %d' % (n, h)
    return '<svg %s width="8" height="%d" viewBox="0 0 8 %d" preserveAspectRatio="none" style="position: absolute; left: %dpx; top: %dpx; width: 8px; height: %dpx; overflow: visible; fill: none; stroke: %s; stroke-width: 2; stroke-linecap: round; stroke-linejoin: round">%s<path d="%s"%s></path></svg>' % (a11y, n, n, x - 4, y, n, color, defs, d, me)

def label(x, y, w, text, lines=1):
    return '<div style="position: absolute; left: %dpx; top: %dpx; width: %dpx; text-align: center; font-family: %s; font-size: 13px; line-height: 16px; color: #4A443A">%s</div>' % (x, y, w, P, text)

def thumb(x, y, p, name):
    return ('<div style="position: absolute; left: %dpx; top: %dpx; width: 161px; height: 350px; border-radius: 24px; overflow: hidden; box-shadow: 0 0 0 4px #1B1A17, 0 12px 28px rgba(27,26,23,0.22)"><div style="width: 402px; height: 874px; transform: scale(0.4); transform-origin: 0 0"><dc-import name="Prototype" %s hint-size="402px,874px"></dc-import></div></div>'
            '<div style="position: absolute; left: %dpx; top: %dpx; width: 161px; text-align: center; font-family: %s; font-size: 15px; line-height: 22px; font-weight: 600; color: #1A1712">%s</div>') % (x, y, attrs(p), x, y + 364, P, name)

y1, y2 = 200, 760
arrows = [
  arrow(1, 225, 375, 95, True, 'right', aria='From First open to Today, after Begin'),
  arrow(2, 482, 317, 95, True, 'right', aria='From Today to Past devotionals, by the Past tab'),
  arrow(3, 483, 433, 95, True, 'left', aria='From Past devotionals back to Today, by the Today tab'),
  arrow(4, 739, 375, 95, True, 'right', aria='From Past devotionals to Reader, by tapping a day'),
  arrow(5, 996, 375, 95, True, 'right', aria='From Reader to Share preview, by the share button'),
  arrow(6, 1253, 375, 95, True, 'right', aria="From Share preview to the iPhone's share sheet, by Share"),
  arrow(0, 401, 598, 337, False, 'down', head=False),
  arrow(7, 401, 935, 176, True, 'right', aria='From Today to Text and appearance, by the Aa button'),
  arrow(0, 915, 598, 337, False, 'down', head=False),
  arrow(8, 740, 935, 175, True, 'left', aria='From Reader to Text and appearance, by the Aa button'),
  arrow(9, 1253, 935, 95, True, 'right', aria='From Settings to the reminder explanation, by switching the reminder on'),
  arrow(10, 1510, 935, 95, True, 'right', aria="From the reminder explanation to the iPhone's permission question, by Continue"),
]
labels = [
  label(245, 347, 56, 'Begin'),
  label(494, 289, 72, 'Past tab'),
  label(494, 445, 72, 'Today tab'),
  label(751, 347, 72, 'Tap a day'),
  label(1015, 347, 56, 'Share'),
  label(1268, 347, 64, 'Share'),
  label(441, 907, 96, 'Aa button'),
  label(780, 907, 96, 'Aa button'),
  label(1265, 891, 72, 'Reminder<br>on'),
  label(1521, 907, 72, 'Continue'),
]
thumbs = [
  thumb(64, y1, {'screen': 'welcome'}, 'First open'),
  thumb(321, y1, {'screen': 'today'}, 'Today'),
  thumb(578, y1, {'screen': 'past'}, 'Past devotionals'),
  thumb(835, y1, {'screen': 'reader', 'date': '18', 'from': 'past'}, 'Reader'),
  thumb(1092, y1, {'screen': 'today', 'sheet': 'sharePreview'}, 'Share preview'),
  thumb(1349, y1, {'screen': 'today', 'sheet': 'shareSheet'}, "iPhone share sheet"),
  thumb(578, y2, {'screen': 'reader', 'date': '18', 'from': 'past', 'sheet': 'aa'}, 'Text and appearance'),
  thumb(1092, y2, {'screen': 'settings'}, 'Settings'),
  thumb(1349, y2, {'screen': 'settings', 'sheet': 'pre'}, 'Reminder, why'),
  thumb(1606, y2, {'screen': 'settings', 'sheet': 'alert'}, 'iPhone permission'),
]
flow = ('<div style="position: relative; width: 1840px; height: 1220px; background: #ECE8E0; overflow: hidden">'
  + ''.join(arrows) +
  '<h2 style="position: absolute; left: 64px; top: 56px; margin: 0; font-family: %s; font-size: 40px; line-height: 48px; font-weight: 600; letter-spacing: -0.015em; color: #1A1712">Flow map</h2>' % E +
  '<p style="position: absolute; left: 64px; top: 112px; margin: 0; width: 1100px; font-family: %s; font-size: 18px; line-height: 27px; color: #4A443A">How the screens connect. Today, Past and Settings are the three tabs at the bottom, so you can switch between them from anywhere.</p>' % P +
  ''.join(thumbs) + ''.join(labels) +
  '<p style="position: absolute; left: 1606px; top: 1160px; margin: 0; width: 200px; font-family: %s; font-size: 12px; line-height: 17px; color: #4A443A">Allow: reminder on. Don\'t Allow: it stays off, with a note.</p>' % P +
  '</div>')
open(PROJ + 'FlowMap.dc.html', 'w').write(HEAD % ('Flow map', '') + flow + TAIL % (1840, 1220))
print('ok')
