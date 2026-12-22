import json, html, os
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'project', '')
FONTS='''<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin="">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght,SOFT@0,9..144,300..700,0..100;1,9..144,300..700,0..100&amp;family=Nunito+Sans:ital,opsz,wght@0,6..12,400..800;1,6..12,400&amp;family=Poppins:wght@400;500;600;700&amp;display=swap">'''
FR="'Fraunces', Georgia, serif"
NU="'Nunito Sans', system-ui, sans-serif"

def head(title, extra_css=''):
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
.fr{{font-variation-settings:'SOFT' 100}}{extra_css}
</style>
</helmet>
'''
def tail(w,h):
    return f'''</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
  renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''
def phone(props, scale=1.0):
    attrs=' '.join(f'{k}="{v}"' for k,v in props.items())
    imp=f'<dc-import name="Prototype" {attrs} hint-size="402px,874px"></dc-import>'
    if scale==1.0:
        return f'<div style="width: 402px; height: 874px; border-radius: 56px; overflow: hidden; box-shadow: 0 0 0 10px #2B2420, 0 30px 60px rgba(120,72,40,0.28)">{imp}</div>'
    w=round(402*scale); h=round(874*scale); r=round(56*scale)
    return f'<div style="width: {w}px; height: {h}px; border-radius: {r}px; overflow: hidden; flex: 0 0 auto; box-shadow: 0 0 0 {max(4,round(10*scale))}px #2B2420, 0 18px 40px rgba(120,72,40,0.25)"><div style="width: 402px; height: 874px; transform: scale({scale}); transform-origin: 0 0">{imp}</div></div>'

def board(fname, title, num, intro, phones):
    n=len(phones); w=128+n*402+(n-1)*64; h=1290
    figs=''.join(f'''<figure style="margin: 0; width: 402px; display: flex; flex-direction: column; gap: 30px">
{phone(p)}
<figcaption style="font-family: {NU}; font-size: 16px; line-height: 24px; color: #4A403A"><b style="font-weight: 800; color: #2B2420">{html.escape(lead)}</b> {html.escape(cap)}</figcaption>
</figure>
''' for p,lead,cap in phones)
    s=head(title)+f'''<div style="width: {w}px; height: {h}px; box-sizing: border-box; padding: 64px; background: #F8F0E8; display: flex; flex-direction: column; gap: 48px">
<header style="display: flex; flex-direction: column; gap: 10px">
<h2 class="fr" style="margin: 0; font-family: {FR}; font-size: 42px; line-height: 50px; font-weight: 600; letter-spacing: -0.02em; color: #2B2420"><span style="color: #B4492A">{num}</span> · {html.escape(title)}</h2>
<p style="margin: 0; max-width: 940px; font-family: {NU}; font-size: 19px; line-height: 28px; color: #5F544D">{html.escape(intro)}</p>
</header>
<div style="display: flex; gap: 64px; align-items: flex-start">
{figs}</div>
</div>
'''+tail(w,h)
    open(OUT+fname,'w').write(s)
    return w,h

B={}
B['Today.dc.html']=('Today',1,"What everyone sees first. A soft sunrise at the top, today's date in gold, then a short path through the devotional with how long each part takes.",[
 ({'screen':'today'},'Dawn, in the morning.',"The header glows like sunrise. Today's date is the gold sun in the week. Today's path shows the three parts and their read times."),
 ({'screen':'today','dark':'true'},'Dusk.',"The same page for evening reading: deep indigo rather than black, with soft peach for buttons and links."),
 ({'screen':'today','tod':'evening','done':'some'},'Later in the day.',"The sky turns lilac and the sun sets behind the week. A green tick shows the key verse has been read."),
])
B['Path.dc.html']=('Today\'s path and reading',2,"Tapping a part of the path opens the full devotional at that place. Each part ticks itself off as you read. Pages slide in softly, in about a quarter of a second.",[
 ({'screen':'read','anchor':'devo','done':'some'},'The message.',"Tapping Devotional opens here. Bold words and the numbered list keep Pastor Bod's formatting. Aa and Share sit at the top."),
 ({'screen':'read','anchor':'readings','dark':'true'},'Readings and prayer.',"Readings are references only, to read in your own Bible. Prayer points sit together in one soft card."),
 ({'screen':'read','scroll':'end'},'A warm ending.',"The blessing closes the page, with Pastor Bod's name, then one button to finish today's devotional."),
])
B['Complete.dc.html']=('Day complete',3,"A calm moment when you finish. No streaks, scores or counts: just the blessing, a Done button and a gentle offer of a reminder.",[
 ({'screen':'complete'},'Finished.',"The sun ticks the day off. Done goes back to Today. The reminder offer is easy to skip."),
 ({'screen':'complete','dark':'true'},'Finished, at dusk.',"The same moment in dark mode."),
 ({'screen':'today','done':'all','scroll':'370'},'Back on Today.',"Every part is ticked, with a kind note that tomorrow's devotional arrives in the morning."),
])
B['Past.dc.html']=('Past devotionals',4,"Every devotional, newest first and grouped by month. Each one is a rounded card with its date in a soft gold circle. A small green tick marks the ones you've read.",[
 ({'screen':'past'},'The list.',"Titles for Dec 1 to 17 are placeholders until the church's archive is loaded."),
 ({'screen':'past','dark':'true'},'The list at dusk.',"Gold stays for today; everything else is calm."),
 ({'screen':'past','sheet':'month'},'Pick a date.',"The calendar button opens the month. A dot means a devotional is there."),
])
B['Reader.dc.html']=('Reader and text size',5,"Any past devotional opens in the same layout as Today, with a back button. Aa changes the text size and switches between Dawn and Dusk.",[
 ({'screen':'reader','date':'18'},'Opened from Past.',"Same layout as Today. Back returns to the same place in the list."),
 ({'screen':'reader','date':'18','textStep':'5','anchor':'devo'},'Largest text.',"The biggest of the five sizes. Everything grows and nothing is cut off."),
 ({'screen':'reader','date':'18','sheet':'aa'},'Aa sheet.',"Five text sizes between a small and a large A, then Appearance: System, Dawn or Dusk."),
 ({'screen':'reader','date':'18','sheet':'aa','dark':'true','textStep':'4'},'Aa sheet at dusk.',"One size up, shown in dark mode."),
])
B['Settings.dc.html']=('Settings',6,"Three rounded groups, with the current choice on the right. No account, no sign-in.",[
 ({'screen':'settings'},'Settings.',"Reading, the daily reminder, and a short About."),
 ({'screen':'settings','dark':'true','reminder':'on'},'Reminder on, at dusk.',"A small sun or moon shows whether the reminder is in the morning or the evening."),
 ({'screen':'settings','reminder':'on','wheel':'true'},'Choosing the time.',"Tap the time to open the wheel. 6:30 AM is the suggested start."),
])
B['Share.dc.html']=('Share',7,"Share shows a preview first, then the iPhone's own share sheet.",[
 ({'screen':'read','sheet':'sharePreview'},'Preview.',"A square picture with the key verse on a soft sunrise, the date and the Selah name."),
 ({'screen':'read','sheet':'sharePreview','dark':'true'},'Preview at dusk.',"The picture itself stays light, so it looks the same wherever it's sent."),
 ({'screen':'read','sheet':'shareSheet'},'iPhone share sheet.',"The standard sheet, shown here with no real contacts."),
])
B['Reminder.dc.html']=('Reminder permission',8,"The app explains the reminder before the iPhone asks for permission. If someone says no, the reminder stays off and Settings explains how to allow it.",[
 ({'screen':'settings','sheet':'pre'},'Why first.',"A short, friendly explanation. Not now is always there."),
 ({'screen':'settings','sheet':'alert'},'The iPhone asks.',"The iPhone's own permission box, redrawn here for the mockup."),
 ({'screen':'settings','reminder':'denied','dark':'true'},'If refused.',"The switch stays off and a note explains where to allow it."),
])
B['States.dc.html']=('First open and other states',9,"The welcome shown once, and what Today looks like offline, before today's devotional arrives, and when syncing fails.",[
 ({'screen':'welcome'},'Welcome.',"Shown once. Devotionals save to the phone in the background."),
 ({'screen':'welcome','dark':'true'},'Welcome at dusk.',"The same welcome for phones in dark mode."),
 ({'screen':'today','state':'offline'},'Offline.',"A small note under the week. Everything saved still opens."),
 ({'screen':'today','state':'empty'},'Not here yet.',"A gentle note and a way to read yesterday's devotional."),
 ({'screen':'today','state':'error','dark':'true'},'Sync error.',"Try again, or read what's already saved."),
])
sizes={}
for f,(title,num,intro,ph) in B.items():
    sizes[f]=board(f,title,num,intro,ph)
print(sizes)
