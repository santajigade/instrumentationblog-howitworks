import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'
NAVY = '#1a2b4a'

def dot(s, x, y, c=NAVY, r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke=NAVY, sw=2.5, rx=0, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def circ(s, x, y, r, fill='#ffffff', stroke=NAVY, sw=2.5, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def poly(s, pts, fill, stroke=NAVY, sw=2.5):
    s.raw(f'<polygon points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def dbl(s, x1, y1, x2, y2, c=NAVY, w=2.5):
    s.raw(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" marker-start="url(#ah)" marker-end="url(#ah)"/>')
def table(s, x0, y0, cols, rows, A, A2, L, rh=48, size=17):
    x = x0
    tw = sum(w for w, _ in cols)
    rect(s, x0, y0, tw, rh, A2, A2, 2, 0)
    for w, h in cols:
        s.t(x + w / 2, y0 + rh / 2 + 6, h, 18, '#ffffff', 'bold'); x += w
    for i, r in enumerate(rows):
        y = y0 + rh * (i + 1)
        rect(s, x0, y, tw, rh, L if i % 2 == 0 else '#ffffff', A2, 1.5, 0)
        x = x0
        for j, ((w, _), v) in enumerate(zip(cols, r)):
            s.t(x + w / 2, y + rh / 2 + 6, v, size, A2, 'bold' if j == 0 else 'normal'); x += w
    x = x0
    for w, _ in cols[:-1]:
        x += w; s.ln(x, y0, x, y0 + rh * (len(rows) + 1), A2, 1.5)
def lab(s, x, y, t, c=NAVY, anchor='middle', size=17, w='normal'): s.t(x, y, t, size, c, w, anchor)
def yes(s, x, y, a='start'): s.t(x, y, 'Yes', 17, GREEN, 'bold', a)
def no(s, x, y, a='start'): s.t(x, y, 'No', 17, RED, 'bold', a)
def zz_h(s, x1, x2, y, c, n=6, a=8):
    st = (x2 - x1) / n
    pts = [(x1, y)] + [(x1 + st * (i + 0.5), y + (a if i % 2 == 0 else -a)) for i in range(n)] + [(x2, y)]
    s.pl(pts, c, 2.5, False)
def coil_v(s, x, y1, y2, c, n=5, side=1):
    st = (y2 - y1) / n
    d = f'M {x} {y1} ' + ' '.join(f'a {st/2} {st/2} 0 0 {1 if side > 0 else 0} 0 {st}' for _ in range(n))
    s.raw(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="2.5"/>')
DIA = '#fff7e6'

# ================= 1. Ultrasonic flow meter =================
slug = 'how-ultrasonic-flow-meter-works'
A, A2, L = '#0d9488', '#134e4a', '#f0fdfa'

s = S(540, 'Transit time ultrasonic flow meter working principle with upstream and downstream transducers and diagonal sound path')
s.head('Transit Time Ultrasonic Flow Meter Working Principle', A2)
rect(s, 40, 130, 480, 180, L, L, 1)
s.ln(40, 130, 520, 130, GREY, 6); s.ln(40, 310, 520, 310, GREY, 6)
s.ln(50, 220, 510, 220, GREY, 1.5, '8 6')
rect(s, 125, 95, 50, 35, A, A2, 2, 4); lab(s, 150, 119, 'A', '#ffffff', 'middle', 18, 'bold')
rect(s, 385, 310, 50, 35, A, A2, 2, 4); lab(s, 410, 334, 'B', '#ffffff', 'middle', 18, 'bold')
dbl(s, 156, 136, 404, 304, A2, 3)
ang = math.atan2(180, 260)
s.raw(f'<path d="M 320 220 A 40 40 0 0 1 {280 + 40 * math.cos(ang):.1f} {220 + 40 * math.sin(ang):.1f}" fill="none" stroke="{RED}" stroke-width="2.5"/>')
lab(s, 338, 238, 'θ', RED, 'middle', 20, 'bold')
lab(s, 222, 160, 'L', A2, 'middle', 20, 'bold')
lab(s, 300, 175, 'A to B with flow: t_AB', A2, 'start', 17, 'bold')
lab(s, 55, 292, 'B to A against flow: t_BA', RED, 'start', 17, 'bold')
s.ar(60, 362, 300, 362, A, 3.5); lab(s, 312, 368, 'Flow direction', A2, 'start', 17, 'bold')
for i, t in enumerate(['A  Upstream transducer', 'B  Downstream transducer', 'θ  Angle to pipe axis', 'L  Acoustic path length']):
    lab(s, 545, 160 + i * 38, t, NAVY, 'start')
s.box(40, 400, 720, 125, ['V = (L / 2 cos θ) × (t_BA minus t_AB) / (t_AB × t_BA)', 'No flow: t_AB equals t_BA. Flow makes t_BA longer than t_AB', 'Flow Q = V × A, so set the real pipe inside diameter'], '#ffffff', A2, size=18)
fig(slug, 'ultrasonic-flow-meter-transit-time-principle-diagram',
    'Ultrasonic flow meter transit time principle diagram with transducers A and B and velocity formula',
    'Diagram by Instrumentation Blog of the transit time principle: the pulse from A to B with the flow arrives sooner than the pulse from B to A against it.',
    'Transit-Time Principle: How It Works', s.svg())

s = S(600, 'Ultrasonic flow meter selection flowchart choosing Doppler, clamp on or inline multipath transit time')
s.head('Ultrasonic Flow Meter Selection Flowchart', A2)
s.box(290, 52, 220, 48, ['Define fluid and duty'], L, A2, size=18)
s.ar(400, 100, 400, 118)
s.dia(400, 165, 220, 90, ['Clean liquid', 'or gas?'], DIA, A2, 18)
s.ar(290, 165, 234, 165); no(s, 262, 155, 'middle')
s.box(30, 118, 200, 96, ['Doppler meter', 'Needs particles', 'or bubbles', '±2% to ±5%'], '#ffffff', RED, size=17)
s.ar(400, 210, 400, 243); yes(s, 410, 232)
s.dia(400, 290, 220, 90, ['Custody', 'transfer?'], DIA, A2, 18)
s.ar(510, 290, 558, 290); yes(s, 534, 280, 'middle')
s.box(560, 245, 220, 90, ['Inline multipath', '4 paths or more', '±0.2% to ±0.5%'], '#ffffff', A2, size=17)
s.ar(400, 335, 400, 368); no(s, 410, 357)
s.dia(400, 415, 220, 90, ['Can the pipe', 'be cut?'], DIA, A2, 18)
s.ar(510, 415, 558, 415); yes(s, 534, 405, 'middle')
s.box(560, 375, 220, 80, ['Inline transit time', '±0.5% to ±1%'], '#ffffff', A2, size=17)
s.ar(290, 415, 234, 415); no(s, 262, 405, 'middle')
s.box(30, 370, 200, 90, ['Clamp on', 'transit time', '±1% to ±2%'], '#ffffff', A2, size=17)
s.box(100, 505, 600, 75, ['For every type', 'Straight run 10D upstream, 5D downstream, pipe full'], L, A2, size=18)
fig(slug, 'ultrasonic-flow-meter-selection-flowchart',
    'Flowchart for choosing Doppler, clamp on or inline multipath transit time meters by fluid',
    'Diagram by Instrumentation Blog of a selection flow: clean fluids get transit time meters, dirty or aerated fluids get Doppler, and custody transfer needs 4 path inline meters.',
    'Ultrasonic Flow Meter Selection Guide', s.svg())

s = S(600, 'Ultrasonic flow meter upstream straight pipe run requirements chart by disturbance type')
s.head('Ultrasonic Flow Meter Straight Pipe Run Requirements', A2)
rows = [('Single elbow, one plane', 10, 10), ('Fully open gate or ball valve', 10, 15), ('Two elbows, same plane', 15, 15),
        ('Reducer upstream', 15, 15), ('Two elbows, different planes', 20, 25), ('Pump discharge', 25, 30), ('Partially open control valve', 30, 50)]
X0, SC = 300, 7
for i, (n, lo, hi) in enumerate(rows):
    y = 80 + i * 52
    lab(s, 290, y + 24, n, NAVY, 'end')
    rect(s, X0, y + 6, lo * SC, 26, A, A, 1)
    if hi > lo: rect(s, X0 + lo * SC, y + 6, (hi - lo) * SC, 26, '#99f6e4', A, 1.5)
    lab(s, X0 + hi * SC + 10, y + 25, f'{lo}D' if hi == lo else f'{lo}D to {hi}D', A2, 'start', 17, 'bold')
ya = 80 + 7 * 52 + 4
s.ln(X0, 80, X0, ya, GREY, 2); s.ln(X0, ya, X0 + 350, ya, GREY, 2)
for d in range(0, 51, 10):
    s.ln(X0 + d * SC, ya, X0 + d * SC, ya + 8, GREY, 2); lab(s, X0 + d * SC, ya + 28, str(d), GREY)
lab(s, 475, ya + 54, 'Upstream straight pipe, pipe diameters D', GREY)
s.box(40, 522, 720, 62, ['Rule: at least 10D upstream and 5D downstream, pipe running full'], L, A2, size=18)
fig(slug, 'ultrasonic-flow-meter-straight-pipe-run-chart',
    'Ultrasonic flow meter upstream straight pipe run chart for elbows, valves, reducers and pump discharge',
    'Diagram by Instrumentation Blog showing the upstream straight run each disturbance needs, from 10D after a single elbow to 30D to 50D after a partly open control valve.',
    'Installation Requirements: Straight Pipe Runs', s.svg())

# ================= 2. Magnetometer =================
slug = 'what-is-a-magnetometer'
A, A2, L = '#4f46e5', '#312e81', '#eef2ff'

s = S(560, 'Hall effect magnetometer working principle with control current, magnetic field into the slab and Hall voltage')
s.head('Hall Effect Magnetometer Working Principle', A2)
rect(s, 150, 150, 300, 150, L, A2, 3, 4)
for x in (210, 300, 390):
    circ(s, x, 225, 12, '#ffffff', A, 2)
    s.ln(x - 8, 217, x + 8, 233, A, 2); s.ln(x - 8, 233, x + 8, 217, A, 2)
lab(s, 300, 262, 'Field B into the slab', A, 'middle', 17, 'bold')
for x in range(180, 430, 40):
    circ(s, x, 167, 9, '#ffffff', RED, 2); s.ln(x - 5, 167, x + 5, 167, RED, 2); s.ln(x, 162, x, 172, RED, 2)
    circ(s, x, 284, 9, '#ffffff', NAVY, 2); s.ln(x - 5, 284, x + 5, 284, NAVY, 2)
s.ar(60, 225, 148, 225, A2, 3); lab(s, 104, 208, 'Current I', A2, 'middle', 17, 'bold')
s.ar(452, 225, 530, 225, A2, 3)
s.pl([(420, 150), (420, 110), (600, 110), (600, 197)], RED, 2.5, False)
s.pl([(420, 300), (420, 350), (600, 350), (600, 253)], RED, 2.5, False)
circ(s, 600, 225, 28, '#ffffff', RED, 2.5); lab(s, 600, 231, 'V_H', RED, 'middle', 18, 'bold')
lab(s, 640, 231, 'Hall voltage', RED, 'start', 17, 'bold')
lab(s, 545, 100, 'Carriers pushed sideways', NAVY, 'middle', 17)
s.box(40, 385, 720, 155, ['Hall voltage V_H = (I × B) / (n × e × t)', 'I = 1 mA, B = 100 µT, n = 10²² per m³, t = 100 µm', 'n × e = 1600 C per m³, so n × e × t = 0.16',
                          'V_H = (0.001 × 0.0001) / 0.16 = 0.625 µV, amplified on chip'], '#ffffff', A2, size=18)
fig(slug, 'magnetometer-hall-effect-working-principle-diagram',
    'Magnetometer Hall effect working principle diagram with current, field and Hall voltage worked example',
    'Diagram by Instrumentation Blog of a Hall effect magnetometer: current through a thin semiconductor in a field gives a Hall voltage, 0.625 microvolt in the worked example.',
    'Hall Effect: The Working Principle Behind the Most Common Magneto-meter', s.svg())

s = S(600, 'How to choose a magnetometer flowchart by field strength: Hall, GMR, fluxgate, AMR or SQUID')
s.head('How to Choose a Magnetometer: Selection Flowchart', A2)
s.box(200, 50, 400, 50, ['Define min and max field to measure'], L, A2, size=18)
s.ar(400, 100, 400, 118)
s.dia(400, 170, 240, 100, ['Field above', '1 µT?'], DIA, A2, 18)
s.ar(520, 170, 558, 170); yes(s, 539, 160, 'middle')
s.box(560, 130, 220, 80, ['Hall effect or GMR', 'Motors, current', 'and position'], '#ffffff', A2, size=17)
s.ar(400, 220, 400, 258); no(s, 410, 245)
s.dia(400, 310, 240, 100, ['Earth field,', 'sub nT?'], DIA, A2, 18)
s.ar(520, 310, 558, 310); yes(s, 539, 300, 'middle')
s.box(560, 270, 220, 80, ['Fluxgate', '0.1 nT resolution', 'Navigation, survey'], '#ffffff', A2, size=17)
s.ar(400, 360, 400, 398); no(s, 410, 385)
s.dia(400, 450, 240, 100, ['Femtotesla', 'signals?'], DIA, A2, 18)
s.ar(520, 450, 558, 450); yes(s, 539, 440, 'middle')
s.box(560, 410, 220, 80, ['SQUID', '1 fT, cryogenic', 'MEG, research'], '#ffffff', A2, size=17)
s.ar(280, 450, 232, 450); no(s, 256, 440, 'middle')
s.box(20, 410, 210, 80, ['AMR', 'Phone compass,', 'angle sensing'], '#ffffff', A2, size=17)
for y in (170, 310, 450): s.ln(780, y, 790, y, A2, 2)
s.ln(790, 170, 790, 557, A2, 2); s.ar(790, 557, 682, 557, A2)
s.ar(125, 490, 125, 528, A2)
s.box(120, 530, 560, 55, ['Then calibrate hard iron and correct temperature drift'], L, A2, size=17)
fig(slug, 'magnetometer-selection-flowchart',
    'Flowchart for choosing a Hall effect, GMR, fluxgate, AMR or SQUID sensor by field strength',
    'Diagram by Instrumentation Blog of a selection flow that picks the sensor type from the field level, then adds hard iron calibration and temperature drift correction.',
    'Choosing the Right Magnetometer for Your Application', s.svg())

s = S(570, 'Magnetometer sensitivity range comparison chart on a log scale from femtotesla to tesla')
s.head('Magnetometer Sensitivity Range Comparison Chart', A2)
X0, X1 = 270, 766
def xl(v): return X0 + (X1 - X0) * (math.log10(v) + 15) / 16
ya0 = 90
rect(s, xl(25e-6), ya0 - 10, xl(65e-6) - xl(25e-6), 6 * 60 + 10, '#bbf7d0', GREEN, 1)
types = [('Hall effect', '1 µT to 10 T', 1e-6, 10), ('AMR', '100 nT to 1 mT', 1e-7, 1e-3), ('GMR', '1 nT to 100 mT', 1e-9, 0.1),
         ('Fluxgate', '0.1 nT to 1 mT', 1e-10, 1e-3), ('Proton precession', '10 nT to 100 µT', 1e-8, 1e-4), ('SQUID', '1 fT to 100 µT', 1e-15, 1e-4)]
for i, (n, r, lo, hi) in enumerate(types):
    y = ya0 + i * 60
    lab(s, 258, y + 18, n, A2, 'end', 18, 'bold'); lab(s, 258, y + 40, r, GREY, 'end', 17)
    rect(s, xl(lo), y + 10, xl(hi) - xl(lo), 28, A, A2, 1.5, 4)
yb = ya0 + 6 * 60 + 4
s.ln(X0, yb, X1, yb, GREY, 2)
for v, t in [(1e-15, '1 fT'), (1e-12, '1 pT'), (1e-9, '1 nT'), (1e-6, '1 µT'), (1e-3, '1 mT'), (1, '1 T')]:
    s.ln(xl(v), yb, xl(v), yb + 8, GREY, 2); lab(s, xl(v), yb + 28, t, GREY)
s.box(40, 495, 720, 62, ['Green band: Earth field, about 25 to 65 µT'], '#f0fdf4', GREEN, size=18)
fig(slug, 'magnetometer-sensitivity-range-comparison-chart',
    'Magnetometer sensitivity range chart comparing Hall, AMR, GMR, fluxgate, proton precession and SQUID',
    'Diagram by Instrumentation Blog comparing sensor ranges on a log scale, from SQUID at 1 femtotesla up to Hall effect sensors reaching 10 tesla.',
    'Magnetometer Comparison: Sensitivity, Range, and Cost', s.svg())

# ================= 3. PLC watchdog timer =================
slug = 'plc-watchdog-timer-explained'
A, A2, L = '#ea580c', '#7c2d12', '#fff7ed'

s = S(550, 'PLC watchdog timer diagram comparing a normal scan, a worst case scan and a stalled scan against a 500 ms timeout')
s.head('PLC Watchdog Timer: Normal Scan vs Timeout', A2)
X0 = 120
def xt(ms): return X0 + ms
s.ln(xt(500), 90, xt(500), 335, RED, 3, '8 6')
lab(s, xt(500), 80, 'Watchdog limit 500 ms', RED, 'middle', 17, 'bold')
lab(s, 110, 128, 'Normal', A2, 'end', 17, 'bold')
rect(s, xt(0), 100, 150, 44, A, A2, 2, 4); lab(s, xt(75), 128, 'Average 150 ms', '#ffffff', 'middle', 17, 'bold')
lab(s, 110, 218, 'Peak load', A2, 'end', 17, 'bold')
rect(s, xt(0), 190, 380, 44, '#fb923c', A2, 2, 4); lab(s, xt(190), 218, 'Worst case scan 380 ms', '#ffffff', 'middle', 17, 'bold')
dbl(s, xt(382), 172, xt(498), 172, A2, 2); lab(s, xt(490), 164, 'Margin 120 ms', A2, 'end', 17, 'bold')
lab(s, 110, 308, 'Stalled', RED, 'end', 17, 'bold')
rect(s, xt(0), 280, 580, 44, '#fecaca', RED, 2, 4); lab(s, xt(240), 308, 'Stalled scan, loop never ends', RED, 'middle', 17, 'bold')
poly(s, [(xt(500), 270), (xt(510), 255), (xt(490), 255)], RED, RED, 1)
s.ln(X0, 345, xt(600), 345, GREY, 2)
for ms in range(0, 601, 100):
    s.ln(xt(ms), 345, xt(ms), 353, GREY, 2); lab(s, xt(ms), 372, str(ms), GREY)
lab(s, 420, 398, 'Time within one scan, ms', GREY)
s.box(40, 420, 720, 110, ['On timeout the watchdog trips', 'CPU faults, outputs go to a safe de energized state,', 'program stops until someone intervenes'], L, RED, size=18)
fig(slug, 'plc-watchdog-timer-scan-timeout-diagram',
    'PLC watchdog timer diagram showing normal scan, worst case scan and stalled scan against the timeout',
    'Diagram by Instrumentation Blog of scan times against a 500 ms watchdog: 150 ms average and 380 ms worst case pass, a stalled scan trips the fault.',
    'Normal Scan vs Watchdog Timeout, Visualized', s.svg())

s = S(560, 'PLC watchdog timeout troubleshooting flowchart with six steps and a root cause check')
s.head('PLC Watchdog Timeout Troubleshooting Flowchart', A2)
steps = ['1. Pull fault log and scan time history', '2. Review recently added logic and loops', '3. Check for blocking communication calls',
         '4. Review task priorities on multitask CPUs', '5. Calculate margin with worst case scan time']
for i, t in enumerate(steps):
    y = 55 + i * 75
    s.box(150, y, 500, 50, [t], L if i % 2 == 0 else '#ffffff', A2, size=18)
    if i < 4: s.ar(400, y + 50, 400, y + 73)
s.ar(400, 405, 400, 423)
s.dia(400, 470, 260, 90, ['Root cause', 'understood?'], DIA, A2, 18)
s.ar(530, 470, 573, 470); yes(s, 552, 458, 'middle')
s.box(575, 430, 215, 80, ['Fix root cause, then', 'set the timeout', 'with margin'], '#ffffff', GREEN, size=17)
s.pl([(270, 470), (60, 470), (60, 155), (148, 155)], RED, 2.5); no(s, 240, 460, 'middle')
lab(s, 400, 540, 'Raise the watchdog setting only after the cause is known', A2, 'middle', 17, 'bold')
fig(slug, 'plc-watchdog-timer-troubleshooting-flowchart',
    'PLC watchdog timer fault troubleshooting flowchart from fault log to root cause and margin check',
    'Diagram by Instrumentation Blog of the troubleshooting steps for a watchdog timeout fault, looping back until the root cause is understood before the timer is changed.',
    'A Step-by-Step Troubleshooting Approach', s.svg())

s = S(510, 'PLC watchdog timer margin calculation example with 500 ms timeout and 380 ms worst case scan')
s.head('PLC Watchdog Timer Margin Calculation Example', A2)
s.box(30, 60, 370, 260, ['Given and steps', 'WD = 500 ms', 'T worst = 380 ms, T avg = 150 ms', 'Margin = (WD minus T worst) ÷ WD × 100',
                          '= (500 minus 380) ÷ 500 × 100', '= 120 ÷ 500 × 100 = 24.0 %', 'Ratio = 500 ÷ 380 ≈ 1.32'], '#ffffff', A2, size=17)
s.box(420, 60, 350, 260, ['Guideline', 'Target at least 50 % margin', 'WD about 2 × worst case scan', 'Here: 2 × 380 = 760 ms', 'Size from worst case,', 'never from average'], L, A2, size=17)
X0, X1 = 60, 740
def xp(p): return X0 + (X1 - X0) * p / 100
rect(s, xp(0), 380, xp(50) - xp(0), 44, '#fbbf24', A2, 1.5)
rect(s, xp(50), 380, xp(100) - xp(50), 44, '#86efac', A2, 1.5)
lab(s, xp(37), 408, 'Caution', A2, 'middle', 18, 'bold'); lab(s, xp(75), 408, 'Safe zone', GREEN, 'middle', 18, 'bold')
s.ln(xp(24), 372, xp(24), 432, RED, 4)
poly(s, [(xp(24), 372), (xp(24) - 9, 358), (xp(24) + 9, 358)], RED, RED, 1)
lab(s, xp(24), 350, 'This PLC: 24 %', RED, 'middle', 17, 'bold')
for p in (0, 50, 100): lab(s, xp(p), 452, f'{p} %', GREY)
lab(s, 400, 490, 'Margin scale, percent of the watchdog timeout', GREY)
fig(slug, 'plc-watchdog-timer-margin-calculation-infographic',
    'PLC watchdog timer margin calculation: 500 ms timeout, 380 ms worst case scan, 24 percent margin',
    'Diagram by Instrumentation Blog of the worked example: 500 ms watchdog and 380 ms worst case scan give 24 percent margin, short of the 50 percent guideline.',
    'Let Us Take an Example', s.svg())

# ================= 4. Time sensitive networking =================
slug = 'time-sensitive-networking-tsn'
A, A2, L = '#2563eb', '#1e3a8a', '#eff6ff'

s = S(520, 'Time sensitive networking diagram of a converged TSN network with grandmaster clock, five switches, PLC, servo drive, camera and IT server')
s.head('Time Sensitive Networking: Converged Network Diagram', A2)
s.box(300, 62, 200, 56, ['Grandmaster clock', 'IEEE 802.1AS'], '#fef3c7', '#92400e', size=17)
s.box(15, 210, 90, 60, ['PLC'], L, A2, size=18)
s.box(705, 210, 85, 60, ['Servo', 'drive'], L, A2, size=17)
xs = [135 + 115 * k for k in range(5)]
for k, x in enumerate(xs):
    s.ln(400, 118, x + 40, 210, '#92400e', 1.8, '5 5')
for k, x in enumerate(xs):
    s.box(x, 210, 80, 60, ['TSN', f'SW {k + 1}'], '#ffffff', A2, size=17)
s.ar(105, 240, 133, 240, A, 3.5)
for x in xs[:-1]: s.ar(x + 80, 240, x + 113, 240, A, 3.5)
s.ar(xs[-1] + 80, 240, 703, 240, A, 3.5)
s.box(230, 350, 120, 50, ['IP camera'], '#f3f4f6', GREY, size=17)
s.box(460, 350, 120, 50, ['IT server'], '#f3f4f6', GREY, size=17)
s.ln(290, 350, 290, 270, GREY, 3, '8 5'); s.ln(520, 350, 520, 270, GREY, 3, '8 5')
s.ln(40, 450, 100, 450, A, 4); lab(s, 112, 456, 'Control frames: scheduled window, 802.1Qbv, bounded latency', NAVY, 'start')
s.ln(40, 485, 100, 485, GREY, 3, '8 5'); lab(s, 112, 491, 'Video and IT data: best effort window on the same cables', NAVY, 'start')
s.ln(40, 420, 100, 420, '#92400e', 1.8, '5 5'); lab(s, 112, 426, 'Shared clock to every switch, often better than 1 µs', NAVY, 'start')
fig(slug, 'time-sensitive-networking-tsn-network-diagram',
    'Time sensitive networking TSN network diagram with grandmaster clock, TSN switches, PLC and servo drive',
    'Diagram by Instrumentation Blog of a converged TSN network: control frames cross five TSN switches on a schedule while camera and IT traffic share the same links.',
    'What Is Time Sensitive Networking?', s.svg())

s = S(500, 'TSN scheduled traffic flowchart with 802.1Qbv gate timeline for control and best effort windows')
s.head('How TSN Scheduled Traffic Works', A2)
st = [['1. Common clock', 'All nodes synced by 802.1AS'], ['2. Cycle defined', 'For example a 1 ms cycle'], ['3. Protected window', 'Gate opens for control only'],
      ['4. Best effort window', 'IT and video use the rest'], ['5. Bounded latency', 'Control never queues behind']]
for i, t in enumerate(st):
    y = 60 + i * 86
    s.box(30, y, 350, 64, t, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 4: s.ar(205, y + 64, 205, y + 84)
T0, CW, PW = 430, 170, 60
dbl(s, T0 + 2, 120, T0 + CW - 2, 120, A2, 2); lab(s, T0 + CW / 2, 110, 'One 1 ms cycle', A2, 'middle', 17, 'bold')
lab(s, T0, 176, 'Control gate', A, 'start', 17, 'bold')
lab(s, T0, 261, 'Best effort gate', GREY, 'start', 17, 'bold')
for c in range(2):
    x = T0 + c * CW
    rect(s, x, 185, PW, 40, A, A2, 1.5); lab(s, x + PW / 2, 211, 'open', '#ffffff', 'middle', 17, 'bold')
    rect(s, x + PW, 185, CW - PW, 40, '#e5e7eb', GREY, 1.5); lab(s, x + PW + (CW - PW) / 2, 211, 'closed', GREY)
    rect(s, x, 270, PW, 40, '#e5e7eb', GREY, 1.5)
    rect(s, x + PW, 270, CW - PW, 40, '#fbbf24', '#92400e', 1.5); lab(s, x + PW + (CW - PW) / 2, 296, 'open', '#78350f', 'middle', 17, 'bold')
s.ln(T0, 330, T0 + 2 * CW, 330, GREY, 2)
for k, t in enumerate(['0', '1 ms', '2 ms']):
    s.ln(T0 + k * CW, 330, T0 + k * CW, 338, GREY, 2); lab(s, T0 + k * CW, 358, t, GREY)
s.box(430, 385, 340, 90, ['Frame preemption', '802.1Qbu and 802.3br let an', 'urgent frame cut in, then resume'], '#ffffff', A2, size=17)
fig(slug, 'time-sensitive-networking-scheduled-traffic-flowchart',
    'TSN scheduled traffic flowchart with 802.1Qbv gate timeline for control and best effort windows',
    'Diagram by Instrumentation Blog of TSN scheduling: a shared clock defines a 1 ms cycle, the control gate opens first and best effort traffic uses the rest.',
    'How Scheduled Traffic Works', s.svg())

s = S(550, 'Time sensitive networking latency calculation example for a 128 byte frame over 5 hops')
s.head('Time Sensitive Networking Latency Calculation', A2)
s.box(30, 55, 740, 95, ['Frame time = (Frame bytes + 20) × 8 ÷ Link speed', 'Path latency ≈ Hops × (Frame time + Switch latency)'], L, A2, size=19, bold_first=False)
s.box(30, 170, 430, 175, ['Example at 100 Mbit per s', '128 byte frame', 'Frame time = 148 × 8 ÷ 100 = 11.84 µs', '5 hops, switch latency 3 µs', 'Latency ≈ 5 × 14.84 ≈ 74.2 µs'], '#ffffff', A2, size=17)
rect(s, 480, 170, 290, 175, A, A2, 2, 10)
lab(s, 625, 220, 'Path latency', '#ffffff', 'middle', 20, 'bold')
lab(s, 625, 280, '74.2 µs', '#ffffff', 'middle', 40, 'bold')
lab(s, 625, 320, 'over 5 hops', '#ffffff', 'middle', 18)
lab(s, 400, 385, 'Frame time per hop, same 128 byte frame', A2, 'middle', 18, 'bold')
for i, (n, v, c) in enumerate([('100 Mbit per s', 11.84, A), ('1 Gbit per s', 1.18, GREEN)]):
    y = 405 + i * 50
    lab(s, 200, y + 24, n, NAVY, 'end', 17, 'bold')
    rect(s, 215, y + 6, v * 32, 28, c, c, 1, 3)
    lab(s, 215 + v * 32 + 10, y + 25, f'{v} µs', NAVY, 'start', 17, 'bold')
lab(s, 400, 530, 'Keep path latency well under half the control cycle', GREY)
fig(slug, 'time-sensitive-networking-latency-calculation-infographic',
    'TSN latency calculation for a 128 byte frame over 5 hops giving 74.2 microseconds path latency',
    'Diagram by Instrumentation Blog of the latency estimate: a 128 byte frame takes 11.84 microseconds per hop at 100 Mbit per s, about 74.2 microseconds over 5 hops.',
    'Latency Estimate', s.svg())

# ================= 5. SIL verification =================
slug = 'sil-verification'
A, A2, L = '#dc2626', '#7f1d1d', '#fef2f2'

s = S(590, 'SIL verification PFDavg calculation diagram for sensor, logic solver and final element of a safety loop')
s.head('SIL Verification: PFDavg of a Safety Loop', A2)
rect(s, 30, 70, 220, 150, L, A2, 2, 10); lab(s, 140, 98, 'Sensors, 1oo2', A2, 'middle', 18, 'bold')
for x in (95, 185):
    circ(s, x, 155, 28, '#ffffff', A2); lab(s, x, 161, 'PT', A2, 'middle', 18, 'bold')
rect(s, 290, 70, 220, 150, L, A2, 2, 10); lab(s, 400, 98, 'Logic solver', A2, 'middle', 18, 'bold')
rect(s, 340, 125, 120, 60, '#ffffff', A2, 2, 4); lab(s, 400, 161, 'Safety PLC', A2, 'middle', 17)
rect(s, 550, 70, 220, 150, L, A2, 2, 10); lab(s, 660, 98, 'Final element', A2, 'middle', 18, 'bold')
poly(s, [(620, 150), (620, 190), (660, 170)], '#ffffff', A2); poly(s, [(700, 150), (700, 190), (660, 170)], '#ffffff', A2)
s.ln(660, 170, 660, 135, A2, 2.5); rect(s, 635, 115, 50, 20, '#ffffff', A2, 2, 3)
s.ar(250, 145, 288, 145, A2, 3); s.ar(510, 145, 548, 145, A2, 3)
for x, t in [(30, 'PFDavg sensor'), (290, 'PFDavg logic'), (550, 'PFDavg final')]:
    s.box(x, 245, 220, 46, [t], '#ffffff', A, size=18)
lab(s, 270, 276, '+', A2, 'middle', 26, 'bold'); lab(s, 530, 276, '+', A2, 'middle', 26, 'bold')
s.pl([(140, 291), (140, 312), (660, 312), (660, 291)], A2, 2, False); s.ar(400, 312, 400, 328, A2)
s.box(200, 330, 400, 46, ['PFDavg loop, compare with SIL table'], A, A2, '#ffffff', 18)
table(s, 50, 395, [(140, 'SIL'), (300, 'PFDavg, low demand'), (260, 'Risk reduction')],
      [['SIL 1', '0.1 to 0.01', '10 to 100'], ['SIL 2', '0.01 to 0.001', '100 to 1000'], ['SIL 3', '0.001 to 0.0001', '1000 to 10000'], ['SIL 4', '0.0001 to 0.00001', '10000 to 100000']], A, A2, L, 37)
fig(slug, 'sil-verification-pfdavg-safety-loop-diagram',
    'SIL verification calculation example diagram adding sensor, logic solver and final element PFDavg',
    'Diagram by Instrumentation Blog of a safety loop: PFDavg of sensors, logic solver and final element are added, then the total is checked against the SIL bands.',
    'Calculating PFDavg for SIL Verification', s.svg())

s = S(560, 'SIL verification flowchart of the 12 steps from target SIL to documentation with an improvement loop')
s.head('SIL Verification Steps Flowchart', A2)
st = {1: ['1. Confirm target', 'SIL from LOPA'], 2: ['2. Classify devices', 'Type A or Type B'], 3: ['3. Gather failure', 'rate data'],
      4: ['4. Split failures', 'safe, DD and DU'], 5: ['5. Calculate safe', 'failure fraction'], 6: ['6. Record hardware', 'fault tolerance'],
      7: ['7. Check voting', 'architecture'], 8: ['8. Apply SIL caps', 'from HFT and SFF'], 9: ['9. Calculate PFDavg', 'per subsystem'],
      10: ['10. Sum PFDavg', 'across the loop'], 11: ['11. Compare with', 'the SIL table']}
cx = [30, 290, 550]
pos = {1: (0, 0), 2: (1, 0), 3: (2, 0), 4: (2, 1), 5: (1, 1), 6: (0, 1), 7: (0, 2), 8: (1, 2), 9: (2, 2), 10: (2, 3), 11: (1, 3)}
for n, (c, r) in pos.items():
    s.box(cx[c], 60 + r * 90, 220, 62, st[n], L if n % 2 else '#ffffff', A2, size=17)
for n in range(1, 11):
    (c1, r1), (c2, r2) = pos[n], pos[n + 1]
    y1 = 60 + r1 * 90
    if r1 == r2:
        if c2 > c1: s.ar(cx[c1] + 220, y1 + 31, cx[c2] - 2, y1 + 31)
        else: s.ar(cx[c1], y1 + 31, cx[c2] + 222, y1 + 31)
    else: s.ar(cx[c1] + 110, y1 + 62, cx[c1] + 110, y1 + 88)
s.dia(140, 361, 200, 90, ['Target', 'met?'], DIA, A2, 18)
s.ar(290, 361, 242, 361)
s.ar(140, 406, 140, 448); yes(s, 150, 432)
s.box(30, 450, 220, 62, ['12. Document', 'every assumption'], '#ffffff', GREEN, size=17)
s.ar(190, 384, 296, 448, RED); no(s, 248, 410)
s.box(290, 450, 480, 62, ['Improve: shorter proof test, partial stroke,', 'higher SFF device or added redundancy'], '#ffffff', RED, size=17, bold_first=False)
s.pl([(770, 481), (788, 481), (788, 271), (772, 271)], RED, 2.5)
lab(s, 400, 545, 'Recalculate after every design change', A2, 'middle', 17, 'bold')
fig(slug, 'sil-verification-12-steps-flowchart',
    'SIL verification flowchart of 12 steps from target SIL to PFDavg check, with improvement loop',
    'Diagram by Instrumentation Blog of the twelve SIL verification checks, with a loop to improve the design and recalculate when the target is not met.',
    '12 Steps a Complete SIL Verification Covers', s.svg())

s = S(560, 'SIL verification voting architecture and hardware fault tolerance infographic for 1oo1, 1oo2, 2oo2 and 2oo3')
s.head('Voting Architecture and Hardware Fault Tolerance', A2)
arch = [('1oo1', 1, 0, ['One sensor', 'no tolerance']), ('1oo2', 2, 1, ['Either can trip', 'one may fail']),
        ('2oo2', 2, 0, ['Both must agree', 'same as single']), ('2oo3', 3, 1, ['Two must agree', 'spurious rejected'])]
for i, (n, ns, hft, d) in enumerate(arch):
    x = 20 + i * 195
    rect(s, x, 60, 180, 290, L, A2, 2, 10)
    lab(s, x + 90, 92, n, A2, 'middle', 22, 'bold')
    sx = [x + 90] if ns == 1 else ([x + 55, x + 125] if ns == 2 else [x + 40, x + 90, x + 140])
    for c in sx:
        circ(s, c, 140, 20, '#ffffff', A2); lab(s, c, 146, 'S', A2, 'middle', 17, 'bold')
        s.ln(c, 160, x + 90, 200, A2, 2)
    rect(s, x + 45, 200, 90, 36, A, A2, 2, 4); lab(s, x + 90, 224, 'Vote', '#ffffff', 'middle', 17, 'bold')
    lab(s, x + 90, 272, f'HFT = {hft}', A2 if hft else RED, 'middle', 20, 'bold')
    lab(s, x + 90, 304, d[0], NAVY); lab(s, x + 90, 328, d[1], NAVY)
s.box(20, 370, 760, 60, ['HFT = Y minus X:  1oo2 gives 2 minus 1 = 1,  2oo3 gives 3 minus 2 = 1'], '#ffffff', A2, size=18)
s.box(20, 448, 760, 95, ['Field example: Type B transmitter, SFF about 92 %', '1oo1: HFT 0, capped at SIL 2', '1oo2: HFT 1, can support SIL 3'], L, A2, size=17)
fig(slug, 'sil-verification-voting-architecture-hft-infographic',
    'Voting architecture and hardware fault tolerance for 1oo1, 1oo2, 2oo2 and 2oo3 sensors',
    'Diagram by Instrumentation Blog of four voting arrangements and their hardware fault tolerance, with the HFT equals Y minus X rule and a transmitter example.',
    'Voting Architecture and Hardware Fault Tolerance', s.svg())

# ================= 6. Lube oil console =================
slug = 'lube-oil-console-api-614-requirements'
A, A2, L = '#b45309', '#78350f', '#fffbeb'

s = S(580, 'Lube oil console schematic with reservoir, immersion heater, level switch, main and standby pumps, cooler, duplex filter and return line')
s.head('Lube Oil Console Schematic Diagram', A2)
rect(s, 40, 320, 240, 150, '#fde68a', '#fde68a', 0)
rect(s, 40, 280, 240, 190, 'none', A2, 3, 4)
lab(s, 160, 305, 'Oil reservoir', A2, 'middle', 17, 'bold')
s.ln(40, 360, 280, 360, RED, 2, '8 5'); lab(s, 130, 352, 'Minimum oil level', RED, 'middle', 17)
zz_h(s, 70, 190, 420, RED, 8, 8)
lab(s, 130, 455, 'Immersion heater', A2, 'middle', 17, 'bold')
dbl(s, 225, 364, 225, 410, NAVY, 2); lab(s, 215, 395, '50 mm', NAVY, 'end', 17, 'bold')
s.ln(90, 245, 90, 330, A2, 2.5); circ(s, 90, 245, 20, '#ffffff', A2); lab(s, 90, 251, 'LS', A2, 'middle', 17, 'bold')
lab(s, 90, 212, 'Level switch', A2, 'middle', 17)
s.ln(230, 245, 230, 340, A2, 2.5); circ(s, 230, 245, 20, '#ffffff', A2); lab(s, 230, 251, 'TS', A2, 'middle', 17, 'bold')
lab(s, 230, 212, 'Thermostat', A2, 'middle', 17)
s.ln(280, 450, 334, 450, A, 3); s.pl([(310, 450), (310, 515), (334, 515)], A, 3, False)
circ(s, 360, 450, 26, '#ffffff', A2); lab(s, 360, 456, 'P1', A2, 'middle', 17, 'bold')
circ(s, 360, 515, 26, '#ffffff', A2); lab(s, 360, 521, 'P2', A2, 'middle', 17, 'bold')
lab(s, 360, 414, 'Main pump', A2, 'middle', 17)
lab(s, 360, 562, 'Standby pump', A2, 'middle', 17)
s.ln(386, 450, 420, 450, A, 3); s.ln(386, 515, 420, 515, A, 3); s.ln(420, 515, 420, 400, A, 3)
s.ar(420, 400, 458, 400, A, 3)
s.box(460, 370, 120, 60, ['Cooler'], '#e0f2fe', A2, size=17)
s.ar(580, 400, 618, 400, A, 3)
rect(s, 620, 365, 140, 70, '#ffffff', A2, 2, 6)
rect(s, 635, 380, 45, 40, L, A2, 2, 3); rect(s, 700, 380, 45, 40, L, A2, 2, 3)
lab(s, 690, 458, 'Duplex filter', A2, 'middle', 17, 'bold')
s.ar(690, 365, 690, 172, A, 3)
s.box(560, 80, 220, 90, ['Machine', 'bearings, gears', 'and seals'], L, A2, size=17)
s.pl([(560, 125), (160, 125), (160, 278)], A, 3); lab(s, 360, 115, 'Oil return', A2, 'middle', 17, 'bold')
fig(slug, 'lube-oil-console-schematic-diagram',
    'Lube oil console schematic diagram with reservoir, heater, level switch, pumps, cooler and duplex filter',
    'Diagram by Instrumentation Blog of a lube oil console: pumps send oil through the cooler and duplex filter to the machine, and the heater sits 50 mm below minimum level.',
    'Core Components Inside the Console', s.svg())

s = S(600, 'Lube oil console immersion heater interlock logic flowchart with level, protection and control thermostats')
s.head('Lube Oil Console Heater Interlock Flowchart', A2)
s.box(170, 50, 260, 48, ['Heater demand'], L, A2, size=18)
s.ar(300, 98, 300, 123)
s.dia(300, 175, 300, 100, ['Level above heater', 'low setpoint?'], DIA, A2, 17)
s.ar(450, 175, 518, 175); no(s, 484, 165, 'middle')
s.box(520, 140, 260, 70, ['Heater de energized', 'by level interlock'], '#ffffff', RED, size=17)
s.ar(300, 225, 300, 258); yes(s, 310, 247)
s.dia(300, 310, 300, 100, ['Element sheath', 'overtemperature?'], DIA, A2, 17)
s.ar(450, 310, 518, 310); yes(s, 484, 300, 'middle')
s.box(520, 275, 260, 70, ['Protection trip', 'manual reset needed'], '#ffffff', RED, size=17)
s.ar(300, 360, 300, 393); no(s, 310, 382)
s.dia(300, 445, 300, 100, ['Bulk oil below', 'control setpoint?'], DIA, A2, 17)
s.ar(450, 445, 518, 445); no(s, 484, 435, 'middle')
s.box(520, 410, 260, 70, ['Heater OFF', 'cycles automatically'], '#ffffff', A2, size=17)
s.ar(300, 495, 300, 528); yes(s, 310, 517)
s.box(150, 530, 300, 55, ['Control thermostat: heater ON'], '#ffffff', GREEN, size=17)
fig(slug, 'lube-oil-console-heater-interlock-flowchart',
    'Lube oil console immersion heater interlock flowchart with low level trip and two thermostats',
    'Diagram by Instrumentation Blog of the heater logic: low oil level de energizes the heater, the protection thermostat trips on overtemperature and the control thermostat cycles it.',
    'Level Interlock and Instrumentation Wiring Practices', s.svg())

s = S(530, 'API 614 lube oil console immersion heater requirements infographic with five rules')
s.head('API 614 Lube Oil Console Heater Requirements', A2)
reqs = [('2.3 W/cm²', ['Maximum watt density', 'about 15 W/in², oil film never scorches']), ('Removable', ['Heater bundle comes out', 'without draining the console']),
        ('50 mm', ['Hot section at least 50 mm', 'below minimum oil level']), ('Low level', ['Heater de energized when', 'oil drops below minimum']),
        ('2 devices', ['Separate control and', 'overtemperature protection'])]
for i, (v, t) in enumerate(reqs):
    y = 60 + i * 86
    rect(s, 30, y, 200, 72, A, A2, 2, 10); lab(s, 130, y + 45, v, '#ffffff', 'middle', 24, 'bold')
    s.box(245, y, 525, 72, t, L if i % 2 == 0 else '#ffffff', A2, size=18)
lab(s, 400, 508, 'API 614 Section 6.6.8: heat when site minimum is below oil startup temperature', A2, 'middle', 17, 'bold')
fig(slug, 'lube-oil-console-api-614-heater-requirements-infographic',
    'API 614 lube oil console immersion heater rules: watt density, submergence, level interlock and thermostats',
    'Diagram by Instrumentation Blog of the five API 614 immersion heater rules, including 2.3 watts per square centimetre and 50 mm below minimum oil level.',
    '5 Critical API 614 Immersion Heater Requirements', s.svg())

# ================= 7. Level gauge =================
slug = '8-different-types-of-level-gauges'
A, A2, L = '#16a34a', '#14532d', '#f0fdf4'

s = S(520, 'Magnetic level gauge construction diagram with tank, side chamber, magnetic float and flap indicator')
s.head('Magnetic Level Gauge Construction Diagram', A2)
rect(s, 40, 250, 220, 240, '#bae6fd', '#bae6fd', 0)
rect(s, 40, 80, 220, 410, 'none', GREY, 3, 4)
lab(s, 150, 160, 'Tank', GREY, 'middle', 18, 'bold'); lab(s, 150, 380, 'Liquid', '#0c4a6e', 'middle', 18, 'bold')
for y in (130, 450): rect(s, 260, y - 8, 60, 16, '#ffffff', GREY, 2)
rect(s, 320, 250, 40, 218, '#bae6fd', '#bae6fd', 0)
rect(s, 320, 110, 40, 360, 'none', GREY, 3, 3)
rect(s, 326, 232, 28, 40, '#ffffff', A2, 2.5, 6); rect(s, 330, 246, 20, 12, RED, RED, 1)
for k in range(18):
    y = 112 + k * 20
    rect(s, 368, y, 30, 18, '#ffffff' if y < 250 else A, A2, 1)
for n, (x, y) in enumerate([(300, 300), (340, 90), (383, 482)], 1): num(s, x, y, n, A, 13)
items = ['Float with magnet', 'Chamber joined to tank', 'Flaps turn colour', 'below the level']
lab(s, 450, 130, '1', A, 'start', 18, 'bold'); lab(s, 475, 130, items[0], NAVY, 'start')
lab(s, 450, 170, '2', A, 'start', 18, 'bold'); lab(s, 475, 170, items[1], NAVY, 'start')
lab(s, 450, 210, '3', A, 'start', 18, 'bold'); lab(s, 475, 210, items[2], NAVY, 'start'); lab(s, 475, 234, items[3], NAVY, 'start')
s.box(450, 280, 320, 110, ['Indicator is outside', 'safe for toxic, hazardous', 'or high pressure liquids'], L, A2, size=17)
s.box(450, 405, 320, 85, ['Tip', 'Keep strong magnets away'], '#ffffff', RED, size=17)
fig(slug, 'level-gauge-magnetic-construction-diagram',
    'Magnetic level gauge construction diagram with float, side chamber and colour flap indicator',
    'Diagram by Instrumentation Blog of a magnetic level gauge: the float magnet in the side chamber turns the outside flaps to show the liquid level.',
    '4. Magnetic Level Gauge', s.svg())

s = S(570, 'Level gauge selection flowchart for hazardous liquids, boilers, coloured liquids and remote monitoring')
s.head('How to Choose a Level Gauge: Selection Flowchart', A2)
qs = [(['Toxic or', 'hazardous?'], ['Magnetic or radar', 'indicator outside']), (['Boiler steam', 'and water?'], ['Reflex or bi color', 'high P and T']),
      (['Coloured liquid', 'or interface?'], ['Transparent gauge', 'true liquid colour']), (['Remote', 'monitoring?'], ['Radar or ultrasonic', 'non contact, SCADA'])]
for i, (q, r) in enumerate(qs):
    cy = 110 + i * 100
    s.dia(250, cy, 300, 76, q, DIA, A2, 18)
    s.ar(400, cy, 468, cy); yes(s, 434, cy - 10, 'middle')
    s.box(470, cy - 32, 300, 64, r, L, A2, size=17)
    s.ar(250, cy + 38, 250, cy + 60 if i < 3 else cy + 68); no(s, 260, cy + 54)
s.box(100, 480, 300, 64, ['Sight glass or tubular', 'simple low pressure tank'], '#ffffff', A2, size=17)
fig(slug, 'level-gauge-selection-flowchart',
    'Level gauge selection flowchart choosing magnetic, reflex, transparent, radar or sight glass gauges',
    'Diagram by Instrumentation Blog of a selection flow: hazardous liquids get magnetic or radar, boilers reflex or bi color, coloured liquids transparent gauges.',
    'Master Tips for Choosing the Right Level Gauge', s.svg())

s = S(440, 'Reflex vs transparent vs bi color level gauge comparison of how each shows liquid and vapour')
s.head('Reflex vs Transparent vs Bi Color Level Gauge', A2)
cols = [('Reflex', [('#e5e7eb', 'Vapor', NAVY), ('#1f2937', 'Liquid', '#ffffff')], ['Prism glass', 'Clear read in boilers', 'Not for coloured liquids']),
        ('Transparent', [('#ffffff', 'Vapor', NAVY), ('#fbbf24', 'Oil', NAVY), ('#7dd3fc', 'Water', NAVY)], ['Two glass plates', 'Shows real colour', 'Interface, oil and water']),
        ('Bi color', [('#dc2626', 'Steam', '#ffffff'), ('#16a34a', 'Water', '#ffffff')], ['Red and green light', 'Boiler drum level', 'Pair with reflex backup'])]
for i, (n, layers, b) in enumerate(cols):
    c = 30 + i * 255
    rect(s, c, 55, 230, 375, L, A2, 2, 10)
    h = 230 / len(layers) if len(layers) == 2 else None
    ys = [70, 185] if len(layers) == 2 else [70, 185, 245]
    hs = [115, 115] if len(layers) == 2 else [115, 60, 55]
    for (f, t, tc), y, hh in zip(layers, ys, hs):
        rect(s, c + 55, y, 120, hh, f, GREY, 1.5)
        lab(s, c + 115, y + hh / 2 + 6, t, tc, 'middle', 17, 'bold')
    rect(s, c + 55, 70, 120, 230, 'none', A2, 3, 2)
    lab(s, c + 115, 333, n, A2, 'middle', 20, 'bold')
    for k, t in enumerate(b): lab(s, c + 115, 362 + k * 24, t, NAVY)
fig(slug, 'level-gauge-reflex-transparent-bicolor-comparison-infographic',
    'Level gauge comparison of reflex, transparent and bi color gauges showing liquid, vapour and steam',
    'Diagram by Instrumentation Blog comparing three glass gauges: reflex shows liquid dark, transparent shows real colour and interface, bi color shows steam red and water green.',
    '2. Reflex Level Gauge', s.svg())

# ================= 8. Remaining useful life =================
slug = 'remaining-useful-life-prediction'
A, A2, L = '#9333ea', '#581c87', '#faf5ff'

s = S(470, 'Remaining useful life estimation methods diagram: survival, similarity and degradation models')
s.head('Remaining Useful Life: 3 Estimation Methods', A2)
def axes(x, y):
    s.ln(x, y, x, y + 160, GREY, 2); s.ln(x, y + 160, x + 190, y + 160, GREY, 2)
pan = [('Survival model', ['Uses lifetime data', 'from many similar units', 'Example: pump seal', 'lives from work orders']),
       ('Similarity model', ['Matches a unit against', 'run to failure histories', 'Example: aircraft', 'engine fleet data']),
       ('Degradation model', ['Extrapolates indicator', 'to a known threshold', 'Example: vibration', 'against ISO limit'])]
for i, (t, d) in enumerate(pan):
    x = 20 + i * 260
    rect(s, x, 55, 240, 400, L, A2, 2, 10)
    lab(s, x + 120, 85, t, A2, 'middle', 19, 'bold')
    ax, ay = x + 30, 110
    axes(ax, ay)
    if i == 0:
        pts = [(ax + k * 9.5, ay + 10 + 150 * (1 - math.exp(-((k / 12) ** 2.5)))) for k in range(21)]
        s.pl(pts, A, 3, False)
        for k in (8, 11, 13, 15, 18): s.ln(ax + k * 9.5, ay + 150, ax + k * 9.5, ay + 160, RED, 3)
    elif i == 1:
        for sh in (0, 25, 50):
            s.pl([(ax + k * 9, ay + 150 - (k * (4 + sh / 25)) ** 1.25) for k in range(0, 18) if ay + 150 - (k * (4 + sh / 25)) ** 1.25 > ay + 5], '#c4b5fd', 2, False)
        s.pl([(ax + k * 9, ay + 150 - (k * 5) ** 1.25) for k in range(0, 10)], A, 3.5, False)
    else:
        s.ln(ax, ay + 30, ax + 190, ay + 30, RED, 2, '8 5')
        s.pl([(ax + k * 8, ay + 140 - k * 4) for k in range(12)], A, 3.5, False)
        s.pl([(ax + 88, ay + 96), (ax + 170, ay + 30)], A, 2.5, False, '6 5')
        dot(s, ax + 170, ay + 30, RED, 6)
    for k, ln_ in enumerate(d): lab(s, x + 120, 320 + k * 26 + (8 if k > 1 else 0), ln_, NAVY if k < 2 else A2, 'middle', 17, 'normal' if k < 2 else 'bold')
fig(slug, 'remaining-useful-life-estimation-methods-diagram',
    'Remaining useful life estimation methods: survival, similarity and degradation models compared',
    'Diagram by Instrumentation Blog of the three ways to estimate remaining useful life: survival curves, similarity to fleet histories and degradation trends to a threshold.',
    '3 Proven Estimation Methods', s.svg())

s = S(500, 'Remaining useful life prediction workflow flowchart from sensor data to maintenance planning')
s.head('Remaining Useful Life Prediction Workflow', A2)
st = [['1. Collect data', 'Sensors, historian and work orders'], ['2. Extract indicators', 'RMS, kurtosis, temperature rise'],
      ['3. Fit model', 'Survival, similarity or degradation'], ['4. Predict RUL', 'Time to threshold with bounds'], ['5. Plan action', 'Schedule repair before the limit']]
for i, t in enumerate(st):
    y = 55 + i * 88
    s.box(60, y, 380, 62, t, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 4: s.ar(250, y + 62, 250, y + 86)
s.pl([(440, 350), (520, 350), (520, 86), (442, 86)], A, 2.5)
lab(s, 535, 200, 'Each new reading', A2, 'start', 17, 'bold'); lab(s, 535, 224, 'updates the model,', NAVY, 'start'); lab(s, 535, 248, 'bounds narrow', NAVY, 'start')
s.box(500, 400, 280, 75, ['Simple trend models can', 'run on an edge gateway'], '#ffffff', A2, size=17, bold_first=False)
fig(slug, 'remaining-useful-life-prediction-workflow-flowchart',
    'Remaining useful life prediction flowchart from data collection and indicators to model, forecast and repair',
    'Diagram by Instrumentation Blog of the five step workflow from sensor data to a maintenance plan, with each new reading updating the model.',
    'From Sensor Data to a Forecast', s.svg())

s = S(580, 'Remaining useful life linear degradation chart: pump bearing vibration 4.1 mm/s trending to a 7.1 mm/s alarm in 60 days')
s.head('Remaining Useful Life: Linear Degradation Example', A2)
XT, PX = 200, 6
def gx(d): return XT + d * PX
def gy(v): return 420 - v * 40
s.ln(120, 420, 720, 420, GREY, 2); s.ln(120, 100, 120, 420, GREY, 2)
for v in range(0, 9, 2):
    s.ln(112, gy(v), 120, gy(v), GREY, 2); lab(s, 106, gy(v) + 6, str(v), GREY, 'end')
lab(s, 128, 86, 'Vibration velocity, mm/s', GREY, 'start')
for d, t in [(0, 'Today'), (20, '20'), (40, '40'), (60, '60'), (80, '80')]:
    s.ln(gx(d), 420, gx(d), 428, GREY, 2); lab(s, gx(d), 448, t, GREY)
lab(s, 640, 470, 'Days from today', GREY)
s.ln(120, gy(7.1), 720, gy(7.1), RED, 2.5, '8 5'); lab(s, 130, gy(7.1) - 10, 'Alarm threshold 7.1 mm/s', RED, 'start', 17, 'bold')
poly(s, [(gx(0), gy(4.1)), (gx(60), gy(7.1) - 30), (gx(60), gy(7.1) + 30)], '#e9d5ff', '#e9d5ff', 1)
hist = [(-12, 3.55), (-10, 3.62), (-8, 3.72), (-6, 3.78), (-4, 3.92), (-2, 3.98), (0, 4.1)]
for d, v in hist: dot(s, gx(d), gy(v), A2, 5)
s.ln(gx(0), gy(4.1), gx(60), gy(7.1), A, 3, '8 5')
dot(s, gx(0), gy(4.1), A, 8); dot(s, gx(60), gy(7.1), RED, 8)
lab(s, gx(0) + 12, gy(4.1) + 28, 'Now 4.1 mm/s', A2, 'start', 17, 'bold')
lab(s, gx(19), 252, 'Trend 0.05 mm/s per day', A, 'start', 17, 'bold')
lab(s, gx(60) + 14, gy(7.1) + 44, 'Day 60', RED, 'start', 17, 'bold')
dbl(s, gx(0) + 2, 392, gx(60) - 2, 392, A2, 2); lab(s, gx(30), 384, 'RUL 60 days, about 8.6 weeks', A2, 'middle', 17, 'bold')
s.box(40, 485, 720, 82, ['RUL = (Threshold minus Current) ÷ Rate', '(7.1 minus 4.1) ÷ 0.05 = 3.0 ÷ 0.05 = 60 days'], L, A2, size=18)
fig(slug, 'remaining-useful-life-linear-degradation-chart',
    'Remaining useful life linear degradation chart of pump bearing vibration reaching the alarm in 60 days',
    'Diagram by Instrumentation Blog of the worked example: 4.1 mm/s vibration rising 0.05 mm/s per day reaches the 7.1 mm/s alarm in 60 days.',
    'Linear Degradation Formula', s.svg())

# ================= 9. Transformer routine and type tests =================
slug = 'transformer-routine-and-type-tests'
A, A2, L = '#0891b2', '#164e63', '#ecfeff'

s = S(450, 'Transformer no load loss test and load loss test circuit diagram with wattmeter, ammeter and voltmeter')
s.head('Transformer No Load and Load Loss Test Circuits', A2)
def panel(ox, title, src, prim, sec, short, cap):
    rect(s, ox, 55, 370, 380, L, A2, 2, 10)
    lab(s, ox + 185, 85, title, A2, 'middle', 19, 'bold')
    circ(s, ox + 50, 240, 28, '#ffffff', A2)
    s.raw(f'<path d="M {ox+32} 240 q 9 -18 18 0 q 9 18 18 0" fill="none" stroke="{A2}" stroke-width="2.5"/>')
    lab(s, ox + 50, 196, src, A2, 'middle', 17, 'bold')
    s.pl([(ox + 50, 212), (ox + 50, 120), (ox + 110, 120)], NAVY, 2.5, False)
    circ(s, ox + 130, 120, 20, '#ffffff', NAVY); lab(s, ox + 130, 126, 'A', NAVY, 'middle', 17, 'bold')
    s.ln(ox + 150, 120, ox + 170, 120, NAVY, 2.5)
    rect(s, ox + 170, 105, 44, 30, '#ffffff', NAVY, 2.5, 3); lab(s, ox + 192, 126, 'W', NAVY, 'middle', 17, 'bold')
    s.pl([(ox + 214, 120), (ox + 290, 120), (ox + 290, 160)], NAVY, 2.5, False)
    s.ln(ox + 240, 120, ox + 240, 220, NAVY, 2.5)
    circ(s, ox + 240, 240, 20, '#ffffff', NAVY); lab(s, ox + 240, 246, 'V', NAVY, 'middle', 17, 'bold')
    s.ln(ox + 240, 260, ox + 240, 360, NAVY, 2.5)
    s.pl([(ox + 50, 268), (ox + 50, 360), (ox + 290, 360), (ox + 290, 320)], NAVY, 2.5, False)
    coil_v(s, ox + 290, 160, 320, A2, 5, 1)
    s.ln(ox + 312, 155, ox + 312, 325, GREY, 3); s.ln(ox + 320, 155, ox + 320, 325, GREY, 3)
    coil_v(s, ox + 340, 160, 320, A2, 5, 0)
    lab(s, ox + 268, 150, prim, A2, 'end', 17, 'bold')
    s.ln(ox + 340, 160, ox + 355, 160, A2, 2.5); s.ln(ox + 340, 320, ox + 355, 320, A2, 2.5)
    if short: s.ln(ox + 355, 160, ox + 355, 320, RED, 4)
    else:
        circ(s, ox + 357, 160, 4, '#ffffff', A2, 2); circ(s, ox + 357, 320, 4, '#ffffff', A2, 2)
    lab(s, ox + 312, 352, sec, RED if short else A2, 'middle', 17, 'bold')
    lab(s, ox + 185, 395, cap[0], NAVY); lab(s, ox + 185, 420, cap[1], NAVY)
panel(20, 'No load loss test', 'Rated V', 'LV', 'HV open', False, ['Rated voltage, other winding open', 'W: core loss, A: magnetizing current'])
panel(410, 'Load loss and impedance test', 'Reduced V', 'HV', 'LV shorted', True, ['Reduced voltage, other side shorted', 'W: winding loss, V: impedance volts'])
fig(slug, 'transformer-routine-and-type-tests-loss-test-circuit-diagram',
    'Transformer routine and type tests: no load loss and load loss test circuit with wattmeter',
    'Diagram by Instrumentation Blog of two routine test circuits: no load loss at rated voltage with one winding open, and load loss at reduced voltage with one winding shorted.',
    '6 Routine Tests Performed on Every Unit', s.svg())

s = S(640, 'Transformer routine test sequence flowchart from insulation resistance to applied and induced voltage tests')
s.head('Transformer Factory Test Sequence Flowchart', A2)
s.box(200, 55, 320, 50, ['1. Insulation resistance test'], L, A2, size=18)
s.ar(360, 105, 360, 123)
s.dia(360, 165, 260, 80, ['Insulation', 'dry and sound?'], DIA, A2, 17)
s.ar(490, 165, 578, 165); no(s, 534, 155, 'middle')
s.box(580, 130, 200, 70, ['Dry out or repair', 'before HV tests'], '#ffffff', RED, size=17)
s.ar(360, 205, 360, 233); yes(s, 370, 224)
seq = ['2. Winding resistance test', '3. Ratio and vector group', '4. No load loss and current', '5. Load loss and impedance', '6. Applied and induced voltage']
for i, t in enumerate(seq):
    y = 235 + i * 75
    s.box(200, y, 320, 50, [t], RED if i == 4 else ('#ffffff' if i % 2 == 0 else L), A2, '#ffffff' if i == 4 else NAVY, 18)
    if i < 4: s.ar(360, y + 50, 360, y + 73)
s.pl([(545, 235), (560, 235), (560, 535), (545, 535)], A, 2.5, False)
lab(s, 575, 378, 'Low voltage,', A2, 'start', 17, 'bold'); lab(s, 575, 402, 'non destructive', A2, 'start', 17)
lab(s, 545, 591, 'High voltage tests last', RED, 'start', 17, 'bold')
lab(s, 100, 420, 'Routine tests,', A2, 'middle', 17, 'bold'); lab(s, 100, 444, 'every unit', A2, 'middle', 17)
fig(slug, 'transformer-routine-and-type-tests-sequence-flowchart',
    'Transformer factory test sequence flowchart from insulation resistance to applied and induced voltage',
    'Diagram by Instrumentation Blog of the factory test order: low voltage checks such as insulation resistance and winding resistance come first, high voltage dielectric tests last.',
    'Typical Factory Test Sequence', s.svg())

s = S(480, 'Transformer winding resistance temperature correction formula and worked example from 32 to 75 degrees')
s.head('Winding Resistance Temperature Correction', A2)
s.box(40, 55, 720, 62, ['R2 = R1 × (T + t2) ÷ (T + t1)'], L, A2, size=22)
s.box(40, 140, 350, 125, ['Where', 'T = 234.5 for copper', 't1 = temperature at measurement', 't2 = reference temperature'], '#ffffff', A2, size=17)
s.box(420, 140, 140, 125, ['Measured', '0.850 Ω', 'at 32 °C'], '#ffffff', A2, size=18)
s.ar(562, 202, 616, 202, A, 3)
s.box(620, 140, 140, 125, ['Corrected', '0.987 Ω', 'at 75 °C'], A, A2, '#ffffff', 18)
s.box(40, 290, 720, 125, ['Worked example', 'R2 = 0.850 × (234.5 + 75) ÷ (234.5 + 32)', 'R2 = 0.850 × 309.5 ÷ 266.5 = 0.987 ohms'], L, A2, size=19)
lab(s, 400, 455, 'Compare readings only after correcting to the same reference temperature', A2, 'middle', 17, 'bold')
fig(slug, 'transformer-routine-and-type-tests-resistance-correction-infographic',
    'Transformer winding resistance temperature correction, 0.850 ohm at 32 C to 0.987 ohm',
    'Diagram by Instrumentation Blog of the copper winding resistance correction: 0.850 ohm measured at 32 degrees becomes 0.987 ohm at the 75 degree reference.',
    'Correcting Winding Resistance for Temperature', s.svg())

main()
