# 30 Dec 2026: allow PDFs to be indexed (keep xlsx/docx noindex) and add 21 redirects for old 404 URLs.
import os, io, ftplib, datetime, json, base64, urllib.request, urllib.error, time
H={'Authorization':'Basic '+base64.b64encode(f"{os.environ['U']}:{os.environ['P']}".encode()).decode(),'User-Agent':'ib-import/1.0'}
def get(u):
    for a in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request('https://www.instrumentationblog.in/wp-json/'+u,headers=H),timeout=120) as r: return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code in (403,429,502,503) and a<5: time.sleep(20*(a+1)); continue
            raise
sc=get('wp/v2/categories?slug=scada&_fields=link'); scada=sc[0]['link'] if sc else 'https://www.instrumentationblog.in/scada-alarm-management/'
S='https://www.instrumentationblog.in'
R={'4-20ma-current-loop-explained':'/4-to-20-ma-signal-instrumentation/',
'4-20ma-percentage-to-current-conversion':'/downloads/engineering-reference-tables/4-20-ma-conversion-table/',
'capacitance-level-transmitter-calibration':'/capacitance-type-level-transmitter-calibration/',
'control-valve-':'/category/process-instrumentation/control-valves/',
'dcs-controller-redundancy-5-types':'/dcs-controller-redundancy-types/',
'flow-meter-end-':'/flow-meter-end-connections/',
'hmi-systems-explained':'/what-is-hmi-human-machine-interface/',
'how-to-calibrate-temperature-transmitter':'/how-to-calibrate-a-temperature-transmitter/',
'instrument-accuracy-and-error-engineering-units':'/instrument-resolution-accuracy-range/',
'kirchhoffs-laws-explained':'/kirchhoffs-current-law-kcl-explained/',
'ladder-logic-beginners':'/ladder-logic-for-beginners/',
'positive-displacement-flow-meter-working-principle':'/positive-displacement-flow-meter/',
'pressure-measurement':'/category/process-instrumentation/pressure-measurement/',
'scada-alarm-management-engineering-guide':'/scada-alarm-management/',
'scada-redundancy-architecture-server-network-database':scada.replace(S,''),
'schmitt-trigger-explained-with-applications':'/schmitt-trigger-hysteresis/',
'sil-verification-vs-sil-validation-difference':'/sil-verification-vs-sil-validation/',
'what-is-a-control-valve':'/category/process-instrumentation/control-valves/',
'what-is-a-pressure-transmitter':'/category/process-instrumentation/pressure-measurement/',
'what-is-a-thermocouple':'/category/process-instrumentation/temperature-measurements/',
'zener-barrier-vs-galvanic-isolator':'/intrinsic-safety-calculation/'}
f=ftplib.FTP_TLS(os.environ['FS'],timeout=60); f.login(os.environ['FU'],os.environ['FP']); f.prot_p()
root=os.environ.get('FD','').rstrip('/'); stamp=datetime.date.today().strftime('%Y%m%d')
def rd(p): b=io.BytesIO(); f.retrbinary('RETR '+root+p,b.write); return b.getvalue().decode('utf-8')
def wr(p,t): f.storbinary('STOR '+root+p,io.BytesIO(t.encode('utf-8')))
# 1 downloads
d=rd('/downloads/.htaccess'); wr(f'/downloads/.htaccess.bak-{stamp}',d)
d2=d.replace('<FilesMatch "\\.(xlsx|pdf)$">','<FilesMatch "\\.(xlsx|xls|docx|doc)$">')
assert d2!=d, 'pattern not found'; wr('/downloads/.htaccess',d2); print('DL old:\n'+d+'\nDL new:\n'+rd('/downloads/.htaccess'))
# 2 redirects
h=rd('/.htaccess'); wr(f'/.htaccess.bak-{stamp}',h)
if '# BEGIN IB 404 redirects' in h: h=h.split('# BEGIN IB 404 redirects')[0]+h.split('# END IB 404 redirects\n',1)[1]
blk='# BEGIN IB 404 redirects\n<IfModule mod_alias.c>\n'+''.join(f'RedirectMatch 301 ^/{o.replace(".","\\.")}/?$ {S}{n}\n' for o,n in R.items())+'</IfModule>\n# END IB 404 redirects\n'
wr('/.htaccess',blk+h); new=rd('/.htaccess'); print('HT first lines:'); print('\n'.join(new.splitlines()[:26])); print('HT total lines',len(new.splitlines()),'was',len(h.splitlines()))
