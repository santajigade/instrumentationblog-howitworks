# Read only: in every post touched by a swap, find "credit" text and say whether it sits
# inside a figcaption that belongs to a kept outside image (fine) or anywhere else (leftover).
import json, os, re, glob, base64, urllib.request, time
B='https://www.instrumentationblog.in/wp-json/wp/v2/posts/'
H={'Authorization':'Basic '+base64.b64encode(f"{os.environ['U']}:{os.environ['P']}".encode()).decode(),'User-Agent':'ib-import/1.0'}
def get(u):
    for a in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(u,headers=H),timeout=120) as r: return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code in (403,429,502,503) and a<5: time.sleep(20*(a+1)); continue
            raise
ids=set(); new=set()
for f in glob.glob('_imgfix/batch/*/manifest.json'):
    for it in json.load(open(f)): ids.add(it['id'])
for f in glob.glob('_imgfix/batch/*/log.json'):
    for r in json.load(open(f)): new.add(r['new'].rsplit('/',1)[-1])
out=[]; counts={'posts':0,'credit_ok':0,'leftover':0,'old_src_left':0}
for pid in sorted(ids):
    p=get(B+f'{pid}?context=edit&_fields=id,slug,content'); counts['posts']+=1
    for kind in ('raw','rendered'):
        h=p['content'][kind]
        for m in re.finditer(r'(?i)credit',h):
            fs=h.rfind('<figure',0,m.start()); fe=h.find('</figure>',m.start())
            fig=h[fs:fe] if fs!=-1 and fe!=-1 and '</figure>' not in h[fs:m.start()] else ''
            incap=bool(fig) and h.rfind('<figcaption',0,m.start())>fs
            ext=bool(re.search(r'<img\b[^>]*src="https?://(?!www\.instrumentationblog\.in)',fig))
            ok=incap and ext
            if ok: counts['credit_ok']+=1
            else:
                counts['leftover']+=1
                out.append({'id':pid,'slug':p['slug'],'where':kind,'ctx':re.sub(r'\s+',' ',h[max(0,m.start()-160):m.end()+120])})
print(json.dumps(counts))
for o in out[:60]: print('LEFT',json.dumps(o,ensure_ascii=False)[:500])
json.dump({'counts':counts,'left':out},open('_imgfix/credcheck.json','w'),indent=1,ensure_ascii=False)
