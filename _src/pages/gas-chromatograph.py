PAGE = dict(
    slug="gas-chromatograph", grp="Analytical", name="Process Gas Chromatograph", kw="How a Process Gas Chromatograph Works",
    title="How a Process Gas Chromatograph Works: Animation and Formula",
    desc="How a process gas chromatograph works, animated: a sample plug rides the carrier gas through the column, splits into peaks and the detector measures each one.",
    h1="How a Process Gas Chromatograph Works",
    hero="Change the column dead time, the column plate number and the amount of component B in the sample. Watch the three components travel through the column at different speeds and see the peaks grow on the chromatogram.",
    quick="A process gas chromatograph injects a small, fixed volume of sample into a stream of carrier gas that flows through a column. Each component is held back by the column packing for its own time, so the components leave one after another and a detector turns each one into a peak whose area gives the concentration.",
    intro=["A process gas chromatograph, often called a process GC, is an online analyzer that measures several components of a gas or vaporised liquid stream in one analysis. It runs in cycles of a few minutes and updates every component value at the end of each cycle.",
           "The heart of the analyzer is the column, a long thin tube filled or coated with a stationary phase. Components that interact strongly with the stationary phase move slowly, and components that interact weakly move almost as fast as the carrier gas.",
           "A detector at the column outlet, usually a thermal conductivity detector or a flame ionisation detector, sees each component pass as a peak. The controller identifies each peak by its retention time and converts its area into a concentration using a calibration standard."],
    sliders=[("tm", "Column dead time tM (set by carrier flow)", 10, 40, 20, 1, 0, "s"),
             ("n", "Column plate number N", 25, 2500, 400, 25, 0, ""),
             ("c", "Component B in the sample", 0, 10, 4, 0.1, 1, "% mol")],
    outs=[("tr", "Retention times A, B, C (k = 0.5, 1.5, 3.0)"), ("rs", "Resolution between A and B"), ("cy", "Analysis cycle (last peak + 20 s)"), ("ma", "Component B output, 0 to 10 % range")],
    legend=["Carrier gas supply", "Sample injection valve with sample loop", "Column inside the heated oven", "Thermal conductivity detector", "Controller: peak integration and 4 to 20 mA output", "Chromatogram with peaks A, B and C"],
    steps=["Carrier gas such as helium, hydrogen or nitrogen flows continuously through the sample valve, the column and the detector.",
           "At the start of each cycle the sample valve switches and pushes a small, fixed volume of sample from the sample loop into the carrier gas.",
           "Inside the heated column each component spends part of its time held in the stationary phase, so the components separate into bands that move at different speeds.",
           "As each band leaves the column the detector signal rises and falls, drawing a peak on the chromatogram at that component's retention time.",
           "The controller integrates each peak area, multiplies it by the response factor found during calibration and sends the concentrations as 4 to 20 mA or digital values."],
    formula=["Retention time: tR = tM × (1 + k), where tM is the dead time and k is the retention factor of the component",
             "Peak width at the base: w = 4 × tR ÷ √N, where N is the plate number of the column",
             "Resolution: Rs = 2 × (tR2 − tR1) ÷ (w1 + w2); Rs of 1.5 or more means the peaks are separated to the baseline",
             "External standard: C = C std × A ÷ A std, then output = 4 + 16 × C ÷ range (mA)",
             "Example: tM = 20 s and k = 0.5, 1.5, 3.0 give tR = 30, 50 and 80 s; N = 400 gives w = 6 s and 10 s, so Rs = 2 × 20 ÷ 16 = 2.5; B at 4 % on a 0 to 10 % range gives 4 + 16 × 0.4 = 10.4 mA"],
    parts=[("Sample conditioning system", "Filters, regulates and vaporises the sample so a clean, steady stream reaches the valve"),
           ("Sample and column switching valves", "Inject a fixed volume of sample and backflush heavy components off the column"),
           ("Column and oven", "Separate the components; the oven holds the column at a steady temperature so retention times repeat"),
           ("Detector", "Thermal conductivity or flame ionisation detector that converts each component into an electrical peak"),
           ("Controller", "Times the valves, identifies and integrates the peaks and sends the results to the DCS")],
    uses=[("Natural gas quality", "Measuring methane, ethane, propane and heavier components to calculate calorific value."),
          ("Distillation column control", "Measuring key impurities in column overhead and bottoms products."),
          ("Olefin and refinery units", "Checking product purity and feed composition of cracker and reformer streams."),
          ("Hydrogen and fuel gas", "Measuring hydrogen purity and fuel gas composition for burners and recycle loops.")],
    pros=["Measures many components in one analyzer and one sample", "Each component is identified by its own retention time, so the method is highly specific", "Detects low concentrations as well as main components in the same stream"],
    cons=["Results are updated only once per cycle, which adds dead time to control loops", "Needs carrier gas, calibration gas and a well maintained sample system", "Complex valves and columns need skilled maintenance and an analyzer shelter"],
    tips=["Watch the retention times on the chromatogram; a steady shift points to a change in carrier flow, oven temperature or column condition.",
          "Keep the sample line short and fast; the sample lag time adds directly to the analysis cycle seen by the control loop.",
          "Run the calibration blend through the same sample path as the process sample so the response factors stay valid.",
          "Check the carrier gas cylinder pressure and purity regularly; running out of carrier gas stops the analysis and can damage a thermal conductivity detector."],
    faq=[("What is retention time in a gas chromatograph?", "It is the time from injection until the peak of a component reaches the detector. Under fixed column temperature and carrier flow it repeats closely, so the controller uses it to identify each component."),
         ("Why does a process GC need a carrier gas?", "The carrier gas moves the sample through the column and the detector. It must be pure and inert to the sample, and its flow sets how fast all components travel."),
         ("What does the plate number of a column mean?", "It describes how sharp the peaks are. A higher plate number gives narrower peaks, so components that come out close together are still separated."),
         ("How often does a process GC update its readings?", "Once per analysis cycle. The cycle time depends on the slowest component that must leave the column, so heavy components are often backflushed to keep the cycle short.")],
    cal=[("analytical/sample-line-lag-time-calculator", "Sample Line Lag Time Calculator"), ("analytical/gas-mixture-molecular-weight-calculator", "Gas Mixture Molecular Weight Calculator"), ("analytical/span-gas-dilution-calculator", "Span Gas Dilution Calculator")],
    glo=[("gas-chromatograph", "Gas Chromatograph"), ("sample-conditioning-system", "Sample Conditioning System"), ("sample-lag-time", "Sample Lag Time"), ("analyser-shelter", "Analyser Shelter")],
    cmp=[],
    tool=[("tools/practice-tests/process-analyser-quiz", "Process Analyser Quiz")],
    blog=("gas-chromatograph-basics-process-analytics", "Gas chromatograph basics for process analytics"))

SCENE = r"""
var KS=[0.5,1.5,3.0],COL=['#1e63b8','#d9622b','#16a34a'],NM=['A','B','C'],t=0,mol=[],pre=0;
for(var j=0;j<3;j++)for(var i=0;i<26;i++){var u=Math.random(),v=Math.random();mol.push({c:j,z:Math.sqrt(-2*Math.log(u+1e-9))*Math.cos(6.283*v),y:(Math.random()-0.5)*6});}
function tr(j){return P.tm*(1+KS[j]);}
function wd(j){return 4*tr(j)/Math.sqrt(P.n);}
function cyc(){return tr(2)+20;}
function cc(j){return j==1?P.c:(j==0?6:3);}
function upd(){o('tr',m(tr(0),0)+', '+m(tr(1),0)+', '+m(tr(2),0)+' s');o('rs',m(2*(tr(1)-tr(0))/(wd(0)+wd(1)),2));o('cy',m(cyc(),0)+' s');o('ma',m(4+16*P.c/10,1)+' mA');}
function step(dt){t+=dt*cyc()/8;if(t>cyc())t=0;}
var SEG=[[190,80,450,80],[450,100,20,-1],[450,120,190,120],[190,140,20,1],[190,160,450,160]];
var LT=260*3+2*Math.PI*20;
function pos(s){var d=s*LT;if(d<260)return[190+d,80];d-=260;var a=Math.PI*20;if(d<a){var g=-Math.PI/2+d/20;return[450+20*Math.cos(g),100+20*Math.sin(g)];}d-=a;if(d<260)return[450-d,120];d-=260;if(d<a){var g=-Math.PI/2-d/20;return[190+20*Math.cos(g),140+20*Math.sin(g)];}d-=a;return[190+Math.min(d,260),160];}
function sig(x){var s=0;for(var j=0;j<3;j++){var sd=tr(j)/Math.sqrt(P.n);s+=cc(j)/(sd*2.5066)*Math.exp(-0.5*Math.pow((x-tr(j))/sd,2));}return s;}
function draw(){var inj=t<cyc()*0.04;
L('Molecules drawn large; one analysis cycle shown in about 8 s; k values illustrative',20,22,11,'#5b6576','left');
rc(24,60,40,96,'#e2e8f0','#475569',14);rc(36,50,16,12,'#475569');L('Carrier',44,170,11,'#1a2333','center',1);L('gas',44,183,11,'#1a2333','center',1);
ln(64,105,92,105,'#64748b',4);C.lineDashOffset=-T*30;ln(64,105,92,105,'#bfdbfe',2,[4,6]);C.lineDashOffset=0;
rc(92,84,56,44,inj?'#fff1e9':'#f8fafc',inj?'#d9622b':'#475569',8);ci(120,106,12,null,'#334155',2);ln(120,106,120+10*Math.cos(inj?0.8:-0.8),106+10*Math.sin(inj?0.8:-0.8),'#334155',2);L('Valve',120,140,11,'#1a2333','center',1);
ln(108,84,108,46,'#16a34a',3);ln(132,84,132,46,'#16a34a',3);C.lineDashOffset=-T*25;ln(108,48,108,82,'#bbf7d0',1.5,[3,5]);C.lineDashOffset=0;L('Sample in, out',120,38,11,'#16a34a','center',1);
rc(166,52,316,134,'#fff7ed','#a8620a',10);L('Column oven',474,64,11,'#a8620a','right',1);
ln(148,106,172,106,'#64748b',3);ln(172,106,172,80,'#64748b',3);ln(172,80,190,80,'#64748b',3);
C.strokeStyle='#94a3b8';C.lineWidth=7;C.beginPath();for(var q=0;q<=200;q++){var p=pos(q/200);if(q)C.lineTo(p[0],p[1]);else C.moveTo(p[0],p[1]);}C.stroke();
C.strokeStyle='#e2e8f0';C.lineWidth=3;C.stroke();
mol.forEach(function(p){var ta=tr(p.c)+p.z*tr(p.c)/Math.sqrt(P.n);if(ta<1)ta=1;var s=t/ta;if(s>=1||t<=0)return;var xy=pos(s);ci(xy[0],xy[1]+p.y*0.4,3.4,COL[p.c]);});
ln(450,160,520,160,'#64748b',3);ln(520,160,520,186,'#64748b',3);
var lead=sig(t),mx=Math.max(sig(tr(0)),sig(tr(1)),sig(tr(2)));
rc(494,186,62,36,lead/mx>0.05?'#fde68a':'#f8fafc','#475569',6);L('TCD',525,204,12,'#1a2333','center',1);
ln(556,204,590,204,'#64748b',2);L('vent',594,204,11,'#5b6576','left');
rc(494,48,136,96,'#1a2333',null,8);L('GC controller',562,62,11,'#cbd5e1','center',1);
for(var j=0;j<3;j++){var done=t>tr(j)+2*tr(j)/Math.sqrt(P.n);L(NM[j]+': '+(done?m(cc(j),1)+' %':'...'),506,82+j*16,11,done?'#fde68a':'#94a3b8','left',1);}
L('B out '+m(4+16*P.c/10,1)+' mA',562,132,11,'#bbf7d0','center',1);
C.setLineDash([3,4]);ln(525,186,525,146,'#d9622b',1.5,[3,4]);C.setLineDash([]);
var gx0=40,gx1=620,gy0=246,gy1=334,TX=function(x){return gx0+x/cyc()*(gx1-gx0);};
rc(gx0,gy0,gx1-gx0,gy1-gy0,'#f8fafc','#e2e8f0');L('Detector signal',gx0,gy0-10,11,'#1a2333','left',1);L('0 to '+m(cyc(),0)+' s',gx1,gy0-10,11,'#5b6576','right');
for(var j=0;j<3;j++){var x=TX(tr(j));ln(x,gy0+2,x,gy1,COL[j],1,[3,4]);L(NM[j],x+8,gy0+12,11,COL[j],'left',1);}
C.strokeStyle='#1a2333';C.lineWidth=2;C.beginPath();for(var q=0;q<=400;q++){var x=q/400*t;var y=gy1-4-sig(x)/mx*(gy1-gy0-26);if(q)C.lineTo(TX(x),y);else C.moveTo(TX(x),y);}C.stroke();
ci(TX(t),gy1-4-lead/mx*(gy1-gy0-26),3.5,'#d9622b');
mk(1,44,124);mk(2,148,84);mk(3,320,100);mk(4,478,204);mk(5,618,92);mk(6,gx0+16,gy1-16);}
"""
