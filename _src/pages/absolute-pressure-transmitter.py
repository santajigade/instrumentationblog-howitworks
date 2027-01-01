PAGE = dict(
    slug="absolute-pressure-transmitter", grp="Pressure", name="Absolute Pressure Transmitter", kw="How an Absolute Pressure Transmitter Works",
    title="How an Absolute Pressure Transmitter Works: Animated Diagram",
    desc="How an absolute pressure transmitter works, animated: a sealed vacuum reference behind the diaphragm, so weather and altitude do not shift the reading.",
    h1="How an Absolute Pressure Transmitter Works",
    hero="Change the process pressure and the local atmospheric pressure. Watch the sensing diaphragm bend against a sealed vacuum and compare the absolute reading with what a gauge transmitter would show.",
    quick="An absolute pressure transmitter measures pressure against a perfect vacuum. Behind its sensing diaphragm is a sealed chamber pumped to a high vacuum, so the output depends only on process pressure and not on the atmosphere around it.",
    intro=["A gauge transmitter compares process pressure with the air around it, so its reading moves with weather and altitude. An absolute transmitter compares process pressure with a sealed vacuum, so zero on its scale is a perfect vacuum.",
           "This matters wherever the process runs near or below atmospheric pressure. Vacuum columns, condensers and gas density corrections all need a reading that does not drift when the barometer changes.",
           "Inside, the sensor is the same kind used in gauge and differential transmitters, either a strain gauge bridge or a capacitive cell. The only real difference is the sealed reference chamber on one side of the diaphragm."],
    sliders=[("p", "Process absolute pressure", 0, 200, 60, 0.5, 1, "kPa abs"), ("pa", "Local atmospheric pressure", 70, 105, 101.3, 0.1, 1, "kPa")],
    outs=[("abs", "Absolute pressure sensed (reference ≈ 0)"), ("g", "Same pressure as a gauge reading: P abs − P atm"), ("ma", "Output on a 0 to 200 kPa abs range")],
    legend=["Process connection", "Isolating diaphragm and oil fill", "Sensing diaphragm with strain gauge bridge", "Sealed vacuum reference chamber", "Electronics: bridge signal to 4 to 20 mA", "Pressure scale: perfect vacuum, atmosphere and process"],
    steps=["Process pressure enters the port and pushes on the thin isolating diaphragm.",
           "The fill oil behind the isolating diaphragm passes this pressure to the sensing diaphragm.",
           "The other side of the sensing diaphragm faces a chamber that was pumped to a high vacuum and sealed during manufacture, so the reference is almost zero absolute.",
           "The diaphragm bends in proportion to process pressure minus almost nothing, which is the absolute pressure, and the strain gauge bridge (or capacitance) changes with it.",
           "The electronics linearise and temperature correct the signal and scale it to 4 to 20 mA or a digital value in kPa abs, bar abs or mmHg abs."],
    formula=["P abs = P gauge + P atm",
             "Diaphragm force ∝ P process − P reference, with P reference ≈ 0, so the cell reads P abs",
             "Output mA = 4 + 16 × (P abs − LRV) ÷ (URV − LRV)",
             "Standard atmosphere at sea level is 101.325 kPa; it falls with altitude and changes with weather",
             "Example: 60 kPa abs on a 0 to 200 kPa abs range gives 4 + 16 × 60 ÷ 200 = 8.80 mA; with P atm 101.3 kPa a gauge unit would read 60 − 101.3 = −41.3 kPa"],
    parts=[("Process connection", "Threaded or flanged port that brings process pressure to the cell"),
           ("Isolating diaphragm", "Thin metal diaphragm that touches the process and passes pressure to the fill oil"),
           ("Sensing diaphragm", "Silicon or metal diaphragm carrying a strain gauge bridge, or the moving plate of a capacitive cell"),
           ("Sealed vacuum reference", "Chamber evacuated and sealed at the factory; it replaces the vent used in a gauge transmitter"),
           ("Electronics", "Excites the bridge, corrects for temperature and linearity and drives the 4 to 20 mA output")],
    uses=[("Vacuum distillation", "Column top pressure in kPa abs or mmHg abs, where a small error changes boiling points."),
          ("Turbine condenser vacuum", "Condenser back pressure measured independent of the weather."),
          ("Gas flow compensation", "Gas density needs absolute pressure for the pressure and temperature correction of flow."),
          ("Barometric measurement", "Weather stations and altitude corrections use an absolute cell open to air.")],
    pros=["Reading does not change with weather or altitude", "Natural choice for vacuum and low pressure service", "Gives the absolute pressure needed directly for gas law and density calculations"],
    cons=["Calibration at low pressure needs a vacuum pump and an absolute reference standard", "If the sealed reference loses vacuum the zero shifts and the sensor module has to be replaced", "For high pressure service a gauge unit is often simpler, since the atmospheric part is a small fraction"],
    tips=["An absolute transmitter open to air must read the local barometric pressure, not zero; check it against a barometer.",
          "Never do a zero trim with the port open to air on an absolute unit; use a lower sensor trim at a known absolute pressure instead.",
          "On vacuum service make the impulse line and fittings leak tight, because any air leak raises the reading.",
          "State units clearly on drawings and the DCS tag as kPa abs or bar abs to avoid confusion with gauge values."],
    faq=[("What does an absolute pressure transmitter read when open to air?", "It reads the local atmospheric pressure, about 101.3 kPa abs at sea level and less at higher altitude. A gauge transmitter open to air reads zero."),
         ("What is the difference between absolute and gauge pressure?", "Absolute pressure is measured from a perfect vacuum. Gauge pressure is measured from the local atmosphere, so P abs = P gauge + P atm."),
         ("Can an absolute transmitter measure vacuum?", "Yes, and it is usually the best choice. The reading goes toward zero as the vacuum improves and is not affected by changes in atmospheric pressure."),
         ("Can I use a gauge transmitter and add atmospheric pressure?", "You can add a fixed value, but the real atmosphere changes with weather by a few kPa. For vacuum and precise gas density work that error is too large, so an absolute unit is used.")],
    cal=[("pressure/absolute-gauge-vacuum-pressure-calculator", "Absolute, Gauge and Vacuum Pressure Calculator"), ("pressure/atmospheric-pressure-at-altitude-calculator", "Atmospheric Pressure at Altitude Calculator"), ("pressure/pressure-transmitter-turndown-calculator", "Pressure Transmitter Turndown Calculator")],
    glo=[("absolute-pressure", "Absolute Pressure"), ("gauge-pressure", "Gauge Pressure"), ("vacuum", "Vacuum"), ("atmospheric-pressure", "Atmospheric Pressure")],
    cmp=[],
    tool=[("tools/practice-tests/pressure-transmitter-mcq-test", "Pressure Transmitter MCQ Test"), ("tools/troubleshooting/pressure-transmitter-fault-finder", "Pressure Transmitter Fault Finder")],
    blog=("absolute-pressure-transmitter-working-principle", "Absolute pressure transmitter working principle"))

SCENE = r"""
var mol=[],oil=[],ds=-1;for(var i=0;i<60;i++)mol.push([40+Math.random()*100,Math.random()*40,(Math.random()-.5)*160,(Math.random()-.5)*160]);for(var i=0;i<30;i++)oil.push([Math.random(),Math.random(),Math.random()*6.28]);
function upd(){o('abs',m(P.p,1)+' kPa abs');var g=P.p-P.pa;o('g',m(g,1)+' kPa'+(g<0?' (vacuum of '+m(-g,1)+' kPa)':''));o('ma',m(4+16*P.p/200,2)+' mA');}
function step(dt){var t=P.p/200;if(ds<0)ds=t;ds+=(t-ds)*Math.min(1,dt*4);var sp=0.4+P.p/200;
for(var i=0;i<mol.length;i++){var q=mol[i];q[0]+=q[2]*dt*sp;q[1]+=q[3]*dt*sp;if(q[0]<0){q[0]=0;q[2]=-q[2];}if(q[0]>140){q[0]=140;q[2]=-q[2];}if(q[1]<0){q[1]=0;q[3]=-q[3];}if(q[1]>44){q[1]=44;q[3]=-q[3];}}}
function draw(){var cx=170,b=20*ds+0.6*Math.sin(T*6),n=Math.round(mol.length*P.p/200);
L('Diaphragm movement exaggerated',20,22,11,'#5b6576','left');
rc(70,44,200,246,'#cbd5e1','#475569',10);
rc(95,58,150,62,'#0f172a',null,6);L('Sealed vacuum',cx,74,12,'#e2e8f0','center',1);L('reference ≈ 0 kPa abs',cx,92,11,'#94a3b8','center');
rc(95,120,150,70,'rgba(253,230,138,0.9)');
for(var i=0;i<oil.length;i++){var q=oil[i],x=100+140*q[0]+3*Math.sin(T*2+q[2]),y=150+34*((q[1]+T*0.15)%1);ci(x,y,1.8,'rgba(161,98,7,0.7)');}
C.fillStyle='#cbd5e1';C.beginPath();C.moveTo(95,120);C.quadraticCurveTo(cx,120-2*b,245,120);C.lineTo(245,112);C.lineTo(95,112);C.closePath();C.fill();
C.strokeStyle='#1a2333';C.lineWidth=3;C.beginPath();C.moveTo(95,120);C.quadraticCurveTo(cx,120-2*b,245,120);C.stroke();
for(var k=0;k<4;k++){var u=0.2+k*0.2,xx=95+150*u,yy=120-2*b*2*u*(1-u);rc(xx-6,yy-2,12,4,k%2?'#2563eb':'#dc2626');}
C.strokeStyle='#475569';C.lineWidth=2.5;C.beginPath();for(var x=95;x<=245;x+=2){var y=194-2.5*Math.sin((x-95)/7)-6*ds*Math.sin((x-95)/150*Math.PI)-0.5*Math.sin(T*5);if(x==95)C.moveTo(x,y);else C.lineTo(x,y);}C.stroke();
rc(95,200,150,56,'#e0f2fe');for(var i=0;i<n;i++){var q=mol[i];ci(100+q[0],206+q[1],2.6,'#0e7490');}
rc(150,256,40,52,'#e0f2fe','#475569');rc(140,290,60,14,'#94a3b8');ar(170,350,170,314,'#0e7490',3);L('Process',210,336,12,'#0e7490','left',1);
C.setLineDash([4,6]);C.lineDashOffset=-T*30;ln(235,118,300,118,'#f59e0b',2,[4,6]);ln(300,118,300,96,'#f59e0b',2,[4,6]);C.setLineDash([]);C.lineDashOffset=0;
rc(300,44,170,110,'#1a2333',null,10);L('Electronics',314,60,11,'#cbd5e1','left',1);L(m(P.p,1)+' kPa abs',456,88,15,'#fde68a','right',1);L(m(4+16*P.p/200,2)+' mA',456,116,16,'#4ade80','right',1);L('range 0 to 200 kPa abs',314,140,11,'#94a3b8','left');
rc(300,186,170,94,'#f8fafc','#cbd5e1',8);L('A vented gauge cell',385,202,11,'#5b6576','center',1);L('would read',385,218,11,'#5b6576','center');var g=P.p-P.pa;L(m(g,1)+' kPa g',385,244,16,g<0?'#b91c1c':'#1a2333','center',1);L('and shift with the weather',385,266,11,'#5b6576','center');
var sx=492,sy0=300,sy1=60,SY=function(v){return sy0-(sy0-sy1)*v/200;};rc(sx,sy1,16,sy0-sy1,'#e2e8f0','#94a3b8');
var yp=SY(P.p);rc(sx,yp,16,sy0-yp,'rgba(14,116,144,0.7)');
ln(sx-6,sy0,sx+22,sy0,'#1a2333',2);L('0 perfect vacuum',sx+26,sy0,11,'#1a2333','left',1);
var ya=SY(P.pa);ln(sx-6,ya,sx+22,ya,'#1e63b8',2,[4,3]);L('Atmosphere '+m(P.pa,1),sx+26,ya+(Math.abs(ya-yp)<14?(ya>yp?8:-8):0),11,'#1e63b8','left',1);
var pl=1+0.2*Math.sin(T*6);ar(sx+56,yp,sx+20,yp,'#0e7490',2*pl);L('Process '+m(P.p,1),sx+26,yp+(Math.abs(ya-yp)<14?(yp>=ya?8:-8):0)+(Math.abs(ya-yp)<14?0:-12),11,'#0e7490','left',1);
L('200 kPa abs',sx+26,sy1,11,'#5b6576','left');
mk(1,128,300);mk(2,60,196);mk(3,262,120);mk(4,82,62);mk(5,478,52);mk(6,sx+8,sy0+18);}
"""
