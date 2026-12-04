# Probe raw HTML around phrases that need factual fixes (24 Nov 2026)
import json, os, re, base64, urllib.request, urllib.parse
B = 'https://www.instrumentationblog.in/wp-json'
AUTH = 'Basic ' + base64.b64encode(f"{os.environ['U']}:{os.environ['P']}".encode()).decode()
def call(p):
    req = urllib.request.Request(B + p, headers={'Authorization': AUTH, 'User-Agent': 'ib-anim/1.0'})
    with urllib.request.urlopen(req, timeout=120) as r: return json.loads(r.read())
T = {'servo-level-gauge-working-principle': [r'0\.04', r'Error too (low|high)'],
     'cable-sizing-motor-feeders': [r'derating at 45'],
     'cold-junction-compensation-in-thermocouple': [r'72\.4', r'48\.9', r'Lookup\(3'],
     'motor-insulation-classes': [r'5°(?!C)', r'5&deg;(?!C)'],
     'induction-motor-slip-explained': [r'Negative One']}
for slug, pats in T.items():
    pid = call('/wp/v2/posts?slug=' + slug + '&_fields=id')[0]['id']
    raw = call(f'/wp/v2/posts/{pid}?context=edit&_fields=content')['content']['raw']
    try: w = call(f'/ib/v1/widgets/{pid}').get('widgets', [])
    except Exception as e: w = []; print('NOWIDGETS', slug, e)
    print('POST', slug, pid, 'rawlen', len(raw), 'widgets', len(w))
    for p in pats:
        for m in re.finditer(p, raw): print('RAW', slug, repr(raw[max(0, m.start()-300):m.end()+300]))
        for x in w:
            c = str(x.get('content', ''))
            for m in re.finditer(p, c): print('WID', slug, x.get('path'), x.get('type'), repr(c[max(0, m.start()-300):m.end()+300]))
