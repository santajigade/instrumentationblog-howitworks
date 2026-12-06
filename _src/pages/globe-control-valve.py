PAGE = dict(
    slug="globe-control-valve", grp="Control Valve", name="Globe Control Valve", kw="How a Globe Control Valve Works",
    title="How a Globe Control Valve Works: Animated Diagram and Formula",
    desc="How a globe control valve works, animated: the plug lifts off the seat, flow turns through the body and Cv follows a linear or equal percentage curve.",
    h1="How a Globe Control Valve Works",
    hero="Move the valve travel, the pressure drop and the trim characteristic. Watch the plug lift off the seat, the flow pass through the S shaped body and the Cv follow its curve.",
    quick="A globe control valve throttles flow with a plug that moves up and down in line with a seat ring. The gap between plug and seat sets the flow area, the plug contour sets how Cv changes with travel, and the flow equals Kv times the square root of the pressure drop.",
    intro=["The globe valve is the most common throttling valve in process plants. Its body has an internal bridge with a round seat, and the flow turns up through that seat before leaving the body, which gives the typical S shaped flow path.",
           "A stem connects the plug to an actuator, usually a pneumatic diaphragm actuator with a positioner. Because the plug moves in a straight line, small changes in travel give small, repeatable changes in flow area.",
           "The shape of the plug decides the inherent characteristic: linear, equal percentage or quick opening. That choice, together with the Cv rating, is the core of control valve sizing to ISA 75 and IEC 60534."],
    sliders=[("x", "Valve travel (opening)", 0, 100, 50, 1, 0, "%"), ("dp", "Pressure drop across the valve", 0.5, 10, 2, 0.1, 1, "bar"), ("ch", "Trim: 1 linear, 2 equal percentage", 1, 2, 2, 1, 0, "")],
    outs=[("cv", "Cv at this travel (rated Cv 50)"), ("kv", "Kv = 0.865 × Cv"), ("q", "Water flow through the valve"), ("lift", "Plug lift for a 20 mm stroke")],
    legend=["Valve body with inlet and outlet", "Seat ring in the body bridge", "Plug contoured for the characteristic", "Stem, bonnet and packing", "Diaphragm actuator and yoke", "Travel indicator", "Inherent characteristic: Cv against travel"],
    steps=["The controller output reaches the positioner, which sends air to the actuator until the stem reaches the requested travel.",
           "The stem lifts the plug off the seat ring, opening a ring shaped gap between the plug contour and the seat.",
           "Liquid enters the lower chamber, turns up through the seat, passes the plug and leaves through the upper chamber and outlet.",
           "The flow area, and so the Cv, changes with travel along the inherent characteristic set by the plug shape.",
           "The flow through the valve equals Kv times the square root of the pressure drop divided by the specific gravity."],
    formula=["Liquid flow: Q = Kv × √(ΔP ÷ SG), Q in m³/h and ΔP in bar; Kv = 0.865 × Cv",
             "Linear trim: Cv = Cv rated × x, where x is travel from 0 to 1",
             "Equal percentage trim: Cv = Cv rated × R^(x − 1), with rangeability R = 50 in this demo",
             "Here Cv rated = 50 and the liquid is water, SG = 1; the curve is the theoretical one, a real valve shuts off at 0 %",
             "Example: 50 % travel, equal percentage, ΔP 2 bar: Cv = 50 × 50^(−0.5) = 7.07, Kv = 6.12, Q = 6.12 × √2 = 8.65 m³/h; with linear trim Cv = 25 and Q = 30.6 m³/h"],
    parts=[("Body", "Pressure retaining casting with an internal bridge and the S shaped flow path"),
           ("Seat ring", "Replaceable ring in the bridge that the plug closes against for shut off"),
           ("Plug", "Contoured or cage guided closure part whose shape gives the flow characteristic"),
           ("Bonnet, stem and packing", "Bonnet closes the body top; packing seals the moving stem"),
           ("Actuator and positioner", "Diaphragm or piston actuator moves the stem; the positioner holds it at the requested travel")],
    uses=[("Flow and pressure control", "Throttling of steam, water, gas and process liquids in control loops."),
          ("Level control", "Inlet or outlet valve that holds a vessel level at its set point."),
          ("Steam pressure reduction", "Letdown stations and desuperheater spray water valves."),
          ("Severe service", "Special cage trims for cavitation, flashing and noise reduction.")],
    pros=["Precise throttling with good rangeability", "Wide choice of trims and characteristics", "Good shut off with a tight seat; easy to service the trim"],
    cons=["Higher pressure loss than a ball or butterfly valve at full open", "Heavier and costlier in large sizes", "Needs a strong actuator at high pressure drop because the pressure acts on the plug"],
    tips=["Size the valve to work between about 20 % and 80 % travel at normal flow, not near the seat or wide open.",
          "Choose equal percentage trim when the pressure drop across the valve falls a lot as flow rises, and linear when it stays fairly constant.",
          "Check the flow direction arrow on the body; flow under or over the plug changes shut off and stability.",
          "A valve that hunts near the closed position is often oversized; check the travel at normal flow before retuning the loop."],
    faq=[("Why is it called a globe valve?", "Early valves of this type had a round, globe shaped body. The name stayed even though modern bodies are not truly spherical."),
         ("What is the difference between linear and equal percentage trim?", "With linear trim, equal steps of travel give equal steps of Cv. With equal percentage trim, each equal step of travel raises Cv by the same percentage of its current value."),
         ("What is Cv?", "Cv is the flow of water in US gallons per minute that passes the valve with a pressure drop of 1 psi. Kv is the metric version in m³/h at 1 bar, and Kv = 0.865 × Cv."),
         ("What is flow to open and flow to close?", "Flow to open means the fluid pushes up under the plug and tends to open it. Flow to close means it pushes down on top of the plug and helps it close.")],
    cal=[("control-valve/cv-calculator-liquid", "Control Valve Cv Calculator for Liquids"), ("control-valve/control-valve-opening-calculator", "Control Valve Opening Calculator"), ("control-valve/valve-rangeability-calculator", "Valve Rangeability Calculator")],
    glo=[("globe-valve", "Globe Valve"), ("flow-coefficient-cv", "Flow Coefficient Cv"), ("valve-characteristic", "Valve Characteristic")],
    cmp=[("linear-vs-equal-percentage-valve", "Linear vs Equal Percentage Valve"), ("globe-vs-ball-control-valve", "Globe vs Ball Control Valve"), ("cv-vs-kv", "Cv vs Kv")],
    tool=[("tools/troubleshooting/control-valve-fault-finder", "Control Valve Fault Finder")],
    blog=("control-valve-body-types-globe-angle-rotary-three-way", "Control valve body types: globe, angle, rotary and three way"))

SCENE = r"""
var CVR=50,RG=50,xs=0.5,pts=[],PATH=[[20,275],[200,290],[220,272],[220,214],[240,196],[296,200],[300,240],[316,275],[380,275]],SEG=[],TOT=0;
for(var i=1;i<PATH.length;i++){var d=Math.hypot(PATH[i][0]-PATH[i-1][0],PATH[i][1]-PATH[i-1][1]);SEG.push(d);TOT+=d;}
for(var i=0;i<46;i++)pts.push({s:Math.random()*TOT,o:Math.random()*2-1});
function cvf(x,c){if(x<=0)return 0;return c==1?CVR*x:CVR*Math.pow(RG,x-1);}
function CH(){return Math.round(P.ch);}
function upd(){var c=cvf(P.x/100,CH()),kv=0.865*c;o('cv',m(c,2));o('kv',m(kv,2));o('q',m(kv*Math.sqrt(P.dp),2)+' m³/h');o('lift',m(P.x/100*20,1)+' mm');}
function step(dt){xs+=(P.x/100-xs)*Math.min(1,dt/0.6);var q=0.865*cvf(xs,CH())*Math.sqrt(P.dp),v=q>0.01?20+90*clamp(q/60,0,1):0;for(var i=0;i<pts.length;i++){pts[i].s+=v*dt;if(pts[i].s>TOT)pts[i].s-=TOT;}}
function at(s){for(var i=0;i<SEG.length;i++){if(s<=SEG[i]){var u=s/SEG[i];return[PATH[i][0]+u*(PATH[i+1][0]-PATH[i][0]),PATH[i][1]+u*(PATH[i+1][1]-PATH[i][1])];}s-=SEG[i];}return PATH[PATH.length-1];}
function draw(){var lift=xs*24,yb=248-lift,c=CH(),g=0.5+0.5*Math.sin(T*5);
L('Plug lift drawn larger than real',20,22,11,'#5b6576','left');
rc(20,255,104,40,'#e6f0fd');rc(20,247,104,8,'#9aa5b8');rc(20,295,104,8,'#9aa5b8');rc(316,255,64,40,'#e6f0fd');rc(316,247,64,8,'#9aa5b8');rc(316,295,64,8,'#9aa5b8');
rc(116,146,208,190,'#9aa5b8',null,26);rc(124,240,152,88,'#e6f0fd',null,6);rc(160,156,156,88,'#e6f0fd',null,6);rc(284,156,32,172,'#e6f0fd',null,4);
rc(160,236,40,10,'#64748b');rc(240,236,44,10,'#64748b');rc(276,246,8,82,'#64748b');rc(196,234,8,14,'#475569');rc(236,234,8,14,'#475569');
rc(124,255,4,40,'#e6f0fd');rc(312,255,8,40,'#e6f0fd');
var q=0.865*cvf(xs,c)*Math.sqrt(P.dp);C.fillStyle='#1e63b8';if(q>0.01)pts.forEach(function(p){var a=at(p.s);C.fillRect(a[0]+p.o*7-1.5,a[1]+p.o*5-1.5,3,3);});
ln(220,60,220,yb-26,'#334155',5);
C.fillStyle='#475569';C.beginPath();C.moveTo(205,yb-28);C.lineTo(235,yb-28);C.lineTo(235,yb-12);C.quadraticCurveTo(c==1?233:228,yb,220,yb+4);C.quadraticCurveTo(c==1?207:212,yb,205,yb-12);C.closePath();C.fill();
rc(186,124,68,24,'#64748b','#334155',4);rc(204,104,32,20,'#94a3b8','#334155',2);for(var k=0;k<3;k++)ln(206,108+k*6,234,108+k*6,'#334155',1);
ln(190,66,190,124,'#334155',4);ln(250,66,250,124,'#334155',4);
C.fillStyle='#1a2333';C.beginPath();C.ellipse(220,48,58,16,0,0,Math.PI*2);C.fill();L('Actuator',220,48,11,'#fff','center',1);
C.setLineDash([3,6]);C.lineDashOffset=-T*20;ln(270,40,292,40,'#16a34a',2,[3,6]);C.setLineDash([]);C.lineDashOffset=0;ci(300,40,5,'rgba(34,197,94,'+(0.4+0.6*g)+')');L('air',308,40,11,'#16a34a','left',1);
var ty=96-lift*0.9;ln(220,ty,262,ty,'#d9622b',2);ln(266,74,266,98,'#334155',1.5);L('100',272,74,11,'#5b6576','left');L('0',272,98,11,'#5b6576','left');
ar(40,275,90,275,'#1a2333',2);L('Inlet',60,316,11,'#334155','center',1);L('Outlet',348,316,11,'#334155','center',1);
var gx0=430,gx1=620,gy0=70,gy1=280,X=function(x){return gx0+x*(gx1-gx0);},Y=function(v){return gy1-v/CVR*(gy1-gy0);};
rc(gx0,gy0,gx1-gx0,gy1-gy0,'#f8fafc','#e2e8f0');
[1,2].forEach(function(k){C.strokeStyle=k==c?'#b02a52':'#cbd5e1';C.lineWidth=k==c?2.5:1.5;C.beginPath();for(var x=0;x<=1.0001;x+=0.02){var XX=X(x),YY=Y(cvf(x,k));if(x==0)C.moveTo(XX,YY);else C.lineTo(XX,YY);}C.stroke();});
L('Cv',gx0,gy0-12,11,'#b02a52','left',1);L('50',gx0-4,gy0+4,11,'#5b6576','right');L('0',gx0-4,gy1,11,'#5b6576','right');L('travel 0 to 100 %',gx1,gy1+14,11,'#5b6576','right');
L('linear',X(0.42),Y(cvf(0.42,1))-12,11,c==1?'#b02a52':'#94a3b8','right',1);L('equal %',X(0.78),Y(cvf(0.78,2))+12,11,c==2?'#b02a52':'#94a3b8','left',1);
var px=X(xs),py=Y(cvf(xs,c));ln(px,py,px,gy1,'#b02a52',1,[3,3]);ci(px,py,5+g,'#b02a52','#fff',2);
rc(gx0,300,gx1-gx0,40,'#1a2333',null,6);L('Q '+m(q,2)+' m³/h',gx0+10,320,13,'#fff','left',1);L('ΔP '+m(P.dp,1)+' bar',gx1-10,320,12,'#fbbf24','right',1);
mk(1,142,170);mk(2,180,226);mk(3,250,yb-14);mk(4,170,112);mk(5,144,48);mk(6,294,110);mk(7,gx0+16,gy0+16);}
"""
