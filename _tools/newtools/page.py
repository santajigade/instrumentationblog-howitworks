import json, html as H
from shell import *
SECINFO={
 'digital-logic':dict(name='Digital Logic Tools',grad='linear-gradient(135deg,#2a5bd7 0%,#13275e 100%)',col=('#eaf2fe','#1e63b8','#c9dcf8'),
   blurb='K map solver, Boolean algebra simplifier and truth table generator for digital electronics and PLC logic.'),
 'electrical-selection':dict(name='Electrical Selection Tools',grad='linear-gradient(135deg,#c2621b 0%,#4a2306 100%)',col=('#fff4e0','#a8620a','#f5ddb0'),
   blurb='Conduit fill and wire gauge calculators to the NEC, plus an ANSI device numbers decoder for protection relays.'),
 'mechanical-charts':dict(name='Mechanical Charts',grad='linear-gradient(135deg,#0f7b80 0%,#063b3e 100%)',col=('#e4f6f7','#0f7b80','#bfe6e8'),
   blurb='Galvanic corrosion chart with a metal pair checker and a bolt torque calculator for SAE and metric bolts.'),
 'process-tools':dict(name='Process Engineering Tools',grad='linear-gradient(135deg,#6b3fa0 0%,#2e1550 100%)',col=('#f3edfc','#6b3fb0','#ddd0f3'),
   blurb='Psychrometric calculator with a live chart and a flow rate calculator for pipes.'),
}
def sec_card(k,n):
    s=SECINFO[k];l,d,b=s['col']
    return f'<a class="ibx-card" style="--l:{l};--d:{d};--b:{b}" href="{BASE}/tools/{k}/"><span class="ibx-t">{n} tools</span><span class="ibx-h">{s["name"]}</span><span class="ibx-s">{s["blurb"]}</span></a>'
def tool_page(T, siblings, counts):
    sec=SECINFO[T['sec']]; url=f"{BASE}/tools/{T['sec']}/{T['slug']}/"
    pills=''.join(f'<span class="ibuc-pill">{p}</span>' for p in T['pills'])
    faqs=''.join(f'<details{" open" if i==0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i,(q,a) in enumerate(T['faq']))
    sib=''.join(f'<a href="{BASE}/tools/{T["sec"]}/{s["slug"]}/">{s["h1"]}<small>{s["short"]}</small></a>' for s in siblings if s['slug']!=T['slug'])
    extra=''.join(sec_card(k,counts[k]) for k in SECINFO)
    ld={"@context":"https://schema.org","@graph":[
      {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE+"/"},{"@type":"ListItem","position":2,"name":"Tools","item":BASE+"/tools/"},{"@type":"ListItem","position":3,"name":sec['name'],"item":f"{BASE}/tools/{T['sec']}/"},{"@type":"ListItem","position":4,"name":T['h1'],"item":url}]},
      {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":H.unescape(re.sub('<[^>]+>','',a))}} for q,a in T['faq']]},
      {"@type":"WebApplication","name":T['h1'],"url":url,"applicationCategory":"UtilitiesApplication","operatingSystem":"Any","offers":{"@type":"Offer","price":"0","priceCurrency":"INR"}}]}
    main=f'''<main class="ibs-main">{CSS_BASE}
<div class="ibuc" id="ibuc-app">
<nav class="ibuc-crumb" aria-label="Breadcrumb"><a href="{BASE}/">Home</a> › <a href="{BASE}/tools/">Tools</a> › <a href="{BASE}/tools/{T['sec']}/">{sec['name']}</a> › {T['h1']}</nav>
<header class="ibuc-hero" style="background:{sec['grad']}">
  <div class="ibuc-eye">{sec['name']} · Free Tool</div>
  <h1>{T['h1']}</h1>
  <p>{T['intro']}</p>
  <div class="ibuc-pills">{pills}</div>
</header>
<style>{T['css']}</style><section class="ibuc-card ibuc-tool" id="tl-app">
{T['tool']}
</section>
{ad('7215194230')}
<section class="ibuc-card">
{T['how']}
</section>
{ad('5046401284')}
<section class="ibuc-card"><h2>Frequently Asked Questions</h2>{faqs}</section>
<div class="ibuc-ymal" style="background:{sec['grad']}"><div class="ibuc-eye">You May Also Like</div><h3>Learn more on the blog</h3><p class="ibuc-yt">{T['ymal'][1]}</p><p>A practical guide on instrumentationblog.in that explains the theory behind this tool with solved examples.</p><a class="ibuc-go" href="{BASE}/{T['ymal'][0]}/">Read Full Article</a></div>
<section class="ibuc-card"><h2>More {sec['name']}</h2><div class="ibuc-links">{sib}</div></section>
{CSS_GRID}{more_grid(extra)}
</div>
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
<script>{T['js']}</script>'''
    out=head(T['title'],T['desc'],url)+'\n'+body_top()+main+FOOT
    assert len(T['title'])<=65 and len(T['desc'])<=160, T['slug']
    no_hyphen_check(out[out.find('<main'):],T['slug'])
    return out
