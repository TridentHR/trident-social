import os
from playwright.sync_api import sync_playwright
from PIL import Image
f=open('feb.py').read(); exec(f[:f.index("S['who-won-1']")])
S={}
def NV(b,a=None): return f'<body style="background:{N};color:#fff">{b}{arrow(a) if a else ""}{L%"o"}'
def deck(k,cover,cs,what,boss,bh,them,th,pick,verdict,why,wh,fix,fh,cta,l=620,r=530,coverbg=0):
    S[k+'-1']=W(l,r,T(64,64,cs,cover,'#fff',952)+T(64,l+80,250,'Who won?')+P(l+365,'A real tribunal case.'+('<br>His actual words.' if k=='scaffold' else ''),58),N,'')
    S[k+'-2']=W(0,0,T(64,72,150,'What happened')+P(260,what,52,w=940))
    S[k+'-3']=W(1080,950,T(64,72,150,'The case for the boss','#fff')+P(400,boss,56,'#fff',900))
    S[k+'-4']=W(250,120,T(64,310,150,th)+P(640,them,56,w=900))
    S[k+'-5']=W(740,610,T(64,72,260,'The boss?','#fff')+T(64,800,260,pick)+P(1085,'Pick one before you swipe.',58,w=800),N)
    S[k+'-6']=verdict
    S[k+'-7']=(NV if wh[1] else (lambda b:W(0,0,b)))(T(64,72,138,wh[0],w=1010)+P(270,why,52,w=940))
    for s,t in(('','Free consultation, link in bio'),('-post','Free consultation, link in the post')):
        S[k+'-8'+s]=NV(T(64,72,150 if len(fh)!=20 else 134,fh,G)+P(395,fix,52)+P(1035,cta,54,b=700,w=850)+f'<div class="abs" style="left:64px;bottom:76px;font-size:46px;color:{G}">{t}</div>')
B='<br><br>'
deck('scaffold','He told a workmate to “get tae f***”. His boss sacked him.',122,
 'A firm with about ten staff. One of them is an electrician’s assistant, five years in.'+B+'A workmate messages him, needing a second pair of hands on a scaffold job.'+B+'He’ll build the scaffold. As for everything else:'+B+'<b style="font-size:60px">“Get tae f*** with the rest of it.”</b>'+B+'The job can’t go ahead. The next thing he knows, he’s in with the boss.',
 'It was all there in writing.'+B+'A customer’s job couldn’t go ahead.'+B+'He asked him to explain, and he wasn’t sorry.',0,
 'Five years, and not one warning.'+B+'He says it wasn’t part of his job.'+B+'He was out with no notice, and nobody told him he could appeal.','The case for the assistant','Or him?',
 NV(T(64,72,260,'The boss did.')+T(64,630,210,'£0',G)+P(890,'It wasn’t just the swearing. He’d decided he would choose which work he did, and the judge said that destroyed the trust.',54,w=900)),
 '<b>He asked before he decided.</b> He went into that meeting wanting an explanation and an apology, not a sacking.'+B+'<b>He had proof.</b> He put the messages in front of him and told him it could be a disciplinary matter.'+B+'<b>He got away with one.</b> Not offering an appeal can lose you the case. The judge let it go because the firm was so small.',('Why the boss won',1),
 'Offer the appeal. He didn’t, and other firms have lost over that.'+B+'Put it in the letter, even if you’re the only one who can hear it.'+B+'And leave a day between the meeting and the decision.','Don’t copy all of it','Got someone refusing to do the work? Talk to us first.')
deck('peas','She walked out over mushy peas, after 19 years.',150,
 'A restaurant. A cook who’s been there 19 years. Two orders on the go, and she’s got the mushy peas ready.'+B+'Some regulars come in. The boss wants them served first, but he doesn’t make that clear to her.'+B+'So he steps in, in front of the staff, and takes the peas out to the regulars himself.'+B+'<b>She walks out and doesn’t come back.</b>',
 'It’s his restaurant. He can choose who gets served first.'+B+'She walked out. Nobody sacked her.'+B+'She never raised a grievance. And it was mushy peas.',0,
 'He’d put the alcohol licence in his own name and never told her.'+B+'He’d told her a damaged tub of mayonnaise was binned. It was used.'+B+'Then came the peas.','The case for the cook','Or her?',
 W(0,0,T(64,72,300,'She did.')+T(64,460,210,'£34,312')+P(710,'She resigned, but the judge said he’d broken the trust between them. That’s constructive dismissal.',56,w=920)+P(985,'It would have been £5,174 more if she’d raised a grievance first.',50,w=860)),
 '<b>The peas were the last straw.</b> On their own, they wouldn’t have been enough.'+B+'<b>He kept her in the dark.</b> It was her kitchen, and he kept making decisions about it without asking her or explaining why.'+B+'<b>She had nothing in writing.</b> £1,232 of that was for not giving her written terms.',('Why the boss lost',0),
 'Tell her the regulars are going first, and why.'+B+'Speak to her before you change the licence, not after.'+B+'Be honest about the mayonnaise.','What he should have done','Someone good gone quiet on you? Talk to us before they walk.',l=600,r=510)
deck('thankyou','She thanked her boss when she resigned. Then she took him to a tribunal.',114,
 'A small plumbing firm. Two directors, three admin staff, one very busy office.'+B+'One of the admin staff feels frozen out by the other two. In May 2024 she tells the boss, and he has a word.'+B+'A year later she gets a new job. She leaves with flowers and a thank-you letter.'+B+'<b>Then she claims she was forced out.</b>',
 'She raised it with him twice, and he spoke to her both times.'+B+'After that, she never mentioned it again.'+B+'She thanked him when she left for her new job.',0,
 'She’d felt left out for nearly two years, and kept a diary.'+B+'She’d secretly recorded the other two talking.'+B+'The firm didn’t even have a grievance procedure.','The case for the office admin','Or her?',
 NV(T(64,72,260,'The boss did.')+T(64,630,210,'£0',G)+P(890,'The judge said what he did was reasonable, and that she left because she’d found another job.',54,w=900)),
 '<b>He did something about it.</b> When there was a row, he spoke to them both together and tried to calm it down.'+B+'<b>He didn’t know it was still going on.</b> He only saw the diary once she’d brought the case.'+B+'<b>She waited a year.</b> If you’re forced out, you don’t usually hang on for twelve months.'+B+'<b>The recording was too late.</b> She made it after she’d resigned.',('Why the boss won',1),
 'Write down what was said, and when.'+B+'Ask again two weeks later. “Is it any better?” is all it takes.'+B+'Get a grievance procedure. He won without one, but he still had to go to a tribunal.','What would have helped','Two of your staff not speaking? Talk to us before it gets worse.',l=670,r=580)
deck('waiter','“You have to go. We don’t need you anymore.” The boss says he never sacked him.',118,
 'A restaurant. A waiter, nearly three years in. Around seven, the boss shouts at him over the plates and cutlery. He answers back.'+B+'Around nine, the boss says:'+B+'<b style="font-size:66px">“You have to go. Finish your work. We don’t need you anymore.”</b>'+B+'He leaves. The boss says he walked out.',
 'There was a row, and the waiter left.'+B+'He expected him back for his next shift.'+B+'As far as he’s concerned, nobody was sacked.',0,
 'What else does “we don’t need you anymore” mean?'+B+'He’d had no warning and no meeting.'+B+'He wrote to ask why. Nobody wrote back.','The case for the waiter','Or him?',
 W(0,0,T(64,72,300,'He did.')+T(64,460,210,'£7,185')+P(710,'Less than half of that was for losing his job.',60,b=700)+P(890,'£2,718 was for holiday he’d never been paid for. Another £976 was because he’d never been given written terms.',54,w=880)),
 '<b>The words were clear.</b> Anyone hearing them would have thought he’d been sacked.'+B+'<b>He didn’t put it right.</b> He knew the waiter thought he’d lost his job, and he left it.'+B+'<b>He ignored what came next.</b> The letter, then Acas. Part of the award went up by 25% because he hadn’t followed a fair process.',('Why the boss lost',0),
 'Cool off before you say anything.'+B+'Said it and didn’t mean it? Phone them that night, say so, and put it in writing.'+B+'Then check everyone has a contract and is getting paid holiday. That cost him more than the sacking.','What he should have done','Said something you can’t take back? Talk to us today.',l=690,r=600)
os.makedirs('ww2',exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(viewport={'width':1080,'height':1350})
    for k,v in S.items():
        open('s.html','w').write('<!DOCTYPE html><meta charset=utf8><style>'+css+'</style>'+v)
        pg.goto('file:///home/claude/mock/s.html');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(150);pg.screenshot(path=f'ww2/{k}.png')
for n in('scaffold','peas','thankyou','waiter'):
    sh=Image.new('RGB',(4*560-20,2*695-20),'#888')
    for i in range(8): sh.paste(Image.open(f'ww2/{n}-{i+1}.png').convert('RGB').resize((540,675)),((i%4)*560,i//4*695))
    sh.save(f'ww2/{n}.png')
