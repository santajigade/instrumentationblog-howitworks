# Image SEO backfill for article figures already live (8 Dec 2026).
# Per figure: attach media to its post + description, and in the article add class wp-image-ID, srcset, sizes
# and an ImageObject JSON-LD block. Progress in _anim/img_seo_backfill_done.json. Batch size N.
import json, os, re, sys, base64, urllib.request, html
sys.path.insert(0, '_img'); import seo
N = 300
B = 'https://www.instrumentationblog.in/wp-json'
AUTH = 'Basic ' + base64.b64encode(f"{os.environ['U']}:{os.environ['P']}".encode()).decode()
def call(path, data=None):
    hd = {'Authorization': AUTH, 'User-Agent': 'ib-anim/1.0'}
    if data is not None: hd['Content-Type'] = 'application/json'
    req = urllib.request.Request(B + path, data=json.dumps(data).encode() if data is not None else None, method='POST' if data is not None else 'GET', headers=hd)
    with urllib.request.urlopen(req, timeout=120) as r: return json.loads(r.read())
DF = '_anim/img_seo_backfill_done.json'
done = json.load(open(DF)) if os.path.exists(DF) else {}
slugs = sorted(f[:-5] for f in os.listdir('_img/applied') if f.endswith('.json'))
todo = [s for s in slugs if s not in done][:N]
for slug in todo:
    try:
        pg = json.load(open(f'_img/pages/{slug}.json')); pid = pg['id']
        names = [f['name'] for f in json.load(open(f'_img/applied/{slug}.json'))['figs']]
        url = 'https://www.instrumentationblog.in/' + slug + '/'
        if pg['mode'] == 'elementor': body = json.dumps(call(f'/ib/v1/widgets/{pid}').get('widgets', [])).replace('\\"', '"').replace('\\/', '/')
        else: body = call(f'/wp/v2/posts/{pid}?context=edit&_fields=content')['content']['raw']
        if 'ImageObject' in body: done[slug] = 'already'; print(slug, 'already'); continue
        ops, notes, raw = [], [], body
        for nm in names:
            m = re.search(r'<img src="(https://[^"]*/' + re.escape(nm) + r'(?:-\d+)?\.webp)"', body)
            if not m: notes.append(nm + ':nosrc'); continue
            src = m.group(1); mslug = src.rsplit('/', 1)[1][:-5].lower()
            med = call('/wp/v2/media?slug=' + mslug + '&_fields=id,source_url,media_details,alt_text,caption')
            med = [x for x in med if x['source_url'] == src]
            if not med: notes.append(nm + ':nomedia'); continue
            md = med[0]; alt = md['alt_text']; cap = html.unescape(re.sub('<[^>]+>', '', md['caption']['rendered'])).strip()
            call(f"/wp/v2/media/{md['id']}", {'post': pid, 'description': seo.media_fields(alt, cap, pg['title'], pid)['description']})
            old = seo.FIG_OPEN + f'<img src="{src}"'
            new = seo.ld(md, alt, cap, url) + seo.FIG_OPEN + seo.img_open(md)
            if pg['mode'] == 'elementor': ops.append({'find': old, 'mode': 'replace', 'html': new})
            else:
                if raw.count(old) != 1: notes.append(nm + ':count'); continue
                raw = raw.replace(old, new)
            notes.append(nm + ':ok')
        if pg['mode'] == 'elementor' and ops:
            res = call('/ib/v1/patch', {'id': pid, 'ops': ops}); rep = res.get('report', [])
            if not all(r.get('applied', True) for r in rep): notes.append('patch:' + json.dumps(rep)[:200])
            chk = json.dumps(call(f'/ib/v1/widgets/{pid}').get('widgets', []))
        elif raw != body:
            call(f'/wp/v2/posts/{pid}', {'content': raw})
            chk = call(f'/wp/v2/posts/{pid}?context=edit&_fields=content')['content']['raw']
        else: chk = ''
        n_ok = chk.count('ImageObject'); done[slug] = f'{n_ok}/3 ' + ' '.join(n for n in notes if not n.endswith(':ok'))
        print(slug, pid, done[slug].strip())
    except Exception as e:
        done[slug] = 'fail ' + str(e)[:150]; print(slug, done[slug])
json.dump(done, open(DF, 'w'), indent=0)
print('TOTAL', len(done), 'of', len(slugs), 'full', sum(v.startswith('3/3') or v == 'already' for v in done.values()))
