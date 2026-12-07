from playwright.sync_api import sync_playwright
import pathlib

base = pathlib.Path('projects/pixel-japan-quest').resolve()
pages = ['index.html', 'about.html', 'affiliate-disclosure.html', 'privacy.html',
         'guides/ic-cards-and-trains.html', 'guides/best-time-to-visit-shrines.html',
         'guides/cash-and-convenience-stores.html']

with sync_playwright() as p:
    b = p.chromium.launch()
    for w, h, name in [(390, 844, 'mobile'), (1280, 900, 'desktop')]:
        ctx = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=1)
        pg = ctx.new_page()
        errs = []
        pg.on('console', lambda m: errs.append(m.text) if m.type == 'error' else None)
        for f in pages:
            pg.goto(f'file://{base}/{f}')
            pg.wait_for_timeout(800)
            sw, iw = pg.evaluate("() => [document.documentElement.scrollWidth, window.innerWidth]")
            print(f, 'scrollWidth/innerWidth =', sw, iw, 'height', pg.evaluate("document.body.scrollHeight"))
        if name == 'mobile':
            pg.goto(f'file://{base}/index.html')
            pg.wait_for_timeout(1200)
            pg.screenshot(path=str(base / 'screenshots/local-mobile-full.png'), full_page=True)
        else:
            pg.goto(f'file://{base}/index.html')
            pg.wait_for_timeout(1200)
            pg.screenshot(path=str(base / 'screenshots/local-desktop-full.png'), full_page=True)
            pg.goto(f'file://{base}/guides/best-time-to-visit-shrines.html')
            pg.wait_for_timeout(800)
            pg.screenshot(path=str(base / 'screenshots/local-guide.png'))
        print(name, 'console errors:', errs[:5])
        ctx.close()
    b.close()
