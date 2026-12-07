from playwright.sync_api import sync_playwright
import pathlib

base = pathlib.Path('projects/pixel-japan-quest').resolve()

with sync_playwright() as p:
    b = p.chromium.launch()
    for w, h, tag in [(360, 800, 'w360'), (390, 844, 'w390'), (1280, 900, 'w1280')]:
        ctx = b.new_context(viewport={'width': w, 'height': h})
        pg = ctx.new_page()
        pg.goto(f'file://{base}/index.html')
        pg.wait_for_timeout(1200)
        pg.screenshot(path=str(base / f'screenshots/vp-{tag}.png'))
        print(tag, pg.evaluate("() => [document.documentElement.scrollWidth, window.innerWidth]"))
        ctx.close()
    b.close()
