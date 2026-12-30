import json, os, base64, urllib.request, urllib.parse, urllib.error, time
H={'Authorization':'Basic '+base64.b64encode(f"{os.environ['U']}:{os.environ['P']}".encode()).decode(),'User-Agent':'ib-import/1.0'}
def get(u):
    for a in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request('https://www.instrumentationblog.in/wp-json/'+u,headers=H),timeout=120) as r: return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code in (403,429,502,503) and a<5: time.sleep(20*(a+1)); continue
            return []
OLD={'4-20ma-current-loop-explained':'4-20 mA current loop','4-20ma-percentage-to-current-conversion':'4-20 mA percentage','capacitance-level-transmitter-calibration':'capacitance level transmitter calibration','control-valve-':'control valve','dcs-controller-redundancy-5-types':'DCS controller redundancy','flow-meter-end-':'flow meter end connections','hmi-systems-explained':'HMI','how-to-calibrate-temperature-transmitter':'calibrate temperature transmitter','instrument-accuracy-and-error-engineering-units':'accuracy error','kirchhoffs-laws-explained':'Kirchhoff','ladder-logic-beginners':'ladder logic beginners','positive-displacement-flow-meter-working-principle':'positive displacement flow meter','pressure-measurement':'pressure measurement','scada-alarm-management-engineering-guide':'SCADA alarm management','scada-redundancy-architecture-server-network-database':'SCADA redundancy','schmitt-trigger-explained-with-applications':'Schmitt trigger','sil-verification-vs-sil-validation-difference':'SIL verification validation','what-is-a-control-valve':'control valve working','what-is-a-pressure-transmitter':'pressure transmitter working','what-is-a-thermocouple':'thermocouple working principle','zener-barrier-vs-galvanic-isolator':'zener barrier galvanic isolator'}
for s,q in OLD.items():
    r=get('wp/v2/posts?search='+urllib.parse.quote(q)+'&per_page=6&_fields=slug,title')
    print('OLD',s,'||',' ; '.join(x['slug'] for x in r))
T=[15653,15517,13415,11650,24695,24700,13538,24705,13239,15306]
for pid in T:
    p=get(f'wp/v2/posts/{pid}?_fields=id,slug,title,categories,link')
    print('TGT',pid,p.get('slug'),'|',p.get('title',{}).get('rendered'),'| cat',p.get('categories'))
