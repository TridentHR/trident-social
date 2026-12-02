import base64, os, sys
from playwright.sync_api import sync_playwright

R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
D = R + "/tools/.fonts/gf/ofl"
OUT = R + "/2026-12-02-newsdesk-25"
IMG = base64.b64encode(open(OUT + "/lead.jpg", "rb").read()).decode()
DATE_L, DATE_S, NO = "Wednesday 2 December 2026", "2 Dec 2026", 25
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
"""
S2 = ("Settlements", "NDA ban comes in January", "Clauses that stop staff speaking about harassment or discrimination will be void from January 2027, eight months early.")
S3 = ("Equality", "Action plans now compulsory", "Draft rules laid. Employers with 250 or more staff need a pay gap and menopause plan. First snapshot 5 April 2027.")
LEAD = ("The Court of Appeal ruled on 27 November that a mental health charity directly discriminated against a Christian candidate when it withdrew a job offer over social media posts he made years earlier. "
        "The charity was worried about how vulnerable service users might react. That was no defence. "
        "Direct discrimination cannot be justified, and a good motive does not change the outcome.")
front = f"""<div class="pg">
<div class="np"><div class="name">Trident HR Newsdesk</div></div>
<div class="dl up"><span>{DATE_L}</span><span>UK employment news</span><span>Edition No. {NO}</span></div>
<h1>Customer worries are no defence</h1>
<div class="deck">Withdrawing a job offer over a candidate's lawful religious views was discrimination, the Court of Appeal rules.</div>
<div class="grid"><div class="lead2"><img src="data:image/jpeg;base64,{IMG}"><div class="cap">The candidate had already been offered the role, subject to references.</div><div class="lc"><p>{LEAD}</p></div><div class="scot"><b>Tipping</b>Consult staff: new duty due January</div></div><div class="vr"></div>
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

p2 = story(2, "Recruitment", "Customer worries are no defence",
 "A candidate's lawfully expressed religious views cannot be the reason you withdraw a job offer.",
 "<p>On 27 November the Court of Appeal ruled, by two to one, in <i>Ngole v Touchstone Leeds</i>. A mental health charity offered a Christian candidate a support role, then found press coverage of his old social media posts about same-sex marriage.</p><p>It withdrew the offer, saying his views did not fit its values, and later confirmed the decision.</p><h4>The ruling</h4><p>That was direct discrimination because of religious belief.</p>",
 "Direct discrimination has no justification defence.", "The rule",
 "<h4>Belief, not conduct</h4><p>The posts were years old, made before he applied, and not objectionable in manner. The court found no way to separate them from the belief itself.</p><h4>Final word</h4><p>The case was not sent back, and the charity was refused permission to go to the Supreme Court.</p>",
 ["Decide what online checks are for before you run them.", "Record the real job-related reason for every decision.", "Set conduct standards, not belief tests.", "Get a senior second view before withdrawing an offer."],
 "<h4>No qualifying period</h4><p>Discrimination claims need no length of service, and there is no statutory cap on compensation.</p>")

p3 = story(3, "Settlements", "NDA ban comes in January",
 "Confidentiality clauses that gag staff about harassment or discrimination will be void, eight months earlier than planned.",
 "<p>On 25 November the government brought the ban forward from September 2027 to January 2027. No exact day has been set.</p><p>Once in force, a clause is void if it stops a worker speaking about harassment or discrimination, how you responded, or the allegation itself.</p><h4>Any agreement</h4><p>Settlement agreements, contracts, handbooks and standalone NDAs are all caught. Non-disparagement clauses can be too.</p>",
 "A void clause gives you no protection at all.", "The risk",
 "<h4>Not retrospective</h4><p>Agreements already signed are not affected. Anything signed after the start date must comply.</p><h4>Still allowed</h4><p>You can still protect genuine business secrets.</p><h4>Still to come</h4><p>Rules on excepted agreements, where a clause can stay valid, are not yet published.</p>",
 ["Gather every template with a confidentiality clause.", "Flag wording that covers complaints or how they were handled.", "Time December and January exits carefully.", "Tell managers who handle grievances."],
 "<h4>Who is covered</h4><p>Employees and workers. The government plans to say more on freelancers next year.</p>")

p4 = story(4, "Equality", "Action plans now compulsory",
 "Draft rules require larger employers to publish a gender pay gap and menopause action plan.",
 "<p>The draft Equality Act 2010 (Equality Action Plans) Regulations 2027 were laid before Parliament on 26 November.</p><p>Plans have been voluntary since April 2026. These rules make them compulsory for larger employers.</p><h4>Key dates</h4><p>For private and voluntary employers, the first snapshot date is 5 April 2027. The first plan is due by 4 April 2028.</p><h4>Who is in scope</h4><p>Employers with 250 or more staff. If you are close, treat yourself as in scope.</p>",
 "At least one step on the pay gap. At least one on menopause.", "The minimum",
 "<h4>Sign-off</h4><p>A director must approve the plan in writing. It goes on your website for three years and on the government portal.</p><h4>Enforcement</h4><p>The EHRC can act on a failure to comply.</p><h4>Every year</h4><p>Plans run on a three-year cycle with an annual progress review.</p>",
 ["Check your headcount for 5 April 2027.", "Look at where your pay gap comes from.", "Review your menopause support.", "Pick steps you can deliver and evidence."],
 "<h4>Smaller firms</h4><p>Out of scope? Large customers may still ask about your pay and menopause support in tenders.</p>")

p5 = story(5, "Hospitality", "Tipping policy: consult staff",
 "The revised Code adds a duty to consult staff and review your tipping policy every three years.",
 "<p>The government has laid the revised tipping Code before Parliament. The new duties are expected from 1 January 2027, subject to approval and commencement regulations.</p><h4>Three new duties</h4><p>Review your written policy at least every three years. Consult staff before you set or change it. Share an anonymised summary of what they said.</p><h4>Fairness</h4><p>Tips should go to staff directly involved in the service. Do not rebrand a service charge to get round the rules.</p>",
 "A simple majority vote should not be the default way to consult.", "The Code",
 "<h4>Who it affects</h4><p>Any business where workers receive tips or service charges, including agency staff.</p><h4>Existing policies</h4><p>You do not need to rewrite on 1 January. Review within three years of when your policy was written or last reviewed.</p>",
 ["Find every site's written tipping policy and its date.", "Check tips are paid in full by the end of the next month.", "Decide who you will consult at each site.", "Set up an anonymised summary template."],
 "<h4>Tribunal risk</h4><p>A tribunal can order you to revise past allocations or pay compensation.</p>")

DIARY = [("1 Jan", "2027 · expected", "Hospitality", "Tipping duties start", "Subject to Parliament. Consult staff when you set or review your policy."),
 ("Jan", "2027 · expected", "Settlements", "NDA ban starts", "Exact day to be confirmed. New agreements must comply."),
 ("5 Apr", "2027", "Equality", "Action plan snapshot", "Headcount on this date decides if you are in scope."),
 ("4 Apr", "2028", "Equality", "First plan due", "Private and voluntary sector employers publish their first plan.")]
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
