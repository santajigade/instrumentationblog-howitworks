import re, json, html as H
BASE='https://www.instrumentationblog.in'
SHELL=open('../../_static/tools/communication-protocols/hex-binary-ascii-converter/index.html').read()
SECSHELL=open('../../_static/tools/pid-tuning/index.html').read()
NEWSECS=[('digital-logic','Digital Logic Tools'),('electrical-selection','Electrical Selection Tools'),('mechanical-charts','Mechanical Charts'),('process-tools','Process Engineering Tools')]
def nav_add(s):
    # add new sections to Tools dropdown
    i=s.find('<a href="https://www.instrumentationblog.in/tools/">Tools</a>'); j=s.find('</ul>',i)
    add=''.join(f'<li><a href="{BASE}/tools/{k}/">{v}</a></li>' for k,v in NEWSECS if f'/tools/{k}/"' not in s[i:j])
    return s[:j]+add+s[j:]
HEAD_END=SHELL.find('<title>'); 
def head(title,desc,url):
    h=SHELL[:SHELL.find('</head>')+7]
    h=re.sub(r'<title>.*?</title>',f'<title>{H.escape(title)}</title>',h)
    h=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{H.escape(desc)}">',h)
    h=re.sub(r'<link rel="canonical" href="[^"]*">',f'<link rel="canonical" href="{url}">',h)
    h=re.sub(r'<meta property="og:title" content="[^"]*">',f'<meta property="og:title" content="{H.escape(title)}">',h)
    h=re.sub(r'<meta property="og:description" content="[^"]*">',f'<meta property="og:description" content="{H.escape(desc)}">',h)
    h=re.sub(r'<meta property="og:url" content="[^"]*">',f'<meta property="og:url" content="{url}">',h)
    return h
def body_top():
    s=SHELL[SHELL.find('<body'):SHELL.find('<main class="ibs-main">')]
    return nav_add(s)
MAIN=SHELL[SHELL.find('<main'):SHELL.find('</main>')]
ST=re.findall(r'<style[^>]*>.*?</style>',MAIN,re.S)
CSS_BASE=ST[0]+ST[1]; CSS_GRID=ST[3]
FOOT=SHELL[SHELL.find('</main>'):]
def ad(slot): return f'<div class="ibuc-ad"><div class="ibuc-adl">Advertisement</div><ins class="adsbygoogle" style="display:block" data-ad-client="ca-pub-3931314195561246" data-ad-slot="{slot}" data-ad-format="auto" data-full-width-responsive="true"></ins><script>(adsbygoogle = window.adsbygoogle || []).push({{}});</script></div>'
# sections grid ("More Instrumentation Tools") from shell + new ones
GRID=re.search(r'<section class="ibuc-card"><h2>More Instrumentation Tools</h2>.*?</section>',MAIN,re.S).group(0)
def more_grid(extra_cards):
    i=GRID.find('<a class="ibx-card" style="--l:#e8f7ef;--d:#1d7a46;--b:#c3e8d2" href="https://www.instrumentationblog.in/calculators/"')
    return GRID[:i]+extra_cards+GRID[i:]
def no_hyphen_check(htmltext,where):
    vis=re.sub(r'<script.*?</script>|<style.*?</style>','',htmltext,flags=re.S); vis=re.sub(r'<[^>]+>',' ',vis)
    bad=[m.group(0) for m in re.finditer(r'\S*[–—]\S*',vis)]
    hy=[w for w in re.findall(r'\b\w+-\w+\b',vis) if not re.match(r'^(ca|pub)$',w)]
    if bad: print('DASH',where,bad[:5])
    if hy: print('HYPHEN',where,sorted(set(hy))[:12])
    return bad+hy
