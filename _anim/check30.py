# 30 Nov: probe exact HTML for fixes + check animation placement
import json, os, re, base64, urllib.request
B = 'https://www.instrumentationblog.in/wp-json'
AUTH = 'Basic ' + base64.b64encode(f"{os.environ['U']}:{os.environ['P']}".encode()).decode()
def call(p):
    req = urllib.request.Request(B + p, headers={'Authorization': AUTH, 'User-Agent': 'ib-anim/1.0'})
    with urllib.request.urlopen(req, timeout=120) as r: return json.loads(r.read())
T = {'diode-rectifier-circuits': [r'1\.4 = 206'],
     'motor-efficiency-classes-iec-60034': [r'0\.79 kW'],
     'transistor-common-emitter-amplifier': [r'lower value sets'],
     'plc-compare-instructions': [r'Fill complete'],
     'orifice-plate-thickness-performance': [r'1/50']}
for slug, pats in T.items():
    try:
        pid = call('/wp/v2/posts?slug=' + slug + '&_fields=id')[0]['id']
        raw = call(f'/wp/v2/posts/{pid}?context=edit&_fields=content')['content']['raw']
        try: w = call(f'/ib/v1/widgets/{pid}').get('widgets', [])
        except Exception as e: w = []; print('NOWIDGETS', slug, e)
        print('POST', slug, pid, 'widgets', len(w))
        for p in pats:
            for m in re.finditer(p, raw): print('RAW', slug, repr(raw[max(0, m.start()-250):m.end()+120]))
            for x in w:
                c = str(x.get('content', ''))
                for m in re.finditer(p, c): print('WID', slug, x.get('path'), repr(c[max(0, m.start()-250):m.end()+120]))
    except Exception as e: print('ERR', slug, e)
for slug in ['faradays-law-electromagnetic-induction','power-inverter-working-principle','silica-analyzer-power-plant-water','switch-debouncing-hardware-software','working-principle-membrane-level-switch']:
    pid = call('/wp/v2/posts?slug=' + slug + '&_fields=id')[0]['id']; w = call(f'/ib/v1/widgets/{pid}')
    allc = ' '.join(str(x.get('content','')) for x in w.get('widgets', []))
    i = allc.find('ib-anim')
    prev = [re.sub('<[^>]+>','',h) for h in re.findall(r'<h[23][^>]*>([\s\S]*?)</h[23]>', allc[:i])]
    nxt = [re.sub('<[^>]+>','',h) for h in re.findall(r'<h[23][^>]*>([\s\S]*?)</h[23]>', allc[i:])]
    print('PLACE', slug, 'found' if i >= 0 else 'MISSING', allc.count('ib-anim'), '| after:', prev[-1:], '| before:', nxt[:1])
