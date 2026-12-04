# Print the H2 above each new animation (placement check, 4 Dec 2026)
import json, os, re, base64, urllib.request
B = 'https://www.instrumentationblog.in/wp-json'
AUTH = 'Basic ' + base64.b64encode(f"{os.environ['U']}:{os.environ['P']}".encode()).decode()
def call(p):
    req = urllib.request.Request(B + p, headers={'Authorization': AUTH, 'User-Agent': 'ib-anim/1.0'})
    with urllib.request.urlopen(req, timeout=120) as r: return json.loads(r.read())
for slug in ['motor-insulation-classes','induction-motor-slip-explained','photodiode-vs-phototransistor-key-differences','idmt-relay-characteristics-tms-psm','emergency-shutdown-system-esd']:
    pid = call('/wp/v2/posts?slug=' + slug + '&_fields=id')[0]['id']
    w = ' '.join(str(x.get('content', '')) for x in call(f'/ib/v1/widgets/{pid}').get('widgets', []))
    i = w.find('-animation')
    h = re.findall(r'<h2[^>]*>(.*?)</h2>', w[:i], re.S) if i >= 0 else []
    print('PLACE', slug, i, repr(h[-1] if h else None))
