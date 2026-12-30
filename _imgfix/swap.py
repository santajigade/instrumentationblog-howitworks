# Replace hotlinked images with our own uploads. Input: _imgfix/batch/<name>/manifest.json
# items: {id, slug, src, file, alt, title, cap, old_alt, old_title, old_cap}
import json, os, sys, base64, urllib.request, urllib.error, html as H
B = 'https://www.instrumentationblog.in/wp-json'
AUTH = 'Basic ' + base64.b64encode(f"{os.environ['U']}:{os.environ['P']}".encode()).decode()
UA = {'Authorization': AUTH, 'User-Agent': 'ib-patch/1.0'}
def req(path, data=None, ctype='application/json', extra=None, method=None):
    h = dict(UA); h['Content-Type'] = ctype; h.update(extra or {})
    body = data if isinstance(data, (bytes, type(None))) else json.dumps(data).encode()
    rq = urllib.request.Request(B + path, data=body, method=method or ('POST' if data is not None else 'GET'), headers=h)
    for a in range(6):
        try:
            with urllib.request.urlopen(rq, timeout=180) as r: return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code in (403, 429, 502, 503) and a < 5:
                import time; time.sleep(20 * (a + 1)); continue
            print('HTTPERR', e.code, path, e.read()[:300]); raise
bdir = sys.argv[1]
if os.path.exists(f'{bdir}/textfix.json'):
    for tf in json.load(open(f'{bdir}/textfix.json')):
        post = req(f"/wp/v2/posts/{tf['id']}?context=edit&_fields=id,content"); raw = post['content']['raw']
        n = raw.count(tf['find']); r2 = raw.replace(tf['find'], tf['replace'])
        if r2 != raw: req(f"/wp/v2/posts/{tf['id']}", {'content': r2})
        el = req('/ib/v1/patch', {'id': tf['id'], 'ops': [{'find': tf['find'], 'mode': 'replace', 'html': tf['replace']}] * tf.get('times', n or 1)}).get('report', [])
        print('TEXTFIX', tf['id'], 'raw', n, 'el', sum(1 for x in el if x.get('applied')))
        try: print('PURGE', req('/ib/v1/purge', {'ids': [tf['id']]}))
        except Exception as e: print('PURGE_FAIL', e)
if os.path.exists(f'{bdir}/credfix.json'):
    import re as _re
    for cf in json.load(open(f'{bdir}/credfix.json')):
        ws = req(f"/ib/v1/widgets/{cf['id']}").get('widgets', [])
        found = None
        for w in ws:
            for m in _re.finditer(r'<(div|span|p|small)\b[^>]*class="[^"]*credit[^"]*"[^>]*>(?:(?!</?\1\b).)*?</\1>', w['content'] or '', _re.S):
                txt = _re.sub(r'\s+', ' ', _re.sub('<[^>]+>', '', m.group(0)))
                if cf['key'] in txt: found = m.group(0); break
            if found: break
        if not found: print('CREDFIX_NOTFOUND', cf['id'], cf['key']); continue
        tag = _re.match(r'(<(\w+)\b[^>]*>)', found)
        rep = tag.group(1) + H.escape(cf['cap'], quote=False) + f'</{tag.group(2)}>'
        el = req('/ib/v1/patch', {'id': cf['id'], 'ops': [{'find': found, 'mode': 'replace', 'html': rep}]}).get('report', [])
        print('CREDFIX', cf['id'], cf['key'][:40], 'applied', [x.get('applied') for x in el])
        try: req('/ib/v1/purge', {'ids': [cf['id']]})
        except Exception as e: print('PURGE_FAIL', e)
items = json.load(open(f'{bdir}/manifest.json')) if os.path.exists(f'{bdir}/manifest.json') else []
done = set(json.load(open(f'{bdir}/done.json'))) if os.path.exists(f'{bdir}/done.json') else set()
log = []; ids = set()
for it in items:
    key = f"{it['id']}|{it['src']}"
    if key in done: continue
    post = req(f"/wp/v2/posts/{it['id']}?context=edit&_fields=id,content")
    raw = post['content']['raw']
    fn = os.path.basename(it['file'])
    med = req('/wp/v2/media', open(f"{bdir}/{fn}", 'rb').read(), 'image/webp', {'Content-Disposition': f'attachment; filename="{fn}"'})
    req(f"/wp/v2/media/{med['id']}", {'alt_text': it['alt'], 'title': it['title'], 'caption': it['cap']})
    new = med['source_url']
    pairs = [(it['src'], new)]
    def attr(v): return H.escape(v, quote=True).replace('&#x27;', "'")
    if it.get('old_alt') is not None: pairs.append((f'alt="{it["old_alt_raw"]}"', f'alt="{attr(it["alt"])}"'))
    if it.get('old_title_raw'): pairs.append((f'title="{it["old_title_raw"]}"', f'title="{attr(it["title"])}"'))
    if it.get('old_cap'): pairs.append((it['old_cap'], H.escape(it['cap'], quote=False)))
    r2 = raw; applied_raw = []
    for o, n in pairs:
        applied_raw.append(o in r2); r2 = r2.replace(o, n, 1)
    if r2 != raw: req(f"/wp/v2/posts/{it['id']}", {'content': r2})
    ops = [{'find': o, 'mode': 'replace', 'html': n} for o, n in pairs]
    try: el = req('/ib/v1/patch', {'id': it['id'], 'ops': ops}).get('report', [])
    except Exception as e: el = str(e)
    rec = {'slug': it['slug'], 'id': it['id'], 'new': new, 'raw': applied_raw, 'el': el}
    print('SWAP', json.dumps(rec)); log.append(rec); ids.add(it['id'])
    done.add(key); json.dump(sorted(done), open(f'{bdir}/done.json', 'w'))
json.dump(log, open(f'{bdir}/log.json', 'w'), indent=1)
try: print('PURGE', req('/ib/v1/purge', {'ids': sorted(ids)}))
except Exception as e: print('PURGE_FAIL', e)
