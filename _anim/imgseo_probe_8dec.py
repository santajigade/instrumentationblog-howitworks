# Probe how article figures are served for image SEO (8 Dec 2026)
import json, os, re, base64, urllib.request
SITE = 'https://www.instrumentationblog.in'
AUTH = 'Basic ' + base64.b64encode(f"{os.environ['U']}:{os.environ['P']}".encode()).decode()
def get(url, auth=True, raw=False):
    h = {'User-Agent': 'ib-anim/1.0'}
    if auth: h['Authorization'] = AUTH
    req = urllib.request.Request(url, headers=h)
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            b = r.read().decode('utf-8', 'replace'); return (r.status, r.geturl(), b) if raw else b
    except urllib.error.HTTPError as e:
        print('HTTPERR', e.code, url); return (e.code, url, '') if raw else ''
slug = 'what-is-cascade-control'
print('== robots'); print(get(SITE + '/robots.txt', False)[:800])
idx = get(SITE + '/sitemap_index.xml', False); print('== sitemap index'); print(re.findall(r'<loc>([^<]+)</loc>', idx)[:30])
for sm in re.findall(r'<loc>([^<]+post-sitemap[^<]*)</loc>', idx)[:6]:
    x = get(sm, False)
    if slug in x:
        i = x.find(slug); seg = x[x.rfind('<url>', 0, i):x.find('</url>', i)]
        print('== sitemap entry in', sm); print(seg[:1500]); break
else: print('== slug not found in first post sitemaps')
for sm in re.findall(r'<loc>([^<]+)</loc>', idx):
    if 'attachment' in sm or 'image' in sm: print('== attachment/image sitemap', sm)
html = get(SITE + '/' + slug + '/', False)
print('== rendered ib-img tags')
for m in re.findall(r'<figure class="ib-img"[\s\S]{0,900}?</figure>', html)[:2]: print(m)
print('== schema types', re.findall(r'"@type":"([A-Za-z]+)"', html)[:40])
print('== og:image', re.findall(r'<meta property="og:image"[^>]*>', html)[:3])
pid = json.loads(get(SITE + '/wp-json/wp/v2/posts?slug=' + slug + '&_fields=id'))[0]['id']
src = re.findall(r'<figure class="ib-img"[\s\S]*?src="([^"]+)"', html)
if src:
    fn = src[0].rsplit('/', 1)[1].rsplit('.', 1)[0]
    med = json.loads(get(SITE + '/wp-json/wp/v2/media?context=edit&search=' + fn + '&_fields=id,post,slug,link,alt_text,title,caption,description,media_details'))
    for m in med[:1]:
        md = m.get('media_details', {}); m['media_details'] = {'w': md.get('width'), 'h': md.get('height'), 'sizes': list((md.get('sizes') or {}).keys()), 'filesize': md.get('filesize')}
        print('== media item', json.dumps(m)[:1500])
        st, final, body = get(m['link'], False, True); print('== attachment page', st, final, 'noindex' in body)
print('== post id', pid)
st, final, body = get(src[0], False, True) if src else (0, '', '')
print('== image url status', st)
