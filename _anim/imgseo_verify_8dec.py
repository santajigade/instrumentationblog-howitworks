import json, os, re, base64, urllib.request
B = 'https://www.instrumentationblog.in/wp-json'
AUTH = 'Basic ' + base64.b64encode(f"{os.environ['U']}:{os.environ['P']}".encode()).decode()
def call(p):
    req = urllib.request.Request(B + p, headers={'Authorization': AUTH, 'User-Agent': 'ib-anim/1.0'})
    with urllib.request.urlopen(req, timeout=120) as r: return json.loads(r.read())
pid = 8945
w = call(f'/ib/v1/widgets/{pid}').get('widgets', [])
print('widgets', len(w), 'json ImageObject', json.dumps(w).count('ImageObject'))
raw = call(f'/wp/v2/posts/{pid}?context=edit&_fields=content')['content']
print('raw ImageObject', raw['raw'].count('ImageObject'), 'rendered ImageObject', raw['rendered'].count('ImageObject'))
for m in re.finditer(r'class="ib-img"', raw['rendered']): print('FIG', raw['rendered'][max(0,m.start()-120):m.start()+400].replace('\n',' '))
