# LEGACY one time builder for the first 10 tools (27 Nov 2026). DO NOT RUN AGAIN: it would overwrite
# pages that daily_build.py has patched since. New tools go through daily_build.py.
import sys; sys.exit('build.py is legacy, use daily_build.py') if __name__=='__main__' and '--force' not in sys.argv else None
import os, re, json, html as H, datetime, warnings
warnings.filterwarnings('ignore')
from page import *
from tools_logic import LOGIC
from tools_elec import ELEC
from tools_more import MECH, PROC, ANSI
ELEC=ELEC+[ANSI]
OUT='../../site/tools'
ALL={'digital-logic':LOGIC,'electrical-selection':ELEC,'mechanical-charts':MECH,'process-tools':PROC}
counts={k:len(v) for k,v in ALL.items()}
def w(path,txt):
    os.makedirs(os.path.dirname(path),exist_ok=True); open(path,'w').write(txt)
SECTXT={
 'mechanical-charts':dict(title='Mechanical Charts: Galvanic Corrosion Chart and Bolt Torque Chart',
   desc='Free mechanical reference tools: galvanic corrosion chart with a metal pair checker and a bolt torque calculator for SAE and metric bolts.',
   body='<h2>About These Tools</h2><p>Instrument installations live or die by their mechanical details: the bolts on a flange or bracket and the metals that touch outdoors. These tools give the numbers behind those choices with every step shown.</p><div class="ibuc-key"><b>Tip:</b> check metal compatibility before choosing stainless fasteners for aluminium enclosures and supports.</div>'),
 'process-tools':dict(title='Process Tools: Psychrometric Calculator and Flow Rate Calculator',
   desc='Free process engineering tools: psychrometric calculator with a live chart and a pipe flow rate calculator for volumetric and mass flow.',
   body='<h2>About These Tools</h2><p>Quick process calculations come up on every project: the dew point of instrument air or a panel, or the flow rate in a line before choosing a flowmeter. These tools use standard ASHRAE and fluid mechanics equations and show each step.</p><div class="ibuc-key"><b>Tip:</b> use the flow rate result to check the meter range against the flowmeter calculators in the Calculators section.</div>'),
 'digital-logic':dict(title='Digital Logic Tools: K Map Solver, Boolean Algebra, Truth Tables',
   desc='Free digital logic tools: Karnaugh map solver, Boolean algebra simplifier and truth table generator with minimal SOP and POS and worked steps.',
   body='<h2>About These Tools</h2><p>Digital logic sits under every PLC interlock, alarm and safety trip. These tools take a Boolean expression, a truth table or a K map and return the simplest equivalent logic, so you can wire fewer contacts and check your own working step by step.</p><div class="ibuc-key"><b>Tip:</b> start with the truth table generator to see every case, then use the K map solver or the Boolean calculator to reduce it.</div>'),
 'electrical-selection':dict(title='Electrical Selection Tools: Conduit Fill, Wire Gauge, ANSI Codes',
   desc='Free electrical selection tools: NEC conduit fill calculator, wire gauge calculator with voltage drop and an ANSI device numbers decoder.',
   body='<h2>About These Tools</h2><p>Selecting wire and raceway is the first step of every panel, motor feeder and field instrument run. These calculators follow the NEC tables directly (Chapter 9 Tables 1, 4, 5 and 8, and Table 310.16) and show each step so the result can go straight into a design note.</p><div class="ibuc-key"><b>Tip:</b> size the wire first, then use the conduit fill calculator with the final wire sizes, including the grounding conductor.</div>'),
}
def sec_page(k):
    s=SECINFO[k];T=SECTXT[k];url=f'{BASE}/tools/{k}/';l,d,b=s['col']
    cards=''.join(f'<a class="ibx-card" style="--l:{l};--d:{d};--b:{b}" href="{url}{t["slug"]}/"><span class="ibx-h">{t["h1"]}</span><span class="ibx-s">{t["short"]}</span></a>' for t in ALL[k])
    extra=''.join(sec_card(x,counts[x]) for x in NEWKEYS if x!=k)
    faq=[(f'Are these {s["name"].lower()} free?','Yes. Every tool on instrumentationblog.in is free, runs in your browser and needs no sign up.'),
         ('Which standards are the tools based on?','Each tool names its source, such as NEC Chapter 9, IEEE C37.2, ASHRAE Fundamentals or ISO 898 1. Always confirm critical work against the current edition of the standard.')]
    ld={"@context":"https://schema.org","@graph":[{"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE+"/"},{"@type":"ListItem","position":2,"name":"Tools","item":BASE+"/tools/"},{"@type":"ListItem","position":3,"name":s['name'],"item":url}]},
        {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}]}
    main=f'''<main class="ibs-main">{CSS_BASE}
<div class="ibuc" id="ibuc-app">
<nav class="ibuc-crumb" aria-label="Breadcrumb"><a href="{BASE}/">Home</a> › <a href="{BASE}/tools/">Tools</a> › {s['name']}</nav>
<header class="ibuc-hero" style="background:{s['grad']}"><div class="ibuc-eye">Tools</div><h1>{s['name']}</h1><p>{s['blurb']} Every tool shows how the answer was worked out.</p></header>
{ad('7215194230')}
{CSS_GRID}<section class="ibuc-card"><h2>All {s['name']}</h2><div class="ibx-grid">{cards}</div></section>
<section class="ibuc-card">{T['body']}</section>
{ad('6552849252')}
<section class="ibuc-card"><h2>Frequently Asked Questions</h2>{''.join(f'<details{" open" if i==0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i,(q,a) in enumerate(faq))}</section>
{more_grid(extra)}
</div>
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>'''
    out=head(T['title'],T['desc'],url)+'\n'+body_top()+main+FOOT
    assert len(T['title'])<=65 and len(T['desc'])<=160,(k,len(T['title']),len(T['desc']))
    no_hyphen_check(out[out.find('<main'):],k); return out
for k,tools in ALL.items():
    w(f'{OUT}/{k}/index.html',sec_page(k))
    for t in tools: w(f'{OUT}/{k}/{t["slug"]}/index.html',tool_page(t,tools,counts))
# hub
hub=open('../../_static/tools/index.html').read()
hub=nav_add(hub)
i=hub.find('<a class="ibx-card"',hub.find('<h2>Tool Sections</h2>')); j=hub.find('</div></section>',i)
if '/tools/digital-logic/"' not in hub[i:j]: hub=hub[:j]+''.join(sec_card(k,counts[k]) for k in NEWKEYS)+hub[j:]
# chips + groups
add_n=sum(counts.values())
def bump(m): return m.group(1)+str(int(m.group(2))+add_n)+m.group(3)
if 'data-t="Digital Logic Tools"' not in hub:
    chips=''.join(f'<button type="button" class="ibx-chip" style="--l:{SECINFO[k]["col"][0]};--d:{SECINFO[k]["col"][1]};--b:{SECINFO[k]["col"][2]}" data-t="{SECINFO[k]["name"]}">{SECINFO[k]["name"]}<b>{counts[k]}</b></button>' for k in NEWKEYS)
    a=hub.find('</div><div class="ibx-none" id="ibx-none">'); hub=hub[:a]+chips+hub[a:]
    grps=''
    for k in NEWKEYS:
        l,d,b=SECINFO[k]['col'];nmx=SECINFO[k]['name']
        grps+=f'<div class="ibx-grp" data-t="{nmx}" style="--l:{l};--d:{d};--b:{b}"><h3 class="ibx-gh">{nmx}<small>{counts[k]}</small></h3><div class="ibx-grid">'+''.join(f'<a class="ibx-card" style="--l:{l};--d:{d};--b:{b}" href="{BASE}/tools/{k}/{t["slug"]}/" data-t="{nmx}" data-s="{H.escape((t["h1"]+" "+t["short"]).lower())}"><span class="ibx-h">{t["h1"]}</span><span class="ibx-s">{t["short"]}</span></a>' for t in ALL[k])+'</div></div>'
    # insert groups at start of list
    a=hub.find('<div id="ibx-list">')+len('<div id="ibx-list">'); hub=hub[:a]+grps+hub[a:]
    hub=re.sub(r'(<div><b>)(\d+)(</b><span>live tools</span>)',bump,hub,1)
    hub=re.sub(r'(<div><b>)(\d+)(</b><span>sections</span>)',lambda m:m.group(1)+str(int(m.group(2))+len(ALL))+m.group(3),hub,1)
    hub=re.sub(r'(<span class="ibx-n" id="ibx-n">)(\d+)( tools</span>)',bump,hub,1)
    hub=re.sub(r'(data-t="">All<b>)(\d+)(</b>)',bump,hub,1)
w(f'{OUT}/index.html',hub)
# sitemap
sm=open('../../_static/tools/sitemap.xml').read(); today=datetime.date.today().isoformat(); add=''
for k,tools in ALL.items():
    for u in [f'{BASE}/tools/{k}/']+[f'{BASE}/tools/{k}/{t["slug"]}/' for t in tools]:
        if u not in sm: add+=f'<url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n'
sm=sm.replace('</urlset>',add+'</urlset>'); w(f'{OUT}/sitemap.xml',sm)
print('built', sum(counts.values()),'tools')
