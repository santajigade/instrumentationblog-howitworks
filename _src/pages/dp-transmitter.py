PAGE = dict(
    slug="dp-transmitter", grp="Pressure", name="Differential Pressure Transmitter", kw="How a Differential Pressure Transmitter Works",
    title="How a Differential Pressure Transmitter Works: Diagram, Formula",
    desc="How a differential pressure transmitter works, animated: H and L pressures bend a sensing diaphragm and the electronics turn the difference into 4 to 20 mA.",
    h1="How a Differential Pressure Transmitter Works",
    hero="Set the high side and low side pressures and the calibrated span. Watch the sensing diaphragm bend toward the low side and the output follow only the difference, not the line pressure.",
    quick="A differential pressure transmitter measures the difference between the pressures on its high (H) and low (L) ports. The two pressures act on opposite sides of a sensing diaphragm through isolating diaphragms and fill oil, and the electronics convert the deflection into a 4 to 20 mA signal between the lower and upper range values.",
    intro=["The DP transmitter is one of the most used instruments in any plant. With the right primary element it measures flow across an orifice, level in a tank, filter blockage and pressure drop across equipment.",
           "It has two process connections, marked H and L, and it responds only to the difference between them. A line at 40 bar with 250 mbar across an orifice gives the same output as a line at 2 bar with the same 250 mbar.",
           "Most field problems are not in the sensor but around it: blocked or leaking impulse lines, gas in liquid lines, a wrong range or a manifold left in the wrong position. Knowing what the cell sees makes these faults easy to reason about."],
    sliders=[("hp", "High side (H) pressure", 1, 20, 6.25, 0.05, 2, "bar"), ("lp", "Low side (L) pressure", 1, 20, 6, 0.05, 2, "bar"),
             ("urv", "Upper range value URV (LRV = 0)", 100, 1000, 500, 10, 0, "mbar")],
    outs=[("dp", "Differential pressure DP = PH − PL"), ("i", "Output I = 4 + 16 × DP ÷ URV"), ("pc", "Output in percent of span"), ("st", "Output status (NAMUR NE 43 limits)")],
    legend=["High pressure (H) impulse line", "Low pressure (L) impulse line", "Isolating diaphragms and fill oil", "Sensing diaphragm between capacitor plates C1 and C2", "Electronics: capacitance to DP to mA", "4 to 20 mA output loop to the DCS", "Output line from LRV to URV"],
    steps=["The high pressure reaches the H side isolating diaphragm and the low pressure reaches the L side isolating diaphragm, usually through impulse lines and a manifold.",
           "Each isolating diaphragm passes its pressure to a sealed fill oil, which carries it to the central sensing diaphragm without letting process fluid into the cell.",
           "The sensing diaphragm bends toward the side with the lower pressure, by an amount proportional to the difference.",
           "In a capacitive cell the diaphragm sits between two fixed plates, so one capacitance rises and the other falls; the ratio (C1 − C2) ÷ (C1 + C2) is proportional to DP.",
           "The electronics correct for temperature and static pressure, scale DP between LRV and URV and drive the 4 to 20 mA output, often with HART on top."],
    formula=["DP = PH − PL; output I = 4 + 16 × (DP − LRV) ÷ (URV − LRV) mA",
             "Percent of span = (DP − LRV) ÷ (URV − LRV) × 100",
             "Capacitive cell: (C1 − C2) ÷ (C1 + C2) is proportional to DP",
             "Static pressure acts on both sides and cancels; only PH − PL moves the diaphragm",
             "Example: PH = 6.25 bar, PL = 6.00 bar: DP = 0.25 bar = 250 mbar; range 0 to 500 mbar: I = 4 + 16 × 250 ÷ 500 = 12.0 mA, which is 50 % of span"],
    parts=[("Process flanges H and L", "Bring the two pressures to the cell, often through a three or five valve manifold"),
           ("Isolating diaphragms", "Thin metal diaphragms that keep the process fluid out and pass the pressure to the fill oil"),
           ("Fill oil", "Sealed, nearly incompressible liquid that carries the pressure to the sensing diaphragm"),
           ("Sensing diaphragm and plates", "Central diaphragm that deflects with DP; its movement changes the capacitance to the two fixed plates"),
           ("Electronics module", "Converts capacitance to DP, compensates temperature and static pressure and drives 4 to 20 mA and HART")],
    uses=[("Flow measurement", "Measures the DP across an orifice, venturi or pitot element; flow follows the square root of DP."),
          ("Level measurement", "Measures liquid head in open or closed tanks, with the L side to atmosphere or to the vapour space."),
          ("Filter monitoring", "Shows the pressure drop across a filter or strainer so it can be cleaned before it blocks."),
          ("Density and interface", "Measures the DP between two fixed tappings to work out density or an interface level.")],
    pros=["Measures small differences accurately even at high line pressure", "One design serves flow, level, density and filter duties", "Proven technology with easy calibration and HART diagnostics"],
    cons=["Impulse lines can block, freeze or trap gas and give wrong readings", "Wrong manifold operation can over range one side of the cell", "Flow measurement needs square root extraction and loses accuracy at low flow"],
    tips=["Open the equalising valve first and close it last when you operate the manifold, so the cell never sees full line pressure on one side only.",
          "On liquid service mount the transmitter below the tappings so gas vents back to the pipe; on gas service mount it above so liquid drains back.",
          "Check the zero with the equalising valve open at line pressure, because static pressure can shift the zero slightly.",
          "Make sure square root extraction is done in only one place, either in the transmitter or in the DCS, never both."],
    faq=[("What is the difference between the H and L ports?", "H is the high pressure side and L is the low pressure side. The output rises when PH − PL rises, so swapping the impulse lines makes the reading go the wrong way."),
         ("Why is a three valve manifold used?", "It lets you isolate both sides and equalise them for a zero check without disturbing the process. A five valve manifold adds vent or test valves."),
         ("What is the static pressure effect?", "It is a small zero or span shift caused by the line pressure acting on both sides of the cell. The data sheet states it, and the zero part can be trimmed at line pressure."),
         ("Can a DP transmitter measure a negative DP?", "Yes, if the range is set with a negative LRV, for example −100 to 100 mbar. With a range starting at 0 a negative DP drives the output below 4 mA to its low saturation value.")],
    cal=[("pressure/pressure-transmitter-turndown-calculator", "Pressure Transmitter Turndown Calculator"), ("flow/dp-flow-rerange-calculator", "DP Flow Rerange Calculator"), ("instrumentation-signal/square-root-extraction-calculator", "Square Root Extraction Calculator")],
    glo=[("differential-pressure", "Differential Pressure"), ("static-pressure-effect", "Static Pressure Effect"), ("square-root-extraction", "Square Root Extraction"), ("transmitter-turndown", "Transmitter Turndown")],
    cmp=[("remote-seal-vs-impulse-lines", "Remote Seal vs Impulse Lines")],
    tool=[("tools/practice-tests/pressure-transmitter-mcq-test", "Pressure Transmitter MCQ Test")],
    blog=("differential-pressure-transmitter-working-principle", "Differential pressure transmitter working principle"))

SCENE = r"""
var dH=[],dL=[],dots=[],dfl=0,pre=0;for(var k=0;k<70;k++){dH.push([Math.random(),Math.random(),Math.random()*6.28]);dL.push([Math.random(),Math.random(),Math.random()*6.28]);}for(var k=0;k<10;k++)dots.push(k/10);
function dp(){return (P.hp-P.lp)*1000;}
function iraw(){return 4+16*dp()/P.urv;}
function iout(){return clamp(iraw(),3.8,20.5);}
function st(){var r=iraw();return r<3.8?'Below LRV: held at 3.8 mA':r<4?'Under range, still linear':r<=20?'Normal measuring range':r<=20.5?'Over range, still linear':'Above URV: held at 20.5 mA';}
function upd(){if(!pre){pre=1;dfl=clamp(dp()/P.urv,-0.3,1.15);}o('dp',m(dp(),0)+' mbar');o('i',m(iout(),2)+' mA');o('pc',m((iout()-4)/16*100,1)+' %');o('st',st());}
function step(dt){var tg=clamp(dp()/P.urv,-0.3,1.15);dfl+=(tg-dfl)*Math.min(1,dt*4);for(var k=0;k<dots.length;k++){dots[k]+=dt*0.035*iout();if(dots[k]>=1)dots[k]-=1;}}
function chamber(x,arr,n,col){for(var i=0;i<n&&i<arr.length;i++){var d=arr[i];ci(x+4+32*((d[0]+0.05*Math.sin(T*3+d[2]))%1),154+72*((d[1]+0.05*Math.cos(T*2.5+d[2]))%1),2.2,col);}}
function draw(){var ic=iout();
L('Diaphragm movement greatly exaggerated',20,22,11,'#5b6576','left');
ln(125,60,125,140,'#94a3b8',10);ln(125,60,125,140,'#fce7f3',6);ln(355,60,355,140,'#94a3b8',10);ln(355,60,355,140,'#dbeafe',6);
for(var k=0;k<6;k++){var yy=64+((k*13+T*20)%74);ci(125+1.5*Math.sin(T*5+k),yy,1.8,'#b02a52');ci(355+1.5*Math.sin(T*5+k*2),64+((k*13+T*17)%74),1.8,'#1e63b8');}
L('H  '+m(P.hp,2)+' bar',125,46,12,'#b02a52','center',1);L('L  '+m(P.lp,2)+' bar',355,46,12,'#1e63b8','center',1);
rc(96,136,288,108,'#9aa5b8','#475569',10);rc(104,150,40,80,'#fce7f3');rc(336,150,40,80,'#dbeafe');
chamber(104,dH,Math.round(P.hp*3),'#b02a52');chamber(336,dL,Math.round(P.lp*3),'#1e63b8');
rc(150,150,180,80,'#fef3c7');
C.strokeStyle='#334155';C.lineWidth=2;[[148,1],[332,-1]].forEach(function(s){C.beginPath();for(var y=150;y<=230;y+=2){var x=s[0]+2*Math.sin(y/4);if(y==150)C.moveTo(x,y);else C.lineTo(x,y);}C.stroke();});
rc(221,156,5,68,'#64748b');rc(254,156,5,68,'#64748b');L('C1',223,143,11,'#fff','center',1);L('C2',257,143,11,'#fff','center',1);
C.strokeStyle='#b91c1c';C.lineWidth=3;C.beginPath();C.moveTo(240,152);C.quadraticCurveTo(240+dfl*22,190,240,228);C.stroke();
var lh=6+P.hp*2.2,ll=6+P.lp*2.2;ar(160,190,160+lh,190,'#b02a52',2.5);ar(320,190,320-ll,190,'#1e63b8',2.5);
L('Static pressure '+m(Math.min(P.hp,P.lp),2)+' bar acts on both sides',240,256,11,'#5b6576','center');
ln(384,190,410,190,'#1a2333',3);
rc(410,40,210,150,'#1a2333',null,10);L('Electronics',515,54,11,'#cbd5e1','center',1);L('(C1 − C2) ÷ (C1 + C2)',515,74,11,'#e2e8f0','center');
rc(428,90,174,56,'#d9f99d','#4d7c0f',4);L(m(dp(),0)+' mbar',515,108,15,'#1a2333','center',1);L(m(ic,2)+' mA   '+m((ic-4)/16*100,1)+' %',515,132,12,'#1a2333','center',1);
rc(428,158,174,12,'#334155');rc(428,158,174*clamp((ic-4)/16,0,1),12,iraw()<4||iraw()>20?'#ef4444':'#22c55e');
ln(480,190,480,262,'#475569',2.5);ln(550,190,550,262,'#475569',2.5);for(var k=0;k<dots.length;k++){ci(480,190+dots[k]*72,2.8,'#16a34a');ci(550,262-dots[k]*72,2.8,'#16a34a');}
rc(430,262,180,56,'#1a2333',null,8);L('DCS analog input',520,278,11,'#cbd5e1','center',1);L(m(ic,2)+' mA',520,300,14,'#4ade80','center',1);
var gx0=60,gx1=360,gy0=270,gy1=342,d0=-0.15*P.urv,d1=1.2*P.urv,GX=function(d){return gx0+(d-d0)/(d1-d0)*(gx1-gx0);},GY=function(i){return gy1-(i-2)/20*(gy1-gy0);};
rc(gx0,gy0,gx1-gx0,gy1-gy0,'#f8fafc','#e2e8f0');ln(GX(0),gy0,GX(0),gy1,'#cbd5e1',1,[3,3]);ln(GX(P.urv),gy0,GX(P.urv),gy1,'#cbd5e1',1,[3,3]);
C.strokeStyle='#1e63b8';C.lineWidth=2;C.beginPath();for(var x=gx0;x<=gx1;x+=3){var d=d0+(x-gx0)/(gx1-gx0)*(d1-d0),y=GY(clamp(4+16*d/P.urv,3.8,20.5));if(x==gx0)C.moveTo(x,y);else C.lineTo(x,y);}C.stroke();
var cx=GX(clamp(dp(),d0,d1));ci(cx,GY(ic),5,'#d9622b','#fff',2);
L('4',gx0-4,GY(4),11,'#5b6576','right');L('20 mA',gx0-4,GY(20),11,'#5b6576','right');L('0',GX(0),gy1+10,11,'#5b6576','center');L('URV',GX(P.urv),gy1+10,11,'#5b6576','center');L('Output against DP',gx0+6,gy0+10,11,'#1a2333','left',1);
mk(1,104,82);mk(2,376,82);mk(3,166,238);mk(4,280,166);mk(5,606,54);mk(6,515,226);mk(7,gx1-14,gy0+14);}
"""
