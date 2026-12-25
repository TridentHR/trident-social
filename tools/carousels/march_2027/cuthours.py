import os
from playwright.sync_api import sync_playwright
from PIL import Image
src=open('jan.py').read()
exec(src[:src.index("path='M-40")])
ch='#17181C';CR='#F4F3EF'
desk='background:radial-gradient(circle at 30% 20%,#3c4048,#1d1f24 75%)'
T=lambda y,s,t,c='inherit',w=952:f'<div class="abs big" style="left:64px;top:{y}px;width:{w}px;font-size:{s}px;color:{c}">{t}</div>'
P=lambda y,t,s=54,c='inherit',w=952,b=400:f'<div class="abs" style="left:64px;top:{y}px;width:{w}px;font-size:{s}px;line-height:1.28;color:{c};font-weight:{b}">{t}</div>'
def B(y,t,s,me=False,w=800,pad='34px 44px'):
    side='right:64px' if me else 'left:64px'
    col=f'background:{CR};color:{N}' if me else 'background:#30333b;color:#fff'
    r='44px 44px 10px 44px' if me else '44px 44px 44px 10px'
    return f'<div class="abs" style="{side};top:{y}px;max-width:{w}px;padding:{pad};border-radius:{r};{col};font-size:{s}px;line-height:1.22">{t}</div>'
Q='Just ignore her, she’s always moaning'
D=lambda b,logo='o':f'<body style="background:{ch};color:#fff">{b}{L%logo}'
S['cut-hours-1']=f'''<body style="background:{ch}"><div class="abs" style="left:0;right:0;top:0;height:780px;background:linear-gradient(#3a3d45,{ch});color:#ffffff88;font-size:44px;text-align:center;padding-top:300px">your photo goes here</div>'''+T(705,122,'You need to cut everyone’s hours. One person says no.','#fff')+f'<div class="abs" style="left:64px;top:1090px;color:{G};font-size:58px;font-weight:600">What would you do?</div>'+arrow('#fff')+L%'o'
S['cut-hours-2']=D(T(64,150,'Meet Moira')+P(280,'It’s been a quiet winter. You need your four café staff to drop from 30 hours a week to 24, or you can’t cover the wages.<br><br>Three of them say yes.<br><br>Moira’s got rent to pay. She says no.',62))
S['cut-hours-3']=f'''<body style="background:{ch}"><div class="abs" style="inset:0 0 675px 0;background:{CR};color:{N};padding:70px 64px"><div class="big" style="font-size:210px">A</div><div class="big" style="font-size:92px;margin-top:30px">Put her on 24 hours anyway</div><div style="font-size:46px;margin-top:24px">Everyone else managed it.</div></div>
<div class="abs" style="inset:675px 0 0 0;color:#fff;padding:70px 64px"><div class="big" style="font-size:210px;color:{G}">B</div><div class="big" style="font-size:92px;margin-top:30px">Keep talking to her</div><div style="font-size:46px;margin-top:24px">Leave her hours alone until it’s agreed.</div></div>{L%'o'}'''
S['cut-hours-4']=D(f'<div class="abs big" style="left:52px;top:40px;font-size:430px;color:{G}">B.</div>'+T(510,120,'Her hours are in her contract')+P(800,'Unless it says you can change them, you need her to agree.<br><br>Cut them anyway and she can claim the missing wages. She could even resign and take you to a tribunal.',54,w=930))
S['cut-hours-5']=f'<body style="background:{CR};color:{N}">'+T(64,132,'“Can’t I sack her and offer her the new hours?”')+P(480,'That’s fire and rehire, and it’s already a last resort.<br><br>From 22 March it gets much harder. Sacking someone for refusing a cut to their hours will be automatically unfair in most cases, however long they’ve worked for you.<br><br><b>So don’t try to rush it through, either.</b>',54,w=940)+L%''
S['cut-hours-6']=D(T(64,150,'How to get a yes')+P(290,'A trial with an end date, like three months.<br><br>Fewer days, so she saves on travel or childcare.<br><br>Dropping two hours now and the rest later.<br><br>Asking if anyone else would like to do even less.',60,w=930))
S['cut-hours-7']=f'''<body style="background:{ch}"><div class="abs" style="inset:0 0 675px 0;background:{CR};color:{N};padding:80px 64px"><div class="big" style="font-size:104px">If she says yes</div><div style="font-size:52px;margin-top:34px;line-height:1.28">Confirm the new hours, the pay and the start date in writing. If it’s a trial, say when her old hours come back.</div></div>
<div class="abs" style="inset:675px 0 0 0;color:#fff;padding:80px 64px"><div class="big" style="font-size:104px;color:{G}">If it’s still no</div><div style="font-size:52px;margin-top:34px;line-height:1.28;width:900px">Ask yourself if there’s really enough work for four people. If there isn’t, it could be a redundancy, and that has its own process.</div></div>{L%'o'}'''
S['cut-hours-8']=f'<body style="background:{N};color:#fff">'+T(64,160,'Thinking of cutting hours?',G)+P(440,'Start talking before you need to, not the week the money runs out.<br><br>Our free guide goes through how to change someone’s contract, step by step.',66)+f'<div class="abs" style="left:64px;bottom:76px;font-size:54px;font-weight:700;color:{G}">Link in bio</div>'+L%'o'
os.makedirs('cut',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(viewport={'width':1080,'height':1350})
    for k,v in S.items():
        open('s.html','w').write('<!DOCTYPE html><meta charset=utf8><style>'+css+'</style>'+v)
        pg.goto('file:///home/claude/mock/s.html');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(150);pg.screenshot(path=f'cut/{k}.png')
sh=Image.new('RGB',(4*560-20,2*695-20),'#888')
for i,k in enumerate(S): sh.paste(Image.open(f'cut/{k}.png').convert('RGB').resize((540,675)),((i%4)*560,i//4*695))
sh.save('cut/sheet.png')
