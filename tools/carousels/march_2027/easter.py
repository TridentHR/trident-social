import os
from playwright.sync_api import sync_playwright
from PIL import Image
src=open('jan.py').read()
exec(src[:src.index("path='M-40")])
CR='#F1EADB';RD='#C8281E'
T=lambda y,s,t,c=N,w=952:f'<div class="abs big" style="left:64px;top:{y}px;width:{w}px;font-size:{s}px;color:{c}">{t}</div>'
P=lambda y,t,s=54,c=N,w=952,b=400:f'<div class="abs" style="left:64px;top:{y}px;width:{w}px;font-size:{s}px;line-height:1.28;color:{c};font-weight:{b}">{t}</div>'
# planner: rows of staff, one block each; off = holiday, x = cancelled, s = sick
names=['Ali','Beth','Dan','Eve','Kit']
def plan(x,cells,dark):
    ln='#ffffff30' if dark else '#0B102630'; tx='#fff' if dark else N; o=''
    for i,(n,c) in enumerate(zip(names,cells)):
        y=885+i*58
        fill={'off':G if dark else '#8FB7D9','ask':'none','x':'none','s':RD,'in':'none','':'none'}[c]
        lab={'off':'off','ask':'asked','x':'cancelled','s':'sick','in':'working','':''}[c]
        st=f'background:{fill};color:{"#fff" if c=="s" else N}' if fill!='none' else f'border:3px dashed {ln[:7]+"80"};color:{tx}'
        if c=='': st=f'border:3px solid {ln}'
        if c=='x': st+=f';text-decoration:line-through;color:{RD};border-color:{RD}'
        o+=f'<div class="abs" style="left:{x}px;top:{y}px;width:110px;font-size:36px;line-height:50px;color:{tx}">{n}</div><div class="abs" style="left:{x+104}px;top:{y}px;width:312px;height:48px;border-radius:10px;font-size:32px;line-height:44px;text-align:center;font-weight:600;{st}">{lab}</div>'
    return o
def W(when,a,b,pa,pb,extra=''):
    return f'''<body style="background:{CR}"><div class="abs" style="left:540px;top:0;width:540px;height:1350px;background:{N}"></div>
<div class="abs" style="left:0;right:0;top:0;height:190px;background:#fff"></div>{T(44,112,when)}
<div class="abs big" style="left:64px;top:236px;font-size:92px;color:{N}">Craig</div><div class="abs big" style="left:600px;top:236px;font-size:92px;color:{G}">Nicola</div>
<div class="abs" style="left:64px;top:360px;width:430px;font-size:50px;line-height:1.24;color:{N}">{a}</div><div class="abs" style="left:600px;top:360px;width:420px;font-size:50px;line-height:1.24;color:#fff">{b}</div>
{plan(64,pa,0)}{plan(600,pb,1)}{extra}'''
S['easter-1']=f'''<body style="background:{CR}"><div class="abs" style="left:540px;top:600px;width:540px;height:750px;background:{N}"></div><div class="abs" style="left:0;right:0;top:0;height:600px;background:#fff"></div>'''+T(76,172,'Everyone wants Easter off',w=1000)+P(455,'Same problem. Two managers.',60,b=600)+f'''<div class="abs big" style="left:64px;top:700px;font-size:150px;color:{N}">Craig</div><div class="abs big" style="left:600px;top:700px;font-size:150px;color:{G}">Nicola</div><div class="abs" style="left:64px;top:880px;width:420px;font-size:54px;line-height:1.25;color:{N}">“We’ll sort it nearer the time.”</div><div class="abs" style="left:600px;top:880px;width:420px;font-size:54px;line-height:1.25;color:#fff">“Requests in by the end of January, please.”</div>'''+arrow(N)+L%'o'
S['easter-2']=W('January','Five people work for Craig. He needs two of them in over Easter.<br><br>He says nothing.','Same for Nicola.<br><br>She asks everyone at once and gives them a date to reply by.',['']*5,['ask']*5)
S['easter-3']=W('February','Says yes to whoever catches him in the corridor.<br><br>All five catch him in the corridor.','Looks at all five together. Says yes to three.<br><br>Tells the other two no, and why, while they can still make other plans.',['off']*5,['off','in','off','off','in'])
S['easter-4']=W('The week before','Looks at the calendar. Swears.<br><br>Cancels Dan and Eve. Eve’s already paid for flights.','Buys the Easter eggs.',['off','off','x','x','off'],['off','in','off','off','in'])
S['easter-5']=W('Good Friday','Eve’s in, but she’s put in a complaint. Dan’s phoned in sick.<br><br>Craig’s covering Dan’s shift himself.','At home. Phone hasn’t rung.',['off','off','s','in','off'],['off','in','off','off','in'])
S['easter-6']='x'
S['easter-7']='x'
S['easter-8']='x'
R=lambda h,b:f'<div style="margin-bottom:38px"><div style="font-size:60px;font-weight:700;line-height:1.1">{h}</div><div style="font-size:50px;line-height:1.26;margin-top:10px">{b}</div></div>'
S['easter-6']=f'<body style="background:#fff;color:{N}">'+T(64,150,'The rules')+f'''<div class="abs" style="left:64px;top:265px;width:940px">{R('You can say no','Give as much notice as the time they asked for, plus a day. So for five days off, six days’ notice.')}{R('You can cancel it too','Same notice, unless their contract says different. If they’ve already paid for a trip, expect a row.')}{R('It isn’t always a day off','Whether they get the bank holidays depends on their contract.')}</div>'''+L%''
S['easter-7']=f'<body style="background:{CR};color:{N}">'+T(64,150,'If you’re Craig right now')+P(400,'Don’t cancel anyone yet. Ask who’d be happy to swap, and offer something for it, like an extra day off later.<br><br>If someone’s off for church or family reasons, listen before you decide.<br><br>Then put a date in the diary for summer requests. Today.',58,w=930)+L%''
S['easter-8']=f'<body style="background:{N};color:#fff">'+T(64,176,'So, which one are you?',G)+P(500,'Tag the Craig in your life. Or don’t, if he does your rota.',68,'#fff')+P(860,'Our holiday guide covers bank holidays, carry over and how to say no.',56,'#fff',w=930)+f'<div class="abs" style="left:64px;bottom:76px;font-size:54px;font-weight:700;color:{G}">It’s free, link in bio</div>'+L%'o'
for k in ('easter-2','easter-3','easter-4','easter-5'): S[k]+=L%'o'
os.makedirs('eas',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(viewport={'width':1080,'height':1350})
    for k,v in S.items():
        open('s.html','w').write('<!DOCTYPE html><meta charset=utf8><style>'+css+'</style>'+v)
        pg.goto('file:///home/claude/mock/s.html');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(150);pg.screenshot(path=f'eas/{k}.png')
sh=Image.new('RGB',(4*560-20,2*695-20),'#888')
for i,k in enumerate(S): sh.paste(Image.open(f'eas/{k}.png').convert('RGB').resize((540,675)),((i%4)*560,i//4*695))
sh.save('eas/sheet.png')
