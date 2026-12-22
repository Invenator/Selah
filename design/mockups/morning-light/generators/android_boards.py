import html, json, re, sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from gen import head, tail, FR, NU, OUT
import gen3
from gen3 import sw, ul, card, h, CSS
E=html.escape
INK='#2B2420'; MUT='#5F544D'; CAP='#4A403A'; AC='#B4492A'
def phone(props, scale=1.0, ios=False):
    name,w,ht,r = ('Prototype',402,874,56) if ios else ('AndroidPrototype',412,915,44)
    attrs=' '.join(f'{k}="{v}"' for k,v in props.items())
    imp=f'<dc-import name="{name}" {attrs} hint-size="{w}px,{ht}px"></dc-import>'
    if scale==1.0:
        return f'<div style="width: {w}px; height: {ht}px; border-radius: {r}px; overflow: hidden; flex: 0 0 auto; box-shadow: 0 0 0 10px #2B2420, 0 30px 60px rgba(120,72,40,0.28)">{imp}</div>'
    return f'<div style="width: {round(w*scale)}px; height: {round(ht*scale)}px; border-radius: {round(r*scale)}px; overflow: hidden; flex: 0 0 auto; box-shadow: 0 0 0 {max(4,round(10*scale))}px #2B2420, 0 18px 40px rgba(120,72,40,0.25)"><div style="width: {w}px; height: {ht}px; transform: scale({scale}); transform-origin: 0 0">{imp}</div></div>'
def header(title,num,intro,w=940):
    n=f'<span style="color: {AC}">{num}</span> · ' if num else ''
    return f'''<header style="display: flex; flex-direction: column; gap: 10px">
<h2 class="fr" style="margin: 0; font-family: {FR}; font-size: 42px; line-height: 50px; font-weight: 600; letter-spacing: -0.02em; color: {INK}">{n}{E(title)}</h2>
<p style="margin: 0; max-width: {w}px; font-family: {NU}; font-size: 19px; line-height: 28px; color: {MUT}">{E(intro)}</p>
</header>'''
def caption(lead,cap): return f'<figcaption style="font-family: {NU}; font-size: 16px; line-height: 24px; color: {CAP}"><b style="font-weight: 800; color: {INK}">{E(lead)}</b> {E(cap)}</figcaption>'
def wrap(w,ht,gap,inner): return f'<div style="width: {w}px; height: {ht}px; box-sizing: border-box; padding: 64px; background: #F8F0E8; display: flex; flex-direction: column; gap: {gap}px">\n{inner}\n</div>\n'
sizes={}
def save(f,title,w,ht,body,css=''):
    open(OUT+f,'w').write(head(title,css)+body+tail(w,ht)); sizes[f]=(w,ht)
def board(f,title,num,intro,phones):
    n=len(phones); w=128+n*412+(n-1)*64; ht=1340
    figs=''.join(f'<figure style="margin: 0; width: 412px; display: flex; flex-direction: column; gap: 30px">\n{phone(p)}\n{caption(l,c)}\n</figure>\n' for p,l,c in phones)
    save(f,title,w,ht,wrap(w,ht,48,header(title,num,intro)+f'\n<div style="display: flex; gap: 64px; align-items: flex-start">\n{figs}</div>'))

# ---------- Cover: the iOS cover with the Android phone and wording ----------
c=open(OUT+'Main.dc.html').read()
i=c.index('<div style="position: absolute; left: 760px; top: 96px; display: flex; gap: 40px">'); j=c.index('</x-dc>',i)
c=c[:i]+f'''<div style="position: absolute; left: 752px; top: 84px; display: flex; gap: 40px">
{phone({'screen':'today'},0.77)}
<div style="margin-top: 60px">{phone({'screen':'read','anchor':'verse','dark':'true','done':'some'},0.77)}</div>
</div>
</div>
'''+c[j:]
assert c.count('Theme 3 of 3 · iOS')==1
c=c.replace('Theme 3 of 3 · iOS','Theme 3 of 3 · Android').replace('<title>Selah, Morning Light, cover','<title>Selah, Morning Light, Android cover')
open(OUT+'Android-Main.dc.html','w').write(c); sizes['Android-Main.dc.html']=(1440,874)

# ---------- Flow map ----------
SC=0.3
def thumb(p,cap): return f'<figure style="margin: 0; width: 124px; display: flex; flex-direction: column; gap: 12px; flex: 0 0 auto">{phone(p,SC)}<figcaption style="font-family: {NU}; font-size: 13px; line-height: 17px; font-weight: 700; color: {INK}; text-align: center">{E(cap)}</figcaption></figure>'
def arrow(two): return f'<div aria-hidden="true" style="flex: 0 0 auto; width: 60px; height: 275px; display: flex; align-items: center; justify-content: center; color: {AC}"><svg width="52" height="24" viewBox="0 0 56 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M6 12h44"/><path d="M42 6l8 6-8 6"/>{"<path d=%sM14 6l-8 6 8 6%s/>"%(chr(34),chr(34)) if two else ""}</svg></div>'
def lane(title,desc,items):
    parts=''.join((arrow(two) if i else '')+thumb(p,cp) for i,(p,cp,two) in enumerate(items))
    return f'''<section style="display: flex; gap: 40px; align-items: flex-start; padding: 28px 32px; border-radius: 28px; background: #FFFFFF; box-shadow: 0 1px 2px rgba(120,72,40,0.06), 0 10px 30px rgba(120,72,40,0.08)">
<div style="flex: 0 0 240px; padding-top: 8px"><h3 class="fr" style="margin: 0; font-family: {FR}; font-size: 26px; line-height: 32px; font-weight: 600; color: {INK}">{E(title)}</h3><p style="margin: 8px 0 0; font-family: {NU}; font-size: 15px; line-height: 22px; color: {MUT}">{E(desc)}</p></div>
<div style="display: flex; align-items: flex-start">{parts}</div>
</section>'''
T={'screen':'today'}; S={'screen':'settings'}; R={'screen':'reader','date':'18'}
lanes=[
 ('First open','Shown once, then straight to today.',[({'screen':'welcome'},'Welcome',0),(T,'Today',0)]),
 ('Read today','Follow the path, then a calm finish.',[(T,'Today',0),({'screen':'read','anchor':'devo','done':'some'},'Reading',0),({'screen':'complete'},'Day complete',0),({'screen':'complete','sheet':'alert'},'Reminder prompt',0)]),
 ('Browse the past','Any date opens in the Reader. Share from there. The back gesture returns to the list.',[(T,'Today',0),({'screen':'past'},'Past',1),(R,'Reader',1),({**R,'sheet':'sharePreview'},'Share preview',0),({**R,'sheet':'shareSheet'},'Android share sheet',0)]),
 ('Reading comfort','Aa from Today’s reading or the Reader.',[(R,'Reader',0),({**R,'sheet':'aa'},'Aa sheet',0),({**R,'textStep':'5','anchor':'devo'},'Larger text',0)]),
 ('Daily reminder','Explain first, then Android asks.',[(S,'Settings',0),({**S,'sheet':'pre'},'Why a reminder',0),({**S,'sheet':'alert'},'Permission',0),({**S,'reminder':'on','sheet':'time'},'Reminder time',0),({**S,'reminder':'on'},'Reminder on',0)]),
]
W,H=1360,2230
save('Android-FlowMap.dc.html','Flow map, Android',W,H,wrap(W,H,28,header('Flow map','','How someone moves through the app. Each row is one thing a reader wants to do, and it is the same journey as on iPhone. A two-way arrow means you can go back and forth.',980)+'\n<div style="height: 0"></div>\n'+'\n'.join(lane(*l) for l in lanes)))

# ---------- Screens ----------
board('Android-Today.dc.html','Today',1,"What everyone sees first. The same soft sunrise, gold date and short path as on iPhone. The sunrise runs right up behind the clock, and a bar along the bottom holds the three tabs.",[
 (T,'Dawn, in the morning.',"The header glows like sunrise. Today's date is the gold sun in the week. The chosen tab sits on a soft terracotta pill."),
 ({**T,'dark':'true'},'Dusk.',"The same page for evening reading: deep indigo rather than black, with soft peach for buttons and links."),
 ({**T,'tod':'evening','done':'some'},'Later in the day.',"The sky turns lilac and the sun sets behind the week. A green tick shows the key verse has been read."),
])
board('Android-Path.dc.html',"Today's path and reading",2,"Tapping a part of the path opens the full devotional at that place. Each part ticks itself off as you read. You can also tap a tick yourself.",[
 ({'screen':'read','anchor':'devo','done':'some'},'The message.',"Tapping Devotional opens here. A small bar keeps Back, Aa and Share in reach while you read."),
 ({'screen':'read','anchor':'readings','dark':'true'},'Readings and prayer.',"Readings are references only, to read in your own Bible. Prayer points sit together in one soft card."),
 ({'screen':'read','scroll':'end'},'A warm ending.',"The blessing closes the page, with Pastor Bod's name, then one button to finish today's devotional."),
])
board('Android-Complete.dc.html','Day complete',3,"A calm moment when you finish. No streaks, scores or counts: just the blessing, a Done button and a gentle offer of a reminder.",[
 ({'screen':'complete'},'Finished.',"The sun ticks the day off. Done goes back to Today. The reminder offer is easy to skip."),
 ({'screen':'complete','dark':'true'},'Finished, at dusk.',"The same moment in dark mode."),
 ({**T,'done':'all','scroll':'310'},'Back on Today.',"Every part is ticked, with a kind note that tomorrow's devotional arrives in the morning."),
])
board('Android-Past.dc.html','Past devotionals',4,"Every devotional, newest first and grouped by month. The big title shrinks into the top bar as you scroll, which gives the list more room.",[
 ({'screen':'past'},'The list.',"Titles for Dec 1 to 17 are placeholders until the church's archive is loaded."),
 ({'screen':'past','scroll':'430'},'Scrolling down.',"The title moves up into a slim bar, and the calendar button stays put."),
 ({'screen':'past','dark':'true'},'The list at dusk.',"Gold stays for today; everything else is calm."),
 ({'screen':'past','sheet':'month'},'Pick a date.',"The calendar button opens the month. A dot means a devotional is there. Drag the sheet down to close it."),
])
board('Android-Reader.dc.html','Reader',5,"Any past devotional opens in the same layout as Today. Swiping in from the edge of the screen goes back, and Android shows the page you're returning to before you let go.",[
 (R,'Opened from Past.',"Same layout as Today, with a back arrow. Back returns to the same place in the list."),
 ({**R,'dark':'true'},'At dusk.',"The same page in dark mode."),
 ({**R,'peek':'0.85'},'The back swipe.',"The page shrinks under your finger and the Past list peeks out behind it. Let go to go back, or slide back to stay."),
 ({**R,'peek':'0.85','dark':'true'},'The back swipe at dusk.',"The same gesture in dark mode."),
])
board('Android-Text.dc.html','Text size and appearance',6,"Aa changes the text size and switches between Dawn and Dusk. The app also follows the phone's own font size setting, up to twice the normal size.",[
 ({**R,'sheet':'aa'},'Aa sheet.',"Five text sizes and three looks. The chosen one becomes a full pill. The page changes behind the sheet."),
 ({**R,'sheet':'aa','dark':'true','textStep':'4'},'Aa sheet at dusk.',"One size up, shown in dark mode."),
 ({**R,'textStep':'5','anchor':'devo'},'Largest text in the app.',"The biggest of the five sizes. Everything grows and nothing is cut off."),
 ({**T,'fontScale':'200%'},"The phone's largest font.",'With the Android font size at 200%, labels wrap onto a new line rather than being cut off.'),
 ({**R,'fontScale':'200%','anchor':'readings','dark':'true'},'Reading at 200%.',"The same phone setting while reading, in dark mode."),
])
board('Android-Settings.dc.html','Settings',7,"Three rounded groups, with the current choice on the right. No account, no sign-in.",[
 (S,'Settings.',"Reading, the daily reminder, and a short About."),
 ({**S,'dark':'true','reminder':'on'},'Reminder on, at dusk.',"The Android switch shows a small tick when it's on. A sun or moon shows whether the time is morning or evening."),
 ({**S,'reminder':'on','sheet':'time'},'Choosing the time.',"Android's clock face. Tap the hour, then the minutes, then OK. 6:30 AM is the suggested start."),
 ({**S,'reminder':'on','sheet':'time','dark':'true'},'Choosing the time, at dusk.',"The same clock in dark mode."),
])
board('Android-Share.dc.html','Share',8,"Share shows a preview first, then Android's own share sheet.",[
 ({'screen':'read','sheet':'sharePreview'},'Preview.',"A square picture with the key verse on a soft sunrise, the date and the Selah name."),
 ({'screen':'read','sheet':'sharePreview','dark':'true'},'Preview at dusk.',"The picture itself stays light, so it looks the same wherever it's sent."),
 ({'screen':'read','sheet':'shareSheet'},'Android share sheet.',"A plain stand-in for the phone's own sheet, with no real contacts or app logos."),
 ({'screen':'read','sheet':'shareSheet','dark':'true'},'Share sheet at dusk.',"The same sheet in dark mode."),
])
board('Android-Reminder.dc.html','Reminder permission',9,"The app explains the reminder before Android asks for permission. If someone says no, a short message explains how to allow it later.",[
 ({**S,'sheet':'pre'},'Why first.',"A short, friendly explanation. Not now is always there."),
 ({**S,'sheet':'alert'},'Android asks.',"The phone's own permission box, redrawn here for the mockup."),
 ({**S,'reminder':'denied','snack':'true'},'If refused.',"The switch stays off, and a message explains how to allow it in the phone's Settings."),
 ({**S,'reminder':'denied','snack':'true','dark':'true'},'If refused, at dusk.',"The message turns light so it stands out on the dark page."),
])
board('Android-States.dc.html','First open and other states',10,"The welcome shown once, and what Today looks like offline, before today's devotional arrives, and when syncing fails.",[
 ({'screen':'welcome'},'Welcome.',"Shown once. Devotionals save to the phone in the background."),
 ({'screen':'welcome','dark':'true'},'Welcome at dusk.',"The same welcome for phones in dark mode."),
 ({**T,'state':'offline'},'Offline.',"A small note under the week. Everything saved still opens."),
 ({**T,'state':'empty'},'Not here yet.',"A gentle note and a way to read yesterday's devotional."),
 ({**T,'state':'error','dark':'true'},'Sync error.',"Try again, or read what's already saved."),
])

# ---------- iPhone and Android side by side ----------
def side(props,lead,cap):
    lab=lambda t,w: f'<p style="margin: 0; width: {w}px; text-align: center; font-family: {NU}; font-size: 17px; line-height: 24px; font-weight: 800; color: {INK}">{t}</p>'
    return f'''<figure style="margin: 0; width: 850px; display: flex; flex-direction: column; gap: 30px">
<div style="display: flex; gap: 36px; align-items: flex-end">
<div style="display: flex; flex-direction: column; gap: 24px">{lab('iPhone',402)}{phone(props,1.0,True)}</div>
<div style="display: flex; flex-direction: column; gap: 24px">{lab('Android',412)}{phone(props)}</div>
</div>
<div style="max-width: 800px">{caption(lead,cap)}</div>
</figure>'''
W,H=128+850*3+80*2,1354
save('Android-Compare.dc.html','iPhone and Android side by side',W,H,wrap(W,H,44,header('iPhone and Android side by side',11,"The words, order, colours and steps are the same on both. Only the parts that belong to the phone change, so each app feels at home where it lives.",1100)+f'''
<div style="display: flex; gap: 80px; align-items: flex-start">
{side(T,'Today.',"The iPhone's tab bar is a floating glass pill. Android's is a solid bar with a soft pill behind the chosen tab. Each is what people on that phone know. Android's calendar button moves up beside the name, so each day stays large enough to tap.")}
{side(R,'Reader.',"The iPhone has round glass buttons. Android has a plain bar with a back arrow, and its back swipe shows the page behind. Text starts at 17 on iPhone and 16 on Android, the usual reading size on each.")}
{side({**S,'reminder':'on'},'Settings.',"Each phone uses its own switch. Tapping the time opens a scrolling wheel on iPhone and a clock face on Android, because those are the controls people know.")}
</div>'''))

# ---------- Token changes ----------
rows=[
 ('Bar container','Navigation bar, scrolled top bar','#FCEFE4','labels 4.7 and 5.2','#24222F','labels 7.6 and 7.0'),
 ('Active pill','Chosen tab, chosen time field','#F6D9CC','icon 4.0','#56403E','icon 4.7'),
 ('Segment, not chosen','Text size, appearance','#F3E1D5','text 12.0','#3A3547','text 10.2'),
 ('Switch, off','Track; the thumb is muted text','#F3E9DF','thumb 4.9','#302D3D','thumb 6.0'),
 ('Snackbar','Reminder refused','#3A302A','text 12.2','#F3EEE8','text 13.2'),
 ('Snackbar action','Open Settings','#F2A27E','6.3 on snackbar','#A33F22','5.5 on snackbar'),
]
ct='<table class="t"><thead><tr><th scope="col" style="width: 17%">New token</th><th scope="col" style="width: 23%">Used for</th><th scope="col" style="width: 14%">Dawn</th><th scope="col" style="width: 16%">Contrast</th><th scope="col" style="width: 14%">Dusk</th><th scope="col" style="width: 16%">Contrast</th></tr></thead><tbody>'+''.join(f'<tr><th scope="row" style="font-weight: 800">{E(a)}</th><td style="color: {MUT}">{E(b)}</td><td>{sw(c1)}</td><td>{E(d)}</td><td>{sw(e)}</td><td>{E(f)}</td></tr>' for a,b,c1,d,e,f in rows)+'</tbody></table>'
ch=[
 ('Reading body','17 pt, line height 1.55','16 sp, line height 1.55',"Android's usual reading size."),
 ('Five text sizes','15, 16, 17, 20, 23 pt','14, 15, 16, 19, 22 sp','One step below iPhone throughout.'),
 ('Key verse and blessing','18 and 20 pt','17 and 19 sp','They follow the body size.'),
 ('System font size','In-app sizes only in this mockup','Follows Android up to 200%','Small text grows more than large titles, as Android does it.'),
 ('Touch targets','44 × 44 pt','48 × 48 dp',"Android's minimum."),
 ('Calendar button on Today','Inside the week strip','Top right, beside the name','Seven days and a button at 48 dp do not fit in one row.'),
 ('Navigation','Floating glass bar, 64 pt','Solid bar, 64 dp plus the gesture area',"Android's shorter bar style."),
 ('Buttons when pressed','16 pt corners','16 dp corners, tightening to 10 dp','The newer Material style responds with shape.'),
 ('Time picker','Wheel','Clock face dialog, 28 dp corners','The control Android users know.'),
]
cht='<table class="t"><thead><tr><th scope="col" style="width: 20%">What</th><th scope="col" style="width: 25%">iPhone</th><th scope="col" style="width: 27%">Android</th><th scope="col" style="width: 28%">Why</th></tr></thead><tbody>'+''.join('<tr>'+f'<th scope="row" style="font-weight: 800">{E(r[0])}</th>'+''.join(f'<td>{E(x)}</td>' for x in r[1:])+'</tr>' for r in ch)+'</tbody></table>'
same=card('Unchanged from iPhone',ul(['Every Dawn and Dusk colour already in the iPhone table, and the sun gold.','Fraunces and Nunito Sans, title sizes, 20-unit side margins.','Corners: cards 24, buttons 16, sheets 28.','The sunrise headers for morning, afternoon and evening.',"Wallpaper colours are off, so the theme's palette stays fixed."]))
motion=card('Motion',ul(['Pages, sheets and the switch move with a slight spring, about 250 to 300 ms.','The back swipe follows the finger, and settles back if you change your mind.','With animations turned off on the phone, everything appears without moving.']))
assume=card('Assumptions',ul(['The status bar, permission box and share sheet are plain stand-ins; the phone draws the real ones.','Titles for Dec 1 to 17 are placeholders. Their verses are real KJV text.','Open Settings in the message would open the phone’s own Settings; here it only closes the message.','Aa and Share keep the same order as on iPhone.']))
left=card('Not built yet',ul(['The reminder notification and the app icon.','Tablets, foldables and landscape.',"Android's typed-in option on the time picker."]))
W,H=1440,1882
save('Android-Tokens.dc.html','What Android needed',W,H,wrap(W,H,34,header('Token changes for Android',12,"Morning Light keeps its colours, fonts and shapes. These are the only values Android adds or changes. Contrast is measured against the surface each colour sits on, and every pair passes WCAG AA.",1000)+f'\n{h("Changed values")}\n{cht}\n{h("New colours for Android parts")}\n{ct}\n<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 24px">\n{same}{motion}{assume}{left}\n</div>'),CSS)

# ---------- Canvas index ----------
def index(cv):
    if not any(p['id']=='android' for p in cv['pages']): cv['pages'].append({'id':'android','name':'Android'})
    titles={'Main':'Cover','FlowMap':'Flow map','Today':'1 · Today','Path':"2 · Today's path and reading",'Complete':'3 · Day complete','Past':'4 · Past devotionals','Reader':'5 · Reader','Text':'6 · Text size and appearance','Settings':'7 · Settings','Share':'8 · Share','Reminder':'9 · Reminder permission','States':'10 · First open and other states','Compare':'11 · iPhone and Android side by side','Tokens':'12 · Token changes for Android'}
    y=0; new=[]
    for k,t in titles.items():
        f=f'Android-{k}.dc.html'; w,ht=sizes[f]
        cv['boards'][f]={'x':0,'y':y,'w':w,'h':ht,'title':t,'page':'android'}; y+=ht+120; new.append(f)
        if k=='Main':
            cv['boards']['AndroidPrototype.dc.html']={'x':1520,'y':0,'w':412,'h':915,'title':'Live prototype (press Play)','is_interactive':True,'radius':44,'page':'android'}; new.append('AndroidPrototype.dc.html')
            y=915+120
    cv['order']=[f for f in cv['order'] if f not in new]+new
    return cv
if __name__=='__main__':
    src=sys.argv[1] if len(sys.argv)>1 else OUT+'canvas.json'
    json.dump(index(json.load(open(src))),open(OUT+'canvas.json','w'),indent=1,ensure_ascii=False)
    print(sizes)
