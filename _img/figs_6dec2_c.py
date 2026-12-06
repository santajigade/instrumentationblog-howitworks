import sys, math, random; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'

def dot(s, x, y, c='#1a2b4a', r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke='#1a2b4a', sw=2.5, rx=0, extra=''):
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{extra}/>')
def circ(s, x, y, r, fill='none', stroke='#1a2b4a', sw=2.5, extra=''):
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{extra}/>')
def dim(s, x1, y1, x2, y2, c='#1a2b4a'):
    s.ar((x1 + x2) / 2, (y1 + y2) / 2, x1, y1, c, 2); s.ar((x1 + x2) / 2, (y1 + y2) / 2, x2, y2, c, 2)
def gnd(s, x, y, c='#1a2b4a'):
    s.ln(x - 16, y, x + 16, y, c, 2.5); s.ln(x - 10, y + 7, x + 10, y + 7, c, 2.5); s.ln(x - 4, y + 14, x + 4, y + 14, c, 2.5)

# ================= 1. PT100 RTD calibration =================
slug = 'pt100-rtd-calibration-guide'
A, A2, L = '#b45309', '#78350f', '#fef3c7'

s = S(470, 'PT100 wiring methods: 2 wire, 3 wire and 4 wire connection to a transmitter')
s.head('PT100 Wiring Methods and Lead Resistance', A2)
for k, (x0, nw, title, note) in enumerate([(20, 2, '2 wire', ['Least accurate', 'lead R adds error']),
                                          (280, 3, '3 wire', ['Most common', 'lead R compensated']),
                                          (540, 4, '4 wire', ['Highest accuracy', 'lead R eliminated'])]):
    s.t(x0 + 120, 85, title, 20, A2, 'bold')
    rect(s, x0 + 27, 175, 36, 60, L, A2, 2.5, 4)
    s.t(x0 + 45, 211, 'Rt', 17, A2, 'bold')
    s.ln(x0 + 45, 165, x0 + 45, 175, A2); s.ln(x0 + 45, 235, x0 + 45, 245, A2)
    s.pl([(x0 + 45, 165), (x0 + 45, 125), (x0 + 150, 125)], A, 2.5, False)
    s.pl([(x0 + 45, 245), (x0 + 45, 275), (x0 + 150, 275)], A, 2.5, False)
    if nw == 4:
        s.pl([(x0 + 45, 165), (x0 + 95, 165), (x0 + 95, 145), (x0 + 150, 145)], A, 2.5, False)
    if nw >= 3:
        s.pl([(x0 + 45, 245), (x0 + 95, 245), (x0 + 95, 255), (x0 + 150, 255)], A, 2.5, False)
    dot(s, x0 + 45, 165, A2); dot(s, x0 + 45, 245, A2)
    s.box(x0 + 150, 110, 75, 180, ['TX'], '#ffffff', A2, size=18)
    s.box(x0, 320, 240, 70, note, L, A, size=18)
s.t(400, 440, 'In 4 wire, separate current and voltage wires remove lead resistance effects', 17, GREY)
fig(slug, 'pt100-rtd-calibration-wiring-diagram',
    'PT100 RTD calibration wiring diagram comparing 2 wire, 3 wire and 4 wire connections',
    'Diagram by Instrumentation Blog comparing PT100 2 wire, 3 wire and 4 wire connections and how each one handles lead wire resistance error.',
    'PT100 Wiring Methods', s.svg())

s = S(600, 'PT100 calibration process flowchart with tolerance decision')
s.head('PT100 Calibration Process', A2)
steps = [['1. Stabilize the temperature', 'sensor and source settle first'],
         ['2. Measure the resistance', 'multimeter or RTD calibrator'],
         ['3. Compare with standard', 'IEC 60751 reference values'],
         ['4. Record deviations', 'measured minus reference'],
         ['5. Inspect wiring', 'terminals, moisture, cables']]
for i, st in enumerate(steps):
    y = 66 + i * 84
    s.box(40, y, 340, 62, st, L if i % 2 == 0 else '#ffffff', A, size=17)
    if i < 4: s.ar(210, y + 62, 210, y + 82, A2)
s.box(450, 66, 320, 130, ['Example at 100°C', 'Rt = 100 (1 + 0.00385 × 100)', '= 138.5 Ω'], '#ffffff', A2, size=18)
s.ar(380, 433, 448, 433, A2)
s.dia(580, 433, 260, 110, ['Within', 'tolerance?'], '#fff7e6', A2, 18)
s.ar(580, 378, 580, 334, GREEN); s.t(596, 362, 'Yes', 17, GREEN, 'bold', 'start')
s.box(450, 250, 320, 82, ['Pass', 'record and return to service'], '#dcfce7', GREEN, size=18)
s.ar(580, 488, 580, 512, RED); s.t(596, 506, 'No', 17, RED, 'bold', 'start')
s.box(410, 514, 380, 70, ['Check lead R, drift, moisture', 'then repeat the reading'], '#fee2e2', RED, size=17)
fig(slug, 'pt100-rtd-calibration-process-flowchart',
    'PT100 RTD calibration process flowchart from stabilizing temperature to tolerance check',
    'Diagram by Instrumentation Blog of the five PT100 calibration steps, the 138.5 Ω check at 100°C and what to do when the deviation is out of tolerance.',
    'PT100 Calibration Process', s.svg())

s = S(520, 'PT100 resistance versus temperature, linear formula against Callendar Van Dusen values')
s.head('PT100 Resistance: Linear vs Full Equation', A2)
X = lambda t: 110 + (t + 100) / 400 * 630
Y = lambda r: 420 - (r - 50) / 170 * 330
for r in (60, 100, 140, 180, 220):
    s.ln(110, Y(r), 740, Y(r), '#e5e7eb', 1); s.t(100, Y(r) + 6, str(r), 17, GREY, 'normal', 'end')
for t in (-100, 0, 100, 200, 300):
    s.t(X(t), 446, str(t).replace('-', '−'), 17, GREY)
s.ln(110, 90, 110, 420, '#1a2b4a', 2); s.ln(110, 420, 740, 420, '#1a2b4a', 2)
s.t(118, 76, 'Resistance in Ω', 17, A2, 'bold', 'start')
s.t(425, 472, 'Temperature in °C', 17, A2, 'bold')
s.pl([(X(-100), Y(100 * (1 - 0.385))), (X(300), Y(215.5))], GREY, 2.5, False, '8 6')
pts = [(-100, 60.26), (0, 100.0), (100, 138.51), (200, 175.86), (300, 212.05)]
s.pl([(X(t), Y(r)) for t, r in pts], A, 3.5, False)
for t, r in pts: dot(s, X(t), Y(r), A2, 6)
for t, r in pts[1:4]: s.t(X(t) + 16, Y(r) + 24, f'{r:.2f} Ω', 17, A2, 'bold', 'start')
s.t(X(-100) + 40, Y(60.26) + 10, '60.26 Ω', 17, A2, 'bold', 'start')
s.box(470, 300, 290, 105, ['At 300°C', 'linear 215.5 Ω, full 212.05 Ω', 'difference about 3.4 Ω'], '#ffffff', A, size=17)
s.ln(150, 500, 200, 500, A, 3.5); s.t(210, 506, 'Callendar Van Dusen', 17, A2, 'normal', 'start')
s.ln(450, 500, 500, 500, GREY, 2.5, '8 6'); s.t(510, 506, 'Linear, α = 0.00385', 17, GREY, 'normal', 'start')
fig(slug, 'pt100-rtd-calibration-resistance-chart',
    'PT100 resistance chart from minus 100 to 300°C, linear formula vs Callendar Van Dusen',
    'Diagram by Instrumentation Blog plotting PT100 resistance from the Callendar Van Dusen equation against the linear formula, which reads about 3.4 Ω high at 300°C.',
    'RTD Resistance Formula: Callendar Van Dusen Equation for PT100', s.svg())

# ================= 2. Reverse polarity protection =================
slug = 'reverse-polarity-protection-circuits'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

s = S(470, 'P channel MOSFET reverse polarity protection on the high side with gate resistor and Zener clamp')
s.head('P Channel MOSFET Reverse Polarity Protection', A2)
s.ln(55, 240, 105, 240, A2, 4); s.ln(68, 256, 92, 256, A2, 4)
s.t(118, 246, '+', 20, A2, 'bold', 'start'); s.t(118, 274, '−', 20, A2, 'bold', 'start')
s.pl([(80, 240), (80, 130), (290, 130)], A2, 3, False)
s.pl([(80, 256), (80, 380), (690, 380), (690, 300)], A2, 3, False)
s.box(290, 100, 160, 60, ['P channel', 'MOSFET'], L, A, size=18)
s.t(282, 122, 'D', 17, A2, 'bold', 'end'); s.t(458, 122, 'S', 17, A2, 'bold', 'start'); s.t(380, 186, 'G', 17, A2, 'bold', 'start')
s.ln(450, 130, 620, 130, A2, 3)
s.box(620, 100, 140, 200, ['Load', 'regulators,', 'ICs and', 'capacitors'], '#ffffff', A2, size=17)
s.ln(370, 160, 370, 220, A2, 2.5); dot(s, 370, 220, A2)
rect(s, 352, 250, 36, 70, '#ffffff', A2, 2.5, 3)
s.ln(370, 220, 370, 250, A2, 2.5); s.ln(370, 320, 370, 380, A2, 2.5); dot(s, 370, 380, A2)
s.t(398, 292, 'Resistor', 17, A2, 'normal', 'start')
s.pl([(370, 220), (520, 220), (520, 210)], A2, 2.5, False)
rect(s, 502, 160, 36, 50, '#ede9fe', A, 2.5, 3)
s.ln(520, 160, 520, 130, A2, 2.5); dot(s, 520, 130, A2)
s.t(520, 245, 'Zener clamp', 17, A2, 'bold')
s.ar(150, 110, 260, 110, GREEN, 3); s.t(205, 96, 'Normal current', 17, GREEN, 'bold')
s.t(230, 410, 'Ground return', 17, GREY)
s.t(400, 450, 'Reversed supply: gate to source voltage has the wrong sign, so the channel stays off', 17, GREY)
fig(slug, 'reverse-polarity-protection-p-channel-mosfet-diagram',
    'Reverse polarity protection circuit with a P channel MOSFET, gate resistor and Zener clamp',
    'Diagram by Instrumentation Blog of a high side P channel MOSFET with drain toward the supply, source toward the load and a Zener clamp on the gate.',
    'P Channel MOSFET on the High Side', s.svg())

s = S(560, 'Flowchart for choosing a reverse polarity protection circuit by load current and backflow need')
s.head('Choosing a Reverse Polarity Protection Circuit', A2)
s.box(200, 58, 400, 62, ['1. Know the current', 'list normal and peak load current'], L, A, size=18)
s.ar(400, 120, 400, 143, A2)
s.dia(400, 200, 300, 110, ['Load up to', 'about 3 A?'], '#fff7e6', A2, 18)
s.ar(550, 200, 598, 200, GREEN); s.t(574, 190, 'Yes', 17, GREEN, 'bold')
s.box(600, 165, 180, 70, ['Series', 'Schottky diode'], '#ffffff', A, size=18)
s.ar(400, 255, 400, 278, RED); s.t(414, 272, 'No', 17, RED, 'bold', 'start')
s.dia(400, 340, 300, 120, ['Automotive or', 'block backflow?'], '#fff7e6', A2, 18)
s.ar(550, 340, 598, 340, GREEN); s.t(574, 330, 'Yes', 17, GREEN, 'bold')
s.box(600, 305, 180, 70, ['Ideal diode', 'controller IC'], '#ffffff', A, size=18)
s.ar(400, 400, 400, 428, RED); s.t(414, 420, 'No', 17, RED, 'bold', 'start')
s.box(250, 430, 300, 62, ['P channel MOSFET', 'on the high side'], '#ffffff', A, size=18)
s.box(20, 170, 180, 200, ['No drop option', 'shunt diode', 'and fuse,', 'fuse blows', 'on reversal'], L, A2, size=17)
s.t(400, 535, 'Then size parts, clamp the gate and reverse the supply on the bench to test', 17, GREY)
fig(slug, 'reverse-polarity-protection-circuit-selection-flowchart',
    'Reverse polarity protection selection flowchart for Schottky diode, P channel MOSFET or ideal diode IC',
    'Diagram by Instrumentation Blog showing how load current and the need to block backflow decide between a Schottky diode, a P channel MOSFET and an ideal diode controller.',
    'Choosing the Right Reverse Polarity Protection Circuit', s.svg())

s = S(470, 'Power loss and efficiency of a Schottky diode and a MOSFET at 12 V and 5 A')
s.head('Diode vs MOSFET Loss at 12 V and 5 A', A2)
s.t(400, 72, 'Schottky Vf = 0.5 V, MOSFET Rds on = 10 mΩ', 17, GREY)
s.t(40, 108, 'Schottky diode', 18, A2, 'bold', 'start')
rect(s, 200, 90, 500, 34, A, A2, 1, 4); s.t(710, 114, '2.50 W', 18, A2, 'bold', 'start')
s.t(40, 168, 'MOSFET', 18, A2, 'bold', 'start')
rect(s, 200, 150, 50, 34, '#a78bfa', A2, 1, 4); s.t(260, 174, '0.25 W', 18, A2, 'bold', 'start')
s.box(40, 215, 350, 80, ['Diode stage efficiency', '95.83 percent'], L, A, size=18)
s.box(410, 215, 350, 80, ['MOSFET stage efficiency', '99.58 percent'], '#dcfce7', GREEN, size=18)
s.box(40, 320, 720, 110, ['Diode loss = I × Vf = 5 × 0.5 = 2.50 W', 'MOSFET loss = I² × Rds on = 5² × 0.010 = 0.25 W',
                          '24 V and 2 A: 0.9 W diode vs 0.08 W MOSFET'], '#ffffff', A2, size=18)
s.t(400, 456, 'Diode loss grows with current, MOSFET loss with current squared', 17, GREY)
fig(slug, 'reverse-polarity-protection-power-loss-infographic',
    'Reverse polarity protection power loss of a Schottky diode vs a MOSFET at 5 A',
    'Diagram by Instrumentation Blog comparing 2.50 W diode loss with 0.25 W MOSFET loss at 12 V and 5 A, plus the 24 V, 2 A example from the article.',
    'Power Loss Formula for Diode and MOSFET', s.svg())

# ================= 3. Shielded cable and twisted pair =================
slug = 'shielded-cable-and-twisted-pair'
A, A2, L = '#0e7490', '#164e63', '#ecfeff'

def stp(s, y0, x1=190, x2=610):
    rect(s, x1, y0, x2 - x1, 60, '#f1f5f9', '#64748b', 3, 26, ' stroke-dasharray="10 5"')
    yc = y0 + 30
    p1 = [(x, yc + 12 * math.sin(2 * math.pi * (x - x1 - 10) / 40)) for x in range(x1 + 10, x2 - 9, 2)]
    p2 = [(x, yc - 12 * math.sin(2 * math.pi * (x - x1 - 10) / 40)) for x in range(x1 + 10, x2 - 9, 2)]
    s.pl(p1, RED, 2.5, False); s.pl(p2, '#1d4ed8', 2.5, False)
    s.ln(170, yc, x1 + 10, yc, RED, 2.5); s.ln(x2 - 10, yc, 630, yc, RED, 2.5)

s = S(490, 'Shield grounding of shielded twisted pair, one end compared with both ends')
s.head('Cable Shield Grounding: One End vs Both Ends', A2)
s.t(400, 78, '1. Analog signal: shield grounded at one end only', 18, GREEN, 'bold')
s.box(30, 110, 140, 80, ['Field', 'sensor'], L, A, size=18)
s.box(630, 110, 140, 80, ['Control', 'room input'], L, A, size=18)
stp(s, 120)
s.ln(600, 180, 600, 205, '#64748b', 2.5); gnd(s, 600, 205)
s.t(250, 208, 'Shield open here', 17, GREY)
s.t(480, 230, 'No shield current', 17, GREEN, 'bold')
s.t(400, 290, '2. Both ends grounded: shield current flows', 18, RED, 'bold')
s.box(30, 320, 140, 80, ['Field', 'sensor'], L, A, size=18)
s.box(630, 320, 140, 80, ['Control', 'room input'], L, A, size=18)
stp(s, 330)
s.ln(210, 390, 210, 420, '#64748b', 2.5); gnd(s, 210, 420)
s.ln(590, 390, 590, 420, '#64748b', 2.5); gnd(s, 590, 420)
s.ar(270, 412, 530, 412, RED, 3); s.t(400, 442, 'Shield current induces noise', 17, RED, 'bold')
s.t(210, 474, 'Ground A', 17, A2, 'bold'); s.t(590, 474, 'Ground B', 17, A2, 'bold')
s.t(400, 474, 'different potentials', 17, GREY)
fig(slug, 'shielded-cable-and-twisted-pair-grounding-diagram',
    'Shielded cable and twisted pair grounding diagram, shield grounded at one end vs both ends',
    'Diagram by Instrumentation Blog showing an analog shield grounded at one end only, and how grounding both ends lets a ground potential difference drive shield current.',
    'Grounding a Cable Shield: One End vs Both Ends', s.svg())

s = S(550, 'Flowchart for twisting and shield grounding decisions on signal cables')
s.head('Which Noise Fix Does Your Cable Need?', A2)
s.box(200, 58, 400, 62, ['Plan the signal cable', 'shielded twisted pair as baseline'], L, A, size=18)
s.ar(400, 120, 400, 138, A2)
s.dia(400, 195, 340, 110, ['Near VFD or', 'motor feeder?'], '#fff7e6', A2, 18)
s.ar(570, 195, 608, 195, GREEN); s.t(588, 185, 'Yes', 17, GREEN, 'bold')
s.box(610, 160, 180, 70, ['Twist tightly', 'magnetic noise'], '#ffffff', A, size=18)
s.pl([(700, 230), (700, 282), (412, 282)], A2)
s.ar(400, 250, 400, 298, A2); s.t(414, 268, 'No', 17, RED, 'bold', 'start')
s.dia(400, 360, 340, 120, ['Analog signal', 'up to 1 MHz?'], '#fff7e6', A2, 18)
s.pl([(230, 360), (200, 360), (200, 448)], GREEN); s.t(186, 410, 'Yes', 17, GREEN, 'bold', 'end')
s.pl([(570, 360), (600, 360), (600, 448)], RED); s.t(614, 410, 'No', 17, RED, 'bold', 'start')
s.box(60, 450, 280, 62, ['Ground at one end', 'avoid shield current'], '#dcfce7', GREEN, size=18)
s.box(460, 450, 280, 62, ['Digital or power', 'both ends acceptable'], '#ffffff', A, size=18)
s.t(400, 538, 'Never leave a shield floating at both ends', 17, GREY)
fig(slug, 'shielded-cable-and-twisted-pair-noise-flowchart',
    'Shielded twisted pair decision flowchart for magnetic noise and shield grounding',
    'Diagram by Instrumentation Blog deciding when to twist tightly near VFDs and motor feeders, and when a shield is grounded at one end or both ends.',
    'Shielded Cable and Twisted Pair: Which Noise Each One Stops', s.svg())

s = S(460, 'Twisted pair cancelling magnetic field noise with equal and opposite induced voltages')
s.head('How Twisting Cancels Magnetic Noise', A2)
rect(s, 60, 66, 680, 32, A2, A2, 1, 6)
s.t(400, 89, 'Nearby power cable with a changing magnetic field', 17, '#ffffff', 'bold')
for x in (130, 250, 370, 490, 610):
    s.ar(x, 102, x, 140, '#64748b', 2)
p1 = [(x, 200 + 30 * math.sin(2 * math.pi * (x - 100) / 120)) for x in range(100, 701, 3)]
p2 = [(x, 200 - 30 * math.sin(2 * math.pi * (x - 100) / 120)) for x in range(100, 701, 3)]
s.pl(p1, RED, 3, False); s.pl(p2, '#1d4ed8', 3, False)
for i in range(10):
    x = 130 + i * 60
    s.t(x, 207, '+' if i % 2 == 0 else '−', 22, RED if i % 2 == 0 else '#1d4ed8', 'bold')
s.t(400, 268, 'Each twist flips the loop, so induced voltages cancel', 17, A2, 'bold')
s.box(40, 290, 350, 120, ['Parallel wires', 'large loop area', 'induced noise adds up'], '#fee2e2', RED, size=18)
s.box(410, 290, 350, 120, ['Twisted pair', 'small loop area', 'noise cancels'], '#dcfce7', GREEN, size=18)
s.t(400, 442, 'A differential input also rejects common mode noise', 17, GREY)
fig(slug, 'shielded-cable-and-twisted-pair-cancellation-infographic',
    'Twisted pair cancelling magnetic noise with alternating plus and minus induced voltages',
    'Diagram by Instrumentation Blog showing how each twist reverses the loop so equal and opposite induced voltages cancel, compared with untwisted parallel wires.',
    'How Twisted Pair Cancels Magnetic Field Noise', s.svg())

# ================= 4. Thermocouple mV to temperature =================
slug = 'thermocouple-mv-to-temperature'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'

s = S(470, 'Type K thermocouple circuit with hot junction, cold junction at the terminals and a millivolt meter')
s.head('Thermocouple Circuit and Cold Junction', A2)
rect(s, 30, 100, 170, 190, '#ffedd5', A, 2.5, 10)
s.t(110, 130, 'Furnace', 18, A2, 'bold')
s.pl([(180, 200), (240, 180), (470, 180)], A, 3.5, False)
s.pl([(180, 200), (240, 220), (470, 220)], '#1d4ed8', 3.5, False)
dot(s, 180, 200, A2, 7)
s.t(340, 164, 'Type K wire pair', 17, A2, 'bold')
rect(s, 470, 160, 60, 80, '#e5e7eb', '#374151', 2.5, 4)
dot(s, 500, 180, '#374151', 6); dot(s, 500, 220, '#374151', 6)
rect(s, 482, 250, 36, 20, '#fde68a', A2, 2, 3)
s.t(500, 294, 'CJC sensor', 17, A2)
s.ln(530, 180, 620, 180, '#b45309', 3); s.ln(530, 220, 620, 220, '#b45309', 3)
s.t(575, 166, 'Copper', 17, GREY)
s.box(620, 140, 150, 120, ['Meter', '12.000 mV'], '#ffffff', A2, size=20)
s.box(30, 330, 230, 90, ['Hot junction', 'T hot = 319.1°C'], L, A, size=18)
s.box(285, 330, 230, 90, ['Cold junction', '25°C = 1.000 mV'], L, A, size=18)
s.box(540, 330, 230, 90, ['Measured', '12.000 mV'], L, A, size=18)
s.t(400, 452, 'E total = 12.000 + 1.000 = 13.000 mV, then look up the table', 17, GREY)
fig(slug, 'thermocouple-mv-to-temperature-circuit-diagram',
    'Thermocouple mV to temperature circuit with hot junction, cold junction and meter',
    'Diagram by Instrumentation Blog of a Type K loop reading 12.000 mV with terminals at 25°C, where 1.000 mV is added before the table lookup.',
    'Cold Junction Compensation Formula and Method', s.svg())

s = S(580, 'Six step thermocouple millivolt to temperature conversion with the Type K solved example')
s.head('Six Steps With the Type K Example', A2)
rows = [('1. Identify the type', 'Type K from the tag'),
        ('2. Measure the mV', 'reads 12.000 mV'),
        ('3. Read terminal temperature', 'terminals at 25°C'),
        ('4. Convert cold junction', 'E(25°C) = 1.000 mV'),
        ('5. Add the voltages', '12.000 + 1.000 = 13.000 mV'),
        ('6. Look up temperature', '13.000 mV ≈ 319.1°C')]
for i, (a, b) in enumerate(rows):
    y = 64 + i * 78
    s.box(40, y, 360, 56, [a], L if i % 2 == 0 else '#ffffff', A, size=18)
    s.box(440, y, 330, 56, [b], '#ffffff', A2, size=18, bold_first=(i == 5))
    s.ln(400, y + 28, 440, y + 28, GREY, 2, '5 4')
    if i < 5: s.ar(220, y + 56, 220, y + 76, A2)
s.t(400, 556, 'Add voltages, never temperatures: the wrong method gives about 320°C', 17, GREY)
fig(slug, 'thermocouple-mv-to-temperature-steps-flowchart',
    'Thermocouple mV to temperature conversion flowchart with Type K 12 mV solved example',
    'Diagram by Instrumentation Blog of the six conversion steps applied to a Type K reading of 12.000 mV at 25°C terminals, giving 319.1°C.',
    'Solved Example: Thermocouple mV to Temperature for Type K', s.svg())

s = S(530, 'NIST ITS 90 thermocouple output for Type K, J and T from 0 to 1000 degrees C')
s.head('Type K, J and T Output vs Temperature', A2)
X = lambda t: 100 + t / 1000 * 640
Y = lambda v: 440 - v / 60 * 360
for v in (0, 20, 40, 60):
    s.ln(100, Y(v), 740, Y(v), '#e5e7eb', 1); s.t(90, Y(v) + 6, str(v), 17, GREY, 'normal', 'end')
for t in (0, 200, 400, 600, 800, 1000): s.t(X(t), 466, str(t), 17, GREY)
s.ln(100, 80, 100, 440, '#1a2b4a', 2); s.ln(100, 440, 740, 440, '#1a2b4a', 2)
s.t(108, 72, 'mV', 17, A2, 'bold', 'start')
K = [(0, 0), (100, 4.096), (200, 8.138), (300, 12.209), (400, 16.397), (500, 20.644), (600, 24.905), (700, 29.129), (800, 33.275), (1000, 41.276)]
J = [(0, 0), (100, 5.269), (200, 10.779), (300, 16.327), (400, 21.848), (500, 27.393), (600, 33.102), (700, 39.132), (800, 45.494), (1000, 57.953)]
T = [(0, 0), (100, 4.279), (200, 9.288), (300, 14.862), (400, 20.872)]
for d, c in ((J, '#1d4ed8'), (K, A), (T, GREEN)):
    s.pl([(X(t), Y(v)) for t, v in d], c, 3.5, False)
s.t(700, 80, 'Type J', 18, '#1d4ed8', 'bold', 'end')
s.t(700, 262, 'Type K', 18, A, 'bold', 'end')
s.t(340, 290, 'Type T', 18, GREEN, 'bold', 'end')
s.box(470, 330, 260, 100, ['At 100°C', 'K 4.096, J 5.269 mV', 'T 4.279 mV'], '#ffffff', A2, size=17)
s.t(420, 492, 'Hot junction °C, reference junction at 0°C', 17, A2, 'bold')
s.t(400, 518, 'Type T table stops at 400°C, Type K reaches 54.886 mV at 1370°C', 17, GREY)
fig(slug, 'thermocouple-mv-to-temperature-type-k-j-t-chart',
    'Thermocouple mV to temperature chart for Type K, J and T from NIST tables',
    'Diagram by Instrumentation Blog plotting NIST ITS 90 millivolt values for Type K, J and T thermocouples, showing the curves bend and differ by type.',
    'Thermocouple mV Table for Type K, J and T', s.svg())

# ================= 5. Thermowell U length =================
slug = 'thermowell-u-length-wake-frequency'
A, A2, L = '#1d4ed8', '#1e3a8a', '#eff6ff'

s = S(540, 'Thermowell cross section in a pipe showing U length, T length, root and tip diameter and vortex street')
s.head('Thermowell Dimensions in the Pipe', A2)
rect(s, 40, 250, 720, 220, '#dbeafe', 'none', 0)
rect(s, 40, 230, 720, 20, '#9ca3af', '#4b5563', 2)
rect(s, 40, 470, 720, 20, '#9ca3af', '#4b5563', 2)
s.ln(40, 360, 760, 360, GREY, 2, '10 6'); s.t(745, 380, 'Pipe centreline', 17, GREY, 'normal', 'end')
rect(s, 240, 120, 120, 20, '#cbd5e1', A2, 2.5)
s.raw(f'<polygon points="273,140 327,140 327,250 315,352 285,352 273,250" fill="#e2e8f0" stroke="{A2}" stroke-width="2.5"/>')
s.raw(f'<path d="M285 352 Q300 368 315 352" fill="#e2e8f0" stroke="{A2}" stroke-width="2.5"/>')
s.ln(292, 120, 292, 342, A2, 1.5, '5 4'); s.ln(308, 120, 308, 342, A2, 1.5, '5 4')
for x, y in ((380, 330), (440, 395), (500, 330), (560, 395), (620, 330)):
    circ(s, x, y, 14, 'none', A, 2.5)
s.t(600, 450, 'Vortex street', 17, A, 'bold')
s.ar(60, 440, 180, 440, A2, 3); s.t(120, 462, 'Flow V', 17, A2, 'bold')
dim(s, 220, 250, 220, 360, A2); s.t(205, 312, 'U length', 17, A2, 'bold', 'end')
dim(s, 220, 140, 220, 230, A2); s.t(205, 192, 'T length', 17, A2, 'bold', 'end')
s.ln(360, 130, 375, 130, GREY, 1.5); s.t(380, 136, 'Process connection', 17, GREY, 'normal', 'start')
s.ln(308, 170, 375, 170, GREY, 1.5); s.t(380, 176, 'Bore for sensor', 17, GREY, 'normal', 'start')
s.ln(327, 210, 375, 210, GREY, 1.5); s.t(380, 216, 'Root diameter, 27 mm example', 17, GREY, 'normal', 'start')
s.ln(285, 352, 240, 395, GREY, 1.5); s.t(236, 402, 'Tip diameter, 15 mm', 17, GREY, 'normal', 'end')
s.t(400, 520, 'Total length = T + U. Minimum U puts the tip at the pipe centreline', 17, GREY)
fig(slug, 'thermowell-u-length-dimensions-diagram',
    'Thermowell U length and T length cross section with root, tip, bore and vortex street',
    'Diagram by Instrumentation Blog of a thermowell in a pipe, marking U length from the inner wall, T length, bore, root and tip diameters and shed vortices.',
    'Thermowell Geometry: U-Length, T-Length and the Key Dimensions', s.svg())

s = S(580, 'Thermowell wake frequency worked example flowchart with frequency ratio check')
s.head('Wake Frequency Check, Water Example', A2)
s.box(100, 58, 600, 84, ['Inputs', 'V 2.5 m/s, water 998 kg/m³, 0.001 Pa·s', 'SS316, root 27 mm, tip 15 mm, U 150 mm'], L, A, size=18)
s.ar(400, 142, 400, 156, A2)
st = [['1. Reynolds number', 'Re = 998 × 2.5 × 0.015 ÷ 0.001 = 37,425'],
      ['2. Wake frequency', 'f wake = 0.22 × 2.5 ÷ 0.015 = 36.67 Hz'],
      ['3. Natural frequency', 'D avg 21 mm, E 193 GPa, f n ≈ 641 Hz'],
      ['4. Frequency ratio', 'FR = 641 ÷ 36.67 = 17.5']]
for i, b in enumerate(st):
    y = 158 + i * 76
    s.box(100, y, 600, 58, b, '#ffffff' if i % 2 == 0 else L, A, size=18)
    if i < 3: s.ar(400, y + 58, 400, y + 74, A2)
s.ar(400, 444, 400, 460, A2)
s.dia(400, 510, 260, 96, ['FR ≥ 2.2?'], '#fff7e6', A2, 18)
s.ar(530, 510, 578, 510, GREEN); s.t(554, 500, 'Yes', 17, GREEN, 'bold')
s.box(580, 478, 200, 64, ['Pass: safe', 'FR 17.5'], '#dcfce7', GREEN, size=18)
s.ar(270, 510, 222, 510, RED); s.t(246, 500, 'No', 17, RED, 'bold')
s.box(20, 478, 200, 64, ['Fail: shorten U', 'or stiffen well'], '#fee2e2', RED, size=18)
fig(slug, 'thermowell-u-length-wake-frequency-flowchart',
    'Thermowell U length wake frequency flowchart from Reynolds number to frequency ratio',
    'Diagram by Instrumentation Blog of the worked example: Re 37,425, wake frequency 36.67 Hz, natural frequency about 641 Hz and frequency ratio 17.5.',
    'Worked Example: Water Pipeline, DN100 Pipe', s.svg())

s = S(470, 'Thermowell frequency ratio zones with formulas and remedies when the ratio is too low')
s.head('Frequency Ratio Zones and Key Formulas', A2)
rect(s, 40, 90, 220, 50, RED, RED, 1); s.t(150, 122, 'Unsafe', 18, '#ffffff', 'bold')
rect(s, 260, 90, 120, 50, '#d97706', '#d97706', 1); s.t(320, 122, 'Marginal', 18, '#ffffff', 'bold')
rect(s, 380, 90, 380, 50, GREEN, GREEN, 1); s.t(570, 122, 'Safe', 18, '#ffffff', 'bold')
mx = 380 + (17.5 - 2.2) / (20 - 2.2) * 380
s.raw(f'<polygon points="{mx-9:.1f},74 {mx+9:.1f},74 {mx:.1f},88" fill="{A2}"/>')
s.t(mx - 14, 70, 'Example FR 17.5', 17, A2, 'bold', 'end')
for x, lab in ((40, '0'), (260, '2.0'), (380, '2.2'), (760, '20')):
    s.ln(x, 140, x, 150, '#1a2b4a', 2); s.t(x, 168, lab, 17, A2, 'bold')
s.box(40, 190, 230, 110, ['Wake frequency', 'f = St × V ÷ D', 'St ≈ 0.22'], L, A, size=18)
s.box(285, 190, 230, 110, ['Frequency ratio', 'FR = f n ÷ f wake', 'minimum 2.0'], L, A, size=18)
s.box(530, 190, 230, 110, ['U length effect', 'f n falls with U²', '2 × U gives f n ÷ 4'], L, A, size=18)
s.box(40, 320, 720, 130, ['If FR is too low', 'Reduce U length or increase root and tip diameter', 'Use a higher modulus material such as Inconel', 'Reduce the process velocity'], '#ffffff', A2, size=18)
fig(slug, 'thermowell-u-length-frequency-ratio-infographic',
    'Thermowell U length frequency ratio zones, unsafe below 2.0 and safe from 2.2',
    'Diagram by Instrumentation Blog of the frequency ratio zones used in the article, with the wake frequency formula, the U squared rule and fixes for a low ratio.',
    'The Key Formulas: Reynolds Number, Wake Frequency and Natural Frequency', s.svg())

# ================= 6. TTL vs CMOS =================
slug = 'ttl-vs-cmos-logic-families'
A, A2, L = '#059669', '#064e3b', '#ecfdf5'

s = S(510, 'CMOS inverter with PMOS to VDD, NMOS to ground and load capacitance at the output')
s.head('CMOS Inverter: One Transistor Always Off', A2)
s.ln(300, 80, 500, 80, A2, 3); s.t(295, 86, 'VDD', 17, A2, 'bold', 'end')
s.ln(400, 80, 400, 120, A2, 2.5)
s.box(340, 120, 120, 80, ['PMOS'], '#ffffff', A, size=18)
s.ln(400, 200, 400, 280, A2, 2.5); dot(s, 400, 240, A2)
s.box(340, 280, 120, 80, ['NMOS'], '#ffffff', A, size=18)
s.ln(400, 360, 400, 420, A2, 2.5)
s.ln(300, 420, 700, 420, A2, 3); s.t(500, 446, 'Ground', 17, A2, 'bold')
s.ln(120, 240, 300, 240, A2, 2.5); s.ln(300, 160, 300, 320, A2, 2.5); dot(s, 300, 240, A2)
s.ln(300, 160, 340, 160, A2, 2.5); s.ln(300, 320, 340, 320, A2, 2.5)
s.t(110, 246, 'Vin', 18, A2, 'bold', 'end')
s.ln(400, 240, 620, 240, A2, 2.5); dot(s, 620, 240, A2); s.t(520, 228, 'Vout', 18, A2, 'bold')
s.ln(620, 240, 620, 300, A2, 2.5); s.ln(595, 300, 645, 300, A2, 3); s.ln(595, 314, 645, 314, A2, 3); s.ln(620, 314, 620, 420, A2, 2.5)
s.t(656, 314, 'Load C', 17, A2, 'bold', 'start')
s.box(30, 100, 220, 110, ['CMOS', 'one PMOS and', 'one NMOS'], L, A, size=18)
s.box(560, 100, 220, 110, ['TTL instead', 'bipolar transistors', 'draw base current'], '#f1f5f9', '#64748b', size=18)
s.t(400, 476, 'Input high: NMOS on, PMOS off, output low', 17, GREY)
s.t(400, 500, 'Static current is almost zero, power is drawn when switching', 17, GREY)
fig(slug, 'ttl-vs-cmos-inverter-diagram',
    'TTL vs CMOS diagram of a CMOS inverter with PMOS, NMOS and load capacitance',
    'Diagram by Instrumentation Blog of a CMOS inverter where one MOSFET is always off, which is why CMOS draws almost no static current unlike TTL.',
    'What Is the TTL vs CMOS Comparison?', s.svg())

s = S(550, 'Flowchart for interfacing TTL and CMOS logic at 5 V in both directions')
s.head('Interfacing TTL and CMOS Safely', A2)
s.box(220, 56, 360, 56, ['Connect TTL and CMOS at 5 V'], L, A, size=18)
s.pl([(400, 112), (400, 128), (200, 128), (200, 148)], A2); s.pl([(400, 128), (600, 128), (600, 148)], A2)
left = [(['TTL to 74HC input', 'TTL high may be 2.4 V'], '#ffffff', A),
        (['74HC input', 'needs about 3.5 V'], '#ffffff', A),
        (['Not reliable', '2.4 V is below 3.5 V'], '#fee2e2', RED),
        (['Fix', '74HCT or pull up resistor'], '#dcfce7', GREEN)]
right = [(['CMOS to TTL input', '5 V CMOS high is ample'], '#ffffff', A),
         (['TTL needs', 'high above 2.0 V'], '#ffffff', A),
         (['At 3.3 V supply', 'check high meets 2.0 V'], '#ffffff', A),
         (['Works directly', 'normally no extra part'], '#dcfce7', GREEN)]
for col, x in ((left, 60), (right, 460)):
    for i, (ln_, f, c) in enumerate(col):
        y = 150 + i * 90
        s.box(x, y, 280, 62, ln_, f, c, size=18)
        if i < 3: s.ar(x + 140, y + 62, x + 140, y + 88, A2)
s.t(400, 530, '74HCT keeps CMOS power but uses TTL input thresholds', 17, GREY)
fig(slug, 'ttl-vs-cmos-interfacing-flowchart',
    'TTL vs CMOS interfacing flowchart for TTL to 74HC and CMOS to TTL connections',
    'Diagram by Instrumentation Blog showing why a 2.4 V TTL high may not reach a 74HC input, and why 5 V CMOS outputs drive TTL inputs directly.',
    'Interfacing TTL vs CMOS Safely', s.svg())

s = S(560, 'Logic level bands and noise margins for TTL and 74HC CMOS at 5 V')
s.head('Logic Levels and Noise Margins at 5 V', A2)
s.t(400, 64, 'Green valid input high, grey undefined, blue valid input low', 17, GREY)
V = lambda v: 450 - v * 72
def lvl(x, vih, vil, marks, nmh, nml):
    rect(s, x, V(5), 50, V(vih) - V(5), '#bbf7d0', A2, 1.5)
    rect(s, x, V(vih), 50, V(vil) - V(vih), '#e5e7eb', A2, 1.5)
    rect(s, x, V(vil), 50, V(0) - V(vil), '#bfdbfe', A2, 1.5)
    s.t(x + 25, 82, '5 V', 17, A2, 'bold'); s.t(x + 25, 474, '0 V', 17, A2, 'bold')
    for lab, v in marks:
        s.ln(x, V(v), x + 58, V(v), A2, 2.5); s.t(x + 62, V(v) + 6, lab, 17, A2, 'bold', 'start')
    for (a, b, lab) in (nmh, nml):
        s.ln(x + 160, V(a), x + 160, V(b), RED, 3); s.ln(x + 154, V(a), x + 166, V(a), RED, 2); s.ln(x + 154, V(b), x + 166, V(b), RED, 2)
        s.t(x + 172, (V(a) + V(b)) / 2 + 6, lab, 17, RED, 'bold', 'start')
lvl(100, 2.0, 0.8, [('VOH 2.4 V', 2.4), ('VIH 2.0 V', 2.0), ('VIL 0.8 V', 0.8), ('VOL 0.4 V', 0.4)], (2.4, 2.0, 'NM high 0.4 V'), (0.8, 0.4, 'NM low 0.4 V'))
lvl(460, 3.5, 1.5, [('VOH 4.9 V', 4.9), ('VIH 3.5 V', 3.5), ('VIL 1.5 V', 1.5), ('VOL 0.1 V', 0.1)], (4.9, 3.5, 'NM high 1.4 V'), (1.5, 0.1, 'NM low 1.4 V'))
s.t(220, 506, 'TTL at 5 V', 20, A2, 'bold'); s.t(590, 506, '74HC CMOS at 5 V', 20, A2, 'bold')
s.t(400, 542, 'NM high = VOH minus VIH, NM low = VIL minus VOL', 17, GREY)
fig(slug, 'ttl-vs-cmos-logic-levels-infographic',
    'TTL vs CMOS logic levels and noise margins of 0.4 V and 1.4 V',
    'Diagram by Instrumentation Blog of TTL and 74HC input and output levels at 5 V, giving noise margins of 0.4 V for TTL and 1.4 V for 74HC.',
    'Noise Margin Formula With Example', s.svg())

# ================= 7. Universal motor =================
slug = 'universal-motor-working-principle'
A, A2, L = '#be185d', '#831843', '#fdf2f8'

s = S(500, 'Universal motor cross section with stator, field winding, armature, commutator and brushes')
s.head('Universal Motor Parts', A2)
cx, cy = 300, 290
circ(s, cx, cy, 155, 'none', '#9ca3af', 30)
circ(s, cx, cy, 170, 'none', '#4b5563', 2); circ(s, cx, cy, 140, 'none', '#4b5563', 2)
rect(s, 165, 248, 38, 84, '#f9a8d4', A2, 2)
rect(s, 203, 235, 12, 110, '#9ca3af', '#4b5563', 2)
rect(s, 397, 248, 38, 84, '#f9a8d4', A2, 2)
rect(s, 385, 235, 12, 110, '#9ca3af', '#4b5563', 2)
circ(s, cx, cy, 75, '#fce7f3', A2, 2.5)
for k in range(12):
    a = k * math.pi / 6
    s.ln(cx + 50 * math.cos(a), cy + 50 * math.sin(a), cx + 75 * math.cos(a), cy + 75 * math.sin(a), A2, 1.5)
circ(s, cx, cy, 28, '#fcd34d', '#92400e', 2.5)
for k in range(8):
    a = k * math.pi / 4
    s.ln(cx + 10 * math.cos(a), cy + 10 * math.sin(a), cx + 28 * math.cos(a), cy + 28 * math.sin(a), '#92400e', 1.5)
rect(s, 288, 196, 24, 18, '#374151', '#111827', 2); rect(s, 288, 366, 24, 18, '#374151', '#111827', 2)
num(s, 300, 135, 1, A); num(s, 182, 290, 2, A); num(s, 250, 250, 3, A); num(s, 340, 290, 4, A); num(s, 340, 205, 5, A)
for i, txt in enumerate(['Laminated stator', 'Field winding', 'Armature', 'Commutator', 'Carbon brushes']):
    num(s, 545, 132 + i * 50, i + 1, A); s.t(570, 138 + i * 50, txt, 18, A2, 'bold', 'start')
s.box(520, 390, 260, 90, ['Series circuit', 'field and armature', 'carry the same current'], L, A, size=17)
fig(slug, 'universal-motor-parts-diagram',
    'Universal motor parts diagram with stator, field winding, armature, commutator and brushes',
    'Diagram by Instrumentation Blog of a universal motor cross section with its laminated stator, series field winding, armature, commutator and carbon brushes.',
    '6 Essential Parts of a Universal Motor', s.svg())

s = S(560, 'Triac phase angle speed control of a universal motor with RMS voltage values')
s.head('Triac Phase Angle Speed Control', A2)
st = [['1. AC supply', 'Vs = 230 V RMS'], ['2. Zero crossing', 'detected each half cycle'],
      ['3. Delay α', 'after the zero crossing'], ['4. Fire the triac', 'part of half cycle passes'],
      ['5. Motor speed', 'set by RMS voltage']]
for i, b in enumerate(st):
    y = 60 + i * 90
    s.box(40, y, 320, 62, b, L if i % 2 == 0 else '#ffffff', A, size=18)
    if i < 4: s.ar(200, y + 62, 200, y + 88, A2)
s.box(400, 60, 370, 90, ['Vrms = Vs × √(1 − α ÷ 180', '+ sin 2α ÷ 2π)'], '#ffffff', A2, size=18, bold_first=False)
rect(s, 400, 180, 370, 46, A2, A2, 1); s.t(470, 210, 'α', 18, '#ffffff', 'bold'); s.t(650, 210, 'Vrms at 230 V', 18, '#ffffff', 'bold')
for i, (a, v) in enumerate((('60°', 'about 206 V'), ('90°', '162.63 V'), ('120°', 'about 102 V'))):
    y = 226 + i * 50
    rect(s, 400, y, 370, 50, L if i % 2 == 0 else '#ffffff', A2, 1)
    s.t(470, y + 32, a, 18, A2, 'bold'); s.t(650, y + 32, v, 18, A2)
s.box(400, 400, 370, 82, ['Larger α gives', 'lower RMS voltage and speed'], L, A, size=18)
s.t(400, 540, 'Simple drills use a diac and RC network, better drives add tacho feedback', 17, GREY)
fig(slug, 'universal-motor-triac-speed-control-flowchart',
    'Universal motor triac speed control flowchart with firing angle and RMS voltage values',
    'Diagram by Instrumentation Blog of phase angle control: the triac fires α degrees after each zero crossing, giving 162.63 V RMS at 90 degrees from 230 V.',
    'Speed Control With a Triac', s.svg())

s = S(490, 'Torque of a 600 W universal motor at 18000 rpm against an induction motor at 2850 rpm')
s.head('Why a Small Motor Can Deliver 600 W', A2)
s.box(40, 58, 720, 76, ['T = P × 60 ÷ (2π × N)', '600 W at 18000 rpm: 600 × 60 ÷ (2π × 18000) = 0.318 N m'], L, A, size=18)
s.t(40, 178, 'Universal motor, 18000 rpm', 18, A2, 'bold', 'start')
rect(s, 40, 190, 0.318 / 2.0 * 600, 34, A, A2, 1, 4); s.t(40 + 0.318 / 2.0 * 600 + 12, 214, '0.318 N m', 18, A2, 'bold', 'start')
s.t(40, 262, 'Induction motor, 2850 rpm', 18, '#374151', 'bold', 'start')
rect(s, 40, 274, 600, 34, '#9ca3af', '#4b5563', 1, 4); s.t(652, 298, 'about 2.0 N m', 18, '#374151', 'bold', 'start')
for i, b in enumerate([['1000 to 15000', 'rpm range'], ['Up to 20000', 'rpm, high end'], ['55 to 80 %', 'efficiency'], ['About 2 ×', 'induction output']]):
    s.box(40 + i * 185, 335, 170, 90, b, '#ffffff', A, size=17)
s.t(400, 468, 'The same 600 W needs over six times the torque at induction motor speed', 17, GREY)
fig(slug, 'universal-motor-torque-infographic',
    'Universal motor torque at 18000 rpm compared with an induction motor of the same power',
    'Diagram by Instrumentation Blog comparing 0.318 N m for a 600 W universal motor at 18000 rpm with about 2.0 N m for an induction motor at 2850 rpm.',
    'Second Worked Example: Torque at Rated Speed', s.svg())

# ================= 8. Vacuum measurement =================
slug = 'vacuum-measurement-sensor-types'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'

s = S(500, 'Pirani gauge working principle, heat loss from a heated filament at higher and lower pressure')
s.head('Pirani Gauge: Heat Loss Tells Pressure', A2)
random.seed(7)
for (x0, n, fc, label) in ((90, 42, '#f97316', 'Higher pressure'), (470, 8, '#dc2626', 'Lower pressure')):
    rect(s, x0, 90, 240, 240, L, A2, 2.5, 16)
    zz = [(x0 + 120, 92), (x0 + 120, 120)]
    for k in range(12): zz.append((x0 + 110 + 20 * (k % 2), 130 + k * 14))
    zz.append((x0 + 120, 300)); zz.append((x0 + 120, 328))
    s.pl(zz, fc, 3.5 if n < 20 else 3, False)
    placed = 0
    while placed < n:
        x = x0 + 18 + random.random() * 204; y = 110 + random.random() * 200
        if abs(x - (x0 + 120)) < 30: continue
        dot(s, round(x, 1), round(y, 1), A, 5); placed += 1
    if n > 20:
        for y in (160, 220, 280):
            s.ar(x0 + 136, y, x0 + 170, y, RED, 2); s.ar(x0 + 104, y, x0 + 70, y, RED, 2)
    else:
        s.ar(x0 + 136, 220, x0 + 160, 220, RED, 2)
s.box(60, 350, 300, 84, ['Higher pressure', 'many molecules carry heat', 'filament cools'], '#ffffff', A, size=18)
s.box(440, 350, 300, 84, ['Lower pressure', 'few molecules', 'filament stays hotter'], '#ffffff', A, size=18)
s.ar(342, 210, 458, 210, A2, 3); s.t(400, 196, 'Pressure', 17, A2, 'bold'); s.t(400, 236, 'falls', 17, A2, 'bold')
s.t(400, 464, 'The filament resistance change is measured to indicate pressure', 17, GREY)
s.t(400, 488, 'Useful from about 1000 to 0.001 mbar, calibrated for air or nitrogen', 17, GREY)
fig(slug, 'vacuum-measurement-pirani-gauge-diagram',
    'Vacuum measurement with a Pirani gauge, heated filament losing heat to gas molecules',
    'Diagram by Instrumentation Blog of a Pirani gauge: at higher pressure more gas molecules cool the filament, at lower pressure it stays hotter and its resistance changes.',
    'Pirani Gauge Working Principle', s.svg())

s = S(560, 'Flowchart for choosing a Pirani, Penning or capacitance manometer vacuum gauge')
s.head('Choosing a Vacuum Gauge', A2)
s.box(250, 56, 300, 54, ['Choose a vacuum gauge'], L, A, size=18)
s.ar(400, 110, 400, 128, A2)
s.dia(400, 190, 300, 120, ['Gas independent', 'reference needed?'], '#fff7e6', A2, 18)
s.ar(550, 190, 588, 190, GREEN); s.t(568, 180, 'Yes', 17, GREEN, 'bold')
s.box(590, 145, 200, 90, ['Capacitance', 'manometer', '0.1 to 0.5 % FS'], '#dcfce7', GREEN, size=18)
s.ar(400, 250, 400, 278, RED); s.t(414, 270, 'No', 17, RED, 'bold', 'start')
s.dia(400, 340, 300, 120, ['Pressure above', '0.001 mbar?'], '#fff7e6', A2, 18)
s.ar(250, 340, 222, 340, GREEN); s.t(237, 330, 'Yes', 17, GREEN, 'bold')
s.box(20, 295, 200, 90, ['Pirani', '1000 to 0.001 mbar', '10 to 15 %'], '#ffffff', A, size=18)
s.ar(400, 400, 400, 438, RED); s.t(414, 424, 'No', 17, RED, 'bold', 'start')
s.box(250, 440, 300, 84, ['Penning', '0.01 to 0.0000001 mbar', '20 to 50 % of reading'], '#ffffff', A, size=18)
s.t(400, 550, 'Pirani and Penning need gas correction factors for gases other than nitrogen', 17, GREY)
fig(slug, 'vacuum-measurement-gauge-selection-flowchart',
    'Vacuum measurement gauge selection flowchart for Pirani, Penning and capacitance manometer',
    'Diagram by Instrumentation Blog choosing a vacuum gauge by gas independence and pressure, with the range and accuracy the article gives for each type.',
    'Pirani vs Penning vs Capacitance Manometer: Full Comparison', s.svg())

s = S(430, 'Pressure ranges of Pirani, Penning and capacitance manometer gauges on a log scale in mbar')
s.head('Vacuum Gauge Ranges in mbar', A2)
PX = lambda e: 80 + (3 - e) * 68
rect(s, PX(3), 100, PX(-3) - PX(3), 44, '#6366f1', A2, 1, 6); s.t((PX(3) + PX(-3)) / 2, 129, 'Pirani, 10 to 15 % of reading', 18, '#ffffff', 'bold')
rect(s, PX(-2), 170, PX(-7) - PX(-2), 44, A2, A2, 1, 6); s.t((PX(-2) + PX(-7)) / 2, 199, 'Penning, 20 to 50 %', 18, '#ffffff', 'bold')
rect(s, PX(3), 240, PX(-4) - PX(3), 44, '#0f766e', '#134e4a', 1, 6); s.t((PX(3) + PX(-4)) / 2, 269, 'Capacitance manometer, 0.1 to 0.5 % FS', 18, '#ffffff', 'bold')
s.ln(80, 316, 760, 316, '#1a2b4a', 2)
for e in range(3, -8, -1):
    s.ln(PX(e), 310, PX(e), 322, '#1a2b4a', 2)
    if e in (0, 1): s.t(PX(e), 346, '1' if e == 0 else '10', 17, A2, 'bold')
    else:
        ex = str(e).replace('-', '−')
        s.raw(f'<text x="{PX(e) - 4}" y="346" font-size="17" fill="{A2}" font-weight="bold" text-anchor="middle">10<tspan dy="-8" font-size="14">{ex}</tspan></text>')
s.t(420, 378, 'Pressure in mbar, deeper vacuum to the right', 17, A2, 'bold')
s.t(400, 412, 'Only the capacitance manometer is independent of gas type', 17, GREY)
fig(slug, 'vacuum-measurement-pressure-range-chart',
    'Vacuum measurement ranges of Pirani, Penning and capacitance manometer gauges in mbar',
    'Diagram by Instrumentation Blog of the pressure range of each gauge, Pirani from 1000 to 0.001 mbar, Penning to 10 to the minus 7 mbar.',
    'Vacuum Measurement: Three Gauge Types and Their Pressure Ranges', s.svg())

# ================= 9. Wet leg =================
slug = 'wet-leg-dry-leg-level-measurement'
A, A2, L = '#0369a1', '#0c4a6e', '#f0f9ff'

s = S(560, 'Closed tank DP level transmitter with a filled wet leg on the low side and the lower tap on the high side')
s.head('Wet Leg DP Level Arrangement', A2)
rect(s, 160, 80, 200, 340, '#ffffff', A2, 3, 14)
s.raw(f'<path d="M163 260 H357 V406 Q357 417 346 417 H174 Q163 417 163 406 Z" fill="#bae6fd" stroke="none"/>')
s.t(260, 180, 'Vapour space', 18, A2, 'bold'); s.t(260, 205, 'same pressure', 17, GREY); s.t(260, 228, 'on both taps', 17, GREY)
s.t(260, 340, 'Liquid SG 0.95', 18, A2, 'bold')
s.ln(360, 110, 520, 110, A2, 3); dot(s, 360, 110, A2)
rect(s, 520, 92, 60, 40, '#bae6fd', A2, 2.5, 6); s.t(550, 82, 'Seal pot', 17, A2, 'bold')
s.ln(550, 132, 550, 437, '#7dd3fc', 10); s.ln(545, 132, 545, 437, A2, 1.5); s.ln(555, 132, 555, 437, A2, 1.5)
s.t(568, 290, 'Wet leg, fill SG 1.0', 17, A2, 'bold', 'start')
s.pl([(360, 390), (450, 390), (450, 437)], A2, 3, False); dot(s, 360, 390, A2)
s.box(405, 437, 190, 64, ['DP transmitter', 'HP left, LP right'], L, A, size=17)
dim(s, 120, 110, 120, 390, A2); s.t(108, 256, 'H = 3 m', 18, A2, 'bold', 'end')
s.ln(560, 390, 630, 390, GREY, 1.5, '6 4'); s.ln(595, 437, 630, 437, GREY, 1.5, '6 4')
dim(s, 620, 390, 620, 437, A2); s.t(634, 420, 'e = 0.5 m', 17, A2, 'bold', 'start')
s.t(400, 538, 'The leg head is larger than the level head, so DP stays negative', 17, GREY)
fig(slug, 'wet-leg-dp-level-transmitter-diagram',
    'Wet leg DP level transmitter diagram with seal pot, filled reference leg and taps',
    'Diagram by Instrumentation Blog of a closed tank with a filled wet leg from a seal pot to the low side, tap spacing 3 m and transmitter 0.5 m below.',
    'How a Wet Leg Works', s.svg())

s = S(540, 'Six steps to calculate LRV and URV for a wet leg DP level transmitter with the article example')
s.head('6 Steps to Wet Leg LRV and URV', A2)
grid = [(20, 70, ['1. Dimensions', 'H = 3 m', 'e = 0.5 m']), (285, 70, ['2. Gravities', 'process SG 0.95', 'fill SG 1.0']),
        (550, 70, ['3. High side head', '(L + e) × 0.95']), (550, 250, ['4. Low side head', '(H + e) × 1.0', '= 3.5 m']),
        (285, 250, ['5. LRV and URV', 'LRV = −3025 mmH2O', 'URV = −175 mmH2O']), (20, 250, ['6. Check span', 'span = H × SGp', '= 2850 mmH2O'])]
for i, (x, y, b) in enumerate(grid):
    s.box(x, y, 230, 120, b, L if i % 2 == 0 else '#ffffff', A, size=18)
s.ar(250, 130, 283, 130, A2); s.ar(515, 130, 548, 130, A2); s.ar(665, 190, 665, 248, A2)
s.ar(550, 310, 517, 310, A2); s.ar(285, 310, 252, 310, A2)
s.box(20, 400, 760, 110, ['DP = (L + e) × SGp − (H + e) × SGw', 'LRV = 0.475 − 3.5 = −3.025 m, URV = 3.325 − 3.5 = −0.175 m', 'about −29.67 kPa to −1.72 kPa'], '#ffffff', A2, size=18)
fig(slug, 'wet-leg-lrv-urv-calculation-flowchart',
    'Wet leg LRV and URV calculation flowchart with the 3 m tank worked example',
    'Diagram by Instrumentation Blog of the six ranging steps for a wet leg, giving LRV minus 3025 mmH2O and URV minus 175 mmH2O for the article example.',
    '6 Essential Steps to Calculate LRV and URV', s.svg())

s = S(430, 'Wet leg and dry leg calibrated ranges for the same tank on one differential pressure scale')
s.head('Same Tank, Wet Leg vs Dry Leg Range', A2)
DX = lambda v: 400 + v * 680 / 7000
s.ln(400, 96, 400, 290, GREY, 2, '6 4')
rect(s, DX(-3025), 130, DX(-175) - DX(-3025), 44, A, A2, 1, 6); s.t((DX(-3025) + DX(-175)) / 2, 159, 'Wet leg, zero elevation', 18, '#ffffff', 'bold')
s.t(DX(-3025), 120, 'LRV −3025', 17, A2, 'bold', 'start'); s.t(DX(-175), 120, 'URV −175', 17, A2, 'bold', 'end')
rect(s, DX(475), 220, DX(3325) - DX(475), 44, '#d97706', '#92400e', 1, 6); s.t((DX(475) + DX(3325)) / 2, 249, 'Dry leg, zero suppression', 18, '#ffffff', 'bold')
s.t(DX(475), 210, 'LRV 475', 17, '#92400e', 'bold', 'start'); s.t(DX(3325), 210, 'URV 3325', 17, '#92400e', 'bold', 'end')
s.ln(60, 300, 740, 300, '#1a2b4a', 2)
for v in range(-3000, 3001, 1000):
    s.ln(DX(v), 294, DX(v), 306, '#1a2b4a', 2); s.t(DX(v), 326, str(v).replace('-', '−'), 17, A2)
s.t(400, 352, 'Differential pressure in mmH2O', 17, A2, 'bold')
s.box(160, 366, 480, 56, ['Span 2850 mmH2O = 3 m × 0.95 for both'], L, A, size=18)
fig(slug, 'wet-leg-vs-dry-leg-range-infographic',
    'Wet leg vs dry leg range chart showing negative LRV and URV against positive values',
    'Diagram by Instrumentation Blog of the same tank ranged with a wet leg, minus 3025 to minus 175 mmH2O, and a dry leg, 475 to 3325 mmH2O.',
    'Second Worked Example: Same Tank With a Dry Leg', s.svg())

# ================= 10. Zirconia oxygen analyzer =================
slug = 'zirconia-oxygen-analyzer-working-principle'
A, A2, L = '#a16207', '#713f12', '#fefce8'

s = S(520, 'Zirconia oxygen analyzer cell with flue gas and reference air sides, platinum electrodes and ion flow')
s.head('Zirconia Cell Working Principle', A2)
s.t(400, 72, 'Heated cell at 650°C, platinum electrode on each face', 17, GREY)
rect(s, 30, 96, 320, 320, '#f3f4f6', '#9ca3af', 1.5, 10)
rect(s, 430, 96, 340, 320, '#ecfeff', '#9ca3af', 1.5, 10)
rect(s, 360, 100, 60, 310, '#fde68a', A2, 2.5, 4)
rect(s, 351, 100, 9, 310, '#6b7280', '#374151', 1); rect(s, 420, 100, 9, 310, '#6b7280', '#374151', 1)
s.t(390, 262, 'ZrO2', 17, A2, 'bold')
s.t(190, 130, 'Flue gas side', 18, A2, 'bold'); s.t(190, 154, '2 % O2', 18, A2)
s.t(600, 130, 'Reference air', 18, '#0e7490', 'bold'); s.t(600, 154, '20.9 % O2', 18, '#0e7490')
random.seed(3)
for (x0, x1, n) in ((50, 320, 6), (460, 750, 26)):
    k = 0
    while k < n:
        x = x0 + random.random() * (x1 - x0); y = 175 + random.random() * 160
        if any(abs(y - yy) < 14 for yy in (220, 260, 300)): continue
        dot(s, round(x, 1), round(y, 1), RED, 5); k += 1
s.ar(480, 220, 432, 220, A2, 3); s.ar(480, 300, 432, 300, A2, 3)
s.ar(349, 220, 300, 220, A2, 3); s.ar(349, 300, 300, 300, A2, 3)
s.t(600, 375, 'Oxygen ions move to', 17, A2, 'bold'); s.t(600, 398, 'the low oxygen side', 17, A2, 'bold')
s.pl([(355, 410), (355, 440)], '#374151', 2.5, False); s.pl([(425, 410), (425, 440)], '#374151', 2.5, False)
s.box(310, 440, 160, 60, ['46.7 mV'], '#ffffff', A2, size=20)
s.t(190, 470, 'Nernst voltage', 17, GREY); s.t(620, 470, 'read by transmitter', 17, GREY)
fig(slug, 'zirconia-oxygen-analyzer-cell-diagram',
    'Zirconia oxygen analyzer cell diagram with reference air, flue gas and platinum electrodes',
    'Diagram by Instrumentation Blog of a heated ZrO2 cell with reference air at 20.9 percent and flue gas at 2 percent oxygen, producing about 46.7 mV.',
    'Zirconia Oxygen Analyzer Working Principle', s.svg())

s = S(610, 'Two point calibration procedure for a zirconia oxygen analyzer')
s.head('Zirconia Analyzer Calibration Steps', A2)
st = [['1. Reference air', 'clean dry instrument air'], ['2. Zero gas to sample port', '0 % or 2 % O2 in nitrogen'],
      ['3. Compare and adjust zero', 'to the certified value'], ['4. Span gas to sample port', '8 % O2 or air at 20.9 %'],
      ['5. Adjust span', 'if the reading differs'], ['6. Check cell impedance', 'high value means aged cell']]
for i, b in enumerate(st):
    y = 58 + i * 92
    s.box(40, y, 360, 62, b, L if i % 2 == 0 else '#ffffff', A, size=18)
    if i < 5: s.ar(220, y + 62, 220, y + 90, A2)
s.box(440, 150, 330, 150, ['Never connect', 'zero gas to the', 'reference port:', 'cell reads false high'], '#fee2e2', RED, size=18)
s.box(440, 340, 330, 130, ['Interval', '3 to 6 months in clean gas', '1 to 3 months if filter blinds', 'and after any probe work'], '#ffffff', A2, size=18)
fig(slug, 'zirconia-oxygen-analyzer-calibration-flowchart',
    'Zirconia oxygen analyzer calibration flowchart with zero gas, span gas and impedance check',
    'Diagram by Instrumentation Blog of two point zirconia analyzer calibration with zero and span gas on the sample port, and the calibration intervals from the article.',
    'Calibration Procedure for a Zirconia Oxygen Analyzer', s.svg())

s = S(525, 'Nernst equation output of a zirconia cell at 923 K against flue gas oxygen percent')
s.head('Cell Output vs Flue Gas Oxygen at 650°C', A2)
X = lambda p: 100 + p / 21 * 640
Y = lambda e: 430 - e * 4.25
Kc = 0.0496 * 923
for e in (0, 20, 40, 60, 80):
    s.ln(100, Y(e), 740, Y(e), '#e5e7eb', 1); s.t(90, Y(e) + 6, str(e), 17, GREY, 'normal', 'end')
for p in (0, 5, 10, 15, 20): s.t(X(p), 456, str(p), 17, GREY)
s.ln(100, 90, 100, 430, '#1a2b4a', 2); s.ln(100, 430, 740, 430, '#1a2b4a', 2)
s.t(108, 82, 'mV', 17, A2, 'bold', 'start')
pts = [(p / 10, Kc * math.log10(20.9 / (p / 10))) for p in range(5, 210, 2)] + [(20.9, 0)]
s.pl([(round(X(p), 1), round(Y(e), 1)) for p, e in pts], A, 3.5, False)
for p, e, lab, dx, dy, an in ((2, 46.7, '2 % = 46.7 mV', 14, -8, 'start'), (5, 28.4, '5 % = 28.4 mV', 16, -6, 'start')):
    dot(s, X(p), Y(e), A2, 6); s.t(X(p) + dx, Y(e) + dy, lab, 17, A2, 'bold', an)
dot(s, X(20.9), Y(0), A2, 6); s.t(730, 385, '20.9 % air = 0 mV', 17, A2, 'bold', 'end')
s.box(420, 90, 350, 90, ['EMF = 0.0496 × T × log (20.9 ÷ O2)', 'T = 923 K at 650°C'], '#ffffff', A2, size=17)
s.t(420, 488, 'Flue gas oxygen in percent', 17, A2, 'bold')
s.t(400, 514, 'Output falls as oxygen rises, the curve is logarithmic', 17, GREY)
fig(slug, 'zirconia-oxygen-analyzer-nernst-chart',
    'Zirconia oxygen analyzer Nernst curve, cell mV vs flue gas oxygen at 650°C',
    'Diagram by Instrumentation Blog plotting the Nernst equation at 923 K, with the worked examples of 46.7 mV at 2 percent and 28.4 mV at 5 percent oxygen.',
    'Nernst Equation: Worked Examples', s.svg())

if __name__ == '__main__': main()
