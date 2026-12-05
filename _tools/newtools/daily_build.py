"""Daily tool publisher for instrumentationblog.in (see TOOLS_RUN.md).
Usage (from _tools/newtools):  python3 daily_build.py daily/<slug>.py [daily/<slug2>.py ...]
Each module defines T (same keys as the tools in tools_more.py, plus 'sec').
Writes site/tools/<sec>/<slug>/index.html, adds the card to the section page, the /tools/ hub
(group, chip, section card and all counts) and site/tools/sitemap.xml. Safe to re-run (idempotent)."""
import sys, os, re, json, html as H, datetime, importlib.util
from page import *
ROOT='../../'
def rd(p): return open(p,encoding='utf-8').read()
def w(p,t):
    os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'w',encoding='utf-8').write(t)
def src(rel):  # current version: site/ if we already patched it, else the server copy in _static/
    return ROOT+'site/'+rel if os.path.exists(ROOT+'site/'+rel) else ROOT+'_static/'+rel
def load(path):
    sp=importlib.util.spec_from_file_location('m',path); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m.T
def grid_bounds(h,anchor,last=False):
    i=h.find(anchor); assert i>=0,anchor
    if last: g=h.rfind('<div class="ibx-grid">',i,h.find('</section>',i))+len('<div class="ibx-grid">')
    else: g=h.find('<div class="ibx-grid">',i)+len('<div class="ibx-grid">')
    j=g
    while h.startswith('<a class="ibx-card"',j): j=h.find('</a>',j)+4
    assert h.startswith('</div>',j),'grid end not found after '+anchor
    return g,j
CARD=re.compile(r'<a class="ibx-card" style="([^"]*)" href="'+re.escape(BASE)+r'/tools/([a-z0-9-]+)/([a-z0-9-]+)/"[^>]*><span class="ibx-h">(.*?)</span><span class="ibx-s">(.*?)</span></a>')
def bump(h,pat,n=1):
    m=re.search(pat,h); assert m,pat
    return h[:m.start(2)]+str(int(m.group(2))+n)+h[m.end(2):]
def card(T,style,extra=''):
    return f'<a class="ibx-card" style="{style}" href="{BASE}/tools/{T["sec"]}/{T["slug"]}/"{extra}><span class="ibx-h">{T["h1"]}</span><span class="ibx-s">{T["short"]}</span></a>'
def main(mods):
    hub=rd(src('tools/index.html')); sm=rd(src('tools/sitemap.xml')); today=datetime.date.today().isoformat(); done=[]
    for mp in mods:
        T=load(mp); T['strict']=True; k=T['sec']; S=SECINFO[k]; name=S['name']; l,d,b=S['col']
        assert re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*',T['slug']) and len(T['slug'])<=60, 'bad slug'
        for key in ['title','desc','h1','short','intro','pills','css','tool','how','faq','ymal','js']: assert T.get(key), 'missing '+key
        rel=f'tools/{k}/index.html'; sp=rd(src(rel))
        a0=sp.find('<h2>All '+name+'</h2>'); region=sp[a0:sp.find('</section>',a0)]
        g,j=grid_bounds(sp,'<h2>All '+name+'</h2>',last=True)
        nh=lambda x: re.sub(r'\s*[\u2013\u2014]\s*|(?<=\w)-(?=\w)',' ',x)  # older cards may carry standard numbers like 60204-1
        sib=[dict(slug=m.group(3),h1=nh(m.group(4)),short=nh(m.group(5))) for m in CARD.finditer(region) if m.group(3)!=T['slug']]
        assert sib, 'no sibling tools found for '+k
        if f'/tools/{k}/{T["slug"]}/"' not in region:
            styles=[m.group(1) for m in CARD.finditer(region)]
            style=styles[len(styles)-4] if k not in NEWKEYS and len(styles)>=4 else f'--l:{l};--d:{d};--b:{b}'
            extra='' if k in NEWKEYS else f' data-t="" data-s="{H.escape((T["h1"]+" "+T["short"]).lower())} "'
            sp=sp[:j]+card(T,style,extra)+sp[j:]
            if k not in NEWKEYS: sp=bump(sp,r'(<span class="ibx-n" id="ibx-n">)(\d+)( tools</span>)')
            new_tool=True
        else: new_tool=False
        w(ROOT+'site/'+rel,sp)
        # hub
        if new_tool and f'/tools/{k}/{T["slug"]}/"' not in hub:
            gi=hub.find(f'<div class="ibx-grp" data-t="{name}"'); assert gi>=0,name
            g2,j2=grid_bounds(hub,f'<div class="ibx-grp" data-t="{name}"')
            hub=hub[:j2]+card(T,f'--l:{l};--d:{d};--b:{b}',f' data-t="{name}" data-s="{H.escape((T["h1"]+" "+T["short"]).lower())}"')+hub[j2:]
            hub=bump(hub,r'(<div class="ibx-grp" data-t="'+re.escape(name)+r'"[^>]*><h3 class="ibx-gh">[^<]*<small>)(\d+)(</small>)')
            hub=bump(hub,r'(data-t="'+re.escape(name)+r'">[^<]*<b>)(\d+)(</b>)')
            hub=bump(hub,r'(href="'+re.escape(BASE)+'/tools/'+k+r'/"><span class="ibx-t">)(\d+)( tools</span>)')
            hub=bump(hub,r'(<div><b>)(\d+)(</b><span>live tools</span>)')
            hub=bump(hub,r'(<span class="ibx-n" id="ibx-n">)(\d+)( tools</span>)')
            hub=bump(hub,r'(data-t="">All<b>)(\d+)(</b>)')
        counts={x:int(re.search(r'href="'+re.escape(BASE)+'/tools/'+x+r'/"><span class="ibx-t">(\d+) tools',hub).group(1)) for x in NEWKEYS}
        w(ROOT+f'site/tools/{k}/{T["slug"]}/index.html',tool_page(T,sib+[T],counts))
        u=f'{BASE}/tools/{k}/{T["slug"]}/'
        if u not in sm: sm=sm.replace('</urlset>',f'<url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n</urlset>')
        done.append(u)
    w(ROOT+'site/tools/index.html',hub); w(ROOT+'site/tools/sitemap.xml',sm)
    print('live tools on hub:',re.search(r'<div><b>(\d+)</b><span>live tools',hub).group(1))
    for u in done: print('BUILT',u)
if __name__=='__main__': main(sys.argv[1:])
