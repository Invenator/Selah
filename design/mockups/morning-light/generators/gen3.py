import html, sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from gen import head, tail, FR, NU, OUT
E=html.escape
CSS='''
.t{width:100%;border-collapse:separate;border-spacing:0;overflow:clip;border-radius:20px;background:#FFFFFF;box-shadow:0 1px 2px rgba(120,72,40,0.06),0 8px 24px rgba(120,72,40,0.07)}
.t th,.t td{padding:12px 14px;text-align:left;vertical-align:middle;border-bottom:1px solid #F1E7DD;font-family:'Nunito Sans',system-ui,sans-serif;font-size:15px;line-height:21px;color:#2B2420}
.t thead th{font-size:13px;font-weight:800;color:#5F544D;background:#FFF4EA}
.t tbody tr:last-child td,.t tbody tr:last-child th{border-bottom:0}'''
def sw(c): return f'<span style="display: inline-flex; align-items: center; gap: 10px"><span style="width: 22px; height: 22px; border-radius: 11px; background: {c}; box-shadow: inset 0 0 0 1px rgba(43,36,32,0.15)"></span><code style="font-family: ui-monospace, Menlo, monospace; font-size: 14px">{c}</code></span>'
rows=[
 ('Background','Page','#FFF8F1','—','#1B1A24','—'),
 ('Card','Cards, rows, path','#FFFFFF','with warm shadow','#262433','—'),
 ('Text','Body, titles','#2B2420','14.5 : 1','#F3EEE8','14.9 : 1'),
 ('Muted text','Dates, notes','#6E625A','5.6 : 1','#B3AAB8','7.7 : 1'),
 ('Header muted','Text on the sunrise','#5F544D','5.4 : 1 on rose','#B3AAB8','5.9 : 1 on dusk'),
 ('Accent','Buttons, links, icons','#B4492A','5.1 : 1; white on it 5.35','#F2A27E','8.4 : 1; dusk text on it 8.4'),
 ('Done tick','Read ticks','#3F7D5A','4.9 : 1 on card','#8CCFA8','9.5 : 1'),
 ('Outline','Control borders','#9A8E85','3.0 : 1','#7A7390','3.4 : 1 on card'),
 ('Verse card','Key verse, notes','#FFF1E6','text 13.8, accent 4.8','#2E2A3C','text 12.0, accent 6.8'),
 ('Sun gold','Today, the sun','#FFD700','dark text on it 10.9','#FFD700','dark text on it 10.9'),
 ('Hairline','Dividers','#F1E7DD','decorative','#34313F','decorative'),
]
crows=''.join(f'<tr><th scope="row" style="font-weight: 800">{E(a)}</th><td style="color: #5F544D">{E(b)}</td><td>{sw(c)}</td><td>{E(d)}</td><td>{sw(e)}</td><td>{E(f)}</td></tr>' for a,b,c,d,e,f in rows)
ctable=f'''<table class="t"><thead><tr><th scope="col" style="width: 15%">Token</th><th scope="col" style="width: 17%">Used for</th><th scope="col" style="width: 15%">Dawn</th><th scope="col" style="width: 19%">Contrast</th><th scope="col" style="width: 15%">Dusk</th><th scope="col" style="width: 19%">Contrast</th></tr></thead><tbody>{crows}</tbody></table>'''
grads=[('Morning','linear-gradient(165deg, #E6E2F5 0%, #FBD3D0 50%, #FFE3C7 100%)','linear-gradient(165deg, #2A2540 0%, #3B2A3A 100%)'),('Afternoon','linear-gradient(165deg, #FFF1DC 0%, #FFE3C7 55%, #FFEBDD 100%)','linear-gradient(165deg, #2E2A45 0%, #3B2E3E 100%)'),('Evening','linear-gradient(165deg, #DCD6F0 0%, #E6E2F5 40%, #FBD3D0 100%)','linear-gradient(165deg, #201D33 0%, #2A2540 55%, #3B2A3A 100%)')]
gcards=''.join(f'<div style="flex: 1; display: flex; flex-direction: column; gap: 8px"><div style="height: 90px; border-radius: 20px; background: {a}; display: flex; align-items: flex-end; padding: 12px 14px; box-sizing: border-box"><span class="fr" style="font-family: {FR}; font-size: 20px; font-weight: 500; color: #2B2420">Good {n.lower()}</span></div><div style="height: 56px; border-radius: 20px; background: {b}; display: flex; align-items: center; padding: 0 14px"><span style="font-family: {NU}; font-size: 14px; font-weight: 700; color: #F3EEE8">{n}, Dusk</span></div></div>' for n,a,b in grads)
type_rows=[
 ('Greeting',FR,'36 / 42, weight 500','Good morning',36,500,''),
 ('Title',FR,'28 / 34, weight 600 (26 to 34 with text size)','It is time to go forward',28,600,''),
 ('Large title',FR,'34 / 41, weight 600','Past',34,600,''),
 ('Key verse',FR,'18 / 27 (16 to 24 with text size)','Now therefore arise, go over this Jordan',18,400,''),
 ('Blessing',FR,'20 / 29, italic','God bless you.',20,400,'font-style: italic;'),
 ('Body',NU,'17 / 26 · sizes 15, 16, 17, 20, 23','The time to go forward does not always look like it.',17,400,''),
 ('Label',NU,'14 to 16, weight 700, sentence case',"Today's path",15,700,''),
 ('Caption',NU,'13 / 18','All 18 devotionals are saved on this phone.',13,400,''),
]
trows=''.join(f'<tr><th scope="row" style="font-weight: 800">{E(a)}</th><td style="color: #5F544D">{E("Fraunces" if f==FR else "Nunito Sans")} · {E(spec)}</td><td><span class="{"fr" if f==FR else ""}" style="font-family: {f}; font-size: {sz}px; line-height: 1.25; font-weight: {wt}; {extra} color: #2B2420">{E(sample)}</span></td></tr>' for a,f,spec,sample,sz,wt,extra in type_rows)
ttable=f'<table class="t"><thead><tr><th scope="col" style="width: 16%">Style</th><th scope="col" style="width: 34%">Font and size (pt)</th><th scope="col" style="width: 50%">Sample</th></tr></thead><tbody>{trows}</tbody></table>'
def ul(items): return '<ul style="margin: 0; padding-left: 20px; display: flex; flex-direction: column; gap: 8px">'+''.join(f'<li style="font-family: {NU}; font-size: 16px; line-height: 24px; color: #2B2420">{E(i)}</li>' for i in items)+'</ul>'
def card(title, inner): return f'<section style="padding: 26px 28px; border-radius: 24px; background: #FFFFFF; box-shadow: 0 1px 2px rgba(120,72,40,0.06), 0 8px 24px rgba(120,72,40,0.07); display: flex; flex-direction: column; gap: 14px"><h3 class="fr" style="margin: 0; font-family: {FR}; font-size: 24px; line-height: 30px; font-weight: 600; color: #2B2420">{E(title)}</h3>{inner}</section>'
def h(t): return f'<h3 class="fr" style="margin: 0; font-family: {FR}; font-size: 28px; line-height: 34px; font-weight: 600; color: #2B2420">{E(t)}</h3>'
shape=card('Spacing and shape', ul(['8 pt grid. Side margins 20 pt. Card padding 18 to 20 pt.','Cards 24 pt corners. Buttons 16 pt. Sheets 28 pt.','Chips, day markers and the tab bar are fully round.','Soft warm shadows on cards: low opacity, large blur. No hard edges.','Touch targets at least 44 × 44 pt.']))
motion=card('Motion', ul(['Pages and sheets slide in softly, about 250 to 300 ms, with a slight spring.','Ticks fill gently when a part is done.','With Reduce Motion on, everything appears without moving.']))
assume=card('Assumptions', ul(['Titles for Dec 1 to 17 are placeholders. Their verses are real KJV text.','Read times (1, 4 and 2 minutes) are estimates.','Read ticks are kept on the phone only. No account needed, no streaks or counts.','The share picture uses part of the key verse (Joshua 1:2) so it fits a square.','The suggested reminder time is 6:30 AM.','Fraunces and Nunito Sans are free fonts (OFL). The Poppins knob shows the church font.']))
notdone=card('Not built yet', ul(['Lock-screen notification and app icon.','Edge-swipe back (the back button works).','iPad. The Android version is on its own page.']))
spec=card('Before this theme could be chosen', ul(["Today's path and Day complete are not in the ui-flows spec yet. Choosing this theme means adding them there first.",'Three colours were adjusted to pass contrast: header muted text (#5F544D), the dusk outline (#7A7390) and the verse reference on the share picture (#963A1E).']))
W,H=1440,2690
s=head('Colours, type and notes',CSS)+f'''<div style="width: {W}px; height: {H}px; box-sizing: border-box; padding: 64px; background: #F8F0E8; display: flex; flex-direction: column; gap: 36px">
<header style="display: flex; flex-direction: column; gap: 10px">
<h2 class="fr" style="margin: 0; font-family: {FR}; font-size: 42px; line-height: 50px; font-weight: 600; letter-spacing: -0.02em; color: #2B2420"><span style="color: #B4492A">10</span> · Colours, type and notes</h2>
<p style="margin: 0; max-width: 980px; font-family: {NU}; font-size: 19px; line-height: 28px; color: #5F544D">The final values for Morning Light. Contrast is checked against the surface each colour sits on, and every pair passes WCAG AA in both modes.</p>
</header>
{h('Colours')}
{ctable}
{h('The sky through the day')}
<div style="display: flex; gap: 20px">{gcards}</div>
<p style="margin: -16px 0 0; font-family: {NU}; font-size: 15px; line-height: 22px; color: #5F544D">Decorative only. Text keeps at least 10.8 : 1 on every stop.</p>
{h('Type')}
{ttable}
<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 24px">
{shape}{motion}{assume}{notdone}
</div>
{spec}
</div>
'''+tail(W,H)
open(OUT+'Tokens.dc.html','w').write(s)
print('ok')
