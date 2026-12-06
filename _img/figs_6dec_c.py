import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'

def dot(s, x, y, c='#1a2b4a', r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke='#1a2b4a', sw=2.5, rx=0):
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def circ(s, x, y, r, fill='#ffffff', stroke='#1a2b4a', sw=2.5):
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def inst(s, x, y, tag, c):
    circ(s, x, y, 26, '#ffffff', c, 2.5); s.t(x, y + 6, tag, 17, c, 'bold')

# ================= 1. Synchronous motor =================
slug = 'synchronous-motor-working-principle'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

s = S(540, 'Synchronous motor construction with three phase stator, DC excited salient pole rotor and slip rings')
s.head('Synchronous Motor: Stator and Rotor', A2)
cx, cy = 270, 290
s.ln(cx, cy, 520, cy, '#1a2b4a', 4)
circ(s, cx, cy, 190, '#e5e7eb', '#1a2b4a', 3)
circ(s, cx, cy, 140, '#ffffff', '#1a2b4a', 2.5)
s.ln(cx, cy, cx + 140, cy, '#1a2b4a', 4)
# stator slots with phase colours
cols = ['#dc2626', '#ca8a04', '#2563eb']
for i in range(12):
    a = math.radians(i * 30 + 15)
    x, y = cx + 160 * math.cos(a), cy + 160 * math.sin(a)
    s.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="{cols[i % 3]}"/>')
# rotor salient poles (vertical N S)
s.raw(f'<rect x="{cx-34}" y="{cy-120}" width="68" height="240" rx="12" fill="{L}" stroke="{A2}" stroke-width="2.5"/>')
s.t(cx, cy - 86, 'N', 26, RED, 'bold'); s.t(cx, cy + 104, 'S', 26, '#2563eb', 'bold')
for yy in (cy - 60, cy - 45, cy + 45, cy + 60): s.ln(cx - 44, yy, cx + 44, yy, '#b45309', 3)
circ(s, cx, cy, 14, '#9ca3af', '#1a2b4a', 2)
# rotating field arrow arc
s.raw(f'<path d="M{cx+120} {cy-110} A 165 165 0 0 1 {cx+165} {cy-20}" fill="none" stroke="{A}" stroke-width="3" marker-end="url(#ah)"/>')
num(s, cx + 172, cy - 98, 2, A2)
num(s, cx - 160, cy - 150, 1, A2)
num(s, cx + 62, cy - 70, 3, A2)
num(s, cx + 62, cy + 50, 4, A2)
# DC supply to slip rings
rect(s, 470, cy - 22, 14, 44, '#b45309', '#1a2b4a', 2, 3); rect(s, 494, cy - 22, 14, 44, '#b45309', '#1a2b4a', 2, 3)
s.pl([(477, cy - 22), (477, cy - 70), (560, cy - 70)], '#1a2b4a', 2, False)
s.pl([(501, cy + 22), (501, cy + 70), (560, cy + 70)], '#1a2b4a', 2, False)
s.box(560, cy - 95, 170, 190, ['DC excitation', 'via slip rings', 'to rotor', 'field winding'], L, A, size=17)
num(s, 486, cy - 46, 5, A2)
items = [('1', 'Three phase stator winding'), ('2', 'Rotating magnetic field'), ('3', 'Salient pole rotor'), ('4', 'Rotor field coils'), ('5', 'Slip rings and brushes')]
for i, (n, tx) in enumerate(items[:3]): s.t(470, 92 + i * 28, f'{n} {tx}', 17, A2, 'normal', 'start')
for i, (n, tx) in enumerate(items[3:]): s.t(470, 462 + i * 28, f'{n} {tx}', 17, A2, 'normal', 'start')
fig(slug, 'synchronous-motor-stator-rotor-construction-diagram',
    'synchronous motor construction diagram with three phase stator, salient pole rotor and slip rings',
    'Diagram by Instrumentation Blog of a synchronous motor: three phase stator slots, a DC excited salient pole rotor and the slip rings feeding its field.',
    'Construction: Stator and Rotor', s.svg())

s = S(580, 'Flowchart of starting a synchronous motor with a damper winding and pulling it into synchronism')
s.head('Starting a Synchronous Motor', A2)
s.box(250, 60, 300, 64, ['Three phase AC on stator', 'field rotates at Ns'], L, A, size=17)
s.ar(400, 124, 400, 150)
s.box(250, 152, 300, 64, ['Rotor at standstill', 'average torque = zero'], '#fef2f2', RED, size=17)
s.ar(400, 216, 400, 242)
s.box(250, 244, 300, 64, ['Damper winding starts it', 'as an induction motor'], L, A, size=17)
s.ar(400, 308, 400, 330)
s.dia(400, 380, 260, 96, ['Near Ns?'], '#ffffff', A2, size=18)
s.pl([(530, 380), (640, 380), (640, 276), (552, 276)], A2)
s.t(590, 370, 'No', 17, A2, 'bold')
s.ar(400, 428, 400, 452); s.t(420, 446, 'Yes', 17, A2, 'bold', 'start')
s.box(250, 454, 300, 64, ['Apply DC excitation', 'rotor pulls into step'], A, A2, '#ffffff', size=17)
s.t(400, 552, 'Runs at exactly Ns: load changes the load angle, not the speed', 17, A2, 'bold')
s.box(30, 152, 190, 92, ['Other ways', 'pony motor', 'or VFD'], '#ffffff', A, size=17)
s.ln(220, 198, 248, 198, A, 2, '6 4')
fig(slug, 'synchronous-motor-starting-damper-winding-flowchart',
    'synchronous motor starting flowchart using damper winding then DC excitation to pull into step',
    'Diagram by Instrumentation Blog showing why a synchronous motor is not self starting and how the damper winding and DC excitation bring it to synchronous speed.',
    'How to Start a Synchronous Motor', s.svg())

s = S(540, 'Synchronous speed chart Ns equals 120 times f divided by P for 2 to 8 poles at 50 and 60 Hz')
s.head('Synchronous Speed Ns = 120 × f ÷ P', A2)
s.box(150, 56, 500, 56, ['Example: 4 poles, 50 Hz: 120 × 50 ÷ 4 = 1500 rpm'], L, A, size=18)
rows = [(2, 3000, 3600), (4, 1500, 1800), (6, 1000, 1200), (8, 750, 900)]
x0, y0 = 160, 150
s.t(x0 - 60, y0 + 10, 'Poles', 18, A2, 'bold')
for i, (p, a50, a60) in enumerate(rows):
    y = y0 + 40 + i * 78
    s.t(x0 - 60, y + 30, str(p), 22, A2, 'bold')
    w50, w60 = a50 / 3600 * 470, a60 / 3600 * 470
    rect(s, x0, y, w50, 26, A, A2, 1.5, 3); s.t(x0 + w50 + 8, y + 20, f'{a50} rpm at 50 Hz', 17, A2, 'bold', 'start')
    rect(s, x0, y + 32, w60, 26, '#c4b5fd', A2, 1.5, 3); s.t(x0 + w60 + 8, y + 52, f'{a60} rpm at 60 Hz', 17, GREY, 'normal', 'start')
s.t(400, 520, 'Speed changes only with frequency or poles; a VFD changes the frequency', 17, GREY)
fig(slug, 'synchronous-motor-speed-poles-frequency-infographic',
    'synchronous motor speed chart for 2 to 8 poles at 50 Hz and 60 Hz',
    'Diagram by Instrumentation Blog of synchronous speed from Ns equals 120 f over P, with 4 poles at 50 Hz giving 1500 rpm.',
    'The Synchronous Speed Formula', s.svg())

# ================= 2. Temperature and pressure compensation =================
slug = 'temperature-and-pressure-compensation'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'

s = S(500, 'Gas flow loop with DP flow element, pressure and temperature transmitters feeding a flow computer')
s.head('Temperature and Pressure Compensated Gas Flow', A2)
rect(s, 30, 150, 740, 60, '#e0f2fe', '#1a2b4a', 2.5)
s.ar(60, 180, 160, 180, '#0369a1', 3); s.t(110, 172, 'gas', 17, '#0369a1', 'bold')
rect(s, 296, 136, 10, 88, '#1a2b4a', '#1a2b4a', 1)
s.t(301, 250, 'Orifice plate', 17, GREY)
# DP transmitter
s.ln(270, 150, 270, 110, A2, 2.5); s.ln(332, 150, 332, 110, A2, 2.5)
s.box(240, 64, 122, 46, ['FT  ΔP'], L, A, size=17)
inst(s, 480, 100, 'PT', A2); s.ln(480, 126, 480, 150, A2, 2.5)
inst(s, 600, 100, 'TT', A2); s.ln(600, 126, 600, 170, A2, 2.5); rect(s, 594, 150, 12, 36, A, A2, 1.5, 3)
s.t(470, 250, 'P₁ absolute', 17, A2, 'normal'); s.t(620, 250, 'T₁ in K', 17, A2, 'normal')
# flow computer
s.box(240, 300, 320, 90, ['Flow computer', 'ρ₁ = ρ₀ × (P₁ ÷ P₀) × (T₀ ÷ T₁)'], A, A2, '#ffffff', size=18)
s.pl([(240, 87), (180, 87), (180, 345), (238, 345)], A2, 2, True, '6 4')
s.pl([(480, 74), (480, 46), (720, 46), (720, 330), (562, 330)], A2, 2, True, '6 4')
s.pl([(600, 74), (600, 60), (700, 60), (700, 360), (562, 360)], A2, 2, True, '6 4')
s.ar(400, 390, 400, 420)
s.box(220, 422, 360, 56, ['Mass or standard flow, Nm³/h'], L, A, size=18)
fig(slug, 'temperature-and-pressure-compensation-flow-loop-diagram',
    'temperature and pressure compensation loop with DP, pressure and temperature transmitters and flow computer',
    'Diagram by Instrumentation Blog of a compensated gas flow loop: orifice DP, line pressure and temperature signals combined in a flow computer.',
    'Types of Instruments Requiring Temperature and Pressure Compensation', s.svg())

s = S(560, 'Flowchart of gas compensation: read signals, correct density, compute and total standard flow')
s.head('How the Flow Computer Compensates', A2)
steps = [['1 Read ΔP, P₁ and T₁', 'from transmitters'], ['2 Convert to absolute', 'MPa abs and kelvin'],
         ['3 Correct density', 'ρ₁ = ρ₀ × (P₁ ÷ P₀) × (T₀ ÷ T₁)'], ['4 Flow from DP', 'Q = k × √(ΔP ÷ ρ)'],
         ['5 Standard flow', 'Qc = Q × (ρ ÷ ρ₀)'], ['6 Totalize', 'Nm³ or Sm³ for reports']]
for i, st in enumerate(steps):
    col, row = i % 2, i // 2
    x = 60 + col * 370; y = 64 + row * 150
    s.box(x, y, 310, 84, st, L if i % 2 == 0 else '#ffffff', A, size=17)
s.ar(370, 106, 428, 106); s.pl([(585, 148), (585, 178), (215, 178), (215, 212)], A2)
s.ar(370, 256, 428, 256); s.pl([(585, 298), (585, 328), (215, 328), (215, 362)], A2)
s.ar(370, 406, 428, 406)
s.box(60, 478, 680, 56, ['Steam: density from steam tables, ρ = A × t + B or C × P + D'], '#fef9c3', '#a16207', size=17)
fig(slug, 'temperature-and-pressure-compensation-calculation-flowchart',
    'flowchart of gas density correction and compensated flow calculation in a flow computer',
    'Diagram by Instrumentation Blog of the six compensation steps from DP, pressure and temperature signals to totalized standard flow.',
    'Methods of Temperature and Pressure Compensation', s.svg())

s = S(500, 'Worked air density compensation example from 1.2 to about 1.61 kg per cubic metre')
s.head('Worked Example: Compressed Air Density', A2)
s.box(40, 60, 330, 120, ['Standard', 'P₀ = 0.1013 MPa', 'T₀ = 293.15 K', 'ρ₀ = 1.2 kg/m³'], L, A, size=18)
s.box(430, 60, 330, 120, ['Working', 'P₁ = 0.15 MPa abs', 'T₁ = 323.15 K', 'ρ₁ = ?'], '#ffffff', A, size=18)
s.ar(372, 120, 428, 120)
s.t(400, 222, 'ρ₁ = 1.2 × (0.15 ÷ 0.1013) × (293.15 ÷ 323.15)', 20, A2, 'bold')
# factor bars
bx = 230
for i, (lab, f, c, txt) in enumerate([('Pressure factor', 1.481, GREEN, '× 1.481 raises density'), ('Temperature factor', 0.907, RED, '× 0.907 lowers density')]):
    y = 260 + i * 56
    s.t(bx - 10, y + 22, lab, 17, A2, 'bold', 'end')
    rect(s, bx, y, f * 220, 32, c, c, 1, 4); s.t(bx + f * 220 + 10, y + 22, txt, 17, c, 'bold', 'start')
s.box(200, 390, 400, 70, ['ρ₁ ≈ 1.61 kg/m³'], A, A2, '#ffffff', size=24)
fig(slug, 'temperature-and-pressure-compensation-air-density-infographic',
    'worked example of air density correction from 1.2 to 1.61 kg per cubic metre',
    'Diagram by Instrumentation Blog of the article air example: 0.15 MPa abs and 323.15 K turn 1.2 kg/m³ into about 1.61 kg/m³.',
    'Application Examples', s.svg())

# ================= 3. Temperature measurement errors =================
slug = 'temperature-measurement-errors'
A, A2, L = '#ea580c', '#9a3412', '#fff7ed'

s = S(560, 'Thermowell installation in a pipe showing stem conduction, immersion, radiation, ambient and wiring error sources')
s.head('Where Temperature Measurement Errors Come From', A2)
rect(s, 40, 300, 720, 160, '#fde68a', '#1a2b4a', 3)
s.t(400, 440, 'Hot process fluid', 17, '#92400e', 'bold')
# thermowell
s.raw(f'<path d="M370 200 L370 380 Q385 400 400 380 L400 200" fill="#d1d5db" stroke="#1a2b4a" stroke-width="2.5"/>')
rect(s, 378, 330, 14, 40, RED, '#1a2b4a', 1.5, 3)
rect(s, 350, 160, 70, 40, '#9ca3af', '#1a2b4a', 2.5, 4)
# heat flow up the stem
s.ar(352, 360, 352, 220, RED, 2.5)
num(s, 330, 300, 1, A2)
s.t(100, 252, '1 Stem conduction: heat', 17, A2, 'normal', 'start'); s.t(100, 276, 'leaks out, reads low', 17, A2, 'normal', 'start')
# immersion
s.raw(f'<line x1="430" y1="300" x2="430" y2="384" stroke="{A2}" stroke-width="2" marker-start="url(#ah)" marker-end="url(#ah)"/>')
num(s, 456, 340, 2, A2)
# radiation
rect(s, 640, 150, 120, 60, '#fecaca', RED, 2.5, 6); s.t(700, 186, 'Hot surface', 17, RED, 'bold')
for d in (-14, 0, 14): s.ln(636, 180 + d, 432, 222 + d, RED, 2.5, '8 5')
num(s, 560, 250, 3, A2)
# wind
for y in (96, 120): s.ar(500, y, 580, y, '#0369a1', 2.5)
s.t(540, 82, 'wind', 17, '#0369a1', 'bold')
num(s, 612, 108, 4, A2)
# cable to transmitter
s.pl([(420, 180), (470, 180), (470, 150), (130, 150), (130, 120)], '#1a2b4a', 2.5, False)
s.box(60, 66, 150, 54, ['Transmitter'], L, A, size=17)
s.ln(150, 166, 320, 166, '#6b7280', 5)
s.t(235, 194, 'power cable', 17, GREY)
num(s, 260, 126, 5, A2)
leg = ['2 Short immersion', '3 Radiation from hot surfaces', '4 Cold air and wind', '5 Lead resistance and EMI']
for i, tx in enumerate(leg): s.t(60 if i % 2 == 0 else 430, 498 + (i // 2) * 30, tx, 17, A2, 'normal', 'start')
fig(slug, 'temperature-measurement-errors-thermowell-sources-diagram',
    'temperature measurement errors at a thermowell: stem conduction, immersion, radiation, wind and wiring',
    'Diagram by Instrumentation Blog of a thermowell in a hot pipe marking five error sources: stem conduction, immersion, radiation, ambient loss and wiring.',
    'Thermowell-Related Temperature Measurement Errors', s.svg())

s = S(600, 'Troubleshooting flowchart for a wrong temperature reading from sensor type to calibration')
s.head('Finding a Temperature Measurement Error', A2)
s.box(270, 56, 260, 56, ['Reading looks wrong'], A, A2, '#ffffff', size=18)
s.ar(400, 112, 400, 134)
s.dia(400, 180, 240, 88, ['Sensor type?'], '#ffffff', A2, size=18)
s.pl([(280, 180), (160, 180), (160, 222)], A2); s.t(220, 170, 'TC', 17, A2, 'bold')
s.pl([(520, 180), (640, 180), (640, 222)], A2); s.t(580, 170, 'RTD', 17, A2, 'bold')
s.box(40, 224, 240, 84, ['Check CJC, loose', 'terminals, shield', 'and cable route'], L, A, size=17)
s.box(520, 224, 240, 84, ['2 wire? Use 3 or 4', 'wire; check current', 'for self heating'], L, A, size=17)
s.pl([(160, 308), (160, 340), (398, 340)], A2, 2.5, False); s.pl([(640, 308), (640, 340), (402, 340)], A2, 2.5, False)
s.ar(400, 340, 400, 362)
s.box(220, 364, 360, 64, ['Immersion at least 10 to 15', 'sensor diameters or 1/3 pipe'], L, A, size=17)
s.ar(400, 428, 400, 448)
s.box(220, 450, 360, 56, ['Thermowell thin, tapered, clean?'], L, A, size=17)
s.ar(400, 506, 400, 524)
s.box(220, 526, 360, 56, ['Insulate, then calibrate'], A, A2, '#ffffff', size=18)
fig(slug, 'temperature-measurement-errors-troubleshooting-flowchart',
    'troubleshooting flowchart for thermocouple and RTD errors, immersion, thermowell and calibration',
    'Diagram by Instrumentation Blog of a field check for a wrong temperature reading: wiring by sensor type, immersion, thermowell condition, insulation and calibration.',
    'Practical Solutions to Reduce Temperature Measurement Errors', s.svg())

s = S(560, 'Infographic of common temperature errors and whether each makes the reading high, low or slow')
s.head('Which Way Does Each Error Push the Reading?', A2)
rows = [('Lead wire resistance, 2 wire RTD', 'Reads high', RED), ('RTD self heating', 'Reads high', RED),
        ('Direct sunlight on thermowell', 'Reads high', RED), ('Stem conduction, short immersion', 'Reads low', '#2563eb'),
        ('Tip near pipe wall', 'Reads low', '#2563eb'), ('Thick or coated thermowell', 'Lags, overshoot', '#7c3aed'),
        ('Wrong cold junction compensation', 'Shifted value', '#ca8a04')]
for i, (c, e, col) in enumerate(rows):
    y = 64 + i * 66
    rect(s, 40, y, 470, 54, L if i % 2 == 0 else '#ffffff', A, 2, 8); s.t(60, y + 34, c, 18, A2, 'normal', 'start')
    rect(s, 530, y, 230, 54, col, col, 2, 8); s.t(645, y + 34, e, 18, '#ffffff', 'bold')
fig(slug, 'temperature-measurement-errors-direction-infographic',
    'chart of temperature measurement errors that read high, read low, lag or shift',
    'Diagram by Instrumentation Blog grouping common temperature errors by effect: lead resistance and self heating read high, stem conduction reads low, thick wells lag.',
    'What Is a Temperature Measurement Error?', s.svg())

# ================= 4. Types of flow elements =================
slug = 'types-of-flow-elements'
A, A2, L = '#2563eb', '#1e3a8a', '#eff6ff'

s = S(520, 'Three flow element families: orifice plate with DP taps, turbine rotor and Coriolis tube')
s.head('Three Types of Flow Elements', A2)
for i, (title, sub, c) in enumerate([('Differential pressure', 'restriction, ΔP', '#2563eb'), ('Velocity', 'speed of fluid', '#0d9488'), ('Mass', 'mass effect', '#c2410c')]):
    x = 30 + i * 255
    rect(s, x, 60, 230, 400, '#ffffff', c, 2.5, 12)
    s.t(x + 115, 92, title, 19, c, 'bold'); s.t(x + 115, 118, sub, 17, GREY)
    if i < 2: rect(s, x + 15, 220, 200, 50, '#dbeafe', '#1a2b4a', 2)
# orifice
x = 30
rect(s, x + 110, 206, 10, 78, '#1a2b4a', '#1a2b4a', 1)
s.ln(x + 80, 220, x + 80, 170, '#1a2b4a', 2); s.ln(x + 150, 220, x + 150, 170, '#1a2b4a', 2)
s.box(x + 60, 140, 110, 32, ['DP cell'], '#ffffff', '#2563eb', size=17)
s.ar(x + 25, 245, x + 95, 245, '#2563eb', 2.5)
s.t(x + 115, 390, 'Orifice, venturi,', 17, A2); s.t(x + 115, 414, 'nozzle, pitot, V cone', 17, A2)
# turbine
x = 285
for k in range(5): s.ln(x + 95 + k * 10, 226, x + 105 + k * 10, 264, '#0d9488', 3)
s.ln(x + 90, 245, x + 150, 245, '#1a2b4a', 3)
s.ar(x + 25, 245, x + 85, 245, '#0d9488', 2.5)
s.box(x + 60, 150, 110, 32, ['pickup'], '#ffffff', '#0d9488', size=17); s.ln(x + 115, 182, x + 115, 220, '#1a2b4a', 2)
s.t(x + 115, 300, 'spinning rotor', 17, '#0d9488', 'bold')
s.t(x + 115, 390, 'Magnetic, ultrasonic,', 17, A2); s.t(x + 115, 414, 'turbine', 17, A2)
# coriolis: pipe in, U tube, pipe out
x = 540
rect(s, x + 15, 220, 60, 50, '#dbeafe', '#1a2b4a', 2); rect(s, x + 155, 220, 60, 50, '#dbeafe', '#1a2b4a', 2)
s.raw(f'<path d="M{x+75} 235 L{x+95} 235 L{x+95} 330 Q{x+95} 350 {x+115} 350 Q{x+135} 350 {x+135} 330 L{x+135} 235 L{x+155} 235" fill="none" stroke="#c2410c" stroke-width="5"/>')
s.raw(f'<path d="M{x+75} 255 L{x+80} 255 L{x+80} 330 Q{x+80} 366 {x+115} 366 Q{x+150} 366 {x+150} 330 L{x+150} 255 L{x+155} 255" fill="none" stroke="#c2410c" stroke-width="5"/>')
s.ar(x + 20, 245, x + 65, 245, '#c2410c', 2.5)
s.t(x + 115, 160, 'vibrating tube', 17, '#c2410c', 'bold'); s.t(x + 115, 184, 'twists with mass', 17, '#c2410c', 'bold')
s.t(x + 115, 400, 'Thermal mass,', 17, A2); s.t(x + 115, 424, 'Coriolis', 17, A2)
s.t(400, 494, 'Pick the family that suits the fluid before picking a meter model', 17, GREY)
fig(slug, 'types-of-flow-elements-three-families-diagram',
    'types of flow elements diagram: differential pressure, velocity and mass families with examples',
    'Diagram by Instrumentation Blog of the three flow element families: an orifice with DP cell, a turbine rotor with pickup and a Coriolis tube.',
    'The Three Categories of Flow Elements', s.svg())

s = S(600, 'Selection flowchart for choosing a flow element by fluid cleanliness, conductivity, accuracy and straight run')
s.head('Choosing a Flow Element', A2)
s.dia(220, 120, 280, 96, ['Clean fluid?'], '#ffffff', A2, size=18)
s.pl([(360, 120), (520, 120)], A2); s.t(440, 110, 'No', 17, A2, 'bold')
s.box(520, 84, 250, 72, ['Avoid orifice plate:', 'it fouls quickly'], '#fef2f2', RED, size=17)
s.ar(220, 168, 220, 196); s.t(240, 190, 'Yes', 17, A2, 'bold', 'start')
s.dia(220, 244, 280, 96, ['Conductive', 'liquid?'], '#ffffff', A2, size=18)
s.pl([(360, 244), (520, 244)], A2); s.t(440, 234, 'Yes', 17, A2, 'bold')
s.box(520, 208, 250, 72, ['Magnetic: no moving', 'parts, no loss'], L, A, size=17)
s.ar(220, 292, 220, 320); s.t(240, 314, 'No', 17, A2, 'bold', 'start')
s.dia(220, 368, 280, 96, ['Custody', 'transfer?'], '#ffffff', A2, size=18)
s.pl([(360, 368), (520, 368)], A2); s.t(440, 358, 'Yes', 17, A2, 'bold')
s.box(520, 332, 250, 72, ['Coriolis mass', 'element'], L, A, size=17)
s.ar(220, 416, 220, 444); s.t(240, 438, 'No', 17, A2, 'bold', 'start')
s.dia(220, 492, 280, 96, ['Short', 'straight run?'], '#ffffff', A2, size=18)
s.pl([(360, 492), (520, 492)], A2); s.t(440, 482, 'Yes', 17, A2, 'bold')
s.box(520, 456, 250, 72, ['V cone or', 'magnetic'], L, A, size=17)
s.pl([(220, 540), (220, 566), (380, 566)], A2); s.t(240, 560, 'No', 17, A2, 'bold', 'start')
s.box(382, 546, 388, 44, ['Orifice plate or venturi'], A, A2, '#ffffff', size=17)
fig(slug, 'types-of-flow-elements-selection-flowchart',
    'flow element selection flowchart by cleanliness, conductivity, custody transfer and straight run',
    'Diagram by Instrumentation Blog of a selection path through the flow element types, from fluid cleanliness and conductivity to accuracy and straight run.',
    'Choosing the Right Type of Flow Element for Your Application', s.svg())

s = S(580, 'Comparison chart of flow element accuracy and pressure loss')
s.head('Flow Elements at a Glance', A2)
s.t(40, 78, 'Element', 18, A2, 'bold', 'start'); s.t(300, 78, 'Typical accuracy', 18, A2, 'bold', 'start'); s.t(620, 78, 'Pressure loss', 18, A2, 'bold', 'start')
rows = [('Orifice plate', '1 to 2 %', 'High', RED), ('Venturi tube', 'about 1 %', 'Low', GREEN), ('V cone', 'about 0.5 %', 'Moderate', '#ca8a04'),
        ('Magnetic', '0.5 to 1 %', 'None', GREEN), ('Ultrasonic', 'about 1 %', 'None', GREEN), ('Turbine', '0.5 to 1 %', 'Moderate', '#ca8a04'),
        ('Thermal mass', '1 % full scale', 'Low', GREEN), ('Coriolis', '0.1 to 0.5 %', 'Moderate', '#ca8a04')]
for i, (e, acc, loss, c) in enumerate(rows):
    y = 94 + i * 56
    rect(s, 30, y, 740, 48, L if i % 2 == 0 else '#ffffff', '#bfdbfe', 1.5, 6)
    s.t(46, y + 31, e, 18, A2, 'bold', 'start'); s.t(300, y + 31, acc, 18, A2, 'normal', 'start')
    rect(s, 610, y + 8, 140, 32, c, c, 1, 16); s.t(680, y + 31, loss, 17, '#ffffff', 'bold')
s.t(400, 562, 'Figures vary by vendor, model and installation', 17, GREY)
fig(slug, 'types-of-flow-elements-accuracy-pressure-loss-infographic',
    'types of flow elements compared by typical accuracy and permanent pressure loss',
    'Diagram by Instrumentation Blog comparing eight flow elements by typical accuracy and pressure loss, from orifice plate to Coriolis.',
    'Comparing Flow Element Types at a Glance', s.svg())

# ================= 5. Venturi tube =================
slug = 'venturi-tube-flow-measurements'
A, A2, L = '#0891b2', '#164e63', '#ecfeff'

s = S(570, 'Venturi tube cross section with convergent inlet, throat, divergent diffuser, pressure taps and DP transmitter')
s.head('Venturi Tube Flow Measurement', A2)
top = [(30, 180), (180, 180), (330, 230), (420, 230), (680, 175), (770, 175)]
bot = [(x, 2 * 270 - y) for x, y in top]
s.raw('<polygon points="' + ' '.join(f'{x},{y}' for x, y in top + bot[::-1]) + '" fill="#cffafe" stroke="#1a2b4a" stroke-width="3"/>')
for x, l in ((105, 'Inlet'), (255, 'Convergent'), (375, 'Throat, fast'), (550, 'Divergent diffuser')): s.t(x, 395 if x != 375 else 340, l, 17, A2, 'bold')
s.ar(60, 270, 150, 270, A, 3); s.ar(345, 270, 410, 270, A, 4); s.ar(620, 270, 700, 270, A, 3)
s.t(105, 300, 'slow', 17, A2)
# taps
s.ln(110, 180, 110, 120, A2, 2.5); s.ln(375, 230, 375, 120, A2, 2.5)
s.box(170, 64, 150, 56, ['DP cell'], L, A, size=18)
s.pl([(110, 120), (110, 92), (168, 92)], A2, 2.5, False); s.pl([(375, 120), (375, 92), (322, 92)], A2, 2.5, False)
s.t(80, 150, 'P₁', 20, A2, 'bold'); s.t(400, 150, 'P₂', 20, A2, 'bold')
# pressure profile
x0, y0 = 30, 420
pts = [(30, 450), (180, 450), (330, 515), (420, 515), (680, 462), (770, 462)]
s.pl(pts, RED, 3, False)
s.t(30, 436, 'Pressure along the tube', 17, RED, 'bold', 'start')
s.t(560, 552, 'diffuser recovers pressure, low permanent loss', 17, RED, 'normal')
fig(slug, 'venturi-tube-flow-measurement-cross-section-diagram',
    'venturi tube flow measurement diagram with convergent section, throat, diffuser and DP taps',
    'Diagram by Instrumentation Blog of a venturi tube: velocity rises and pressure falls at the throat, the DP cell reads P1 minus P2, and the diffuser recovers pressure.',
    'Working Principle of Venturi Tube:', s.svg())

s = S(580, 'Flowchart of how a venturi tube turns a pressure drop into a flow rate')
s.head('From Pressure Drop to Flow Rate', A2)
st = [['Full pipe of fluid', 'enters the inlet'], ['Convergent section', 'velocity rises'], ['Bernoulli: pressure', 'falls at the throat'],
      ['DP sensor reads', 'ΔP = P₁ − P₂'], ['Flow = k × √ΔP', 'k from calibration'], ['Diffuser recovers', 'most of the pressure']]
for i, t_ in enumerate(st):
    col, row = i % 2, i // 2
    x = 70 + col * 360; y = 66 + row * 150
    s.box(x, y, 300, 80, t_, L if i not in (3, 4) else A, A, '#1a2b4a' if i not in (3, 4) else '#ffffff', size=18)
s.ar(370, 106, 428, 106); s.pl([(580, 146), (580, 176), (220, 176), (220, 214)], A2)
s.ar(370, 256, 428, 256); s.pl([(580, 296), (580, 326), (220, 326), (220, 364)], A2)
s.ar(370, 406, 428, 406)
s.box(70, 480, 660, 70, ['Square law: twice the flow gives four times the ΔP'], '#fef9c3', '#a16207', size=18)
fig(slug, 'venturi-tube-flow-measurement-working-flowchart',
    'flowchart of venturi tube working from velocity rise to differential pressure and flow',
    'Diagram by Instrumentation Blog of venturi tube working: velocity rises in the convergent section, pressure drops, and flow follows the square root of DP.',
    'Venturi Tube Flow Measurements', s.svg())

s = S(500, 'Three types of venturi tube: flanged, weld in and insertion, with how each is installed')
s.head('Three Types of Venturi Tube', A2)
for i, (t1, l1, l2, l3) in enumerate([('Flanged', 'bolted between', 'pipe flanges', 'convenient install'), ('Weld in', 'welded into', 'the pipeline', 'permanent'), ('Insertion', 'inserted through', 'a tap or valve', 'retrofit, temporary')]):
    x = 30 + i * 255
    rect(s, x, 60, 230, 390, L, A, 2.5, 12)
    s.t(x + 115, 96, t1, 22, A2, 'bold')
    # small sketch
    cxv = x + 115
    if i < 2:
        s.raw(f'<polygon points="{x+25},150 {x+80},150 {x+110},175 {x+125},175 {x+205},150 {x+205},250 {x+125},225 {x+110},225 {x+80},250 {x+25},250" fill="#cffafe" stroke="#1a2b4a" stroke-width="2.5"/>')
        if i == 0:
            for xx in (x + 25, x + 205): rect(s, xx - 6, 130, 12, 140, A2, A2, 1, 2)
        else:
            rect(s, x + 8, 160, 17, 80, '#e5e7eb', '#1a2b4a', 2); rect(s, x + 205, 160, 17, 80, '#e5e7eb', '#1a2b4a', 2)
            for xx in (x + 25, x + 205): s.ln(xx, 146, xx, 254, RED, 6)
            s.t(x + 115, 285, 'weld seams', 17, RED, 'bold')
    else:
        rect(s, x + 20, 170, 190, 60, '#e0f2fe', '#1a2b4a', 2.5)
        rect(s, cxv - 8, 120, 16, 74, '#cffafe', '#1a2b4a', 2.5, 4)
        s.raw(f'<polygon points="{cxv-50},184 {cxv-20},192 {cxv+10},192 {cxv+50},184 {cxv+50},216 {cxv+10},208 {cxv-20},208 {cxv-50},216" fill="#cffafe" stroke="#1a2b4a" stroke-width="2.5"/>')
        s.t(x + 115, 285, 'insert inside pipe', 17, A2, 'bold')
    for k, ln_ in enumerate((l1, l2, l3)): s.t(x + 115, 320 + k * 30, ln_, 18, A2, 'bold' if k == 2 else 'normal')
s.t(400, 482, 'Choose the type by how the meter will be installed', 17, GREY)
fig(slug, 'venturi-tube-flow-measurement-types-infographic',
    'flanged, weld in and insertion type venturi tubes compared by installation',
    'Diagram by Instrumentation Blog of the three venturi tube types: flanged for bolting, weld in for permanent lines and insertion for retrofits.',
    'Type of Venturi Tubes:', s.svg())

# ================= 6. VFD parameter configuration =================
slug = 'vfd-parameter-configuration'
A, A2, L = '#be123c', '#881337', '#fff1f2'

s = S(600, 'VFD output frequency ramp showing acceleration time, run at 50 Hz and deceleration time with trip risks')
s.head('VFD Ramp: Acceleration and Deceleration Time', A2)
x0, y0, xw, yh = 110, 380, 620, 260
s.ln(x0, y0, x0 + xw + 20, y0, '#1a2b4a', 2.5); s.ln(x0, y0, x0, y0 - yh - 20, '#1a2b4a', 2.5)
s.t(x0 - 12, y0 - yh + 6, '50 Hz', 17, A2, 'bold', 'end'); s.t(x0 - 12, y0 + 6, '0 Hz', 17, A2, 'bold', 'end')
s.t(x0 + xw + 10, y0 + 30, 'time', 17, GREY, 'normal', 'end')
s.ln(x0, y0 - yh, x0 + xw, y0 - yh, '#d1d5db', 1.5, '6 4')
s.pl([(x0, y0), (x0 + 180, y0 - yh), (x0 + 420, y0 - yh), (x0 + 600, y0)], A, 4, False)
s.raw(f'<line x1="{x0}" y1="{y0+40}" x2="{x0+180}" y2="{y0+40}" stroke="{A2}" stroke-width="2" marker-start="url(#ah)" marker-end="url(#ah)"/>')
s.raw(f'<line x1="{x0+420}" y1="{y0+40}" x2="{x0+600}" y2="{y0+40}" stroke="{A2}" stroke-width="2" marker-start="url(#ah)" marker-end="url(#ah)"/>')
s.t(x0 + 90, y0 + 70, 'Acc time', 18, A2, 'bold'); s.t(x0 + 510, y0 + 70, 'Dec time', 18, A2, 'bold')
s.t(x0 + 300, y0 - yh - 14, 'Run at set speed', 17, A2, 'bold')
s.box(x0 + 5, y0 + 92, 170, 70, ['Too short:', 'overcurrent OC'], L, A, size=17)
s.box(x0 + 425, y0 + 92, 170, 70, ['Too short:', 'overvoltage OV'], L, A, size=17)
s.t(400, 584, 'Ramp from 0 Hz to maximum and back, set by the Acc and Dec parameters', 17, GREY)
fig(slug, 'vfd-parameter-configuration-ramp-time-diagram',
    'VFD parameter configuration ramp diagram with acceleration time, run and deceleration time',
    'Diagram by Instrumentation Blog of a VFD frequency ramp: too short an acceleration time trips on overcurrent, too short a deceleration time on overvoltage.',
    'The 3 Parameters That Control Every VFD Start and Stop', s.svg())

s = S(600, 'Troubleshooting flowchart for VFD trips caused by wrong acceleration, deceleration and V/f settings')
s.head('Fixing VFD Trips from Wrong Parameters', A2)
rows = [('OC trip while', 'accelerating', 'Increase Acc time,', 'check V/f not too high'),
        ('OV trip while', 'stopping', 'Add 5 s to Dec time,', 'then braking resistor'),
        ('Motor hot', 'below 20 Hz', 'Forced cooling fan,', 'reduce V/f boost'),
        ('Stalls at', 'low speed', 'Add 5 to 10 %', 'voltage boost')]
for i, (a1, a2, b1, b2) in enumerate(rows):
    y = 66 + i * 130
    s.box(40, y, 220, 84, [a1, a2], A, A2, '#ffffff', size=18)
    s.ar(262, y + 42, 318, y + 42)
    s.box(320, y, 260, 84, [b1, b2], L, A, size=17)
    s.ar(582, y + 42, 628, y + 42)
    s.box(630, y + 12, 140, 60, ['Retest'], '#ffffff', A, size=17)
fig(slug, 'vfd-parameter-configuration-fault-fix-flowchart',
    'flowchart of VFD overcurrent, overvoltage, overheating and stall faults with parameter fixes',
    'Diagram by Instrumentation Blog matching four VFD faults to the parameter fix: longer ramps, braking resistor, forced cooling or voltage boost, then retest.',
    '4 Common VFD Faults Caused by Wrong Parameter Settings', s.svg())

s = S(560, 'Worked VFD example for a 7.5 kW pump with V/f line and ramp calculation')
s.head('Worked Example: 7.5 kW Pump at 400 V, 50 Hz', A2)
# V/f line chart
x0, y0, w, h = 90, 420, 300, 300
s.ln(x0, y0, x0 + w + 20, y0, '#1a2b4a', 2.5); s.ln(x0, y0, x0, y0 - h - 10, '#1a2b4a', 2.5)
s.pl([(x0, y0), (x0 + 250, y0 - 250), (x0 + 300, y0 - 250)], A, 4, False)
for f, v in ((10, 80), (25, 200), (50, 400)):
    px, py = x0 + f * 5, y0 - v * 250 / 400
    dot(s, px, py, A2, 6); s.ln(px, py, px, y0, '#9ca3af', 1.5, '4 4')
    s.t(px, y0 + 24, f'{f}', 17, A2, 'bold')
    s.t(px - 10, py - 12, f'{v} V', 17, A2, 'bold', 'end')
s.t(x0 + 300, y0 + 24, 'Hz', 17, GREY)
s.t(x0 + 150, y0 + 52, 'V/f = 400 ÷ 50 = 8 V/Hz', 18, A2, 'bold')
s.t(x0 + 300, y0 - 228, 'capped', 17, GREY, 'normal', 'end')
# calc steps
steps = [['ω = 1450 × 2π ÷ 60', '= 151.8 rad/s'], ['Tr = 7500 ÷ 151.8', '= 49.4 Nm'], ['Tacc = 1.5 × 49.4', '= 74.1 Nm'],
         ['t min = 0.08 × 151.8 ÷ 74.1', '= 0.16 s'], ['Set Acc 10 s, Dec 8 s', 'pump, low inertia']]
for i, st in enumerate(steps):
    y = 64 + i * 92
    s.box(450, y, 320, 78, st, L if i < 4 else A, A, '#1a2b4a' if i < 4 else '#ffffff', size=17)
fig(slug, 'vfd-parameter-configuration-worked-example-infographic',
    'worked VFD example for a 7.5 kW pump: 8 V/Hz line and ramp time calculation',
    'Diagram by Instrumentation Blog of the 7.5 kW pump example: 8 V/Hz gives 200 V at 25 Hz, rated torque 49.4 Nm and an acceleration time of 10 s.',
    'Worked Example: 7.5 kW Pump, 400 V, 50 Hz', s.svg())

# ================= 7. Voltage follower =================
slug = 'voltage-follower-unity-gain-buffer-explained'
A, A2, L = '#16a34a', '#14532d', '#f0fdf4'

def opamp(s, x, y, c):
    s.raw(f'<polygon points="{x},{y-80} {x},{y+80} {x+150},{y}" fill="{L}" stroke="{c}" stroke-width="3"/>')
    s.t(x + 18, y - 34, '−', 24, c, 'bold'); s.t(x + 18, y + 48, '+', 24, c, 'bold')

s = S(480, 'Voltage follower circuit with op amp output tied to the inverting input, source and load')
s.head('Voltage Follower Circuit', A2)
opamp(s, 300, 250, A2)
# source
circ(s, 90, 330, 30, '#ffffff', A2, 2.5); s.t(90, 338, 'Vin', 17, A2, 'bold')
s.ln(90, 300, 90, 290, A2, 2.5)
rect(s, 130, 278, 70, 24, '#ffffff', A2, 2.5, 3); s.t(165, 270, 'Rs', 17, A2, 'bold')
s.pl([(90, 290), (130, 290)], A2, 2.5, False); s.pl([(200, 290), (300, 290)], A2, 2.5, False)
s.pl([(90, 360), (90, 420)], A2, 2.5, False)
# output and feedback
s.pl([(450, 250), (600, 250)], A2, 2.5, False); dot(s, 520, 250, A2)
s.pl([(520, 250), (520, 120), (250, 120), (250, 210), (300, 210)], A, 3, False)
s.t(385, 108, 'direct feedback, no resistors', 17, A, 'bold')
rect(s, 588, 260, 24, 100, '#ffffff', A2, 2.5, 3); s.t(625, 316, 'RL', 17, A2, 'bold', 'start')
s.ln(600, 250, 600, 260, A2, 2.5); s.ln(600, 360, 600, 420, A2, 2.5)
s.ln(60, 420, 640, 420, A2, 2.5); s.t(700, 426, 'ground', 17, GREY)
s.t(640, 240, 'Vout = Vin', 18, A2, 'bold', 'start')
s.t(220, 460, 'Input: near infinite impedance', 17, A2); s.t(590, 460, 'Output: near zero impedance', 17, A2)
fig(slug, 'voltage-follower-op-amp-circuit-diagram',
    'voltage follower op amp circuit with output fed back to the inverting input',
    'Diagram by Instrumentation Blog of a voltage follower: the source drives the non inverting input and the output connects straight back to the inverting input.',
    'Voltage Follower Working Principle', s.svg())

s = S(580, 'Flowchart for deciding when to add a voltage follower buffer and what to check')
s.head('When to Use a Unity Gain Buffer', A2)
s.dia(400, 110, 360, 100, ['Source impedance high', 'next to the load?'], '#ffffff', A2, size=17)
s.pl([(580, 110), (690, 110), (690, 150)], A2); s.t(635, 100, 'No', 17, A2, 'bold')
s.box(610, 152, 160, 60, ['No buffer'], '#ffffff', A, size=17)
s.ar(400, 160, 400, 186); s.t(420, 180, 'Yes', 17, A2, 'bold', 'start')
s.box(250, 188, 300, 56, ['Add voltage follower'], A, A2, '#ffffff', size=18)
s.ln(400, 244, 400, 260, A2, 2.5); s.ln(210, 260, 590, 260, A2, 2.5); s.ar(210, 260, 210, 278); s.ar(590, 260, 590, 278)
checks = [['Output current', 'enough for load?'], ['Capacitive load:', 'small series resistor'], ['Bandwidth above', 'signal frequency?'], ['Decoupling cap', 'at supply pins']]
for i, c in enumerate(checks):
    x = 40 + (i % 2) * 380; y = 280 + (i // 2) * 120
    s.box(x, y, 340, 90, c, L, A, size=17)
s.t(400, 540, 'Real op amps still add a small offset and gain error', 17, GREY)
fig(slug, 'voltage-follower-buffer-selection-flowchart',
    'flowchart for using a unity gain buffer and checking current, stability, bandwidth and decoupling',
    'Diagram by Instrumentation Blog of when to add a voltage follower and the checks after it: output current, capacitive load, bandwidth and supply decoupling.',
    'Common Mistakes When Using a Buffer', s.svg())

s = S(420, 'Loading error example: 2.5 V source with 10 kilohm source and 1 kilohm load, with and without buffer')
s.head('Loading Error With and Without a Buffer', A2)
s.box(40, 64, 340, 190, ['Without buffer', 'Rs = 10 kΩ, RL = 1 kΩ', 'V load = 2.5 × 1 ÷ 11', '= 0.23 V', 'Loss = 10 ÷ 11 = 90.91 %'], '#fef2f2', RED, size=18)
s.box(420, 64, 340, 190, ['With voltage follower', 'Source sees almost no load', 'Gain = Vout ÷ Vin = 1', '2.5 V in', 'gives 2.5 V out'], L, A, size=18)
for i, (lab, v, c) in enumerate([('Without', 0.23, RED), ('With', 2.5, A)]):
    y = 290 + i * 52
    s.t(140, y + 22, lab, 18, c, 'bold', 'end')
    rect(s, 160, y, max(v / 2.5 * 480, 8), 32, c, c, 1, 4); s.t(160 + max(v / 2.5 * 480, 8) + 10, y + 23, f'{v} V', 18, c, 'bold', 'start')
fig(slug, 'voltage-follower-loading-error-infographic',
    'loading error example showing 90.91 percent loss without a voltage follower',
    'Diagram by Instrumentation Blog of loading error: a 10 kilohm source into 1 kilohm loses 90.91 percent, while a voltage follower passes 2.5 V unchanged.',
    'Loading Error Calculator', s.svg())

# ================= 8. Safety relay =================
slug = 'what-is-a-safety-relay'
A, A2, L = '#ca8a04', '#713f12', '#fefce8'

s = S(580, 'Safety relay wiring with 24 VDC supply, dual channel emergency stop, two contactors and feedback loop')
s.head('Safety Relay Wiring Example', A2)
rect(s, 260, 70, 280, 300, '#fde047', A2, 3, 10)
s.t(400, 104, 'Safety relay', 20, A2, 'bold')
terms = {'A1': (290, 140), 'A2': (290, 180), 'S11': (290, 240), 'S12': (290, 280), 'S14': (290, 320),
         '13': (510, 140), '14': (510, 180), '23': (510, 240), '24': (510, 280), 'S21': (510, 340)}
for k, (x, y) in terms.items():
    circ(s, x, y, 7, '#ffffff', A2, 2); s.t(x + (18 if x < 400 else -18), y + 6, k, 17, A2, 'bold', 'start' if x < 400 else 'end')
# supply
s.box(40, 130, 130, 60, ['24 VDC'], L, A, size=18)
s.pl([(170, 145), (283, 140)], A2, 2.5, False); s.pl([(170, 175), (283, 180)], A2, 2.5, False)
# estop
s.box(40, 236, 140, 96, ['E stop', '2 NC contacts'], '#fee2e2', RED, size=17)
s.pl([(180, 250), (240, 250), (240, 240), (283, 240)], RED, 2.5, False)
s.pl([(180, 284), (283, 280)], RED, 2.5, False); s.pl([(180, 318), (283, 320)], RED, 2.5, False)
# contactors
s.box(610, 110, 150, 56, ['K1'], L, A, size=18); s.box(610, 220, 150, 56, ['K2'], L, A, size=18)
s.pl([(517, 140), (608, 138)], A2, 2.5, False); s.pl([(517, 240), (608, 248)], A2, 2.5, False)
s.ln(517, 180, 560, 180, A2, 2.5); s.ln(517, 280, 560, 280, A2, 2.5); s.ln(560, 180, 560, 400, A2, 2.5); s.ln(560, 280, 560, 280, A2, 2.5)
s.t(560, 420, '+24 V', 17, A2, 'bold')
# motor
s.box(610, 330, 150, 56, ['Motor'], '#ffffff', A2, size=18)
s.ln(685, 166, 685, 220, '#6b7280', 4, '8 4'); s.ln(685, 276, 685, 330, '#6b7280', 4, '8 4')
# feedback loop
s.pl([(760, 150), (785, 150), (785, 470), (430, 470), (430, 440)], GREEN, 2.5, False)
s.box(340, 400, 180, 40, ['Reset'], '#ffffff', GREEN, size=17)
s.pl([(430, 400), (430, 380), (503, 380), (503, 347)], GREEN, 2.5, False)
s.ln(760, 260, 785, 260, GREEN, 2.5)
s.t(610, 500, 'Feedback: NC aux of K1 and K2 in series', 17, GREEN, 'bold')
s.t(400, 548, 'Two contactors in series: one welded contact still cannot keep the motor running', 17, GREY)
fig(slug, 'safety-relay-wiring-estop-contactor-diagram',
    'safety relay wiring diagram with dual channel emergency stop, two contactors and feedback loop',
    'Diagram by Instrumentation Blog of a safety relay wiring: 24 VDC on A1 and A2, a two contact E stop on S11, S12 and S14, contactors K1 and K2 with feedback.',
    'An Example Safety Relay Wiring Diagram', s.svg())

s = S(600, 'Safety relay fault detection flowchart from monitoring inputs to safe state and monitored reset')
s.head('How a Safety Relay Catches Faults', A2)
s.box(260, 56, 280, 56, ['Monitor inputs and wiring'], L, A, size=18)
s.ar(400, 112, 400, 134)
s.dia(400, 184, 320, 96, ['E stop pressed or', 'wire broken?'], '#ffffff', A2, size=17)
s.pl([(560, 184), (650, 184), (650, 226)], A2); s.t(600, 174, 'Yes', 17, A2, 'bold')
s.box(560, 228, 200, 70, ['Outputs open:', 'safe state'], RED, RED, '#ffffff', size=17)
s.ar(400, 232, 400, 256); s.t(420, 250, 'No', 17, A2, 'bold', 'start')
s.dia(400, 306, 320, 96, ['Both channels switch', 'within time window?'], '#ffffff', A2, size=17)
s.pl([(240, 306), (140, 306), (140, 350)], A2); s.t(190, 296, 'No', 17, A2, 'bold')
s.box(40, 352, 200, 70, ['Fault: no', 'automatic reset'], '#fee2e2', RED, size=17)
s.ar(400, 354, 400, 378); s.t(420, 372, 'Yes', 17, A2, 'bold', 'start')
s.dia(400, 428, 320, 96, ['Feedback loop', 'closed?'], '#ffffff', A2, size=17)
s.pl([(560, 428), (650, 428), (650, 470)], A2); s.t(600, 418, 'No', 17, A2, 'bold')
s.box(560, 472, 200, 70, ['Welded contact:', 'reset blocked'], '#fee2e2', RED, size=17)
s.ar(400, 476, 400, 500); s.t(420, 494, 'Yes', 17, A2, 'bold', 'start')
s.box(250, 502, 300, 64, ['Reset allowed,', 'outputs close'], A, A2, '#ffffff', size=17)
fig(slug, 'safety-relay-fault-detection-flowchart',
    'safety relay fault detection flowchart for E stop, wire break, timing and welded contacts',
    'Diagram by Instrumentation Blog of safety relay logic: wire breaks and E stop open the outputs, channel timing and the feedback loop block an unsafe reset.',
    'Fault Detection in a Safety Relay', s.svg())

s = S(560, 'Safety relay versus normal relay comparison with force guided contact illustration')
s.head('Safety Relay vs Normal Relay', A2)
s.t(340, 82, 'Safety relay', 20, A2, 'bold'); s.t(630, 82, 'Normal relay', 20, GREY, 'bold')
rows = [('Purpose', 'Safety functions', 'General switching'), ('Contacts', 'Force guided', 'Standard, common C'),
        ('Fault detection', 'Welded contacts found', 'None built in'), ('Colour', 'Usually yellow', 'No standard'),
        ('Certified', 'For safety use', 'Not for safety'), ('Cost', 'Higher', 'Lower')]
for i, (p_, a, b) in enumerate(rows):
    y = 98 + i * 58
    rect(s, 20, y, 760, 50, L if i % 2 == 0 else '#ffffff', '#fde68a', 1.5, 6)
    s.t(36, y + 32, p_, 18, A2, 'bold', 'start'); s.t(340, y + 32, a, 18, A2); s.t(630, y + 32, b, 18, GREY)
s.box(20, 460, 760, 80, ['Force guided: if an NO contact welds shut,', 'the linked NC contact cannot close, so the relay sees the fault'], A, A2, '#ffffff', size=17)
fig(slug, 'safety-relay-vs-normal-relay-infographic',
    'safety relay vs normal relay comparison: force guided contacts, fault detection, colour and cost',
    'Diagram by Instrumentation Blog comparing a safety relay with a normal relay on purpose, force guided contacts, fault detection, certification and cost.',
    'Safety Relay vs Normal Relay', s.svg())

# ================= 9. Galvanic isolation =================
slug = 'what-is-galvanic-isolation'
A, A2, L = '#4f46e5', '#312e81', '#eef2ff'

s = S(540, 'Galvanic isolation with an optocoupler between a 24 V field transmitter and a PLC input, two separate grounds')
s.head('How Galvanic Isolation Works', A2)
s.box(30, 150, 200, 120, ['Field side', '24 V transmitter', 'ground 1'], L, A, size=17)
s.box(570, 150, 200, 120, ['PLC side', 'input module', 'ground 2'], L, A, size=17)
# barrier
rect(s, 300, 110, 200, 220, '#ffffff', A2, 2.5, 8)
s.ln(400, 100, 400, 350, RED, 4, '10 6')
s.t(400, 380, 'isolation barrier', 18, RED, 'bold')
# LED
s.raw('<polygon points="330,195 360,210 330,225" fill="#fde047" stroke="#1a2b4a" stroke-width="2"/>'); s.ln(360, 195, 360, 225, '#1a2b4a', 2.5)
for d in (-8, 8): s.ar(366, 210 + d, 420, 210 + d, '#ca8a04', 2)
# phototransistor
circ(s, 450, 210, 20, '#ffffff', '#1a2b4a', 2.5); s.ln(442, 198, 442, 222, '#1a2b4a', 3)
s.t(345, 262, 'LED', 17, A2); s.t(450, 262, 'photo', 17, A2); s.t(450, 284, 'transistor', 17, A2)
s.ar(232, 210, 326, 210, A2, 2.5); s.ar(472, 210, 568, 210, A2, 2.5)
s.t(264, 196, 'signal', 17, A2); s.t(536, 196, 'signal', 17, A2)
# surge
s.box(30, 420, 300, 70, ['Surge or ground', 'potential difference'], '#fee2e2', RED, size=17)
s.pl([(330, 455), (390, 455)], RED, 3)
s.raw(f'<line x1="378" y1="440" x2="402" y2="470" stroke="{RED}" stroke-width="4"/><line x1="402" y1="440" x2="378" y2="470" stroke="{RED}" stroke-width="4"/>')
s.box(440, 420, 330, 70, ['Blocked: no conductive', 'path to the PLC'], '#dcfce7', GREEN, size=17)
s.t(400, 524, 'Light carries the signal across; current cannot cross', 17, GREY)
fig(slug, 'galvanic-isolation-optocoupler-barrier-diagram',
    'galvanic isolation diagram with optocoupler barrier between field transmitter and PLC input',
    'Diagram by Instrumentation Blog of galvanic isolation: an optocoupler LED and phototransistor carry the signal across a barrier between two separate grounds.',
    'How Does Galvanic Isolation Work?', s.svg())

s = S(560, 'Flowchart for choosing a galvanic isolation method: transformer, relay, capacitive, magnetic or optical')
s.head('Choosing a Galvanic Isolation Method', A2)
qs = [(['Need to transfer', 'power?'], ['Transformer', 'no DC'], 110), (['Switch AC or DC', 'loads, slow?'], ['Relay', 'wears over time'], 220),
      (['Fast data link?', 'USB, CAN, Ethernet'], ['Capacitive or', 'magnetic isolator'], 330), (['Digital I/O,', 'low cost?'], ['Optical', 'optocoupler'], 440)]
for i, (q, r, y) in enumerate(qs):
    s.dia(220, y, 300, 96, q, '#ffffff', A2, size=17)
    s.pl([(370, y), (500, y)], A2); s.t(435, y - 10, 'Yes', 17, A2, 'bold')
    s.box(502, y - 36, 260, 72, r, L if i % 2 == 0 else '#ffffff', A, size=17)
    if i < 3:
        s.ar(220, y + 48, 220, y + 62); s.t(240, y + 62, 'No', 17, A2, 'bold', 'start')
s.t(400, 530, 'Then pick an isolation voltage rating above the system voltage', 17, GREY)
fig(slug, 'galvanic-isolation-method-selection-flowchart',
    'flowchart for choosing transformer, relay, capacitive, magnetic or optical galvanic isolation',
    'Diagram by Instrumentation Blog of choosing an isolation method by need: power transfer, load switching, fast data links or low cost digital inputs.',
    '5 Types of Galvanic Isolation Every Engineer Should Know', s.svg())

s = S(500, 'Isolation voltage rating factors: basic 1.5 times, reinforced 2 times, medical 3 times the system voltage')
s.head('Isolation Voltage Safety Margin', A2)
s.t(400, 82, 'Minimum rating = maximum system voltage × factor', 20, A2, 'bold')
s.t(400, 112, 'Example: 400 V maximum system voltage', 18, GREY)
rows = [('Basic isolation', '1.5 ×', 600), ('Reinforced isolation', '2 ×', 800), ('Medical, patient contact', '3 ×', 1200)]
for i, (lab, f, v) in enumerate(rows):
    y = 150 + i * 96
    s.t(40, y + 22, lab, 18, A2, 'bold', 'start'); s.t(40, y + 48, f'factor {f}', 17, GREY, 'normal', 'start')
    w = v / 1200 * 370
    rect(s, 300, y + 6, w, 44, A if i < 2 else A2, A2, 1, 6); s.t(300 + w + 10, y + 36, f'{v} V', 20, A2, 'bold', 'start')
s.box(40, 440, 720, 48, ['Choose a device rated higher than the voltage it will ever see'], L, A, size=17)
fig(slug, 'galvanic-isolation-voltage-rating-infographic',
    'galvanic isolation voltage rating chart with basic, reinforced and medical safety factors',
    'Diagram by Instrumentation Blog of the isolation voltage rule: system voltage times 1.5, 2 or 3, so 400 V needs 600, 800 or 1200 V.',
    'Isolation Voltage Safety Margin Calculator', s.svg())

# ================= 10. MMSCFD =================
slug = 'what-is-mmscfd-natural-gas-flow-rate'
A, A2, L = '#b45309', '#78350f', '#fffbeb'

s = S(500, 'Natural gas metering run with meter, pressure and temperature transmitters and flow computer giving MMSCFD')
s.head('How MMSCFD Is Measured', A2)
rect(s, 30, 140, 740, 56, '#fef3c7', '#1a2b4a', 2.5)
s.ar(50, 168, 140, 168, A, 3); s.t(95, 160, 'gas', 17, A2, 'bold')
s.box(220, 126, 170, 84, ['Meter', 'orifice, turbine', 'or ultrasonic'], '#ffffff', A2, size=17)
inst(s, 500, 96, 'PT', A2); s.ln(500, 122, 500, 140, A2, 2.5)
inst(s, 630, 96, 'TT', A2); s.ln(630, 122, 630, 156, A2, 2.5)
s.box(220, 290, 360, 100, ['Flow computer', 'PV = nRT corrects to', '14.7 psia and 60°F'], A, A2, '#ffffff', size=18)
s.pl([(305, 212), (305, 288)], A2, 2, True, '6 4')
s.pl([(500, 70), (500, 52), (720, 52), (720, 320), (582, 320)], A2, 2, True, '6 4')
s.pl([(630, 70), (630, 62), (700, 62), (700, 360), (582, 360)], A2, 2, True, '6 4')
s.ar(400, 390, 400, 418)
s.box(250, 420, 300, 56, ['Flow in MMSCFD'], L, A, size=20)
fig(slug, 'mmscfd-gas-metering-flow-computer-diagram',
    'MMSCFD gas metering run with meter, pressure and temperature transmitters and flow computer',
    'Diagram by Instrumentation Blog of a gas metering run: the meter, pressure and temperature feed a flow computer that corrects volume to 14.7 psia and 60°F.',
    'How MMSCFD Is Actually Measured', s.svg())

s = S(560, 'Flowchart converting 50 MMSCFD into cubic metres, BOE and BTU per day')
s.head('Converting MMSCFD: 50 MMSCFD Example', A2)
s.box(270, 56, 260, 60, ['50 MMSCFD'], A, A2, '#ffffff', size=22)
s.ln(400, 116, 400, 140, A2, 2.5); s.ln(130, 140, 670, 140, A2, 2.5)
for x in (130, 400, 670): s.ar(x, 140, x, 166)
s.box(30, 168, 200, 90, ['× 28,300', 'm³ per MMSCFD'], L, A, size=17)
s.box(300, 168, 200, 90, ['× 166.7', 'BOE per MMSCFD'], L, A, size=17)
s.box(570, 168, 200, 90, ['× 1.03 billion', 'BTU per MMSCFD'], L, A, size=17)
for x in (130, 400, 670): s.ar(x, 258, x, 288)
s.box(30, 290, 200, 80, ['1,415,000', 'm³ per day'], '#ffffff', A2, size=18)
s.box(300, 290, 200, 80, ['8,335', 'BOE per day'], '#ffffff', A2, size=18)
s.box(570, 290, 200, 80, ['51.5 billion', 'BTU per day'], '#ffffff', A2, size=18)
s.box(30, 410, 740, 110, ['Per hour: 1 MMSCFD = 1,000,000 SCF ÷ 24 h', 'about 41,667 SCF per hour', '1 SCF is about 0.0283 m³ and about 1,030 BTU'], L, A, size=18)
fig(slug, 'mmscfd-unit-conversion-flowchart',
    'MMSCFD conversion flowchart from 50 MMSCFD to cubic metres, BOE and BTU per day',
    'Diagram by Instrumentation Blog converting 50 MMSCFD to 1,415,000 m³, 8,335 BOE and 51.5 billion BTU per day, using the article conversion factors.',
    'Converting MMSCFD to Other Units', s.svg())

s = S(520, 'Scale of natural gas flow in MMSCFD from a home to a major pipeline on a log scale')
s.head('MMSCFD in Perspective', A2)
items = [('A single home', 0.0002, 'about 200 SCF per day'), ('Productive gas well', 50, '1 to 50 MMSCFD'),
         ('Processing plant', 500, 'about 500 MMSCFD'), ('World scale LNG plant', 1000, '1,000+ MMSCFD'), ('Major pipeline', 2000, 'about 2,000 MMSCFD')]
lo, hi = math.log10(0.0001), math.log10(2000)
for i, (lab, v, txt) in enumerate(items):
    y = 80 + i * 78
    s.t(40, y + 22, lab, 18, A2, 'bold', 'start')
    w = 20 + (math.log10(v) - lo) / (hi - lo) * 400
    rect(s, 300, y + 2, w, 30, A, A2, 1, 4)
    s.t(300, y + 56, txt, 17, GREY, 'normal', 'start')
s.t(400, 492, 'Log scale bars, so a home and a pipeline fit on one chart', 17, GREY)
fig(slug, 'mmscfd-scale-perspective-infographic',
    'MMSCFD scale chart from a single home to a gas well, plant and pipeline',
    'Diagram by Instrumentation Blog of natural gas flow scale: about 200 SCF a day for a home up to about 2,000 MMSCFD for a major pipeline.',
    'Putting the Scale in Perspective', s.svg())

if __name__ == '__main__': main()
