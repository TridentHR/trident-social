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
S['pay-rise-1']=f'''<body style="background:{ch}"><div class="abs" style="left:0;right:0;top:0;height:780px;background:linear-gradient(#3a3d45,{ch});color:#ffffff88;font-size:44px;text-align:center;padding-top:300px">your photo goes here</div>'''+T(705,122,'Your best worker’s been offered £3,000 more elsewhere','#fff')+f'<div class="abs" style="left:64px;top:1090px;color:{G};font-size:58px;font-weight:600">What would you do?</div>'+arrow('#fff')+L%'o'
S['pay-rise-2']=D(T(64,150,'Meet Sam')+P(290,'Five years in. Never late. Knows where everything is, including the stuff nobody ever wrote down.<br><br>Now there’s an offer from down the road for £3,000 more, and Sam wants an answer by Friday.<br><br>You’ve just felt your stomach drop.',62))
S['pay-rise-3']=f'''<body style="background:{ch}"><div class="abs" style="inset:0 0 675px 0;background:{CR};color:{N};padding:70px 64px"><div class="big" style="font-size:210px">A</div><div class="big" style="font-size:92px;margin-top:30px">Match it</div><div style="font-size:46px;margin-top:24px">Sorted before lunch.</div></div>
<div class="abs" style="inset:675px 0 0 0;color:#fff;padding:70px 64px"><div class="big" style="font-size:210px;color:{G}">B</div><div class="big" style="font-size:92px;margin-top:30px">Ask why they were looking</div><div style="font-size:46px;margin-top:24px">Then talk about money.</div></div>{L%'o'}'''
S['pay-rise-4']=D(f'<div class="abs big" style="left:52px;top:40px;font-size:430px;color:{G}">B.</div>'+T(510,120,'It might not be about the money')+P(800,'It could be the hours. It could be the manager. It could be five years without anyone saying thanks.<br><br>If it’s one of those, £3,000 only buys you a few quiet months.',54,w=930))
S['pay-rise-5']=f'<body style="background:{CR};color:{N}">'+T(64,150,'Then there’s everyone else')+P(420,'People talk about pay. Assume they’ll find out.<br><br>If a woman does the same job as a man for less, or the other way round, you need a genuine reason for the gap, and you need to be able to prove it.<br><br><b>“Sam asked and nobody else did” is a weak one.</b>',58,w=940)+L%''
S['pay-rise-6']=D(T(64,150,'What to say')+P(270,'“I don’t want to lose you. What made you start looking?”',84,b=600)+P(660,'Listen to the answer.<br><br>Look at what everyone else in that job gets.<br><br>Then give Sam a proper answer by Friday, even if it’s no.',58,w=930))
S['pay-rise-7']=f'''<body style="background:{ch}"><div class="abs" style="inset:0 0 675px 0;background:{CR};color:{N};padding:80px 64px"><div class="big" style="font-size:104px">If you can pay it</div><div style="font-size:52px;margin-top:34px;line-height:1.28">Put it in writing with the date it starts. Keep a note of why, in case someone asks. Fix whatever else came up too.</div></div>
<div class="abs" style="inset:675px 0 0 0;color:#fff;padding:80px 64px"><div class="big" style="font-size:104px;color:{G}">If you can’t</div><div style="font-size:52px;margin-top:34px;line-height:1.28;width:900px">Say so. Offer what you can, like hours or training. Don’t promise a rise “in a few months” unless you mean it.</div></div>{L%'o'}'''
S['pay-rise-8']=f'<body style="background:{N};color:#fff">'+T(64,150,'Don’t wait for the job offer',G)+P(420,'When did you last ask your best person if they’re happy?<br><br>It’s a lot cheaper than finding another Sam.',68)+P(980,'Not sure what you can offer?<br>Talk to us first.',56,b=700)+f'<div class="abs" style="left:64px;bottom:76px;font-size:46px;color:{G}">Free consultation, link in bio</div>'+L%'o'
os.makedirs('pay',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(viewport={'width':1080,'height':1350})
    for k,v in S.items():
        open('s.html','w').write('<!DOCTYPE html><meta charset=utf8><style>'+css+'</style>'+v)
        pg.goto('file:///home/claude/mock/s.html');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(150);pg.screenshot(path=f'pay/{k}.png')
sh=Image.new('RGB',(4*560-20,2*695-20),'#888')
for i,k in enumerate(S): sh.paste(Image.open(f'pay/{k}.png').convert('RGB').resize((540,675)),((i%4)*560,i//4*695))
sh.save('pay/sheet.png')
