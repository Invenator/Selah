import html, sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from gen import head, tail, phone, FR, NU, OUT
E=html.escape
# ---------- Cover ----------
W,H=1440,874
sw=[('#FFF8F1','Cream'),('#B4492A','Terracotta'),('#FFD700','Sun gold'),('#3F7D5A','Done green'),('#1B1A24','Dusk')]
sws=''.join(f'<div style="display: flex; flex-direction: column; align-items: center; gap: 8px"><span style="width: 52px; height: 52px; border-radius: 26px; background: {c}; box-shadow: 0 0 0 1px rgba(43,36,32,0.12), 0 6px 14px rgba(120,72,40,0.12)"></span><span style="font-family: {NU}; font-size: 13px; font-weight: 700; color: #4A403A">{n}</span></div>' for c,n in sw)
s=head('Selah, Morning Light, cover')+f'''<div style="position: relative; width: {W}px; height: {H}px; overflow: hidden; box-sizing: border-box; background: linear-gradient(160deg, #E6E2F5 0%, #FBD3D0 48%, #FFE3C7 100%)">
<div aria-hidden="true" style="position: absolute; left: 1010px; top: 120px; width: 220px; height: 220px; border-radius: 110px; background: radial-gradient(circle at 40% 38%, #FFE866 0%, #FFD700 62%, #F7C600 100%); box-shadow: 0 0 0 40px rgba(255,215,0,0.14), 0 0 0 90px rgba(255,215,0,0.07), 0 0 200px 80px rgba(255,200,80,0.35)"></div>
<div style="position: absolute; left: 88px; top: 96px; width: 600px; display: flex; flex-direction: column">
<p style="margin: 0; font-family: {NU}; font-size: 18px; line-height: 24px; font-weight: 800; color: #5F544D">Selah · Theme 3 of 3 · iOS</p>
<h1 class="fr" style="margin: 18px 0 0; font-family: {FR}; font-size: 104px; line-height: 104px; font-weight: 500; letter-spacing: -0.035em; color: #2B2420">Morning Light</h1>
<p class="fr" style="margin: 28px 0 0; font-family: {FR}; font-size: 28px; line-height: 38px; color: #2B2420">The feeling of a quiet sunrise: warm, hopeful and welcoming, for the first few minutes of the day.</p>
<p style="margin: 22px 0 0; font-family: {NU}; font-size: 18px; line-height: 28px; color: #4A403A">A soft dawn glow at the top of Today that changes with the time of day, calm cream pages for reading, rounded cards with gentle shadows, and the church's gold kept for the sun and today's date.</p>
<div style="margin-top: 40px; display: flex; gap: 22px">{sws}</div>
<p style="margin: 48px 0 0; font-family: {NU}; font-size: 17px; line-height: 26px; color: #4A403A"><b style="font-weight: 800; color: #2B2420">To try it:</b> press Play on the live phone to the right of this cover, then tap around.</p>
</div>
<div style="position: absolute; left: 760px; top: 96px; display: flex; gap: 40px">
{phone({'screen':'today'},0.78)}
<div style="margin-top: 60px">{phone({'screen':'read','anchor':'verse','dark':'true','done':'some'},0.78)}</div>
</div>
</div>
'''+tail(W,H)
open(OUT+'Main.dc.html','w').write(s)

# ---------- Flow map ----------
SC=0.3
def thumb(props, cap):
    return f'<figure style="margin: 0; width: 121px; display: flex; flex-direction: column; gap: 12px; flex: 0 0 auto">{phone(props,SC)}<figcaption style="font-family: {NU}; font-size: 13px; line-height: 17px; font-weight: 700; color: #2B2420; text-align: center">{E(cap)}</figcaption></figure>'
def arrow(two=False):
    left='<path d="M14 6l-8 6 8 6"/>' if two else ''
    return f'<div aria-hidden="true" style="flex: 0 0 auto; width: 64px; height: 262px; display: flex; align-items: center; justify-content: center; color: #B4492A"><svg width="56" height="24" viewBox="0 0 56 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M6 12h44"/><path d="M42 6l8 6-8 6"/>{left}</svg></div>'
def lane(title, desc, items):
    parts=[]
    for i,(p,c,two) in enumerate(items):
        if i: parts.append(arrow(two))
        parts.append(thumb(p,c))
    return f'''<section style="display: flex; gap: 40px; align-items: flex-start; padding: 28px 32px; border-radius: 28px; background: #FFFFFF; box-shadow: 0 1px 2px rgba(120,72,40,0.06), 0 10px 30px rgba(120,72,40,0.08)">
<div style="flex: 0 0 240px; padding-top: 8px"><h3 class="fr" style="margin: 0; font-family: {FR}; font-size: 26px; line-height: 32px; font-weight: 600; color: #2B2420">{E(title)}</h3><p style="margin: 8px 0 0; font-family: {NU}; font-size: 15px; line-height: 22px; color: #5F544D">{E(desc)}</p></div>
<div style="display: flex; align-items: flex-start">{''.join(parts)}</div>
</section>
'''
lanes=[
 ('First open','Shown once, then straight to today.',[({'screen':'welcome'},'Welcome',0),({'screen':'today'},'Today',0)]),
 ('Read today','Follow the path, then a calm finish.',[({'screen':'today'},'Today',0),({'screen':'read','anchor':'devo','done':'some'},'Reading',0),({'screen':'complete'},'Day complete',0),({'screen':'complete','sheet':'alert'},'Reminder prompt',0)]),
 ('Browse the past','Any date opens in the Reader. Share from there.',[({'screen':'today'},'Today',0),({'screen':'past'},'Past',1),({'screen':'reader','date':'18'},'Reader',0),({'screen':'read','sheet':'sharePreview'},'Share preview',0),({'screen':'read','sheet':'shareSheet'},'Share sheet',0)]),
 ('Reading comfort','Aa from Today’s reading or the Reader.',[({'screen':'reader','date':'18'},'Reader',0),({'screen':'reader','date':'18','sheet':'aa'},'Aa sheet',0),({'screen':'reader','date':'18','textStep':'5','anchor':'devo'},'Larger text',0)]),
 ('Daily reminder','Explain first, then the iPhone asks.',[({'screen':'settings'},'Settings',0),({'screen':'settings','sheet':'pre'},'Why a reminder',0),({'screen':'settings','sheet':'alert'},'Permission',0),({'screen':'settings','reminder':'on','wheel':'true'},'Reminder time',0)]),
]
FW,FH=1360,2160
s=head('Flow map')+f'''<div style="width: {FW}px; height: {FH}px; box-sizing: border-box; padding: 64px; background: #F8F0E8; display: flex; flex-direction: column; gap: 28px">
<header style="display: flex; flex-direction: column; gap: 10px; margin-bottom: 12px">
<h2 class="fr" style="margin: 0; font-family: {FR}; font-size: 42px; line-height: 50px; font-weight: 600; letter-spacing: -0.02em; color: #2B2420">Flow map</h2>
<p style="margin: 0; max-width: 980px; font-family: {NU}; font-size: 19px; line-height: 28px; color: #5F544D">How someone moves through the app. Each row is one thing a reader wants to do. The two-way arrow means Today and Past switch with the tabs at the bottom.</p>
</header>
{''.join(lane(*l) for l in lanes)}
</div>
'''+tail(FW,FH)
open(OUT+'FlowMap.dc.html','w').write(s)
print('ok')
