import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'
BLUE = '#2563eb'

def dot(s, x, y, c='#1a2b4a', r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke='#1a2b4a', sw=2.5, rx=0, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def circ(s, x, y, r, fill='#ffffff', stroke='#1a2b4a', sw=2.5, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def ground(s, x, y, c='#1a2b4a'):
    s.ln(x - 18, y, x + 18, y, c, 3); s.ln(x - 11, y + 8, x + 11, y + 8, c, 3); s.ln(x - 4, y + 16, x + 4, y + 16, c, 3)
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
def lines(s, x, y, arr, c, size=17, step=25, weight='normal', anchor='middle'):
    for i, ln in enumerate(arr): s.t(x, y + i * step, ln, size, c, weight, anchor)

# ================= 1. NDIR gas analyzer =================
slug = 'ndir-gas-analyzer-working-principle-co-co2-ch4'
A, A2, L = '#c2410c', '#7c2d12', '#ffedd5'

s = S(500, 'NDIR gas analyzer diagram: pulsed IR source, sample cell, CO bandpass filter and reference filter, detectors and signal processor')
s.head('NDIR Gas Analyzer Components and Signal Path', A2)
circ(s, 100, 200, 30, L, A2, 3)
for a in range(0, 360, 45):
    r = math.radians(a); s.ln(100 + 12 * math.cos(r), 200 + 12 * math.sin(r), 100 + 22 * math.cos(r), 200 + 22 * math.sin(r), A, 2.5)
s.t(100, 258, 'IR source', 17, A2, 'bold'); s.t(100, 281, 'pulsed 2 to 10 Hz', 17, GREY)
rect(s, 160, 165, 260, 70, '#f8fafc', A2, 3, 6)
rect(s, 156, 172, 8, 56, '#bfdbfe', BLUE, 2); rect(s, 416, 172, 8, 56, '#bfdbfe', BLUE, 2)
s.t(305, 150, 'Sample cell, 20 to 200 mm', 17, A2, 'bold')
s.ar(178, 112, 178, 163, A2); s.t(178, 102, 'Gas in', 17, A2, 'bold')
s.ar(350, 237, 350, 290, A2); s.t(350, 312, 'Gas out', 17, A2, 'bold')
s.ln(130, 200, 450, 200, RED, 3, '10 6')
s.pl([(450, 200), (468, 160)], RED, 3, False, '10 6'); s.pl([(450, 200), (468, 250)], RED, 3, False, '10 6')
rect(s, 468, 135, 18, 50, '#fde68a', A, 2); rect(s, 468, 225, 18, 50, '#e5e7eb', GREY, 2)
rect(s, 505, 140, 50, 40, A2, A2, 2, 4); rect(s, 505, 230, 50, 40, GREY, GREY, 2, 4)
s.ln(486, 160, 505, 160, RED, 2.5); s.ln(486, 250, 505, 250, RED, 2.5)
s.t(512, 120, 'CO filter 4.67 µm + detector', 17, A, 'bold')
s.t(540, 300, 'Reference filter + detector', 17, GREY, 'bold')
s.box(600, 160, 170, 80, ['Signal', 'processor'], L, A2, size=18)
s.pl([(555, 160), (578, 160), (578, 185), (598, 185)], A2, 2.5)
s.pl([(555, 250), (578, 250), (578, 215), (598, 215)], A2, 2.5)
s.ar(685, 240, 685, 296, A2)
s.t(685, 322, '4 to 20 mA output', 17, A2, 'bold'); s.t(685, 345, 'HART or RS 485', 17, GREY)
s.t(400, 405, 'Beer Lambert law: I = I0 × e^(minus kCL)', 18, A2, 'bold')
s.t(400, 435, 'More target gas in the cell means less IR reaches the detector', 17, A2)
s.t(400, 465, 'Measurement to reference ratio cancels lamp aging and window fouling', 17, GREY)
fig(slug, 'ndir-gas-analyzer-components-signal-path-diagram',
    'NDIR gas analyzer diagram showing IR source, sample cell, bandpass filter, detectors and signal processor',
    'Diagram by Instrumentation Blog of the NDIR signal path: a pulsed IR source, a gas sample cell, a 4.67 micron CO filter with a reference channel, and the signal processor output.',
    'NDIR Analyzer Design: Components and Signal Path', s.svg())

s = S(600, 'NDIR analyzer two point calibration flowchart: zero gas, span gas at 80 to 90 percent, mid range linearity check')
s.head('NDIR Analyzer Calibration Procedure', A2)
steps = [['1. Connect zero gas', 'N2 99.999%, under 1 ppm target gas'],
         ['2. Wait and adjust zero', 'stabilise 3 to 10 min, set zero trim'],
         ['3. Connect span gas', 'certified, 80 to 90% of full scale'],
         ['4. Wait and adjust span', 'stabilise, then set span trim'],
         ['5. Mid range check', 'gas near 50% of full scale']]
for i, st in enumerate(steps):
    y = 60 + i * 76
    s.box(40, y, 380, 54, st, L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.ar(230, y + 54, 230, y + 74, A2)
s.dia(230, 468, 250, 90, ['Deviation over', 'accuracy spec?'], '#fff7e6', A2, 17)
s.ar(355, 468, 468, 468, A2); s.t(410, 458, 'Yes', 17, RED, 'bold')
s.box(470, 432, 300, 72, ['Damaged cell, dirty filter', 'or linearisation error: fix'], '#fee2e2', RED, size=17)
s.ar(230, 513, 230, 538, A2); s.t(248, 532, 'No', 17, GREEN, 'bold', 'start')
s.box(110, 540, 240, 48, ['Return to service'], '#dcfce7', GREEN, size=18)
rect(s, 460, 60, 310, 330, '#ffffff', A, 2.5, 10)
s.t(615, 92, 'Span gas examples', 19, A, 'bold')
lines(s, 615, 125, ['CO range 0 to 1000 ppm:', 'span 800 to 900 ppm CO in N2', '', 'CO2 range 0 to 20%:', 'span 16 to 18% CO2 in N2'], A2)
s.ln(480, 262, 750, 262, A, 1.5)
s.t(615, 290, 'Calibration interval', 18, A, 'bold')
lines(s, 615, 320, ['Process: every 3 to 6 months', 'CEMS: zero check every 24 h'], A2)
fig(slug, 'ndir-gas-analyzer-calibration-procedure-flowchart',
    'NDIR analyzer calibration flowchart with zero gas, span gas and a mid range linearity check',
    'Diagram by Instrumentation Blog of the two point NDIR calibration: nitrogen zero gas, a certified span gas at 80 to 90 percent of range and a 50 percent linearity check.',
    'NDIR Analyzer Calibration Procedure', s.svg())

s = S(520, 'Infrared absorption bands for NDIR: CH4 at 3.31 microns, CO2 at 4.26 microns and CO at 4.67 microns with applications')
s.head('NDIR Absorption Bands for CO, CO2 and CH4', A2)
s.t(400, 72, 'N2, O2 and H2 do not absorb IR, so NDIR cannot see them', 17, GREY)
def wx(w): return 80 + (w - 3.0) * 320
base = 300
s.ln(80, base, 720, base, A2, 2.5)
for w in (3.0, 3.5, 4.0, 4.5, 5.0):
    s.ln(wx(w), base, wx(w), base + 8, A2, 2); s.t(wx(w), base + 30, f'{w:.1f}', 17, GREY)
s.t(400, base + 56, 'Wavelength, microns (µm)', 17, A2, 'bold')
bands = [(3.31, 'CH4', '#0f766e', 150), (4.26, 'CO2', BLUE, 170), (4.67, 'CO', A, 125)]
for w0, g, c, hgt in bands:
    pts = [(wx(w), base - hgt * math.exp(-((w - w0) / 0.035) ** 2)) for w in [w0 - 0.12 + i * 0.006 for i in range(41)]]
    s.pl(pts, c, 3.5, False, None, c + '33')
    s.t(wx(w0), base - hgt - 32, g, 20, c, 'bold'); s.t(wx(w0), base - hgt - 10, f'{w0} µm', 17, c, 'bold')
cards = [('CH4 at 3.31 µm', ['Natural gas leaks', 'landfill and biogas'], '#0f766e', '#ccfbf1'),
         ('CO2 at 4.26 µm', ['Combustion control', 'indoor air quality'], BLUE, '#dbeafe'),
         ('CO at 4.67 µm', ['Incomplete combustion', 'CEMS, tunnels'], A, L)]
for i, (t, ls, c, f) in enumerate(cards):
    x = 25 + i * 255
    rect(s, x, 380, 240, 120, f, c, 2.5, 10)
    s.t(x + 120, 410, t, 18, c, 'bold'); lines(s, x + 120, 442, ls, '#1a2b4a')
fig(slug, 'ndir-gas-analyzer-ir-absorption-bands-infographic',
    'NDIR infrared absorption bands of CH4 at 3.31, CO2 at 4.26 and CO at 4.67 microns',
    'Diagram by Instrumentation Blog of the infrared absorption bands used by NDIR analyzers for methane, carbon dioxide and carbon monoxide, with the main industrial use of each gas.',
    'Infrared Absorption Bands for CO, CO2 and CH4', s.svg())

# ================= 2. Averaging pitot tube =================
slug = 'averaging-pitot-tube-working-principle'
A, A2, L = '#0e7490', '#164e63', '#cffafe'

s = S(540, 'Averaging pitot tube in a pipe: upstream impact ports at 13, 37, 63 and 87 percent of radius, downstream static port, DP transmitter')
s.head('Averaging Pitot Tube Working Principle', A2)
s.ln(40, 150, 560, 150, A2, 4); s.ln(40, 410, 560, 410, A2, 4)
s.ln(40, 280, 560, 280, '#9ca3af', 1.5, '8 6')
prof = [(70 + 80 * (1 - (abs(y - 280) / 130) ** 6) ** 0.5, y) for y in range(152, 410, 6)] + [(70, 408)]
s.pl([(70, 152)] + prof, A, 2.5, False)
for y in (190, 235, 280, 325, 370):
    xe = 70 + 80 * (1 - (abs(y - 280) / 130) ** 6) ** 0.5
    s.ar(72, y, xe - 2, y, A, 2)
s.t(115, 435, 'Flow', 18, A, 'bold')
rect(s, 320, 118, 30, 292, L, A2, 2.5, 4)
for off in (17, 48, 82, 113):
    for sg in (-1, 1):
        dot(s, 320, 280 + sg * off, RED, 6)
for off, p in ((17, '13%'), (48, '37%'), (82, '63%'), (113, '87%')):
    s.t(300, 280 - off + 6, p, 17, RED, 'bold', 'end')
dot(s, 350, 280, BLUE, 6)
s.t(362, 275, 'LP static port', 17, BLUE, 'bold', 'start')
s.t(362, 300, 'faces downstream', 17, BLUE, 'normal', 'start')
s.pl([(328, 118), (328, 80), (600, 80)], RED, 3, False)
s.pl([(342, 118), (342, 104), (600, 104)], BLUE, 3, False)
s.t(470, 72, 'HP: averaged total pressure', 17, RED, 'bold')
s.t(470, 128, 'LP: static pressure', 17, BLUE, 'bold')
s.box(600, 60, 180, 70, ['DP transmitter', 'V = Kv × √(2DP/ρ)'], L, A2, size=17)
s.t(260, 200, 'HP impact', 17, RED, 'bold', 'end'); s.t(260, 222, 'ports', 17, RED, 'bold', 'end')
s.t(400, 465, 'Upstream HP ports sense total pressure, averaged inside the HP chamber', 17, A2)
s.t(400, 492, 'DP = averaged total pressure minus static pressure', 17, A2, 'bold')
s.t(400, 519, 'A 4 port tube places ports at 13, 37, 63 and 87% of the radius', 17, GREY)
fig(slug, 'averaging-pitot-tube-ports-dp-transmitter-diagram',
    'Averaging pitot tube diagram with upstream impact ports, downstream static port and DP transmitter',
    'Diagram by Instrumentation Blog of an averaging pitot tube across a pipe, with HP impact ports at 13, 37, 63 and 87 percent of radius averaging total pressure against the LP static port.',
    'Averaging Pitot Tube Working Principle: Bernoulli and Multiport Averaging', s.svg())

s = S(560, 'Averaging pitot tube calculation flowchart for natural gas in a 200 mm pipe giving 22.70 m/s, 2566 cubic metres per hour')
s.head('Averaging Pitot Tube Flow Calculation Steps', A2)
steps = [['Given: D = 0.200 m, ρ = 0.82 kg/m³', 'DP = 500 Pa, Kv = 0.65'],
         ['Step 1: pipe area', 'A = π/4 × D² = 0.03142 m²'],
         ['Step 2: average velocity', 'V = 0.65 × √(2 × 500 / 0.82) = 22.70 m/s'],
         ['Step 3: volume flow', 'Q = 22.70 × 0.03142 = 0.713 m³/s'],
         ['Step 4: mass flow', 'qm = 0.713 × 0.82 = 0.585 kg/s']]
for i, st in enumerate(steps):
    y = 60 + i * 98
    s.box(30, y, 440, 70, st, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 4: s.ar(250, y + 70, 250, y + 96, A2)
rect(s, 510, 160, 260, 150, '#ffffff', A, 3, 10)
s.t(640, 200, 'Volume flow', 18, A2, 'bold'); s.t(640, 250, '2566 m³/h', 32, A, 'bold'); s.t(640, 285, 'from 0.713 m³/s', 17, GREY)
rect(s, 510, 340, 260, 150, '#ffffff', A, 3, 10)
s.t(640, 380, 'Mass flow', 18, A2, 'bold'); s.t(640, 430, '2105 kg/h', 32, A, 'bold'); s.t(640, 465, 'from 0.585 kg/s', 17, GREY)
s.ar(472, 389, 508, 300, A2); s.ar(472, 487, 508, 440, A2)
fig(slug, 'averaging-pitot-tube-flow-calculation-flowchart',
    'Averaging pitot tube flow calculation flowchart from DP to velocity, volume flow and mass flow',
    'Diagram by Instrumentation Blog of the worked averaging pitot tube example: 500 Pa DP, Kv 0.65 and 0.82 kg per cubic metre give 22.70 m/s, 2566 cubic metres per hour.',
    'Worked Calculation Example', s.svg())

s = S(520, 'Averaging pitot tube upstream straight run chart in pipe diameters for elbows, valves and reducers')
s.head('Averaging Pitot Tube Straight Run Requirements', A2)
def dx(d): return 300 + d * 15
rows = [('Single elbow', 10, 15), ('Two elbows out of plane', 20, 25), ('Open gate or ball valve', 10, 10),
        ('Throttled control valve', 25, 30), ('Concentric reducer', 5, 5), ('Downstream run', 3, 5)]
for d in range(0, 31, 5):
    s.ln(dx(d), 70, dx(d), 430, '#e5e7eb', 1.5); s.t(dx(d), 455, str(d), 17, GREY)
for i, (n, a, b) in enumerate(rows):
    y = 80 + i * 58
    c = GREY if n == 'Downstream run' else A
    rect(s, dx(0), y, a * 15, 34, c, c, 1, 3)
    if b > a: rect(s, dx(a), y, (b - a) * 15, 34, '#a5f3fc' if c == A else '#d1d5db', c, 1.5, 3)
    s.t(290, y + 23, n, 17, A2, 'bold', 'end')
    lab = f'{a} D' if a == b else f'{a} to {b} D'
    if dx(b) > 640: s.t(dx(a) - 10, y + 23, lab, 17, '#ffffff', 'bold', 'end')
    else: s.t(dx(b) + 8, y + 23, lab, 17, A2, 'bold', 'start')
s.ln(dx(0), 430, dx(30), 430, A2, 2.5)
s.t(525, 482, 'Straight pipe run, pipe diameters (D)', 17, A2, 'bold')
s.t(400, 510, 'Dark bar: minimum run; light bar: upper value of the range', 17, GREY)
fig(slug, 'averaging-pitot-tube-straight-run-chart',
    'Upstream straight run chart in pipe diameters for elbows, valves and reducers before the tube',
    'Diagram by Instrumentation Blog of averaging pitot tube straight run needs, from 5 D after a reducer to 25 to 30 D after a throttled control valve, plus 3 to 5 D downstream.',
    'Installation Requirements and Straight Run', s.svg())

# ================= 3. DCS control strategies =================
slug = 'dcs-control-strategies'
A, A2, L = '#4338ca', '#312e81', '#e0e7ff'

s = S(500, 'DCS cascade control block diagram: primary reactor temperature controller sets the setpoint of the secondary jacket flow controller')
s.head('DCS Cascade Control Loop: Reactor Temperature', A2)
s.t(40, 161, 'SP', 18, A2, 'bold'); s.ar(58, 155, 92, 155, A2)
circ(s, 110, 155, 16, '#ffffff', A2, 2.5); s.t(110, 161, 'Σ', 17, A2, 'bold')
s.ar(126, 155, 148, 155, A2)
s.box(150, 120, 140, 70, ['Primary TC', 'outer loop'], L, A2, size=17)
s.ar(290, 155, 312, 155, A2); s.t(301, 180, 'SP', 17, A, 'bold')
circ(s, 330, 155, 16, '#ffffff', A2, 2.5); s.t(330, 161, 'Σ', 17, A2, 'bold')
s.ar(346, 155, 368, 155, A2)
s.box(370, 120, 140, 70, ['Secondary FC', 'inner loop'], L, A2, size=17)
s.ar(510, 155, 558, 155, A2)
s.box(560, 120, 140, 70, ['Control', 'valve'], '#ffffff', A2, size=17)
s.ar(630, 190, 630, 288, A2)
s.box(560, 290, 140, 70, ['Jacket flow', 'fast, seconds'], '#fef3c7', '#b45309', size=17)
s.ar(560, 340, 292, 340, A2)
s.box(150, 290, 140, 70, ['Reactor temp', 'slow, minutes'], '#fef3c7', '#b45309', size=17)
s.pl([(560, 305), (330, 305), (330, 173)], GREEN, 3, True)
s.t(445, 295, 'FT: jacket flow', 17, GREEN, 'bold')
s.pl([(220, 360), (220, 395), (110, 395), (110, 173)], RED, 3, True)
s.t(100, 300, 'TT', 17, RED, 'bold', 'end')
s.ar(765, 262, 704, 312, '#b45309')
s.t(740, 225, 'Pressure', 17, '#b45309', 'bold'); s.t(740, 247, 'disturbance', 17, '#b45309', 'bold')
s.t(400, 440, 'Inner loop corrects jacket disturbances before reactor temperature moves', 17, A2)
s.t(400, 468, 'Secondary must be 3 to 10 times faster; tune the inner loop first', 17, A2, 'bold')
fig(slug, 'dcs-control-strategies-cascade-loop-diagram',
    'Cascade control block diagram with reactor temperature primary and jacket flow secondary loops',
    'Diagram by Instrumentation Blog of a DCS cascade loop where the reactor temperature controller sets the jacket flow controller setpoint, so supply disturbances are corrected in seconds.',
    'The 4 DCS Control Strategies Explained', s.svg())

s = S(600, 'DCS control strategy selector flowchart choosing ratio, feedforward plus PID, cascade or single PID')
s.head('Which DCS Control Strategy Fits Your Loop?', A2)
s.box(150, 52, 200, 46, ['Loop problem'], L, A2, size=18)
s.ar(250, 98, 250, 120, A2)
ds = [(170, ['Two flows must', 'stay in ratio?'], ['Ratio control', 'SP = wild flow × R']),
      (300, ['Disturbance', 'measurable early?'], ['Feedforward + PID', 'never standalone']),
      (430, ['Faster secondary', 'variable, 3 to 10x?'], ['Cascade control', 'tune inner loop first'])]
for cy, q, ans in ds:
    s.dia(250, cy, 270, 98, q, '#fff7e6', A2, 17)
    s.ar(385, cy, 478, cy, A2); s.t(430, cy - 10, 'Yes', 17, GREEN, 'bold')
    s.box(480, cy - 34, 290, 68, ans, '#dcfce7', GREEN, size=17)
    s.ar(250, cy + 49, 250, cy + 80, A2); s.t(262, cy + 72, 'No', 17, RED, 'bold', 'start')
s.box(130, 510, 240, 64, ['Single PID loop', 'acts on SP minus PV'], L, A2, size=17)
fig(slug, 'dcs-control-strategies-selector-flowchart',
    'DCS control strategies selector flowchart choosing ratio, feedforward, cascade or single PID control',
    'Diagram by Instrumentation Blog of a decision flow for picking a DCS control strategy: ratio for two linked flows, feedforward for measured disturbances, cascade for a faster inner variable.',
    'DCS Control Strategy Selector', s.svg())

s = S(505, 'Comparison chart of PID, cascade, ratio and feedforward DCS control strategies with when each acts and its limitation')
s.head('What Is a DCS Control System Strategy? 4 Compared', A2)
table(s, 20, 62, [(130, 'Strategy'), (190, 'Acts when'), (220, 'Best for'), (220, 'Limitation')],
      [('PID', 'After PV deviates', 'Most single loops', 'Cannot anticipate'),
       ('Cascade', 'Inner PV deviates', 'Fast inner variable', 'Inner 3 to 10x faster'),
       ('Ratio', 'Every scan', 'Combustion, blending', 'Flow ratio only'),
       ('Feedforward', 'Before PV is hit', 'Measurable disturbance', 'Needs model plus PID')], A, A2, L, rh=56)
rect(s, 20, 365, 760, 125, '#ffffff', A, 2, 10)
s.t(400, 397, 'PID: Output = Kp × E + Ki × ∫E dt + Kd × dE/dt', 17, A2, 'bold')
s.t(400, 432, 'Ratio: controlled flow SP = wild flow × R', 17, A2, 'bold')
s.t(400, 467, 'Feedforward: valve = PID output + feedforward correction', 17, A2, 'bold')
fig(slug, 'dcs-control-strategies-comparison-infographic',
    'What is a DCS control system strategy chart comparing PID, cascade, ratio and feedforward',
    'Diagram by Instrumentation Blog comparing the four DCS control strategies by when each acts, best use and main limitation, with the PID, ratio and feedforward equations.',
    'Comparing All 4 Control Strategies', s.svg())

# ================= 4. Active filter Sallen and Key =================
slug = 'active-filter-sallen-and-key'
A, A2, L = '#be185d', '#831843', '#fce7f3'

def resistor(s, x1, x2, y, c):
    s.ln(x1, y, x1 + 10, y, c, 2.5); rect(s, x1 + 10, y - 11, x2 - x1 - 20, 22, '#ffffff', c, 2.5); s.ln(x2 - 10, y, x2, y, c, 2.5)
s = S(470, 'Sallen and Key unity gain low pass active filter circuit with R1 R2 1.1 kilohm, C1 20 nF to output and C2 10 nF to ground')
s.head('Sallen and Key Active Filter Circuit (Low Pass)', A2)
circ(s, 50, 200, 6, '#ffffff', A2); s.t(50, 235, 'Vin', 18, A2, 'bold')
s.ln(56, 200, 100, 200, A2, 2.5); resistor(s, 100, 190, 200, A2); s.ln(190, 200, 260, 200, A2, 2.5)
s.t(145, 180, 'R1 1.1 kΩ', 17, A2, 'bold')
dot(s, 230, 200, A2, 5)
resistor(s, 260, 350, 200, A2); s.ln(350, 200, 440, 200, A2, 2.5); s.t(305, 180, 'R2 1.1 kΩ', 17, A2, 'bold')
dot(s, 380, 200, A2, 5)
s.pl([(230, 200), (230, 110), (420, 110)], A2, 2.5, False)
s.ln(420, 94, 420, 126, A, 3.5); s.ln(432, 94, 432, 126, A, 3.5)
s.pl([(432, 110), (640, 110), (640, 230)], A2, 2.5, False)
s.t(426, 84, 'C1 20 nF', 17, A, 'bold')
s.ln(380, 200, 380, 300, A2, 2.5); s.ln(364, 300, 396, 300, A, 3.5); s.ln(364, 312, 396, 312, A, 3.5)
s.ln(380, 312, 380, 345, A2, 2.5); ground(s, 380, 345, A2)
s.t(356, 312, 'C2 10 nF', 17, A, 'bold', 'end')
s.raw(f'<polygon points="440,170 440,290 560,230" fill="{L}" stroke="{A2}" stroke-width="2.5"/>')
s.t(452, 207, '+', 20, A2, 'bold'); s.ln(446, 260, 458, 260, A2, 2.5)
s.ln(420, 260, 440, 260, A2, 2.5)
s.pl([(420, 260), (420, 340), (600, 340), (600, 230)], A2, 2.5, False)
s.ln(560, 230, 715, 230, A2, 2.5); dot(s, 600, 230, A2, 5); dot(s, 640, 230, A2, 5)
circ(s, 721, 230, 6, '#ffffff', A2); s.t(721, 265, 'Vout', 18, A2, 'bold')
s.t(500, 160, 'Unity gain buffer', 17, A2, 'bold')
s.t(510, 365, 'Output tied to minus input', 17, GREY)
s.t(400, 410, 'fc = 1 / (2π √(R1 R2 C1 C2)) ≈ 10.2 kHz', 18, A2, 'bold')
s.t(400, 442, 'Q = √(C1 / C2) / 2 = √2 / 2 = 0.707, Butterworth', 18, A, 'bold')
fig(slug, 'active-filter-sallen-and-key-circuit-diagram',
    'Sallen and Key active filter circuit with op amp buffer, two resistors and two capacitors',
    'Diagram by Instrumentation Blog of a unity gain Sallen and Key low pass stage with R1 and R2 of 1.1 kilohm, C1 of 20 nF and C2 of 10 nF giving 10.2 kHz.',
    'Sallen and Key Formulas', s.svg())

s = S(580, 'Active filter design flowchart in five steps with the Butterworth example values 10.2 kHz, 20 nF, 10 nF and 1.1 kilohm')
s.head('Active Filter Design in 5 Steps', A2)
st = [(['Pick the response', 'flat passband: Butterworth'], 'Butterworth, Q = 0.707'),
      (['Set the cutoff', 'from signal and noise bands'], 'fc ≈ 10.2 kHz'),
      (['Choose the C ratio', 'C1 = 2 × C2 sets Q'], 'C1 = 20 nF, C2 = 10 nF'),
      (['Calculate R', 'solve fc for R1 = R2'], 'R1 = R2 = 1.1 kΩ'),
      (['Choose the op amp', 'GBW 10 to 100 × fc'], 'about 0.1 to 1 MHz GBW')]
for i, (b, ex) in enumerate(st):
    y = 60 + i * 104
    s.box(70, y, 320, 70, b, L if i % 2 == 0 else '#ffffff', A2, size=17)
    num(s, 45, y + 35, i + 1, A)
    s.ln(392, y + 35, 440, y + 35, A, 2, '6 5')
    rect(s, 440, y + 10, 330, 50, '#ffffff', A, 2, 8); s.t(605, y + 42, ex, 18, A, 'bold')
    if i < 4: s.ar(230, y + 70, 230, y + 102, A2)
fig(slug, 'active-filter-design-steps-flowchart',
    'Five step active filter design flowchart with Butterworth example values for each step',
    'Diagram by Instrumentation Blog of the five active filter design steps, from choosing a Butterworth response to picking an op amp, with the 10.2 kHz Sallen and Key example values.',
    '5 Proven Active Filter Design Steps', s.svg())

s = S(500, 'Active filter frequency response: second order Butterworth falls 40 dB per decade after 10.2 kHz, first order RC falls 20 dB per decade')
s.head('Active Filter Frequency Response: 40 dB per Decade', A2)
fx0, fx1 = 110, 740
def fxp(f): return fx0 + math.log10(f / 1000) / 3 * (fx1 - fx0)
def dyp(db): return 90 + db * 4
for db in (0, 20, 40, 60, 80):
    s.ln(fx0, dyp(db), fx1, dyp(db), '#e5e7eb', 1.5); s.t(fx0 - 10, dyp(db) + 6, str(db), 17, GREY, 'normal', 'end')
for f, lab in ((1e3, '1 kHz'), (1e4, '10 kHz'), (1e5, '100 kHz'), (1e6, '1 MHz')):
    s.ln(fxp(f), 90, fxp(f), 410, '#e5e7eb', 1.5); s.t(fxp(f), 436, lab, 17, GREY)
s.ln(fx0, 410, fx1, 410, A2, 2.5); s.ln(fx0, 90, fx0, 410, A2, 2.5)
s.t(fx0 - 50, 255, 'dB', 17, A2, 'bold')
s.t(425, 465, 'Frequency (log scale); attenuation in dB below passband', 17, A2, 'bold')
fc = 10230
fs = [1000 * 10 ** (i / 60) for i in range(181)]
s.pl([(fxp(f), dyp(10 * math.log10(1 + (f / fc) ** 2))) for f in fs], GREY, 2.5, False, '8 6')
s.pl([(fxp(f), dyp(10 * math.log10(1 + (f / fc) ** 4))) for f in fs], A, 3.5, False)
dot(s, fxp(fc), dyp(3), RED, 7)
s.ln(fxp(fc), 96, fxp(fc), 404, RED, 1.5, '5 5')
s.t(fxp(fc) + 14, 72, 'fc 10.2 kHz, 3 dB down', 17, RED, 'bold', 'start')
s.t(160, 125, 'Passband', 18, A2, 'bold', 'start')
s.t(560, 372, 'Second order: 40 dB/decade', 17, A, 'bold')
s.t(600, 112, 'First order RC: 20 dB/decade', 17, GREY, 'bold')
fig(slug, 'active-filter-frequency-response-chart',
    'Active filter frequency response chart comparing 40 dB and 20 dB per decade roll off',
    'Diagram by Instrumentation Blog of the Butterworth Sallen and Key response, flat in the passband, 3 dB down at 10.2 kHz and falling 40 dB per decade against a first order RC.',
    'How the Filter Shapes the Signal', s.svg())

# ================= 5. Valve abbreviations =================
slug = 'valve-abbreviations-explained'
A, A2, L = '#15803d', '#14532d', '#dcfce7'

s = S(560, 'Gate valve diagram labelled with valve abbreviations HW, RS, OS&Y, BB, FW, RF and NPS')
s.head('Valve Abbreviations on a Gate Valve (GV)', A2)
rect(s, 100, 392, 90, 46, '#e5e7eb', GREY, 2); rect(s, 610, 392, 90, 46, '#e5e7eb', GREY, 2)
rect(s, 190, 362, 18, 106, L, A2, 2.5); rect(s, 592, 362, 18, 106, L, A2, 2.5)
s.raw(f'<ellipse cx="400" cy="415" rx="192" ry="66" fill="{L}" stroke="{A2}" stroke-width="3"/>')
s.raw(f'<polygon points="378,370 422,370 414,456 386,456" fill="#ffffff" stroke="{A}" stroke-width="2.5"/>')
rect(s, 362, 262, 76, 86, L, A2, 2.5, 4)
rect(s, 338, 336, 124, 16, L, A2, 2.5, 2)
for bx in (348, 452): dot(s, bx, 344, A2, 4)
s.ln(366, 262, 374, 150, A2, 4); s.ln(434, 262, 426, 150, A2, 4)
rect(s, 362, 138, 76, 14, L, A2, 2.5)
s.ln(400, 66, 400, 372, '#374151', 5)
s.raw(f'<ellipse cx="400" cy="122" rx="74" ry="13" fill="none" stroke="{A}" stroke-width="5"/>')
L1 = [('HW  handwheel', 125, (326, 122)), ('NPS  pipe size', 330, (140, 392)), ('FW  flexible wedge', 530, (392, 450))]
for txt, y, (tx, ty) in L1:
    s.t(30, y, txt, 18, A2, 'bold', 'start')
    w = len(txt) * 0.55 * 18
    s.ln(36 + w, y - 6, tx, ty, A, 2)
R1 = [('RS  rising stem', 75, (404, 72)), ('OS&Y  yoke', 195, (432, 200)), ('BB  bolted bonnet', 290, (460, 340)), ('RF  flange face', 530, (600, 468))]
for txt, y, (tx, ty) in R1:
    s.t(530, y, txt, 18, A2, 'bold', 'start')
    s.ln(524, y - 6, tx, ty, A, 2)
fig(slug, 'valve-abbreviations-gate-valve-parts-diagram',
    'Gate valve diagram labelled with valve abbreviations HW, RS, OS&Y, BB, FW, RF and NPS',
    'Diagram by Instrumentation Blog of a flanged gate valve marked with common valve abbreviations for the handwheel, rising stem, outside screw and yoke, bolted bonnet, wedge and flange face.',
    'Valve Abbreviations by Category', s.svg())

s = S(570, 'Flowchart for reading valve abbreviations on a valve schedule, including the SW socket weld or solid wedge check')
s.head('How to Read Valve Abbreviations on a Schedule', A2)
s.box(170, 52, 260, 60, ['Read the abbreviation', 'on schedule or datasheet'], L, A2, size=17)
s.ar(300, 112, 300, 132, A2)
s.dia(300, 180, 220, 92, ['Is it SW?'], '#fff7e6', A2, 18)
s.ar(410, 180, 488, 180, A2); s.t(450, 170, 'Yes', 17, GREEN, 'bold')
s.dia(620, 180, 260, 100, ['In end', 'connection column?'], '#fff7e6', A2, 17)
s.ar(620, 230, 620, 278, A2); s.t(632, 262, 'Yes', 17, GREEN, 'bold', 'start')
s.box(530, 280, 180, 60, ['SW = socket', 'weld end'], '#dcfce7', GREEN, size=17)
s.pl([(750, 180), (772, 180), (772, 420), (712, 420)], A2, 2.5, True); s.t(762, 300, 'No', 17, RED, 'bold', 'end')
s.box(530, 390, 180, 60, ['SW = solid', 'wedge disc'], '#dcfce7', GREEN, size=17)
s.ar(300, 226, 300, 278, A2); s.t(312, 262, 'No', 17, RED, 'bold', 'start')
s.box(170, 280, 260, 60, ['Find its category', 'in the lookup table'], '#ffffff', A2, size=17)
s.ar(300, 340, 300, 388, A2)
s.box(170, 390, 260, 60, ['Same meaning pairs', 'BW = BWE, RJ = RTJ'], '#ffffff', A2, size=17)
s.ar(300, 450, 300, 488, A2)
s.box(120, 490, 600, 56, ['Confirm against the piping class and valve datasheet'], L, A2, size=18)
fig(slug, 'valve-abbreviations-reading-schedule-flowchart',
    'Flowchart for reading valve abbreviations on a schedule, including the SW socket weld check',
    'Diagram by Instrumentation Blog of how to decode a valve abbreviation on a schedule, where SW means socket weld in the end connection column and solid wedge in the disc column.',
    'How Valve Abbreviations Appear in Engineering Documents', s.svg())

s = S(540, 'Commonly confused valve abbreviations table: SW, RJ and RTJ, BW and BWE, FLG and FE, PSV and RV, FP and RP, RS and NRS')
s.head('Commonly Confused Valve Abbreviations', A2)
table(s, 20, 62, [(150, 'Abbr.'), (330, 'Meaning'), (280, 'Key difference')],
      [('SW', 'Socket weld or solid wedge', 'End vs disc column'),
       ('RJ, RTJ', 'Ring type joint', 'Same meaning'),
       ('BW, BWE', 'Butt weld end', 'Same meaning'),
       ('FLG, FE', 'Flanged end', 'Same meaning'),
       ('PSV vs RV', 'Safety vs relief valve', 'RV: liquid, proportional'),
       ('FP vs RP', 'Full vs reduced port', 'FP: no flow restriction'),
       ('RS vs NRS', 'Rising vs non rising stem', 'NRS needs less headroom')], A, A2, L, rh=52)
s.t(400, 510, 'Misreading one code can mean ordering the wrong valve or end connection', 17, A2, 'bold')
fig(slug, 'valve-abbreviations-commonly-confused-chart',
    'Chart of commonly confused valve abbreviations such as SW, RJ and RTJ, PSV and RV',
    'Diagram by Instrumentation Blog of valve abbreviation pairs that cause ordering mistakes, showing which codes share a meaning and how SW, PSV, RV, FP and NRS really differ.',
    'The Most Commonly Confused Valve Abbreviations', s.svg())

# ================= 6. PCB return current path =================
slug = 'pcb-return-current-path'
A, A2, L = '#7c3aed', '#4c1d95', '#ede9fe'

s = S(520, 'PCB return current path top view: on a solid plane return current flows under the trace; a slot forces a large return loop')
s.head('Return Current Path: Solid Plane vs Slot', A2)
for x0, title in ((20, 'Solid ground plane'), (420, 'Slot cuts the return path')):
    rect(s, x0, 100, 360, 300, L, A2, 2.5, 8); s.t(x0 + 180, 84, title, 18, A2, 'bold')
    rect(s, x0 + 20, 230, 50, 40, '#ffffff', A2, 2.5, 4); s.t(x0 + 45, 256, 'D', 18, A2, 'bold')
    rect(s, x0 + 290, 230, 50, 40, '#ffffff', A2, 2.5, 4); s.t(x0 + 315, 256, 'R', 18, A2, 'bold')
    s.ar(x0 + 70, 240, x0 + 288, 240, RED, 3.5)
    s.t(x0 + 45, 292, 'Driver', 17, A2, 'normal'); s.t(x0 + 315, 292, 'Receiver', 17, A2, 'normal')
s.t(200, 224, 'Signal trace', 17, RED, 'bold')
s.ar(308, 260, 92, 260, BLUE, 3, '8 5')
s.t(200, 340, 'Return flows directly', 17, BLUE, 'bold'); s.t(200, 363, 'under the trace', 17, BLUE, 'bold')
rect(s, 590, 120, 20, 260, '#ffffff', A2, 2)
s.t(672, 224, 'Signal trace', 17, RED, 'bold')
s.raw(f'<polygon points="708,262 615,262 615,392 585,392 585,262 492,262 492,252 708,252" fill="#fecaca" fill-opacity="0.5" stroke="none"/>')
s.pl([(708, 262), (622, 262), (622, 392), (578, 392), (578, 262), (494, 262)], BLUE, 3, True, '8 5')
s.t(600, 432, 'Detour around the slot', 17, BLUE, 'bold')
s.t(600, 455, 'makes a large loop that radiates', 17, RED, 'bold')
s.t(400, 500, 'Above about 10 MHz, return current follows the least inductance path', 17, A2)
fig(slug, 'return-current-path-plane-slot-diagram',
    'Return current path diagram comparing a solid ground plane with a slot forcing a loop',
    'Diagram by Instrumentation Blog of high frequency return current flowing under a PCB trace on a solid plane, and detouring around a slot to form a large radiating loop.',
    'Plane Splits and Slots', s.svg())

s = S(590, 'Return current path at a PCB layer change flowchart: ground via beside signal via or stitching capacitor between power and ground')
s.head('Return Current Path at a Layer Change', A2)
st = [['Signal leaves driver', 'current flows out on the top trace'],
      ['Image current forms', 'return flows in the plane below'],
      ['Signal changes layer', 'the trace drops through a via']]
for i, b in enumerate(st):
    y = 56 + i * 84
    s.box(210, y, 380, 60, b, L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.ar(400, y + 60, 400, y + 82 if i < 2 else y + 90, A2)
s.dia(400, 345, 270, 100, ['Both layers', 'ground referenced?'], '#fff7e6', A2, 17)
s.pl([(265, 345), (145, 345), (145, 418)], A2, 2.5, True); s.t(205, 335, 'Yes', 17, GREEN, 'bold')
s.pl([(535, 345), (655, 345), (655, 418)], A2, 2.5, True); s.t(595, 335, 'No', 17, RED, 'bold')
s.box(40, 420, 210, 64, ['Ground via', 'beside signal via'], '#dcfce7', GREEN, size=17)
s.box(550, 420, 210, 64, ['Stitching capacitor', 'close to the via'], '#fef3c7', '#b45309', size=17)
s.pl([(145, 484), (145, 547), (208, 547)], A2, 2.5, True)
s.pl([(655, 484), (655, 547), (592, 547)], A2, 2.5, True)
s.box(210, 518, 380, 60, ['Return reaches source', 'loop closes at driver ground'], L, A2, size=17)
fig(slug, 'return-current-path-layer-change-flowchart',
    'Flowchart of return current at a PCB layer change using a ground via or stitching capacitor',
    'Diagram by Instrumentation Blog of how return current follows a signal through a via, using a ground via between ground planes or a stitching capacitor between power and ground.',
    'Return Path at Layer Changes', s.svg())

s = S(490, 'Stitching via spacing formula card: 1 GHz on FR4 gives 146.4 mm wavelength and 7.32 mm spacing; 1 ns edge gives 20.9 mm')
s.head('Stitching Via Spacing for a Clean Return Path', A2)
rect(s, 120, 62, 560, 82, L, A2, 2, 10)
s.t(400, 95, 'Wavelength in board: λ = c / (f × √εr)', 18, A2, 'bold')
s.t(400, 127, 'Maximum via spacing = λ / 20', 18, A2, 'bold')
for x0, t, ls, res in ((30, '1000 MHz on FR4', ['εr = 4.2, √εr = 2.049', 'λ = 300 / 2.049', '= 146.4 mm', 'spacing = 146.4 / 20'], '7.32 mm'),
                       (410, '1 ns edge on FR4', ['knee f = 0.35 / 1 ns = 350 MHz', 'λ = 300000 / (350 × 2.049)', '= 418.3 mm', 'spacing = 418.3 / 20'], '20.9 mm')):
    rect(s, x0, 165, 360, 250, '#ffffff', A, 2.5, 10)
    s.t(x0 + 180, 198, t, 20, A, 'bold')
    lines(s, x0 + 180, 236, ls, A2, 17, 30)
    s.t(x0 + 180, 385, res, 32, RED, 'bold')
s.t(400, 460, 'Use the knee frequency of the fastest edge, not the clock rate', 17, A2, 'bold')
fig(slug, 'return-current-path-via-spacing-infographic',
    'Return path stitching via spacing formula giving 7.32 mm at 1 GHz on FR4',
    'Diagram by Instrumentation Blog of the lambda over 20 stitching via rule on FR4, giving 7.32 mm spacing at 1 GHz and 20.9 mm for the 350 MHz knee of a 1 ns edge.',
    'Stitching Via Spacing Formula', s.svg())

# ================= 7. DNP3 vs IEC 104 =================
slug = 'dnp3-iec-60870-5-104-scada-protocol-comparison'
A, A2, L = '#0369a1', '#0c4a6e', '#e0f2fe'

s = S(540, 'DNP3 master polling outstation by data class: Class 1 every 1 to 5 s, Class 2 every 10 to 30 s, Class 3 every 30 to 60 s, unsolicited responses')
s.head('DNP3 Protocol Polling by Data Class', A2)
s.box(30, 90, 180, 350, ['DNP3 master', 'station', 'TCP 20000'], L, A2, size=18)
s.box(590, 90, 180, 350, ['Outstation', 'RTU or IED', 'event buffer'], L, A2, size=18)
polls = [(140, 'Class 1: every 1 to 5 s', RED), (210, 'Class 2: every 10 to 30 s', '#b45309'),
         (280, 'Class 3: every 30 to 60 s', GREEN), (350, 'Class 0: integrity poll', GREY)]
for y, t, c in polls:
    s.ar(212, y, 586, y, c, 3); s.t(400, y - 10, t, 17, c, 'bold')
s.ar(588, 415, 214, 415, A, 3, '9 6'); s.t(400, 405, 'Unsolicited response (optional)', 17, A, 'bold')
s.t(400, 480, 'Class 1 trips and alarms, Class 2 process data,', 17, A2)
s.t(400, 506, 'Class 3 trends and counters, Class 0 all static values', 17, A2)
fig(slug, 'dnp3-data-class-polling-diagram',
    'DNP3 protocol master polling an RTU by data class with unsolicited responses',
    'Diagram by Instrumentation Blog of a DNP3 master polling an outstation at different rates for Class 1, 2 and 3 events plus a Class 0 integrity poll and unsolicited reports.',
    'DNP3 Protocol Architecture and Working Principle', s.svg())

s = S(600, 'IEC 104 event delivery flowchart: spontaneous I frame, T1 15 s acknowledgement timeout, S frame after w 8 frames or T2 10 s, T3 20 s test frame')
s.head('IEC 104 Event Delivery and Acknowledgement', A2)
s.box(170, 56, 300, 54, ['Change event at outstation'], L, A2, size=18)
s.ar(320, 110, 320, 132, A2)
s.box(170, 134, 300, 66, ['I frame sent spontaneously', 'ASDU with Type ID, COT 3'], '#ffffff', A2, size=17)
s.ar(320, 200, 320, 222, A2)
s.dia(320, 275, 250, 100, ['Acknowledged', 'within T1 = 15 s?'], '#fff7e6', A2, 17)
s.ar(445, 275, 528, 275, A2); s.t(486, 265, 'No', 17, RED, 'bold')
s.box(530, 240, 240, 70, ['Connection closed', 'and opened again'], '#fee2e2', RED, size=17)
s.ar(320, 325, 320, 352, A2); s.t(332, 345, 'Yes', 17, GREEN, 'bold', 'start')
s.box(130, 354, 380, 66, ['Master acks with S frame', 'after w = 8 frames or T2 = 10 s'], '#dcfce7', GREEN, size=17)
s.ar(320, 420, 320, 442, A2)
s.box(130, 444, 380, 66, ['Link idle for T3 = 20 s', 'U frame test keeps link alive'], '#ffffff', A2, size=17)
rect(s, 530, 360, 240, 150, L, A, 2, 10)
lines(s, 650, 392, ['Sender stops after', 'k = 12 unacknowledged', 'I frames', 'TCP port 2404'], A2, 17, 27)
s.t(400, 560, 'Tune T1 to 3 to 5 times the worst round trip time on slow WAN links', 17, A2, 'bold')
fig(slug, 'dnp3-iec-104-event-acknowledgement-flowchart',
    'IEC 104 event delivery flowchart with I frame, S frame acknowledgement and T1, T2, T3 timers',
    'Diagram by Instrumentation Blog of IEC 104 spontaneous event delivery, with the T1 15 s acknowledgement timeout, S frame after 8 frames or 10 s and the T3 20 s test frame.',
    'IEC 60870-5-104: How It Works', s.svg())

s = S(600, 'DNP3 vs IEC 104 comparison chart: standard, TCP port, region, event delivery, priority, frame size, timestamp, security and topology')
s.head('DNP3 Protocol vs IEC 104 Comparison', A2)
table(s, 20, 60, [(200, 'Feature'), (280, 'DNP3'), (280, 'IEC 104')],
      [('Standard', 'IEEE 1815', 'IEC 60870 5 series'),
       ('TCP port', '20000', '2404'),
       ('Main region', 'North America', 'Europe, Middle East'),
       ('Event delivery', 'Polled or unsolicited', 'Spontaneous by default'),
       ('Priority', 'Class 1, 2 and 3', 'None, time order'),
       ('Frame size', '250 B, 2048 B message', '253 B per ASDU'),
       ('Timestamp', '48 bit, ms, UTC', 'CP56Time2a, 7 bytes'),
       ('Security', 'SA v5, HMAC SHA 256', 'IEC 62351 part 5'),
       ('Topology', 'Multi drop, 65519 addresses', 'Point to point TCP')], A, A2, L, rh=52)
fig(slug, 'dnp3-vs-iec-104-comparison-chart',
    'DNP3 vs IEC 104 comparison chart of ports, event delivery, priority classes and security',
    'Diagram by Instrumentation Blog comparing DNP3 and IEC 104 SCADA protocols by standard, TCP port, region, event delivery, priority, frame size, timestamps, security and topology.',
    'DNP3 Protocol vs IEC 60870-5-104: Full Comparison', s.svg())

# ================= 8. Mineral insulated thermocouple =================
slug = 'mineral-insulated-thermocouple-cable'
A, A2, L = '#b45309', '#78350f', '#fef3c7'

s = S(520, 'Mineral insulated thermocouple construction: metal sheath, compacted MgO powder, two conductors and welded hot junction')
s.head('Mineral Insulated Thermocouple Construction', A2)
s.t(190, 82, 'Cross section', 18, A2, 'bold'); s.t(580, 82, 'Along the sensor', 18, A2, 'bold')
circ(s, 190, 240, 125, '#9ca3af', '#374151', 2.5)
circ(s, 190, 240, 103, '#f5f5f4', '#6b7280', 1.5)
for i in range(60):
    a = i * 2.4; r = 20 + (i * 37) % 80
    if abs(r * math.cos(a)) < 44 and abs(r * math.sin(a)) < 26: continue
    dot(s, 190 + r * math.cos(a), 240 + r * math.sin(a), '#d6d3d1', 2.5)
circ(s, 150, 240, 22, '#facc15', A2, 2); circ(s, 230, 240, 22, '#ef4444', A2, 2)
num(s, 190, 126, 1, A2, 14); num(s, 190, 300, 2, A2, 14); num(s, 150, 240, 3, A2, 14); num(s, 230, 240, 3, A2, 14)
rect(s, 410, 190, 330, 100, '#9ca3af', '#374151', 2.5, 0)
s.raw('<path d="M740 190 A50 50 0 0 1 740 290" fill="#9ca3af" stroke="#374151" stroke-width="2.5"/>')
rect(s, 410, 204, 330, 72, '#f5f5f4', '#6b7280', 1.5)
s.raw('<path d="M740 204 A36 36 0 0 1 740 276" fill="#f5f5f4" stroke="#6b7280" stroke-width="1.5"/>')
s.pl([(410, 226), (735, 226), (752, 240)], '#ca8a04', 5, False)
s.pl([(410, 254), (735, 254), (752, 240)], '#ef4444', 5, False)
dot(s, 752, 240, A2, 8)
s.ln(752, 248, 752, 330, A2, 2); num(s, 752, 346, 4, A2, 14)
s.t(430, 320, 'Open end goes to head or transition', 17, GREY, 'normal', 'start')
leg = [('1', 'Sheath: SS 316 or 321, Inconel 600'), ('2', 'MgO insulation, 97 to 99.4% purity'),
       ('3', 'Conductors: Type K, N, J, E, T, R, S or B'), ('4', 'Hot junction welded at the tip')]
for i, (n, t) in enumerate(leg):
    num(s, 60, 398 + i * 32, n, A2, 13); s.t(84, 404 + i * 32, t, 17, A2, 'normal', 'start')
fig(slug, 'mineral-insulated-thermocouple-construction-diagram',
    'Mineral insulated thermocouple construction with sheath, MgO insulation, conductors and hot junction',
    'Diagram by Instrumentation Blog of a mineral insulated thermocouple in cross section and along its length, with metal sheath, compacted MgO powder, two conductors and the welded junction.',
    'Mineral Insulated Thermocouple Construction Explained', s.svg())

s = S(560, 'How MI thermocouple cable is made flowchart: tube with MgO cylinders, drawing through dies, annealing, repeat, compacted cable, cut and sealed')
s.head('How MI Thermocouple Cable Is Made', A2)
st = [(['Tube and ceramic', 'tube filled with bored MgO cylinders'], L), (['Drawing', 'through carbide or diamond dies'], '#ffffff'),
      (['Annealing', 'heat treatment restores ductility'], L)]
for i, (b, f) in enumerate(st):
    y = 55 + i * 80
    s.box(80, y, 380, 58, b, f, A2, size=17)
    s.ar(270, y + 58, 270, y + 78 if i < 2 else y + 82, A2)
s.dia(270, 340, 240, 90, ['Final diameter', 'reached?'], '#fff7e6', A2, 17)
s.pl([(390, 340), (500, 340), (500, 164), (462, 164)], RED, 2.5, True); s.t(445, 330, 'No', 17, RED, 'bold')
s.t(512, 252, 'repeat', 17, RED, 'bold', 'start')
s.ar(270, 385, 270, 408, A2); s.t(282, 402, 'Yes', 17, GREEN, 'bold', 'start')
s.box(80, 410, 380, 58, ['Compacted cable', 'dense MgO holds wire spacing'], L, A2, size=17)
s.ar(270, 468, 270, 488, A2)
s.box(80, 490, 380, 58, ['Cut and sealed', 'both ends sealed against moisture'], '#dcfce7', GREEN, size=17)
rect(s, 570, 60, 210, 250, '#ffffff', A, 2.5, 10)
s.t(675, 92, 'Key numbers', 18, A, 'bold')
lines(s, 675, 124, ['Smallest OD', '0.25 mm', 'Tube about 15 m', 'before drawing', 'MgO purity', '97 to 99.4%'], A2, 17, 29)
fig(slug, 'mineral-insulated-thermocouple-manufacturing-flowchart',
    'Flowchart of how MI thermocouple cable is made by drawing, annealing and sealing',
    'Diagram by Instrumentation Blog of the MI cable process: a tube filled with MgO cylinders is drawn through dies and annealed repeatedly, then cut and sealed against moisture.',
    'How MI Thermocouple Cable Is Made', s.svg())

s = S(540, 'Mineral insulated thermocouple insulation resistance and bend radius worked examples: 1000 megohm metre pass, 400 megohm metre fail')
s.head('MI Cable Insulation Resistance and Bend Radius', A2)
rect(s, 70, 60, 660, 82, L, A2, 2, 10)
s.t(400, 92, 'IR normalised (MΩ·m) = measured IR (MΩ) × length (m)', 18, A2, 'bold')
s.t(400, 124, 'Minimum bend radius = bend factor × sheath OD', 18, A2, 'bold')
for x0, t, ls, res, c in ((30, 'Example 1: 6 mm cable', ['IR 250 MΩ, length 4 m', '250 × 4 = 1000 MΩ·m', 'Bend factor 3 (WIKA)', '3 × 6 mm = 18.0 mm'], 'Meets 1000 MΩ·m', GREEN),
                          (410, 'Furnace sensor: 3 mm', ['40 MΩ, length 10 m', '40 × 10 = 400 MΩ·m', 'Spec 1000 MΩ·m: too low', 'Bend radius 3 × 3 = 9 mm'], 'Dry, reseal, retest', RED)):
    rect(s, x0, 165, 360, 285, '#ffffff', c, 2.5, 10)
    s.t(x0 + 180, 200, t, 20, c, 'bold')
    lines(s, x0 + 180, 240, ls, A2, 18, 34)
    s.t(x0 + 180, 418, res, 26, c, 'bold')
s.t(400, 492, 'Use the larger bend factor: WIKA 3 × OD, Tempsens 2 × OD', 17, A2, 'bold')
s.t(400, 520, 'Low IR on a millivolt signal causes shunting and drifting readings', 17, GREY)
fig(slug, 'mineral-insulated-thermocouple-insulation-resistance-infographic',
    'Mineral insulated thermocouple insulation resistance and bend radius worked examples',
    'Diagram by Instrumentation Blog of MI cable test maths: 250 megohm over 4 m gives 1000 megohm metres, while a 40 megohm, 10 m furnace sensor gives only 400.',
    'Insulation Resistance Formula and Calculator', s.svg())

# ================= 9. Signal to noise ratio =================
slug = 'signal-to-noise-ratio-snr-calculator'
A, A2, L = '#0f766e', '#134e4a', '#ccfbf1'

s = S(510, 'Noise sources coupling into a 4 to 20 mA loop: VFD power cable, shielded twisted pair, shield earthed at the panel end')
s.head('Noise Sources and SNR in a 4 to 20 mA Loop', A2)
s.ln(60, 110, 520, 110, '#ea580c', 7)
s.t(290, 94, 'VFD power cable: 1 to 100 kHz switching noise', 17, '#ea580c', 'bold')
for x in (230, 300):
    s.pl([(x, 118), (x + 10, 140), (x - 10, 160), (x + 10, 180), (x - 10, 200), (x, 222)], RED, 2.5, True, '6 4')
s.t(330, 165, '300 mm minimum separation', 17, RED, 'bold', 'start')
s.box(40, 235, 160, 80, ['Pressure', 'transmitter'], L, A2, size=17)
rect(s, 215, 240, 330, 70, '#ffffff', A, 2.5, 14, '10 6')
s.ln(200, 262, 560, 262, RED, 3.5); s.ln(200, 288, 560, 288, '#111827', 3.5)
s.t(380, 330, 'Shielded twisted pair', 17, A, 'bold')
s.box(560, 200, 200, 150, ['PLC AI card', '250 Ω resistor', '12 mA = 3.0 V'], L, A2, size=17)
s.ln(530, 310, 530, 380, GREEN, 3); ground(s, 530, 380, GREEN)
s.t(530, 425, 'Shield earthed at panel end only', 17, GREEN, 'bold')
s.t(130, 345, 'No shield earth', 17, GREY, 'bold'); s.t(130, 368, 'at field end', 17, GREY, 'bold')
s.t(400, 470, 'Example: 3.0 V signal with 0.03 V RMS noise: ratio 100, SNR 40 dB', 17, A2, 'bold')
fig(slug, 'signal-to-noise-ratio-noise-sources-loop-diagram',
    'Signal to noise ratio diagram of VFD noise entering a shielded milliamp signal loop',
    'Diagram by Instrumentation Blog of a 4 to 20 mA loop where VFD cable noise couples into the signal pair, with 300 mm separation and the shield earthed at the panel end only.',
    'Common Sources of Noise in Process Plant Instrument Loops', s.svg())

s = S(580, 'SNR calculation flowchart: choose 20 log10 for voltage or current and 10 log10 for power, with 40 dB and 27 dB examples')
s.head('SNR Calculation Steps: Voltage or Power?', A2)
s.box(200, 55, 400, 60, ['Measure signal and noise', 'same units, noise as RMS'], L, A2, size=17)
s.ar(400, 115, 400, 140, A2)
s.dia(400, 190, 240, 96, ['Values in', 'W or mW?'], '#fff7e6', A2, 18)
s.pl([(280, 190), (185, 190), (185, 258)], A2, 2.5, True); s.t(235, 180, 'No', 17, RED, 'bold')
s.pl([(520, 190), (615, 190), (615, 258)], A2, 2.5, True); s.t(565, 180, 'Yes', 17, GREEN, 'bold')
s.box(40, 260, 290, 64, ['Voltage or current', 'SNR = 20 × log10(Vs / Vn)'], '#ffffff', A2, size=17)
s.box(470, 260, 290, 64, ['Power', 'SNR = 10 × log10(Ps / Pn)'], '#ffffff', A2, size=17)
s.ar(185, 324, 185, 348, A2); s.ar(615, 324, 615, 348, A2)
s.box(40, 350, 290, 70, ['Example 1, 4 to 20 mA', '3.0 / 0.03 = 100, so 40 dB'], L, A, size=17)
s.box(470, 350, 290, 70, ['Example 2, WirelessHART', '0.5 / 0.001 = 500, so 27.0 dB'], L, A, size=17)
s.ar(185, 420, 185, 468, A2); s.ar(615, 420, 615, 468, A2)
s.box(120, 470, 560, 70, ['Rate the signal', '20 dB acceptable, 30 dB good, 50 dB excellent'], '#dcfce7', GREEN, size=17)
fig(slug, 'signal-to-noise-ratio-calculation-flowchart',
    'SNR calculation flowchart choosing the 20 log voltage or 10 log power formula',
    'Diagram by Instrumentation Blog of how to calculate SNR: use 20 log10 for volts or milliamps and 10 log10 for watts, shown with the 40 dB loop and 27 dB wireless examples.',
    'Worked Examples: Full Step-by-Step SNR Calculations', s.svg())

s = S(520, 'SNR quality scale in dB from minus 10 to 60 dB with voltage ratios and terrible, poor, acceptable, good and excellent zones')
s.head('Signal to Noise Ratio Quality Scale (dB)', A2)
def sx(d): return 60 + (d + 10) * 9.7
zones = [(-10, 6, 'TERRIBLE', '#b91c1c'), (6, 20, 'POOR', '#ea580c'), (20, 30, 'ACCEPTABLE', '#ca8a04'), (30, 50, 'GOOD', '#16a34a'), (50, 60, 'EXCELLENT', '#0f766e')]
for a, b, n, c in zones:
    rect(s, sx(a), 120, sx(b) - sx(a), 50, c, c, 1)
    s.t((sx(a) + sx(b)) / 2, 108, n, 17, c, 'bold')
pts = [(-10, '0.316'), (0, '1'), (6, '2'), (10, '3.16'), (20, '10'), (26, '20'), (30, '31.6'), (40, '100'), (50, '316'), (60, '1000')]
for d, r in pts:
    s.ln(sx(d), 170, sx(d), 182, A2, 2)
    s.t(sx(d), 204, 'minus 10' if d == -10 else str(d), 17, A2, 'bold')
    s.t(sx(d), 270, r, 17, A, 'bold')
s.t(400, 232, 'SNR in dB', 17, GREY)
s.t(400, 298, 'Voltage ratio, signal to noise', 17, GREY)
for i, (t, l2) in enumerate((('6 dB rule', 'voltage ratio × 2'), ('20 dB rule', 'voltage ratio × 10'), ('10 dB rule', 'power ratio × 10'))):
    s.box(30 + i * 255, 340, 230, 76, [t, l2], L, A2, size=18)
s.t(400, 465, 'A well installed, shielded 4 to 20 mA loop typically reaches 50 dB', 17, A2, 'bold')
s.t(400, 495, 'At 10 dB a signal suits monitoring only, not closed loop control', 17, GREY)
fig(slug, 'signal-to-noise-ratio-quality-scale-infographic',
    'SNR quality scale from minus 10 to 60 dB with voltage ratios and quality zones',
    'Diagram by Instrumentation Blog of the SNR quality scale for instrument signals, linking dB values to voltage ratios such as 20 dB for 10 to 1 and 40 dB for 100 to 1.',
    'dB to Linear Ratio Reference Table', s.svg())

# ================= 10. Faradays law =================
slug = 'faradays-law-electromagnetic-induction'
A, A2, L = '#a21caf', '#701a75', '#fae8ff'

s = S(500, 'Faradays law experiment: bar magnet pushed into a coil of N turns, changing flux, galvanometer needle deflects')
s.head("Faraday's Law: Magnet, Coil and Galvanometer", A2)
rect(s, 110, 205, 80, 50, BLUE, BLUE, 1); rect(s, 190, 205, 80, 50, RED, RED, 1)
s.t(150, 238, 'S', 22, '#ffffff', 'bold'); s.t(230, 238, 'N', 22, '#ffffff', 'bold')
s.ar(130, 180, 262, 180, A2, 3); s.t(196, 168, 'Magnet moves in', 17, A2, 'bold')
for y in (210, 230, 250):
    s.ar(280, y, 560, y, '#9ca3af', 2, '7 5')
for i in range(7):
    x = 340 + i * 28
    s.raw(f'<ellipse cx="{x}" cy="230" rx="12" ry="56" fill="none" stroke="{A}" stroke-width="3.5"/>')
s.t(424, 158, 'Coil with N turns', 18, A, 'bold')
s.t(575, 236, 'Flux Φ through coil', 17, GREY, 'bold', 'start')
s.pl([(340, 286), (340, 400), (392, 400)], A2, 2.5, False)
s.pl([(508, 286), (508, 400), (468, 400)], A2, 2.5, False)
circ(s, 430, 400, 38, '#ffffff', A2, 3)
s.ln(430, 418, 450, 376, RED, 3); dot(s, 430, 418, A2, 4); s.t(410, 393, 'G', 17, A2, 'bold')
s.t(530, 405, 'Galvanometer', 17, A2, 'bold', 'start')
s.t(400, 472, 'Push in: needle swings one way. Pull out: other way. Still: zero.', 17, A2, 'bold')
fig(slug, 'faradays-law-magnet-coil-galvanometer-diagram',
    'Faradays law diagram of a magnet moving into a coil with a galvanometer showing induced EMF',
    'Diagram by Instrumentation Blog of the classic induction experiment, where a bar magnet moving into a coil of N turns changes the flux and the galvanometer needle deflects.',
    'What Is Faradays Law?', s.svg())

s = S(570, "Lenz's law flowchart: flux changes, EMF induced, current flows if the circuit is closed, opposing field, change opposed")
s.head("Lenz's Law: Direction of the Induced EMF", A2)
s.raw('<g transform="translate(0,12)">')
s.box(110, 50, 380, 58, ['Flux changes', 'magnet moves or current changes'], L, A2, size=17)
s.ar(300, 108, 300, 128, A2)
s.box(110, 130, 380, 58, ['EMF induced', 'EMF = N × ΔΦ / Δt'], '#ffffff', A2, size=17)
s.ar(300, 188, 300, 208, A2)
s.dia(300, 255, 220, 90, ['Circuit', 'closed?'], '#fff7e6', A2, 18)
s.ar(410, 255, 548, 255, A2); s.t(480, 245, 'No', 17, RED, 'bold')
s.box(550, 222, 220, 66, ['EMF only', 'no current flows'], '#fee2e2', RED, size=17)
s.ar(300, 300, 300, 322, A2); s.t(312, 316, 'Yes', 17, GREEN, 'bold', 'start')
s.box(110, 324, 380, 52, ['Current flows'], '#ffffff', A2, size=18)
s.ar(300, 376, 300, 396, A2)
s.box(110, 398, 380, 58, ['Opposing field', 'induced current makes its own field'], L, A2, size=17)
s.ar(300, 456, 300, 476, A2)
s.box(110, 478, 380, 58, ['Change opposed', 'energy conservation, Lenz law'], '#dcfce7', GREEN, size=17)
rect(s, 550, 330, 220, 140, '#ffffff', A, 2, 10)
lines(s, 660, 362, ['Seen in practice', 'back EMF in motors', 'eddy current brakes', 'flyback diode need'], A2, 17, 28)
s.raw('</g>')
fig(slug, 'faradays-law-lenz-direction-flowchart',
    'Lenz law flowchart for Faradays law showing induced current opposing the flux change',
    "Diagram by Instrumentation Blog of the Lenz law sequence, from a changing flux and induced EMF to a current whose own field opposes the change, the minus sign in Faraday's law.",
    "Lenz's Law and the Direction of EMF", s.svg())

s = S(540, "Faraday's law formula card: coil example 100 V, moving conductor 1 V, transformer winding 444 V RMS")
s.head("Faraday's Law Formula: 3 Worked EMF Examples", A2)
cards = [('Coil, flux change', 'EMF = N × ΔΦ / Δt', ['N = 200 turns', 'ΔΦ = 0.05 Wb', 'Δt = 0.1 s', '200 × 0.05 / 0.1'], '100 V'),
         ('Moving conductor', 'EMF = B × l × v', ['B = 0.5 T', 'l = 0.2 m', 'v = 10 m/s', '0.5 × 0.2 × 10'], '1 V'),
         ('Transformer, RMS', 'E = 4.44 f N Φm', ['f = 50 Hz', 'N = 200 turns', 'Φm = 0.01 Wb', '4.44 × 50 × 200 × 0.01'], '444 V')]
for i, (t, fm, ls, res) in enumerate(cards):
    x = 25 + i * 255
    rect(s, x, 70, 240, 370, '#ffffff', A, 2.5, 10)
    s.t(x + 120, 104, t, 19, A, 'bold')
    rect(s, x + 15, 122, 210, 44, L, A2, 1.5, 6); s.t(x + 120, 151, fm, 18, A2, 'bold')
    lines(s, x + 120, 205, ls, A2, 17, 34)
    s.t(x + 120, 405, res, 34, RED, 'bold')
s.t(400, 480, 'The minus sign in EMF = minus N dΦ/dt is Lenz law: it sets direction, not size', 17, A2, 'bold')
s.t(400, 510, 'Double the turns or halve the time of change and the EMF doubles', 17, GREY)
fig(slug, 'faradays-law-emf-formula-examples-infographic',
    'Faradays law EMF formula examples giving 100 V, 1 V and 444 V',
    'Diagram by Instrumentation Blog of three induced EMF calculations: a 200 turn coil giving 100 V, a moving conductor giving 1 V and a 50 Hz transformer winding giving 444 V RMS.',
    "Faraday's Law Formula With Worked Examples", s.svg())

main()
