import json, os, base64, urllib.request, re
B='https://www.instrumentationblog.in/wp-json'
AUTH='Basic '+base64.b64encode(f"{os.environ['U']}:{os.environ['P']}".encode()).decode()
def call(path):
    rq=urllib.request.Request(B+path,headers={'Authorization':AUTH,'User-Agent':'ib-ads/1.0'})
    with urllib.request.urlopen(rq,timeout=120) as r: return json.loads(r.read())
for s in call('/wp/v2/sidebars?context=edit'):
    print('SIDEBAR',s['id'],s['name'],s.get('widgets'))
for w in call('/wp/v2/widgets?context=edit&per_page=100'):
    raw=(w.get('instance') or {}).get('raw') or {}
    c=json.dumps(raw)[:260]
    print('W',w['id'],w['id_base'],w['sidebar'],c)
