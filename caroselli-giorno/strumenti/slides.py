import json, html
from playwright.sync_api import sync_playwright

TEAL = "#08647B"; DARK = "#063F4E"; CREAM = "#F6F1E7"; GOLD = "#F2B544"; INK = "#14232B"

CSS = f"""
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;font-family:'DM Sans','Poppins',sans-serif;color:{INK};overflow:hidden}}
.s{{width:1080px;height:1350px;position:relative;padding:110px 90px 230px;display:flex;flex-direction:column;justify-content:center}}
.cover{{background:{TEAL};color:#fff;justify-content:flex-end;padding-bottom:300px}}
.cover .logo{{position:absolute;top:100px;left:90px}}
.cream{{background:{CREAM}}}
.dark{{background:{DARK};color:#fff}}
.tag{{display:inline-block;font:700 30px Poppins;letter-spacing:2px;text-transform:uppercase;padding:14px 26px;border-radius:40px;background:{GOLD};color:{INK};align-self:flex-start}}
h1{{font:800 112px/1.05 Poppins;margin-top:0;letter-spacing:-2px}}
h1 em{{font-style:normal;color:{GOLD}}}
h2{{font:800 66px/1.12 Poppins;letter-spacing:-1px;margin-top:40px}}
h2 em{{font-style:normal;color:{TEAL}}}
.dark h2 em{{color:{GOLD}}}
.sub{{font:500 40px/1.35 'DM Sans';margin-top:40px;opacity:.92}}
.big{{font:800 170px/1 Poppins;letter-spacing:-5px;color:{TEAL};margin-top:50px}}
.dark .big{{color:{GOLD}}}
p.p{{font:500 42px/1.4 'DM Sans';margin-top:34px}}
.p b{{font-weight:800}}
.rows{{margin-top:50px;display:flex;flex-direction:column;gap:22px}}
.row{{display:flex;align-items:center;gap:24px;font:600 38px 'DM Sans'}}
.row .n{{width:250px;flex-shrink:0}}
.row .bar{{height:58px;background:{TEAL};border-radius:10px;display:flex;align-items:center;justify-content:flex-end;padding-right:18px;color:#fff;font:800 34px Poppins}}
.row.hi .bar{{background:{GOLD};color:{INK}}}
.box{{margin-top:44px;background:#fff;border-radius:28px;padding:40px 46px;font:500 38px/1.4 'DM Sans';box-shadow:0 6px 0 rgba(8,100,123,.15)}}
.dark .box{{background:rgba(255,255,255,.08);box-shadow:none}}
.box b{{font-weight:800}}
.line{{display:flex;justify-content:space-between;font:600 42px 'DM Sans';padding:30px 0;border-bottom:3px solid rgba(8,100,123,.15)}}
.line span:last-child{{font:800 42px Poppins;color:{TEAL};white-space:nowrap;padding-left:20px}}
.line.tot{{border:none;font-weight:800}}
.line.tot span:last-child{{color:{INK};font-size:52px}}
.note{{font:500 26px/1.35 'DM Sans';opacity:.65;position:absolute;left:90px;right:90px;bottom:150px}}
.foot{{position:absolute;left:90px;right:90px;bottom:60px;display:flex;justify-content:space-between;align-items:center;font:700 28px Poppins}}
.foot .h{{opacity:.85}}
.swipe{{background:{GOLD};color:{INK};padding:12px 24px;border-radius:30px}}
.cover .logo{{font:800 34px Poppins;letter-spacing:1px;opacity:.9}}
.cta h2{{font-size:78px}}
.pill{{margin-top:50px;font:800 46px Poppins;background:{GOLD};color:{INK};padding:30px 40px;border-radius:24px;align-self:flex-start}}
"""

def foot(i, n, theme):
    sw = '<span class="swipe">Scorri →</span>' if i < n else '<span>cercocasaumbria.it</span>'
    return f'<div class="foot"><span class="h">@cercocasadovecome</span><span>{i}/{n}</span>{sw}</div>'

def render(post, outdir, page):
    n = len(post["slides"])
    for i, s in enumerate(post["slides"], 1):
        body = f'<div class="s {s.get("theme","cream")}{" cta" if s.get("cta") else ""}">{s["html"]}'
        if s.get("note"): body += f'<div class="note">{s["note"]}</div>'
        body += foot(i, n, s.get("theme")) + "</div>"
        page.set_content(f"<html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{body}</body></html>")
        page.wait_for_timeout(150)
        page.screenshot(path=f"{outdir}/{post['id']}_{i:02d}.png", clip={"x":0,"y":0,"width":1080,"height":1350})

if __name__ == "__main__":
    import sys, os
    import importlib; POSTS = importlib.import_module(sys.argv[1] if len(sys.argv)>1 else 'posts').__dict__.get('POSTS') or importlib.import_module(sys.argv[1]).P
    out = sys.argv[2] if len(sys.argv)>2 else "/home/claude/ig/out"; os.makedirs(out, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width":1080,"height":1350})
        for post in POSTS: render(post, out, pg)
        b.close()
    print("ok")
