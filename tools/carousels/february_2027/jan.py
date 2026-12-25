import glob,sys
from playwright.sync_api import sync_playwright
hand=glob.glob('gf/ofl/reeniebeanie/*.ttf')[0]
css='''@font-face{font-family:IS;src:url(IS.ttf);font-weight:400 700;font-stretch:75%% 100%%}
@font-face{font-family:H;src:url(%s)}
*{box-sizing:border-box;margin:0}body{width:1080px;height:1350px;overflow:hidden;font-family:IS;position:relative;letter-spacing:-.02em}
.logo{position:absolute;right:64px;bottom:64px;width:92px;height:92px;border-radius:20px;background:#0B1026;display:flex;align-items:center;justify-content:center}
.logo img{height:62px}.logo.o{border:2px solid #D8B13C}
.big{font-weight:700;font-stretch:78%%;line-height:.95;letter-spacing:-.02em;word-spacing:.08em}
.abs{position:absolute}.paper{position:absolute;background:#fff;box-shadow:0 40px 90px #0009;font-family:"Liberation Serif",serif;letter-spacing:0;color:#1b1b1b}
.paper p{margin-bottom:1em}mark{background:linear-gradient(transparent 12%%,#ffe04a 12%%,#ffe04a 90%%,transparent 90%%);color:inherit;padding:0 4px}
.hand{font-family:H;letter-spacing:0;color:#c8281e;line-height:.88;position:absolute}
'''%hand
L='<div class="logo %s"><img src="t.png"></div>'
arrow=lambda c:f'<svg class="abs" style="left:64px;bottom:88px" width="150" height="44" fill="none" stroke="{c}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 22H142M122 4l20 18-20 18"/></svg>'
S={}
N,G='#0B1026','#E4BE48'
path='M-40 600 C300 560 700 560 1080 600 S1900 660 2160 700 S2950 780 3240 830 S4000 920 4320 960 S5000 1020 5400 1050 C5560 1064 5680 1090 5790 1250'
def C(i,bg,fg,ln,body,extra=''):
    return f"""<body style="background:{bg};color:{fg}"><svg class="abs" style="left:0;top:0" width="1080" height="1350" viewBox="{i*1080} 0 1080 1350" fill="none"><path d="{path if i<6 else 'M6440 1010 C6700 1010 6900 960 7100 900 S7450 830 7620 800'}" stroke="{ln}" stroke-width="26" stroke-linecap="round"/>{extra}</svg>{body}{L%('o' if bg!='#fff' else '')}"""
def M(m,t,b,y):
    return f"""<div class="abs big" style="left:64px;top:80px;font-size:168px">{m}</div><div class="abs" style="left:64px;right:64px;top:275px;font-size:62px;line-height:1.2">{t}</div><div class="abs" style="left:64px;width:820px;top:{y}px;font-size:62px;line-height:1.2;font-weight:700">{b}</div>"""
S['bad-hire-1']=C(0,'#fff',N,N,"""<div class="abs big" style="left:64px;right:64px;top:80px;font-size:176px">How a bad hire goes</div><div class="abs" style="left:64px;top:690px;font-size:66px;font-weight:700">Month 1</div><div class="abs" style="left:64px;top:780px;font-size:62px;line-height:1.2">“Honestly, best interview<br>we’ve ever done.”</div>"""+arrow(N))
S['bad-hire-2']=C(1,'#fff',N,N,M('Month 2','A few mistakes. Nothing major.','“They’re still settling in.”',800))
S['bad-hire-3']=C(2,'#fff',N,N,M('Month 3','Late twice this week. Same mistake again.','Nobody says anything to them.',930))
S['bad-hire-4']=C(3,'#fff',N,N,M('Month 4','You’ve now complained about it to your partner, your accountant and the dog.','Still not to them.',1060))
S['bad-hire-5']=C(4,'#fff',N,N,M('Month 5','You’ve had enough. But it’s busy, someone’s on holiday, and it can wait a few weeks.','It can’t.',1140))
S['bad-hire-6']=C(5,N,'#fff',G,f"""<div class="abs big" style="left:64px;top:80px;font-size:168px;color:{G}">Month 6</div><div class="abs big" style="left:64px;right:64px;top:300px;font-size:92px;line-height:1.02">They can now claim unfair dismissal</div><div class="abs" style="left:64px;right:64px;top:560px;font-size:54px;line-height:1.3">Since 1 January, six months’ service is all it takes. Still being on probation doesn’t change that.</div>""",f'<circle cx="5792" cy="1255" r="38" fill="{G}"/>')
row=lambda a,b:f'<div style="display:flex;gap:36px;margin-bottom:26px"><b style="width:210px;flex:none">{a}</b><span>{b}</span></div>'
S['bad-hire-7']=C(6,'#fff',N,'#D8B13C',f"""<div class="abs big" style="left:64px;right:64px;top:80px;font-size:128px">Same hire, handled properly</div><div class="abs" style="left:64px;right:64px;top:385px;font-size:50px;line-height:1.22">{row('Month 1','Tell them what good looks like.')}{row('Month 3','Raise it, with examples.')}{row('Month 4','Decide. Put it in writing.')}</div><div class="abs" style="left:64px;width:780px;bottom:64px;font-size:50px;line-height:1.22;font-weight:700">Free probation checklist,<br>link in bio</div>""")
desk='background:radial-gradient(circle at 30% 20%,#3c4048,#1d1f24 75%)'
A="""<p>Dear Daniel,</p><p>%s for some time now, and the whole team is fed up with it.</p><p>We have talked it over, and %s, %s.</p><p>We wish you all the best for the future.</p>"""
h=lambda t:f'<mark>{t}</mark>'
a1,a2,a3='Your attitude has not been good enough','we have decided to let you go','with immediate effect'
S['two-letters-1']=f"""<body style="{desk}"><div class="abs big" style="left:64px;right:64px;top:70px;color:#fff;font-size:150px">Same dismissal, two letters</div>
<div class="paper" style="left:330px;top:570px;width:760px;height:900px;padding:70px 64px 0 150px;font-size:36px;line-height:1.42;transform:rotate(5deg)"><p>Dear Daniel,</p><p>Following the hearing on 5 January, I have decided to end your employment</p></div>
<div class="paper" style="left:44px;top:500px;width:640px;height:900px;padding:74px 60px;font-size:41px;line-height:1.42;transform:rotate(-4deg)">{A%(a1,a2,a3)}</div>
<div class="abs" style="left:64px;right:0;bottom:0"></div><div class="hand" style="left:520px;top:900px;font-size:112px;transform:rotate(-4deg);background:#fff;padding:14px 34px 4px;box-shadow:0 20px 50px #0007">which would<br>you send?</div>{L%'o'}"""
S['two-letters-2']=f"""<body style="{desk}"><div class="abs big" style="left:64px;top:64px;color:#fff;font-size:150px">Letter A</div><div class="paper" style="left:64px;top:270px;width:952px;height:870px;padding:80px 78px;font-size:50px;line-height:1.45;transform:rotate(-1.5deg)">{A%(a1,a2,a3)}</div><div class="abs" style="left:64px;bottom:76px;color:#fff;font-size:46px">There are at least three problems here</div>{L%'o'}"""
def Z(txt,note,t):
    return f"""<body style="{desk}"><div class="paper" style="left:-90px;top:-60px;width:1240px;height:900px;padding:200px 150px;font-size:86px;line-height:1.38;transform:rotate(-2deg)"><p style="width:900px">{h(txt)}</p><div class="hand" style="left:170px;top:640px;font-size:108px;white-space:nowrap">{note}</div></div><div class="abs" style="left:64px;right:64px;top:900px;color:#fff;font-size:54px;line-height:1.28;letter-spacing:-.01em">{t}</div>{L%'o'}"""
S['two-letters-3']=Z(a1,'what attitude? when?','You can’t defend “attitude” at a tribunal. Say what happened, how often and on which dates.')
S['two-letters-4']=Z(a2,'decided without him','No hearing, no warning and no chance to give his side. That’s where an unfair dismissal claim starts.')
S['two-letters-5']=Z(a3,'where’s his notice?','Unless it’s gross misconduct, he’s owed notice or pay in lieu. The letter doesn’t mention an appeal either.')
S['two-letters-6']=f"""<body style="{desk}"><div class="abs big" style="left:64px;top:64px;color:#fff;font-size:150px">Letter B</div><div class="paper" style="left:64px;top:260px;width:952px;height:910px;padding:62px 70px;font-size:41px;line-height:1.4;transform:rotate(1deg)"><p>Dear Daniel,</p><p>{h('Following the hearing on 5 January')}, I have decided to end your employment for repeated lateness.</p><p>You were {h('late nine times since your final written warning')} on 12 October. {h('You told me your bus route had changed.')} We offered a later start in November and you turned it down.</p><p>You will be {h('paid four weeks’ notice')}. {h('You can appeal in writing')} by 19 January.</p></div><div class="hand" style="left:64px;bottom:66px;color:#fff;font-size:84px;white-space:nowrap">much harder to argue with</div>{L%'o'}"""
S['two-letters-7']=f"""<body style="background:#17181C;color:#fff"><div class="abs big" style="left:64px;right:64px;top:80px;font-size:150px">Same person. Same reason. <span style="color:{G}">Very different day at tribunal.</span></div><div class="abs" style="left:64px;right:64px;top:800px;font-size:54px;line-height:1.3">Letter B can point to dates, warnings, a hearing and an appeal.<br><br>Letter A ignores the Acas Code, which can add up to 25% to the compensation.</div>{L%'o'}"""
S['two-letters-8']=f"""<body style="background:#17181C;color:#fff"><div class="abs big" style="left:64px;right:64px;top:80px;font-size:176px">Got a letter to send this week?</div><div class="abs" style="left:64px;right:64px;top:760px;font-size:64px;line-height:1.25">Talk to us before it goes out, not after.</div><div class="abs" style="left:64px;bottom:76px;font-size:54px;font-weight:700;color:{G}">Free consultation, link in bio</div>{L%'o'}"""
import os
os.makedirs('jan',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(viewport={'width':1080,'height':1350})
    for k,v in S.items():
        open('s.html','w').write('<meta charset=utf8><style>'+css+'</style>'+v)
        pg.goto('file:///home/claude/mock/s.html');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(150);pg.screenshot(path=f'jan/{k}.png')
from PIL import Image
for n in('bad-hire','two-letters'):
    ks=[k for k in S if k.startswith(n)]
    sh=Image.new('RGB',(4*560,2*690),'#888')
    for i,k in enumerate(ks): sh.paste(Image.open(f'jan/{k}.png').convert('RGB').resize((540,675)),((i%4)*560,i//4*690))
    sh.save(n+'.png')
