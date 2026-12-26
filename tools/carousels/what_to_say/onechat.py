import os
from playwright.sync_api import sync_playwright
from PIL import Image
f=open('chats.py').read(); exec(f[:f.index("S['1']=")])
S={}
cs='<div style="display:flex;flex-direction:column;gap:%dpx">%s</div>'
def b(t,who,s=60):
    me=who=='you'
    fill,c=(N,'#fff') if me else ('#fff',N)
    al='flex-end' if me else 'flex-start'
    pth='M56 0H0C6 30 30 52 56 58C44 40 44 20 56 0Z' if me else 'M0 0H56C50 30 26 52 0 58C12 40 12 20 0 0Z'
    return f'<div style="align-self:{al};max-width:860px;position:relative;margin-bottom:58px"><div style="background:{fill};color:{c};border-radius:44px;padding:42px 50px;font-size:{s}px;line-height:1.24;font-weight:{600 if me else 400}">{t}</div><svg style="position:absolute;bottom:-54px;{"right" if me else "left"}:56px" width="56" height="58"><path d="{pth}" fill="{fill}"/></svg></div>'
def x(t): return f'<div style="background:#fff;color:{GR};border-radius:44px;padding:42px 50px;font-size:58px;line-height:1.24;align-self:flex-start;text-decoration:line-through;text-decoration-thickness:4px">{t}</div>'
def n(t): return f'<div style="font-size:54px;line-height:1.3">{t}</div>'
def sl(k,h,items,hs=140,gap=36):
    S[k]=pg(f'<div class="abs" style="left:64px;top:72px;width:952px"><div class="big" style="position:static;font-size:{hs}px;margin-bottom:48px">{h}</div>'+cs%(gap,''.join(items))+'</div>')
def cover(k,t,s,sub):
    S[k]=pg(f'<div class="abs" style="left:64px;top:80px;width:952px"><div style="background:{N};border-radius:44px;padding:44px 52px 56px;color:#fff"><div class="big" style="position:static;font-size:{s}px">{t}</div></div><svg style="display:block;margin-left:56px;margin-top:-2px" width="56" height="58"><path d="M0 0H56C50 30 26 52 0 58C12 40 12 20 0 0Z" fill="{N}"/></svg></div>'+T(64,880,118,sub))
def end(k,h,t,cta,l):
    for s,w in(('','bio'),('-post','the post')):
        S[k+s]=f'<body style="background:{N};color:#fff">'+T(64,80,150,h,G)+P(440,t,58)+P(1010,cta,56,b=700,w=900)+f'<div class="abs" style="left:64px;bottom:76px;font-size:46px;color:{G}">{l} {w}</div>'+L%'o'
B='<br><br>'
cover('smell-1','How to tell someone they smell.',186,'Without dying of shame. Either of you.')
sl('smell-2','Before you say anything',[n('Do it in private, near the end of the day, so they can go straight home.'),n('Do it yourself. Don’t send whoever complained.'),n('Don’t put it in an email. It’ll read ten times worse than you meant it.')],gap=44)
sl('smell-3','Get straight to it',[b('“This is a bit awkward, but I’d want someone to tell me. I’ve noticed a smell of sweat the last few days, and I wanted to tell you quietly.”','you',58),n('<b>Then stop talking.</b> The silence is horrible. Leave it anyway.')])
sl('smell-4','If they’re mortified',hs=128,items=[b('“Oh God. Has someone complained?”','them'),b('“I’d rather keep this between you and me. You’re not in trouble.”','you'),n('Don’t say everyone’s talking about it, even if they are.')],gap=26)
sl('smell-5','If there’s a reason',items=[b('“It’s a medical thing.”','them'),b('“Thanks for telling me. Is there anything we can do to help?”','you'),n('It could be a health condition, medication, or their washing machine’s broken. Don’t guess, and don’t pass it on.')],gap=26)
sl('smell-6','What not to do',[x('Leave a can of Lynx on their desk.'),x('Email the whole team about “hygiene”.'),x('Open a window and sigh.')],gap=40)
end('smell-7','Then leave it there','Thank them, and be normal with them tomorrow.'+B+'If nothing’s changed in a couple of weeks, have another quiet word.','Got a chat you’re putting off? We’ll help you find the words.','Free consultation, link in')
cover('preg-1','“I’m&nbsp;pregnant.”<div style="margin-top:26px">What do you say next?</div>',154,'And what stays in your head?')
sl('preg-2','Say this first',[b('“I’m pregnant.”','them',64),b('“Congratulations! How are you feeling?”','you',68),n('<b>That’s it.</b> You’re already thinking about the rota. She doesn’t need to know that.')])
sl('preg-3','Then ask this',[b('“Who knows, and are you happy for me to tell anyone?”','you',66),n('It’s her news. She might not have told her mum yet, so keep it out of the team group chat.')],gap=50)
sl('preg-4','Keep these in your head',[x('“Was it planned?”'),x('“Are you coming back?”'),x('“That’s terrible timing.”')],gap=40)
sl('preg-5','If she’s worried',[b('“Is this going to be a problem?”','them'),b('“Not at all. We’ll plan it together, and there’s no rush today.”','you'),n('She’s probably been dreading telling you. She’ll remember how you took it.')],gap=26)
sl('preg-6','What to do next',[n('<b>Do a risk assessment for her.</b> Once she’s told you in writing, it’s the law. Think lifting, chemicals, long shifts and nights.'),n('<b>Give her paid time off</b> for antenatal appointments.'),n('<b>Book a proper chat</b> for a week or two’s time to talk about dates and cover.')],gap=48)
end('preg-7','Get the first five minutes right','You’ve got months to sort the cover, the pay and the paperwork.'+B+'You only get one go at how you react.','Our maternity guide takes you through the rest.','It’s free, link in')
os.makedirs('one',exist_ok=True)
with sync_playwright() as p:
    br=p.chromium.launch(executable_path='/usr/bin/google-chrome');q=br.new_page(viewport={'width':1080,'height':1350})
    for k,v in S.items():
        open('s.html','w').write('<!DOCTYPE html><meta charset=utf8><style>'+css+'</style>'+v)
        q.goto('file:///home/claude/mock/s.html');q.evaluate('document.fonts.ready');q.wait_for_timeout(150);q.screenshot(path=f'one/{k}.png')
for k,nm in(('smell','How to tell someone they smell'),('preg','Im pregnant, what to say next')):
    sh=Image.new('RGB',(2220,1370),'#888')
    for i in range(7): sh.paste(Image.open(f'one/{k}-{i+1}.png').convert('RGB').resize((540,675)),((i%4)*560,i//4*695))
    sh.save(f'send/{nm}.png')
