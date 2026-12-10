# title: set the post title from _patch/wp/<slug>.title.txt
# fetch: save raw content of posts listed in _patch/wp/slugs.txt to _patch/wp/<slug>.raw.html
# apply: for each slug with _patch/wp/<slug>.add.html and <slug>.anchor.txt, insert the addition right before
#        the first occurrence of the anchor text in the raw content and update the post.
import json, os, sys, base64, urllib.request, urllib.error
B = 'https://www.instrumentationblog.in/wp-json/wp/v2'
AUTH = 'Basic ' + base64.b64encode(f"{os.environ['U']}:{os.environ['P']}".encode()).decode()
def call(path, data=None):
    h = {'Authorization': AUTH, 'User-Agent': 'ib-patch/1.0', 'Content-Type': 'application/json'}
    rq = urllib.request.Request(B + path, data=json.dumps(data).encode() if data is not None else None,
                                method='POST' if data is not None else 'GET', headers=h)
    try:
        with urllib.request.urlopen(rq, timeout=120) as r: return json.loads(r.read())
    except urllib.error.HTTPError as e:
        b = e.read()[:400]
        print('HTTPERR', e.code, path, 'server=', e.headers.get('server'), 'cf-mitigated=', e.headers.get('cf-mitigated'), b)
        raise
mode = sys.argv[1]
for slug in open('_patch/wp/slugs.txt').read().split():
    posts = call(f'/posts?slug={slug}&context=edit&status=publish,draft,pending,future')
    if not posts: print('NOTFOUND', slug); continue
    p = posts[0]; raw = p['content']['raw']
    if mode == 'imgswap':
        import re, glob
        for fp in sorted(glob.glob(f'_patch/wp/img/{slug}/*.webp')):
            fn = os.path.basename(fp)
            m = re.search(r'https://[^"\s]+/' + re.escape(fn[:-5]) + r'(?:-\d+)?\.webp', raw)
            if not m: print('IMG_NOT_IN_POST', slug, fn); continue
            old = m.group(0)
            rq = urllib.request.Request(B + '/media', data=open(fp, 'rb').read(), method='POST', headers={'Authorization': AUTH, 'User-Agent': 'ib-patch/1.0', 'Content-Type': 'image/webp', 'Content-Disposition': f'attachment; filename="{fn}"'})
            with urllib.request.urlopen(rq, timeout=120) as rr: med = json.loads(rr.read())
            new = med['source_url']
            call(f"/posts/{p['id']}", {'content': raw.replace(old, new)}); raw = raw.replace(old, new)
            rq = urllib.request.Request('https://www.instrumentationblog.in/wp-json/ib/v1/patch', data=json.dumps({'id': p['id'], 'ops': [{'find': old, 'mode': 'replace', 'html': new}]}).encode(), method='POST', headers={'Authorization': AUTH, 'User-Agent': 'ib-patch/1.0', 'Content-Type': 'application/json'})
            with urllib.request.urlopen(rq, timeout=120) as rr: print('IMGSWAP', slug, old, '->', new, rr.read()[:120])
        continue
    if mode in ('replace', 'elpatch'):
        mode_el = mode == 'elpatch'
        of, nf = f'_patch/wp/{slug}.old.html', f'_patch/wp/{slug}.new.html'
        if not os.path.exists(nf): continue
        import re, sys as _s
        _s.path.insert(0, '_ads'); from slots import rewrite as rewrite_ads
        def fill(h):
            def url(fn):
                m = re.search(r'https://[^"\s]+/' + re.escape(fn[:-5]) + r'(?:-\d+)?\.webp', raw); assert m, (slug, fn); return m.group(0)
            h = h.replace('{{IMG}}', url(slug + '.webp'))
            for fn in set(re.findall(r'\{\{IMG:([a-z0-9-]+\.webp)\}\}', h)): h = h.replace('{{IMG:' + fn + '}}', url(fn))
            return rewrite_ads(h)
        old, new = fill(open(of).read()), fill(open(nf).read())
        if mode_el:
            rq = urllib.request.Request('https://www.instrumentationblog.in/wp-json/ib/v1/patch', data=json.dumps({'id': p['id'], 'ops': [{'find': old, 'mode': 'replace', 'html': new}]}).encode(), method='POST',
                headers={'Authorization': AUTH, 'User-Agent': 'ib-patch/1.0', 'Content-Type': 'application/json'})
            with urllib.request.urlopen(rq, timeout=120) as rr: print('ELPATCH', slug, p['id'], rr.read()[:200]); continue
        if new in raw: print('ALREADY', slug); continue
        if old not in raw: print('OLD_NOT_FOUND', slug, len(raw), len(old)); continue
        r = call(f"/posts/{p['id']}", {'content': raw.replace(old, new)})
        print('REPLACED', slug, p['id'], len(old), '->', len(new)); continue
    if mode == 'title':
        tf = f'_patch/wp/{slug}.title.txt'
        if not os.path.exists(tf): continue
        t = open(tf).read().strip()
        if p['title']['raw'] == t: print('SAME', slug); continue
        r = call(f"/posts/{p['id']}", {'title': t}); print('TITLE', slug, p['id'], r['title']['raw']); continue
    if mode == 'fetch':
        open(f'_patch/wp/{slug}.raw.html', 'w').write(raw); print('FETCHED', slug, p['id'], len(raw))
    else:
        add_f, anc_f = f'_patch/wp/{slug}.add.html', f'_patch/wp/{slug}.anchor.txt'
        if not os.path.exists(add_f): continue
        add, anchor = open(add_f).read().strip(), open(anc_f).read().strip()
        if add[:80] in raw: print('ALREADY', slug); continue
        i = raw.find(anchor)
        if i < 0: print('ANCHOR_MISSING', slug); continue
        new = raw[:i] + add + '\n\n' + raw[i:]
        r = call(f"/posts/{p['id']}", {'content': new})
        print('UPDATED', slug, p['id'], len(raw), '->', len(r['content']['raw']) if 'raw' in r['content'] else 'ok')
