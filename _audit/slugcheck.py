import json, os, base64, urllib.request, urllib.parse, urllib.error, time
H={'Authorization':'Basic '+base64.b64encode(f"{os.environ['U']}:{os.environ['P']}".encode()).decode(),'User-Agent':'ib-import/1.0'}
def get(u):
    for a in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request('https://www.instrumentationblog.in/wp-json/'+u,headers=H),timeout=120) as r: return json.loads(r.read())
        except urllib.error.HTTPError as e:
            if e.code in (403,429,502,503) and a<5: time.sleep(20*(a+1)); continue
            return []
C='''4-20-ma-current-loop-explained 4-to-20-ma-signal-instrumentation 4-20-ma-signal 4-20-ma-current-loop capacitance-type-level-transmitter-calibration control-valve control-valve-working-principle what-is-control-valve types-of-control-valves control-valve-basics control-valve-parts dcs-controller-redundancy-types flow-meter-end-connections scada-vs-hmi what-is-hmi hmi-working-principle how-to-calibrate-a-temperature-transmitter temperature-transmitter-calibration accuracy-vs-precision instrument-resolution-accuracy-range accuracy-and-precision kirchhoffs-current-law kirchhoffs-voltage-law kirchhoffs-law kirchhoffs-laws ladder-logic-for-beginners positive-displacement-flow-meter scada-alarm-management scada-redundancy scada-server-redundancy scada-system-redundancy schmitt-trigger-hysteresis sil-verification-vs-sil-validation pressure-transmitter-working-principle what-is-pressure-transmitter pressure-transmitter thermocouple-working-principle what-is-thermocouple thermocouple thermocouple-types zener-barrier-vs-isolator zener-barrier-working-principle zener-barrier is-barrier-vs-isolator galvanic-isolator-vs-zener-barrier'''.split()
for s in C:
    d=get('wp/v2/posts?slug='+urllib.parse.quote(s)+'&_fields=id,link')
    print('SC',s,(d[0]['id'] if d else '-'))
for s in ['pressure-measurement','temperature-measurements','control-valves']:
    d=get('wp/v2/categories?slug='+s+'&_fields=id,link,count'); print('CAT',s,d)
for q in ['thermocouple','pressure transmitter','control valve','kirchhoff','zener barrier','hmi']:
    d=get('wp/v2/posts?search='+urllib.parse.quote(q)+'&search_columns=post_title&per_page=8&_fields=slug'); print('TS',q,'||',' ; '.join(x['slug'] for x in d))
