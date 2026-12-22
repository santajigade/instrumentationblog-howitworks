PAGE = dict(
    slug="paramagnetic-oxygen-analyzer", grp="Analytical", name="Paramagnetic Oxygen Analyzer", kw="How a Paramagnetic Oxygen Analyzer Works",
    title="How a Paramagnetic Oxygen Analyzer Works: Animated Diagram",
    desc="How a paramagnetic oxygen analyzer works, animated: O2 is pulled into a magnetic field, turns a dumbbell, and a feedback coil current gives the O2 reading.",
    h1="How a Paramagnetic Oxygen Analyzer Works",
    hero="Change the oxygen content of the sample and the sample pressure. Watch oxygen molecules crowd into the strong magnetic field, the dumbbell try to turn and the feedback current pull it back, and see how pressure changes the reading.",
    quick="Oxygen is strongly attracted by a magnetic field while most other gases are not. In a dumbbell analyser the oxygen pushes two nitrogen filled glass spheres out of a non uniform field, and the current needed in a feedback coil to hold the dumbbell still is proportional to the oxygen partial pressure.",
    intro=["Oxygen is one of very few common gases that is paramagnetic, which means its molecules are drawn into a magnetic field. Nitrogen, carbon dioxide, argon and most hydrocarbons are weakly diamagnetic and are pushed out very slightly, so the effect is almost specific to oxygen.",
           "The paramagnetic analyser turns this property into a force on a tiny dumbbell hanging in a magnetic field. Because the force depends on the number of oxygen molecules in the cell, the analyser measures oxygen partial pressure directly, from trace levels up to 100 % O2.",
           "It is an extractive analyser, so the sample is filtered, cooled and dried before it enters the measuring cell. It is widely used for oxygen purity, inert gas blanketing and dry flue gas checks where a linear and stable reading is needed."],
    sliders=[("o2", "Oxygen in the sample", 0, 25, 21, 0.1, 1, "% O2"), ("p", "Sample pressure in the cell", 80, 120, 101.3, 0.1, 1, "kPa abs")],
    outs=[("pp", "Oxygen partial pressure p O2"), ("ind", "Reading (calibrated at 101.3 kPa, no pressure compensation)"), ("err", "Error caused by pressure"), ("ma", "Output on a 0 to 25 % range")],
    legend=["Magnet pole pieces giving a strong, non uniform field", "Nitrogen filled glass spheres of the dumbbell", "Mirror on the taut band suspension", "Light source", "Twin photocells", "Feedback coil on the dumbbell", "Amplifier and output", "Oxygen molecules drawn into the strong field"],
    steps=["The dried sample flows through a small cell that holds a dumbbell of two nitrogen filled glass spheres between shaped magnet pole pieces.",
           "Oxygen molecules are drawn into the strongest part of the field around the spheres and push the spheres out, producing a turning force on the dumbbell.",
           "A light beam reflects off a mirror on the dumbbell onto twin photocells; any rotation makes one cell brighter than the other.",
           "The amplifier drives a current through a coil on the dumbbell, and its magnetic force turns the dumbbell back to the null position.",
           "The coil current needed to hold the null is proportional to the oxygen partial pressure and is shown as % O2 and sent out as 4 to 20 mA."],
    formula=["Reading ∝ p O2, with p O2 = (O2 % ÷ 100) × P sample",
             "Force on each sphere: F ∝ (χ gas − χ sphere) × V × H × dH ÷ dx, where χ is the volume magnetic susceptibility and H the field strength",
             "Oxygen susceptibility follows Curie's law, χ ∝ p ÷ T, so the measuring cell is held at a constant temperature",
             "Without pressure compensation: O2 shown = O2 actual × P sample ÷ P calibration",
             "Example: 21.0 % O2 at 101.3 kPa: p O2 = 0.21 × 101.3 = 21.27 kPa, the analyser shows 21.0 % and sends 4 + 16 × 21.0 ÷ 25 = 17.44 mA on a 0 to 25 % range"],
    parts=[("Magnet and pole pieces", "Permanent magnet with wedge shaped poles that make a strong field with a steep gradient around the spheres"),
           ("Dumbbell", "Two small hollow glass spheres filled with nitrogen, joined by a light bar"),
           ("Taut band suspension and mirror", "Thin metal band that lets the dumbbell rotate and carries a small mirror"),
           ("Optical detector", "Light source and twin photocells that sense the smallest rotation"),
           ("Feedback coil and amplifier", "Coil wound on the dumbbell, driven to hold it at null; its current is the measurement")],
    uses=[("Oxygen purity", "Checking oxygen product from air separation and oxygen generators."),
          ("Inert gas blanketing", "Confirming low oxygen in nitrogen blanketed tanks, silos and reactors."),
          ("Dry flue gas analysis", "Extractive combustion checks and emission oxygen correction after sample conditioning."),
          ("Fermentation off gas", "Measuring oxygen uptake in bioreactor exhaust gas.")],
    pros=["Linear response from trace levels to 100 % O2", "No consumable sensing element, so drift is low", "Nearly specific to oxygen, with only a few paramagnetic gases interfering"],
    cons=["Sensitive to vibration, shock and mounting angle", "Needs a clean, dry and particle free sample", "Reading depends on sample pressure, and nitric oxide and nitrogen dioxide add a positive error"],
    tips=["Zero with pure nitrogen and span with dry instrument air at 20.95 % O2, or with a certified gas near the normal reading.",
          "Vent the cell to a stable pressure or use an analyser with pressure compensation; the reading changes in proportion to cell pressure.",
          "Mount the analyser level and away from pumps and compressors, because vibration moves the dumbbell and causes a noisy reading.",
          "Keep the sample flow steady and above its dew point until it is dried; liquid in the cell can damage the dumbbell."],
    faq=[("Why is oxygen paramagnetic?", "The oxygen molecule has two unpaired electrons, which give it a magnetic moment. A magnetic field lines up these moments and pulls the molecule into the strongest part of the field."),
         ("What gases interfere with a paramagnetic O2 analyser?", "Nitric oxide and nitrogen dioxide are also paramagnetic and read as extra oxygen. Other gases have small diamagnetic effects that cause minor offsets, which can be corrected if the background gas is known."),
         ("How is it different from a zirconia analyser?", "A zirconia probe measures oxygen in situ in hot wet flue gas with a heated ceramic cell. A paramagnetic analyser works on a cooled, dried sample and suits oxygen purity and high oxygen ranges."),
         ("Why does sample pressure matter?", "The analyser responds to the number of oxygen molecules, which is the partial pressure. If the cell pressure rises by 10 %, the reading rises by about 10 % unless the analyser compensates for pressure.")],
    cal=[("analytical/emission-oxygen-correction-calculator", "Emission Oxygen Correction Calculator"), ("analytical/excess-air-calculator", "Excess Air Calculator"), ("analytical/span-gas-dilution-calculator", "Span Gas Dilution Calculator")],
    glo=[("zirconia-oxygen-sensor", "Zirconia Oxygen Sensor"), ("emission-oxygen-correction", "Emission Oxygen Correction"), ("analyser-shelter", "Analyser Shelter")],
    cmp=[],
    tool=[("tools/practice-tests/process-analyser-quiz", "Process Analyser Quiz")],
    blog=("paramagnetic-oxygen-analyzer-working", "Paramagnetic oxygen analyzer working"))

SCENE = r"""
var PCAL=101.3,th=0,I=null,mol=[],hist=[],ht=0,CX=190,CY=170,AR=70;
for(var i=0;i<70;i++)mol.push({x:Math.random(),y:Math.random(),a:Math.random()*6.28,r:24+Math.random()*20,w:0.8+Math.random()*1.4,s:i%2});
function pO2(){return P.o2/100*P.p;}
function ind(){return P.o2*P.p/PCAL;}
function upd(){var e=ind()-P.o2;o('pp',m(pO2(),2)+' kPa');o('ind',m(ind(),1)+' % O2');o('err',Math.abs(e)<0.05?'0.0 % O2':(e>0?'+':'')+m(e,1)+' % O2'+(e>0?', reads high':', reads low'));o('ma',m(4+16*clamp(ind()/25,0,1),2)+' mA'+(ind()>25?' (over range)':''));}
function step(dt){var tg=-pO2()/PCAL;if(I===null)I=-tg;var tt=0.6*(tg+I);th+=(tt-th)*Math.min(1,dt*4);I+=-th*6*dt;
ht+=dt;if(ht>0.1){ht=0;hist.push(I*100);if(hist.length>100)hist.shift();}
mol.forEach(function(q){q.a+=q.w*dt*2;q.x+=Math.cos(q.a*1.3)*dt*0.05;q.y+=Math.sin(q.a)*dt*0.05;q.x=(q.x+1)%1;q.y=(q.y+1)%1;});}
function draw(){var nO=Math.round(70*P.o2/100*1.6),g=0.5+0.5*Math.sin(T*6),dth=clamp(th*3,-0.25,0.25)+0.01*Math.sin(T*7);
L('Rotation and molecules drawn larger than real',20,22,11,'#5b6576','left');
rc(40,60,300,220,'#f1f5f9','#475569',10);L('Measuring cell',336,50,11,'#5b6576','right',1);
ar(70,34,70,60,'#1a2333',2);L('Sample in',78,42,11,'#334155','left',1);ar(340,262,366,262,'#1a2333',2);L('out',344,248,11,'#334155','left',1);
mol.forEach(function(q,i){var isO=i<nO,x,y;if(isO)return;if(isO){var sx=q.s?260:120;x=sx+q.r*Math.cos(q.a);y=CY+q.r*0.7*Math.sin(q.a);}else{x=52+q.x*276;y=72+q.y*196;}
ci(x-2.5,y,3,'#cbd5e1');ci(x+2.5,y,3,'#cbd5e1');});
[120,260].forEach(function(sx){C.fillStyle='#b91c1c';C.beginPath();C.moveTo(sx-22,82);C.lineTo(sx+22,82);C.lineTo(sx+6,138);C.lineTo(sx-6,138);C.closePath();C.fill();
C.fillStyle='#1e3a8a';C.beginPath();C.moveTo(sx-22,262);C.lineTo(sx+22,262);C.lineTo(sx+6,202);C.lineTo(sx-6,202);C.closePath();C.fill();L('N',sx,98,11,'#fff','center',1);L('S',sx,246,11,'#fff','center',1);});
mol.forEach(function(q,i){var isO=i<nO,x,y;if(!isO)return;if(isO){var sx=q.s?260:120;x=sx+q.r*Math.cos(q.a);y=CY+q.r*0.7*Math.sin(q.a);}else{x=52+q.x*276;y=72+q.y*196;}
if(isO){ci(x-2.5,y,3,'#1e63b8');ci(x+2.5,y,3,'#1e63b8');}else{ci(x-2.5,y,3,'#cbd5e1');ci(x+2.5,y,3,'#cbd5e1');}});
var cs=Math.cos(dth),sn=Math.sin(dth),ax=CX-AR*cs,ay=CY-AR*sn,bx=CX+AR*cs,by=CY+AR*sn;
ln(ax,ay,bx,by,'#64748b',3);ci(ax,ay,14,'rgba(226,232,240,0.9)','#334155',2);ci(bx,by,14,'rgba(226,232,240,0.9)','#334155',2);L('N2',ax,ay,10,'#334155','center',1);L('N2',bx,by,10,'#334155','center',1);
[-1,1].forEach(function(sg){for(var k=0;k<4;k++){var d=sg*(26+k*5);C.strokeStyle='#a8620a';C.lineWidth=1.5;C.beginPath();C.ellipse(CX+d*cs,CY+d*sn,2.5,7,dth,0,Math.PI*2);C.stroke();}});
C.save();C.translate(CX,CY);C.rotate(dth);rc(-3,-11,6,22,'#e2e8f0','#334155',1);C.restore();
var sx2=235+dth*220;C.strokeStyle='rgba(234,179,8,'+(0.55+0.35*g)+')';C.lineWidth=2;C.beginPath();C.moveTo(150,306);C.lineTo(CX,CY+11);C.lineTo(sx2,306);C.stroke();
rc(136,306,28,14,'#fde047','#a8620a',3);rc(220,306,14,14,'#334155');rc(236,306,14,14,'#334155');ci(sx2,306,4,'#fde047');
L('Lamp',150,334,11,'#334155','center',1);L('Photocells',235,334,11,'#334155','center',1);
ln(250,313,420,313,'#334155',1.5);ln(420,313,420,180,'#334155',1.5);ln(CX,159,CX,36,'#a8620a',1.5);ln(CX,36,420,36,'#a8620a',1.5);ln(420,36,420,60,'#a8620a',1.5);
C.setLineDash([3,7]);C.lineDashOffset=-T*25;ln(CX,36,420,36,'#a8620a',2,[3,7]);C.setLineDash([]);C.lineDashOffset=0;
var shown=I*100;rc(400,60,220,120,'#1a2333',null,8);L('Amplifier',510,74,11,'#cbd5e1','center',1);L(m(shown,1)+' % O2',510,102,18,'#fbbf24','center',1);
L('Coil current holds the null',510,128,11,'#cbd5e1','center');L(m(4+16*clamp(shown/25,0,1),2)+' mA out',510,152,13,'#fff','center',1);ci(604,74,4,'rgba(34,197,94,'+(0.4+0.6*g)+')');
var gx0=420,gx1=620,gy0=212,gy1=300,Y=function(v){return gy1-clamp(v,0,30)/30*(gy1-gy0);};rc(gx0,gy0,gx1-gx0,gy1-gy0,'#f8fafc','#e2e8f0');
L('Reading, last 10 s',gx0,gy0-10,11,'#5b6576','left',1);L('30 %',gx0-4,gy0+4,11,'#5b6576','right');L('0',gx0-4,gy1,11,'#5b6576','right');
C.strokeStyle='#b02a52';C.lineWidth=2;C.beginPath();hist.forEach(function(v,i){var x=gx1-(hist.length-1-i)*2,y=Y(v);if(i)C.lineTo(x,y);else C.moveTo(x,y);});C.stroke();ci(gx1,Y(shown),4+g,'#b02a52','#fff',2);
mk(1,80,110);mk(2,bx+28,by);mk(3,CX+22,CY-24);mk(4,120,313);mk(5,264,313);mk(6,CX-30,CY+26);mk(7,606,166);mk(8,58,CY);}
"""
