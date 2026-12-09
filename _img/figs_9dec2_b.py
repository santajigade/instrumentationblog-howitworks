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
def path(s, d, stroke=NAVY, sw=2.5, fill='none', dash=None, arrow=False):
    dd = f' stroke-dasharray="{dash}"' if dash else ''
    m = ' marker-end="url(#ah)"' if arrow else ''
    s.raw(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{dd}{m}/>')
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
def yes(s, x, y, a='start'): s.t(x, y, 'Yes', 17, GREEN, 'bold', a)
def no(s, x, y, a='start'): s.t(x, y, 'No', 17, RED, 'bold', a)
def lab(s, x, y, t, c=NAVY, anchor='middle', size=17, w='normal'): s.t(x, y, t, size, c, w, anchor)
def tile(s, x, y, w, h, big, small, A, A2, L, bsize=26):
    rect(s, x, y, w, h, L, A, 2.5, 10)
    s.t(x + w / 2, y + h / 2 - 2, big, bsize, A2, 'bold')
    s.t(x + w / 2, y + h / 2 + 26, small, 17, NAVY)
def ground(s, x, y, c=NAVY):
    for i, hw in enumerate((22, 14, 6)): s.ln(x - hw, y + i * 7, x + hw, y + i * 7, c, 2.5)

# ================= 1. Cable sizing for motor feeders =================
slug = 'cable-sizing-motor-feeders'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'

s = S(540, 'Cable sizing for a 22 kW motor feeder with 120 m run, 45 degree ambient and three cables grouped in one conduit')
s.head('Cable Sizing for a Motor Feeder: Derating Diagram', A2)
s.box(40, 90, 170, 130, ['MCC', '415 V feeder', 'with breaker'], L, A2, size=18)
for yy in (150, 160, 170): s.ln(210, yy, 628, yy, A2, 3)
circ(s, 690, 160, 60, L, A2, 3)
s.t(690, 170, 'M', 30, A2, 'bold')
lab(s, 690, 245, '22 kW, 415 V', A2, 'middle', 18, 'bold')
lab(s, 420, 135, '120 m run, 3 core copper PVC cable', A2, 'middle', 18, 'bold')
lab(s, 420, 198, 'FLC 39.1 A, design current 1.25 x FLC = 48.9 A', NAVY)
lab(s, 420, 228, 'Start inrush 6 to 7 times FLC lasts only seconds', GREY)
circ(s, 170, 390, 92, '#f3f4f6', GREY, 3)
for cx, cy in ((130, 412), (210, 412), (170, 343)):
    circ(s, cx, cy, 38, '#ffffff', A2, 2.5)
    for k in range(3):
        an = math.radians(90 + k * 120)
        circ(s, round(cx + 17 * math.cos(an), 1), round(cy - 17 * math.sin(an), 1), 10, '#f59e0b', A2, 1.5)
lab(s, 170, 510, '3 circuits touching', A2, 'middle', 18, 'bold')
lab(s, 170, 532, 'grouping Cg = 0.70', A2)
s.box(300, 290, 210, 110, ['Ambient 45°C', 'Ca = 0.79', 'PVC insulation'], '#fff7ed', '#c2410c', size=18)
s.box(290, 425, 230, 85, ['Combined derating', '0.79 x 0.70 = 0.553'], L, A2, size=18)
s.box(545, 290, 225, 220, ['35 mm² check', 'Iz 90 A x 0.553', '= 49.8 A', 'more than 48.9 A', 'so it passes'], '#ecfdf5', GREEN, size=18)
fig(slug, 'cable-sizing-motor-feeder-derating-diagram',
    'Cable sizing diagram for a 22 kW motor feeder with temperature and grouping derating',
    'Diagram by Instrumentation Blog of a 22 kW motor feeder where 45°C ambient and three grouped cables derate a 35 mm² cable to 49.8 A.',
    'Why Motor Feeders Need Special Attention', s.svg())

s = S(690, 'Motor feeder cable sizing procedure flowchart with derated ampacity check and 5 percent voltage drop check')
s.head('Motor Cable Sizing Procedure Flowchart (IEC 60364)', A2)
steps = [['1. Full load current', 'FLC = P ÷ (√3 × V × pf × η)'], ['2. Design current', 'I design = 1.25 × FLC'],
         ['3. Derating factors', 'Ca (temperature) × Cg (grouping)'], ['4. Select cable', 'Iz min = I design ÷ (Ca × Cg)']]
for i, st in enumerate(steps):
    y = 60 + i * 80
    s.box(40, y, 320, 62, st, L, A2, size=17)
    if i: s.ar(200, y - 18, 200, y - 2)
s.ar(200, 362, 200, 388)
s.dia(200, 440, 300, 104, ['Iz × Ca × Cg', '≥ I design?'], '#fff7e6', A2, 18)
s.ar(350, 440, 468, 440); no(s, 372, 430)
s.box(470, 410, 280, 60, ['Upsize one cable step'], '#fef2f2', RED, size=18)
s.pl([(610, 410), (610, 331), (362, 331)])
s.ar(200, 492, 200, 523); yes(s, 212, 512)
s.box(40, 525, 320, 62, ['5. Voltage drop with FLC', 'Vd = 1.732 × FLC × L × R ÷ 1000'], L, A2, size=17)
s.dia(610, 556, 260, 96, ['Drop ≤ 5%?'], '#fff7e6', A2, 18)
s.ar(360, 556, 478, 556)
s.ar(610, 508, 610, 472); no(s, 622, 496)
s.box(470, 628, 280, 50, ['Final cable size'], '#ecfdf5', GREEN, size=18)
s.ar(610, 604, 610, 626); yes(s, 622, 620)
lab(s, 200, 640, 'The larger size of the two checks wins', A2, 'middle', 17, 'bold')
fig(slug, 'cable-sizing-motor-feeder-procedure-flowchart',
    'Motor cable sizing flowchart: FLC, 1.25 design current, derating, ampacity and voltage drop checks',
    'Diagram by Instrumentation Blog of the five step IEC 60364 motor cable sizing procedure, upsizing until both ampacity and the 5% voltage drop pass.',
    'The 5-Step Cable Sizing Procedure', s.svg())

s = S(540, 'Cable sizing worked example for a 22 kW 415 V motor with 120 m run giving 35 square mm copper cable')
s.head('Cable Sizing Worked Example: 22 kW Motor, 120 m', A2)
lab(s, 400, 70, '415 V, pf 0.85, efficiency 0.92, 45°C ambient, 3 cables in conduit', GREY)
for i, (b, sm) in enumerate([('39.1 A', 'Full load current'), ('48.9 A', '1.25 × FLC'), ('0.553', 'Ca × Cg'), ('88.4 A', 'Iz minimum')]):
    tile(s, 27 + i * 187, 90, 175, 100, b, sm, A, A2, L, 28)
lab(s, 30, 240, 'Derated capacity = Iz × 0.553', A2, 'start', 18, 'bold')
sc = 7
rect(s, 260, 262, 40.4 * sc, 40, '#fecaca', RED, 2)
rect(s, 260, 322, 49.8 * sc, 40, '#bbf7d0', GREEN, 2)
lab(s, 245, 288, '25 mm², Iz 73 A', A2, 'end', 18, 'bold')
lab(s, 245, 348, '35 mm², Iz 90 A', A2, 'end', 18, 'bold')
lab(s, 260 + 40.4 * sc - 10, 288, '40.4 A, fail', RED, 'end', 18, 'bold')
lab(s, 260 + 49.8 * sc + 10, 348, '49.8 A, pass', GREEN, 'start', 18, 'bold')
xd = 260 + 48.9 * sc
s.ln(xd, 252, xd, 372, NAVY, 2.5, '6 5')
lab(s, xd, 392, 'Design current 48.9 A', NAVY, 'middle', 17, 'bold')
s.box(30, 415, 740, 110, ['Voltage drop on 35 mm² (use FLC)', 'Vd = 1.732 × 39.1 × 120 × 0.554 ÷ 1000 = 4.51 V = 1.09%',
                          'Within the 5% limit: final choice 35 mm² copper, 3 core PVC'], L, A2, size=18)
fig(slug, 'cable-sizing-22-kw-motor-worked-example-infographic',
    'Cable size calculation for 22 kW motor: 25 mm² fails, 35 mm² passes at 1.09% drop',
    'Diagram by Instrumentation Blog of the 22 kW motor worked example: FLC 39.1 A, design current 48.9 A, derating 0.553 and 35 mm² cable with 1.09% drop.',
    'Worked Example: 22 kW Motor Feeder, 120 m Run', s.svg())

# ================= 2. Autotransformer =================
slug = 'autotransformer-working-principle'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'

s = S(520, 'Step down autotransformer diagram with single winding, tap, 230 V input, 180 V output and common winding current')
s.head('Autotransformer Diagram: One Winding With a Tap', A2)
rect(s, 372, 104, 12, 340, '#9ca3af', GREY, 1.5)
d = 'M 400 110 ' + ' '.join('a 11 11 0 0 1 0 22' for _ in range(15))
path(s, d, A, 3)
s.ln(400, 100, 400, 110, NAVY, 2.5); s.ln(400, 440, 400, 450, NAVY, 2.5)
circ(s, 150, 275, 36, '#ffffff', NAVY, 2.5)
path(s, 'M 132 275 q 9 -16 18 0 q 9 16 18 0', NAVY, 2.5)
s.pl([(150, 239), (150, 100), (400, 100)], NAVY, 2.5, False)
s.pl([(150, 311), (150, 450), (660, 450), (660, 372)], NAVY, 2.5, False)
dot(s, 400, 450)
dot(s, 411, 182, A, 6)
s.pl([(411, 182), (660, 182), (660, 248)], NAVY, 2.5, False)
rect(s, 600, 250, 120, 120, L, A2, 2.5, 8)
lab(s, 660, 290, 'Load', A2, 'middle', 18, 'bold'); lab(s, 660, 315, '180 V'); lab(s, 660, 340, '2 kVA')
lab(s, 75, 270, 'Supply', A2, 'middle', 18, 'bold'); lab(s, 75, 294, '230 V')
s.ar(220, 100, 290, 100, A, 3); lab(s, 255, 88, 'I high 8.70 A', A2, 'middle', 17, 'bold')
s.ar(480, 182, 560, 182, A, 3); lab(s, 520, 170, 'I low 11.11 A', A2, 'middle', 17, 'bold')
lab(s, 520, 140, 'Series section', A2, 'middle', 18, 'bold')
s.box(430, 280, 150, 100, ['Common', 'section', '2.42 A'], L, A2, size=18)
lab(s, 340, 480, 'Core', GREY, 'end')
s.ln(345, 474, 370, 440, GREY, 1.5)
lab(s, 560, 488, 'K = 180 ÷ 230 = 0.783', A2, 'middle', 18, 'bold')
lab(s, 560, 512, 'only 0.43 kVA of 2 kVA is transformed', NAVY)
fig(slug, 'autotransformer-step-down-winding-tap-diagram',
    'Autotransformer diagram with one winding, tap, 230 V input and 180 V output currents',
    'Diagram by Instrumentation Blog of a step down autotransformer: 230 V across the whole winding, 180 V load from the tap and 2.42 A in the common section.',
    'How an Autotransformer Transfers Power', s.svg())

s = S(620, 'Autotransformer starter closed transition sequence flowchart with 65 percent tap start and 80 percent tap fallback')
s.head('Autotransformer Starter Sequence Flowchart', A2)
s.box(70, 60, 380, 62, ['1. Start contactor closes', 'motor fed from the 65% tap'], L, A2, size=17)
s.ar(260, 122, 260, 143)
s.box(70, 145, 380, 62, ['2. Motor accelerates', 'reduced voltage, 42% line current'], L, A2, size=17)
s.ar(260, 207, 260, 228)
s.dia(260, 280, 320, 100, ['Stalls or run up', 'too long?'], '#fff7e6', A2, 18)
s.ar(420, 280, 518, 280); yes(s, 440, 270)
s.box(520, 250, 250, 62, ['Move to 80% tap', '64% line current'], '#fef2f2', RED, size=17)
s.pl([(645, 250), (645, 91), (452, 91)])
s.ar(260, 330, 260, 358); no(s, 272, 350)
s.box(70, 360, 380, 62, ['3. Star point opens', 'winding acts as series reactor'], L, A2, size=17)
s.ar(260, 422, 260, 443)
s.box(70, 445, 380, 62, ['4. Run contactor closes', 'full voltage, no disconnection'], L, A2, size=17)
s.ar(260, 507, 260, 528)
s.box(70, 530, 380, 62, ['5. Start contactor opens', 'autotransformer out of circuit'], '#ecfdf5', GREEN, size=17)
s.box(500, 400, 270, 130, ['Closed transition', 'Korndorfer method', 'avoids the current and', 'torque surge'], '#ffffff', A2, size=17)
fig(slug, 'autotransformer-starter-closed-transition-flowchart',
    'Autotransformer starter flowchart: 65% tap start, run up check, star point open, run contactor',
    'Diagram by Instrumentation Blog of the five step closed transition autotransformer starter sequence, moving from the 65% tap to 80% only if run up fails.',
    'Autotransformer Starter for Induction Motors', s.svg())

s = S(570, 'Autotransformer copper saving chart for K 0.783, 0.5 and 0.1 with starter tap line current and torque table')
s.head('Autotransformer Copper Saving and Starter Tap Chart', A2)
lab(s, 30, 75, 'Copper needed vs a two winding transformer = 1 minus K', A2, 'start', 18, 'bold')
x0, W = 250, 500
for i, (k, need) in enumerate([('0.783', 21.7), ('0.5', 50), ('0.1', 90)]):
    y = 92 + i * 52
    lab(s, 235, y + 26, f'K = {k}', A2, 'end', 18, 'bold')
    wn = W * need / 100
    rect(s, x0, y, wn, 38, A, A2, 1.5); rect(s, x0 + wn, y, W - wn, 38, '#fde68a', A2, 1.5)
    lab(s, x0 + wn / 2, y + 25, f'{need:g}%', '#ffffff', 'middle', 17, 'bold')
    lab(s, x0 + wn + (W - wn) / 2, y + 25, f'{100 - need:g}%', A2, 'middle', 17, 'bold')
rect(s, 250, 256, 20, 20, A, A2, 1.5); lab(s, 278, 272, 'Copper needed', NAVY, 'start')
rect(s, 450, 256, 20, 20, '#fde68a', A2, 1.5); lab(s, 478, 272, 'Copper saved', NAVY, 'start')
lab(s, 30, 318, 'Autotransformer starter taps, percent of direct on line', A2, 'start', 18, 'bold')
table(s, 30, 332, [(160, 'Tap'), (190, 'Motor voltage'), (190, 'Line current'), (200, 'Starting torque')],
      [['80%', '80%', '64%', '64%'], ['65%', '65%', '42%', '42%'], ['50%', '50%', '25%', '25%']], A, A2, L, 44)
lab(s, 400, 540, 'Example: 600 A DOL start on the 65% tap gives 253.5 A line current', NAVY)
fig(slug, 'autotransformer-copper-saving-tap-chart-infographic',
    'Autotransformer copper saving chart and starter taps 80, 65, 50 percent line current table',
    'Diagram by Instrumentation Blog showing autotransformer copper needed as 1 minus K, with 78.3% saved at K 0.783, plus starter tap current and torque.',
    'Copper Saving in an Autotransformer', s.svg())

# ================= 3. Sample conditioning system =================
slug = 'sample-conditioning-system-analyzer'
A, A2, L = '#1d4ed8', '#1e3a8a', '#eff6ff'

s = S(540, 'Sample conditioning system fast loop diagram with probe, slip stream, filter, regulator, cooler and analyzer')
s.head('Sample Conditioning System Fast Loop Diagram', A2)
rect(s, 30, 100, 740, 34, '#dbeafe', A2, 2.5)
s.ar(300, 117, 500, 117, A2, 2.5)
lab(s, 40, 82, 'Tap: high pressure point', A2, 'start', 17, 'bold')
lab(s, 760, 82, 'Return: low pressure point', A2, 'end', 17, 'bold')
s.ln(120, 117, 120, 134, A, 4)
s.pl([(120, 134), (120, 470), (720, 470), (720, 140)], A, 3.5)
lab(s, 450, 500, 'Fast loop: large flow at 1 to 2 m/s', A2, 'middle', 18, 'bold')
s.ar(215, 470, 215, 332, A, 2.5)
lab(s, 228, 420, 'Slip stream, small flow', A2, 'start')
for (x, w, t) in [(165, 105, 'Filter'), (290, 115, 'Regulator'), (425, 100, 'Cooler')]:
    s.box(x, 262, w, 68, [t], L, A2, size=18)
s.ar(270, 296, 288, 296); s.ar(405, 296, 423, 296); s.ar(525, 296, 543, 296)
s.box(545, 255, 140, 82, ['Analyzer'], '#dbeafe', A2, size=18)
s.ar(615, 255, 615, 190); lab(s, 628, 205, 'Vent', A2, 'start', 17, 'bold')
s.ar(615, 440, 615, 339); lab(s, 628, 420, 'Cal gas', A2, 'start', 17, 'bold')
lab(s, 135, 230, 'Probe', A2, 'start', 17, 'bold')
fig(slug, 'sample-conditioning-system-fast-loop-diagram',
    'Sample conditioning system fast loop diagram with slip stream, filter, regulator and analyzer',
    'Diagram by Instrumentation Blog of a fast loop that circulates sample from a high pressure tap to a low pressure return, with a conditioned slip stream to the analyzer.',
    'Fast Loop and Bypass Design', s.svg())

s = S(600, 'Seven stages of a sample conditioning system from sample probe to stream switching shown as a flowchart')
s.head('Sample Conditioning System: 7 Stages Flowchart', A2)
st = [('Sample probe', 'extracts fluid from the pipe centre'), ('Fast loop', 'moves a large flow near the analyzer'),
      ('Filtration', 'bypass or coalescing filters remove particles'), ('Pressure reduction', 'regulators drop to analyzer inlet level'),
      ('Temperature control', 'coolers or heaters hold the right phase'), ('Moisture removal', 'chillers or permeation dryers'),
      ('Stream switching', 'selects process streams and calibration gas')]
for i, (t1, t2) in enumerate(st):
    y = 62 + i * 76
    rect(s, 110, y, 600, 58, L if i % 2 == 0 else '#ffffff', A2, 2, 10)
    num(s, 140, y + 29, i + 1, A, 17)
    lab(s, 170, y + 24, t1, A2, 'start', 18, 'bold'); lab(s, 170, y + 47, t2, NAVY, 'start')
    if i < 6: s.ar(410, y + 58, 410, y + 74)
fig(slug, 'sample-conditioning-system-seven-stages-flowchart',
    'Sample conditioning stages flowchart from probe and fast loop to filter, regulator and stream switch',
    'Diagram by Instrumentation Blog of the seven stages that take process fluid from the sample probe to the analyzer while preserving its composition.',
    '7 Proven Stages from Tap to Analyzer', s.svg())

s = S(520, 'Sample line lag time calculation for 4 mm tube 30 m long at 1.5 L per minute giving 15.1 seconds')
s.head('Sample Line Lag Time Calculation Example', A2)
rect(s, 60, 66, 680, 40, '#dbeafe', A2, 2.5, 20)
lab(s, 400, 92, '30 m of 4 mm ID tubing, flow 1.5 L/min at line conditions', A2, 'middle', 17, 'bold')
s.box(30, 130, 360, 140, ['Line volume', 'V = π ÷ 4 × ID² × L', '= 0.7854 × 0.004² × 30', '= 0.377 L'], L, A2, size=18)
s.box(410, 130, 360, 140, ['Lag time', 't = V ÷ Q', '= 0.377 ÷ 1.5 = 0.251 min', '= 15.1 s'], L, A2, size=18)
lab(s, 30, 310, 'Sample velocity = Q ÷ area = 1.99 m/s', A2, 'start', 18, 'bold')
x0, sc = 100, 200
rect(s, x0 + 1 * sc, 330, 1 * sc, 36, '#bbf7d0', GREEN, 1.5)
s.ln(x0, 366, x0 + 3 * sc, 366, NAVY, 2.5)
for v in range(4):
    s.ln(x0 + v * sc, 366, x0 + v * sc, 376, NAVY, 2); lab(s, x0 + v * sc, 396, f'{v} m/s', NAVY)
lab(s, x0 + 1.5 * sc, 354, 'Target 1 to 2 m/s', GREEN, 'middle', 17, 'bold')
xm = x0 + 1.99 * sc
poly(s, [(xm - 9, 318), (xm + 9, 318), (xm, 332)], RED, RED, 1)
lab(s, xm + 14, 324, '1.99', RED, 'start', 17, 'bold')
s.box(30, 420, 740, 85, ['Total lag = analyzer cycle time + sample transport', 'Industry target: about one minute of total response'], L, A2, size=18)
fig(slug, 'sample-conditioning-system-lag-time-infographic',
    'Sample line lag time example: 4 mm tube, 30 m, 1.5 L/min gives 15.1 s',
    'Diagram by Instrumentation Blog of the transport lag worked example: line volume 0.377 L, lag time 15.1 s and velocity 1.99 m/s inside the 1 to 2 m/s target.',
    'Calculating Sample Lag Time', s.svg())

# ================= 4. TDLAS =================
slug = 'tdlas-tunable-diode-laser-analyzer'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

s = S(540, 'TDLAS cross stack analyzer diagram with laser transmitter, purge air, optical path across duct and receiver')
s.head('TDLAS Cross Stack Analyzer Installation Diagram', A2)
rect(s, 270, 110, 260, 380, '#fef3c7', '#fef3c7', 1)
s.ln(270, 100, 270, 490, GREY, 6); s.ln(530, 100, 530, 490, GREY, 6)
rect(s, 248, 255, 22, 30, '#d1d5db', GREY, 2); rect(s, 530, 255, 22, 30, '#d1d5db', GREY, 2)
s.box(30, 220, 200, 100, ['Laser', 'transmitter', 'tunable diode'], L, A2, size=18)
s.box(570, 220, 200, 100, ['Receiver', 'photodiode and', 'electronics'], L, A2, size=18)
s.ln(230, 270, 570, 270, RED, 3, '10 6')
s.ar(240, 165, 240, 250, A, 2.5); lab(s, 250, 155, 'Purge air', A2, 'end', 17, 'bold')
s.ar(560, 165, 560, 250, A, 2.5); lab(s, 550, 155, 'Purge air', A2, 'start', 17, 'bold')
s.ln(275, 228, 525, 228, A2, 2); s.ar(400, 228, 277, 228, A2, 2); s.ar(400, 228, 523, 228, A2, 2)
lab(s, 400, 218, 'Optical path L', A2, 'middle', 17, 'bold')
for x in (330, 470): s.ar(x, 440, x, 300, '#b45309', 3)
lab(s, 400, 365, 'Flue gas', '#92400e', 'middle', 18, 'bold'); lab(s, 400, 390, 'up to 1500°C', '#92400e')
s.box(30, 380, 200, 85, ['Reference cell', 'keeps line lock'], '#ffffff', A2, size=17)
s.ar(130, 380, 130, 322)
s.box(570, 380, 200, 85, ['Live T and P', 'compensation'], '#ffffff', A2, size=17)
s.ar(670, 380, 670, 322)
lab(s, 670, 500, 'Output: 4 to 20 mA,', A2, 'middle', 17, 'bold'); lab(s, 670, 522, 'relay or digital', A2)
fig(slug, 'tdlas-cross-stack-analyzer-installation-diagram',
    'TDLAS analyzer cross stack diagram with laser transmitter, purge air, duct path and receiver',
    'Diagram by Instrumentation Blog of an in situ cross stack TDLAS analyzer: the laser beam crosses the duct between purged flanges to a photodiode receiver.',
    'In Situ Cross Stack vs Extractive Designs', s.svg())

s = S(670, 'TDLAS analyzer troubleshooting flowchart for transmission alarm, noisy output and line lock alarm')
s.head('TDLAS Analyzer Troubleshooting Flowchart', A2)
s.box(80, 55, 340, 52, ['Reading wrong or alarm'], L, A2, size=18)
s.ar(250, 107, 250, 128)
s.dia(250, 180, 320, 100, ['Transmission alarm', 'or reading zero?'], '#fff7e6', A2, 18)
s.ar(410, 180, 468, 180); yes(s, 425, 170)
s.box(470, 140, 300, 80, ['Blocked beam likely', 'check purge, windows', 'and alignment'], '#fef2f2', RED, size=17)
s.ar(250, 230, 250, 278); no(s, 262, 258)
s.dia(250, 330, 320, 100, ['Noisy output,', 'transmission OK?'], '#fff7e6', A2, 18)
s.ar(410, 330, 468, 330); yes(s, 425, 320)
s.box(470, 295, 300, 70, ['Check 4 to 20 mA', 'shielding and grounding'], '#fef2f2', RED, size=17)
s.ar(250, 380, 250, 428); no(s, 262, 408)
s.dia(250, 480, 320, 100, ['Line lock or', 'reference alarm?'], '#fff7e6', A2, 18)
s.ar(410, 480, 468, 480); yes(s, 425, 470)
s.box(470, 445, 300, 70, ['Verify line lock', 'and reference cell'], '#fef2f2', RED, size=17)
s.ar(250, 530, 250, 563); no(s, 262, 552)
s.box(80, 565, 340, 88, ['Check live T and P,', 'look for interfering gas,', 'compare with known gas'], L, A2, size=17)
fig(slug, 'tdlas-analyzer-troubleshooting-flowchart',
    'TDLAS analyzer troubleshooting flowchart for transmission alarm, noisy 4 to 20 mA and line lock',
    'Diagram by Instrumentation Blog of a TDLAS troubleshooting flow: blocked beam, loop shielding, line lock, then temperature, pressure and interfering gas checks.',
    'Troubleshooting Common Problems', s.svg())

s = S(530, 'TDLAS Beer Lambert law concentration calculation with absorption dip graph and worked example values')
s.head('TDLAS Beer Lambert Law Concentration Example', A2)
s.box(30, 70, 370, 250, ['Beer Lambert law', 'A = ln(I0 ÷ I) = k × C × L', 'C = A ÷ (k × L)', '', 'A = ln(1000 ÷ 985) = 0.01511', 'C = 0.01511 ÷ 0.005 = 3.02 %'], L, A2, size=18)
gx0, gy0 = 440, 290
s.ln(gx0, gy0, 770, gy0, NAVY, 2.5); s.ln(gx0, gy0, gx0, 80, NAVY, 2.5)
pts = []
for i in range(0, 101):
    x = gx0 + 10 + i * 3.1
    yv = 120 + 95 * math.exp(-((i - 50) / 11) ** 2)
    pts.append((round(x, 1), round(yv, 1)))
s.pl(pts, A, 3, False)
s.ln(gx0 + 10, 120, 760, 120, GREY, 1.5, '5 4')
lab(s, 760, 110, 'I0 = 1000 mV', A2, 'end', 17, 'bold')
dot(s, gx0 + 10 + 50 * 3.1, 215, RED, 6)
lab(s, gx0 + 10 + 50 * 3.1, 245, 'I = 985 mV', RED, 'middle', 17, 'bold')
lab(s, 605, 312, 'Laser wavelength scan', NAVY)
lab(s, 448, 100, 'Signal', NAVY, 'start')
lab(s, 605, 340, 'Dip depth drawn larger than real', GREY)
for i, (b, sm) in enumerate([('1000 mV', 'I0'), ('985 mV', 'I'), ('0.0025', 'k'), ('2 m', 'path L'), ('3.02 %', 'C')]):
    tile(s, 30 + i * 150, 370, 140, 100, b, sm, A, A2, L if i < 4 else '#ede9fe', 22)
lab(s, 400, 505, 'Firmware compensates k for live gas temperature and pressure', A2, 'middle', 17, 'bold')
fig(slug, 'tdlas-beer-lambert-law-concentration-infographic',
    'TDLAS Beer Lambert law example: absorbance 0.01511 over 2 m path gives 3.02 percent gas',
    'Diagram by Instrumentation Blog of the TDLAS Beer Lambert worked example: I0 1000 mV, I 985 mV, k 0.0025 and L 2 m give 3.02 % concentration.',
    'Beer Lambert Law and the Concentration Formula', s.svg())

# ================= 5. Flow conditioner =================
slug = 'flow-conditioner-straight-run'
A, A2, L = '#15803d', '#14532d', '#f0fdf4'

s = S(520, 'Flow conditioner diagram showing swirl after an elbow, perforated plate and developed velocity profile before an orifice meter')
s.head('Flow Conditioner Diagram: Swirl to Developed Profile', A2)
path(s, 'M 60 70 V 270 Q 60 320 110 320 H 770', GREY, 4)
path(s, 'M 160 70 V 220 H 770', GREY, 4)
s.ar(110, 72, 110, 150, A2, 3); lab(s, 110, 62, 'Flow', A2, 'middle', 17, 'bold')
for k, ln_ in enumerate((30, 42, 55, 70, 85)):
    y = 232 + k * 19
    s.ar(200, y, 200 + ln_, y, '#b45309', 2.5)
path(s, 'M 305 236 a 16 26 0 1 1 0 52', '#b45309', 2.5, arrow=True)
rect(s, 372, 222, 16, 96, A, A2, 1.5)
for k in range(5): rect(s, 374, 230 + k * 18, 12, 8, '#ffffff', '#ffffff', 0.5)
for k in range(5):
    y = 232 + k * 19
    s.ar(430, y, 490, y, A2, 2.5)
for k, ln_ in enumerate((40, 62, 72, 62, 40)):
    y = 232 + k * 19
    s.ar(560, y, 560 + ln_, y, A2, 2.5)
s.ln(686, 222, 686, 255, NAVY, 7); s.ln(686, 285, 686, 318, NAVY, 7)
lab(s, 175, 205, 'Swirl, skewed', '#92400e', 'start', 17, 'bold')
lab(s, 460, 205, 'Swirl free', A2, 'middle', 17, 'bold')
lab(s, 595, 205, 'Developed', A2, 'middle', 17, 'bold')
lab(s, 715, 205, 'Orifice', NAVY, 'middle', 17, 'bold')
lab(s, 380, 350, 'Perforated plate', A2, 'middle', 18, 'bold')
s.ln(388, 375, 686, 375, NAVY, 1.5); s.ar(540, 375, 390, 375, NAVY, 2); s.ar(540, 375, 684, 375, NAVY, 2)
lab(s, 540, 400, 'Profile fully developed after 5 to 8 D', NAVY, 'middle', 17, 'bold')
s.box(30, 425, 740, 80, ['Two elbows in different planes make swirl that lasts 50 D or more', 'A well chosen conditioner removes 80 to 90% of pipeline swirl'], L, A2, size=17)
fig(slug, 'flow-conditioner-swirl-velocity-profile-diagram',
    'Flow conditioner diagram: elbow swirl, perforated plate and developed velocity profile before meter',
    'Diagram by Instrumentation Blog of a perforated plate flow conditioner breaking elbow swirl so the velocity profile is fully developed 5 to 8 D downstream.',
    'How Swirl and Profile Distortion Upset a Meter', s.svg())

s = S(560, 'Straight run length flowchart for a flow meter with pipe ID, D multiples and flow conditioner decision')
s.head('Straight Run Length Check Flowchart', A2)
s.box(60, 60, 380, 62, ['1. Find meter type', 'and actual pipe inside diameter'], L, A2, size=17)
s.ar(250, 122, 250, 143)
s.box(60, 145, 380, 62, ['2. Read D multiples', 'from the maker table'], L, A2, size=17)
s.ar(250, 207, 250, 228)
s.box(60, 230, 380, 62, ['3. Upstream = ID × upstream D', 'Downstream = ID × downstream D'], L, A2, size=17)
s.box(480, 70, 290, 140, ['Example, 200 mm ID', 'Upstream 10 D = 2.00 m', 'Downstream 5 D = 1.00 m', 'Total = 3.00 m'], '#ffffff', A2, size=17)
s.pl([(440, 261), (625, 261), (625, 212)], GREY, 2, True, '5 4')
s.ar(250, 292, 250, 318)
s.dia(250, 370, 320, 100, ['Run fits the', 'pipe rack?'], '#fff7e6', A2, 18)
s.ar(410, 370, 478, 370); no(s, 425, 360)
s.box(480, 320, 290, 120, ['Fit a flow conditioner', 'at tested spacing, or', 'choose a less sensitive', 'meter'], '#fef2f2', RED, size=17)
s.ar(250, 420, 250, 453); yes(s, 262, 442)
s.box(60, 455, 380, 62, ['Install with full straight run', 'and centred gaskets'], '#ecfdf5', GREEN, size=17)
fig(slug, 'flow-conditioner-straight-run-length-flowchart',
    'Straight run length flowchart: pipe ID times D multiples, flow conditioner if too long',
    'Diagram by Instrumentation Blog of the straight length check: multiply pipe ID by the D multiples, and use a conditioner when the run does not fit.',
    'Straight Length Formula', s.svg())

s = S(570, 'Flow conditioner straight run chart comparing upstream and downstream pipe diameters for orifice, magnetic, ultrasonic, vortex and Coriolis meters')
s.head('Straight Run Requirements by Meter Type', A2)
lab(s, 120, 72, 'Meter', A2, 'middle', 18, 'bold'); lab(s, 360, 72, 'Upstream straight run', A2, 'middle', 18, 'bold')
lab(s, 690, 72, 'Downstream', A2, 'middle', 18, 'bold')
x0, sc = 215, 7
rows = [('Orifice plate', 10, 40, '10 to 40+ D', '4 to 8 D'), ('With conditioner', 17, 17, 'about 17 D total', 'included'),
        ('Magnetic', 5, 5, 'about 5 D', 'about 2 D'), ('Ultrasonic', 10, 20, '10 to 20 D', 'about 5 D'),
        ('Vortex', 15, 20, '15 to 20 D', 'about 5 D'), ('Coriolis', 0, 0, 'usually none', 'usually none')]
for i, (m, lo, hi, ut, dt) in enumerate(rows):
    y = 92 + i * 58
    rect(s, 20, y, 760, 50, L if i % 2 == 0 else '#ffffff', '#d1d5db', 1, 6)
    lab(s, 200, y + 31, m, A2, 'end', 17, 'bold')
    if lo: rect(s, x0, y + 12, lo * sc, 26, A, A2, 1.5)
    if hi > lo: rect(s, x0 + lo * sc, y + 12, (hi - lo) * sc, 26, '#bbf7d0', A2, 1.5)
    tx = x0 + hi * sc + 10 if hi else x0
    if tx + len(ut) * 9.4 > 630: tx = x0 + lo * sc + 10
    lab(s, tx, y + 31, ut, NAVY, 'start', 17, 'bold' if not hi else 'normal')
    lab(s, 705, y + 31, dt, NAVY)
s.ln(640, 92, 640, 440, '#d1d5db', 1.5)
rect(s, 215, 450, 22, 18, A, A2, 1.5); lab(s, 245, 465, 'Minimum', NAVY, 'start')
rect(s, 360, 450, 22, 18, '#bbf7d0', A2, 1.5); lab(s, 390, 465, 'Range to maximum (D = pipe diameter)', NAVY, 'start')
s.box(30, 485, 740, 72, ['Tested case: 17 D meter tube, conditioner 7.5 D before the plate,', 'passed every API 14.3 test for beta up to 0.67'], L, A2, size=17)
fig(slug, 'flow-conditioner-straight-run-by-meter-type-chart',
    'Straight run requirements chart for orifice, magnetic, ultrasonic, vortex and Coriolis flow meters',
    'Diagram by Instrumentation Blog comparing typical upstream and downstream straight pipe diameters by meter type, including an orifice run with a flow conditioner.',
    'Straight Run Requirements by Meter Type', s.svg())

# ================= 6. Wedge flow meter =================
slug = 'wedge-flow-meter-working-principle'
A, A2, L = '#b45309', '#78350f', '#fffbeb'

s = S(510, 'Wedge flow meter diagram with V shaped wedge at top of pipe, H and D dimensions, diaphragm seals and DP transmitter')
s.head('Wedge Flow Meter Construction Diagram', A2)
rect(s, 60, 180, 680, 200, '#e0f2fe', '#e0f2fe', 1)
s.ln(60, 180, 740, 180, GREY, 6); s.ln(60, 380, 740, 380, GREY, 6)
poly(s, [(355, 183), (445, 183), (400, 280)], '#9ca3af', NAVY, 2.5)
s.box(330, 60, 140, 70, ['DP', 'transmitter'], L, A2, size=18)
for x in (200, 600):
    rect(s, x - 16, 160, 32, 18, '#d1d5db', NAVY, 2)
s.pl([(200, 160), (200, 95), (328, 95)], A, 2.5, False)
s.pl([(600, 160), (600, 95), (472, 95)], A, 2.5, False)
lab(s, 188, 140, 'High side seal', A2, 'end', 17, 'bold')
lab(s, 612, 140, 'Low side seal', A2, 'start', 17, 'bold')
s.ln(100, 186, 100, 374, NAVY, 1.5); s.ar(100, 280, 100, 188, NAVY, 2); s.ar(100, 280, 100, 372, NAVY, 2)
lab(s, 82, 287, 'D', NAVY, 'middle', 20, 'bold')
s.ar(400, 330, 400, 284, NAVY, 2); s.ar(400, 330, 400, 376, NAVY, 2)
lab(s, 415, 337, 'H', NAVY, 'start', 20, 'bold')
s.ar(140, 240, 290, 240, '#0369a1', 3); s.ar(470, 320, 640, 320, '#0369a1', 3)
lab(s, 215, 228, 'Flow', '#0369a1', 'middle', 17, 'bold')
for x, r in ((160, 6), (250, 8), (330, 5), (480, 7), (560, 6), (680, 8)): circ(s, x, 368 - r, r, '#78350f', '#78350f', 1)
lab(s, 400, 410, 'Open bottom passes slurry and solids', A2, 'middle', 18, 'bold')
lab(s, 400, 440, 'H/D 0.2 to 0.6 equals beta about 0.377 to 0.791 (ISO 5167 Part 6)', NAVY)
lab(s, 400, 470, 'Velocity rises under the wedge, static pressure drops', NAVY)
fig(slug, 'wedge-flow-meter-construction-diagram',
    'Wedge flow meter diagram with V wedge, H and D opening, diaphragm seals and DP transmitter',
    'Diagram by Instrumentation Blog of a wedge flow meter: the V shaped wedge at the top of the pipe creates DP read through diaphragm seals while solids pass below.',
    'How the Wedge Element Creates Differential Pressure', s.svg())

s = S(560, 'Wedge element H/D ratio selection flowchart from largest ratio down to readable differential pressure at minimum flow')
s.head('Wedge Element H/D Ratio Selection Flowchart', A2)
s.box(60, 60, 340, 62, ['1. Start with the largest', 'H/D ratio, 0.6'], L, A2, size=17)
s.ar(230, 122, 230, 148)
s.box(60, 150, 340, 62, ['2. Calculate DP', 'at minimum flow'], L, A2, size=17)
s.ar(230, 212, 230, 243)
s.dia(230, 300, 320, 110, ['DP readable at', 'minimum flow?'], '#fff7e6', A2, 18)
s.ar(390, 300, 468, 300); no(s, 405, 290)
s.box(470, 270, 300, 62, ['Try next smaller H/D', 'for example 0.6 to 0.5'], '#fef2f2', RED, size=17)
s.pl([(620, 270), (620, 181), (402, 181)])
s.ar(230, 355, 230, 393); yes(s, 242, 380)
s.box(60, 395, 340, 90, ['Select this H/D:', 'least blockage risk and', 'lowest pumping loss'], '#ecfdf5', GREEN, size=17)
s.box(450, 370, 320, 160, ['Typical uses', '0.2: low flow viscous', '0.3: general liquids', '0.4: pulp stock, sludge', '0.5 to 0.6: heavy slurry'], '#ffffff', A2, size=17)
fig(slug, 'wedge-flow-meter-hd-ratio-selection-flowchart',
    'Wedge meter H/D ratio selection flowchart for readable DP at minimum flow and solids',
    'Diagram by Instrumentation Blog of wedge element sizing: start at the largest H/D ratio and step down only until the DP at minimum flow is readable.',
    'Wedge Element Ratios and Their Uses', s.svg())

s = S(500, 'Wedge flow meter square root curve with worked example 90 mbar of 250 mbar giving 72 cubic metres per hour')
s.head('Wedge Flow Meter Square Root Flow Example', A2)
ox, oy, P = 80, 430, 340
s.ln(ox, oy, ox + P, oy, NAVY, 2.5); s.ln(ox, oy, ox, oy - P, NAVY, 2.5)
s.pl([(round(ox + P * (i / 50) ** 2, 1), round(oy - P * i / 50, 1)) for i in range(51)], A, 3.5, False)
px, py = ox + 0.36 * P, oy - 0.6 * P
s.ln(px, oy, px, py, GREY, 1.5, '5 4'); s.ln(ox, py, px, py, GREY, 1.5, '5 4')
dot(s, px, py, RED, 6)
lab(s, px + 14, py + 30, '90 mbar gives 72 m³/h', RED, 'start', 17, 'bold')
p2x, p2y = ox + 0.01 * P, oy - 0.1 * P
lab(s, 610, 478, 'At 1% DP the flow is only 10%', A2, 'middle', 17, 'bold')
for v in (0, 50, 100):
    lab(s, ox + P * v / 100, oy + 22, f'{v}', NAVY); lab(s, ox - 8, oy - P * v / 100 + 6, f'{v}', NAVY, 'end')
lab(s, px, oy + 22, '36', RED, 'middle', 17, 'bold'); lab(s, ox - 8, py + 6, '60', RED, 'end', 17, 'bold')
lab(s, ox + P / 2, oy + 50, 'DP, % of DPmax', NAVY, 'middle', 17, 'bold')
lab(s, ox + 10, oy - P - 6, 'Flow, % of Qmax', NAVY, 'start', 17, 'bold')
s.box(450, 80, 320, 175, ['Q = Qmax × √(DP ÷ DPmax)', 'Qmax 120 m³/h at 250 mbar', 'Measured DP 90 mbar', '90 ÷ 250 = 0.36, √0.36 = 0.6', 'Q = 120 × 0.6 = 72 m³/h'], L, A2, size=17)
s.box(450, 280, 320, 90, ['Uncalibrated: 2 to 5%', 'over a 3 to 1 range'], '#ffffff', A2, size=17)
s.box(450, 385, 320, 60, ['Wet calibrated: about 0.5%'], '#ecfdf5', GREEN, size=17)
fig(slug, 'wedge-flow-meter-square-root-flow-calculation-infographic',
    'Wedge flow meter calculation: 90 of 250 mbar DP gives 72 m3/h on square root curve',
    'Diagram by Instrumentation Blog of the wedge meter worked example: Q equals 120 times the square root of 90 over 250, giving 72 m³/h.',
    'Wedge Meter Flow Equation With a Worked Example', s.svg())

# ================= 7. Capacitive touch sensor =================
slug = 'capacitive-touch-sensor-working'
A, A2, L = '#0e7490', '#164e63', '#ecfeff'
CU = '#d97706'

s = S(540, 'Capacitive touch sensor diagram comparing self capacitance pad to ground and mutual capacitance transmit and receive electrodes')
s.head('Capacitive Touch Sensor: Self vs Mutual Capacitance', A2)
for px, title in ((30, 'Self capacitance'), (410, 'Mutual capacitance')):
    rect(s, px, 60, 360, 460, L, A, 2, 12)
    lab(s, px + 180, 90, title, A2, 'middle', 20, 'bold')
    rect(s, px + 30, 220, 300, 28, '#e0e7ff', '#6366f1', 2)
    rect(s, px + 30, 262, 300, 36, '#bbf7d0', GREEN, 2)
    lab(s, px + 40, 241, 'Overlay', '#3730a3', 'start', 17, 'bold')
    s.raw(f'<ellipse cx="{px + 180}" cy="150" rx="55" ry="30" fill="#fde2c8" stroke="#9a3412" stroke-width="2.5"/>')
    lab(s, px + 180, 156, 'Finger', '#9a3412', 'middle', 17, 'bold')
# self
rect(s, 140, 248, 100, 14, CU, CU, 1)
for gx in (60, 290):
    rect(s, gx, 248, 50, 14, '#ffffff', GREY, 1.5)
    for k in range(5): s.ln(gx + 4 + k * 10, 262, gx + 12 + k * 10, 248, GREY, 1.2)
for dx in (-30, 0, 30): s.ln(210 + dx, 182, 190 + dx * 0.8, 246, A, 2, '5 4')
lab(s, 340, 286, 'PCB', GREEN, 'end', 17, 'bold')
s.ln(190, 262, 190, 330, CU, 3)
s.box(100, 330, 180, 56, ['Touch controller'], '#ffffff', A2, size=17)
rect(s, 50, 400, 20, 16, CU, CU, 1); lab(s, 78, 414, 'Copper pad', NAVY, 'start')
rect(s, 200, 400, 20, 16, '#ffffff', GREY, 1.5); s.ln(203, 416, 211, 400, GREY, 1.2); s.ln(211, 416, 219, 400, GREY, 1.2); lab(s, 228, 414, 'Hatched ground', NAVY, 'start')
lab(s, 210, 450, 'Pad to ground', A2, 'middle', 18, 'bold')
lab(s, 210, 475, 'rises with a finger', NAVY)
lab(s, 210, 500, 'Buttons, sliders, proximity', NAVY)
# mutual
rect(s, 490, 248, 70, 14, CU, CU, 1); rect(s, 630, 248, 70, 14, CU, CU, 1)
lab(s, 525, 286, 'TX', A2, 'middle', 18, 'bold'); lab(s, 665, 286, 'RX', A2, 'middle', 18, 'bold'); lab(s, 720, 286, 'PCB', GREEN, 'end', 17, 'bold')
for r in (40, 60): path(s, f'M {595 - r} 248 A {r} {r * 0.7:.0f} 0 0 1 {595 + r} 248', A, 2, dash='5 4')
s.ln(570, 182, 580, 214, '#9a3412', 2, '4 4'); s.ln(620, 182, 610, 214, '#9a3412', 2, '4 4')
lab(s, 595, 330, 'Field between TX and RX', A2, 'middle', 17, 'bold')
lab(s, 590, 450, 'TX to RX coupling', A2, 'middle', 18, 'bold')
lab(s, 590, 475, 'falls with a finger', NAVY)
lab(s, 590, 500, 'Touch screens, multi touch', NAVY)
fig(slug, 'capacitive-touch-sensor-self-vs-mutual-diagram',
    'Capacitive touch sensor diagram of self capacitance pad and mutual capacitance TX RX electrodes',
    'Diagram by Instrumentation Blog comparing self capacitance, where pad to ground capacitance rises with a finger, and mutual capacitance, where TX to RX coupling falls.',
    'Self vs Mutual Capacitance', s.svg())

s = S(610, 'Capacitive touch controller detection flowchart with charge, measure, baseline tracking and touch threshold')
s.head('How a Touch Controller Detects a Touch', A2)
s.box(60, 60, 360, 58, ['1. Charge the pad'], L, A2, size=18)
s.ar(240, 118, 240, 143)
s.box(60, 145, 360, 70, ['2. Measure charge time', 'or transferred charge'], L, A2, size=17)
s.ar(240, 215, 240, 248)
s.dia(240, 300, 330, 104, ['Above threshold', 'from baseline?'], '#fff7e6', A2, 18)
s.ar(240, 352, 240, 386); yes(s, 252, 375)
s.dia(240, 440, 330, 104, ['Change was', 'quick?'], '#fff7e6', A2, 18)
s.ar(240, 492, 240, 528); yes(s, 252, 515)
s.box(60, 530, 360, 58, ['Report touch'], '#ecfdf5', GREEN, size=18)
s.box(480, 330, 270, 80, ['Slow drift: update', 'baseline only'], '#fef2f2', RED, size=17)
s.pl([(405, 300), (615, 300), (615, 328)]); no(s, 420, 290)
s.pl([(405, 440), (615, 440), (615, 412)]); no(s, 420, 430)
s.pl([(750, 370), (785, 370), (785, 89), (422, 89)])
lab(s, 600, 520, 'Baseline follows', A2, 'middle', 17, 'bold')
lab(s, 600, 545, 'temperature and humidity', NAVY)
fig(slug, 'capacitive-touch-sensor-detection-flowchart',
    'Capacitive touch detection flowchart: charge pad, measure, compare with baseline and threshold',
    'Diagram by Instrumentation Blog of touch detection: the controller charges the pad, compares the reading with a slow baseline and reports only quick changes.',
    'How the Controller Detects a Touch', s.svg())

s = S(520, 'Capacitive touch sensor overlay capacitance chart for 2 mm acrylic, 4 mm acrylic and 2 mm glass')
s.head('Touch Sensor Overlay Capacitance Formula', A2)
s.box(30, 58, 740, 100, ['C = ε0 × εr × A ÷ d', 'ε0 = 8.854 × 10^(minus 12) F/m, finger area A = 1 cm²'], L, A2, size=18)
lab(s, 30, 195, 'Added capacitance through the overlay', A2, 'start', 18, 'bold')
x0, sc = 300, 120
for i, (t, v, c) in enumerate([('Acrylic εr 3, 2 mm', 1.33, A), ('Acrylic εr 3, 4 mm', 0.66, '#67e8f9'), ('Glass εr 7, 2 mm', 3.10, A2)]):
    y = 215 + i * 58
    lab(s, 285, y + 28, t, A2, 'end', 17, 'bold')
    rect(s, x0, y + 6, v * sc, 34, c, A2, 1.5)
    lab(s, x0 + v * sc + 10, y + 29, f'{v:.2f} pF', NAVY, 'start', 18, 'bold')
lab(s, 400, 410, 'Doubling the thickness halves the signal', A2, 'middle', 17, 'bold')
for i, (a, b) in enumerate([('Pad 8 to 20 mm', 'about fingertip size'), ('Body 100 to 200 pF', 'loosely tied to earth'), ('No air gap', 'air εr is near 1')]):
    s.box(30 + i * 250, 430, 240, 75, [a, b], '#ffffff', A2, size=17)
fig(slug, 'capacitive-touch-sensor-overlay-capacitance-infographic',
    'Touch pad overlay capacitance chart: 1.33 pF through 2 mm acrylic, less when thicker',
    'Diagram by Instrumentation Blog of the overlay formula: a 1 cm² finger through 2 mm acrylic adds 1.33 pF, half that at 4 mm and more through glass.',
    'Overlay Capacitance Formula', s.svg())

# ================= 8. Earthing aspects =================
slug = 'earthing-aspects-in-industrial-process-plants'
A, A2, L = '#b91c1c', '#7f1d1d', '#fef2f2'

s = S(570, 'Earthing aspects in a process plant: system earthing of transformer neutral, equipment earthing of motor frame and instrument clean earth')
s.head('Earthing Aspects: System, Equipment and Instrument', A2)
lab(s, 140, 78, 'System earthing', A2, 'middle', 18, 'bold')
lab(s, 400, 78, 'Equipment earthing', A2, 'middle', 18, 'bold')
lab(s, 670, 78, 'Instrument earthing', '#1d4ed8', 'middle', 18, 'bold')
circ(s, 140, 135, 32); circ(s, 140, 180, 32)
s.ln(140, 212, 140, 470, NAVY, 2.5)
lab(s, 155, 300, 'Neutral earthed', NAVY, 'start'); lab(s, 155, 325, 'TN, TT or IT', NAVY, 'start')
circ(s, 400, 160, 45, '#f3f4f6', NAVY, 2.5); lab(s, 400, 168, 'M', NAVY, 'middle', 24, 'bold')
rect(s, 345, 205, 110, 18, '#d1d5db', NAVY, 2)
s.pl([(455, 214), (480, 214), (480, 470)], GREEN, 3, False)
lab(s, 495, 300, 'Frame', NAVY, 'start'); lab(s, 495, 325, 'bonded', NAVY, 'start')
lab(s, 400, 260, 'Fault trips', NAVY); lab(s, 400, 285, 'protection', NAVY)
rect(s, 600, 105, 160, 85, '#eff6ff', '#1d4ed8', 2.5, 8)
lab(s, 680, 140, 'Control', '#1d4ed8', 'middle', 18, 'bold'); lab(s, 680, 165, 'cabinet', '#1d4ed8', 'middle', 18, 'bold')
rect(s, 610, 225, 140, 14, '#1d4ed8', '#1d4ed8', 1)
s.ln(680, 190, 680, 225, '#1d4ed8', 2.5)
lab(s, 728, 265, 'Clean earth bar', '#1d4ed8', 'end', 17, 'bold')
s.ln(740, 239, 740, 470, '#1d4ed8', 3)
lab(s, 600, 320, 'Quiet signal', NAVY, 'start'); lab(s, 600, 345, 'reference', NAVY, 'start')
s.ln(60, 470, 560, 470, GREEN, 4)
for x in (140, 300, 480): s.ln(x, 470, x, 515, GREY, 4)
lab(s, 220, 500, 'Main earth grid', GREEN, 'middle', 17, 'bold')
s.ln(560, 470, 740, 470, NAVY, 2.5, '7 5')
lab(s, 650, 455, 'One bonding point', NAVY, 'middle', 17, 'bold')
s.ln(740, 470, 740, 515, GREY, 4)
lab(s, 740, 540, 'Own pit', '#1d4ed8', 'middle', 17, 'bold')
dot(s, 560, 470, NAVY, 6)
fig(slug, 'earthing-aspects-system-equipment-instrument-diagram',
    'Earthing aspects diagram of transformer neutral, motor frame bonding and instrument clean earth',
    'Diagram by Instrumentation Blog of the three earthing practices in a process plant: neutral system earthing, frame bonding and a single point instrument clean earth.',
    'Earthing Aspects in Industrial Process Plants', s.svg())

s = S(620, 'Earth pit construction and testing flowchart with excavation, charcoal and salt backfill and resistance check')
s.head('Earth Pit Construction and Testing Flowchart', A2)
st = [['1. Excavate pit', '1.5 m × 1.5 m, 2 to 3 m deep'], ['2. Place electrode centrally', 'charcoal and salt layers around it'],
      ['3. Fit watering pipe', 'and inspection chamber'], ['4. Test earth resistance', 'earth tester, at least once a year']]
for i, b in enumerate(st):
    y = 60 + i * 80
    s.box(50, y, 400, 62, b, L, A2, size=17)
    if i: s.ar(250, y - 18, 250, y - 2)
s.ar(250, 362, 250, 388)
s.dia(250, 445, 340, 110, ['Below target?', '1 to 2 Ω industrial'], '#fff7e6', A2, 18)
s.ar(420, 445, 518, 445); no(s, 435, 435)
s.box(520, 410, 250, 70, ['Add electrodes or', 'treat soil, then retest'], '#fff7ed', '#c2410c', size=17)
s.pl([(645, 410), (645, 331), (452, 331)])
s.ar(250, 500, 250, 533); yes(s, 262, 522)
s.box(50, 535, 400, 70, ['Record in test register,', 'inspect joints twice a year'], '#ecfdf5', GREEN, size=17)
fig(slug, 'earthing-aspects-earth-pit-testing-flowchart',
    'Earth pit construction and testing flowchart with charcoal, salt, watering pipe and yearly test',
    'Diagram by Instrumentation Blog of building and testing an earth pit: excavate, backfill with charcoal and salt, then test yearly against the resistance target.',
    'Building an Earth Pit', s.svg())

s = S(500, 'Earthing aspects infographic of IS 3043 earth resistance targets for power stations, substations, industry and buildings')
s.head('Earth Resistance Values per IS 3043', A2)
x0, sc = 280, 90
for i, (t, v, txt) in enumerate([('Power stations', 0.5, 'below 0.5 Ω'), ('Major substations', 1, 'below 1 Ω'),
                                  ('Industrial plants', 2, '1 to 2 Ω'), ('General buildings', 5, 'up to 5 Ω')]):
    y = 70 + i * 62
    lab(s, 265, y + 30, t, A2, 'end', 18, 'bold')
    rect(s, x0, y + 8, v * sc, 36, A if i < 3 else '#fca5a5', A2, 1.5)
    if v * sc > 200: lab(s, x0 + v * sc - 12, y + 32, txt, '#7f1d1d', 'end', 18, 'bold')
    else: lab(s, x0 + v * sc + 12, y + 32, txt, NAVY, 'start', 18, 'bold')
s.ln(x0, 66, x0, 322, NAVY, 2)
for v in range(6): lab(s, x0 + v * sc, 345, f'{v} Ω', NAVY)
for i, (a, b) in enumerate([('Test yearly', 'with an earth tester'), ('Inspect joints', 'twice a year'), ('Resistance rises', 'as soil dries out')]):
    s.box(30 + i * 250, 380, 240, 90, [a, b], L, A2, size=17)
fig(slug, 'earthing-aspects-earth-resistance-values-infographic',
    'Earthing aspects chart of earth resistance targets from 0.5 to 5 ohm by installation',
    'Diagram by Instrumentation Blog of IS 3043 earth resistance targets, from below 0.5 Ω for power stations to 1 to 2 Ω for industry and 5 Ω for buildings.',
    'Earth Resistance Values You Should Know', s.svg())

# ================= 9. Instrument datasheet =================
slug = 'instrument-datasheet-isa-20-guide'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'

def sec(s, x, y, w, h, n, title, lines, fill):
    rect(s, x, y, w, h, fill, A2, 2, 6)
    num(s, x + 22, y + 24, n, A, 14)
    lab(s, x + 44, y + 30, title, A2, 'start', 18, 'bold')
    for i, ln_ in enumerate(lines): lab(s, x + 20, y + 58 + i * 24, ln_, NAVY, 'start')

s = S(600, 'Instrument datasheet layout diagram with header, process conditions, performance, construction, electrical, accessories and revision block')
s.head('Instrument Datasheet Layout: 7 Parts of an ISA 20 Form', A2)
rect(s, 40, 56, 720, 530, '#ffffff', A2, 3, 8)
sec(s, 55, 70, 690, 70, 1, 'Header and tag', ['Project, tag number, service, line number, P&ID reference'], L)
sec(s, 55, 150, 400, 130, 2, 'Process conditions', ['Fluid, state and composition', 'Min, normal and max flow', 'Operating and design P and T'], '#ffffff')
sec(s, 465, 150, 280, 130, 3, 'Performance', ['Range and accuracy', 'Response, turndown'], '#ffffff')
sec(s, 55, 290, 400, 105, 4, 'Construction', ['Materials, connection, rating', 'and mounting'], L)
sec(s, 465, 290, 280, 105, 5, 'Electrical and area', ['Signal, protocol', 'Zone, gas group, T class'], L)
sec(s, 55, 405, 690, 75, 6, 'Accessories and tests', ['Manifolds, brackets, certificates and inspection'], '#ffffff')
sec(s, 55, 490, 690, 85, 7, 'Revision block', [], L)
for i, h in enumerate(['Rev', 'Date', 'Description', 'Approved']):
    rect(s, 75 + i * 165, 532, 160, 34, '#ffffff', A2, 1.5)
    lab(s, 155 + i * 165, 555, h, A2, 'middle', 17)
lab(s, 445, 175, 'Process engineer', '#0f766e', 'end', 17, 'bold')
lab(s, 445, 315, 'Instrument engineer', '#0f766e', 'end', 17, 'bold')
fig(slug, 'instrument-datasheet-layout-seven-parts-diagram',
    'Instrument datasheet layout diagram with process data, mechanical data and revision block sections',
    'Diagram by Instrumentation Blog of an ISA 20 style instrument datasheet showing its seven parts, from header and tag to the revision block.',
    '7 Essential Parts of Every Datasheet', s.svg())

s = S(600, 'Instrument datasheet workflow flowchart from process engineer to instrument engineer, review, vendor and as built')
s.head('Who Fills the Instrument Datasheet: Flowchart', A2)
st = [['1. Process engineer', 'fluid data and all operating cases'], ['2. Instrument engineer', 'type, range, materials, area data'],
      ['3. Review', 'process, piping and safety teams']]
for i, b in enumerate(st):
    y = 60 + i * 85
    s.box(60, y, 380, 64, b, L, A2, size=17)
    if i: s.ar(250, y - 21, 250, y - 2)
s.ar(250, 294, 250, 318)
s.dia(250, 370, 300, 100, ['Comments?'], '#fff7e6', A2, 18)
s.ar(400, 370, 488, 370); yes(s, 415, 360)
s.box(490, 330, 280, 90, ['New revision, changed', 'fields clouded, old', 'revision withdrawn'], '#fef2f2', RED, size=17)
s.pl([(630, 330), (630, 177), (442, 177)])
s.ar(250, 420, 250, 443); no(s, 262, 437)
s.box(60, 445, 380, 64, ['4. Vendor', 'confirms model code and vendor data'], L, A2, size=17)
s.ar(250, 509, 250, 528)
s.box(60, 530, 380, 56, ['5. As built sheet updated'], '#ecfdf5', GREEN, size=17)
fig(slug, 'instrument-datasheet-who-fills-workflow-flowchart',
    'Instrument datasheet workflow flowchart: process engineer, instrument engineer, review, vendor, as built',
    'Diagram by Instrumentation Blog of the instrument datasheet workflow, where review comments raise a new revision before the vendor confirms the model code.',
    'Who Fills the Instrument Datasheet', s.svg())

s = S(520, 'Instrument datasheet design margin check with 8 barg operating and 10 barg design giving 25 percent margin')
s.head('Instrument Datasheet Design Margin Check', A2)
s.box(30, 58, 740, 90, ['Pressure margin % = (Design minus Operating) ÷ Operating × 100', 'Temperature margin = Design minus Operating temperature'], L, A2, size=18)
def mbar(y, vmax, op, de, unit, ttl, mtxt):
    sc = 600 / vmax
    lab(s, 30, y, ttl, A2, 'start', 18, 'bold')
    rect(s, 100, y + 20, 600, 30, '#f3f4f6', '#d1d5db', 1.5)
    rect(s, 100, y + 20, op * sc, 30, A, A2, 1.5)
    xd = 100 + de * sc; xo = 100 + op * sc
    s.ln(xd, y + 10, xd, y + 60, RED, 3)
    lab(s, xd + 8, y + 6, f'Design {de} {unit}', RED, 'start', 17, 'bold')
    lab(s, xo - 8, y + 42, f'Operating {op} {unit}', '#ffffff', 'end', 17, 'bold')
    s.ln(xo, y + 70, xd, y + 70, NAVY, 2); s.ln(xo, y + 63, xo, y + 77, NAVY, 2); s.ln(xd, y + 63, xd, y + 77, NAVY, 2)
    lab(s, (xo + xd) / 2, y + 96, mtxt, NAVY, 'middle', 17, 'bold')
mbar(180, 12, 8, 10, 'barg', 'Pressure', 'Margin 2 ÷ 8 × 100 = 25.00%')
mbar(320, 180, 120, 150, '°C', 'Temperature', 'Margin 30.0 °C')
s.box(30, 450, 740, 55, ['25.00% is above a 10% project rule: OK'], '#ecfdf5', GREEN, size=18)
fig(slug, 'instrument-datasheet-design-margin-check-infographic',
    'Instrument datasheet design margin example: 8 barg operating, 10 barg design gives 25 percent',
    'Diagram by Instrumentation Blog of the design margin check: 8 barg operating against 10 barg design is 25.00%, and 120 °C against 150 °C is 30 °C.',
    'Design Margin Check Formula', s.svg())

# ================= 10. DCS components =================
slug = 'dcs-components-es-os-as'
A, A2, L = '#0369a1', '#0c4a6e', '#f0f9ff'

s = S(580, 'DCS components architecture diagram with engineering station, operating station, redundant automation stations and field devices')
s.head('DCS Components Architecture: ES, OS and AS', A2)
s.box(40, 70, 210, 100, ['Engineering', 'Station (ES)', 'configure and tune'], L, A2, size=17)
s.box(290, 70, 210, 100, ['Operating', 'Station (OS)', 'HMI and alarms'], L, A2, size=17)
s.box(560, 70, 210, 80, ['SCADA, MES', 'and ERP'], '#ffffff', GREY, size=17)
s.ln(30, 230, 770, 230, A2, 4)
lab(s, 560, 218, 'Plant control network', A2, 'middle', 17, 'bold')
for x, y1 in ((145, 170), (395, 170), (665, 150)): s.ln(x, y1, x, 230, A2, 2.5)
s.box(120, 280, 220, 90, ['Automation', 'Station, primary'], '#dbeafe', A2, size=17)
s.box(460, 280, 220, 90, ['Automation', 'Station, standby'], '#ffffff', A2, size=17)
for x in (230, 570): s.ln(x, 230, x, 280, A2, 2.5)
s.ln(340, 325, 460, 325, RED, 2.5, '6 4')
lab(s, 400, 315, 'Redundant', RED, 'middle', 17, 'bold')
lab(s, 400, 350, 'pair', RED, 'middle', 17, 'bold')
for x in (230, 570): s.ln(x, 370, x, 420, NAVY, 2.5)
s.ln(100, 420, 700, 420, NAVY, 3)
lab(s, 400, 410, 'I/O, HART, Profibus, FF', NAVY, 'middle', 17, 'bold')
for x, t in ((165, 'Transmitters'), (400, 'Control valves'), (635, 'Actuators')):
    s.ln(x, 420, x, 460, NAVY, 2.5)
    s.box(x - 95, 460, 190, 56, [t], '#fff7ed', '#c2410c', size=17)
lab(s, 400, 555, 'ES configures, OS supervises, AS executes in real time', A2, 'middle', 17, 'bold')
fig(slug, 'dcs-components-es-os-as-architecture-diagram',
    'DCS components architecture diagram with ES, OS, redundant AS controllers and field devices',
    'Diagram by Instrumentation Blog of DCS components: engineering and operating stations on the control network above redundant automation stations and field I/O.',
    'What Are DCS Components?', s.svg())

s = S(530, 'Boiler temperature control loop flowchart showing how DCS components AS, OS and ES work together')
s.head('How DCS Components Work Together: Boiler Loop', A2)
st = [['1. Temperature transmitter', 'sends signal to the AS'], ['2. AS calculates', 'the PID output'],
      ['3. Control valve', 'adjusts fuel flow'], ['4. Boiler temperature', 'changes']]
for i, b in enumerate(st):
    y = 70 + i * 100
    s.box(60, y, 340, 66, b, L if i != 1 else '#dbeafe', A2, size=17)
    if i: s.ar(230, y - 34, 230, y - 2)
s.pl([(60, 403), (35, 403), (35, 103), (58, 103)])
lab(s, 48, 260, 'Loop', A2, 'start', 17, 'bold')
s.box(490, 150, 280, 76, ['OS displays', 'temperature trend'], '#ffffff', A2, size=17)
s.ar(400, 195, 488, 195)
s.box(490, 270, 280, 76, ['Engineer tunes PID', 'from the ES'], '#ffffff', A2, size=17)
s.pl([(490, 308), (440, 308), (440, 225), (402, 225)])
s.box(60, 455, 710, 55, ['Result: stable process, safe operation, accurate control, less downtime'], '#ecfdf5', GREEN, size=17)
fig(slug, 'dcs-components-boiler-temperature-loop-flowchart',
    'DCS components working together in a boiler temperature loop: transmitter, AS PID, valve, OS, ES',
    'Diagram by Instrumentation Blog of a boiler temperature loop in which the AS runs PID, the OS shows the trend and the engineer tunes PID from the ES.',
    'How All DCS Components Work Together', s.svg())

s = S(530, 'DCS components comparison chart of engineering station, operating station and automation station')
s.head('DCS Components Comparison: ES vs OS vs AS', A2)
table(s, 28, 60, [(195, 'Feature'), (185, 'ES'), (185, 'OS'), (180, 'AS')],
      [['Primary user', 'Control engineers', 'Operators', 'Controllers'],
       ['Main purpose', 'Configuration', 'Monitoring', 'Real time control'],
       ['Logic', 'Creates logic', 'No', 'Executes logic'],
       ['Field devices', 'Indirect', 'Indirect', 'Direct via I/O'],
       ['Alarms', 'Sets limits', 'Acknowledges', 'Generates'],
       ['Loop tuning', 'Tunes PID', 'No', 'Uses tuned values'],
       ['Redundancy', 'Not critical', 'Optional', 'Highly critical'],
       ['Location', 'Engineering room', 'Control room', 'Field cabinet']], A, A2, L, 50)
fig(slug, 'dcs-components-es-os-as-comparison-infographic',
    'DCS components comparison chart of engineering, operating and automation station roles',
    'Diagram by Instrumentation Blog comparing the three DCS components by user, purpose, logic, field devices, alarms, tuning, redundancy and location.',
    'Comparison of Major DCS Components', s.svg())

main()
