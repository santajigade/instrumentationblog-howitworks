# 2 Dec: read only placement check for today's animations
import json, os, re, base64, urllib.request
B = 'https://www.instrumentationblog.in/wp-json'
AUTH = 'Basic ' + base64.b64encode(f"{os.environ['U']}:{os.environ['P']}".encode()).decode()
def call(p):
    req = urllib.request.Request(B + p, headers={'Authorization': AUTH, 'User-Agent': 'ib-anim/1.0'})
    with urllib.request.urlopen(req, timeout=120) as r: return json.loads(r.read())
out = []
for slug in ['basics-of-differential-pressure-transmitter','current-mirror-bjt-mosfet-circuit','dv-dt-filter-vfd-motor-protection','synchronous-motor-working-principle','toc-analyzer-working-principle-water-quality']:
    try:
        pid = call('/wp/v2/posts?slug=' + slug + '&_fields=id')[0]['id']; w = call(f'/ib/v1/widgets/{pid}')
        allc = ' '.join(str(x.get('content','')) for x in w.get('widgets', []))
        i = allc.find('ib-anim')
        prev = [re.sub('<[^>]+>','',h) for h in re.findall(r'<h[23][^>]*>([\s\S]*?)</h[23]>', allc[:i])]
        nxt = [re.sub('<[^>]+>','',h) for h in re.findall(r'<h[23][^>]*>([\s\S]*?)</h[23]>', allc[i:])]
        out.append(f"PLACE {slug} {'found' if i >= 0 else 'MISSING'} {allc.count('ib-anim')} | after: {prev[-1:]} | before: {nxt[:1]}")
    except Exception as e: out.append(f'ERR {slug} {e}')
print('\n'.join(out)); open('_anim/check2dec.txt', 'w').write('\n'.join(out) + '\n')
