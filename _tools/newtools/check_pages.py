"""Browser check for new tool pages. Usage (from _tools/newtools):
   python3 check_pages.py daily/<slug>.py ...
Loads each built page from site/ in headless Chromium (external requests blocked), fails on any
JavaScript error, runs the module's T['test'] expression (must return true), and saves desktop and
390 px wide screenshots to /tmp/toolcheck/ for a visual look."""
import sys, os, importlib.util
from playwright.sync_api import sync_playwright
os.makedirs('/tmp/toolcheck',exist_ok=True); bad=0
def load(p):
    sp=importlib.util.spec_from_file_location('m',p); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m.T
with sync_playwright() as pw:
    exe='/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
    b=pw.chromium.launch(executable_path=exe) if exe else pw.chromium.launch()
    for mp in sys.argv[1:]:
        T=load(mp); f=os.path.abspath(f'../../site/tools/{T["sec"]}/{T["slug"]}/index.html')
        for wdt in (1280,390):
            pg=b.new_page(viewport={'width':wdt,'height':900}); errs=[]
            pg.on('pageerror',lambda e: errs.append(str(e)))
            pg.route('**/*',lambda r: r.continue_() if r.request.url.startswith('file:') else r.abort())
            pg.goto('file://'+f); pg.wait_for_timeout(600)
            ok=pg.evaluate(T['test']) if T.get('test') else True
            ow=pg.evaluate('document.documentElement.scrollWidth>window.innerWidth+2')
            pg.locator('#tl-app').screenshot(path=f'/tmp/toolcheck/{T["slug"]}-{wdt}.png')
            st='OK' if (ok and not errs and not ow) else 'FAIL'
            if st=='FAIL': bad+=1
            print(st,T['slug'],wdt,'test=',ok,'jserrors=',errs[:3],'horizontal_overflow=',ow)
            pg.close()
    b.close()
sys.exit(1 if bad else 0)
