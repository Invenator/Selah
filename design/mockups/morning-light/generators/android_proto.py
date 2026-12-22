import os, re
HERE=os.path.dirname(os.path.abspath(__file__))
P=os.path.join(HERE, '..', 'project', '')
ios=open(P+'Prototype.dc.html').read()
def cut(a,b):
    i=ios.index(a); return ios[i:ios.index(b,i)]
CONTENT=cut('const TODAY = 18;','const SIZES =')          # body, key verse, placeholder list: one source for both platforms
HDR=cut('const HDR = {','const SUN =')
GREET=cut('const GREET =','function bool')
THEME=cut('function theme(dark) {','function devo(day)')
DEVO=cut('function devo(day) {','class Component')
VERSE=re.search(r'>(Now after the death of Moses[^<]+)<',ios).group(1)
QUOTE=re.search(r'<svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor".*?</svg>',ios).group(0)

F="font-family: {{fUi}}"
S="font-family: 'Fraunces', Georgia, serif"
SYS="font-family: Roboto, system-ui, sans-serif"
def ic(d,s=24,w=1.8,extra=''):
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"{extra}>{d}</svg>'
CAL='<rect x="3.5" y="5" width="17" height="15.5" rx="4"/><path d="M3.5 10h17M8 3v4M16 3v4"/>'
UP='<path d="M20 12H4.5M11 5.5L4.5 12l6.5 6.5"/>'
SHARE='<circle cx="18" cy="5.5" r="2.4"/><circle cx="6" cy="12" r="2.4"/><circle cx="18" cy="18.5" r="2.4"/><path d="M8.1 10.9l7.8-4.3M8.1 13.1l7.8 4.3"/>'
BELL='<path d="M6 16.5V11a6 6 0 0 1 12 0v5.5l1.5 2h-15z"/><path d="M10 20.5a2 2 0 0 0 4 0"/>'
CHECK='<path d="M5 12.5l4.5 4.5L19 7.5"/>'
CHEV='<path d="M9 4.5l7.5 7.5L9 19.5"/>'
BOOK='<path d="M12 6.5C10.5 5 8 4.5 4.5 4.5v13c3.5 0 6 .5 7.5 2 1.5-1.5 4-2 7.5-2v-13c-3.5 0-6 .5-7.5 2zM12 6.5v13"/>'
MARK='<path d="M7 4.5h10a1 1 0 0 1 1 1v14l-6-3.5-6 3.5v-14a1 1 0 0 1 1-1z"/>'
CANDLE='<path d="M12 3.5c1.6 1.9 2.2 3.1 2.2 4.2a2.2 2.2 0 0 1-4.4 0c0-1.1.6-2.3 2.2-4.2zM9 12h6v8.5H9zM7 20.5h10"/>'
SUNBG='radial-gradient(circle at 40% 38%, #FFE866 0%, #FFD700 62%, #F7C600 100%)'
CENTER='display: flex; align-items: center; justify-content: center'
def iconbtn(label,fn,inner,color='{{t.ink}}'):
    return f'<button class="b" aria-label="{label}" onClick="{{{{{fn}}}}}" style="flex: 0 0 auto; width: 48px; height: 48px; border-radius: 24px; {CENTER}; color: {color}">{inner}</button>'
def primary(label,fn,mt=20,extra='',icon=''):
    return f'<button class="b m" onClick="{{{{{fn}}}}}" style="margin-top: {mt}px; width: 100%; min-height: 56px; padding: 10px 20px; box-sizing: border-box; border-radius: 16px; background: {{{{t.accent}}}}; color: {{{{t.onAccent}}}}; {CENTER}; gap: 10px; {F}; font-size: #17; line-height: 1.3; font-weight: 700; text-align: center; box-shadow: {{{{t.btnShadow}}}}; {extra}">{icon}{label}</button>'
def textbtn(label,fn,mt=8):
    return f'<button class="b" onClick="{{{{{fn}}}}}" style="margin-top: {mt}px; width: 100%; min-height: 48px; border-radius: 16px; {F}; font-size: #16; line-height: 1.3; font-weight: 700; color: {{{{t.accent}}}}; text-align: center">{label}</button>'
ARROW=ic('<path d="M5 12h14M13 6l6 6-6 6"/>',18,2.2)
def rowicon(inner,bg='{{t.accentTint}}',c='{{t.accent}}'):
    return f'<span style="flex: 0 0 auto; width: 32px; height: 32px; border-radius: 16px; background: {bg}; color: {c}; {CENTER}">{inner}</span>'
def lv(label,value):
    return f'<span style="flex: 1; min-width: 0; display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 0 12px; padding: 8px 0"><span style="{F}; font-size: #16; line-height: 1.35; font-weight: 600; color: {{{{t.ink}}}}">{label}</span>{value}</span>'
def val(v): return f'<span style="{F}; font-size: #15; line-height: 1.35; color: {{{{t.ink2}}}}">{v}</span>'
CHV=f'<span style="flex: 0 0 auto; color: {{{{t.outline}}}}; display: flex">{ic(CHEV,14,2.6)}</span>'
ROW='width: 100%; min-height: 56px; padding: 0 16px; box-sizing: border-box; display: flex; align-items: center; gap: 14px'
HAIR='<div style="margin-left: 62px; height: 1px; background: {{t.hair}}"></div>'
def group(t): return f'<h2 style="margin: 24px 0 8px; padding: 0 24px; {F}; font-size: #14; line-height: 1.3; font-weight: 700; color: {{{{t.ink2}}}}">{t}</h2>'
CARD='border-radius: 24px; background: {{t.card}}; box-shadow: {{t.shadowSoft}}; overflow: hidden'
def cond(v,inner,ph='false'): return f'<sc-if value="{{{{{v}}}}}" hint-placeholder-val="{{{{ {ph} }}}}">{inner}</sc-if>'
def verse(txt,ref,anchor='',mt=16):
    return f'''<section {anchor}aria-label="Key verse" style="margin-top: {mt}px; border-radius: 24px; background: {{{{t.verseBg}}}}; padding: 20px 20px 22px">
<p style="margin: 0; display: flex; align-items: center; gap: 8px; {F}; font-size: #14; line-height: 1.3; font-weight: 700; color: {{{{t.ink2}}}}"><span style="color: {{{{t.accent}}}}; display: flex">{QUOTE}</span>Key verse</p>
<p class="fr" style="margin: 12px 0 0; {S}; font-size: {{{{fs.verse}}}}px; line-height: 1.5; font-weight: 400; color: {{{{t.ink}}}}">{txt}</p>
<p style="margin: 14px 0 0; {F}; font-size: #14; line-height: 1.4; font-weight: 700; color: {{{{t.accent}}}}">{ref} · KJV</p>
</section>'''

TODAY=f'''<div style="position: absolute; inset: 0; visibility: {{{{visToday}}}}">
<div aria-hidden="true" style="position: absolute; left: 0; right: 0; top: 0; height: 48px; z-index: 10; background: {{{{t.barTint}}}}; opacity: {{{{todayBarOp}}}}; transition: opacity 200ms"></div>
<div ref="{{{{setTodayEl}}}}" onScroll="{{{{onTodayScroll}}}}" style="position: absolute; inset: 0; overflow-y: auto">
<div style="position: relative; background: {{{{hdrBg}}}}; overflow: hidden; padding-bottom: 80px">
<div aria-hidden="true" style="position: absolute; top: {{{{sun.top}}}}; bottom: {{{{sun.bottom}}}}; right: {{{{sun.right}}}}px; width: {{{{sun.size}}}}px; height: {{{{sun.size}}}}px; border-radius: 50%; background: {SUNBG}; box-shadow: 0 0 0 16px rgba(255,215,0,0.16), 0 0 0 34px rgba(255,215,0,0.08), 0 0 80px 30px rgba(255,200,80,0.35)"></div>
<div aria-hidden="true" style="position: absolute; left: 0; right: 0; bottom: 0; height: 90px; background: linear-gradient(180deg, {{{{t.bgClear}}}} 0%, {{{{t.bg}}}} 100%)"></div>
<div style="position: relative; padding: 48px 8px 0 20px">
<div style="display: flex; align-items: center; justify-content: space-between; min-height: 48px"><p style="margin: 0; display: flex; flex-wrap: wrap; align-items: baseline; gap: 0 8px"><span class="fr" style="{S}; font-size: #20; line-height: 1.2; font-weight: 600; letter-spacing: -0.01em; color: {{{{t.ink}}}}">Selah</span><span style="{F}; font-size: #13; line-height: 1.4; font-weight: 600; color: {{{{t.hdrInk2}}}}">God's Embassy</span></p>{iconbtn('Choose a date','openMonth',ic(CAL))}</div>
<p class="fr" style="margin: 28px 0 0; {S}; font-size: #36; line-height: 1.17; font-weight: 500; letter-spacing: -0.02em; color: {{{{t.ink}}}}">{{{{greeting}}}}</p>
<p style="margin: 4px 0 0; {F}; font-size: #16; line-height: 1.4; font-weight: 600; color: {{{{t.hdrInk2}}}}">Friday, December 18</p>
</div>
</div>
<div role="group" aria-label="This week" style="position: relative; z-index: 2; margin: -44px 20px 0; padding: 8px 4px; border-radius: 24px; background: {{{{t.card}}}}; box-shadow: {{{{t.shadow}}}}; display: grid; grid-template-columns: repeat(7, minmax(0, 1fr))">
<sc-for list="{{{{week}}}}" as="d" hint-placeholder-count="7"><button class="b" aria-label="{{{{d.aria}}}}" disabled="{{{{d.disabled}}}}" onClick="{{{{d.pick}}}}" style="min-height: 64px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 4px; opacity: {{{{d.opacity}}}}; cursor: {{{{d.cursor}}}}"><span style="{F}; font-size: #12; line-height: 1.3; font-weight: 600; color: {{{{t.ink2}}}}">{{{{d.letter}}}}</span><span style="width: 40px; height: 40px; border-radius: 20px; {CENTER}; {F}; font-size: #16; line-height: 1; font-weight: {{{{d.weight}}}}; background: {{{{d.bg}}}}; color: {{{{d.color}}}}; box-shadow: {{{{d.glow}}}}">{{{{d.num}}}}</span></button></sc-for>
</div>
{cond('isOffline',f"""<div role="status" style="margin: 14px 20px 0; padding: 10px 16px; border-radius: 22px; background: {{{{t.verseBg}}}}; display: flex; gap: 10px; align-items: center; color: {{{{t.ink2}}}}">{ic('<path d="M3 3l18 18"/><path d="M8.5 13.5a5 5 0 0 1 7 0M5 10a10 10 0 0 1 4-2.3M14.5 7.6A10 10 0 0 1 19 10"/><circle cx="12" cy="17.5" r="1" fill="currentColor"/>',18)}<span style="{F}; font-size: #14; line-height: 1.35; font-weight: 600">You're offline. Saved devotionals still open.</span></div>""")}
{cond('todayNormal',f"""<div style="padding: 24px 20px 0">
<h1 class="fr" style="margin: 0; {S}; font-size: {{{{fs.title}}}}px; line-height: 1.2; font-weight: 600; letter-spacing: -0.015em; color: {{{{t.ink}}}}">It is time to go forward</h1>
<p style="margin: 6px 0 0; {F}; font-size: #14; line-height: 1.4; color: {{{{t.ink2}}}}">God's Embassy | Daily Devotional</p>
<section aria-label="Today's path" style="margin-top: 20px; border-radius: 24px; background: {{{{t.card}}}}; box-shadow: {{{{t.shadow}}}}; padding: 6px 0">
<div style="display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 0 12px; padding: 12px 18px 6px"><h2 style="margin: 0; {F}; font-size: #15; line-height: 1.35; font-weight: 700; color: {{{{t.ink}}}}">Today's path</h2><span style="{F}; font-size: #13; line-height: 1.4; color: {{{{t.ink2}}}}">About 7 minutes</span></div>
<sc-for list="{{{{path}}}}" as="p" hint-placeholder-count="3"><div style="display: flex; align-items: center; padding-right: 8px"><button class="b" onClick="{{{{p.open}}}}" aria-label="{{{{p.aria}}}}" style="flex: 1; min-width: 0; min-height: 60px; padding-left: 16px; display: flex; align-items: center; gap: 14px"><span style="flex: 0 0 auto; width: 38px; height: 38px; border-radius: 19px; background: {{{{t.accentTint}}}}; color: {{{{t.accent}}}}; {CENTER}">{cond('p.isVerse',ic(MARK,20),'true')}{cond('p.isDevo',ic(BOOK,20))}{cond('p.isPrayer',ic(CANDLE,20))}</span><span style="flex: 1; min-width: 0; min-height: 60px; display: flex; flex-wrap: wrap; align-items: center; align-content: center; justify-content: space-between; gap: 0 10px; border-top: {{{{p.divider}}}}"><span style="{F}; font-size: #16; line-height: 1.35; font-weight: 700; color: {{{{t.ink}}}}">{{{{p.label}}}}</span><span style="{F}; font-size: #14; line-height: 1.4; color: {{{{t.ink2}}}}">{{{{p.time}}}}</span></span></button><button class="b" role="checkbox" aria-checked="{{{{p.checked}}}}" aria-label="{{{{p.tickAria}}}}" onClick="{{{{p.toggle}}}}" style="flex: 0 0 auto; width: 48px; height: 48px; border-radius: 24px; {CENTER}"><span style="width: 28px; height: 28px; border-radius: 14px; box-sizing: border-box; border: {{{{p.ring}}}}; background: {{{{p.fill}}}}; color: {{{{t.onTick}}}}; {CENTER}; transition: background-color 280ms ease">{ic(CHECK,16,2.6,' style="opacity: {{p.checkOp}}; transform: scale({{p.checkScale}}); transition: transform 300ms cubic-bezier(.34,1.56,.64,1), opacity 200ms"')}</span></button></div></sc-for>
</section>
{verse(VERSE,'Joshua 1:1–2')}
{cond('notAllDone',primary('{{startLabel}}'+ARROW,'startReading'),'true')}
{cond('allDone',f'''<div class="fade" style="margin-top: 20px; padding: 16px 18px; border-radius: 24px; background: {{{{t.tickBg}}}}; display: flex; gap: 12px; align-items: center"><span style="flex: 0 0 auto; width: 32px; height: 32px; border-radius: 16px; background: {{{{t.tick}}}}; color: {{{{t.onTick}}}}; {CENTER}">{ic(CHECK,18,2.6)}</span><span style="flex: 1; {F}; font-size: #15; line-height: 1.4; color: {{{{t.ink}}}}"><b style="font-weight: 700">You've finished today.</b> Tomorrow's devotional will be here in the morning.</span></div>'''+textbtn('Read it again','startReading',10))}
</div>""",'true')}
{cond('isEmpty',f"""<div style="margin: 24px 20px 0; padding: 32px 24px 26px; border-radius: 24px; background: {{{{t.card}}}}; box-shadow: {{{{t.shadow}}}}; display: flex; flex-direction: column; align-items: center; text-align: center">
<div aria-hidden="true" style="width: 64px; height: 64px; position: relative; overflow: hidden"><div style="position: absolute; left: 12px; top: 24px; width: 40px; height: 40px; border-radius: 20px; background: #FFD700; box-shadow: 0 0 0 8px rgba(255,215,0,0.18)"></div><div style="position: absolute; left: 0; right: 0; top: 46px; height: 2px; background: {{{{t.outline}}}}"></div><div style="position: absolute; left: 0; right: 0; top: 48px; bottom: 0; background: {{{{t.card}}}}"></div></div>
<p class="fr" style="margin: 10px 0 0; {S}; font-size: #23; line-height: 1.26; font-weight: 600; color: {{{{t.ink}}}}">Today's devotional isn't here yet</p>
<p style="margin: 8px 0 0; {F}; font-size: #15; line-height: 1.47; color: {{{{t.ink2}}}}">It usually arrives early in the morning. Yesterday's is ready to read while you wait.</p>
{primary("Read yesterday's devotional",'openYesterday',22)}
</div>""")}
{cond('isError',f"""<div style="margin: 24px 20px 0; padding: 32px 24px 22px; border-radius: 24px; background: {{{{t.card}}}}; box-shadow: {{{{t.shadow}}}}; display: flex; flex-direction: column; align-items: center; text-align: center">
<span style="width: 56px; height: 56px; border-radius: 28px; background: {{{{t.accentTint}}}}; color: {{{{t.accent}}}}; {CENTER}">{ic('<path d="M4 12a8 8 0 0 1 13.7-5.6L20 8.5"/><path d="M20 4v4.5h-4.5"/><path d="M20 12a8 8 0 0 1-13.7 5.6L4 15.5"/><path d="M4 20v-4.5h4.5"/>',26)}</span>
<p class="fr" style="margin: 16px 0 0; {S}; font-size: #23; line-height: 1.26; font-weight: 600; color: {{{{t.ink}}}}">We couldn't get new devotionals</p>
<p style="margin: 8px 0 0; {F}; font-size: #15; line-height: 1.47; color: {{{{t.ink2}}}}">Check your connection and try again. Everything saved on this phone still opens.</p>
{primary('Try again','retry',22)}{textbtn('Read past devotionals','goPast',6)}
</div>""")}
<div style="height: {{{{navPad}}}}px"></div>
</div>
</div>'''

def bigbar(title,flag_op,big_op,action=''):
    return f'''<div style="position: absolute; left: 0; right: 0; top: 0; z-index: 10; padding: 48px 8px 0; background: {{{{{flag_op}Bg}}}}; transition: background-color 200ms">
<div style="min-height: 64px; display: flex; align-items: center; justify-content: space-between"><span class="fr" aria-hidden="true" style="padding-left: 12px; {S}; font-size: #22; line-height: 1.27; font-weight: 600; color: {{{{t.ink}}}}; opacity: {{{{{flag_op}Op}}}}; transition: opacity 180ms">{title}</span>{action}</div>
</div>'''
PAST=f'''<div style="position: absolute; inset: 0; background: {{{{t.bg}}}}; visibility: {{{{visPast}}}}">
{bigbar('Past','pastBar','',iconbtn('Choose a date','openMonth',ic(CAL)))}
<div ref="{{{{setPastEl}}}}" data-scroll="past" onScroll="{{{{onPastScroll}}}}" style="position: absolute; inset: 0; overflow-y: auto; padding-top: 112px; box-sizing: border-box">
<h1 class="fr" style="margin: 0; padding: 0 20px 4px; {S}; font-size: #34; line-height: 1.2; font-weight: 600; letter-spacing: -0.02em; color: {{{{t.ink}}}}">Past</h1>
<p style="margin: 0; padding: 0 20px; {F}; font-size: #15; line-height: 1.4; color: {{{{t.ink2}}}}">Every devotional, newest first.</p>
<h2 style="margin: 0; padding: 20px 20px 10px; {F}; font-size: #15; line-height: 1.35; font-weight: 700; color: {{{{t.ink}}}}">December 2026</h2>
<div role="list" style="padding: 0 20px; display: flex; flex-direction: column; gap: 10px">
<sc-for list="{{{{past}}}}" as="row" hint-placeholder-count="8"><div role="listitem"><button class="b" onClick="{{{{row.open}}}}" aria-label="{{{{row.aria}}}}" style="width: 100%; min-height: 76px; padding: 12px 14px 12px 12px; box-sizing: border-box; border-radius: 24px; background: {{{{t.card}}}}; box-shadow: {{{{t.shadowSoft}}}}; display: flex; align-items: center; gap: 14px; text-align: left"><span style="flex: 0 0 auto; width: {{{{z.day}}}}px; height: {{{{z.day}}}}px; border-radius: 50%; background: {{{{row.circleBg}}}}; display: flex; flex-direction: column; align-items: center; justify-content: center"><span style="{F}; font-size: #11; line-height: 1.18; font-weight: 700; color: {{{{row.circleInk2}}}}">{{{{row.wd}}}}</span><span class="fr" style="{S}; font-size: #20; line-height: 1.1; font-weight: 600; color: {{{{row.circleInk}}}}">{{{{row.day}}}}</span></span><span style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 2px"><span style="{F}; font-size: #16; line-height: 1.31; font-weight: 700; color: {{{{t.ink}}}}">{{{{row.title}}}}</span><span style="{F}; font-size: #13; line-height: 1.4; color: {{{{t.ink2}}}}">{{{{row.ref}}}}</span>{cond('row.todayBelow',f'<span style="margin-top: 4px; align-self: flex-start; padding: 2px 10px; border-radius: 14px; background: #FFD700; {F}; font-size: #12; line-height: 1.4; font-weight: 700; color: #2B2420">Today</span>')}</span>{cond('row.todayEnd',f'<span style="flex: 0 0 auto; padding: 3px 11px; border-radius: 14px; background: #FFD700; {F}; font-size: #12; line-height: 1.4; font-weight: 700; color: #2B2420">Today</span>')}{cond('row.read',f'<span style="flex: 0 0 auto; width: 24px; height: 24px; border-radius: 12px; background: {{{{t.tickBg}}}}; color: {{{{t.tick}}}}; {CENTER}">{ic(CHECK,14,3)}</span>')}{cond('row.chev',f'<span style="flex: 0 0 auto; width: 24px; {CENTER}; color: {{{{t.outline}}}}">{ic(CHEV,14,2.6)}</span>','true')}</button></div></sc-for>
</div>
<p style="margin: 22px 20px 0; display: flex; gap: 8px; align-items: center; justify-content: center; {F}; font-size: #13; line-height: 1.4; color: {{{{t.ink2}}}}"><span style="flex: 0 0 auto; color: {{{{t.tick}}}}; display: flex">{ic(CHECK,16,2.4)}</span>All 18 devotionals are saved on this phone.</p>
<div style="height: {{{{navPad}}}}px"></div>
</div>
</div>'''

SUNI='<circle cx="12" cy="12" r="4" fill="currentColor"/><path d="M12 2.5v2M12 19.5v2M2.5 12h2M19.5 12h2M5.3 5.3l1.4 1.4M17.3 17.3l1.4 1.4M5.3 18.7l1.4-1.4M17.3 6.7l1.4-1.4"/>'
MOON='<path d="M19 14.5A7.5 7.5 0 0 1 9.5 5a7.5 7.5 0 1 0 9.5 9.5z" fill="currentColor"/>'
SETTINGS=f'''<div style="position: absolute; inset: 0; background: {{{{t.bg}}}}; visibility: {{{{visSettings}}}}">
{bigbar('Settings','setBar','')}
<div ref="{{{{setSetEl}}}}" data-scroll="settings" onScroll="{{{{onSetScroll}}}}" style="position: absolute; inset: 0; overflow-y: auto; padding-top: 112px; box-sizing: border-box">
<h1 class="fr" style="margin: 0; padding: 0 20px 2px; {S}; font-size: #34; line-height: 1.2; font-weight: 600; letter-spacing: -0.02em; color: {{{{t.ink}}}}">Settings</h1>
{group('Reading')}
<div style="margin: 0 20px; {CARD}">
<button class="b" onClick="{{{{openAa}}}}" style="{ROW}">{rowicon("<span style=\"font-family: 'Fraunces', Georgia, serif; font-size: 15px; font-weight: 600\">Aa</span>")}{lv('Text size',val('{{sizeName}}'))}{CHV}</button>
{HAIR}
<button class="b" onClick="{{{{openAa}}}}" style="{ROW}">{rowicon(ic('<circle cx="12" cy="12" r="8"/><path d="M12 4a8 8 0 0 0 0 16z" fill="currentColor"/>',18,1.9))}{lv('Appearance',val('{{appearanceName}}'))}{CHV}</button>
</div>
{group('Daily reminder')}
<div style="margin: 0 20px; {CARD}">
<button class="b" role="switch" aria-checked="{{{{remAria}}}}" aria-label="Daily reminder" onClick="{{{{toggleReminder}}}}" style="{ROW}">{rowicon(ic(BELL,18,1.9))}<span style="flex: 1; padding: 8px 0; {F}; font-size: #16; line-height: 1.35; font-weight: 600; color: {{{{t.ink}}}}">Daily reminder</span><span aria-hidden="true" style="flex: 0 0 auto; position: relative; width: 52px; height: 32px; border-radius: 16px; box-sizing: border-box; background: {{{{sw.track}}}}; border: 2px solid {{{{sw.line}}}}; transition: background-color 250ms"><span style="position: absolute; top: 50%; left: {{{{sw.left}}}}px; width: {{{{sw.size}}}}px; height: {{{{sw.size}}}}px; margin-top: {{{{sw.mt}}}}px; border-radius: 12px; background: {{{{sw.knob}}}}; color: {{{{t.accent}}}}; {CENTER}; transition: left 280ms cubic-bezier(.34,1.4,.64,1), width 200ms, height 200ms, margin 200ms">{cond('remOn',ic(CHECK,16,2.8))}</span></span></button>
{cond('remOn',HAIR+f'''<button class="b" onClick="{{{{openTime}}}}" style="{ROW}">{rowicon(cond('isAm',ic(SUNI,18,1.9),'true')+cond('isPm',ic(MOON,18,1.9)),'{{timeIconBg}}','{{timeIconInk}}')}{lv('Time',f'<span style="padding: 5px 12px; border-radius: 17px; background: {{{{t.track}}}}; {F}; font-size: #16; line-height: 1.4; font-weight: 700; color: {{{{t.ink}}}}">{{{{timeLabel}}}}</span>')}</button>''')}
</div>
<p style="margin: 8px 24px 0; {F}; font-size: #13; line-height: 1.46; color: {{{{t.ink2}}}}">One gentle reminder a day to read the devotional. Nothing else.</p>
{group('About')}
<div style="margin: 0 20px; {CARD}">
<div style="{ROW}">{rowicon('<span style="width: 12px; height: 12px; border-radius: 6px; background: #FFD700; box-shadow: 0 0 0 3px rgba(255,215,0,0.35)"></span>','rgba(255,215,0,0.28)')}{lv('Church',val("God's Embassy"))}</div>
{HAIR}
<div style="{ROW}">{rowicon(ic('<circle cx="12" cy="12" r="8.5"/><path d="M12 11v5.5"/><circle cx="12" cy="7.8" r="0.6" fill="currentColor"/>',18,1.9))}{lv('Version',val('1.0 beta'))}</div>
</div>
<p style="margin: 8px 24px 0; {F}; font-size: #13; line-height: 1.46; color: {{{{t.ink2}}}}">Every devotional is saved on this phone, so you can read without a connection.</p>
<div style="margin: 34px 20px 0; display: flex; flex-direction: column; align-items: center; gap: 2px; text-align: center"><span class="fr" style="{S}; font-size: #22; line-height: 1.3; font-weight: 600; color: {{{{t.ink}}}}">Selah</span><span style="{F}; font-size: #13; line-height: 1.4; color: {{{{t.ink2}}}}">A daily devotional from God's Embassy</span></div>
<div style="height: {{{{navPad}}}}px"></div>
</div>
</div>'''

PARTS='<sc-for list="{{blk.parts}}" as="pt" hint-placeholder-count="1">'+cond('pt.b','<b style="font-weight: 800">{{pt.t}}</b>')+cond('pt.r','{{pt.t}}','true')+'</sc-for>'
BODYP=f'{F}; font-size: {{{{fs.body}}}}px; line-height: 1.55; color: {{{{t.ink}}}}'
READER=f'''<div data-reader="1" style="position: absolute; inset: 0; z-index: 15; overflow: hidden; background: {{{{t.bg}}}}; transform: translateX({{{{peek.x}}}}px) scale({{{{peek.s}}}}); border-radius: {{{{peek.r}}}}px; box-shadow: {{{{peek.shadow}}}}; transition: {{{{peek.tr}}}}">
<div style="position: absolute; left: 0; right: 0; top: 0; z-index: 10; padding: 48px 8px 0; background: {{{{readBarBg}}}}; transition: background-color 200ms">
<div style="min-height: 64px; display: flex; align-items: center">{iconbtn('{{backAria}}','back',ic(UP,24,2))}<span style="flex: 1; min-width: 0; padding: 0 8px; overflow: hidden; white-space: nowrap; text-overflow: ellipsis; {F}; font-size: #18; line-height: 1.4; font-weight: 700; color: {{{{t.ink}}}}; opacity: {{{{readTitleOp}}}}; transition: opacity 160ms">{{{{rd.short}}}}</span>{iconbtn('Text and appearance','openAa',"<span style=\"font-family: 'Fraunces', Georgia, serif; font-size: 20px; font-weight: 600\">Aa</span>")}{iconbtn('Share','openShare',ic(SHARE,24,1.8))}</div>
</div>
<div ref="{{{{setReadEl}}}}" data-scroll="read" onScroll="{{{{onReadScroll}}}}" style="position: absolute; inset: 0; overflow-y: auto; padding-top: 112px; box-sizing: border-box">
<div aria-hidden="true" style="position: absolute; left: 0; right: 0; top: 0; height: 300px; background: {{{{hdrBg}}}}; opacity: 0.55"></div>
<div aria-hidden="true" style="position: absolute; left: 0; right: 0; top: 150px; height: 150px; background: linear-gradient(180deg, {{{{t.bgClear}}}} 0%, {{{{t.bg}}}} 100%)"></div>
<div style="position: relative; padding: 4px 20px 0">
<p style="margin: 0; {F}; font-size: #14; line-height: 1.4; font-weight: 700; color: {{{{t.hdrInk2}}}}">{{{{rd.dateLabel}}}}</p>
<h1 class="fr" style="margin: 6px 0 0; {S}; font-size: {{{{fs.title}}}}px; line-height: 1.2; font-weight: 600; letter-spacing: -0.015em; color: {{{{t.ink}}}}">{{{{rd.title}}}}</h1>
<p style="margin: 6px 0 0; {F}; font-size: #14; line-height: 1.4; color: {{{{t.hdrInk2}}}}">God's Embassy | Daily Devotional</p>
{verse('{{rd.verse}}','{{rd.ref}}','data-anchor="verse" ',20)}
{cond('rd.full',f"""<div data-anchor="devo" style="padding-top: 6px">
<sc-for list="{{{{rd.blocks}}}}" as="blk" hint-placeholder-count="6">{cond('blk.isP',f'<p style="margin: 18px 0 0; {BODYP}">{PARTS}</p>','true')}{cond('blk.isLi',f'<div style="margin-top: 14px; display: flex; gap: 12px"><span class="fr" style="flex: 0 0 auto; min-width: 18px; {S}; font-weight: 600; font-size: {{{{fs.body}}}}px; line-height: 1.55; color: {{{{t.accent}}}}">{{{{blk.n}}}}.</span><p style="margin: 0; min-width: 0; overflow-wrap: break-word; {BODYP}">{PARTS}</p></div>')}</sc-for>
</div>
<div data-anchor="readings" style="margin-top: 32px">
<h2 style="margin: 0; {F}; font-size: #15; line-height: 1.35; font-weight: 700; color: {{{{t.ink}}}}">Readings</h2>
<div style="margin-top: 12px; display: flex; flex-wrap: wrap; gap: 8px"><sc-for list="{{{{rd.readings}}}}" as="rdg" hint-placeholder-count="3"><span style="display: inline-flex; align-items: center; gap: 8px; min-height: 38px; padding: 0 16px 0 12px; border-radius: 26px; background: {{{{t.chipBg}}}}; {F}; font-size: #15; line-height: 1.4; font-weight: 700; color: {{{{t.ink}}}}"><span style="color: {{{{t.accent}}}}; display: flex">{ic(BOOK,16,2)}</span>{{{{rdg}}}}</span></sc-for></div>
<p style="margin: 10px 0 0; {F}; font-size: #13; line-height: 1.4; color: {{{{t.ink2}}}}">Read these in your own Bible.</p>
</div>
<section data-anchor="prayer" aria-label="Prayer" style="margin-top: 28px; border-radius: 24px; background: {{{{t.card}}}}; box-shadow: {{{{t.shadow}}}}; padding: 20px 20px 22px">
<h2 style="margin: 0; display: flex; align-items: center; gap: 8px; {F}; font-size: #15; line-height: 1.35; font-weight: 700; color: {{{{t.ink}}}}"><span style="color: {{{{t.accent}}}}; display: flex">{ic(CANDLE,18,1.9)}</span>Prayer</h2>
<ol style="margin: 4px 0 0; padding: 0; list-style: none"><sc-for list="{{{{rd.prayer}}}}" as="pp" hint-placeholder-count="5"><li style="margin-top: 14px; display: flex; gap: 12px; align-items: flex-start"><span style="flex: 0 0 auto; width: {{{{z.num}}}}px; height: {{{{z.num}}}}px; margin-top: {{{{fs.numTop}}}}px; border-radius: 50%; background: {{{{t.accentTint}}}}; {CENTER}; {F}; font-size: #13; line-height: 1; font-weight: 800; color: {{{{t.accent}}}}">{{{{pp.n}}}}</span><span style="flex: 1; min-width: 0; {BODYP}">{{{{pp.t}}}}</span></li></sc-for></ol>
</section>
<div style="margin-top: 40px; padding: 30px 22px 28px; border-radius: 24px; background: {{{{blessBg}}}}; display: flex; flex-direction: column; align-items: center; text-align: center">
<span aria-hidden="true" style="width: 22px; height: 22px; border-radius: 11px; background: #FFD700; box-shadow: 0 0 0 6px rgba(255,215,0,0.22), 0 0 24px 6px rgba(255,200,80,0.35)"></span>
<p style="margin: 18px 0 0; {F}; font-size: #14; line-height: 1.3; font-weight: 700; color: {{{{t.hdrInk2}}}}">Blessing</p>
<p class="fr" style="margin: 10px 0 0; {S}; font-style: italic; font-size: {{{{fs.bless}}}}px; line-height: 1.45; color: {{{{t.ink}}}}">I command the strength of God over you. I see you at the next level. God bless you.</p>
<p class="fr" style="margin: 22px 0 0; {S}; font-size: #18; line-height: 1.33; font-weight: 600; color: {{{{t.ink}}}}">Pastor Bod</p>
<p style="margin: 2px 0 0; {F}; font-size: #14; line-height: 1.4; color: {{{{t.hdrInk2}}}}">God's Embassy</p>
</div>
{cond('showFinish',primary("Finish today's devotional",'finish',24,'',ic(CHECK,20,2.4)),'true')}""",'true')}
{cond('rd.placeholder',f"""<p style="margin: 24px 0 0; padding: 16px 18px; border-radius: 20px; border: 1.5px dashed {{{{t.outline}}}}; {F}; font-size: #14; line-height: 1.5; color: {{{{t.ink2}}}}">Placeholder for the mockup. This date's devotional, readings and prayer points will come from the church's archive.</p>""")}
<div style="height: {{{{navPad}}}}px"></div>
</div>
</div>
</div>'''

COMPLETE=f'''<div class="fade" data-scroll="complete" style="position: absolute; inset: 0; z-index: 30; background: {{{{t.bg}}}}; overflow-y: auto">
<div aria-hidden="true" style="position: absolute; left: 0; right: 0; top: 0; height: 440px; background: {{{{hdrBg}}}}"></div>
<div aria-hidden="true" style="position: absolute; left: 0; right: 0; top: 260px; height: 180px; background: linear-gradient(180deg, {{{{t.bgClear}}}} 0%, {{{{t.bg}}}} 100%)"></div>
<div style="position: relative; min-height: 915px; box-sizing: border-box; padding: 120px 24px 48px; display: flex; flex-direction: column; align-items: center; text-align: center">
<div aria-hidden="true" style="flex: 0 0 auto; width: 76px; height: 76px; border-radius: 38px; background: {SUNBG}; box-shadow: 0 0 0 16px rgba(255,215,0,0.18), 0 0 0 36px rgba(255,215,0,0.08), 0 0 90px 30px rgba(255,200,80,0.4); {CENTER}; color: #2B2420">{ic(CHECK,32,2.4)}</div>
<h1 class="fr" style="margin: 56px 0 0; max-width: 340px; {S}; font-size: #30; line-height: 1.2; font-weight: 600; letter-spacing: -0.015em; color: {{{{t.ink}}}}">You've finished today's devotional</h1>
<p class="fr" style="margin: 16px 0 0; max-width: 330px; {S}; font-style: italic; font-size: #19; line-height: 1.47; color: {{{{t.ink}}}}">“I command the strength of God over you. I see you at the next level. God bless you.”</p>
<p style="margin: 10px 0 0; {F}; font-size: #14; line-height: 1.4; font-weight: 700; color: {{{{t.ink2}}}}">Pastor Bod</p>
{primary('Done','done',32)}
{cond('offerAsk',f"""<div style="margin-top: 22px; width: 100%; box-sizing: border-box; padding: 18px 18px 16px; border-radius: 24px; background: {{{{t.card}}}}; box-shadow: {{{{t.shadowSoft}}}}; text-align: left">
<div style="display: flex; gap: 14px; align-items: flex-start"><span style="flex: 0 0 auto; width: 40px; height: 40px; border-radius: 20px; background: {{{{t.accentTint}}}}; color: {{{{t.accent}}}}; {CENTER}">{ic(BELL,20,1.9)}</span><div style="flex: 1; min-width: 0"><p style="margin: 0; {F}; font-size: #16; line-height: 1.38; font-weight: 700; color: {{{{t.ink}}}}">Get a daily reminder?</p><p style="margin: 4px 0 0; {F}; font-size: #14; line-height: 1.43; color: {{{{t.ink2}}}}">A gentle note each morning, at a time you choose.</p></div></div>
<div style="margin-top: 14px; display: flex; flex-wrap: wrap; gap: 10px"><button class="b m" onClick="{{{{offerNo}}}}" style="flex: 1 1 130px; min-height: 48px; box-sizing: border-box; border-radius: 16px; border: 1px solid {{{{t.outline}}}}; {F}; font-size: #15; line-height: 1.3; font-weight: 700; color: {{{{t.ink}}}}; text-align: center">Not now</button><button class="b m" onClick="{{{{offerYes}}}}" style="flex: 1 1 130px; min-height: 48px; box-sizing: border-box; border-radius: 16px; background: {{{{t.accentTint}}}}; {F}; font-size: #15; line-height: 1.3; font-weight: 700; color: {{{{t.accent}}}}; text-align: center">Remind me</button></div>
</div>""",'true')}
{cond('offerSet',f"""<p role="status" class="fade" style="margin: 22px 0 0; padding: 14px 18px; border-radius: 20px; background: {{{{t.tickBg}}}}; {F}; font-size: #14; line-height: 1.43; color: {{{{t.ink}}}}">Reminder set for {{{{timeLabel}}}}. You can change the time in Settings.</p>""")}
</div>
</div>'''

WELCOME=f'''<div style="position: absolute; inset: 0; z-index: 40; background: {{{{t.bg}}}}; overflow-y: auto">
<div aria-hidden="true" style="position: absolute; left: 0; right: 0; top: 0; height: 600px; background: {{{{hdrBg}}}}"></div>
<div aria-hidden="true" style="position: absolute; left: 146px; top: {{{{z.wSun}}}}px; width: 120px; height: 120px; border-radius: 60px; background: {SUNBG}; box-shadow: 0 0 0 24px rgba(255,215,0,0.16), 0 0 0 52px rgba(255,215,0,0.07), 0 0 120px 40px rgba(255,200,80,0.4)"></div>
<div aria-hidden="true" style="position: absolute; left: 0; right: 0; top: {{{{z.wFade}}}}px; height: 240px; background: linear-gradient(180deg, {{{{t.bgClear}}}} 0%, {{{{t.bg}}}} 40%)"></div>
<div style="position: relative; min-height: 915px; box-sizing: border-box; padding: {{{{z.wTop}}}}px 24px 44px; display: flex; flex-direction: column; align-items: center; text-align: center">
<p class="fr" style="margin: 0; {S}; font-size: #56; line-height: 1.07; font-weight: 600; letter-spacing: -0.03em; color: {{{{t.ink}}}}">Selah</p>
<p style="margin: 6px 0 0; {F}; font-size: #15; line-height: 1.35; font-weight: 700; color: {{{{t.ink2}}}}">God's Embassy</p>
<p class="fr" style="margin: 26px 0 24px; max-width: 320px; {S}; font-size: #22; line-height: 1.36; color: {{{{t.ink}}}}">A few quiet minutes with God, every morning.</p>
<div style="flex: 1"></div>
<p role="status" style="margin: 0; display: flex; align-items: center; gap: 8px; {F}; font-size: #13; line-height: 1.4; color: {{{{t.ink2}}}}"><span aria-hidden="true" style="display: flex; gap: 4px"><span style="width: 6px; height: 6px; border-radius: 3px; background: {{{{t.accent}}}}"></span><span style="width: 6px; height: 6px; border-radius: 3px; background: {{{{t.accent}}}}; opacity: 0.6"></span><span style="width: 6px; height: 6px; border-radius: 3px; background: {{{{t.accent}}}}; opacity: 0.3"></span></span>Saving devotionals to this phone</p>
{primary('Begin','begin',14)}
</div>
</div>'''

def tabbtn(k,label,svg):
    return f'''<button class="b" aria-current="{{{{tab_{k}.cur}}}}" onClick="{{{{go_{k}}}}}" style="min-height: 64px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px; color: {{{{tab_{k}.color}}}}"><span style="width: 56px; height: 32px; border-radius: 16px; background: {{{{tab_{k}.bg}}}}; {CENTER}; transition: background-color 250ms">{svg}</span><span style="{F}; font-size: #12; line-height: 1.33; font-weight: {{{{tab_{k}.weight}}}}">{label}</span></button>'''
NAV=f'''<nav aria-label="Main" style="position: absolute; left: 0; right: 0; bottom: 0; z-index: 20; background: {{{{t.nav}}}}; padding-bottom: 24px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr))">
{tabbtn('today','Today','<svg width="26" height="24" viewBox="0 0 26 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7.5 17.5a5.5 5.5 0 0 1 11 0z" fill="{{tab_today.fill}}"/><path d="M3 17.5h20M13 4.5v2.5M5.8 8.3l1.8 1.8M20.2 8.3l-1.8 1.8M8.5 21h9"/></svg>')}
{tabbtn('past','Past',ic('<path d="M6.5 3.5h11a1.5 1.5 0 0 1 1.5 1.5v15.5H7.5A2.5 2.5 0 0 1 5 18V5a1.5 1.5 0 0 1 1.5-1.5z" fill="{{tab_past.fill}}"/><path d="M5 18a2.5 2.5 0 0 1 2.5-2.5H19" stroke="{{tab_past.line}}"/>'))}
{tabbtn('settings','Settings',ic('<path d="M4 7h16M4 12h16M4 17h16"/><circle cx="9" cy="7" r="2.4" fill="{{tab_settings.knob}}"/><circle cx="15.5" cy="12" r="2.4" fill="{{tab_settings.knob}}"/><circle cx="8" cy="17" r="2.4" fill="{{tab_settings.knob}}"/>'))}
</nav>'''

def sheet(label,inner,bg='{{t.sheet}}',ink='{{t.outline}}'):
    return f'''<div style="position: absolute; inset: 0; z-index: 50"><button class="b" aria-label="Close" onClick="{{{{closeSheet}}}}" style="position: absolute; inset: 0; width: 100%; height: 100%; background: {{{{t.scrim}}}}"></button>
<div role="dialog" aria-modal="true" aria-label="{label}" class="rise" style="position: absolute; left: 0; right: 0; bottom: 0; max-height: 843px; border-radius: 28px 28px 0 0; background: {bg}; display: flex; flex-direction: column; overflow: hidden; margin-bottom: {{{{sheetDrop}}}}px">
<button class="b" aria-label="Close sheet" onClick="{{{{closeSheet}}}}" onPointerDown="{{{{dragDown}}}}" onPointerMove="{{{{dragMove}}}}" onPointerUp="{{{{dragUp}}}}" onPointerCancel="{{{{dragUp}}}}" style="position: relative; z-index: 2; flex: 0 0 auto; height: 48px; margin-bottom: -12px; {CENTER}; touch-action: none; cursor: grab"><span style="width: 32px; height: 4px; border-radius: 2px; background: {ink}"></span></button>
<div data-scroll="sheet" style="position: relative; overflow-y: auto; padding-bottom: 40px">{inner}</div>
</div>
</div>'''
SH2=lambda t: f'<h2 style="margin: 0; padding: 0 24px; {F}; font-size: #18; line-height: 1.35; font-weight: 800; color: {{{{t.ink}}}}">{t}</h2>'
SL=lambda t,mt: f'<p style="margin: {mt}px 24px 0; {F}; font-size: #14; line-height: 1.3; font-weight: 700; color: {{{{t.ink2}}}}">{t}</p>'
SEG='min-height: 48px; border-radius: {{%s.radius}}; background: {{%s.bg}}; color: {{%s.color}}; transition: border-radius 250ms cubic-bezier(.34,1.4,.64,1), background-color 200ms; '+CENTER
AA=sheet('Text and appearance',f'''{SH2('Text and appearance')}
{SL('Text size',16)}
<div role="radiogroup" aria-label="Text size" style="margin: 10px 20px 0; display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 3px"><sc-for list="{{{{steps}}}}" as="st" hint-placeholder-count="5"><button class="b" role="radio" aria-checked="{{{{st.aria}}}}" aria-label="{{{{st.name}}}}" onClick="{{{{st.pick}}}}" style="{SEG.replace('%s','st')}"><span class="fr" aria-hidden="true" style="{S}; font-size: {{{{st.glyph}}}}px; line-height: 1; font-weight: 600">A</span></button></sc-for></div>
<p style="margin: 14px 24px 0; {BODYP}">The time to go forward does not always look like it…</p>
{SL('Appearance',20)}
<div role="radiogroup" aria-label="Appearance" style="margin: 10px 20px 0; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 3px"><sc-for list="{{{{appear}}}}" as="ap" hint-placeholder-count="3"><button class="b" role="radio" aria-checked="{{{{ap.aria}}}}" onClick="{{{{ap.pick}}}}" style="{SEG.replace('%s','ap')}; {F}; font-size: #15; line-height: 1.3; font-weight: 700">{{{{ap.label}}}}</button></sc-for></div>''')
MONTH=sheet('Choose a date',f'''<h2 class="fr" style="margin: 0; padding: 0 24px; {S}; font-size: #22; line-height: 1.3; font-weight: 600; color: {{{{t.ink}}}}">December 2026</h2>
<div style="margin: 14px 20px 0; display: grid; grid-template-columns: repeat(7, minmax(0, 1fr))">
<sc-for list="{{{{dow}}}}" as="w" hint-placeholder-count="7"><span style="text-align: center; {F}; font-size: #12; line-height: 1.4; font-weight: 700; color: {{{{t.ink2}}}}; padding-bottom: 6px">{{{{w}}}}</span></sc-for>
<sc-for list="{{{{month}}}}" as="c" hint-placeholder-count="35"><div style="height: 52px; {CENTER}">{cond('c.show',f'<button class="b" aria-label="{{{{c.aria}}}}" disabled="{{{{c.disabled}}}}" onClick="{{{{c.pick}}}}" style="width: 48px; height: 48px; border-radius: 24px; display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 2px; {F}; font-size: #16; line-height: 1.2; font-weight: {{{{c.weight}}}}; background: {{{{c.bg}}}}; color: {{{{c.color}}}}; opacity: {{{{c.opacity}}}}; cursor: {{{{c.cursor}}}}; box-shadow: {{{{c.glow}}}}">{{{{c.label}}}}<span style="width: 5px; height: 5px; border-radius: 3px; background: {{{{c.dot}}}}"></span></button>','true')}</div></sc-for>
</div>
<p style="margin: 8px 24px 0; {F}; font-size: #13; line-height: 1.4; color: {{{{t.ink2}}}}">A dot means a devotional is there. Every one reads offline.</p>''')
i=ios.index('<div style="width: 330px; height: 330px;'); j=ios.index('<p style="margin: 18px 32px 0; text-align: center;',i)
SHARECARD=ios[i:j]                                                 # the share picture is the same image on both platforms
SHAREP=sheet('Share preview',f'''{SH2('Share')}
<p style="margin: 2px 24px 24px; {F}; font-size: #15; line-height: 1.4; color: {{{{t.ink2}}}}">This is what people will receive.</p>
{SHARECARD}
<p style="margin: 18px 32px 0; text-align: center; {F}; font-size: #13; line-height: 1.46; color: {{{{t.ink2}}}}">Shared as a square picture with the key verse.</p>
<div style="padding: 0 20px">{primary('Share','shareNow',24,'',ic(SHARE,21,2))}</div>''')
APPS=[('Messages','<path d="M4 5.5h16v11H9l-5 4z"/>'),('Email','<path d="M3.5 6h17v12h-17zM3.5 6.5l8.5 6.5 8.5-6.5"/>'),('Notes','<path d="M6 3.5h12v17H6zM9 8h6M9 12h6M9 16h4"/>'),('Files','<path d="M3.5 6h6l2 2.5h9V19h-17z"/>')]
SHARES=sheet('Share with',f'''<div style="{SYS}; color: {{{{t.sysInk}}}}"><p style="margin: 0; text-align: center; font-size: #16; line-height: 1.4; font-weight: 500">Sharing image</p>
<div style="margin: 14px auto 0; width: 132px; height: 132px; border-radius: 20px; background: linear-gradient(160deg, #E6E2F5 0%, #FBD3D0 48%, #FFE3C7 100%); {CENTER}; {S}; font-size: 26px; font-weight: 600; color: #2B2420">Selah</div>
<div style="margin-top: 16px; display: flex; flex-wrap: wrap; justify-content: center; gap: 8px"><button class="b" onClick="{{{{closeSheet}}}}" style="min-height: 48px; padding: 0 20px; border-radius: 24px; background: {{{{t.sysTile}}}}; display: flex; align-items: center; gap: 8px; font-size: #14; font-weight: 500">{ic('<rect x="8" y="8" width="12" height="12" rx="2"/><path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2"/>',18)}Copy</button><button class="b" onClick="{{{{closeSheet}}}}" style="min-height: 48px; padding: 0 20px; border-radius: 24px; background: {{{{t.sysTile}}}}; display: flex; align-items: center; gap: 8px; font-size: #14; font-weight: 500">{ic('<circle cx="12" cy="12" r="2"/><path d="M8 16a5.7 5.7 0 0 1 0-8M16 8a5.7 5.7 0 0 1 0 8M5.2 18.8a9.6 9.6 0 0 1 0-13.6M18.8 5.2a9.6 9.6 0 0 1 0 13.6"/>',18)}Nearby</button></div>
<div style="margin: 18px 20px 0; height: 1px; background: {{{{t.sysSep}}}}"></div>
<div style="margin-top: 18px; padding: 0 12px; display: grid; grid-template-columns: repeat(auto-fit, minmax({{{{z.app}}}}px, 1fr)); gap: 12px 0">{''.join(f"""<button class="b" onClick="{{{{closeSheet}}}}" style="display: flex; flex-direction: column; align-items: center; gap: 8px"><span style="width: 56px; height: 56px; border-radius: 28px; background: {{{{t.sysTile}}}}; {CENTER}">{ic(d,24,1.7)}</span><span style="font-size: #12; line-height: 1.3">{l}</span></button>""" for l,d in APPS)}</div></div>''','{{t.sysBg}}','{{t.sysInk2}}')
PRE=sheet('Daily reminder',f'''<div style="padding: 36px 24px 0; display: flex; flex-direction: column; align-items: center; text-align: center">
<div aria-hidden="true" style="flex: 0 0 auto; width: 84px; height: 84px; border-radius: 42px; background: {SUNBG}; box-shadow: 0 0 0 14px rgba(255,215,0,0.16), 0 0 26px 14px rgba(255,200,80,0.22); {CENTER}; color: #2B2420">{ic(BELL,34,1.7)}</div>
<h2 class="fr" style="margin: 34px 0 0; {S}; font-size: #30; line-height: 1.2; font-weight: 600; color: {{{{t.ink}}}}">A gentle morning reminder</h2>
<p style="margin: 12px 0 0; max-width: 340px; {F}; font-size: #16; line-height: 1.5; color: {{{{t.ink2}}}}">Pick a time, and Selah will remind you once a day to read the devotional. You can change it or turn it off in Settings.</p>
<p style="margin: 14px 0 0; max-width: 340px; {F}; font-size: #14; line-height: 1.43; color: {{{{t.ink2}}}}">Next, your phone will ask to allow notifications.</p>
{primary('Continue','preContinue',28)}{textbtn('Not now','closeSheet')}
</div>''')
PERM=f'''<div style="position: absolute; inset: 0; z-index: 60; background: rgba(0,0,0,0.5); {CENTER}; {SYS}">
<div role="alertdialog" aria-modal="true" aria-label="Allow notifications" class="fade" style="width: 332px; max-height: 780px; overflow-y: auto; border-radius: 28px; background: {{{{t.sysBg}}}}; padding: 24px; box-sizing: border-box; display: flex; flex-direction: column; align-items: center; text-align: center; color: {{{{t.sysInk}}}}">
<span style="color: {{{{t.sysInk2}}}}; display: flex">{ic(BELL,26,1.8)}</span>
<p style="margin: 16px 0 24px; font-size: #20; line-height: 1.35; font-weight: 400">Allow <b style="font-weight: 600">Selah</b> to send you notifications?</p>
<button class="b" onClick="{{{{allow}}}}" style="width: 100%; min-height: 56px; border-radius: 20px 20px 6px 6px; background: {{{{t.sysTile}}}}; font-size: #16; font-weight: 500; text-align: center">Allow</button>
<button class="b" onClick="{{{{deny}}}}" style="margin-top: 4px; width: 100%; min-height: 56px; border-radius: 6px 6px 20px 20px; background: {{{{t.sysTile}}}}; font-size: #16; font-weight: 500; text-align: center">Don't allow</button>
</div>
</div>'''
def field(k): return f'<button class="b" aria-label="{{{{tp.{k}Aria}}}}" aria-pressed="{{{{tp.{k}On}}}}" onClick="{{{{tp.{k}Pick}}}}" style="flex: 1; height: 96px; border-radius: 16px; background: {{{{tp.{k}Bg}}}}; color: {{{{tp.{k}Ink}}}}; text-align: center; {F}; font-size: #52; line-height: 1; font-weight: 500">{{{{tp.{k}}}}}</button>'
TIME=f'''<div style="position: absolute; inset: 0; z-index: 60; background: {{{{t.scrim}}}}; {CENTER}">
<div role="dialog" aria-modal="true" aria-label="Select time" class="fade" style="width: 336px; max-height: 800px; overflow-y: auto; border-radius: 28px; background: {{{{t.dialog}}}}; padding: 24px 24px 16px; box-sizing: border-box; box-shadow: 0 12px 40px rgba(0,0,0,0.25)">
<h2 style="margin: 0 0 18px; {F}; font-size: #14; line-height: 1.4; font-weight: 700; color: {{{{t.ink2}}}}">Select time</h2>
<div style="display: flex; align-items: center; gap: 6px">{field('hh')}<span aria-hidden="true" style="{F}; font-size: 44px; line-height: 1; color: {{{{t.ink}}}}">:</span>{field('mm')}
<div role="radiogroup" aria-label="AM or PM" style="margin-left: 6px; flex: 0 0 56px; height: 96px; box-sizing: border-box; border: 1px solid {{{{t.outline}}}}; border-radius: 16px; overflow: hidden; display: flex; flex-direction: column"><button class="b" role="radio" aria-checked="{{{{tp.amOn}}}}" onClick="{{{{tp.am}}}}" style="flex: 1; background: {{{{tp.amBg}}}}; color: {{{{tp.amInk}}}}; {F}; font-size: #16; line-height: 1; font-weight: 700; text-align: center">AM</button><button class="b" role="radio" aria-checked="{{{{tp.pmOn}}}}" onClick="{{{{tp.pm}}}}" style="flex: 1; border-top: 1px solid {{{{t.outline}}}}; background: {{{{tp.pmBg}}}}; color: {{{{tp.pmInk}}}}; {F}; font-size: #16; line-height: 1; font-weight: 700; text-align: center">PM</button></div></div>
<div role="radiogroup" aria-label="{{{{tp.dialAria}}}}" style="position: relative; margin: 24px auto 0; width: 256px; height: 256px; border-radius: 128px; background: {{{{t.track}}}}">
<div aria-hidden="true" style="position: absolute; left: 127px; top: 28px; width: 2px; height: 100px; background: {{{{t.accent}}}}; transform-origin: 1px 100px; transform: rotate({{{{tp.angle}}}}deg)"></div>
<div aria-hidden="true" style="position: absolute; left: 124px; top: 124px; width: 8px; height: 8px; border-radius: 4px; background: {{{{t.accent}}}}"></div>
<sc-for list="{{{{tp.dial}}}}" as="n" hint-placeholder-count="12"><button class="b" role="radio" aria-checked="{{{{n.on}}}}" aria-label="{{{{n.aria}}}}" onClick="{{{{n.pick}}}}" style="position: absolute; left: {{{{n.x}}}}px; top: {{{{n.y}}}}px; width: 48px; height: 48px; border-radius: 24px; background: {{{{n.bg}}}}; color: {{{{n.ink}}}}; {CENTER}; {F}; font-size: #16; line-height: 1; font-weight: 600">{{{{n.label}}}}</button></sc-for>
</div>
<div style="margin-top: 18px; display: flex; justify-content: flex-end; gap: 8px"><button class="b" onClick="{{{{closeSheet}}}}" style="min-height: 48px; padding: 0 16px; border-radius: 16px; {F}; font-size: #15; font-weight: 700; color: {{{{t.accent}}}}">Cancel</button><button class="b" onClick="{{{{tp.ok}}}}" style="min-height: 48px; padding: 0 20px; border-radius: 16px; {F}; font-size: #15; font-weight: 700; color: {{{{t.accent}}}}">OK</button></div>
</div>
</div>'''
SNACK=f'''<div role="status" class="rise" style="position: absolute; left: 16px; right: 16px; bottom: {{{{snackBottom}}}}px; z-index: 45; border-radius: 16px; background: {{{{t.snack}}}}; color: {{{{t.snackInk}}}}; box-shadow: 0 6px 20px rgba(0,0,0,0.25); padding: 14px 8px 4px 18px">
<p style="margin: 0; padding-right: 10px; {F}; font-size: #14; line-height: 1.43">The reminder stays off. To turn it on, allow notifications for Selah in Android Settings.</p>
<div style="display: flex; flex-wrap: wrap; justify-content: flex-end; gap: 4px"><button class="b" onClick="{{{{snackClose}}}}" style="min-height: 48px; padding: 0 12px; {F}; font-size: #14; font-weight: 700; color: {{{{t.snackInk}}}}">Dismiss</button><button class="b" onClick="{{{{snackClose}}}}" style="min-height: 48px; padding: 0 12px; {F}; font-size: #14; font-weight: 700; color: {{{{t.snackAct}}}}">Open Settings</button></div>
</div>'''
def edge(side): return f'<div data-edge="{side}" aria-hidden="true" onPointerDown="{{{{edge_{side}}}}}" onPointerMove="{{{{edgeMove}}}}" onPointerUp="{{{{edgeUp}}}}" onPointerCancel="{{{{edgeCancel}}}}" style="position: absolute; {side}: 0; top: 112px; bottom: 96px; width: 18px; z-index: 70; touch-action: none"></div>'
STATUS=f'''<div aria-hidden="true" style="position: absolute; left: 0; right: 0; top: 0; height: 48px; z-index: 80; pointer-events: none; color: {{{{t.ink}}}}">
<span style="position: absolute; left: 26px; top: 15px; {SYS}; font-size: 15px; line-height: 18px; font-weight: 500">{{{{clock}}}}</span>
<div style="position: absolute; left: 194px; top: 12px; width: 24px; height: 24px; border-radius: 12px; background: #000000"></div>
<div style="position: absolute; right: 24px; top: 16px; display: flex; gap: 6px; align-items: center"><svg width="17" height="16" viewBox="0 0 17 16"><path d="M8.5 14L1 5.2a11 11 0 0 1 15 0z" fill="currentColor"/></svg><svg width="15" height="16" viewBox="0 0 15 16"><path d="M14 2v12H2z" fill="currentColor"/></svg><svg width="10" height="16" viewBox="0 0 10 16"><path d="M3.4 1h3.2v1.4H8A1.2 1.2 0 0 1 9.2 3.600v10.200A1.200 1.200 0 0 1 8 15H2a1.200 1.200 0 0 1-1.200-1.200V3.600A1.200 1.200 0 0 1 2 2.400h1.400z" fill="currentColor"/></svg></div>
</div>
<div aria-hidden="true" style="position: absolute; left: 152px; bottom: 9px; width: 108px; height: 4px; border-radius: 2px; z-index: 90; pointer-events: none; background: {{{{handle}}}}"></div>'''

MARKUP='\n'.join([
 cond('mToday',TODAY,'true'),cond('mPast',PAST),cond('mSettings',SETTINGS),
 cond('peeking','<div aria-hidden="true" style="position: absolute; inset: 0; z-index: 14; background: {{t.scrim}}; opacity: {{peek.dim}}"></div>'),
 cond('mReader',READER),cond('isComplete',COMPLETE),cond('isWelcome',WELCOME),cond('showTabs',NAV,'true'),
 cond('snackOn',SNACK),cond('sAa',AA),cond('sMonth',MONTH),cond('sShareP',SHAREP),cond('sShareS',SHARES),cond('sPre',PRE),cond('sTime',TIME),cond('sAlert',PERM),
 cond('canBack',edge('left')+edge('right')),
 cond('arrowOn',f'<div aria-hidden="true" style="position: absolute; {{{{arrow.side}}}}: {{{{arrow.x}}}}px; top: {{{{arrow.y}}}}px; z-index: 71; pointer-events: none; width: 44px; height: 44px; border-radius: 22px; background: {{{{t.sysTile}}}}; color: {{{{t.sysInk}}}}; {CENTER}">{ic("<path d=&quot;M15 5l-7 7 7 7&quot;/>".replace("&quot;",chr(34)),22,2.2)}</div>'),
 STATUS])

SCRIPT=open(os.path.join(HERE, 'android_logic.js')).read()
theme=THEME
theme=theme.replace("tabSel: 'rgba(180,73,42,0.10)', swOff: '#E4D8CD',","nav: '#FCEFE4', navPill: '#F6D9CC', barTint: '#FCEFE4', dialog: '#FFFFFF', segOff: '#F3E1D5', swOff: '#F3E9DF', snack: '#3A302A', snackInk: '#FFF8F1', snackAct: '#F2A27E',")
theme=theme.replace("tabSel: 'rgba(242,162,126,0.14)', swOff: '#3A3748',","nav: '#24222F', navPill: '#56403E', barTint: '#24222F', dialog: '#262433', segOff: '#3A3547', swOff: '#302D3D', snack: '#F3EEE8', snackInk: '#2B2420', snackAct: '#A33F22',")
theme=re.sub(r"sysBg: '#F2F2F7'.*","sysBg: '#F1F0F4', sysInk: '#1B1B1F', sysInk2: '#5E5E66', sysSep: 'rgba(27,27,31,0.14)', sysTile: '#DCDEE8',",theme)
theme=re.sub(r"sysBg: '#1C1C1E'.*","sysBg: '#2B2B30', sysInk: '#E8E6EA', sysInk2: '#B4B2BA', sysSep: 'rgba(232,230,234,0.16)', sysTile: '#45464F',",theme)
assert theme.count('navPill')==2 and theme.count('sysTile')==2
SCRIPT=SCRIPT.replace('/*CONTENT*/',CONTENT).replace('/*HDR*/',HDR).replace('/*GREET*/',GREET).replace('/*THEME*/',theme).replace('/*DEVO*/',DEVO)
sizes=sorted({int(x) for x in re.findall(r'font-size: #(\d+)',MARKUP)})
MARKUP=re.sub(r'font-size: #(\d+)',r'font-size: {{z.f\1}}px',MARKUP)
SCRIPT=SCRIPT.replace('/*SP*/',str(sizes))
PROPS='{"dark":{"editor":"boolean","default":false,"section":"Look"},"tod":{"editor":"enum","options":["morning","afternoon","evening"],"default":"morning","section":"Look"},"textStep":{"editor":"range","min":1,"max":5,"step":1,"default":3,"section":"Look"},"fontScale":{"editor":"enum","options":["100%","115%","130%","150%","180%","200%"],"default":"100%","section":"Look"},"font":{"editor":"enum","options":["Nunito Sans","Poppins"],"default":"Nunito Sans","section":"Look"},"screen":{"editor":"enum","options":["welcome","today","read","complete","past","reader","settings"],"default":"today","section":"Start"},"state":{"editor":"enum","options":["normal","offline","empty","error"],"default":"normal","section":"Start"},"sheet":{"editor":null},"date":{"editor":null},"anchor":{"editor":null},"scroll":{"editor":null},"reminder":{"editor":null},"done":{"editor":null},"offer":{"editor":null},"peek":{"editor":null},"snack":{"editor":null},"$preview":{"width":412,"height":915}}'
OUT=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Selah Morning Light prototype, Android</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin="">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght,SOFT@0,9..144,300..700,0..100;1,9..144,300..700,0..100&amp;family=Nunito+Sans:ital,opsz,wght@0,6..12,400..800;1,6..12,400&amp;family=Poppins:wght@400;500;600;700&amp;family=Roboto:wght@400;500;600&amp;display=swap">
<style>
body{{margin:0}}
.b{{border:0;background:transparent;padding:0;margin:0;font:inherit;color:inherit;cursor:pointer;text-align:inherit;-webkit-tap-highlight-color:transparent}}
.b:active{{filter:brightness(.95)}}
.m{{transition:border-radius 200ms}}.m:active{{border-radius:10px!important}}
.fr{{font-variation-settings:'SOFT' 100}}
*{{scrollbar-width:none}}*::-webkit-scrollbar{{display:none}}
.rise{{animation:rise 300ms cubic-bezier(.2,.9,.3,1.1)}}
@keyframes rise{{from{{transform:translateY(48px)}}}}
.fade{{animation:fade 260ms ease-out}}
@keyframes fade{{from{{opacity:.4}}}}
@media (prefers-reduced-motion: reduce){{*{{transition:none!important;animation:none!important}}}}
</style>
</helmet>
<div style="position: relative; width: 412px; height: 915px; overflow: hidden; background: {{{{t.bg}}}}; color: {{{{t.ink}}}}; font-family: {{{{fUi}}}}; -webkit-font-smoothing: antialiased">
{MARKUP}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{PROPS}'>
{SCRIPT}
</script>
</body>
</html>
'''
open(P+'AndroidPrototype.dc.html','w').write(OUT)
print(len(OUT),sizes)
