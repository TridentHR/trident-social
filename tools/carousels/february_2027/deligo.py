import os
from playwright.sync_api import sync_playwright
from PIL import Image
src=open('jan.py').read()
exec(src[:src.index("path='M-40")])
im=Image.open('/home/claude/trident-social/2027-01-05-deligo-relaunch/deligo-2.png').convert('RGB')
im.crop((86,1182,330,1260)).save('dl.png'); print(im.getpixel((20,1200)))
DG,EM,MN,GD,GL='#0A4A3A','#0F7B5F','#E9F3EE','#B8901C','#D4AF37'
F=f'<div class="abs" style="left:0;right:0;bottom:0;height:150px;background:{DG}"></div><img class="abs" src="dl.png" style="left:54px;bottom:36px">'
def pg_(bg,fg,b,x=''): return f'<body style="background:{bg};color:{fg}">{b}{F}{x}'
H=lambda y,s,t,c='inherit',w=952:f'<div class="abs" style="left:64px;top:{y}px;width:{w}px;font-size:{s}px;font-weight:600;line-height:1.02;letter-spacing:-.045em;color:{c}">{t}</div>'
P=lambda y,t,s=54,c='inherit',w=940,b=400:f'<div class="abs" style="left:64px;top:{y}px;width:{w}px;font-size:{s}px;line-height:1.28;color:{c};font-weight:{b}">{t}</div>'
ar=lambda c:arrow(c).replace('left:64px;bottom:88px','right:64px;bottom:53px')
def Q(t): return pg_('#fff',DG,H(100,168,t)+P(960,'Yes or no?',66,GD,b=600),ar('#fff'))
def A(v,col,t,ask): return pg_(MN,DG,H(50,250,v,col)+P(345,t,58)+f'<div class="abs" style="left:64px;top:760px;width:952px;background:#fff;border-radius:36px;padding:52px 48px"><div style="font-size:58px;line-height:1.22;font-weight:600">{ask}</div></div>')
S['deligo-1']=pg_(DG,'#fff',H(110,178,'Can you ask this at interview?')+P(900,'Three questions. Keep score.',66,GL,b=600),ar('#fff'))
S['deligo-2']=Q('“Do you have kids?”')
S['deligo-3']=A('No.','#B23A2E','What you really want to know is whether they can do the hours. So ask that, and ask everyone, not just the women:','“It’s 8 till 4, with one Saturday a month. Can you do that?”')
S['deligo-4']=Q('“How many sick days did you take last year?”')
S['deligo-5']=A('No.','#B23A2E','With a few exceptions, questions about health have to wait until you’ve offered them the job. You can ask this, though:','“Is there anything you need from us for the interview?”')
S['deligo-6']=Q('“Do you have the right to work in the UK?”')
S['deligo-7']=A('Yes.',EM,'But ask everyone. If you only ask the person with the accent, you’ve got a problem. Then:','Do the actual check on whoever you hire, before their first day.')
S['deligo-8']=pg_('#fff',DG,H(80,140,'The easy way to stay out of trouble')+P(545,'Write your questions down first.<br><br>Ask everyone the same ones.<br><br>Score the answers as you go, and keep your notes.',66))
S['deligo-9']=pg_(DG,'#fff',H(110,150,'Or let Deligo keep it straight')+P(480,'Book the interviews, score everyone the same way and make the offer, all in one place.',62)+P(800,'From £59 for a single job, or £79 a month. Prices plus VAT.',50,'#CFE3DB')+P(1010,'deligorecruitment.co.uk',66,GL,b=600),P(1248,'A Trident HR service',38,'#CFE3DB',w=952).replace('font-weight:400','text-align:right;font-weight:400'))
os.makedirs('del',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(viewport={'width':1080,'height':1350})
    for k,v in S.items():
        open('s.html','w').write('<!DOCTYPE html><meta charset=utf8><style>'+css+'</style>'+v)
        pg.goto('file:///home/claude/mock/s.html');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(150);pg.screenshot(path=f'del/{k}.png')
sh=Image.new('RGB',(5*450-10,2*575-10),'#888')
for i,k in enumerate(S): sh.paste(Image.open(f'del/{k}.png').convert('RGB').resize((440,550)),((i%5)*450,i//5*575))
sh.save('del/sheet.png')
