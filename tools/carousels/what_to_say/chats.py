import os
from playwright.sync_api import sync_playwright
from PIL import Image
f=open('feb.py').read(); exec(f[:f.index("S['who-won-1']")])
S={}
BG='#D9E3EE';GR='#5A6679'
def bub(y,t,s,fill,c,side,w,extra=''):
    notail=extra=='x'
    x='left:64px' if side=='l' else 'right:64px'
    tx='left:56px' if side=='l' else 'right:56px'
    pth='M0 0H56C50 30 26 52 0 58C12 40 12 20 0 0Z' if side=='l' else 'M56 0H0C6 30 30 52 56 58C44 40 44 20 56 0Z'
    return f'<div class="abs" style="{x};top:{y}px;width:{w}px"><div style="background:{fill};color:{c};border-radius:44px;padding:44px 52px;font-size:{s}px;line-height:1.24;{extra}">{t}</div><svg style="position:absolute;{"display:none;" if notail else ""}bottom:-54px;{tx}" width="56" height="58"><path d="{pth}" fill="{fill}"/></svg></div>'
def pg(b,logo='o',a=1): return f'<body style="background:{BG};color:{N}">{b}{arrow(N) if a else ""}{L%logo}'
S['1']=pg(bub(80,'<div class="big" style="position:static;font-size:186px">Five chats every boss puts off.</div>',186,N,'#fff','l',952)+T(64,850,140,'Here’s how to start them.'))
def ch(i,h,dl,d,s,y,hs=132,ds=52,ss=70):
    S[str(i)]=pg(T(64,72,hs,h)+P(y,dl,50,GR,b=700)+bub(y+82,f'<span style="text-decoration:line-through;text-decoration-thickness:4px">{d}</span>' if dl!='Don’t' else d,ds,'#fff',GR,'l',800,'' if dl!='Don’t' else 'x')+P(y+ (330 if len(d)<40 else 390),'Say',50,N,b=700,w=952).replace('left:64px','left:64px;text-align:right')+bub(y+(412 if len(d)<40 else 472),s,ss,N,'#fff','r',880,'font-weight:600;'))
ch(2,'They’re always late','Don’t say','“Nice of you to join us.”','“You’ve been late four times this month. What’s going on?”',250,120)
ch(3,'Their work isn’t good enough','Don’t say','“You need to buck up.”','“The last three orders went out wrong. Talk me through what happened.”',370,ss=64)
ch(4,'They smell','Don’t','Leave a can of Lynx on their desk.','“This is awkward, but I’d want someone to tell me. I’ve noticed a bit of a smell this week. Is everything OK?”',250,150,ss=60)
ch(5,'You can’t give them a pay rise','Don’t say','“I’ll see what I can do.”','“I can’t do it right now, and here’s why. Let’s look at it again in April.”',370,ss=64)
ch(6,'They shout “I quit” and storm off','Don’t say','“Fine. Leave your keys.”','“Go home and cool off. We’ll talk tomorrow.”',370,ss=66)
for s,t in(('','Free consultation, link in bio'),('-post','Free consultation, link in the post')):
    S['7'+s]=f'<body style="background:{N};color:#fff">'+T(64,80,168,'Got one you’re putting off?',G)+P(480,'Say it early and say it kindly. Then stop talking and let them answer.',60)+P(720,'If you don’t know how to start it, tell us what’s going on and we’ll help you find the words.',60)+f'<div class="abs" style="left:64px;bottom:76px;font-size:46px;color:{G}">{t}</div>'+L%'o'
os.makedirs('chats',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');q=b.new_page(viewport={'width':1080,'height':1350})
    for k,v in S.items():
        open('s.html','w').write('<!DOCTYPE html><meta charset=utf8><style>'+css+'</style>'+v)
        q.goto('file:///home/claude/mock/s.html');q.evaluate('document.fonts.ready');q.wait_for_timeout(150);q.screenshot(path=f'chats/{k}.png')
sh=Image.new('RGB',(2220,1370),'#888')
for i in range(7): sh.paste(Image.open(f'chats/{i+1}.png').convert('RGB').resize((540,675)),((i%4)*560,i//4*695))
sh.save('send/Five chats every boss puts off.png')
