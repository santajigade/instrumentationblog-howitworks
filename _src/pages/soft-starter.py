PAGE = dict(
    slug="soft-starter", grp="Electrical", name="Soft Starter", kw="How a Soft Starter Works",
    title="How a Soft Starter Works: Animated Diagram and Formula",
    desc="How a soft starter works, animated: thyristor pairs ramp the motor voltage from an initial level to full, then a bypass contactor closes for running.",
    h1="How a Soft Starter Works",
    hero="Set the initial voltage, the ramp time and the direct on line starting current of the motor. Watch the thyristors chop the voltage waveform, the ramp rise to full voltage and the bypass contactor take over.",
    quick="A soft starter puts a pair of back to back thyristors in each motor phase and delays their firing in every half cycle. Starting from a low initial voltage it reduces the delay over the ramp time until the motor sees full voltage, then a bypass contactor closes.",
    intro=["A direct on line start gives a squirrel cage motor its full starting current and torque in one step. The current dip upsets the supply and the torque jerk stresses couplings, belts, gearboxes and pipelines.",
           "A soft starter controls the voltage instead of switching it. Because starting current is roughly proportional to voltage and torque to voltage squared, a smooth voltage ramp gives a smooth rise in both.",
           "Unlike a drive, a soft starter does not change the frequency, so the motor still runs at its normal speed once the ramp ends. It is a lower cost choice where only starting and stopping need to be gentle."],
    sliders=[("v0", "Initial voltage V0", 30, 70, 40, 5, 0, "%"), ("rt", "Ramp time", 2, 30, 10, 1, 0, "s"), ("dol", "DOL starting current", 4, 8, 6, 0.5, 1, "× FLC")],
    outs=[("is", "Starting current = V0 × DOL current"), ("ts", "Starting torque = V0² × DOL torque"), ("rr", "Voltage ramp rate = (100% − V0) ÷ ramp time"), ("bp", "Bypass contactor closes after")],
    legend=["Back to back thyristor pair in each phase", "Bypass contactor", "Control unit and firing circuit", "Induction motor", "Current sensing for current limit and overload"],
    steps=["On a start command the control unit fires each thyristor pair late in every half cycle, so the motor sees only the initial voltage V0.",
           "The motor draws a reduced starting current, about V0 times the direct on line current, and develops V0² times the direct on line torque.",
           "Over the ramp time the firing delay is cut step by step, so the RMS voltage at the motor rises smoothly towards full line voltage.",
           "Current sensing on the outputs lets the controller hold the ramp if the current reaches the current limit setting.",
           "When the motor is at full voltage and speed the bypass contactor closes, the thyristors stop conducting and the motor runs straight from the line."],
    formula=["Starting current I_start ≈ (V0 ÷ 100) × I_DOL, because locked rotor current is roughly proportional to applied voltage",
             "Starting torque T_start ≈ (V0 ÷ 100)² × T_DOL, because induction motor torque varies with the square of voltage",
             "Ramp rate = (100% − V0) ÷ ramp time, in % of line voltage per second",
             "The firing delay angle α sets the RMS output; α is large at V0 and falls to 0 at the end of the ramp",
             "Example: V0 40%, ramp 10 s, DOL 6 × FLC: I_start = 0.40 × 6 = 2.4 × FLC, T_start = 0.40² = 16% of DOL torque, ramp 6.0 %/s, bypass after 10 s"],
    parts=[("Thyristor pairs", "Two thyristors connected back to back in each phase, one for each half cycle"),
           ("Firing circuit", "Times the gate pulses from the zero crossing of each phase to set the firing delay"),
           ("Bypass contactor", "Shorts the thyristors after the ramp so they do not heat up while running"),
           ("Current sensing", "Current transformers on the outputs for current limit, overload and phase loss protection"),
           ("Heat sink", "Removes the conduction losses of the thyristors during the start")],
    uses=[("Centrifugal pumps", "Soft start and soft stop cut water hammer in long delivery pipelines."),
          ("Fans and blowers", "Bring large inertia fans up to speed with a lower current dip."),
          ("Conveyors", "A gentle torque rise stops belt slip and spillage at start."),
          ("Compressors", "Start unloaded screw and reciprocating compressors without a torque shock.")],
    pros=["Stepless rise of current and torque with no switching transients", "Adjustable initial voltage, ramp time and current limit", "Soft stop option for pumps to reduce water hammer"],
    cons=["Starting torque falls with the square of voltage, so heavy loads may stall", "No speed control; the motor runs at its normal speed after the ramp", "Thyristors create harmonics and heat during the start"],
    tips=["Raise the initial voltage until the shaft starts to turn within a second; too low a setting just heats the motor without moving it.",
          "Use the current limit setting on high inertia fans so the start time stays within the motor and starter thermal rating.",
          "Check that the bypass contactor actually closes at the end of the ramp; a starter left on the thyristors runs hot and may trip.",
          "Set the internal overload to the motor nameplate full load current, and check the starts per hour rating for the duty."],
    faq=[("How is a soft starter different from a VFD?", "A soft starter only varies the voltage at line frequency, so it can reduce starting current but cannot change running speed. A VFD varies both voltage and frequency and can start at full torque with low current and run at any speed."),
         ("Why does the motor hum and not turn at a low initial voltage?", "Torque falls with the square of voltage, so at 30% voltage the motor gives only 9% of its direct on line torque. If that is below the load breakaway torque the rotor stays still, so raise the initial voltage."),
         ("What does the bypass contactor do?", "After the ramp it connects the motor straight to the line. The thyristors then carry no current, so the starter loses almost no heat while the motor runs."),
         ("Can a soft starter reduce water hammer in pumps?", "Yes, a soft stop ramp lowers the voltage gradually so the pump slows down instead of stopping abruptly, which reduces the pressure surge when the check valve closes.")],
    cal=[("electrical/motor-full-load-current-calculator", "Motor Full Load Current Calculator"), ("electrical/motor-torque-calculator", "Motor Torque Calculator")],
    glo=[],
    cmp=[],
    dl=("downloads/engineering-reference-tables/motor-full-load-current-table", "Motor Full Load Current Table"),
    blog=("soft-starter-working-principle", "Soft starter working principle"))

SCENE = r"""
var tc=0,n=0,cur=0,vf=0,st=0,ra=0,hist=[],ready=false,CY=14,RU=8;
function vrms(a){return Math.sqrt(Math.max(0,1-a/Math.PI+Math.sin(2*a)/(2*Math.PI)));}
function alpha(v){if(v>=0.999)return 0;var lo=0,hi=Math.PI;for(var k=0;k<24;k++){var md=(lo+hi)/2;if(vrms(md)>v)lo=md;else hi=md;}return (lo+hi)/2;}
function icur(n,ilr){var k=clamp((0.97-n)/0.97,0,1);return 0.9+(ilr-0.9)*Math.sqrt(k);}
function sim(dt){tc+=dt;var c=tc%CY,v0=(P.v0||40)/100,dol=P.dol||6;
if(c<1){st=0;vf=0;}else if(c<1+RU){st=1;vf=v0+(1-v0)*(c-1)/RU;}else if(c<12.5){st=2;vf=1;}else{st=3;vf=0;}
if(st==1||st==2){var tq=vf*vf;n+=(Math.min(0.97,0.97*clamp((tq-0.12)/0.5,0,1))-n)*1.2*dt;cur=icur(n,vf*dol);}else{n-=n*1.2*dt;cur=0;}
if(n<0)n=0;ra+=n*dt*7;hist.push([tc,vf,cur]);while(hist.length&&tc-hist[0][0]>CY)hist.shift();}
function upd(){var v0=P.v0/100;o('is',m(v0*P.dol,1)+' × FLC');o('ts',m(v0*v0*100,0)+' % of DOL torque');o('rr',m((100-P.v0)/P.rt,1)+' %/s');o('bp',m(P.rt,0)+' s');}
function step(dt){if(!ready){ready=true;for(var k=0;k<800;k++)sim(0.02);}sim(dt);}
function scr(x,y,on){var c=on?'#dc2626':'#94a3b8';rc(x-16,y-11,32,22,on?'#fef2f2':'#fff',c,4);C.fillStyle=c;C.beginPath();C.moveTo(x-7,y-10);C.lineTo(x-7,y-2);C.lineTo(x+3,y-6);C.closePath();C.fill();ln(x+3,y-10,x+3,y-2,c,2);C.beginPath();C.moveTo(x+7,y+2);C.lineTo(x+7,y+10);C.lineTo(x-3,y+6);C.closePath();C.fill();ln(x-3,y+2,x-3,y+10,c,2);}
function draw(){var c=tc%CY,v0=P.v0/100,al=alpha(vf),thy=st==1,byp=st==2,rem=st==1?(1+RU-c)/RU*P.rt:0;
L('Sequence repeats every 14 s; ramp shown as 8 s, curves illustrative',20,22,11,'#5b6576','left');
var ys=[92,154,216],nm=['L1','L2','L3'];
L('Bypass contactor '+(byp?'closed':'open'),160,52,11,byp?'#15803d':'#64748b','left',1);
for(var k=0;k<3;k++){var y=ys[k];L(nm[k],22,y,11,'#1a2333','left',1);ln(40,y,96,y,'#334155',2);ln(96,y-16,96,y+16,'#334155',2);
var on=thy&&Math.sin(T*9+k*2.1)>-0.2;ln(96,y+16,114,y+16,'#334155',2);scr(130,y+16,on);ln(146,y+16,164,y+16,'#334155',2);
ln(96,y-16,122,y-16,'#334155',2);ln(140,y-16,164,y-16,'#334155',2);if(byp)ln(122,y-19,140,y-19,'#16a34a',3);else ln(122,y-28,140,y-19,'#94a3b8',3);
ln(164,y-16,164,y+16,'#334155',2);ln(164,y,250,y,'#334155',2);
C.strokeStyle='#7c3aed';C.lineWidth=2;C.beginPath();C.ellipse(206,y,5,11,0,0,Math.PI*2);C.stroke();
if(thy||byp){var yy=byp?y-16:y+16;for(var j=0;j<3;j++){var f=((T*0.6*(0.4+cur/3)+j/3+k*0.11)%1);var x=40+f*210;var py=x<96||x>164?y:yy;ci(x,py,2.6,'#f59e0b');}}}
rc(250,70,90,170,'#e2e8f0','#475569',10);L('Motor',295,86,11,'#1a2333','center',1);var rx=295,ry=156;ci(rx,ry,34,'#cbd5e1','#475569',2);for(var j=0;j<6;j++){var a=ra+j*Math.PI/3;ln(rx+8*Math.cos(a),ry+8*Math.sin(a),rx+30*Math.cos(a),ry+30*Math.sin(a),'#64748b',3);}ci(rx,ry,7,'#334155');L(m(n*100,0)+'% speed',295,216,11,'#1a2333','center',1);
rc(20,252,230,58,'#eff6ff','#1e63b8',8);L('Control unit',32,265,11,'#1e63b8','left',1);
L(st==0?'Stopped, waiting for start':st==1?'Ramping, '+m(rem,1)+' s of '+m(P.rt,0)+' s left':st==2?'Ramp done, running on bypass':'Stop: motor coasting',32,282,11,'#1a2333','left',1);
L('Firing delay α '+m(thy?al*180/Math.PI:0,0)+'°, output '+m(vf*100,0)+'%',32,298,11,'#1a2333','left',1);
ln(130,252,130,ys[2]+27,'#1e63b8',1,[3,3]);
L('Line current '+m(cur,1)+' × FLC',20,326,12,'#b45309','left',1);L('Initial '+m(P.v0,0)+'%, DOL '+m(P.dol,1)+' × FLC',20,344,11,'#5b6576','left');
// right panel
var gx=368,gw=244;rc(354,40,272,304,'#1a2333',null,8);L('L1 motor voltage',368,58,12,'#e2e8f0','left',1);
var y0=118,A=36;ln(gx,y0,gx+gw,y0,'#475569',1);C.strokeStyle='#4ade80';C.lineWidth=2;C.beginPath();
for(var i=0;i<=gw;i+=2){var th=(i/gw)*4*Math.PI+T*2,hc=((th%Math.PI)+Math.PI)%Math.PI,v=Math.sin(th);var cond=st==2||(st==1&&hc>=al);var yv=y0-A*(cond?v:0);if(st==0||st==3)yv=y0;if(i)C.lineTo(gx+i,yv);else C.moveTo(gx+i,yv);}C.stroke();
C.strokeStyle='#64748b';C.lineWidth=1;C.setLineDash([3,3]);C.beginPath();for(var i=0;i<=gw;i+=2){var th=(i/gw)*4*Math.PI+T*2,yv=y0-A*Math.sin(th);if(i)C.lineTo(gx+i,yv);else C.moveTo(gx+i,yv);}C.stroke();C.setLineDash([]);
L(st==1?'Chopped by firing delay':st==2?'Full sine through bypass':'No output',gx+gw,58,11,'#93c5fd','right');
var TX=function(t){return gx+gw-(tc-t)/CY*gw;};
L('Output voltage, % of line',368,176,11,'#4ade80','left',1);var vb=246,vh=56;ln(gx,vb,gx+gw,vb,'#475569',1);ln(gx,vb-vh,gx+gw,vb-vh,'#475569',1,[3,3]);ln(gx,vb-vh*v0,gx+gw,vb-vh*v0,'#93c5fd',1,[4,4]);L('V0 '+m(P.v0,0)+'%',gx+gw,vb-vh*v0+9,11,'#93c5fd','right');
C.strokeStyle='#4ade80';C.lineWidth=2;C.beginPath();hist.forEach(function(h,k){var x=TX(h[0]),y=vb-h[1]*vh;if(k)C.lineTo(x,y);else C.moveTo(x,y);});C.stroke();
L('Line current, × FLC',368,262,11,'#fbbf24','left',1);var cb=330,chh=56,sc=chh/Math.max(P.dol,1);ln(gx,cb,gx+gw,cb,'#475569',1);ln(gx,cb-P.dol*sc,gx+gw,cb-P.dol*sc,'#f87171',1,[4,4]);L('DOL '+m(P.dol,1),gx+gw,cb-P.dol*sc-8,11,'#f87171','right');
C.strokeStyle='#fbbf24';C.lineWidth=2;C.beginPath();hist.forEach(function(h,k){var x=TX(h[0]),y=cb-h[2]*sc;if(k)C.lineTo(x,y);else C.moveTo(x,y);});C.stroke();
mk(1,100,ys[0]+34);mk(2,131,50);mk(3,236,296);mk(4,328,100);mk(5,224,ys[2]+24);}
"""
