# Probe how article figures are served for image SEO via the REST API (8 Dec 2026)
import json, os, re, base64, urllib.request
B = 'https://www.instrumentationblog.in/wp-json'
AUTH = 'Basic ' + base64.b64encode(f"{os.environ['U']}:{os.environ['P']}".encode()).decode()
def call(p):
    req = urllib.request.Request(B + p, headers={'Authorization': AUTH, 'User-Agent': 'ib-anim/1.0'})
    with urllib.request.urlopen(req, timeout=120) as r: return json.loads(r.read())
for slug in ['what-is-cascade-control', 'schmitt-trigger-hysteresis']:
    p = call('/wp/v2/posts?slug=' + slug + '&_fields=id,content,featured_media')[0]
    c = p['content']['rendered']
    figs = re.findall(r'<figure class="ib-img"[\s\S]*?</figure>', c)
    print('POST', slug, p['id'], 'figs in rendered content', len(figs), 'featured', p['featured_media'])
    for f in figs[:1]: print('FIG', f[:900])
    imgs = re.findall(r'<img [^>]*>', c); print('IMG count', len(imgs), 'with srcset', sum('srcset' in i for i in imgs), 'wp-image class', sum('wp-image-' in i for i in imgs))
    src = re.findall(r'<figure class="ib-img"[\s\S]*?src="([^"]+)"', c)
    w = call(f'/ib/v1/widgets/{p["id"]}').get('widgets', [])
    wsrc = re.findall(r'class="ib-img"[\s\S]*?src="([^"]+)"', json.dumps(w).replace('\\"', '"'))
    print('widget figs', len(wsrc))
    for u in (src or wsrc)[:3]:
        fn = u.rsplit('/', 1)[1].rsplit('.', 1)[0]
        for m in call('/wp/v2/media?context=edit&search=' + fn + '&_fields=id,post,slug,link,alt_text,title,caption,description,mime_type,media_details')[:1]:
            md = m.pop('media_details', {}) or {}
            m['w'], m['h'], m['sizes'], m['filesize'] = md.get('width'), md.get('height'), list((md.get('sizes') or {}).keys()), md.get('filesize')
            m['title'] = m['title'].get('raw'); m['caption'] = m['caption'].get('raw'); m['description'] = m['description'].get('raw')
            print('MEDIA', json.dumps(m))
try: print('RM sitemap settings', json.dumps(call('/rankmath/v1/getSettings'))[:400])
except Exception as e: print('RM settings err', e)
