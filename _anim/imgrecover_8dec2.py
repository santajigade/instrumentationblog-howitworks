# One-off recovery (8 Dec 2026 run 2): the capillary tubing apply got HTTP 503 after the
# flowchart was inserted, so the diagram and infographic never reached the page.
# Insert only the figures that are missing, reusing their already uploaded media when found.
import subprocess, sys
subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', '--target', '/tmp/pylib', 'cairosvg', 'pillow'], check=True)
sys.path.insert(0, '/tmp/pylib')
import json, os, re, io, base64, urllib.request, urllib.parse, datetime, html
import cairosvg
sys.path.insert(0, '_img'); import seo
from PIL import Image
B = 'https://www.instrumentationblog.in/wp-json'
AUTH = 'Basic ' + base64.b64encode(f"{os.environ['U']}:{os.environ['P']}".encode()).decode()
def call(path, data=None, h=None):
    hd = {'Authorization': AUTH, 'User-Agent': 'ib-img/1.0'}; hd.update(h or {})
    req = urllib.request.Request(B + path, data=data, method='POST' if data is not None else 'GET', headers=hd)
    with urllib.request.urlopen(req, timeout=120) as r: return json.loads(r.read())
def txt(s): return re.sub(r'\s+', ' ', html.unescape(re.sub('<[^>]+>', '', s))).strip()
slug = 'capillary-tubing-in-pressure-measurements'
a = json.load(open(f'_img/changes/{slug}.json')); p = json.load(open(f'_img/pages/{slug}.json')); pid = p['id']
w = call(f'/ib/v1/widgets/{pid}')['widgets']; dump = json.dumps(w)
page_url = 'https://www.instrumentationblog.in/' + slug + '/'
newsec = []
for fg in a['figs']:
    if fg['name'] + '.webp' in dump or fg['name'] + '-' in dump:
        print('PRESENT', fg['name']); continue
    png = cairosvg.svg2png(bytestring=fg['svg'].strip().encode(), output_width=1600)
    im = Image.open(io.BytesIO(png)).convert('RGB')
    found = [m for m in call('/wp/v2/media?per_page=20&search=' + urllib.parse.quote(fg['name']))
             if m.get('slug', '').startswith(fg['name']) or fg['name'] in m.get('source_url', '')]
    if found:
        m = found[0]; print('REUSE media', m['id'], m['source_url'])
    else:
        buf = io.BytesIO(); im.save(buf, 'WEBP', quality=86, method=6, xmp=seo.xmp(fg['alt'], fg['caption'], datetime.date.today().year))
        m = call('/wp/v2/media', buf.getvalue(), {'Content-Type': 'image/webp', 'Content-Disposition': f'attachment; filename="{fg["name"]}.webp"'})
        print('UPLOAD media', m['id'])
    call(f"/wp/v2/media/{m['id']}", json.dumps(seo.media_fields(fg['alt'], fg['caption'], p['title'], pid)).encode(), {'Content-Type': 'application/json'})
    hh = round(im.height * 1200 / im.width)
    fig = (seo.ld(m, fg['alt'], fg['caption'], page_url) + seo.FIG_OPEN + seo.img_open(m) + f' alt="{fg["alt"]}" title="{fg["alt"]}" width="1200" height="{hh}" loading="lazy" decoding="async" '
           f'style="width:100%; max-width:820px; height:auto; border:1px solid #e5e7eb; border-radius:12px; box-shadow:0 4px 20px rgba(0,0,0,0.08);">'
           f'<figcaption style="font-size:14px; color:#6b7280; font-style:italic; margin-top:8px;">{fg["caption"]}</figcaption></figure>')
    placed = False
    for x in w:
        c = str(x['content'])
        if x['type'] == 'heading' and txt(c) == fg['after_h2']:
            newsec.append({'index': int(x['path'].split('.')[0]) + 1, 'html': fig, 'name': fg['name']}); placed = True; break
    print('PLACE', fg['name'], placed)
for ns in sorted(newsec, key=lambda z: -z['index']):
    r = call('/ib/v1/patch', json.dumps({'id': pid, 'new_section': {'index': ns['index'], 'html': ns['html']}}).encode(), {'Content-Type': 'application/json'})
    print('INSERTED', ns['name'], ns['index'], str(r)[:200])
w2 = json.dumps(call(f'/ib/v1/widgets/{pid}')['widgets'])
print('VERIFY', {fg['name']: (fg['name'] in w2) for fg in a['figs']})
