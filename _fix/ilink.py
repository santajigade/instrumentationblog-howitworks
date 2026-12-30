# 30 Dec 2026: 3 internal links each to 10 "crawled, not indexed" posts, placed in a related paragraph of related posts.
import json, os, sys, re, base64, random, hashlib, html as H, urllib.request, urllib.parse, urllib.error, time, csv, datetime
B='https://www.instrumentationblog.in/wp-json'
AUTH='Basic '+base64.b64encode(f"{os.environ['U']}:{os.environ['P']}".encode()).decode()
def call(path, data=None):
    h={'Authorization':AUTH,'User-Agent':'ib-bl/1.0','Content-Type':'application/json'}
    rq=urllib.request.Request(B+path,data=json.dumps(data).encode() if data is not None else None,method='POST' if data is not None else 'GET',headers=h)
    for k in range(6):
        try:
            with urllib.request.urlopen(rq,timeout=120) as r: return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code in (403,429,502,503) and k<5: time.sleep(20*(k+1)); continue
            raise
DRY=len(sys.argv)>1 and sys.argv[1]=='dry'
TARGETS={15653:('air gapped ICS network','air gapped vs segmented ICS networks',r'air.?gap|segment'),
15517:('crystal oscillator','crystal oscillator working principle',r'crystal|oscillator'),
13415:('hydrostatic level','hydrostatic level measurement',r'hydrostatic|level transmitter|tank level'),
11650:('instrumentation engineer','field tips for instrumentation engineers',r'instrumentation engineer|field engineer|technician'),
24695:('OpenPLC structured text','OpenPLC structured text example',r'structured text|openplc'),
24700:('pressure transmitter','pressure transmitter wiring',r'transmitter.{0,80}(wir|loop|terminal)|(wir|loop|terminal).{0,80}transmitter'),
13538:('siphon pressure gauge steam','siphon tube pressure gauge',r'siphon|steam'),
24705:('slurry flow meter','slurry flow meter selection',r'slurry|abrasive|solids'),
13239:('pressure switch','how a pressure switch works',r'pressure switch'),
15306:('resistance ohm','electrical resistance',r'\bresistance\b')}
TPL=["For a deeper look, see our guide on {a}.","We explain this in more detail in our article on {a}.","Related reading: {a}.","You can learn more in our post on {a}."]
STOP=set('the a an of and or to for in on with by is what how vs its are this that from'.split())
def words(t): return set(w for w in re.findall(r'[a-z0-9]+',t.lower()) if w not in STOP and len(w)>2)
def paragraphs(html):
    out=[]
    for m in re.finditer(r'<p(?:\s[^>]*)?>(.*?)</p>',html,flags=re.S):
        tag=m.group(0)
        if re.match(r'<p\s[^>]*class=',tag): continue
        inner=m.group(1); t=H.unescape(re.sub(r'<[^>]+>',' ',inner)).strip()
        if len(t)<140 or '<br' in inner or '<a ' in inner or not t.endswith(('.','!','?')): continue
        out.append((tag,t))
    return out
used=set(); log=csv.writer(open('_fix/ilink-log.csv','a',newline=''))
for tid,(kw,anchor,req) in TARGETS.items():
    t=call(f'/wp/v2/posts/{tid}?_fields=id,link,title'); url=t['link']; path=url.replace('https://www.instrumentationblog.in','')
    try: fk=call(f'/ib/v1/seo/{tid}').get('rank_math_focus_keyword','').split(',')[0].strip()
    except Exception: fk=''
    kws=words(kw+' '+fk)
    cands=[]
    for q in dict.fromkeys([fk or kw, kw]):
        for p in call('/wp/v2/posts?search='+urllib.parse.quote(q)+'&per_page=50&_fields=id'):
            if p['id']!=tid and p['id'] not in cands and p['id'] not in TARGETS: cands.append(p['id'])
    done=0
    for sid in cands:
        if done>=3: break
        if sid in used or (sid,tid) in {(10702,13538),(24854,24700)}: continue
        try: w=call(f'/ib/v1/widgets/{sid}')['widgets']; mode='el'; html=''.join(str(x['content']) for x in w)
        except urllib.error.HTTPError as e:
            if e.code!=404: continue
            html=call(f'/wp/v2/posts/{sid}?context=edit&_fields=content')['content']['raw']; mode='classic'
        if path in html: continue
        ps=[p for p in paragraphs(html) if re.search(req,p[1],re.I)]
        if not ps: continue
        sc=[(len(kws & words(p[1])),-abs(i-len(ps)*0.5),i) for i,p in enumerate(ps)]
        best=max(sc); 
        if best[0]<1: continue
        tag=ps[best[2]][0]
        if html.count(tag)!=1: continue
        r=random.Random(hashlib.md5(f'{sid}{tid}'.encode()).hexdigest())
        sent=r.choice(TPL).format(a=f'<a href="{url}">{anchor}</a>')
        new=tag[:-4].rstrip()+' '+sent+'</p>'
        note=f'{mode} overlap={best[0]}'
        if not DRY:
            if mode=='el':
                rep=call('/ib/v1/patch',{'id':sid,'ops':[{'find':tag,'mode':'replace','html':new}]})['report']
                if not all(x.get('applied') for x in rep): print('NOTAPPLIED',sid,tid); continue
            else: call(f'/wp/v2/posts/{sid}',{'content':html.replace(tag,new,1)})
            try: call('/ib/v1/purge',{'ids':[sid]})
            except Exception: pass
            log.writerow([datetime.date.today().isoformat(),sid,tid,url,anchor,note])
        used.add(sid); done+=1
        print('LINK',sid,'->',path,'|',anchor,'|',note,'|',re.sub('<[^>]+>','',new)[-150:])
    print('TARGET',tid,path,'links',done)
