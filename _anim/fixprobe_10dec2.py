# Probe raw HTML around phrases that need factual fixes (10 Dec 2026 run 2)
import json, os, re, base64, urllib.request, urllib.parse
B = 'https://www.instrumentationblog.in/wp-json'
AUTH = 'Basic ' + base64.b64encode(f"{os.environ['U']}:{os.environ['P']}".encode()).decode()
def call(p):
    req = urllib.request.Request(B + p, headers={'Authorization': AUTH, 'User-Agent': 'ib-anim/1.0'})
    with urllib.request.urlopen(req, timeout=120) as r: return json.loads(r.read())
T = {'transformer-vector-group-explained': [r'330 degrees lead', r'30 degrees lag'],
 'plc-analog-scaling-raw-count': [r'0\.49995', r'99\.99', r'1104', r'1229', r'29325', r'34714', r'552', r'614'],
 'hydrogen-permeation-gold-plated-diaphragm': [r'above a 0\.5'],
 'hart-loop-voltage-budget-calculator': [r'>234<', r'1488', r'2363', r'Max loop length'],
 'how-bypass-level-indicators-work': [r'touch the liquid', r'No moving parts'],
 '480v-three-phase-data-center-power-distribution': [r'57\.7']}
for slug, pats in T.items():
    pid = call('/wp/v2/posts?slug=' + slug + '&_fields=id')[0]['id']
    raw = call(f'/wp/v2/posts/{pid}?context=edit&_fields=content')['content']['raw']
    try: w = call(f'/ib/v1/widgets/{pid}').get('widgets', [])
    except Exception as e: w = []; print('NOWIDGETS', slug, e)
    print('POST', slug, pid, 'rawlen', len(raw), 'widgets', len(w))
    for p in pats:
        for m in re.finditer(p, raw): print('RAW', slug, repr(raw[max(0, m.start()-200):m.end()+200]))
        for x in w:
            c = str(x.get('content', ''))
            for m in re.finditer(p, c): print('WID', slug, x.get('path'), x.get('type'), repr(c[max(0, m.start()-200):m.end()+200]))
