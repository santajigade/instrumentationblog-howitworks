import urllib.parse, json, os, base64, urllib.request, urllib.error, time, ftplib, ssl, io, re
I=json.load(open('_audit/coverage-in.json'))
H={'Authorization':'Basic '+base64.b64encode(f"{os.environ['U']}:{os.environ['P']}".encode()).decode(),'User-Agent':'ib-import/1.0'}
def get(u):
    for a in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request('https://www.instrumentationblog.in/wp-json/'+u,headers=H),timeout=120) as r: return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code in (403,429,502,503) and a<5: time.sleep(20*(a+1)); continue
            return {"err":e.code}
print('== slugs')
for s in I['slugs']:
    d=get(f'wp/v2/posts?slug={urllib.parse.quote(s)}&status=publish,draft,private&context=edit&_fields=id,status,link')
    if isinstance(d,list) and d: print('SLUG',s,'EXISTS',d[0]['id'],d[0]['status'])
    else:
        q=get(f'wp/v2/search?search={urllib.parse.quote(s.replace("-"," "))}&per_page=1&_fields=url')
        print('SLUG',s,'MISSING','best:',(q[0]['url'] if isinstance(q,list) and q else '-'))
print('== ftp')
f=ftplib.FTP_TLS(os.environ['FS'],timeout=60); f.login(os.environ['FU'],os.environ['FP']); f.prot_p()
root=os.environ.get('FD','').rstrip('/')
def exists(path):
    d,n=path.rsplit('/',1)
    try: return n in [x.rsplit('/',1)[-1] for x in f.nlst(root+d)]
    except Exception: return None
for p in I['files']: print('FILE',p,exists(p))
for p in ['/.htaccess','/downloads/.htaccess']:
    b=io.BytesIO()
    try: f.retrbinary('RETR '+root+p,b.write); t=b.getvalue().decode('utf-8','replace'); print('HT',p,'lines',len(t.splitlines())); [print('HTL',p,l) for l in t.splitlines() if re.search(r'(?i)robots|noindex|pdf|xlsx|FilesMatch',l)]
    except Exception as e: print('HT',p,'none',e)
try: print('DLLIST',f.nlst(root+'/downloads')[:50])
except Exception as e: print('DLLIST err',e)
