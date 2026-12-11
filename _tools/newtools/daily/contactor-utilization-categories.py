from tools_logic import CSS
import json
# Utilization categories and typical applications: Wikipedia "Utilization categories" and electricalclassroom.com
# (IEC 60947-4-1 contactors and motor starters, IEC 60947-5-1 control circuit devices, IEC 60947-3 switches).
# AC1 cos phi at least 0.95 from Schneider FAQ FA23926; AC3 starting current 5 to 8 x rated from electricalclassroom.
C=[
('AC1','IEC 60947 4 1','Contactor','Non inductive or slightly inductive loads, resistance furnaces, heaters'),
('AC2','IEC 60947 4 1','Contactor','Slip ring motors: starting, switching off'),
('AC3','IEC 60947 4 1','Contactor','Squirrel cage motors: starting, switching off motors during running'),
('AC3e','IEC 60947 4 1','Contactor','Squirrel cage high efficiency motors (IE3, IE4): starting, switching off during running'),
('AC4','IEC 60947 4 1','Contactor','Squirrel cage motors: starting, plugging, inching'),
('AC5a','IEC 60947 4 1','Contactor','Switching of electric discharge lamp controls'),
('AC5b','IEC 60947 4 1','Contactor','Switching of incandescent lamps'),
('AC6a','IEC 60947 4 1','Contactor','Switching of transformers'),
('AC6b','IEC 60947 4 1','Contactor','Switching of capacitor banks'),
('AC7a','IEC 60947 4 1','Contactor','Slightly inductive loads in household appliances, for example mixers'),
('AC7b','IEC 60947 4 1','Contactor','Motor loads in household appliances, for example fans and central vacuum'),
('AC8a','IEC 60947 4 1','Contactor','Hermetic refrigerant compressor motors with manual reset overload releases'),
('AC8b','IEC 60947 4 1','Contactor','Hermetic refrigerant compressor motors with automatic reset overload releases'),
('DC1','IEC 60947 4 1','Contactor','Non inductive or slightly inductive loads, resistance furnaces'),
('DC3','IEC 60947 4 1','Contactor','Shunt motors: starting, plugging, inching, dynamic braking'),
('DC5','IEC 60947 4 1','Contactor','Series motors: starting, plugging, inching, dynamic braking'),
('DC6','IEC 60947 4 1','Contactor','Switching of incandescent lamps'),
('AC12','IEC 60947 5 1','Control contact','Control of resistive loads and solid state loads with optocoupler isolation'),
('AC13','IEC 60947 5 1','Control contact','Control of solid state loads with transformer isolation'),
('AC14','IEC 60947 5 1','Control contact','Control of small electromagnetic loads'),
('AC15','IEC 60947 5 1','Control contact','Control of AC electromagnetic loads (contactor coils, solenoid valves)'),
('DC12','IEC 60947 5 1','Control contact','Control of resistive loads and solid state loads with optocoupler isolation'),
('DC13','IEC 60947 5 1','Control contact','Control of DC electromagnets (contactor coils, solenoid valves)'),
('DC14','IEC 60947 5 1','Control contact','Control of DC electromagnetic loads with economy resistors in the circuit'),
('AC20','IEC 60947 3','Switch','Connecting and disconnecting under no load conditions'),
('AC21','IEC 60947 3','Switch','Switching resistive loads, including moderate overloads'),
('AC22','IEC 60947 3','Switch','Switching mixed resistive and inductive loads, including moderate overloads'),
('AC23','IEC 60947 3','Switch','Switching motor loads or other highly inductive loads'),
('DC20','IEC 60947 3','Switch','Connecting and disconnecting under no load conditions'),
('DC21','IEC 60947 3','Switch','Switching resistive loads, including moderate overloads'),
('DC22','IEC 60947 3','Switch','Switching mixed resistive and inductive loads, including moderate overloads (for example shunt motors)'),
('DC23','IEC 60947 3','Switch','Switching highly inductive loads (for example series motors)')]
# load picker: (label, category, note)
L=[('Contactor','Electric heater or resistance furnace','AC1','Power factor at least 0.95, so making and breaking are easy. The AC1 current rating of a contactor is higher than its AC3 rating.'),
('Contactor','Squirrel cage motor, normal start and stop','AC3','The motor draws about 5 to 8 times its rated current at start, but the contactor only breaks the running current. Most pump, fan and conveyor starters are AC3.'),
('Contactor','High efficiency motor IE3 or IE4, normal start and stop','AC3e','Same duty as AC3, for high efficiency motors (IE3, IE4). Choose a contactor that lists an AC3e rating.'),
('Contactor','Squirrel cage motor with inching, plugging or reversing on the run','AC4','The contactor has to break the starting current, so breaking is far more severe than AC3. Use the AC4 rating from the maker, not the AC3 rating.'),
('Contactor','Slip ring (wound rotor) motor','AC2','Starting and switching off slip ring motors.'),
('Contactor','Discharge lamps (fluorescent, HID)','AC5a','Lamp control gear gives inrush and inductive loads; use the AC5a lighting rating.'),
('Contactor','Incandescent or halogen lamps, AC','AC5b','Cold filaments have a high inrush current.'),
('Contactor','Transformer primary','AC6a','Transformer magnetizing inrush on switching.'),
('Contactor','Capacitor bank (power factor correction)','AC6b','Very high making current peaks; capacitor duty contactors are often used.'),
('Contactor','Hermetic refrigerant compressor, manual reset overload','AC8a','For sealed refrigeration compressors.'),
('Contactor','Hermetic refrigerant compressor, automatic reset overload','AC8b','For sealed refrigeration compressors.'),
('Contactor','DC heater or resistive load','DC1','Non inductive or slightly inductive DC loads.'),
('Contactor','DC shunt motor','DC3','Starting, plugging, inching and dynamic braking of shunt motors.'),
('Contactor','DC series motor','DC5','Starting, plugging, inching and dynamic braking of series motors.'),
('Control contact','AC contactor coil or AC solenoid valve','AC15','The usual rating quoted for relay, push button and PLC relay output contacts switching AC coils.'),
('Control contact','DC contactor coil or DC solenoid valve','DC13','Breaking a DC coil is hard because the stored energy keeps the arc alive; the DC13 rating is given separately and is often much lower than the AC15 rating.'),
('Control contact','DC coil with economy resistor','DC14','DC electromagnetic loads with an economy resistor in the circuit.'),
('Control contact','PLC input, optocoupler or resistive signal, AC','AC12','Resistive and optocoupler isolated solid state loads.'),
('Control contact','PLC input, optocoupler or resistive signal, DC','DC12','Resistive and optocoupler isolated solid state loads.'),
('Control contact','Solid state load with transformer isolation','AC13','Solid state loads fed through an isolating transformer.'),
('Control contact','Small AC electromagnetic load','AC14','Small electromagnetic loads such as small relay coils.'),
('Switch','Isolator opened only with no load','AC20','Off load isolation only; never open it under load.'),
('Switch','Switch disconnector for resistive loads','AC21','Resistive loads, including moderate overloads.'),
('Switch','Switch disconnector for mixed loads','AC22','Mixed resistive and inductive loads, including moderate overloads.'),
('Switch','Local isolator or switch for a motor','AC23','Motor loads or other highly inductive loads. A motor local isolator that may be opened under load should be AC23.'),
('Switch','DC isolator, solar or battery, switched on load','DC21','Resistive DC loads, including moderate overloads.')]
CM={c[0]:c for c in C}
for l in L: assert l[2] in CM,l
OPTS=''
for g in ['Contactor','Control contact','Switch']:
    OPTS+='<optgroup label="%s">'%{'Contactor':'Contactor or motor starter (power)','Control contact':'Control circuit contact (relay, push button)','Switch':'Switch, isolator, switch disconnector'}[g]
    for i,l in enumerate(L):
        if l[0]==g: OPTS+='<option value="%d"%s>%s</option>'%(i,' selected' if l[2]=='AC3' else '',l[1])
    OPTS+='</optgroup>'
ROWS=''.join('<tr data-c="%s"><td><b>%s</b></td><td>%s</td><td>%s</td><td>%s</td></tr>'%(c[0],c[0],c[1],c[2],c[3]) for c in C)
DATA=json.dumps(dict(L=L,C=CM))

T=dict(sec='electrical-selection',slug='contactor-utilization-categories',short='IEC 60947 AC1, AC3, AC4, AC15, DC13, AC23 picker',
 title='Contactor Utilization Categories: AC1, AC3, AC4, AC15, DC13',
 desc='Free contactor utilization categories tool: pick a load to get the IEC 60947 category (AC1, AC3, AC4, AC15, DC13, AC23) with a full searchable table.',
 h1='Contactor Utilization Categories (AC1, AC3, DC13)',
 intro='Pick the load you want to switch and the tool gives the IEC 60947 utilization category your contactor, relay contact or switch must be rated for, with the reason and the standard part. The full table of contactor utilization categories below is searchable.',
 pills=['IEC 60947 4 1, 5 1 and 3','32 categories','Load picker','Searchable table'],
 test="document.getElementById('uc-cat').textContent==='AC3' && document.getElementById('uc-std').textContent==='IEC 60947 4 1' && document.querySelector('#uc-tab tr.pk td').textContent==='AC3'",
 css=CSS+'''
.ibuc .uc-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:12px}
.ibuc #uc-tab td:first-child,.ibuc #uc-tab td:nth-child(2){white-space:nowrap}
.ibuc #uc-tab{min-width:640px}
.ibuc #uc-tab td:nth-child(4){min-width:280px}
.ibuc #uc-tab tr.pk td{background:#d2efdc;font-weight:700}
.ibuc #uc-tab tbody tr{cursor:pointer}
.ibuc .uc-sc{max-height:460px;overflow:auto}
.ibuc .uc-sc thead th{position:sticky;top:0;z-index:1}''',
 tool='''<div class="tl-ex">Examples: <button type="button" data-l="1">Pump motor</button><button type="button" data-l="3">Inching hoist</button><button type="button" data-l="0">Heater</button><button type="button" data-l="14">AC coil</button><button type="button" data-l="15">DC solenoid</button><button type="button" data-l="24">Motor isolator</button></div>
<div class="uc-g"><div class="ibuc-field"><label for="uc-l">Load to be switched</label><select id="uc-l">'''+OPTS+'''</select></div></div>
<div class="ibuc-out"><div class="ibuc-o main"><span>Utilization category</span><b id="uc-cat"></b></div><div class="ibuc-o"><span>Standard</span><b id="uc-std"></b></div><div class="ibuc-o"><span>Device</span><b id="uc-dev"></b></div></div>
<div class="ibuc-out"><div class="ibuc-o"><span>Category covers</span><b id="uc-app"></b></div></div>
<div class="ibuc-steps-box"><b>How this result was found</b><ol id="uc-steps"></ol></div>
<div class="ibuc-field"><label for="uc-q">Search the table (category or load)</label><input type="text" id="uc-q" placeholder="for example AC3, capacitor, coil" autocomplete="off"></div>
<div class="ibuc-tw uc-sc"><table class="ibuc-t" id="uc-tab"><thead><tr><th>Category</th><th>Standard</th><th>Device</th><th>Typical application</th></tr></thead><tbody>'''+ROWS+'''</tbody></table></div>
<p class="tl-small">Category names are written here without the hyphen used in the standards (AC3 is AC 3 in IEC 60947). Always size the device from the maker's current rating for that category at your voltage.</p>''',
 how='''<h2>How Contactor Utilization Categories Work</h2>
<p>A contactor does not have one current rating. The same device can switch a large heater current but a much smaller motor current, because making and breaking a motor or a coil is far harder on the contacts than switching a resistance. IEC 60947 groups loads into utilization categories, and each rating on a datasheet is given for a category, a voltage and a duty.</p>
<p>Three parts of the standard are used in a panel. IEC 60947 4 1 covers contactors and motor starters (AC1 to AC8, DC1 to DC6). IEC 60947 5 1 covers control circuit devices such as relay contacts and push buttons (AC12 to AC15, DC12 to DC14). IEC 60947 3 covers switches, disconnectors and switch disconnectors (AC20 to AC23, DC20 to DC23).</p>
<div class="ibuc-tw"><table class="ibuc-t"><thead><tr><th>Category</th><th>Load</th><th>What makes it hard</th></tr></thead><tbody>
<tr><td>AC1</td><td>heaters, resistive loads</td><td>easy, power factor at least 0.95</td></tr>
<tr><td>AC3</td><td>squirrel cage motor, start and stop when running</td><td>makes about 5 to 8 times rated current at start, breaks only running current</td></tr>
<tr><td>AC4</td><td>squirrel cage motor, plugging and inching</td><td>must break the starting current</td></tr>
<tr><td>AC15</td><td>AC coils, solenoid valves</td><td>coil inrush when making</td></tr>
<tr><td>DC13</td><td>DC coils, solenoid valves</td><td>stored energy keeps the arc burning on breaking</td></tr>
<tr><td>AC23</td><td>motor switch or isolator</td><td>switching a highly inductive motor load</td></tr>
</tbody></table></div>
<div class="ibuc-fbox">Pick the device so that: rated current in the load's category &ge; load current<br>for example: AC3 rating &ge; motor full load current at the supply voltage</div>
<h3>Worked example</h3>
<p>A pump has a 3 phase squirrel cage motor, started direct on line and stopped while running. That is the AC3 duty in IEC 60947 4 1, and it is the default answer of the tool above. If the same motor is an IE3 or IE4 high efficiency motor, choose a contactor with an AC3e rating. If the starter is also used for inching or for reversing the motor while it is still turning, the duty becomes AC4 and the contactor must be chosen from its AC4 rating instead.</p>
<p>The coil of that contactor is switched by a PLC relay output or a push button. Those contacts need an AC15 rating for an AC coil, or a DC13 rating for a 24 V DC coil. A local isolator beside the pump that may be opened under load needs AC23.</p>
<div class="ibuc-key"><b>Key insight:</b> never size a motor contactor from its AC1 current. AC1 is the largest figure on the datasheet because a resistive load is the easiest to switch; using it for a motor will weld or burn the contacts.</div>
<h3>Tips for selection</h3>
<p>Read the rating for the exact category and for your supply voltage, because a datasheet lists each category and voltage separately. For the motor current itself use the <a href="https://www.instrumentationblog.in/calculators/electrical/">electrical calculators</a>, and size the upstream protection with the <a href="https://www.instrumentationblog.in/tools/electrical-selection/circuit-breaker-size-calculator/">circuit breaker size calculator</a> and the <a href="https://www.instrumentationblog.in/tools/electrical-selection/mcb-trip-curves-chart/">MCB trip curves chart</a>.</p>''',
 faq=[('What is AC3 utilization category?','AC3 in IEC 60947 4 1 is for squirrel cage motors: starting and switching off the motor while it is running. Most direct on line pump and fan starters are AC3 duty.'),
      ('What is the difference between AC1 and AC3?','AC1 is for resistive loads such as heaters with a power factor of at least 0.95. AC3 is for squirrel cage motors, which draw several times rated current at start, so the AC3 current rating of a contactor is lower than its AC1 rating.'),
      ('When do I need an AC4 rated contactor?',"When the motor is inched, plugged or reversed while running, so the contactor has to break the high starting current. Use the maker's AC4 rating for these duties."),
      ('What does AC15 mean on a relay?','AC15 in IEC 60947 5 1 is the rating for control contacts switching AC electromagnetic loads, such as contactor coils and solenoid valves.'),
      ('What is DC13?','DC13 in IEC 60947 5 1 is the rating for contacts switching DC electromagnets such as DC coils and solenoid valves. It is lower than the AC15 rating because a DC arc is harder to break.')],
 ymal=('dol-vs-star-delta-starter-which-to-use','DOL vs Star Delta Starter: Which to Use'),
 js=r'''(function(){var $=function(i){return document.getElementById(i)},D='''+DATA+r''',cur='';
function show(){var l=D.L[+$('uc-l').value],c=D.C[l[2]];cur=c[0];
 $('uc-cat').textContent=c[0];$('uc-std').textContent=c[1];$('uc-dev').textContent=c[2];$('uc-app').textContent=c[3];
 var st=['Load: '+l[1].charAt(0).toLowerCase()+l[1].slice(1),'Device type: '+c[2].toLowerCase()+', covered by '+c[1],'The category in '+c[1]+' for this load is '+c[0]+': '+c[3].charAt(0).toLowerCase()+c[3].slice(1),l[3],'Choose a device whose '+c[0]+' current rating at your voltage is at least the load current'];
 $('uc-steps').innerHTML=st.map(function(x){return '<li>'+x+'</li>'}).join('');mark()}
function mark(){var q=$('uc-q').value.trim().toLowerCase();
 [].forEach.call($('uc-tab').tBodies[0].rows,function(r){var c=r.getAttribute('data-c');r.className=c===cur?'pk':'';r.style.display=(!q||r.textContent.toLowerCase().indexOf(q)>=0)?'':'none'});
 var pk=document.querySelector('#uc-tab tr.pk'),bx=document.querySelector('#tl-app .uc-sc');if(pk&&bx&&!q)bx.scrollTop=Math.max(0,pk.offsetTop-120)}
$('uc-l').addEventListener('change',show);$('uc-q').addEventListener('input',mark);
[].forEach.call(document.querySelectorAll('#tl-app .tl-ex button'),function(b){b.addEventListener('click',function(){$('uc-l').value=b.getAttribute('data-l');show()})});
$('uc-tab').addEventListener('click',function(e){var tr=e.target.closest('tr');if(!tr)return;var c=tr.getAttribute('data-c');for(var i=0;i<D.L.length;i++)if(D.L[i][2]===c){$('uc-l').value=i;show();return}cur=c;mark()});
show();})();''')
