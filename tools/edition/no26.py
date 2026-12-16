import base64, os, sys
from playwright.sync_api import sync_playwright

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = R + "/tools/.fonts/gf/ofl"
OUT = R + "/2026-12-16-newsdesk-26"
DATE_L, DATE_S, NO = "Wednesday 16 December 2026", "16 Dec 2026", 26
TOTAL = 6
V = {}
CHROME = os.environ.get("CHROME", "/usr/bin/google-chrome")

def ff(name, path, style="normal", w="100 900"):
    b = base64.b64encode(open(D + path, "rb").read()).decode()
    return f"@font-face{{font-family:'{name}';font-style:{style};font-weight:{w};src:url(data:font/ttf;base64,{b})}}"
FONTS = "".join([ff("Inter", "/inter/Inter[opsz,wght].ttf"), ff("Fraktur", "/unifrakturmaguntia/UnifrakturMaguntia-Book.ttf"),
    ff("Caslon", "/librecaslontext/LibreCaslonText[wght].ttf"), ff("Caslon", "/librecaslontext/LibreCaslonText-Italic[wght].ttf", "italic")])

# ---------- front page (as No. 23, no poppy) ----------
FCSS = """*{margin:0;padding:0;box-sizing:border-box;font-feature-settings:'dlig' 0,'hlig' 0,'hist' 0}body{margin:0;font-variant-numeric:lining-nums}.pg{width:1080px;height:1350px;overflow:hidden;display:flex;flex-direction:column}.up{text-transform:uppercase}
.pg{background:#FFFFFF;padding:52px 60px 44px;color:#111}
.np{display:flex;align-items:center;gap:24px;padding-bottom:14px}
.name{flex:1;text-align:center;font-family:Fraktur;font-size:84px;color:#0B1235;line-height:1;white-space:nowrap}
.dl{display:flex;justify-content:space-between;border-top:3px solid #111;border-bottom:1px solid #111;padding:9px 0;font-family:Inter;font-size:15px;font-weight:600;letter-spacing:.14em}
h1{font-family:Caslon;font-weight:700;font-size:88px;line-height:.98;letter-spacing:-.02em;margin-top:30px;color:#0B1235}
.deck{font-variant-ligatures:none;font-family:Caslon;font-style:italic;font-size:34px;line-height:1.3;margin-top:18px;color:#333}
.grid{display:flex;gap:30px;margin-top:28px;border-top:1px solid #111;padding-top:24px;flex:1}
.vr{width:1px;background:#111}
.lead2{flex:2;display:flex;flex-direction:column}
.lead2 img{width:100%;height:290px;object-fit:cover;object-position:50% 50%;display:block}
.cap{font-variant-ligatures:none;font-feature-settings:'liga' 0,'dlig' 0;font-family:Caslon;font-style:italic;font-size:17px;color:#555;margin-top:8px;padding-bottom:14px;border-bottom:1px solid #111}
.lc{column-count:2;column-gap:26px;column-fill:balance;margin-top:16px}
.scot{margin-top:auto;display:flex;align-items:center;gap:16px;border-top:3px solid #0B1235;padding:12px 0 0;font-family:Caslon;font-weight:700;font-size:23px;color:#111}
.scot b{font-family:Inter;font-size:14px;font-weight:800;letter-spacing:.2em;text-transform:uppercase;color:#fff;background:#0B1235;padding:6px 10px}
.lc p{font-family:Caslon;font-size:21px;line-height:1.45;color:#222}
.lc p:first-child::first-letter{font-family:Caslon;font-weight:700;font-size:66px;float:left;line-height:.8;margin:5px 9px 0 0;color:#0B1235}
.side{flex:1;display:flex;flex-direction:column}
.st+.st{border-top:1px solid #111;margin-top:20px;padding-top:20px}
.st .k{font-family:Inter;font-size:13px;font-weight:800;letter-spacing:.2em;color:#0B1235}
.st h3{font-family:Caslon;font-weight:700;font-size:36px;line-height:1.08;margin-top:8px}
.st p{font-family:Caslon;font-size:22px;line-height:1.45;margin-top:10px;color:#333}
.ft{display:flex;justify-content:space-between;border-top:3px solid #111;padding-top:12px;margin-top:22px;font-family:Inter;font-size:15px;font-weight:700;letter-spacing:.16em}
.cal{height:290px;background:#0B1235;color:#fff;padding:22px 26px;display:flex;flex-direction:column}
.cal .t{font-family:Inter;font-size:14px;font-weight:800;letter-spacing:.22em;color:#D4AF37;text-transform:uppercase}
.cal .row{display:flex;gap:14px;margin-top:16px;flex:1}
.cal .d{flex:1;border:1px solid rgba(255,255,255,.35);display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:8px}
.cal .d b{font-family:Caslon;font-weight:700;font-size:58px;line-height:1}
.cal .d i{font-family:Inter;font-style:normal;font-size:13px;font-weight:800;letter-spacing:.16em;text-transform:uppercase;margin-top:6px;color:#D4AF37}
.cal .d span{font-family:Caslon;font-style:italic;font-size:17px;line-height:1.25;margin-top:8px;color:#E8EAF3}
"""
S2 = ("Holiday", "Closing over Christmas?", "Staff can be told to use holiday, with notice of twice the leave. For 29 to 31 December, send it by Tuesday 22 December.")
S3 = ("Records", "Tidy up before 2027", "Keep what the law requires, hold anything linked to a dispute, and securely delete the rest.")
LEAD = ("This is the first party season under the stronger harassment rules. Since 30 October employers must take all reasonable steps to prevent sexual harassment, "
        "and can be liable when clients, guests or other third parties harass staff. "
        "A well-planned party is fine. Be ready to show what you did before the night, not just how you dealt with a complaint.")
CAL = [("25", "Dec · Fri", "Christmas Day"), ("28", "Dec · Mon", "Boxing Day substitute"), ("1", "Jan · Fri", "New Year's Day"), ("4", "Jan · Mon", "Scotland, for 2 January")]
front = f"""<div class="pg">
<div class="np"><div class="name">Trident HR Newsdesk</div></div>
<div class="dl up"><span>{DATE_L}</span><span>Festive special</span><span>Edition No. {NO}</span></div>
<h1>The party is still a workplace</h1>
<div class="deck">The first Christmas under the duty to take all reasonable steps to prevent sexual harassment.</div>
<div class="grid"><div class="lead2"><div class="cal"><div class="t">Bank holidays this festive season</div><div class="row">{''.join(f'<div class="d"><b>{d}</b><i>{m}</i><span>{t}</span></div>' for d,m,t in CAL)}</div></div><div class="cap">Boxing Day falls on a Saturday this year, so the substitute day is Monday 28 December.</div><div class="lc"><p>{LEAD}</p></div><div class="scot"><b>Acas</b>Conciliation up to 26 weeks from 1 January</div></div><div class="vr"></div>
<div class="side">{''.join(f'<div class="st"><div class="k up">{s[0]}</div><h3>{s[1]}</h3><p>{s[2]}</p></div>' for s in (S2, S3))}</div></div>
<div class="ft up"><span>tridenthr.co.uk</span><span>Full stories: link in bio</span></div></div>"""

# ---------- inside pages (as No. 23) ----------
CSS = """*{margin:0;padding:0;box-sizing:border-box;font-variant-numeric:lining-nums;font-variant-ligatures:none;font-feature-settings:'dlig' 0,'hlig' 0,'hist' 0}
.pg{width:1080px;height:1350px;background:#FFFFFF;padding:44px 60px 44px;color:#111;display:flex;flex-direction:column}
.up{text-transform:uppercase}
.run{display:flex;justify-content:space-between;align-items:center;padding-bottom:12px;border-bottom:3px solid #111}
.run .n{font-family:Caslon;font-weight:700;font-size:34px;color:#0B1235;width:160px}
.run .m{font-family:Fraktur;font-size:38px;color:#0B1235;white-space:nowrap}
.run .d{font-family:Inter;font-size:14px;font-weight:700;letter-spacing:.14em;width:160px;text-align:right}
.rule2{height:1px;background:#111;margin-top:4px}
.sec{display:inline-block;margin-top:30px;font-family:Inter;font-size:15px;font-weight:800;letter-spacing:.22em;color:#FFFFFF;background:#0B1235;padding:7px 14px}
h1{font-family:Caslon;font-weight:700;font-size:80px;line-height:1;letter-spacing:-.02em;color:#0B1235;margin-top:20px}
.deck{font-family:Caslon;font-style:italic;font-size:31px;line-height:1.32;color:#333;margin-top:16px;padding-bottom:22px;border-bottom:1px solid #111}
.body{display:flex;gap:28px;margin-top:24px;flex:1}
.col{flex:1;font-family:Caslon;font-size:22px;line-height:1.5;color:#222}
.col p+p{margin-top:14px}
.col h4{font-family:Inter;font-size:14px;font-weight:800;letter-spacing:.16em;color:#0B1235;text-transform:uppercase;margin:18px 0 6px}
.dc::first-letter{font-family:Caslon;font-weight:700;font-size:72px;float:left;line-height:.8;margin:6px 10px 0 0;color:#0B1235}
.vr{width:1px;background:#111}
.pull{border-top:3px solid #0B1235;border-bottom:1px solid #0B1235;padding:18px 0 20px;margin:4px 0 18px}
.pull q{display:block;font-family:Caslon;font-style:italic;font-size:34px;line-height:1.22;color:#0B1235;quotes:"\\201C" "\\201D"}
.pull q::before{content:open-quote;font-size:70px;line-height:0;vertical-align:-.38em;margin-right:4px;color:#0B1235}
.pull span{display:block;font-family:Inter;font-size:13px;font-weight:800;letter-spacing:.16em;color:#666;margin-top:12px}
.box{border:2px solid #0B1235;padding:16px 18px}
.box .h{font-family:Inter;font-size:14px;font-weight:800;letter-spacing:.18em;color:#0B1235}
.box ol{list-style:none;counter-reset:x;margin-top:6px}
.box li{counter-increment:x;display:flex;gap:12px;font-family:Caslon;font-size:21px;line-height:1.35;padding:10px 0;border-bottom:1px solid #ccc}
.box li:last-child{border-bottom:0}
.box li::before{content:counter(x);font-weight:700;color:#0B1235}
.ft{display:flex;justify-content:space-between;border-top:3px solid #111;padding-top:12px;margin-top:20px;font-family:Inter;font-size:15px;font-weight:700;letter-spacing:.16em}
.dr{display:flex;gap:34px;padding:26px 0;border-bottom:1px solid #111;align-items:flex-start}
.dr .dt{width:250px;flex-shrink:0}
.dr .dt b{display:block;white-space:nowrap;font-family:Caslon;font-weight:700;font-size:72px;line-height:.95;color:#0B1235}
.dr .dt span{display:block;text-transform:uppercase;font-family:Inter;font-size:14px;font-weight:800;letter-spacing:.16em;color:#666;margin-top:8px}
.dr .tx .k{font-family:Inter;font-size:13px;font-weight:800;letter-spacing:.18em;color:#666}
.dr .tx h3{font-family:Caslon;font-weight:700;font-size:40px;line-height:1.1;color:#111;margin-top:6px}
.dr .tx p{font-family:Caslon;font-size:25px;line-height:1.45;color:#333;margin-top:8px}
"""
def head(n):
    return f'<div class="run"><span class="n">{n}</span><span class="m">Trident HR Newsdesk</span><span class="d up">{DATE_S}</span></div><div class="rule2"></div>'
def foot(n, last=False):
    return f'<div class="ft up"><span>tridenthr.co.uk</span><span>{"Full stories: link in bio" if last else f"Page {n} of {TOTAL}"}</span></div>'
def story(n, sec, h, deck, c1, pull, src, c2, acts, c3=""):
    return f'''<div class="pg">{head(n)}
<div><span class="sec up">{sec}</span></div>
<h1>{h}</h1><div class="deck">{deck}</div>
<div class="body"><div class="col dc">{c1}</div><div class="vr"></div>
<div class="col"><div class="pull"><q>{pull}</q><span class="up">{src}</span></div>{c2}</div><div class="vr"></div>
<div class="col"><div class="box"><div class="h up">Do this now</div><ol>{"".join(f"<li>{a}</li>" for a in acts)}</ol></div>{c3}</div></div>
{foot(n)}</div>'''

p2 = story(2, "Harassment", "The party is still a workplace",
 "Employers must now take all reasonable steps to prevent sexual harassment, including by clients and guests.",
 "<p>Since 30 October the duty to prevent sexual harassment has been stronger: <i>all</i> reasonable steps, up from reasonable steps. Employers can also be liable when a customer, client or guest harasses an employee.</p><h4>It counts as work</h4><p>A work-organised party, and often the after-party, can be treated as happening in the course of employment.</p><p>Some firms are going alcohol-free or skipping the party. The law does not require it.</p>",
 "The question is what you did before the party.", "The test",
 "<h4>Higher awards</h4><p>Where sexual harassment is proven and the duty was breached, a tribunal can raise compensation by up to 25%.</p><h4>More time to claim</h4><p>Since 1 October most claims, harassment included, can be brought within six months.</p>",
 ["Send a short reminder of the standards expected.", "Name a host to keep an eye on the night.", "Plan for the bar, late finish and getting home.", "Brief the venue and any invited guests."],
 "<h4>Afterwards</h4><p>Take every complaint seriously, act promptly and keep notes. Your plan is your evidence.</p>")

p3 = story(3, "Holiday", "Closing over Christmas?",
 "You can make staff use holiday for a shutdown, if you give enough notice.",
 "<p>Unless the contract says otherwise, the Working Time Regulations let you require holiday on set days. Notice must be at least twice the length of the leave.</p><h4>This year</h4><p>Closing 29 to 31 December? Three days needs six days' notice. Send it in writing by Tuesday 22 December.</p><h4>Check the contract</h4><p>If it already names a Christmas shutdown or sets other notice rules, follow those.</p>",
 "Bank holidays are not an extra legal right.", "The rule",
 "<h4>Dates</h4><p>Christmas Day is Friday 25 December. The Boxing Day substitute is Monday 28 December. New Year's Day is Friday 1 January; in Scotland, 2 January moves to Monday 4 January.</p><h4>Part-time staff</h4><p>Give bank holiday entitlement pro rata.</p>",
 ["Check contracts for shutdown terms.", "Send shutdown notice in writing in time.", "Include regular overtime in holiday pay.", "Record every booking and payment."],
 "<h4>Record duty</h4><p>Since 6 April 2026 holiday records must be kept for six years. Failing to is a criminal offence.</p>")

p4 = story(4, "Records", "Tidy up before 2027",
 "Keeping everything forever is not the safe option. Keep what the law needs and delete the rest.",
 "<p>Under UK GDPR, personal data should be kept only as long as you need it. A quiet week before Christmas is a good time to clear old files.</p><h4>Minimum periods</h4><p>Payroll: 3 years from the end of the tax year. Right to work: during employment and 2 years after. Holiday: 6 years. Accidents: at least 3 years.</p>",
 "Right to work copies: keep them two years after someone leaves.", "Common mistake",
 "<h4>Disputes</h4><p>With conciliation of up to 26 weeks from January, a dispute can stay live for close to a year. Never delete anything linked to a grievance, disciplinary or claim.</p><h4>Personnel files</h4><p>Commonly kept six years after employment ends.</p>",
 ["List what you hold, including email and phones.", "Write a short retention schedule.", "Keep health information separate.", "Shred securely and diary next year's review."],
 "<h4>Free guide</h4><p>Our Employer Guide on keeping employee records has the full list and a checklist.</p>")

p5 = story(5, "Tribunals", "Conciliation can run 26 weeks",
 "From 1 January Acas early conciliation more than doubles, and claim deadlines pause while it runs.",
 "<p>Regulations laid on 10 December raise the maximum early conciliation period from 12 to 26 weeks for notifications made on or after 1 January 2027.</p><h4>Same day</h4><p>The qualifying period for unfair dismissal also drops from two years to six months on 1 January.</p><h4>A maximum</h4><p>Conciliation can end sooner if either side will not take part.</p>",
 "A quiet dispute may still be live months later.", "The risk",
 "<h4>Close to a year</h4><p>Most claims can already be brought within six months. Add 26 weeks and a claim could arrive long after the event.</p><h4>Records matter</h4><p>Managers move on and forget. Notes made at the time will carry the weight.</p>",
 ["Keep dispute records well beyond a year.", "Write dated notes of key decisions.", "Respond to Acas promptly.", "Log every notification and certificate date."],
 "<h4>Who it affects</h4><p>Every employer in England, Wales and Scotland.</p>")

DIARY = [("22 Dec", "Tuesday", "Holiday", "Shutdown notice deadline", "Last day to give written notice for a 29 to 31 December closure."),
 ("25 Dec", "Friday", "Bank holiday", "Christmas Day", "Boxing Day falls on a Saturday, so the substitute is Monday 28 December."),
 ("1 Jan", "2027", "Tribunals", "Conciliation to 26 weeks", "Unfair dismissal qualifying period drops to six months the same day."),
 ("4 Jan", "Monday", "Scotland", "2 January bank holiday", "Moved from Saturday 2 January. New Year's Day is Friday 1 January.")]
p6 = f'''<div class="pg">{head(6)}
<h1 style="margin-top:34px;padding-bottom:22px;border-bottom:3px solid #111">Dates for the diary</h1>
<div style="flex:1;display:flex;flex-direction:column;justify-content:space-evenly">{"".join(f'<div class="dr"><div class="dt"><b>{d}</b><span>{y}</span></div><div class="tx"><div class="k up">{k}</div><h3>{h}</h3><p>{t}</p></div></div>' for d,y,k,h,t in DIARY)}</div>
{foot(6, True)}</div>'''

only = [int(a) for a in sys.argv[1:]]
with sync_playwright() as p:
    br = p.chromium.launch(executable_path=CHROME); pg = br.new_page(viewport={"width": 1080, "height": 1350})
    pages = [(front, FCSS)] + [(h, CSS) for h in (p2, p3, p4, p5, p6)]
    for i, (h, css) in enumerate(pages, 1):
        if only and i not in only: continue
        pg.set_content(f"<html><head><style>{FONTS}{css}</style></head><body style='margin:0'>{h}</body></html>"); pg.wait_for_timeout(500)
        fn = f"{OUT}/page{i}{V.get(i, '')}.png"; pg.screenshot(path=fn); print(fn)
    br.close()
