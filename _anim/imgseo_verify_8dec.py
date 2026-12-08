import json, os, re, base64, urllib.request
B = 'https://www.instrumentationblog.in/wp-json'
AUTH = 'Basic ' + base64.b64encode(f"{os.environ['U']}:{os.environ['P']}".encode()).decode()
def call(p):
    req = urllib.request.Request(B + p, headers={'Authorization': AUTH, 'User-Agent': 'ib-anim/1.0'})
    with urllib.request.urlopen(req, timeout=120) as r: return json.loads(r.read())
for slug in ['2-wire-and-4-wire-transmitters', '100-essential-engineering-formulas']:
    c = call('/wp/v2/posts?slug=' + slug + '&_fields=id,content')[0]['content']['rendered']
    figs = re.findall(r'(<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "ImageObject"[\s\S]*?</script>)?<figure class="ib-img"[\s\S]*?</figure>', c)
    print(slug, 'ld blocks', c.count('"ImageObject"'), 'srcset in ib-img', len(re.findall(r'class="ib-img"[^>]*><img[^>]*srcset=', c)))
    m = re.search(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "ImageObject"[\s\S]*?</figure>', c)
    print(m.group(0)[:1800] if m else 'NO MATCH')
    for x in call('/wp/v2/media?parent=' + str(call('/wp/v2/posts?slug=' + slug + '&_fields=id')[0]['id']) + '&_fields=id,slug,post,description&context=edit'):
        print('MEDIA', x['id'], x['slug'], x['post'], x['description']['raw'][:160])
