import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'

def dot(s, x, y, c='#1a2b4a', r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke='#1a2b4a', sw=2.5, rx=0, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def circ(s, x, y, r, fill='#ffffff', stroke='#1a2b4a', sw=2.5):
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def card(s, x, y, w, h, big, lines, c, fill='#ffffff', bsize=26):
    rect(s, x, y, w, h, fill, c, 2.5, 10)
    s.t(x + w / 2, y + 38, big, bsize, c, 'bold')
    for i, ln in enumerate(lines): s.t(x + w / 2, y + 68 + i * 23, ln, 17, '#1a2b4a')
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

# ================= 1. Flow meter K factor =================
slug = 'flow-meter-k-factor-calculations'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

s = S(460, 'Turbine flow meter K factor diagram: rotor, magnetic pickup coil, pulse signal and totalizer dividing pulses by K')
s.head('Flow Meter K Factor: Turbine Pulses to Flow Rate', A2)
rect(s, 30, 170, 300, 70, L, A2, 2.5)
s.t(82, 198, 'Flow', 17, A2, 'bold')
s.ar(45, 218, 125, 218, A2, 3)
for ang in range(0, 360, 60):
    a = math.radians(ang + 30)
    s.ln(180, 205, 180 + 28 * math.cos(a), 205 + 28 * math.sin(a), A, 6)
circ(s, 180, 205, 10, '#ffffff', A2, 2.5)
rect(s, 160, 118, 40, 52, '#ffffff', A2, 2.5, 4)
for yy in (128, 138, 148, 158): s.ln(164, yy, 196, yy, A, 2)
s.t(180, 100, 'Magnetic pickup coil', 17, A2, 'bold')
s.t(180, 270, 'Turbine rotor', 17, A2, 'bold')
s.t(180, 298, 'Linear over about 15:1 turndown', 17, GREY)
s.ln(200, 144, 360, 144, A2, 2.5)
rect(s, 360, 90, 180, 110, '#ffffff', A2, 2.5, 8)
s.t(450, 116, 'Pulse signal', 17, A2, 'bold')
pts = []
x = 378
for i in range(6):
    pts += [(x, 182), (x, 140), (x + 12, 140), (x + 12, 182), (x + 24, 182)]
    x += 24
s.pl(pts, A, 2.5, False)
s.ar(540, 144, 578, 144, A2, 3)
s.box(580, 85, 190, 120, ['Totalizer', 'divides the', 'pulses by K'], L, A2, size=17)
rect(s, 30, 325, 740, 115, L, A, 2.5, 10)
s.t(400, 357, 'K factor = total pulses ÷ volume passed', 20, A2, 'bold')
s.t(400, 389, 'Certificate example: 200 pulses per US gallon or 150 pulses per liter', 17, '#1a2b4a')
s.t(400, 419, 'Flow rate = pulse frequency ÷ K factor', 17, '#1a2b4a', 'bold')
fig(slug, 'flow-meter-k-factor-turbine-pulse-diagram',
    'Turbine flow meter diagram showing rotor, pickup coil and pulses divided by the K factor',
    'Diagram by Instrumentation Blog of a turbine flow meter where the magnetic pickup coil sends pulses that the totalizer divides by the K factor to give flow.',
    'What Is a Flow Meter K-Factor?', s.svg())

s = S(520, 'Flow meter K factor calculation flowchart for rate and totalizer from 210 pulses per US gallon')
s.head('Flow Meter K Factor Calculation From a Pulse Signal', A2)
s.box(170, 60, 460, 56, ['Meter K factor = 210 pulses per US gallon'], L, A2, size=18)
s.pl([(400, 116), (400, 132), (210, 132), (210, 148)], A2, 2.5)
s.pl([(400, 132), (595, 132), (595, 148)], A2, 2.5)
s.box(40, 150, 340, 50, ['Rate meter display'], A, A, '#ffffff', size=18)
s.box(420, 150, 350, 50, ['Totalizer'], A, A, '#ffffff', size=18)
s.ln(60, 200, 60, 355, A2, 2.5)
s.ar(60, 260, 78, 260, A2, 2.5); s.ar(60, 355, 78, 355, A2, 2.5)
s.box(80, 225, 300, 70, ['Gallons per second', 'Rate K = 210 ÷ 1 = 210'], '#ffffff', A2, size=17)
s.box(80, 320, 300, 70, ['Gallons per minute', 'Rate K = 210 ÷ 60 = 3.5'], '#ffffff', A2, size=17)
s.ln(440, 200, 440, 355, A2, 2.5)
s.ar(440, 260, 458, 260, A2, 2.5); s.ar(440, 355, 458, 355, A2, 2.5)
s.box(460, 225, 310, 70, ['Whole gallons', 'Totalizer K = 210'], '#ffffff', A2, size=17)
s.box(460, 320, 310, 70, ['Tenths of a gallon', 'Totalizer K = 210 ÷ 10 = 21'], '#ffffff', A2, size=17)
rect(s, 30, 415, 740, 90, L, A, 2.5, 10)
s.t(400, 448, 'Rate K factor = pulses per unit volume ÷ seconds per time unit', 18, A2, 'bold')
s.t(400, 482, 'Totalizing in tenths: each pulse must represent a smaller unit', 17, '#1a2b4a')
fig(slug, 'flow-meter-k-factor-pulse-calculation-flowchart',
    'Flow meter K factor calculation flowchart for rate and totalizer from 210 pulses per gallon',
    'Diagram by Instrumentation Blog of the pulse K factor steps: 210 pulses per US gallon gives rate K 210 or 3.5 and totalizer K 210 or 21.',
    'Calculating Rate and Totalizer K-Factors From a Pulse Signal', s.svg())

s = S(510, 'Flow meter K factor for a 4 to 20 mA signal: 2000 gpm at 20 mA gives rate K 5 and totalizer K 300 or 30')
s.head('Flow Meter K Factor for a 4 to 20 mA Signal', A2)
s.box(30, 65, 220, 80, ['Vortex meter', '20 mA at 2000 gpm'], L, A2, size=17)
s.ar(250, 105, 288, 105, A2, 3)
s.box(290, 65, 220, 80, ['Converted to', '0 to 10,000 Hz'], L, A2, size=17)
s.ar(510, 105, 548, 105, A2, 3)
s.box(550, 65, 220, 80, ['Rate K factor', '10,000 ÷ 2000 = 5'], A, A, '#ffffff', size=17)
card(s, 30, 175, 230, 125, '5', ['Rate K factor', 'for gallons per minute'], A)
card(s, 285, 175, 230, 125, '300', ['Totalizer K, whole', 'gallons: 5 × 60'], A)
card(s, 540, 175, 230, 125, '30', ['Totalizer K, tenths', '5 × 60 ÷ 10'], A)
table(s, 30, 330, [(370, 'Flow rate given'), (370, 'Totalizer K for whole units')],
      [('Per second', 'Rate K × 1'), ('Per minute', 'Rate K × 60'), ('Per hour', 'Rate K × 3600')], A, A2, L, rh=42)
fig(slug, 'flow-meter-k-factor-analog-4-20-ma-infographic',
    'flow meter K-factor for an analog mA signal with rate K 5 and totalizer K 300',
    'Diagram by Instrumentation Blog of the analog K factor example: 20 mA at 2000 gpm on a 10,000 Hz scale gives rate K 5 and totalizer K 300.',
    'K-Factors for Analog Input Signals', s.svg())

# ================= 2. Hydrostatic pressure formula =================
slug = 'hydrostatic-pressure-formula'
A, A2, L = '#0369a1', '#0c4a6e', '#e0f2fe'

s = S(570, 'Hydrostatic pressure formula example: brine tank SG 1.2, 4 m level, transmitter 0.5 m below the tap, LRV 58.84 and URV 529.56 mbar')
s.head('Hydrostatic Pressure Formula: Transmitter Below Tap', A2)
s.raw(f'<rect x="42" y="130" width="216" height="338" fill="{L}"/>')
s.pl([(40, 80), (40, 470), (260, 470), (260, 80)], A2, 3, False)
s.ln(42, 130, 258, 130, A, 3)
s.t(150, 118, 'Liquid surface', 17, A2, 'bold')
s.t(150, 290, 'Brine', 20, A2, 'bold')
s.t(150, 316, 'SG 1.2', 18, A2)
rect(s, 260, 442, 80, 16, '#ffffff', A2, 2)
s.ln(330, 458, 330, 490, A2, 3)
rect(s, 305, 490, 50, 38, A, A2, 2, 4)
s.t(330, 515, 'PT', 17, '#ffffff', 'bold')
s.t(330, 553, 'Transmitter', 17, A2, 'bold')
s.ln(260, 130, 405, 130, GREY, 1.5, '5 4')
s.ln(340, 450, 405, 450, GREY, 1.5, '5 4')
s.ln(355, 509, 405, 509, GREY, 1.5, '5 4')
s.ar(390, 290, 390, 133, A2, 2); s.ar(390, 290, 390, 447, A2, 2)
s.t(402, 296, '4 m', 18, A2, 'bold', 'start')
s.ar(390, 480, 390, 453, A2, 2); s.ar(390, 480, 390, 506, A2, 2)
s.t(402, 486, '0.5 m', 18, A2, 'bold', 'start')
s.t(300, 438, 'Tap', 17, A2, 'bold')
s.box(470, 70, 300, 250, ['Brine, SG 1.2', 'Head = 4 + 0.5 = 4.5 m', 'P = 98.0665 × 1.2 × 4.5', 'URV = 529.56 mbar', 'Offset = 98.0665 × 1.2 × 0.5', 'LRV = 58.84 mbar'], L, A2, size=17)
s.box(470, 345, 300, 100, ['Empty tank reads 58.84 mbar', 'Suppress the zero, or', 'the DCS shows about 0.5 m'], '#fff7ed', '#c2410c', size=17)
fig(slug, 'hydrostatic-pressure-formula-transmitter-below-tap-diagram',
    'Hydrostatic pressure formula diagram of a brine tank with transmitter mounted below the tap',
    'Diagram by Instrumentation Blog of a brine tank, SG 1.2, with 4 m level and a transmitter 0.5 m below the tap, giving LRV 58.84 and URV 529.56 mbar.',
    'Transmitter Mounted Below the Tap: Correction Example', s.svg())

s = S(460, 'Gauge pressure formula and absolute pressure solved example for a 6 m open water tank')
s.head('Hydrostatic Pressure: Tank Bottom Solved Example', A2)
steps = ['Open water tank, h = 6 m, SG 1.0', 'P = 98.0665 × 1.0 × 6', 'P = 588.4 mbar g = 58.84 kPa g',
         'P abs = 588.4 + 1013.25 = 1601.65 mbar', 'Choose a 0 to 600 mbar transmitter range']
for i, t in enumerate(steps):
    y = 60 + i * 80
    s.box(70, y, 470, 56, [t], L if i != 2 else '#fef9c3', A2, size=17)
    num(s, 45, y + 28, i + 1, A)
    if i < 4: s.ar(305, y + 56, 305, y + 78, A2)
s.box(585, 110, 185, 250, ['Gauge vs absolute', 'P gauge = ρgh', 'P abs = P atm', 'plus ρgh', 'P atm about', '1013.25 mbar'], '#ffffff', A, size=17)
s.ln(540, 328, 585, 300, A, 2, '5 4')
fig(slug, 'hydrostatic-pressure-formula-tank-bottom-flowchart',
    'Gauge pressure formula and absolute pressure solved example for a 6 m water tank',
    'Diagram by Instrumentation Blog of the solved example: 6 m of water gives 588.4 mbar gauge, 1601.65 mbar absolute, and suits a 0 to 600 mbar range.',
    'Solved Example: Tank Bottom Pressure', s.svg())

s = S(540, 'Hydrostatic pressure formula P = rho g h with specific gravity, bottom pressure of water, diesel, seawater and sulphuric acid at 10 m')
s.head('Hydrostatic Pressure Formula With Specific Gravity', A2)
rect(s, 30, 58, 740, 92, L, A, 2.5, 10)
s.t(400, 96, 'P = ρ × g × h', 28, A2, 'bold')
s.t(400, 132, 'P (mbar) = 98.0665 × SG × h (m)', 19, A2)
s.t(400, 182, 'Bottom pressure under a 10 m liquid column', 18, A2, 'bold')
bars = [('Water (1.00)', 980.7), ('Diesel (0.84)', 823.8), ('Seawater (1.025)', 1005.2), ('Sulphuric acid (1.84)', 1804.4)]
for i, (lab, v) in enumerate(bars):
    y = 202 + i * 56
    w = v / 1804.4 * 390
    s.t(250, y + 24, lab, 17, A2, 'bold', 'end')
    rect(s, 262, y, w, 36, A if i != 3 else '#0c4a6e', A2, 1.5, 4)
    s.t(262 + w + 8, y + 24, f'{v} mbar', 17, A2, 'bold', 'start')
rect(s, 30, 440, 740, 80, '#ffffff', A2, 2, 10)
s.t(400, 472, 'Same height, same pressure: tank shape and width do not matter', 17, A2, 'bold')
s.t(400, 502, 'Use the SG at operating temperature', 17, '#1a2b4a')
fig(slug, 'hydrostatic-pressure-formula-specific-gravity-infographic',
    'Hydrostatic pressure formula with specific gravity, 10 m bottom pressure of four liquids',
    'Diagram by Instrumentation Blog of P = ρgh in plant units, with bottom pressure under 10 m of water, diesel, seawater and sulphuric acid from the SG table.',
    'Specific Gravity Form of the Hydrostatic Pressure Formula', s.svg())

# ================= 3. Valve actuator types =================
slug = 'valve-actuator-types-applications'
A, A2, L = '#b45309', '#78350f', '#fef3c7'

s = S(480, 'Types of valve actuators: rack and pinion and scotch yoke rotary actuator mechanisms compared')
s.head('Rack and Pinion vs Scotch Yoke Valve Actuator Types', A2)
# rack and pinion
rect(s, 50, 95, 320, 170, L, A2, 2.5, 12)
rect(s, 62, 105, 20, 150, A, A2, 2)
rect(s, 338, 105, 20, 150, A, A2, 2)
rect(s, 82, 140, 170, 14, '#ffffff', A2, 2)
for xx in range(96, 250, 14): s.ln(xx, 154, xx, 160, A2, 2)
rect(s, 168, 216, 170, 14, '#ffffff', A2, 2)
for xx in range(176, 336, 14): s.ln(xx, 210, xx, 216, A2, 2)
circ(s, 210, 185, 22, '#ffffff', A2, 2.5)
for ang in range(0, 360, 30):
    a = math.radians(ang)
    s.ln(210 + 22 * math.cos(a), 185 + 22 * math.sin(a), 210 + 28 * math.cos(a), 185 + 28 * math.sin(a), A2, 3)
dot(s, 210, 185, A2, 5)
s.raw(f'<path d="M 232 160 A 34 34 0 0 1 240 205" fill="none" stroke="{RED}" stroke-width="2.5" marker-end="url(#ah)"/>')
s.t(110, 85, 'Piston', 17, A2, 'bold')
s.t(300, 85, 'Piston', 17, A2, 'bold')
s.t(140, 130, 'Rack', 17, A2, 'bold')
s.t(260, 252, 'Rack', 17, A2, 'bold')
s.t(152, 192, 'Pinion', 17, A2, 'bold')
# scotch yoke
rect(s, 420, 135, 150, 70, L, A2, 2.5, 8)
rect(s, 540, 140, 14, 60, A, A2, 2)
s.ln(554, 170, 621, 170, A2, 6)
sx, sy = 690, 210
ang = math.radians(150)
ex, ey = sx + 108 * math.cos(ang), sy - 108 * math.sin(ang)
s.ln(sx, sy, ex, ey, A, 26)
s.ln(sx + 30 * math.cos(ang), sy - 30 * math.sin(ang), sx + 98 * math.cos(ang), sy - 98 * math.sin(ang), '#ffffff', 10)
dot(s, 621, 170, A2, 7)
circ(s, sx, sy, 15, '#ffffff', A2, 3)
dot(s, sx, sy, A2, 5)
s.t(495, 228, 'Cylinder and piston', 17, A2, 'bold')
s.t(640, 112, 'Yoke with slot', 17, A2, 'bold')
s.t(700, 252, 'Valve shaft', 17, A2, 'bold')
s.t(612, 205, 'Pin', 17, A2, 'bold')
s.box(30, 290, 360, 160, ['Rack and pinion', 'Pistons drive a rack that', 'rotates a pinion gear', 'Compact and lightweight', 'Small to medium valves'], '#ffffff', A2, size=17)
s.box(410, 290, 360, 160, ['Scotch yoke', 'Linear piston motion turns', 'the yoke to rotate the shaft', 'Very high torque at start', 'and end of valve travel'], '#ffffff', A2, size=17)
fig(slug, 'valve-actuator-types-rack-pinion-scotch-yoke-diagram',
    'Types of valve actuators diagram comparing rack and pinion with scotch yoke mechanisms',
    'Diagram by Instrumentation Blog of two rotary actuators: pistons driving racks around a pinion gear, and a piston pin sliding in a scotch yoke slot.',
    '6. Scotch Yoke Actuator', s.svg())

s = S(600, 'Valve actuator types selection flowchart: valve motion, force needed, air supply and fail safe spring return')
s.head('Valve Actuator Types: Selection Flowchart', A2)
s.box(250, 50, 300, 44, ['Check valve type and size'], L, A2, size=18)
s.pl([(400, 94), (400, 106), (205, 106), (205, 118)], A2, 2.5)
s.pl([(400, 106), (595, 106), (595, 118)], A2, 2.5)
s.box(40, 120, 330, 80, ['Rotary actuator', 'Ball, butterfly, plug valves', 'Rack and pinion, scotch yoke'], '#ffffff', A2, size=17)
s.box(430, 120, 330, 80, ['Linear actuator', 'Globe and gate valves', 'Diaphragm or piston'], '#ffffff', A2, size=17)
s.pl([(205, 200), (205, 214), (595, 214), (595, 200)], A2, 2.5, False)
s.ar(300, 214, 300, 226, A2)
s.dia(300, 275, 300, 96, ['Very high force', 'or torque?'], L, A2)
s.ar(450, 275, 478, 275, A2); s.t(464, 258, 'Yes', 17, GREEN, 'bold')
s.box(480, 245, 290, 60, ['Hydraulic or', 'electro hydraulic'], '#ffffff', A2, size=17)
s.ar(300, 323, 300, 343, A2); s.t(315, 338, 'No', 17, RED, 'bold', 'start')
s.dia(300, 393, 300, 96, ['Compressed air', 'available?'], L, A2)
s.ar(450, 393, 478, 393, A2); s.t(464, 376, 'Yes', 17, GREEN, 'bold')
s.box(480, 363, 290, 60, ['Pneumatic actuator', 'fast, hazardous areas'], '#ffffff', A2, size=17)
s.ar(300, 441, 300, 458, A2); s.t(315, 455, 'No', 17, RED, 'bold', 'start')
s.box(160, 460, 280, 52, ['Electric actuator', 'remote, precise control'], '#ffffff', A2, size=17)
rect(s, 30, 528, 740, 60, '#fee2e2', RED, 2, 10)
s.t(400, 553, 'Fail safe needed? Add a spring return actuator', 17, RED, 'bold')
s.t(400, 577, 'Emergency shutdown, fuel gas isolation, SIS valves', 17, '#1a2b4a')
fig(slug, 'valve-actuator-types-selection-flowchart',
    'Valve actuator types selection flowchart by valve motion, force, air supply and fail safe',
    'Diagram by Instrumentation Blog of actuator selection: valve motion, then force, then air availability, with a spring return added when a fail safe position is required.',
    'Why Valve Actuator Selection Matters', s.svg())

s = S(520, 'Pneumatic vs electric vs hydraulic valve actuator comparison of power source, strengths and applications')
s.head('Pneumatic vs Electric vs Hydraulic Valve Actuators', A2)
cols = [('Pneumatic', '#b45309', ['Power: compressed air', 'Fast response', 'Simple construction', 'Safe in hazardous', 'areas', 'Uses: on/off and', 'control valves, oil', 'and gas, water']),
        ('Electric', '#1d4ed8', ['Power: electric motor', 'with gears or screw', 'Precise positioning', 'No air supply needed', 'Uses: HVAC, water', 'networks, remote', 'multi turn valves']),
        ('Hydraulic', '#7f1d1d', ['Power: pressurized', 'hydraulic fluid', 'Highest force', 'Incompressible fluid', 'Uses: large pipeline', 'valves, offshore,', 'power plants'])]
for i, (t, c, lines) in enumerate(cols):
    x = 30 + i * 255
    rect(s, x, 60, 230, 370, '#ffffff', c, 2.5, 10)
    rect(s, x, 60, 230, 52, c, c, 2.5, 10)
    s.t(x + 115, 94, t, 22, '#ffffff', 'bold')
    for j, ln in enumerate(lines):
        s.t(x + 115, 150 + j * 34, ln, 17, '#1a2b4a', 'bold' if ln.startswith(('Power', 'Uses')) else 'normal')
rect(s, 30, 450, 740, 52, L, A2, 2, 10)
s.t(400, 482, 'Each type has its place: no single actuator fits all applications', 17, A2, 'bold')
fig(slug, 'valve-actuator-types-pneumatic-electric-hydraulic-infographic',
    'Valve actuator types infographic comparing pneumatic, electric and hydraulic actuators',
    'Diagram by Instrumentation Blog comparing pneumatic, electric and hydraulic actuators by power source, main strength and typical valve applications in process plants.',
    'Pneumatic vs Electric vs Hydraulic Actuators', s.svg())

# ================= 4. STATCOM =================
slug = 'statcom-working-principle-vs-svc'
A, A2, L = '#be123c', '#881337', '#fff1f2'

s = S(500, 'STATCOM block diagram with AC bus, coupling reactance, IGBT voltage source converter, DC capacitor, controller and PLL')
s.head('STATCOM Block Diagram: Converter, Reactor and DC Link', A2)
s.ln(20, 90, 780, 90, A2, 5)
s.t(600, 78, 'AC bus, voltage V', 18, A2, 'bold')
s.ln(400, 90, 400, 112, A2, 3)
path = 'M 400 112 ' + ' '.join(f'A 9 9 0 0 1 400 {112 + 18 * (k + 1)}' for k in range(4))
s.raw(f'<path d="{path}" fill="none" stroke="{A}" stroke-width="3"/>')
s.ln(400, 184, 400, 210, A2, 3)
s.t(425, 155, 'Coupling reactance X', 17, A2, 'bold', 'start')
s.box(300, 210, 200, 90, ['Voltage source', 'converter, IGBT', 'output E'], L, A, size=17)
s.ln(400, 300, 400, 345, A2, 3)
s.ln(370, 345, 430, 345, A2, 4); s.ln(370, 357, 430, 357, A2, 4)
s.pl([(400, 357), (400, 385), (330, 385), (330, 300)], A2, 3, False)
s.t(445, 360, 'DC capacitor', 17, A2, 'bold', 'start')
s.box(60, 210, 190, 90, ['Controller', 'sets reactive', 'current'], '#ffffff', A2, size=17)
s.box(60, 340, 190, 70, ['PLL', 'locks to grid phase'], '#ffffff', A2, size=17)
s.ar(155, 92, 155, 208, GREY, 2, '6 4')
s.t(165, 160, 'measures V', 17, GREY, 'normal', 'start')
s.ar(250, 255, 298, 255, A2, 2.5)
s.ar(155, 340, 155, 302, A2, 2.5)
s.pl([(35, 92), (35, 375), (58, 375)], GREY, 2, True, '6 4')
s.box(540, 190, 230, 130, ['Converter voltage E', 'E above V: supplies Q', 'E below V: absorbs Q', 'E equals V: zero Q'], '#ffffff', A, size=17)
rect(s, 30, 428, 740, 56, L, A, 2.5, 10)
s.t(400, 463, 'Reactive power Q = V × (E minus V) ÷ X', 20, A2, 'bold')
fig(slug, 'statcom-block-diagram',
    'STATCOM block diagram with voltage source converter, coupling reactance, DC capacitor and controller',
    'Diagram by Instrumentation Blog of a STATCOM: an IGBT voltage source converter with a DC capacitor, joined to the AC bus through a coupling reactance and run by a controller and PLL.',
    'Main Building Blocks of a STATCOM', s.svg())

s = S(560, 'How a STATCOM controls reactive power flowchart: capacitive, floating and inductive modes with a 33 kV worked example')
s.head('How a STATCOM Controls Reactive Power', A2)
s.box(190, 55, 420, 50, ['Controller measures bus voltage V'], L, A2, size=18)
s.ar(400, 105, 400, 128, A2)
s.box(140, 130, 520, 54, ['Converter sets its voltage E, in phase with V'], L, A2, size=18)
s.ln(400, 184, 400, 204, A2, 2.5)
s.ln(135, 204, 665, 204, A2, 2.5)
for cx in (135, 400, 665): s.ar(cx, 204, cx, 228, A2)
modes = [('E above V', ['Capacitive', 'Supplies Q', 'to the grid', 'Raises voltage'], GREEN, '#dcfce7'),
         ('E equals V', ['Floating', 'Zero Q', 'Standby'], GREY, '#f3f4f6'),
         ('E below V', ['Inductive', 'Absorbs Q', 'from the grid', 'Lowers voltage'], '#1d4ed8', '#dbeafe')]
for i, (cond, res, c, f) in enumerate(modes):
    x = 30 + i * 265
    s.box(x, 230, 210, 46, [cond], '#ffffff', c, tc=c, size=18)
    s.ar(x + 105, 276, x + 105, 298, c)
    s.box(x, 300, 210, 112, res, f, c, size=17)
rect(s, 30, 435, 740, 110, '#ffffff', A, 2.5, 10)
s.t(400, 465, 'Worked example: V = 33 kV, X = 5 Ω', 18, A2, 'bold')
s.t(400, 495, 'E = 34.5 kV: Q = 33 × 1.5 ÷ 5 = 9.90 MVAr supplied', 17, '#1a2b4a')
s.t(400, 525, 'E = 32 kV: Q = minus 6.60 MVAr, so 6.60 MVAr absorbed', 17, '#1a2b4a')
fig(slug, 'statcom-reactive-power-control-flowchart',
    'STATCOM reactive power control flowchart for capacitive, floating and inductive modes',
    'Diagram by Instrumentation Blog of STATCOM control: converter voltage above, equal to or below bus voltage, with the 33 kV example giving 9.90 MVAr supplied.',
    'How the STATCOM Controls Reactive Power', s.svg())

s = S(540, 'STATCOM vs SVC comparison table of switching device, response time, low voltage output, harmonics, footprint, losses and cost')
s.head('STATCOM vs SVC Comparison', A2)
table(s, 30, 58, [(210, 'Feature'), (265, 'STATCOM'), (265, 'SVC, TCR plus TSC')],
      [('Switching', 'IGBT, turn off capable', 'Thyristor, line commutated'),
       ('Response', 'About 1 to 2 ms', 'About 20 to 40 ms'),
       ('Output at low V', 'Proportional to V', 'Proportional to V squared'),
       ('Harmonics', 'Low, multilevel', 'TCR needs filters'),
       ('Footprint', 'Smaller, no big banks', 'Larger, banks and reactors'),
       ('Losses', 'Higher', 'Lower'),
       ('Cost per MVAr', 'Higher', 'Lower')], A, A2, L, rh=46)
card(s, 30, 435, 360, 92, '0.2 pu', ['Full STATCOM current down to this voltage'], A, L, 24)
card(s, 410, 435, 360, 92, '300 MVAr', ['Kusenhorst SVC PLUS rating each way'], A, L, 24)
fig(slug, 'statcom-vs-svc-comparison-infographic',
    'STATCOM vs SVC comparison of response time, low voltage output, harmonics and losses',
    'Diagram by Instrumentation Blog comparing STATCOM and SVC on switching device, 1 to 2 ms versus 20 to 40 ms response, low voltage output, harmonics, footprint and losses.',
    'STATCOM vs SVC Comparison', s.svg())

# ================= 5. Control valve passing =================
slug = 'control-valve-passing-causes'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'

s = S(560, 'Control valve diagram showing parts of a globe control valve and the internal and external leak paths when the valve is passing')
s.head('Control Valve Diagram: Parts and Passing Leak Paths', A2)
# actuator
s.raw(f'<path d="M 200 140 L 200 110 Q 200 70 240 70 L 360 70 Q 400 70 400 110 L 400 140 Z" fill="{L}" stroke="{A2}" stroke-width="2.5"/>')
s.ln(200, 108, 400, 108, A, 3)
s.ln(240, 140, 275, 330, A2, 3); s.ln(360, 140, 325, 330, A2, 3)
# stem
rect(s, 296, 108, 8, 300, '#9ca3af', A2, 1.5)
# bonnet and packing
rect(s, 265, 330, 70, 34, '#ffffff', A2, 2.5)
rect(s, 286, 334, 28, 26, '#fde68a', A2, 1.5)
rect(s, 296, 330, 8, 34, '#9ca3af', A2, 1.5)
# pipes and body
rect(s, 280, 362, 40, 20, '#ffffff', A2, 2.5)
rect(s, 296, 362, 8, 46, '#9ca3af', A2, 1.5)
rect(s, 70, 415, 120, 50, '#ffffff', A2, 2.5)
rect(s, 410, 415, 120, 50, '#ffffff', A2, 2.5)
s.raw(f'<ellipse cx="300" cy="440" rx="125" ry="62" fill="#ffffff" stroke="{A2}" stroke-width="3"/>')
s.raw(f'<rect x="72" y="417" width="116" height="46" fill="#ffffff"/>')
s.raw(f'<rect x="412" y="417" width="116" height="46" fill="#ffffff"/>')
s.pl([(178, 415), (250, 415), (250, 445), (268, 445)], A2, 3, False)
s.pl([(332, 445), (350, 445), (350, 465), (422, 465)], A2, 3, False)
rect(s, 258, 443, 14, 9, A2, A2, 1)
rect(s, 328, 443, 14, 9, A2, A2, 1)
rect(s, 296, 380, 8, 26, '#9ca3af', A2, 1.5)
s.raw(f'<path d="M 272 404 L 328 404 L 328 428 Q 300 448 272 428 Z" fill="{A}" stroke="{A2}" stroke-width="2"/>')
s.ar(85, 440, 160, 440, A2, 3)
s.t(125, 490, 'Flow in', 17, A2, 'bold')
for (x, y) in ((278, 440), (322, 440)): dot(s, x, y, '#78350f', 4)
s.pl([(225, 488), (272, 466), (276, 450), (263, 432), (263, 414)], RED, 3.5, False, '7 4')
s.raw(f'<polygon points="263,402 256,416 270,416" fill="{RED}"/>')
s.ar(337, 345, 372, 330, RED, 2.5)
s.ar(263, 345, 228, 330, RED, 2.5)
# positioner
rect(s, 110, 190, 60, 40, '#ffffff', A2, 2.5, 4)
s.pl([(140, 190), (140, 125), (198, 125)], A2, 2, True)
s.t(140, 255, 'Positioner', 17, A2, 'bold')
labs = [('Diaphragm actuator', 95, (400, 100)), ('Stem', 230, (305, 230)), ('Packing, external leak', 300, (374, 330)),
        ('Plug', 372, (329, 414)), ('Seat ring and debris', 420, (343, 448)), ('Valve body', 530, (330, 501))]
for t, y, (px, py) in labs:
    s.ln(px, py, 560, y - 6, GREY, 1.5)
    s.t(565, y, t, 17, A2, 'bold', 'start')
s.box(20, 290, 175, 80, ['Red arrows', 'leak paths'], '#fee2e2', RED, tc=RED, size=17)
fig(slug, 'control-valve-passing-parts-leak-path-diagram',
    'Control valve diagram showing parts and the internal seat leakage path of a passing valve',
    'Diagram by Instrumentation Blog of a globe control valve with actuator, positioner, stem, packing, plug and seat, marking internal seat leakage and external packing leakage.',
    'What Control Valve Passing Actually Means', s.svg())

s = S(600, 'Control valve passing troubleshooting flowchart in 12 steps from process trends to valve sizing')
s.head('Control Valve Passing Troubleshooting Flowchart', A2)
left = ['Review process trends', 'Confirm the valve command', 'Check position feedback', 'Measure in use flow',
        'Check up and downstream pressure', 'Verify actuator travel']
right = ['Perform a stroke test', 'Check instrument air pressure', 'Check the positioner', 'Perform a seat leakage test',
         'Inspect the valve internals', 'Recheck sizing and conditions']
for i, t in enumerate(left):
    y = 58 + i * 76
    s.box(70, y, 330, 54, [t], L if i < 5 else '#ffffff', A2, size=17)
    num(s, 45, y + 27, i + 1, A)
    if i < 5: s.ar(235, y + 54, 235, y + 74, A2)
for i, t in enumerate(right):
    y = 58 + (5 - i) * 76
    s.box(470, y, 300, 54, [t], '#ffffff', A2, size=17)
    num(s, 445, y + 27, i + 7, A2)
    if i < 5: s.ar(620, y, 620, y - 20, A2)
s.ar(400, 465, 428, 465, A2)
rect(s, 30, 528, 740, 60, '#fee2e2', RED, 2, 10)
s.t(400, 553, 'Most passing cases resolve at step 5 or earlier', 17, RED, 'bold')
s.t(400, 577, 'Resist the urge to take the valve apart first', 17, '#1a2b4a')
fig(slug, 'control-valve-passing-troubleshooting-flowchart',
    'Control valve passing troubleshooting flowchart with 12 checks from trends to sizing',
    'Diagram by Instrumentation Blog of the 12 step order for troubleshooting a passing control valve, from process trends and position feedback to seat tests and sizing.',
    'How to Troubleshoot a Passing Control Valve', s.svg())

s = S(560, 'Control valve seat leakage classes II to VI with a Class V allowable leakage example and Class VI bubble counts')
s.head('Control Valve Seat Leakage Classes II to VI', A2)
table(s, 30, 58, [(110, 'Class'), (330, 'Allowable leakage'), (300, 'Typical seat')],
      [('II', 'Small allowable leakage', 'Globe valve'),
       ('III', 'Lower than Class II', 'Globe valve'),
       ('IV', 'Common industrial shutoff', 'Metal to metal seating'),
       ('V', '0.0005 mL/min per psi per inch', 'Lapped metal seat'),
       ('VI', 'Bubble tight', 'Soft seat, PTFE or elastomer')], A, A2, L, rh=46)
s.box(30, 360, 360, 180, ['Class V example', 'Port 4 inch, ΔP 1000 psi', '0.0005 × 4 × 1000', '= 2 mL per minute'], '#ffffff', A, size=18)
s.box(410, 360, 360, 180, ['Class VI air leakage', '2 inch port: 3 bubbles/min', '4 inch port: 11 bubbles/min', '8 inch port: 45 bubbles/min', 'at up to 50 psig'], '#ffffff', A, size=17)
fig(slug, 'control-valve-passing-leakage-class-infographic',
    'Control valve passing check against seat leakage classes II to VI with Class V example',
    'Diagram by Instrumentation Blog of control valve leakage classes II to VI, with a worked Class V allowable leakage and Class VI bubble counts by port size.',
    'Control Valve Leakage Classes Explained (ANSI/FCI 70-2)', s.svg())

# ================= 6. Electrolytic capacitor lifetime =================
slug = 'electrolytic-capacitor-lifetime-calculation'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'

s = S(530, 'Electrolytic capacitor cross section: aluminium can, foil winding with electrolyte, rubber seal and electrolyte loss, with core temperature formula')
s.head('Electrolytic Capacitor Lifetime: What Ages the Can', A2)
rect(s, 120, 110, 200, 270, '#e5e7eb', '#4b5563', 3, 14)
rect(s, 150, 130, 140, 235, L, A2, 2, 4)
for k, xx in enumerate(range(160, 290, 13)):
    s.ln(xx, 136, xx, 359, A if k % 2 == 0 else '#9ca3af', 3)
rect(s, 116, 372, 208, 40, '#374151', '#111827', 2, 6)
s.ln(180, 412, 180, 470, '#4b5563', 4); s.ln(260, 412, 260, 470, '#4b5563', 4)
s.ar(125, 412, 92, 448, RED, 2.5, '5 4')
s.ar(315, 412, 348, 448, RED, 2.5, '5 4')
labs = [('Aluminium can', 150, (320, 150)), ('Foil winding with', 205, (290, 215)), ('liquid electrolyte', 228, None), ('Rubber seal', 278, (324, 390))]
for t, y, p in labs:
    if p: s.ln(p[0], p[1], 425, y - 6, GREY, 1.5)
    s.t(430, y, t, 17, A2, 'bold', 'start')
s.box(420, 305, 350, 150, ['Core temperature Tx', 'Tx = ambient + ripple rise', 'Ripple heat W = I² × ESR', 'Example: 55 + 5 = 60 °C'], L, A2, size=17)
s.t(400, 505, 'Electrolyte escapes through the seal, capacitance falls, ESR rises', 17, RED, 'bold')
fig(slug, 'electrolytic-capacitor-lifetime-cross-section-diagram',
    'Electrolytic capacitor cross section showing the seal where electrolyte escapes and core temperature',
    'Diagram by Instrumentation Blog of an aluminium electrolytic capacitor: electrolyte diffuses out through the rubber seal while ripple heating raises the core temperature.',
    'What Is Electrolytic Capacitor Lifetime?', s.svg())

s = S(600, '6 steps to calculate electrolytic capacitor lifetime with a 2000 h 105 C example at 60 C core giving 45255 hours')
s.head('6 Steps to Calculate Electrolytic Capacitor Lifetime', A2)
steps = [('Read the rating', '2000 h at 105 °C'), ('Find ambient', '55 °C beside the can'),
         ('Ripple heating', '5 °C self heating rise'), ('Core temperature', 'Tx = 55 + 5 = 60 °C'),
         ('Apply the formula', 'Lx = 2000 × 2^4.5 = 45255 h'), ('Check the limits', 'About 5.2 years, under 15 year cap')]
for i, (a, b) in enumerate(steps):
    y = 60 + i * 72
    s.box(70, y, 260, 54, [a], L, A2, size=17)
    num(s, 45, y + 27, i + 1, A)
    s.ar(330, y + 27, 378, y + 27, A2)
    s.box(380, y, 390, 54, [b], '#ffffff', A, size=17, bold_first=False)
    if i < 5: s.ar(200, y + 54, 200, y + 70, A2)
rect(s, 30, 505, 740, 80, L, A, 2.5, 10)
s.t(400, 537, 'Lx = L0 × 2^((T0 minus Tx) ÷ 10)', 20, A2, 'bold')
s.t(400, 568, 'Life doubles for every 10 °C drop in core temperature', 17, '#1a2b4a')
fig(slug, 'electrolytic-capacitor-lifetime-calculation-flowchart',
    'Electrolytic capacitor lifetime calculation flowchart in 6 steps with a 45255 hour example',
    'Diagram by Instrumentation Blog of the six steps: a 2000 h, 105 °C part at 55 °C ambient plus 5 °C ripple rise lasts about 45255 hours.',
    '6 Steps to Calculate Electrolytic Capacitor Lifetime', s.svg())

s = S(550, 'Electrolytic capacitor lifetime chart: a 2000 hour 105 C part doubles its life for every 10 C cooler core temperature')
s.head('Electrolytic Capacitor Lifetime vs Core Temperature', A2)
s.t(400, 70, 'Rated 2000 h at 105 °C, estimated life in hours by core temperature', 17, GREY)
data = [('105 °C', 2000, '×1'), ('95 °C', 4000, '×2'), ('85 °C', 8000, '×4'), ('75 °C', 16000, '×8'), ('65 °C', 32000, '×16'), ('60 °C', 45255, '×22.6')]
base = 450
s.ln(100, base, 760, base, A2, 2.5)
for i, (t, v, m) in enumerate(data):
    cx = 160 + i * 108
    hgt = v / 45255 * 300
    rect(s, cx - 35, base - hgt, 70, hgt, A if i < 5 else A2, A2, 1.5, 3)
    s.t(cx, base - hgt - 10, f'{v:,}', 17, A2, 'bold')
    s.t(cx, base + 26, t, 17, A2, 'bold')
    s.t(cx, base + 50, m, 17, GREY)
s.t(400, 535, 'Polymer parts follow a gentler rule: 10 times life per 20 °C cooler', 17, A2, 'bold')
fig(slug, 'electrolytic-capacitor-lifetime-temperature-chart',
    'Electrolytic capacitor lifetime chart showing life doubling for every 10 °C cooler core',
    'Diagram by Instrumentation Blog of the 10 °C rule for a 2000 hour, 105 °C capacitor, rising to 45255 hours at a 60 °C core temperature.',
    'The 10 °C Rule and the Arrhenius Equation', s.svg())

# ================= 7. LOPA =================
slug = 'layer-of-protection-analysis-lopa-sil-assessment'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'

s = S(520, 'LOPA reactor overpressure example: loss of cooling water, high temperature alarm, relief valve and personnel presence reduce frequency to 0.000025 per year')
s.head('LOPA Example: Reactor Overpressure Protection Layers', A2)
blocks = [('Initiating event', ['Loss of', 'cooling water', '0.1 per year'], RED, '#fee2e2'),
          ('IPL 1', ['High temp alarm', 'and operator', 'PFD 0.1'], A, L),
          ('IPL 2', ['Relief valve', 'to safe vent', 'PFD 0.01'], A, L),
          ('Modifier', ['Personnel', 'in zone', '0.25'], '#b45309', '#fef3c7')]
for i, (t, lines, c, f) in enumerate(blocks):
    x = 30 + i * 190
    s.box(x, 60, 170, 130, [t] + lines, f, c, size=17)
    if i < 3: s.ar(x + 170, 125, x + 188, 125, A2, 3)
s.t(400, 225, 'Frequency left after each layer, per year', 17, GREY)
for i, v in enumerate(['0.1', '0.01', '0.0001', '0.000025']):
    s.t(115 + i * 190, 258, v, 20, A2, 'bold')
rect(s, 30, 285, 740, 90, '#dcfce7', GREEN, 2.5, 10)
s.t(400, 318, 'Mitigated: 0.1 × 0.1 × 0.01 × 0.25 = 0.000025 per year', 18, GREEN, 'bold')
s.t(400, 350, 'Below the 0.0001 per year target: tolerable without a SIF', 17, '#1a2b4a')
rect(s, 30, 395, 740, 105, '#fee2e2', RED, 2.5, 10)
s.t(400, 428, 'Relief valve out for testing: 0.1 × 0.1 × 0.25 = 0.0025 per year', 18, RED, 'bold')
s.t(400, 458, 'SIF PFD needed = 0.0001 ÷ 0.0025 = 0.04', 17, '#1a2b4a')
s.t(400, 485, 'PFD 0.04 falls in the SIL 1 band', 17, '#1a2b4a', 'bold')
fig(slug, 'lopa-reactor-overpressure-protection-layers-diagram',
    'LOPA reactor overpressure example with alarm, relief valve and personnel factor',
    'Diagram by Instrumentation Blog of the LOPA reactor example: loss of cooling at 0.1 per year, reduced by alarm, relief valve and occupancy to 0.000025 per year.',
    'Running the LOPA Numbers on a Reactor Overpressure Scenario', s.svg())

s = S(600, 'LOPA method flowchart in 7 steps from scenario definition to required SIF PFD and SIL')
s.head('LOPA Method: 7 Steps for SIL Determination', A2)
steps = ['1 Define one cause, one consequence', '2 Assign initiating event frequency', '3 Credit independent protection layers',
         '4 Apply conditional modifiers', '5 Multiply to get mitigated frequency']
for i, t in enumerate(steps):
    y = 55 + i * 62
    s.box(60, y, 400, 46, [t], L, A2, size=17, bold_first=False)
    s.ar(260, y + 46, 260, y + 60, A2)
s.dia(260, 420, 380, 110, ['6 Mitigated frequency', 'above tolerable target?'], '#fef3c7', A2)
s.ar(450, 420, 518, 420, A2); s.t(484, 408, 'No', 17, GREEN, 'bold')
s.box(520, 390, 250, 60, ['No SIF needed', 'risk is tolerable'], '#dcfce7', GREEN, size=17)
s.ar(260, 475, 260, 500, A2); s.t(275, 494, 'Yes', 17, RED, 'bold', 'start')
s.box(40, 502, 440, 66, ['7 SIF PFD = target ÷ mitigated', 'frequency, then map PFD to SIL'], '#fee2e2', RED, size=17)
s.box(520, 60, 250, 210, ['SIL bands by PFD', 'SIL 1: 0.1 to 0.01', 'SIL 2: 0.01 to 0.001', 'SIL 3: 0.001 to 0.0001', 'Fatality target', '0.0001 to 0.00001 a year'], '#ffffff', A, size=17)
fig(slug, 'lopa-sil-determination-7-step-flowchart',
    'LOPA 7 step flowchart for SIL determination from initiating event to required SIF PFD',
    'Diagram by Instrumentation Blog of the seven LOPA steps: scenario, initiating frequency, protection layers, modifiers, mitigated frequency, target check and required SIL.',
    'LOPA Method: 7 Steps for SIL Determination', s.svg())

s = S(560, 'LOPA independent protection layer PFD values and risk reduction for alarms, relief valves, dikes and SIS SIL 1 to 3')
s.head('LOPA IPL PFD Values and Risk Reduction', A2)
table(s, 30, 58, [(330, 'Protection layer'), (190, 'Typical PFD'), (220, 'Risk reduction')],
      [('BPCS loop, independent', '0.1', '10 times'),
       ('Alarm and operator', '0.1', '10 times'),
       ('Relief valve, safe vent', '0.01', '100 times'),
       ('Rupture disc', '0.01', '100 times'),
       ('Dike or bund', '0.01', '100 times'),
       ('Manual isolation valve', '0.1', '10 times'),
       ('SIF at SIL 1', '0.1 to 0.01', '10 to 100'),
       ('SIF at SIL 2', '0.01 to 0.001', '100 to 1000'),
       ('SIF at SIL 3', '0.001 to 0.0001', '1000 to 10000')], A, A2, L, rh=44)
rect(s, 30, 507, 740, 44, '#fee2e2', RED, 2, 8)
s.t(400, 535, 'Never credit the loop whose failure is the initiating event', 17, RED, 'bold')
fig(slug, 'lopa-ipl-pfd-values-infographic',
    'LOPA independent protection layer PFD values and risk reduction for each safeguard',
    'Diagram by Instrumentation Blog of typical LOPA credits: alarms and BPCS loops at PFD 0.1, relief valves and dikes at 0.01, and SIF bands for SIL 1 to 3.',
    'IPL PFD Reference Values Used in LOPA', s.svg())

# ================= 8. Turbidity measurement =================
slug = 'turbidity-measurement-guide'
A, A2, L = '#4d7c0f', '#365314', '#f7fee7'

s = S(530, 'Turbidity measurement diagram of a sample cell with light source and transmission, 90 degree, forward scatter and back scatter detectors')
s.head('Turbidity Measurement: Detector Angles in a Cell', A2)
s.box(20, 231, 110, 58, ['Light', 'source'], '#fef9c3', '#a16207', size=17)
circ(s, 400, 260, 105, L, A2, 3)
import random
random.seed(7)
for k in range(26):
    r = 92 * math.sqrt(random.random()); a = random.random() * 6.283
    dot(s, round(400 + r * math.cos(a)), round(260 + r * math.sin(a)), '#a16207', 4)
s.ar(130, 260, 628, 260, '#eab308', 5)
s.ar(400, 260, 302, 150, A2, 2.5, '6 4')
s.ar(400, 260, 400, 418, A2, 2.5, '6 4')
s.ar(400, 260, 575, 378, A2, 2.5, '6 4')
s.box(150, 90, 150, 58, ['Back scatter', '90 to 180°'], '#ffffff', A2, size=17)
s.box(325, 420, 150, 58, ['90° detector', 'nephelometric'], A, A, '#ffffff', size=17)
s.box(560, 380, 180, 58, ['Forward scatter', '25 to 70°'], '#ffffff', A2, size=17)
s.box(630, 231, 150, 58, ['Transmitted', '0°, FAU'], '#ffffff', A2, size=17)
s.t(400, 150, 'Sample cell', 17, A2, 'bold')
s.t(400, 510, '90° is most sensitive at low turbidity, back scatter suits opaque samples', 17, GREY)
fig(slug, 'turbidity-measurement-detector-angles-diagram',
    'Turbidity measurement diagram with light source and 0, 90, forward and back scatter detectors',
    'Diagram by Instrumentation Blog of a turbidity sample cell where suspended particles scatter the beam toward transmitted, 90 degree, forward scatter and back scatter detectors.',
    'Four Methods for Measuring Turbidity', s.svg())

s = S(580, 'Turbidity sensor selection flowchart: nephelometry, ratio turbidimetry, back scatter or transmission by turbidity range')
s.head('Turbidity Sensor Selection Flowchart', A2)
s.box(80, 50, 320, 46, ['Expected turbidity of the sample'], L, A2, size=17)
s.ar(240, 96, 240, 117, A2)
decs = [(165, ['Below about 40 NTU,', 'clean water?'], ['90° nephelometry', 'EPA 180.1 or ISO 7027']),
        (290, ['Colour varies, up', 'to 10,000 NTU?'], ['Ratio turbidimetry', '90° plus forward scatter']),
        (415, ['Above 1,000 NTU,', 'sludge or slurry?'], ['Back scatter probe', 'sludge, slurry, pulp'])]
for i, (cy, q, r) in enumerate(decs):
    s.dia(240, cy, 340, 92, q, '#fef9c3', A2)
    s.ar(410, cy, 458, cy, A2); s.t(434, cy - 14, 'Yes', 17, GREEN, 'bold')
    s.box(460, cy - 32, 310, 64, r, '#ffffff', A, size=17)
    nxt = cy + 46
    s.ar(240, nxt, 240, nxt + 30 if i < 2 else nxt + 32, A2)
    s.t(255, nxt + 22, 'No', 17, RED, 'bold', 'start')
s.box(90, 495, 300, 60, ['Transmission, FAU', '0° detector, wide range'], '#ffffff', A, size=17)
fig(slug, 'turbidity-measurement-sensor-selection-flowchart',
    'Turbidity sensor selection flowchart choosing nephelometric, ratio, back scatter or transmission',
    'Diagram by Instrumentation Blog of turbidity sensor selection by range: 90 degree nephelometry for clean water, ratio for coloured samples, back scatter for sludge.',
    'Turbidity Sensor Selection Guide: Which Technology for Which Application', s.svg())

s = S(540, 'Turbidity units NTU vs FNU vs FAU vs FTU vs EBC by light source, detector angle and standard, with drinking water limits')
s.head('Turbidity Units: NTU vs FNU vs FAU and Limits', A2)
table(s, 30, 58, [(100, 'Unit'), (250, 'Light source'), (140, 'Angle'), (250, 'Standard')],
      [('NTU', 'Tungsten white light', '90°', 'US EPA 180.1'),
       ('FNU', 'Infrared LED 860 nm', '90°', 'ISO 7027'),
       ('FAU', 'Infrared LED 860 nm', '0°', 'ISO 7027'),
       ('FTU', 'Not specified', 'Not specified', 'Formazin, generic'),
       ('EBC', 'Tungsten white light', '90°', 'Brewing haze')], A, A2, L, rh=44)
card(s, 30, 345, 230, 125, '1 NTU', ['WHO and EU', 'drinking water limit'], A)
card(s, 285, 345, 230, 125, '0.3 NTU', ['US EPA, 95% of', 'samples, never above 1'], A)
card(s, 540, 345, 230, 125, '0.5 NTU', ['Swimming pool and', 'USP purified water'], A)
s.t(400, 510, 'NTU and FNU agree below 1 but often differ 10 to 30% higher up', 17, A2, 'bold')
fig(slug, 'turbidity-measurement-units-ntu-fnu-infographic',
    'Turbidity measurement units NTU vs FNU vs FAU with light source, angle and limits',
    'Diagram by Instrumentation Blog comparing NTU, FNU, FAU, FTU and EBC turbidity units by light source, detector angle and standard, with key drinking water limits.',
    'Turbidity Units Explained: NTU, FTU, FNU, EBC and More', s.svg())

main()
