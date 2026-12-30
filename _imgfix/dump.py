# Read only: list external (hotlinked) images in published posts' raw content.
import json, os, re, base64, urllib.request, html
B='https://www.instrumentationblog.in/wp-json/wp/v2/posts?status=publish&per_page=50&context=edit&_fields=id,slug,link,content&page='
H={'Authorization':'Basic '+base64.b64encode(f"{os.environ['U']}:{os.environ['P']}".encode()).decode(),'User-Agent':'ib-import/1.0'}
out=[];p=1
while True:
    try:
        with urllib.request.urlopen(urllib.request.Request(B+str(p),headers=H),timeout=120) as r: d=json.loads(r.read())
    except Exception as e: print('stop',p,e); break
    if not d: break
    for post in d:
        raw=post['content']['raw']
        for m in re.finditer(r'<img\b[^>]*>',raw):
            tag=m.group(0); src=(re.search(r'\bsrc="([^"]+)"',tag) or [None,''])[1]
            if not src.startswith('http') or 'instrumentationblog.in' in src or 's.w.org/images/core/emoji' in src: continue
            alt=html.unescape((re.search(r'\balt="([^"]*)"',tag) or [None,''])[1])
            before=raw[:m.start()]
            hs=re.findall(r'<h[23][^>]*>(.*?)</h[23]>',before,re.S)
            head=html.unescape(re.sub('<[^>]+>','',hs[-1]).strip()) if hs else ''
            fs=before.rfind('<figure'); fe=raw.find('</figure>',m.end())
            cap=''
            if fs!=-1 and '</figure>' not in raw[fs:m.start()] and fe!=-1:
                c=re.search(r'<figcaption[^>]*>(.*?)</figcaption>',raw[m.end():fe],re.S)
                if c: cap=c.group(1)
            out.append({'id':post['id'],'slug':post['slug'],'src':src,'alt':alt,'head':head,'cap':cap,'tag':tag})
    print('page',p,len(out)); p+=1
json.dump(out,open('_imgfix/ext_images.json','w'),indent=0,ensure_ascii=False)
print(len(out),'external images in',len({x['id'] for x in out}),'posts')
