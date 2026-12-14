"""Render an Employer Guide social set to PNGs and a LinkedIn PDF (v2, Dec 2026 site look).

Usage: python3 render_guide.py guide.json outdir [chrome_path]
guide.json fields: title, category, applies, read_minutes, last_reviewed_at, quick_answer,
glance [{label, value}] (4 rows), steps [{title}] (4-6), mistakes [str] (4-6), back_line,
pack_title, pack_desc.
Look matches tridenthr.co.uk/guides pages: Inter, navy #0B1026, gold #D8B13C, cream panel #F4F3EF.
Font: Inter, installed on the system (or loaded from Google Fonts when online).
Outputs: 1-cover.png ... 6-read-the-full-guide.png, facebook.png, linkedin.pdf
"""
import html, json, os, re, sys
from datetime import date
from playwright.sync_api import sync_playwright
from PIL import Image

NAMES = ["1-cover", "2-quick-answer", "3-at-a-glance", "4-steps", "5-mistakes", "6-read-the-full-guide"]
NAVY, NAVY2, GOLD, CREAM, LINE, MUTED_D, MUTED_L, BODY_L = (
    "#0B1026", "#161C3A", "#D8B13C", "#F4F3EF", "#E4E2DC", "#C9CEDE", "#4A5068", "#3B4160")
ARROW = (f'<svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="{NAVY}" stroke-width="2.4" '
         'stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>')
CROSS = (f'<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="{GOLD}" stroke-width="3" '
         'stroke-linecap="round"><path d="M6 6l12 12M18 6L6 18"/></svg>')
e = html.escape


def fmt_date(s):
    d = date.fromisoformat(s[:10])
    return f"{d.day} {d.strftime('%B %Y')}"


def frame(inner, dark, page):
    bg, fg, muted = (NAVY, "#FFFFFF", MUTED_D) if dark else ("#FFFFFF", NAVY, MUTED_L)
    pill = NAVY2 if dark else NAVY
    rule = "rgba(255,255,255,0.16)" if dark else LINE
    num = f"<span>{page} / 6</span>" if page else ""
    return f"""<div style="width:1080px;height:1350px;box-sizing:border-box;padding:72px;display:flex;flex-direction:column;background:{bg};color:{fg};font-family:Inter,system-ui,sans-serif">
<div style="display:flex;justify-content:space-between;align-items:center">
<div style="background:{pill};border-radius:18px;padding:18px 28px;font-size:32px;font-weight:700;letter-spacing:-0.5px;color:#fff">Trident <span style="color:{GOLD}">HR</span></div>
<div style="font-size:22px;font-weight:600;letter-spacing:4px;color:{muted}">EMPLOYER GUIDE</div></div>
<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:40px">{inner}</div>
<div style="display:flex;justify-content:space-between;align-items:center;border-top:1px solid {rule};padding-top:28px;font-size:24px;color:{muted}"><span>tridenthr.co.uk/guides</span>{num}</div></div>"""


def h2(t):
    return f'<h2 style="margin:0;font-size:72px;line-height:1.05;font-weight:600;letter-spacing:-2px">{e(t)}</h2>'


def gold_button(t, arrow=True):
    return (f'<div style="margin-top:24px"><span style="display:inline-flex;align-items:center;gap:14px;background:{GOLD};color:{NAVY};'
            f'font-size:30px;font-weight:600;border-radius:99px;padding:24px 40px">{e(t)}{ARROW if arrow else ""}</span></div>')


def cover(g, cta, page):
    size = 108 if len(g["title"]) <= 40 else 88
    return frame(f"""<div style="font-size:26px;color:{MUTED_D}">Employer guides <span style="padding:0 10px">/</span> <span style="color:#fff;font-weight:600">{e(g['category'])}</span></div>
<h1 style="margin:0;font-size:{size}px;line-height:1.04;font-weight:600;letter-spacing:-3px">{e(g['title'])}</h1>
<div style="display:flex;flex-wrap:wrap;align-items:center;gap:16px 32px;font-size:26px;color:{MUTED_D}">
<span style="background:{GOLD};color:{NAVY};font-weight:600;font-size:24px;border-radius:99px;padding:8px 20px">{e(g['category'])}</span>
<span>Reviewed <strong style="color:#fff;font-weight:600">{fmt_date(g['last_reviewed_at'])}</strong></span>
<span>{e(g['applies'])}</span><span>{g['read_minutes']} min read</span></div>{cta}""", True, page)


def quick(g):
    sents = re.split(r"(?<=[.!?])\s+", g["quick_answer"].strip())
    paras = []
    for i, s in enumerate(sents):
        if i == 0 and len(s) <= 60:
            paras.append(f'<p style="margin:0;font-size:56px;line-height:1.15;font-weight:600;letter-spacing:-1.4px">{e(s)}</p>')
        else:
            fs = 38 if len(g["quick_answer"]) <= 360 else 32
            paras.append(f'<p style="margin:0;font-size:{fs}px;line-height:1.42">{e(s)}</p>')
    return frame(f"""<div style="background:{NAVY};color:#fff;border-radius:32px;padding:64px;display:flex;flex-direction:column;gap:30px">
<div style="font-size:28px;color:{MUTED_D}">Quick answer</div>{''.join(paras)}</div>""", False, 2)


def glance(g):
    rows = g["glance"]
    out = []
    for i, r in enumerate(rows):
        bb = f"border-bottom:1px solid #E0DED6;" if i < len(rows) - 1 else ""
        out.append(f"""<div style="display:grid;grid-template-columns:300px minmax(0,1fr);gap:32px;padding:34px 0;{bb}">
<div style="font-size:34px;font-weight:600;line-height:1.25">{e(r['label'])}</div>
<div style="font-size:31px;line-height:1.38;color:{BODY_L}">{e(r['value'])}</div></div>""")
    return frame(h2("At a glance") + f'<div style="background:{CREAM};border-radius:32px;padding:16px 48px;display:flex;flex-direction:column">{"".join(out)}</div>', False, 3)


def steps(g):
    n = len(g["steps"])
    fs, pad = (42, 28) if n <= 5 else (36, 22)
    items = "".join(f"""<div style="display:flex;align-items:center;gap:32px;background:{CREAM};border-radius:24px;padding:{pad}px 36px">
<span style="flex:none;width:72px;height:72px;border-radius:99px;background:{NAVY};color:{GOLD};font-size:32px;font-weight:700;display:flex;align-items:center;justify-content:center">{i}</span>
<span style="font-size:{fs}px;font-weight:600;letter-spacing:-0.8px;line-height:1.2">{e(s['title'])}</span></div>""" for i, s in enumerate(g["steps"], 1))
    return frame(h2("Step by step") + f'<div style="display:flex;flex-direction:column;gap:20px">{items}</div>', False, 4)


def mistakes(g):
    n = len(g["mistakes"])
    fs, pad = (34, 26) if n <= 5 else (30, 20)
    items = "".join(f"""<div style="display:flex;align-items:center;gap:28px;border:2px solid {LINE};border-radius:24px;padding:{pad}px 32px">
<span style="flex:none;width:56px;height:56px;border-radius:99px;background:{NAVY};display:flex;align-items:center;justify-content:center">{CROSS}</span>
<span style="font-size:{fs}px;font-weight:500;line-height:1.3">{e(m)}</span></div>""" for m in g["mistakes"])
    return frame(h2("Where employers go wrong") + f'<div style="display:flex;flex-direction:column;gap:18px">{items}</div>', False, 5)


def back(g):
    return frame(f"""<h2 style="margin:0;font-size:104px;line-height:1.04;font-weight:600;letter-spacing:-3px">Read the full guide</h2>
<p style="margin:0;font-size:36px;line-height:1.4;color:{MUTED_D}">{e(g['back_line'])}</p>
<div style="display:flex;flex-direction:column;gap:20px">
<div style="font-size:26px;font-weight:600;letter-spacing:3px;color:{GOLD}">PLUS, FREE TO DOWNLOAD</div>
<div style="display:flex;align-items:center;gap:32px;background:{NAVY2};border:2px solid rgba(255,255,255,0.14);border-radius:28px;padding:36px 40px">
<span style="flex:none;width:96px;height:96px;border-radius:18px;background:{GOLD};color:{NAVY};font-size:28px;font-weight:700;display:flex;align-items:center;justify-content:center">PDF</span>
<div style="display:flex;flex-direction:column;gap:10px"><div style="font-size:36px;font-weight:600;letter-spacing:-0.6px">{e(g['pack_title'])}</div>
<div style="font-size:27px;line-height:1.4;color:{MUTED_D}">{e(g['pack_desc'])}</div></div></div></div>
{gold_button('tridenthr.co.uk/guides')}""", True, 6)


def main(src, out, chrome=None):
    g = json.load(open(src))
    os.makedirs(out, exist_ok=True)
    pages = [cover(g, gold_button("Swipe for the quick answer"), 1), quick(g), glance(g), steps(g), mistakes(g), back(g),
             cover(g, gold_button("Free to read · Link below", arrow=False), None)]
    names = NAMES + ["facebook"]
    pngs = []
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=chrome) if chrome else pw.chromium.launch()
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        for body, name in zip(pages, names):
            pg.set_content(f"<!doctype html><html><head><meta charset='utf-8'></head><body style='margin:0'>{body}</body></html>")
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(200)
            over = pg.evaluate("document.documentElement.scrollHeight > 1350")
            if over:
                print(f"WARNING: {name} overflows 1350px", file=sys.stderr)
            p = os.path.join(out, f"{name}.png")
            pg.screenshot(path=p)
            pngs.append(p)
        b.close()
    slides = [Image.open(p).convert("RGB") for p in pngs[:6]]
    slides[0].save(os.path.join(out, "linkedin.pdf"), save_all=True, append_images=slides[1:], resolution=72)
    print("\n".join(pngs + [os.path.join(out, "linkedin.pdf")]))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else None)
