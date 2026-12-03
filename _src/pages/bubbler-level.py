PAGE = dict(
    slug="bubbler-level", grp="Level", name="Bubbler Level Measurement", kw="How Bubbler Level Measurement Works",
    title="How Bubbler Level Measurement Works: Animated Diagram, Formula",
    desc="How bubbler level measurement works, animated: purge air bubbles out of a dip tube and the back pressure equals the liquid head, which gives the level.",
    h1="How Bubbler Level Measurement Works",
    hero="Change the liquid level above the dip tube tip, the specific gravity and the height of the tip above the tank bottom. Watch the back pressure, the level and the 4 to 20 mA output follow the hydrostatic head.",
    quick="A bubbler pushes a small, steady flow of air or nitrogen down a dip tube until it bubbles out of the open tip. The pressure needed to do that equals the liquid head above the tip, so a pressure transmitter on the purge line reads level as P = ρ × g × h.",
    intro=["Bubbler level measurement, also called purge or dip tube level measurement, is one of the oldest hydrostatic methods. Only an open pipe touches the liquid, while the transmitter, regulator and rotameter stay outside the tank.",
           "That makes it a favourite for sumps, effluent pits, slurries and corrosive or hot liquids where a flush diaphragm transmitter would clog or be attacked. The dip tube can be a cheap pipe in a material that suits the liquid.",
           "Like every hydrostatic method it measures pressure, not height. The reading depends on the liquid density, so a change in specific gravity shows up as a level error unless it is corrected."],
    sliders=[("h", "Liquid level above the dip tube tip", 0, 3, 2, 0.05, 2, "m"), ("sg", "Liquid specific gravity", 0.8, 1.5, 1, 0.01, 2, ""), ("tip", "Dip tube tip above tank bottom", 0, 0.4, 0.1, 0.01, 2, "m")],
    outs=[("p", "Back pressure P = 9.807 × SG × h"), ("lv", "Level from tank bottom = tip height + h"), ("ma", "Output for a 0 to 29.42 kPa range (0 to 3 m water)"), ("err", "Level shown if the transmitter assumes SG 1.0")],
    legend=["Regulated air or nitrogen supply", "Purge rotameter with needle valve", "Dip tube down into the liquid", "Bubbles leaving the open tip", "Pressure transmitter on the purge line", "Liquid head h above the tip"],
    steps=["Instrument air or nitrogen is reduced by a regulator to a pressure safely above the highest back pressure the tank can produce.",
           "A purge rotameter with a needle valve sets a small, constant purge flow into the dip tube.",
           "The gas pushes the liquid out of the dip tube until the pressure in the tube equals the hydrostatic head at the tip; from then on bubbles escape slowly from the tip.",
           "Because the flow is small, the pressure drop in the tube is negligible and the pressure at the transmitter equals the back pressure at the tip.",
           "The transmitter converts this back pressure into level with h = P ÷ (ρ × g) and adds the height of the tip above the tank bottom."],
    formula=["Back pressure P = ρ × g × h, so h = P ÷ (ρ × g)",
             "With water at 1000 kg/m³: P (kPa) = 9.807 × SG × h (m), or about 98.07 mbar per metre of water",
             "Level from tank bottom = dip tube tip height + h",
             "Output (mA) = 4 + 16 × P ÷ calibrated span; a closed tank needs a second tube or a DP transmitter to cancel the gas pressure",
             "Example: h = 2.00 m, SG 1.00, tip 0.10 m: P = 9.807 × 1.00 × 2.00 = 19.61 kPa (196.1 mbar); level = 0.10 + 2.00 = 2.10 m; output = 4 + 16 × 19.61 ÷ 29.42 = 14.67 mA"],
    parts=[("Supply regulator", "Holds the purge gas at a steady pressure above the maximum back pressure"),
           ("Purge rotameter and needle valve", "Set and show the small, constant purge flow into the dip tube"),
           ("Dip tube", "Open pipe reaching near the bottom of the tank; its tip is the zero point of the measurement"),
           ("Pressure or DP transmitter", "Reads the back pressure in the purge line and scales it to level"),
           ("Check valve and isolation valves", "Stop liquid from running back into the purge line and allow safe maintenance")],
    uses=[("Sumps and effluent pits", "Measuring dirty water level with no wetted electronics."),
          ("Slurries and sludge", "The purge flow keeps the tip clear where a diaphragm would clog."),
          ("Corrosive and hot liquids", "Only a dip tube in a suitable material touches the liquid."),
          ("Open channels and wells", "Long dip tubes reach deep wells with the transmitter at ground level.")],
    pros=["No electronics or moving parts in contact with the liquid", "Simple, cheap and easy to retrofit through a top nozzle", "The transmitter can be removed or calibrated while the tank stays in service"],
    cons=["Needs a continuous supply of clean air or nitrogen", "Reading changes with liquid density like every hydrostatic method", "The purge gas can foam, oxidise or contaminate some liquids, and a blocked tip gives a false high reading"],
    tips=["Set the purge flow just high enough for a steady stream of bubbles; a large flow adds line friction and makes the reading high and noisy.",
          "Cut a notch or slant at the dip tube tip so bubbles leave smoothly instead of in big bursts that make the signal jump.",
          "Fit a check valve near the tank so liquid cannot run back into the rotameter and transmitter when the air supply fails.",
          "If the reading slowly rises with a steady level, suspect a crusted or blocked tip and blow it through with full supply pressure."],
    faq=[("Why does the bubbler pressure equal the liquid head?", "Gas leaves the tip only when its pressure just exceeds the hydrostatic pressure there. With a small flow the line loss is negligible, so the measured pressure is the head above the tip."),
         ("Can a bubbler be used on a closed, pressurised tank?", "Yes, but the tank gas pressure must be cancelled. Connect the low side of a DP transmitter to the vapour space or use a second dip tube near the top."),
         ("Where is zero for a bubbler?", "Zero is the dip tube tip, not the tank bottom. Any liquid below the tip is not measured, so the tip height is added to get level from the bottom."),
         ("Which gas is used for purging?", "Clean, dry instrument air in most cases. Nitrogen is used where air would oxidise the product or create a flammable mixture.")],
    cal=[("level/bubbler-level-calculator", "Bubbler Level Calculator"), ("level/pressure-to-level-calculator", "Pressure to Level Calculator"), ("pressure/hydrostatic-pressure-calculator", "Hydrostatic Pressure Calculator")],
    glo=[("bubbler-level-measurement", "Bubbler Level Measurement"), ("hydrostatic-level-measurement", "Hydrostatic Level Measurement"), ("hydrostatic-pressure", "Hydrostatic Pressure")],
    cmp=[],
    tool=[("tools/practice-tests/level-measurement-quiz", "Level Measurement Quiz")],
    blog=("bubbler-level-measurement-purge", "Bubbler level measurement with purge"))

SCENE = r"""
var bub=[],bt=0,fl=0;
function Pk(){return 9.80665*P.sg*P.h;}
function upd(){var p=Pk();o('p',m(p,2)+' kPa ('+m(p*10,1)+' mbar)');o('lv',m(P.tip+P.h,2)+' m');o('ma',m(clamp(4+16*p/29.42,3.8,20.5),2)+' mA');o('err',m(P.tip+P.h*P.sg,2)+' m');}
function Yl(v){return 336-70*v;}
function step(dt){bt-=dt;if(bt<=0){bt=0.28+Math.random()*0.18;if(P.h>0.02)bub.push([200,Yl(P.tip),Math.random()*6.28,3+Math.random()*2.5]);}
for(var i=bub.length-1;i>=0;i--){var b=bub[i];b[1]-=dt*(55+b[3]*6);b[0]=200+8*Math.sin(b[2]+b[1]/14)+ (336-b[1])*0.02;if(b[1]<Yl(P.tip+P.h)+3)bub.splice(i,1);}
fl+=dt;}
function draw(){var p=Pk(),ys=Yl(P.tip+P.h),yt=Yl(P.tip),ma=clamp(4+16*p/29.42,3.8,20.5);
L('Bubble size and liquid surface motion exaggerated',20,22,11,'#5b6576','left');
rc(40,96,214,246,'#eef2f7','#64748b',6);rc(46,100,202,236,'#f8fafc');
if(P.tip+P.h>0.01)wave(46,248,ys,336,'rgba(56,189,248,'+(0.25+0.2*(P.sg-0.8)/0.7)+')');
ln(200,58,200,yt,'#475569',6);ln(200,58,200,yt,'#e2e8f0',3);
C.setLineDash([5,7]);C.lineDashOffset=-fl*40;C.strokeStyle='#1e63b8';C.lineWidth=2;C.beginPath();C.moveTo(200,62);C.lineTo(200,Math.min(yt,ys));C.stroke();C.setLineDash([]);C.lineDashOffset=0;
bub.forEach(function(b){ci(b[0],b[1],b[3],'rgba(255,255,255,0.9)','#1e63b8',1.2);});
var hx=96;if(P.h>0.05){ar(hx,(yt+ys)/2,hx,ys+2,'#1d7a46',1.8);ar(hx,(yt+ys)/2,hx,yt-2,'#1d7a46',1.8);}ln(hx-12,yt,214,yt,'#1d7a46',1,[4,3]);
L('h = '+m(P.h,2)+' m',hx+8,clamp(Math.max((yt+ys)/2,ys+18),112,320),12,'#1d7a46','left',1);L('tip',152,yt,11,'#1d7a46','left',1);
L('Level '+m(P.tip+P.h,2)+' m',188,clamp(ys-12,110,330),11,'#1e3a8a','right',1);
ln(18,58,330,58,'#94a3b8',4);ar(18,78,40,78,'#1e63b8',1);L('Air',12,90,11,'#1e63b8','left',1);
C.setLineDash([4,8]);C.lineDashOffset=-fl*30;C.strokeStyle='#1e63b8';C.lineWidth=2;C.beginPath();C.moveTo(20,58);C.lineTo(200,58);C.stroke();C.setLineDash([]);C.lineDashOffset=0;
ci(60,58,13,'#ffffff','#475569',2);ln(52,66,68,50,'#475569',1.5);L('Reg',60,38,11,'#1a2333','center',1);
C.fillStyle='#eaf2fe';C.strokeStyle='#475569';C.lineWidth=1.5;C.beginPath();C.moveTo(114,82);C.lineTo(126,82);C.lineTo(132,36);C.lineTo(108,36);C.closePath();C.fill();C.stroke();
var bobY=66-8*Math.min(1,P.h/3+0.3)+1.5*Math.sin(fl*9);rc(115,bobY-3,10,6,'#d9622b');L('FI',145,50,11,'#1a2333','left',1);
rc(232,42,10,32,'#94a3b8','#475569',2);
rc(262,34,74,48,'#1a2333',null,7);L('PT',299,46,11,'#cbd5e1','center',1);L(m(p,2)+' kPa',299,64,12,'#4ade80','center',1);
rc(362,26,256,94,'#1a2333',null,10);L('Level transmitter',376,42,11,'#cbd5e1','left',1);
L(m(P.tip+P.h,2)+' m',490,70,22,'#fde68a','center',1);L(m(ma,2)+' mA   '+m(p*10,1)+' mbar',490,100,12,'#4ade80','center',1);ln(336,58,362,58,'#94a3b8',3);
var gx0=380,gx1=612,gy0=158,gy1=318,GX=function(h){return gx0+(gx1-gx0)*h/3;},PM=9.80665*1.5*3,GY=function(v){return gy1-(gy1-gy0)*v/PM;};
rc(gx0,gy0,gx1-gx0,gy1-gy0,'#f8fafc','#e2e8f0');ln(GX(0),GY(0),GX(3),GY(9.80665*3),'#94a3b8',1.5,[5,4]);ln(GX(0),GY(0),GX(3),GY(9.80665*P.sg*3),'#1d7a46',2.5);
var pr=1+0.25*Math.sin(fl*6);ci(GX(P.h),GY(p),5*pr,'#d9622b');
L('Back pressure against h',gx0,gy0-12,11,'#1a2333','left',1);L('SG '+m(P.sg,2),gx0+8,gy0+14,11,'#1d7a46','left',1);if(Math.abs(P.sg-1)>0.005)L('Dashed: SG 1.00',gx0+8,gy0+30,11,'#94a3b8','left',1);
L('0',GX(0),gy1+12,11,'#5b6576','center');L('3 m',GX(3),gy1+12,11,'#5b6576','center');L(m(PM,0)+' kPa',gx0-4,gy0+6,11,'#5b6576','right');L('0',gx0-4,gy1,11,'#5b6576','right');
mk(1,60,86);mk(2,96,44);mk(3,218,120);mk(4,228,clamp(yt-6,130,330));mk(5,299,94);mk(6,74,clamp((yt+ys)/2,120,320));}
"""
