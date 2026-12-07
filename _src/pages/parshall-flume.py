PAGE = dict(
    slug="parshall-flume", grp="Flow", name="Parshall Flume", kw="How a Parshall Flume Works",
    title="How a Parshall Flume Works: Animated Diagram and Formula",
    desc="How a Parshall flume works, animated: water speeds up through the narrow throat, one upstream head Ha gives the flow, and Hb checks submergence.",
    h1="How a Parshall Flume Works",
    hero="Change the throat width, the upstream head Ha and the downstream head Hb. Watch the water accelerate through the throat and see when tailwater rises far enough to submerge the flume and spoil the reading.",
    quick="A Parshall flume is a fixed open channel structure with a converging inlet, a short throat whose floor slopes down, and a diverging outlet. The narrowing forces the flow through critical depth, so a single level reading Ha in the inlet gives the flow rate from a calibrated equation.",
    intro=["Open channels such as effluent drains, canals and treatment plant inlets have no pipe to fit a meter in. A flume solves this by shaping the channel so that the water level at one point depends only on the flow rate.",
           "In a Parshall flume the side walls converge and the floor drops in the throat, so the flow speeds up and passes through critical depth near the crest. Under free flow the level upstream is then fixed by the flow alone, whatever happens downstream.",
           "The head Ha is measured at a point two thirds of the converging wall length upstream of the crest, usually with an ultrasonic or radar level sensor or a float in a stilling well. Dimensions and rating equations for each throat size are standardised in ISO 9826 and ASTM D1941."],
    sliders=[("w", "Throat width", 1, 4, 2, 1, 0, "ft"), ("ha", "Upstream head Ha", 0.05, 0.6, 0.30, 0.01, 2, "m"), ("hb", "Downstream head Hb", 0, 0.6, 0.15, 0.01, 2, "m")],
    outs=[("wm", "Throat width in mm"), ("q", "Free flow discharge"), ("s", "Submergence Hb ÷ Ha"), ("st", "Flow condition")],
    legend=["Converging inlet section with a level floor", "Level sensor at the Ha point, two thirds of the inlet length before the crest", "Crest at the start of the throat", "Throat with the floor sloping down", "Diverging outlet section", "Hb tap near the end of the throat for the submergence check"],
    steps=["Water enters the converging section, where the side walls narrow and the floor stays level.",
           "At the crest the floor drops into the throat, the flow speeds up and passes through critical depth.",
           "Because of this control section, the upstream water level Ha depends only on the flow rate as long as the flume runs free.",
           "A level sensor measures Ha at the standard point in the converging section, and the flow is calculated from the rating equation for that throat width.",
           "Downstream head Hb is compared with Ha; above the submergence limit the tailwater backs up into the throat and a correction or a different flume is needed."],
    formula=["Free flow: Q = 4 W × Ha^n with n = 1.522 × W^0.026, for W and Ha in ft and Q in ft³/s (throats 1 to 8 ft)",
             "In SI with Ha in m and Q in m³/s: Q = 0.691 × Ha^1.522 (1 ft), 1.428 × Ha^1.550 (2 ft), 2.184 × Ha^1.566 (3 ft)",
             "Free flow limit for 1 to 8 ft throats: submergence S = Hb ÷ Ha below 0.70",
             "Above that limit the actual flow is less than the free flow equation gives, and a submergence correction from the standard is needed",
             "Example: W = 2 ft (610 mm), Ha = 0.30 m: Q = 8 × (0.984 ft)^1.550 = 7.81 ft³/s = 0.221 m³/s = 221.0 L/s = 795.7 m³/h; Hb = 0.15 m gives S = 0.50, free flow"],
    parts=[("Converging section", "Inlet with walls that narrow toward the throat and a level floor where Ha is measured"),
           ("Throat", "Short parallel walled section whose floor slopes down; its width W sets the rating"),
           ("Diverging section", "Outlet with walls that widen and a floor that rises, returning the water to the channel"),
           ("Head measurement", "Ultrasonic or radar sensor above the Ha point, or a float or bubbler in a stilling well"),
           ("Flow transmitter", "Converts head to flow with the rating equation and totalises the volume")],
    uses=[("Sewage and effluent", "Inlet and outlet flow of treatment plants and discharge points to rivers."),
          ("Irrigation canals", "Measuring water delivered to farm channels and distributaries."),
          ("Industrial drains", "Cooling water return, storm water and process effluent channels."),
          ("Raw water intakes", "Open channel flow at pump stations and water works inlets.")],
    pros=["No moving parts and very little head loss", "Self cleaning, so solids and silt pass through", "Works in partly submerged conditions with a correction"],
    cons=["Must be built and levelled exactly to the standard dimensions", "Accuracy depends on the level measurement at low heads", "Large structure that is costly to install in an existing channel"],
    tips=["Check that the floor of the converging section is truly level across and along; a tilted crest changes the rating.",
          "Mount the level sensor exactly over the Ha point, two thirds of the converging wall length upstream of the crest, not over the throat.",
          "Set the level zero at the crest elevation, not the channel bottom, and verify it with a staff gauge.",
          "Watch Hb during high flows; if tailwater exceeds the submergence limit, either apply the correction or raise the flume."],
    faq=[("Why does a Parshall flume need only one level reading?", "In free flow the water passes through critical depth in the throat, which acts as a control. The upstream level then depends only on the flow rate, so Ha alone gives Q."),
         ("What is submergence in a Parshall flume?", "It is the ratio Hb ÷ Ha. When tailwater rises above the limit, about 0.70 for 1 to 8 ft throats, the downstream level affects the upstream head and the free flow equation reads too high."),
         ("Where is Ha measured in a Parshall flume?", "At a point in the converging section two thirds of the wall length upstream of the crest, measured from the crest elevation as zero."),
         ("Flume or weir: which is better?", "A weir is cheaper and accurate in clean water but causes more head loss and traps silt. A flume has low head loss and passes solids, so it suits sewage and dirty channels.")],
    cal=[("flow/parshall-flume-calculator", "Parshall Flume Calculator"), ("flow/weir-flow-calculator", "Weir Flow Calculator"), ("level/ultrasonic-level-calculator", "Ultrasonic Level Calculator")],
    glo=[("flow-totalizer", "Flow Totalizer"), ("ultrasonic-level-transmitter", "Ultrasonic Level Transmitter")],
    cmp=[],
    tool=[("tools/practice-tests/flow-measurement-quiz", "Flow Measurement Quiz")],
    blog=("parshall-flume-open-channel-flow", "Parshall flume for open channel flow"))

SCENE = r"""
var Yc=210,S=220,X0=60,XC=280,XT=360,XE=520,pt=[],pl=[];for(var i=0;i<130;i++)pt.push([20+Math.random()*600,Math.random()]);for(var i=0;i<40;i++)pl.push([20+Math.random()*600,Math.random()*2-1]);
function qf(){var n=1.522*Math.pow(P.w,0.026);return 4*P.w*Math.pow(P.ha/0.3048,n)*0.0283168;}
function sub(){return P.ha>0?P.hb/P.ha:0;}
function upd(){var q=qf(),s=sub();o('wm',m(P.w*304.8,0)+' mm');o('q',m(q*1000,1)+' L/s ('+m(q*3600,1)+' m³/h)');o('s',m(s,2));o('st',s<0.7?'Free flow: Ha alone gives Q':'Submerged: apply a correction');}
function fl(x){if(x<XC)return Yc;if(x<XT)return Yc+40*(x-XC)/(XT-XC);if(x<XE)return Yc+40-30*(x-XT)/(XE-XT);return Yc+10;}
function sf(x){var yA=Yc-P.ha*S,yT=Yc-P.hb*S,free=sub()<0.7,yL=free?Math.max(yT,Yc+24-0.25*P.ha*S):yT+0.12*(yA-yT)*0.3,y;
if(x<230)y=yA;else if(x<XT)y=yA+(yL-yA)*sm((x-230)/(XT-230));else if(free){var xj=430+(P.hb/0.6)*-50;y=x<xj?yL:yL+(yT-yL)*sm((x-xj)/16);}else y=yL+(yT-yL)*sm((x-XT)/80);
y+=1.5*Math.sin(x/14+T*4);return Math.min(y,fl(x)-3);}
function hw(x){if(x<X0)return 34;if(x<XC)return 34-(34-hw0())*(x-X0)/(XC-X0);if(x<XT)return hw0();if(x<XE)return hw0()+(22-hw0())*(x-XT)/(XE-XT);return 26;}
function hw0(){return 6+3*P.w;}
function step(dt){var q=qf();for(var i=0;i<pt.length;i++){var p=pt[i],d=Math.max(6,fl(p[0])-sf(p[0])),w=hw(p[0]);p[0]+=(20+q*90)*dt*(60/d)*(18/w)*0.6;if(p[0]>620){p[0]=20;p[1]=Math.random();}}
for(var i=0;i<pl.length;i++){var p=pl[i];p[0]+=(20+q*90)*dt*(18/hw(p[0]))*0.8;if(p[0]>620){p[0]=20;p[1]=Math.random()*2-1;}}}
function draw(){
L('Vertical scale exaggerated; flow slowed down',20,22,11,'#5b6576','left');
C.fillStyle='#bfdbfe';C.beginPath();C.moveTo(20,fl(20));for(var x=20;x<=620;x+=4)C.lineTo(x,sf(x));for(var x=620;x>=20;x-=4)C.lineTo(x,fl(x));C.closePath();C.fill();
C.strokeStyle='#1e3a8a';C.lineWidth=2;C.beginPath();for(var x=20;x<=620;x+=4){if(x==20)C.moveTo(x,sf(x));else C.lineTo(x,sf(x));}C.stroke();
C.fillStyle='#1e63b8';for(var i=0;i<pt.length;i++){var p=pt[i],a=sf(p[0]),b=fl(p[0]);C.fillRect(p[0]-1.5,a+3+p[1]*(b-a-6)-1.5,3,3);}
C.fillStyle='#9aa5b8';C.beginPath();C.moveTo(20,fl(20));for(var x=20;x<=620;x+=4)C.lineTo(x,fl(x));C.lineTo(620,fl(620)+14);for(var x=620;x>=20;x-=4)C.lineTo(x,fl(x)+14);C.closePath();C.fill();
ln(20,Yc,250,Yc,'#475569',1,[4,4]);L('crest level = zero of Ha',24,Yc+26,11,'#475569','left');
var xa=X0+(XC-X0)/3,yA=Yc-P.ha*S;rc(xa-22,40,44,18,'#1a2333',null,4);L('Level',xa,49,11,'#fff','center',1);
for(var k=0;k<3;k++){var u=((T*1.2+k/3)%1),yy=58+u*(yA-62);C.strokeStyle='rgba(30,99,184,'+(1-u)+')';C.lineWidth=1.5;C.beginPath();C.arc(xa,yy,8+u*6,0.4,Math.PI-0.4);C.stroke();}
ar(xa+30,Yc,xa+30,yA+3,'#b02a52',2);ar(xa+30,yA,xa+30,Yc-3,'#b02a52',2);L('Ha = '+m(P.ha,2)+' m',xa+36,(Yc+yA)/2,12,'#b02a52','left',1);
var xb=XT-12,yB=Yc-P.hb*S;ln(xb,fl(xb),xb,Math.min(yB,fl(xb)-2),'#7c3aed',2,[3,3]);L('Hb',xb+4,Math.min(yB,fl(xb)-10)-10,12,'#7c3aed','left',1);
ar(26,Yc-14,62,Yc-14,'#1a2333',2);L('Flow',44,Yc-26,12,'#1a2333','center',1);
L('Converging',190,Yc+26,11,'#5b6576','center',1);L('Throat',(XC+XT)/2,Yc+66,11,'#5b6576','center',1);L('Diverging',(XT+XE)/2+20,Yc+52,11,'#5b6576','center',1);
var py=318;L('Plan view',20,py-42,11,'#5b6576','left',1);
C.fillStyle='#bfdbfe';C.beginPath();C.moveTo(20,py-hw(20));for(var x=20;x<=620;x+=4)C.lineTo(x,py-hw(x));for(var x=620;x>=20;x-=4)C.lineTo(x,py+hw(x));C.closePath();C.fill();
C.strokeStyle='#475569';C.lineWidth=3;[-1,1].forEach(function(sg){C.beginPath();for(var x=20;x<=620;x+=4){if(x==20)C.moveTo(x,py+sg*hw(x));else C.lineTo(x,py+sg*hw(x));}C.stroke();});
C.fillStyle='#1e63b8';for(var i=0;i<pl.length;i++){var p=pl[i];C.fillRect(p[0]-1.5,py+p[1]*(hw(p[0])-3)-1.5,3,3);}
ci(xa,py,4,'#b02a52');ln(XC,py-hw0(),XC,py+hw0(),'#1a2333',1.5,[3,3]);
mk(1,240,Yc+26);mk(2,xa-36,49);mk(3,XC,Yc+16);mk(4,300,Yc+40);mk(5,XE-40,Yc+30);mk(6,xb-18,fl(xb)-10);}
"""
