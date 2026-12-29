# Run in this folder after build_holiday_weekend.py. Prints overflow per slide (must be all False).
import pathlib
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b=pw.chromium.launch(); p=b.new_page(viewport=dict(width=1200,height=1500))
    p.goto(pathlib.Path("deck.html").resolve().as_uri(),wait_until="networkidle"); p.evaluate("document.fonts.ready"); p.wait_for_timeout(600)
    for i,s in enumerate(p.query_selector_all(".slide"),1): s.screenshot(path=f"slide-{i}.png")
    print("overflow",p.eval_on_selector_all(".slide","x=>x.map(s=>s.scrollHeight>s.clientHeight||s.scrollWidth>s.clientWidth+12)"),"wrapped",p.eval_on_selector_all("td","x=>x.filter(t=>t.scrollWidth>t.clientWidth+1).length"),p.evaluate("document.fonts.check('40px Playfair Display')")); b.close()
