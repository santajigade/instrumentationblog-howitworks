# Image SEO helpers for article figures (added 8 Dec 2026, Santaji asked for image search traffic).
# Used by _img/apply.py for new figures and by _anim/img_seo_backfill.py for figures already live.
import json, html, re
SITE = 'https://www.instrumentationblog.in/'
ORG = 'Instrumentation Blog'
SIZES = '(max-width: 820px) 100vw, 820px'
FIG_OPEN = '<figure class="ib-img" style="text-align:center; margin:30px 0;">'

def xmp(alt, caption, year):
    """IPTC creator, credit, copyright and description embedded in the WebP file (Google Images reads these)."""
    e = lambda s: html.escape(s, quote=True)
    return ('<x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">'
            '<rdf:Description rdf:about="" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:photoshop="http://ns.adobe.com/photoshop/1.0/" '
            'xmlns:xmpRights="http://ns.adobe.com/xap/1.0/rights/" xmlns:Iptc4xmpCore="http://iptc.org/std/Iptc4xmpCore/1.0/xmlns/">'
            f'<dc:creator><rdf:Seq><rdf:li>{ORG}</rdf:li></rdf:Seq></dc:creator>'
            f'<dc:title><rdf:Alt><rdf:li xml:lang="x-default">{e(alt)}</rdf:li></rdf:Alt></dc:title>'
            f'<dc:description><rdf:Alt><rdf:li xml:lang="x-default">{e(caption)}</rdf:li></rdf:Alt></dc:description>'
            f'<dc:rights><rdf:Alt><rdf:li xml:lang="x-default">Copyright {year} {ORG}</rdf:li></rdf:Alt></dc:rights>'
            f'<photoshop:Credit>{ORG}</photoshop:Credit>'
            f'<xmpRights:WebStatement>{SITE}</xmpRights:WebStatement>'
            '</rdf:Description></rdf:RDF></x:xmpmeta>').encode()

def srcset(media):
    """srcset from the WordPress media response: the uncropped sizes plus the full file."""
    md = media.get('media_details') or {}; out = {}
    for k, v in (md.get('sizes') or {}).items():
        if k in ('medium_large', 'large', '1536x1536', 'full') and v.get('width') and v.get('source_url'):
            out[int(v['width'])] = v['source_url']
    if md.get('width'): out[int(md['width'])] = media['source_url']
    return ', '.join(f'{u} {w}w' for w, u in sorted(out.items()))

def ld(media, alt, caption, page_url):
    md = media.get('media_details') or {}
    d = {'@context': 'https://schema.org', '@type': 'ImageObject', 'contentUrl': media['source_url'], 'url': media['source_url'],
         'name': alt, 'caption': caption, 'description': caption, 'encodingFormat': 'image/webp',
         'width': md.get('width'), 'height': md.get('height'),
         'creator': {'@type': 'Organization', 'name': ORG, 'url': SITE}, 'creditText': ORG,
         'copyrightNotice': f'Copyright {ORG}', 'copyrightHolder': {'@type': 'Organization', 'name': ORG, 'url': SITE}}
    if page_url: d['isPartOf'] = {'@type': 'WebPage', '@id': page_url}
    return '<script type="application/ld+json">' + json.dumps(d, ensure_ascii=False).replace('</', '<\\/') + '</script>'

def img_open(media):
    """Start of the <img> tag (class, src, srcset, sizes). The rest of the tag follows unchanged."""
    ss = srcset(media)
    return (f'<img class="wp-image-{media["id"]}" src="{media["source_url"]}"' + (f' srcset="{ss}" sizes="{SIZES}"' if ss else ''))

def media_fields(alt, caption, title, pid):
    """Attach to the post (attachment page then redirects to the article) and fill the description."""
    return {'alt_text': alt, 'title': alt, 'caption': caption, 'post': pid,
            'description': f'{caption} From the Instrumentation Blog article: {nodash(title)}.'}

def nodash(s):
    s = html.unescape(s)
    s = re.sub(r'\s*\u2014\s*', ', ', s); s = re.sub(r'\s*\u2013\s*', ' to ', s)
    return s.strip()
