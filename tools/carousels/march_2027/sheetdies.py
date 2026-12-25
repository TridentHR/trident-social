import os
from playwright.sync_api import sync_playwright
from PIL import Image
src=open('jan.py').read()
exec(src[:src.index("path='M-40")])
Image.open('/home/claude/trident-social/2026-12-10-command-launch/command-launch-2.png').convert('RGB').crop((90,1175,395,1265)).save('cmd.png')
Image.open('/home/claude/trident-social/2026-12-10-command-launch/command-launch-2.png').convert('RGB').save('cmdfull.png')
path='M-40 640 C300 600 760 610 1080 640 S1900 690 2160 730 S2950 790 3240 830 S4000 890 4320 930 S5000 980 5400 1040 C5560 1060 5680 1090 5790 1230'
import re
def yat(i): return [628,690,772,868,948,1052][i]
def chip(i,name): return f'<div class="abs" style="left:64px;top:{yat(i)-46}px;height:92px;background:#1D6F42;color:#fff;border-radius:14px;border:6px solid {"#fff" if i<5 else N};padding:0 34px 0 28px;font-size:44px;font-weight:600;line-height:80px;white-space:nowrap;display:flex;align-items:center;gap:22px"><svg width="40" height="40" fill="none" stroke="#fff" stroke-width="4"><rect x="3" y="3" width="34" height="34" rx="4"/><path d="M3 15H37M3 26H37M15 3V37"/></svg>{name}</div>'
def C(i,bg,fg,ln,body,extra=''):
    return f"""<body style="background:{bg};color:{fg}"><svg class="abs" style="left:0;top:0" width="1080" height="1350" viewBox="{i*1080} 0 1080 1350" fill="none"><path d="{path}" stroke="{ln}" stroke-width="26" stroke-linecap="round"/>{extra}</svg>{body}{L%('o' if bg!='#fff' else '')}"""
def M(i,m,t,b,name):
    y=yat(i)+80
    lo=f'<div class="abs" style="left:64px;width:820px;top:{y}px;font-size:60px;line-height:1.2;font-weight:700">{b}</div>'
    return C(i,'#fff',N,N,f'<div class="abs big" style="left:64px;top:80px;font-size:168px">{m}</div><div class="abs" style="left:64px;right:64px;top:275px;font-size:60px;line-height:1.2">{t}</div>{lo}{chip(i,name)}')
S['sheet-1']=C(0,'#fff',N,N,f'<div class="abs big" style="left:64px;right:64px;top:80px;font-size:150px">How the holiday spreadsheet dies</div><div class="abs" style="left:64px;top:735px;font-size:66px;font-weight:700">January</div><div class="abs" style="left:64px;top:825px;width:900px;font-size:60px;line-height:1.2">Colour-coded. Formulas and everything. You love it.</div>{chip(0,"Holidays 2027.xlsx")}'+arrow(N))
S['sheet-2']=M(1,'March','Someone sorts column B into A to Z order.','Only column B.','Holidays 2027 v2.xlsx')
S['sheet-3']=M(2,'June','Dave saves his own copy so he can do it on the train. Now there are two, and they don’t match.','Everyone’s using Dave’s.','Holidays 2027 v2 DAVE.xlsx')
S['sheet-4']=M(3,'August','Three people are off on the same Friday. The spreadsheet says one.','You’re on the till.','Holidays 2027 FINAL.xlsx')
S['sheet-5']=M(4,'October','Kirsty says she’s got six days left. The spreadsheet says minus two.','Nobody can prove it either way.','Holidays FINAL use this one.xlsx')
S['sheet-6']=C(5,N,'#fff',G,f'<div class="abs big" style="left:64px;top:80px;font-size:168px;color:{G}">December</div><div class="abs big" style="left:64px;right:64px;top:290px;font-size:88px;line-height:1.02">Everyone’s got a week left. They all want the same one.</div><div class="abs" style="left:64px;right:64px;top:600px;font-size:54px;line-height:1.3">If you never gave them a fair chance to take their holiday, up to four weeks of it can follow them into next year.</div>'+chip(5,'Holidays (recovered).xlsx'),f'<circle cx="5792" cy="1235" r="38" fill="{G}"/>')
row=lambda a,b,c:f'<div style="display:flex;justify-content:space-between;padding:15px 0;border-top:3px solid #0B102622;font-size:54px"><span>{a}</span><span style="font-weight:700;color:{c}">{b}</span></div>'
S['sheet-7']=f'''<body style="background:#fff;color:{N}"><svg class="abs" style="left:0;top:0" width="1080" height="1350" fill="none"><path d="M-40 858 C260 856 620 850 780 832 S1000 800 1140 780" stroke="#D8B13C" stroke-width="26" stroke-linecap="round"/></svg>
<div class="abs big" style="left:64px;right:64px;top:80px;font-size:128px">Or everyone asks in one place</div>
<div class="abs" style="left:64px;width:952px;top:370px"><div style="font-size:54px;font-weight:700;padding-bottom:14px">Friday 13 August</div>{row("Kirsty","Approved","#1D6F42")}{row("Dave","Clash","#C8281E")}{row("Ross","Clash","#C8281E")}</div>
<div class="abs" style="left:64px;top:795px;height:92px;background:{N};color:#fff;border-radius:14px;border:6px solid #fff;padding:0 34px 0 26px;font-size:44px;font-weight:600;line-height:80px;display:flex;align-items:center;gap:20px"><img src="t.png" style="height:50px">Command, our HR software</div>
<div class="abs" style="left:64px;width:940px;top:925px;font-size:50px;line-height:1.26">Flags the clash before you approve it, and shows how many days everyone’s got left.<br>From £21 a month, plus VAT.</div>
<div class="abs" style="left:64px;width:820px;bottom:64px;font-size:50px;line-height:1.22;font-weight:700">Free for 14 days, no card<br>tridenthr.co.uk/command</div>{L%""}'''
os.makedirs('shd',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(viewport={'width':1080,'height':1350})
    for k,v in S.items():
        open('s.html','w').write('<!DOCTYPE html><meta charset=utf8><style>'+css+'</style>'+v)
        pg.goto('file:///home/claude/mock/s.html');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(150);pg.screenshot(path=f'shd/{k}.png')
sh=Image.new('RGB',(4*560-20,2*695-20),'#888')
for i,k in enumerate(S): sh.paste(Image.open(f'shd/{k}.png').convert('RGB').resize((540,675)),((i%4)*560,i//4*695))
sh.save('shd/sheet.png')
