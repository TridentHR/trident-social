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
S['ignore-1']=D(B(90,f'<span class="big" style="font-size:176px;display:block">{Q}</span>',176,True,952,'56px 56px 64px')+P(950,'Now imagine it being read out at a tribunal.',62,G,860,600)+arrow('#fff'))
S['ignore-2']=D(T(64,150,'How it started')+P(245,'Laura’s told her manager that Mark keeps making comments about her. It’s the third time this year. Her manager messages you.',54)+B(610,'Laura’s complaining about Mark again',56)+B(840,Q,56,True)+B(1070,'haha ok',56))
S['ignore-3']=f'''<body style="{desk};color:#fff">'''+T(64,134,'Nine months later')+P(245,'Laura’s left and she’s made a claim. Your message has been printed out.',54)+f'''<div class="paper" style="left:90px;top:470px;width:800px;height:1000px;padding:84px 76px;font-size:43px;line-height:1.5;transform:rotate(-2.5deg)"><div style="text-align:right;margin-bottom:44px;color:#666">214</div><p>Laura’s complaining about Mark again</p><p><mark>{Q}</mark></p><p>haha ok</p></div><div class="hand" style="left:190px;top:1125px;font-size:92px;transform:rotate(-4deg)">that’s your message</div>'''+L%'o'
def R(y,a,b): return f'<div class="abs" style="left:64px;top:{y}px;width:952px"><div style="font-size:74px;font-weight:700;line-height:1.1;color:{N}">“{a}”</div><div style="font-size:56px;line-height:1.26;margin-top:16px">{b}</div></div>'
S['ignore-4']=f'<body style="background:{CR};color:{N}">'+T(64,120,'What the tribunal hears')+R(370,'Just ignore her','You knew, and you chose to do nothing.')+R(655,'she’s always','She’d told you more than once.')+R(895,'moaning','You’d made your mind up before you asked her what happened.')+L%''
S['ignore-5']=D(T(64,150,'“But that was a private chat”',w=900)+P(405,'Not any more.<br><br>If it’s relevant to the claim, it has to be handed over. That includes WhatsApp.<br><br>She can also ask for a copy of the information you hold about her, without making a claim at all.<br><br><b>And don’t delete it.</b> That looks far worse than the message did.',54,w=940))
S['ignore-6']=D(T(64,150,'Send this instead')+B(290,'Laura’s complaining about Mark again',56)+B(530,'Thanks for telling me. I’ll speak to her today and find out what’s happened. Can you send me what she’s told you so far?',60,True,860)+P(1040,'Then actually speak to her.',58,G,860,600))
S['ignore-7']=f'<body style="background:{N};color:#fff">'+T(64,150,'Before you press send',G)+P(420,'Picture it being read out slowly, in a quiet room, with her sitting across from you.<br><br>Still happy with it?',68)+P(980,'Someone raised a complaint?<br>Our grievance guide is free.',56,b=700)+f'<div class="abs" style="left:64px;bottom:76px;font-size:54px;color:{G}">Link in bio</div>'+L%'o'
os.makedirs('ign',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(viewport={'width':1080,'height':1350})
    for k,v in S.items():
        open('s.html','w').write('<!DOCTYPE html><meta charset=utf8><style>'+css+'</style>'+v)
        pg.goto('file:///home/claude/mock/s.html');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(150);pg.screenshot(path=f'ign/{k}.png')
sh=Image.new('RGB',(4*560-20,2*695-20),'#888')
for i,k in enumerate(S): sh.paste(Image.open(f'ign/{k}.png').convert('RGB').resize((540,675)),((i%4)*560,i//4*695))
sh.save('ign/sheet.png')
