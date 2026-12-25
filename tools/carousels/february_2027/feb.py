import re,os
from playwright.sync_api import sync_playwright
from PIL import Image
src=open('jan.py').read()
exec(src[:src.index("path='M-40")])
ch='#17181C';CR='#F4F3EF'
# Who won: navy = the boss, cream = the office manager. The split moves with the argument.
def W(l,r,body,arrowc=None,logo='o'):
    return f'''<body style="background:{CR};color:{N}"><svg class="abs" style="left:0;top:0" width="1080" height="1350"><path d="M0 0H1080V{r}L0 {l}Z" fill="{N}"/></svg>{body}{arrow(arrowc) if arrowc else ''}{L%logo}'''
T=lambda x,y,s,t,c='inherit',w=952:f'<div class="abs big" style="left:{x}px;top:{y}px;width:{w}px;font-size:{s}px;color:{c}">{t}</div>'
P=lambda y,t,s=54,c='inherit',w=952,b=400:f'<div class="abs" style="left:64px;top:{y}px;width:{w}px;font-size:{s}px;line-height:1.28;color:{c};font-weight:{b}">{t}</div>'
S['who-won-1']=W(620,530,T(64,64,122,'She called her boss a d***head. He sacked her on the spot.','#fff',960)+T(64,700,250,'Who won?')+P(985,'A real tribunal case.',58),N,'')
S['who-won-2']=W(0,0,T(64,72,150,'What happened')+P(270,'A small building firm. An office manager with three and a half years in. A meeting about her work gets heated.<br><br>She tells her boss that anyone else would have walked years ago. She only stayed because of',54)+T(64,775,122,'“you two d***heads”')+P(935,'The other one was his wife, who ran the firm with him.<br><br><b>“That’s it, you’re sacked.”</b>',54,w=880),None,'')
S['who-won-3']=W(1010,880,T(64,72,150,'The case for the boss','#fff')+P(420,'She said it to his face.<br><br>It was about his wife too.<br><br>With only six staff, there’s nowhere to hide from each other.',58,'#fff',880),None,'')
S['who-won-4']=W(330,200,T(64,410,150,'The case for the office manager')+P(765,'She’d never had a warning.<br><br>It was one comment, in a heated meeting.<br><br>There was no hearing, and no notice pay.',58,w=860),None,'')
S['who-won-5']=W(740,610,T(64,72,260,'The boss?','#fff')+T(64,800,260,'Or her?')+P(1085,'Pick one before you swipe.',58,w=800),N,'')
S['who-won-6']=W(0,0,T(64,72,300,'She did.')+T(64,460,210,'£29,130')+P(710,'£15,042 in compensation, plus £14,087 towards her legal costs.',60)+P(935,'That includes an extra £2,266 because the firm didn’t follow the Acas Code.',50,w=860),None,'')
S['who-won-7']=W(0,0,T(64,72,150,'Why the firm lost')+P(290,'<b>It was a one-off.</b> Rude, but not gross misconduct.<br><br><b>Its own contract said so.</b> It listed insulting language as something you’d be warned for first.<br><br><b>It tried to fix it afterwards.</b> It said she was only suspended, then ran a disciplinary weeks later. The judge called that contrived.',54,w=930),None,'')
S['who-won-8']=f'''<body style="background:{N};color:#fff">'''+T(64,72,150,'What he should have done',G)+P(395,'End the meeting. Everyone goes home.<br><br>Read the contract before doing anything.<br><br>Hold a proper hearing, then decide. This was probably a warning.',54)+P(1035,'About to sack someone?<br>Talk to us before you do.',56,b=700)+f'<div class="abs" style="left:64px;bottom:76px;font-size:46px;color:{G}">Free consultation, link in bio</div>'+L%'o'
# Mondays
S['mondays-1']=f'''<body style="background:{ch}"><div class="abs" style="left:0;right:0;top:0;height:820px;background:linear-gradient(#3a3d45,{ch});color:#ffffff88;font-size:44px;text-align:center;padding-top:340px">your desk photo goes here</div>'''+T(64,800,128,'Off sick every other Monday.','#fff')+f'<div class="abs" style="left:64px;top:1090px;color:{G};font-size:58px;font-weight:600">What would you do?</div>'+arrow('#fff')+L%'o'
S['mondays-2']=f'<body style="background:{ch};color:#fff">'+T(64,72,150,'Meet Jamie')+P(290,'Good at the job. Everyone likes him.<br><br>Six Mondays off since October. A bad stomach, a migraine, a bad stomach, another migraine...<br><br>The rest of the team have started a sweepstake.',62)+L%'o'
S['mondays-3']=f'''<body style="background:{ch}"><div class="abs" style="inset:0 0 675px 0;background:{CR};color:{N};padding:70px 64px"><div class="big" style="font-size:210px">A</div><div class="big" style="font-size:92px;margin-top:30px">Tell him you know he’s at it</div><div style="font-size:46px;margin-top:24px">Six Mondays? Come on.</div></div>
<div class="abs" style="inset:675px 0 0 0;color:#fff;padding:70px 64px"><div class="big" style="font-size:210px;color:{G}">B</div><div class="big" style="font-size:92px;margin-top:30px">Show him the dates and ask</div><div style="font-size:46px;margin-top:24px">Then let him talk.</div></div>{L%'o'}'''
S['mondays-4']=f'<body style="background:{ch};color:#fff">'+f'<div class="abs big" style="left:52px;top:40px;font-size:430px;color:{G}">B.</div>'+T(64,510,120,'You might be right. You can’t prove it.')+P(800,'And if it turns out he has a condition behind those migraines, you’ve just accused him of making it up.<br><br>Regular migraine can count as a disability.',54,w=930)+L%'o'
S['mondays-5']=f'<body style="background:{CR};color:{N}">'+T(64,72,150,'What to say')+P(290,'“You’ve been off six Mondays since October. Here are the dates. Is there something going on?”',72,b=600)+P(800,'Then stop talking.<br><br>Have the chat every time he comes back, and do the same for everyone else. Write down what was said.',54,w=930)+L%''
S['mondays-6']=f'''<body style="background:{ch}"><div class="abs" style="inset:0 0 675px 0;background:{CR};color:{N};padding:80px 64px"><div class="big" style="font-size:104px">If there’s a health reason</div><div style="font-size:52px;margin-top:34px;line-height:1.28">Ask what would help. Get medical advice if you need it. Think about changes to his job or hours before you think about warnings.</div></div>
<div class="abs" style="inset:675px 0 0 0;color:#fff;padding:80px 64px"><div class="big" style="font-size:104px;color:{G}">If there isn’t</div><div style="font-size:52px;margin-top:34px;line-height:1.28;width:900px">Tell him it has to improve, and by when. If it doesn’t, follow your absence procedure. That can end in a warning.</div></div>{L%'o'}'''
S['mondays-7']=f'<body style="background:{ch};color:#fff">'+T(64,72,150,'Got a Jamie?')+P(290,'You probably thought of someone by slide two.<br><br>Our sickness absence guide covers what to ask, what to write down and when you can take it further.',60)+f'<div class="abs" style="left:64px;bottom:76px;font-size:54px;font-weight:700;color:{G}">It’s free, link in bio</div>'+L%'o'
os.makedirs('feb',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(viewport={'width':1080,'height':1350})
    for k,v in S.items():
        open('s.html','w').write('<!DOCTYPE html><meta charset=utf8><style>'+css+'</style>'+v)
        pg.goto('file:///home/claude/mock/s.html');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(150);pg.screenshot(path=f'feb/{k}.png')
for n in('who-won','mondays'):
    ks=[k for k in S if k.startswith(n)]
    sh=Image.new('RGB',(4*560-20,2*695-20),'#888')
    for i,k in enumerate(ks): sh.paste(Image.open(f'feb/{k}.png').convert('RGB').resize((540,675)),((i%4)*560,i//4*695))
    sh.save(f'feb/{n}.png')
