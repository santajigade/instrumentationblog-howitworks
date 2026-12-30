# Read only: find credit boxes and credit text sitting under OUR new images in swapped posts.
import json, os, re, glob, base64, urllib.request, urllib.error, time
B='https://www.instrumentationblog.in/wp-json/'
H={'Authorization':'Basic '+base64.b64encode(f"{os.environ['U']}:{os.environ['P']}".encode()).decode(),'User-Agent':'ib-import/1.0'}
def get(u):
    for a in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(B+u,headers=H),timeout=120) as r: return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code in (403,429,502,503) and a<5: time.sleep(20*(a+1)); continue
            raise
new={}
for f in glob.glob('_imgfix/batch/*/log.json'):
    bd=os.path.dirname(f)
    if not os.path.exists(bd+'/manifest.json'): continue
    man={os.path.basename(m['file']):m for m in json.load(open(bd+'/manifest.json'))}
    for r in json.load(open(f)):
        fn=r['new'].rsplit('/',1)[-1]; new[fn]=man.get(fn,{}).get('cap','')
ids=sorted({m['id'] for f in glob.glob('_imgfix/batch/*/manifest.json') for m in json.load(open(f))})
EL=re.compile(r'<(div|span|p|small|figcaption)\b[^>]*>(?:(?!</?\1\b).)*?(?:credit|courtesy)(?:(?!</?\1\b).)*?</\1>',re.S|re.I)
left=[]; ok=0; bare=[]
for pid in ids:
    p=get(f'wp/v2/posts/{pid}?_fields=id,slug,content'); h=p['content']['rendered']
    for m in EL.finditer(h):
        el=m.group(0)
        if 'creditText' in el: continue
        imgs=list(re.finditer(r'<img\b[^>]*\bsrc="([^"]+)"',h[max(0,m.start()-2500):m.start()]))
        if not imgs: continue
        src=imgs[-1].group(1); fn=src.rsplit('/',1)[-1].split('?')[0]
        base=re.sub(r'-\d+x\d+(?=\.webp$)','',fn)
        if base in new: left.append({'id':pid,'slug':p['slug'],'file':base,'el':el,'cap':new[base]})
        else: ok+=1
    t=re.sub(r'<style.*?</style>|<script.*?</script>','',h,flags=re.S)
    for m in re.finditer(r'Image credit:[^<]{0,80}',t):
        if not re.search(r'<(div|span|p|small|figcaption)\b[^>]*>[^<]*$',t[max(0,m.start()-200):m.start()]): bare.append({'id':pid,'txt':m.group(0)})
print(json.dumps({'posts':len(ids),'credit_under_our_images':len(left),'credit_under_kept_outside':ok,'bare':len(bare)}))
for x in left[:400]: print('LEFT',x['id'],x['file'],'|',re.sub(r'\s+',' ',re.sub('<[^>]+>','',x['el']))[:140])
for x in bare[:40]: print('BARE',json.dumps(x))
json.dump({'left':left,'bare':bare},open('_imgfix/credcheck.json','w'),indent=1,ensure_ascii=False)
