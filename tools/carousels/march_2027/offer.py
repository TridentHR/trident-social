import os
from playwright.sync_api import sync_playwright
from PIL import Image
src=open('jan.py').read()
exec(src[:src.index("path='M-40")])
desk='background:radial-gradient(circle at 30% 20%,#3c4048,#1d1f24 75%)'
h=lambda t:f'<mark>{t}</mark>'
a1,a2,a3,a4='going up to £30,000 after three months','You’ll get a Christmas bonus','you’ll never have to work a weekend','See you on Monday!'
A=f"<p>Dear Megan,</p><p>It was great to meet you! We’d love you to be our new shop manager, on £28,000, {a1}.</p><p>{a2}, and {a3}.</p><p>{a4}</p>"
S['offer-1']=f"""<body style="{desk}"><div class="abs big" style="left:64px;right:40px;top:70px;color:#fff;font-size:156px">The job offer you shouldn’t send</div>
<div class="paper" style="left:90px;top:560px;width:900px;height:1000px;padding:76px 72px;font-size:47px;line-height:1.42;transform:rotate(-3deg)">{A}</div>
<div class="hand" style="left:250px;top:1190px;font-size:112px;transform:rotate(-4deg);background:#fff;padding:14px 34px 4px;box-shadow:0 20px 50px #0007;white-space:nowrap">seems nice?</div>{L%'o'}"""
S['offer-2']=f"""<body style="{desk}"><div class="abs big" style="left:64px;top:64px;color:#fff;font-size:124px;right:30px">Read it like a contract</div><div class="paper" style="left:64px;top:230px;width:952px;height:835px;padding:62px 78px;font-size:50px;line-height:1.42;transform:rotate(-1.5deg)">{A}</div><div class="abs" style="left:64px;bottom:64px;width:820px;color:#fff;font-size:46px;line-height:1.25">Once she says yes, even on the phone, it probably is one. Can you spot four problems?</div>{L%'o'}"""
def Z(txt,note,t):
    return f"""<body style="{desk}"><div class="paper" style="left:-90px;top:-60px;width:1240px;height:880px;padding:200px 150px;font-size:86px;line-height:1.38;transform:rotate(-2deg)"><p style="width:900px">{h(txt)}</p><div class="hand" style="left:170px;top:640px;font-size:104px;white-space:nowrap">{note}</div></div><div class="abs" style="left:64px;width:940px;top:880px;color:#fff;font-size:54px;line-height:1.28;letter-spacing:-.01em">{t}</div>{L%'o'}"""
S['offer-3']=Z(a1,'even if she’s rubbish?','There’s no “if it goes well” in there. She gets the £2,000 whether she’s brilliant or not.')
S['offer-4']=Z(a2,'how much? every year?','You meant a wee thank you if it’s been a good year. She’s read it as part of her pay.')
S['offer-5']=Z(a3,'never is a long time','Then your Saturday person leaves. You can’t just put Megan on the rota. You’d need her to agree.')
S['offer-6']=Z(a4,'what about the checks?','No mention of references or her right to work. If a bad reference turns up after she’s said yes, you could owe her notice pay.')
S['offer-7']=f"""<body style="background:#17181C;color:#fff"><div class="abs big" style="left:64px;right:64px;top:80px;font-size:140px">“But I put <span style="color:{G}">subject to references”</span></div><div class="abs" style="left:64px;width:940px;top:400px;font-size:54px;line-height:1.3">So did a firm that pulled a job about three weeks before the start date. Nobody had failed a check. The project was just delayed.<br><br>Last year an appeal judge said there was already a contract. He was owed <b>three months’ notice</b>.<br><br>So say it plainly: there’s no contract until the checks are done.</div>{L%'o'}"""
S['offer-8']=f"""<body style="{desk}"><div class="abs big" style="left:64px;top:64px;color:#fff;font-size:150px">Send this one</div><div class="paper" style="left:64px;top:255px;width:952px;height:905px;padding:50px 62px;font-size:41px;line-height:1.36;transform:rotate(1deg)"><p>Dear Megan,</p><p>It was great to meet you! We’d love you to be our new shop manager, on £28,000 a year.</p><p>{h('We’ll review your pay after six months.')} {h('Any bonus is up to us each year.')} You’ll normally work Monday to Friday, {h('with some weekends')}.</p><p>We need two references we’re happy with and a right to work check first. {h('There’s no contract between us until they’re done.')}</p><p>If that all sounds good, we’d like you to start on 12 April. I’ve attached the contract for you to read.</p></div><div class="hand" style="left:64px;bottom:66px;color:#fff;font-size:88px;white-space:nowrap">still friendly, no surprises</div>{L%'o'}"""
S['offer-9']=f"""<body style="background:{N};color:#fff"><div class="abs big" style="left:64px;right:64px;top:80px;font-size:176px">Got an offer to send this week?</div><div class="abs" style="left:64px;right:64px;top:760px;font-size:62px;line-height:1.28">Our free contracts guide has a checklist of what has to be in writing before they start.</div><div class="abs" style="left:64px;bottom:76px;font-size:54px;font-weight:700;color:{G}">Link in bio</div>{L%'o'}"""
os.makedirs('off',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(viewport={'width':1080,'height':1350})
    for k,v in S.items():
        open('s.html','w').write('<!DOCTYPE html><meta charset=utf8><style>'+css+'</style>'+v)
        pg.goto('file:///home/claude/mock/s.html');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(150);pg.screenshot(path=f'off/{k}.png')
sh=Image.new('RGB',(5*450-10,2*575-10),'#888')
for i,k in enumerate(S): sh.paste(Image.open(f'off/{k}.png').convert('RGB').resize((440,550)),((i%5)*450,i//5*575))
sh.save('off/sheet.png')
