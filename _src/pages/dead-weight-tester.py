PAGE = dict(
    slug="dead-weight-tester", grp="Pressure", name="Dead Weight Tester", kw="How a Dead Weight Tester Works",
    title="How a Dead Weight Tester Works: Animated Diagram and Formula",
    desc="How a dead weight tester works, animated: known weights on a floating piston make an exact pressure, P = m × g ÷ A, to calibrate a gauge under test.",
    h1="How a Dead Weight Tester Works",
    hero="Change the mass on the piston, the piston area and the local gravity. Watch the weights spin on the floating piston and the gauge under test settle at the pressure the weights create.",
    quick="A dead weight tester makes a known pressure by loading calibrated weights on a piston of known area. When the piston floats, the oil pressure equals the weight force divided by the piston area, P = m × g ÷ A, and that pressure is applied to the gauge under test.",
    intro=["The dead weight tester, also called a pressure balance or piston gauge, is the primary standard for pressure calibration in most instrument workshops. It does not measure pressure with a sensor; it creates pressure from mass, gravity and area, which are all traceable quantities.",
           "A vertical piston fits a cylinder with a very small clearance. Weights are stacked on the piston, oil is pumped in with a screw press until the piston lifts and floats, and at that point the oil pressure balances the load exactly.",
           "The same oil pressure reaches the gauge or transmitter connected to the second port. Comparing its reading with the calculated pressure at several test points gives the calibration error of the instrument."],
    sliders=[("mk", "Mass on the piston (weights + piston)", 1, 50, 10, 0.5, 1, "kg"), ("ar", "Piston effective area", 0.1, 2, 1, 0.05, 2, "cm²"), ("g", "Local gravity", 9.76, 9.84, 9.785, 0.001, 3, "m/s²")],
    outs=[("f", "Weight force F = m × g"), ("p", "Generated pressure"), ("kp", "Same pressure in kPa"), ("sg", "Value if standard gravity 9.80665 were used")],
    legend=["Calibrated weights on the piston", "Piston and cylinder", "Float mark: piston floating mid stroke", "Oil reservoir", "Screw press with handwheel", "Gauge under test", "Oil line joining all parts"],
    steps=["Connect the gauge under test to the test port and open the reservoir valve to fill the system with oil without air.",
           "Load the weights that give the first test point and close the reservoir valve.",
           "Turn the screw press handwheel to push oil into the system until the piston and weights lift off their stop.",
           "Bring the piston to the float mark and spin the weights gently so friction between piston and cylinder does not hold any load.",
           "Read the gauge, record the error against the calculated pressure, and repeat for each test point rising and falling."],
    formula=["P = m × g ÷ A, with m in kg, g in m/s² and A in m², giving P in Pa (1 bar = 100 000 Pa)",
             "Force: F = m × g; 1 cm² = 0.0001 m²",
             "Air buoyancy correction: P = m × g × (1 − ρ air ÷ ρ weights) ÷ A; certificates also correct area for temperature",
             "Using standard gravity 9.80665 m/s² instead of local gravity shifts every point by the same percentage",
             "Example: 10 kg on 1 cm² with g = 9.785: F = 97.85 N, P = 97.85 ÷ 0.0001 = 978 500 Pa = 9.785 bar; with standard gravity it would be 9.807 bar, 0.22 % high"],
    parts=[("Piston and cylinder", "Precision lapped pair with a known effective area and a very small oil film clearance"),
           ("Weights", "Calibrated masses, usually marked with the pressure they give at a stated gravity"),
           ("Screw press", "Hand driven plunger that raises system pressure and adjusts the piston float height"),
           ("Oil reservoir and valve", "Supplies oil to prime the system and is closed during the test"),
           ("Test port", "Connection for the gauge or transmitter under test, with adapters for the thread size")],
    uses=[("Pressure gauge calibration", "Workshop calibration of bourdon tube gauges at several points."),
          ("Transmitter calibration", "Primary reference for pressure transmitters and pressure switches."),
          ("Reference standard", "Calibrating digital pressure calibrators used in the field."),
          ("Laboratory work", "Accredited pressure laboratories use pressure balances as their reference.")],
    pros=["Very accurate and stable; pressure comes from mass and area, not a sensor", "No electrical supply needed", "Long term stability with little drift between recalibrations"],
    cons=["Must be level and corrected for local gravity and temperature", "Slow; each test point needs weights to be changed", "Heavy and not convenient for field work"],
    tips=["Find the local gravity of your workshop and use it, or use weights marked for that gravity; the error is the same percentage at every point.",
          "Level the tester with its spirit level before starting; a tilted piston gives friction and error.",
          "Spin the weights at every reading and keep the piston near the float mark, not touching the top or bottom stop.",
          "Keep the gauge under test at the same height as the piston reference level, or correct for the oil head."],
    faq=[("Why do we spin the weights?", "Spinning keeps an oil film all around the piston so friction does not carry part of the load. The piston then floats freely and the pressure equals the weight force divided by the area."),
         ("Why does local gravity matter?", "The weight force is mass times gravity, and gravity changes with latitude and height. Using the wrong gravity shifts every reading by the same small percentage."),
         ("What oil is used?", "A clean mineral or synthetic oil chosen by the maker for the pressure range. Gauges for oxygen service must never be tested with oil; use a gas or water based tester."),
         ("What is the effective area?", "It is the area that, multiplied by the pressure, equals the load supported. It lies between the piston and the cylinder bore areas and is stated on the calibration certificate.")],
    cal=[("calibration/deadweight-tester-calculator", "Deadweight Tester Calculator"), ("calibration/local-gravity-calculator", "Local Gravity Calculator"), ("calibration/calibration-error-calculator", "Calibration Error Calculator")],
    glo=[("deadweight-tester", "Deadweight Tester"), ("traceability", "Traceability"), ("calibration", "Calibration")],
    cmp=[],
    tool=[("tools/practice-tests/calibration-quiz", "Calibration Quiz")],
    blog=("dead-weight-pressure-tester", "Dead weight pressure tester"))

SCENE = r"""
var RG=[1,1.6,2.5,4,6,10,16,25,40,60,100,160,250,400,600],pd=0;
function pb(){return P.mk*P.g/(P.ar*1e-4)/1e5;}
function rng(p){for(var i=0;i<RG.length;i++)if(RG[i]>=p/0.8)return RG[i];return 600;}
function upd(){var p=pb();o('f',m(P.mk*P.g,2)+' N');o('p',m(p,3)+' bar');o('kp',m(p*100,1)+' kPa');var s=P.mk*9.80665/(P.ar*1e-4)/1e5;o('sg',m(s,3)+' bar ('+(s>=p?'+':'−')+m(Math.abs(s/p-1)*100,2)+' %)');}
function step(dt){pd+=(pb()-pd)*Math.min(1,dt/0.8);}
function draw(){var p=pb(),bob=2*Math.sin(T*2.2),cx=150,g=0.5+0.5*Math.sin(T*5);
L('Weight count drawn to scale only roughly',20,22,11,'#5b6576','left');
rc(30,296,580,22,'#cbd5e1','#94a3b8',4);
C.setLineDash([8,8]);C.lineDashOffset=-6*Math.sin(T*1.5);ln(cx,288,520,288,'#b45309',5,[8,8]);C.setLineDash([]);C.lineDashOffset=0;ln(cx,288,520,288,'rgba(180,83,9,0.25)',8);
rc(cx-22,190,44,98,'#94a3b8','#475569',3);rc(cx-10,190,20,98,'#fde68a');
var py=180+bob;rc(cx-8,py,16,100,'#64748b');rc(cx-46,py-8,92,8,'#334155',null,2);
var n=clamp(Math.ceil(P.mk/5),1,10);for(var k=0;k<n;k++){var y=py-8-(k+1)*11,w=96-k*3;rc(cx-w/2,y,w,10,k%2?'#a3a3a3':'#b8b8b8','#525252',2);var sx=Math.cos(T*3+k*0.7)*w*0.42;rc(cx+sx-3,y+1,6,8,'#404040');}
L(m(P.mk,1)+' kg',cx+62,py-8-n*11+4,12,'#1a2333','left',1);
for(var t=0;t<3;t++)ln(cx+26,206+t*14,cx+34,206+t*14,'#5b6576',1.5);ln(cx+24,220,cx+40,220,'#d9622b',2);
rc(212,232,50,56,'#fff7ed','#a16207',4);C.save();C.beginPath();C.rect(212,232,50,56);C.clip();wave(212,262,252,288,'#fcd34d');C.restore();L('Oil',237,240,11,'#7c2d12','center',1);ln(237,288,237,296,'#7c2d12',2);
var gx=350,gy=150,R=56,rg=rng(p),fr=clamp(pd/rg,0,1.05);ln(gx,gy+R,gx,288,'#b45309',5);
ci(gx,gy,R+6,'#334155');ci(gx,gy,R,'#ffffff');for(var i=0;i<=10;i++){var a=(135+i*27)*Math.PI/180;ln(gx+(R-8)*Math.cos(a),gy+(R-8)*Math.sin(a),gx+(R-2)*Math.cos(a),gy+(R-2)*Math.sin(a),'#334155',i%5?1:2);}
var a0=135*Math.PI/180;L('0',gx+(R-18)*Math.cos(a0),gy+(R-18)*Math.sin(a0),11,'#334155','center',1);var a1=45*Math.PI/180;L(String(rg),gx+(R-20)*Math.cos(a1),gy+(R-20)*Math.sin(a1),11,'#334155','center',1);
L('bar',gx,gy+22,11,'#5b6576','center');var na=(135+fr*270)*Math.PI/180+0.004*Math.sin(T*12);ln(gx,gy,gx+(R-12)*Math.cos(na),gy+(R-12)*Math.sin(na),'#d9622b',2.5);ci(gx,gy,4,'#1a2333');
L('Gauge under test',gx,gy-R-16,12,'#5b6576','center',1);
rc(440,266,100,30,'#94a3b8','#475569',4);var pl=440+30+6*Math.sin(T*0.8);rc(pl,272,70,18,'#64748b');ln(510,281,560,281,'#334155',4);
var hx=572,hy=281;ci(hx,hy,22,null,'#334155',4);for(var s=0;s<3;s++){var aa=T*0.8+s*2.094;ln(hx,hy,hx+22*Math.cos(aa),hy+22*Math.sin(aa),'#334155',3);}ci(hx,hy,4,'#1a2333');L('Screw press',490,250,11,'#334155','center',1);
rc(450,60,170,64,'#1a2333',null,8);L('P = m × g ÷ A',535,78,12,'#cbd5e1','center',1);L(m(p,3)+' bar',535,104,18,'#22c55e','center',1);ci(610,70,4,'rgba(34,197,94,'+(0.4+0.6*g)+')');
mk(1,cx-62,py-8-Math.max(n,1)*6);mk(2,cx-36,250);mk(3,cx+52,220);mk(4,276,250);mk(5,606,281);mk(6,gx+R+16,gy-R+6);mk(7,420,276);}
"""
