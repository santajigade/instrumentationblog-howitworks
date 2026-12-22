PAGE = dict(
    slug="rtd-wire-connections", grp="Temperature", name="RTD 2, 3 and 4 Wire Connections", kw="How RTD 2, 3 and 4 Wire Connections Work",
    title="How RTD 2, 3 and 4 Wire Connections Work: Animated Diagram",
    desc="How RTD 2, 3 and 4 wire connections work, animated side by side: see the lead resistance error in two wire, the bridge cancel it in three wire and four wire.",
    h1="How RTD 2, 3 and 4 Wire Connections Work",
    hero="Change the process temperature, the resistance of each lead wire and the mismatch between the leads in the three wire circuit. Watch where the current flows in each hookup and compare the three readings with the true temperature.",
    quick="In a two wire RTD both lead resistances add to the sensor resistance, so the reading is high. A three wire circuit puts one lead in each arm of a bridge so equal leads cancel, and a four wire circuit carries the current on one pair and senses the voltage on the other, so the leads drop out completely.",
    intro=["An RTD measures temperature as a resistance, so any resistance in the wires between the sensor and the instrument looks like extra temperature. With a Pt100 changing only about 0.385 Ω per degree, one ohm of copper lead is worth more than 2.5 °C.",
           "The number of wires is the way the industry deals with this. Two, three and four wire connections differ only in how the instrument separates the sensor resistance from the lead resistance.",
           "This page puts all three hookups side by side with the same sensor and the same cable. Change the lead resistance and the mismatch to see how each connection behaves on long field runs."],
    sliders=[("t", "Process temperature", -50, 400, 100, 1, 0, "°C"), ("rl", "Resistance of each lead wire", 0, 10, 2, 0.1, 1, "Ω"), ("mm", "Three wire: extra resistance in the sensor arm lead", 0, 20, 10, 1, 0, "%")],
    outs=[("rt", "True Pt100 resistance R t"), ("e2", "Two wire reading"), ("e3", "Three wire reading"), ("e4", "Four wire reading")],
    legend=["Pt100 element in the process", "Lead wire resistance R L in each wire", "Two wire: bridge sees R t plus both leads", "Three wire: one lead in each bridge arm", "Sense lead carrying no current", "Four wire: current source and high impedance voltmeter", "Reading and error"],
    steps=["Two wire: the instrument passes current through both leads and the sensor, so it measures R t + 2 × R L and reads high.",
           "Three wire: one lead sits in the sensor arm of the bridge and a second lead, from the other end of the sensor, sits in the adjacent arm.",
           "The third wire connects the sensor end to the detector or supply, so its own resistance does not enter the balance; equal leads in the two arms cancel.",
           "Four wire: a constant current flows through the outer pair of leads and the sensor, while the inner pair measures the voltage right at the sensor.",
           "The voltmeter draws almost no current, so there is no drop in the sense leads and the reading is R t alone, whatever the lead resistance."],
    formula=["Two wire: R measured = R t + 2 × R L",
             "Three wire bridge at balance: R measured = R t + R L sensor arm − R L adjacent arm, so equal leads cancel",
             "Four wire: R measured = V sense ÷ I = R t",
             "Pt100 (IEC 60751, 0 to 850 °C): R t = 100 × (1 + 3.9083 × 10⁻³ × t − 5.775 × 10⁻⁷ × t²), about 0.38 Ω per °C at 100 °C",
             "Example at 100 °C, R L = 2 Ω and 10 % extra in the sensor arm lead: R t = 138.51 Ω; two wire reads 142.51 Ω = 110.56 °C (10.56 °C high); three wire reads 138.51 + 0.2 = 138.71 Ω = 100.53 °C; four wire reads 138.51 Ω = 100.00 °C"],
    parts=[("RTD element", "Pt100 platinum resistor at the sensor tip"),
           ("Lead wires", "Copper conductors from the sensor head to the transmitter or RTD card, each with its own resistance"),
           ("Bridge or measuring circuit", "Wheatstone bridge or current source and analogue to digital converter that turns resistance into a signal"),
           ("Sense leads", "Extra wires that carry no measuring current and report the voltage or the lead drop"),
           ("Terminal block", "Connection head terminals where cable and sensor wires join; loose screws add resistance")],
    uses=[("Long field cable runs", "Three wire hookup to field transmitters or RTD cards in plants."),
          ("Laboratory and calibration work", "Four wire hookup for reference thermometers and precision baths."),
          ("Head mounted transmitters", "Two wire RTD is acceptable when the transmitter sits in the sensor head with very short leads."),
          ("Bearing and winding RTDs", "Three wire connection of motor and generator embedded RTDs to protection relays.")],
    pros=["Three wire removes most lead error at the cost of one extra core", "Four wire removes the lead resistance completely", "Two wire is simple and cheap where the leads are very short"],
    cons=["Two wire error grows with cable length and with temperature of the cable", "Three wire depends on the leads being equal; corroded or loose terminals unbalance it", "Four wire needs more cores and a compatible input card"],
    tips=["Measure loop resistance of each lead with the sensor shorted at the head; in three wire hookups the two current carrying leads should match within a fraction of an ohm.",
          "Use the same cable size and the same length for all RTD cores and never join cores of different sizes in a junction box.",
          "Tighten and clean terminals at the head and the marshalling cabinet; a contact of a few tenths of an ohm shifts a three wire reading by about a degree.",
          "When the input card is set for three wire but only two wires are landed, the reading is wrong or goes to a fault; check the configuration matches the cable."],
    faq=[("Why is three wire RTD the most common?", "It cancels the lead resistance when the leads are equal and needs only one more core than two wire. That is accurate enough for most process measurements on long cables."),
         ("Can I use a three wire RTD on a two wire input?", "Yes, by joining the two leads at the same end, but the full lead resistance is then added to the reading. The error is about 2.6 °C per ohm of total lead resistance for a Pt100."),
         ("Why does four wire remove all lead error?", "The current flows only in the outer pair, and the inner pair feeds a voltmeter that draws almost no current. With no current there is no voltage drop in the sense leads."),
         ("What happens if one three wire lead is longer?", "The difference between the two current carrying leads is not cancelled. With 2 Ω leads and a 10 % mismatch, the 0.2 Ω difference adds about 0.5 °C.")],
    cal=[("instrumentation-signal/rtd-lead-resistance-error-calculator", "RTD Lead Resistance Error Calculator"), ("temperature/rtd-calculator", "RTD Calculator"), ("temperature/pt100-table", "Pt100 Table")],
    glo=[("rtd-wiring", "RTD Wiring"), ("rtd", "RTD"), ("pt100", "Pt100")],
    cmp=[("3-wire-vs-4-wire-rtd", "3 Wire vs 4 Wire RTD"), ("rtd-vs-thermocouple", "RTD vs Thermocouple")],
    tool=[("tools/practice-tests/rtd-and-thermocouple-quiz", "RTD and Thermocouple Quiz")],
    blog=("rtd-sensor-connections", "RTD sensor connections"))

SCENE = r"""
var A=3.9083e-3,B=-5.775e-7,CC=-4.183e-12,tt=100;
function R(t){var r=100*(1+A*t+B*t*t);if(t<0)r+=100*CC*(t-100)*t*t*t;return r;}
function inv(r){var t=(r-100)/0.385;for(var k=0;k<40;k++){var d=100*(A+2*B*t)+(t<0?100*CC*(4*t*t*t-300*t*t):0);t-=(R(t)-r)/d;}return t;}
function meas(n,t){var r=R(t);if(n==2)return r+2*P.rl;if(n==3)return r+P.rl*P.mm/100;return r;}
function txt(n,t){var x=meas(n,t),e=inv(x)-t;return [m(x,2)+' Ω',m(inv(x),2)+' °C',Math.abs(e)<0.005?'0.00':(e>0?'+':'')+m(e,2),e];}
function upd(){o('rt',m(R(P.t),2)+' Ω');[2,3,4].forEach(function(n){var s=txt(n,P.t);o('e'+n,s[0]+' = '+s[1]+', error '+s[2]+' °C');});}
function step(dt){tt+=(P.t-tt)*Math.min(1,dt/1.2);}
function draw(){var g=0.5+0.5*Math.sin(T*6),u=clamp((tt+50)/450,0,1);
L('Current flow shown slowed down',20,22,11,'#5b6576','left');
rc(22,32,44,300,'rgba('+Math.round(96+159*u)+','+Math.round(165-90*u)+','+Math.round(250-180*u)+',0.35)','#cbd5e1',6);L(m(tt,0)+' °C',44,320,11,'#1a2333','center',1);
var rows=[[2,'Two wire',['#dc2626','#e2e8f0'],[1,1],[0]],[3,'Three wire',['#dc2626','#dc2626','#e2e8f0'],[1,0,1],[0,1]],[4,'Four wire',['#dc2626','#dc2626','#e2e8f0','#e2e8f0'],[1,0,0,1],[0,1]]];
rows.forEach(function(rw,ri){var n=rw[0],y0=36+ri*100,yl=function(i){return y0+22+i*16;},yt=yl(0),yb=yl(n-1);
L(rw[1],80,y0+6,12,'#1a2333','left',1);
rc(36,yt-3,16,yb-yt+6,'#fde68a','#a8620a',3);for(var k=0;k<(yb-yt)/5;k++)ln(38,yt+k*5,50,yt+2+k*5,'#a8620a',1);
var top=rw[4];if(top.length>1)ln(60,yl(0),60,yl(1),'#334155',2);if(n==4)ln(60,yl(2),60,yl(3),'#334155',2);
for(var i=0;i<n;i++){var y=yl(i),x0=(i==0||i==n-1)?52:60;ln(x0,y,340,y,'#334155',4);ln(x0,y,340,y,rw[2][i],2);rc(180,y-4,26,8,'#fbbf24','#a8620a',1);
if(rw[3][i]){C.setLineDash([3,9]);C.lineDashOffset=(i==0?-1:1)*T*30;ln(60,y,340,y,'#1e63b8',2,[3,9]);C.setLineDash([]);C.lineDashOffset=0;}
else L('no current',300,y-7,10,'#5b6576','center');}
if(n==3)L('+'+m(P.mm,0)+' %',215,yl(2)+10,10,'#a8620a','left',1);
rc(340,y0+6,130,82,'#1a2333',null,8);
if(n<4){L(n==2?'Bridge: R t + 2 R L':'Bridge: leads in',405,y0+20,11,'#cbd5e1','center',1);if(n==3)L('opposite arms',405,y0+34,11,'#cbd5e1','center',1);
var cx=405,cy=y0+62,e=txt(n,tt)[3],an=clamp(e/12,-1,1)*0.9+0.05*Math.sin(T*5);ci(cx,cy,16,'#f8fafc','#94a3b8');ln(cx,cy+6,cx+14*Math.sin(an),cy+6-14*Math.cos(an),'#dc2626',2);L('detector',cx+22,cy+4,10,'#cbd5e1','left');}
else{L('1 mA current source',405,y0+20,11,'#cbd5e1','center',1);L('on the outer pair',405,y0+34,11,'#cbd5e1','center');ci(405,y0+62,16,'#f8fafc','#94a3b8');L('V',405,y0+62,13,'#1e63b8','center',1);ci(432,y0+62,4,'rgba(34,197,94,'+(0.4+0.6*g)+')');L('sense',440,y0+62,10,'#cbd5e1','left');}
var s=txt(n,tt),ok=Math.abs(s[3])<0.05;L('Reads '+s[0],486,y0+26,12,'#1a2333','left',1);L('= '+s[1],486,y0+46,12,'#1a2333','left');L('Error '+s[2]+' °C',486,y0+66,11,ok?'#1d7a46':'#b91c1c','left',1);});
L('True value: R t = '+m(R(tt),2)+' Ω at '+m(tt,0)+' °C, R L = '+m(P.rl,1)+' Ω in every lead',80,346,11,'#5b6576','left',1);
mk(1,44,112);mk(2,193,40);mk(3,470,42);mk(4,470,142);mk(5,262,174);mk(6,470,242);mk(7,620,62);}
"""
