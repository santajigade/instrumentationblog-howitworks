import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'

def dot(s, x, y, c='#1a2b4a', r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke='#1a2b4a', sw=2.5, rx=0):
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def circ(s, x, y, r, fill='#ffffff', stroke='#1a2b4a', sw=2.5):
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def card(s, x, y, w, h, big, lines, c, fill='#ffffff', bsize=26):
    rect(s, x, y, w, h, fill, c, 2.5, 10)
    s.t(x + w / 2, y + 38, big, bsize, c, 'bold')
    for i, ln in enumerate(lines): s.t(x + w / 2, y + 68 + i * 23, ln, 17, '#1a2b4a')
def vflow(s, steps, x, y0, w, h, gap, fill1, fill2, stroke, size=17):
    for i, ln in enumerate(steps):
        y = y0 + i * (h + gap)
        s.box(x, y, w, h, ln, fill1 if i % 2 == 0 else fill2, stroke, size=size)
        if i < len(steps) - 1: s.ar(x + w / 2, y + h, x + w / 2, y + h + gap - 2, stroke)

# ================= 1. Pressure sensing lines =================
slug = 'what-are-pressure-sensing-lines'
A, A2, L = '#c2410c', '#7c2d12', '#ffedd5'

s = S(520, 'Pressure sensing lines slope for liquid service with transmitter below the tap and gas service with transmitter above')
s.head('Pressure Sensing Lines Slope: Liquid vs Gas Service', A2)
s.t(210, 74, 'Liquid service', 20, A, 'bold'); s.t(590, 74, 'Gas or steam service', 20, A, 'bold')
s.ln(400, 60, 400, 500, '#d1d5db', 2, '6 6')
# liquid: pipe on top, transmitter below
rect(s, 40, 100, 340, 44, L, A2, 2.5); s.t(330, 128, 'Pipe', 17, A2, 'bold')
s.ar(60, 122, 130, 122, A2)
s.pl([(110, 144), (110, 180), (290, 270), (290, 320)], A2, 4, False)
rect(s, 250, 320, 80, 56, '#ffffff', A2, 2.5, 8); s.t(290, 354, 'PT', 18, A2, 'bold')
for bx, by in [(150, 192), (190, 212), (230, 232)]: circ(s, bx, by - 14, 5, '#ffffff', A, 2)
s.ar(250, 210, 150, 160, A, 2.5)
s.t(40, 230, 'Bubbles', 17, A, 'bold', 'start'); s.t(40, 252, 'rise back', 17, A, 'bold', 'start')
s.t(210, 410, 'Transmitter below the tap', 17, A2, 'bold')
s.t(210, 434, 'Line falls 10 cm per metre', 17, GREY)
s.t(210, 458, 'from tap to transmitter', 17, GREY)
s.t(210, 488, 'No slope: fit a high point vent', 17, A, 'bold')
# gas: pipe at bottom, transmitter above
rect(s, 420, 300, 340, 44, L, A2, 2.5); s.t(470, 328, 'Pipe', 17, A2, 'bold')
s.ar(640, 322, 710, 322, A2)
s.pl([(520, 300), (520, 270), (690, 180), (690, 150)], A2, 4, False)
rect(s, 650, 94, 80, 56, '#ffffff', A2, 2.5, 8); s.t(690, 128, 'PT', 18, A2, 'bold')
for bx, by in [(570, 244), (610, 223), (650, 202)]: s.raw(f'<path d="M{bx} {by - 6} q 5 8 0 12 q -5 -4 0 -12 z" fill="{A}"/>')
s.ar(590, 270, 540, 296, A, 2.5)
s.t(430, 170, 'Condensate', 17, A, 'bold', 'start'); s.t(430, 192, 'drains back', 17, A, 'bold', 'start')
s.t(590, 410, 'Transmitter above the tap', 17, A2, 'bold')
s.t(590, 434, 'Line rises 10 cm per metre', 17, GREY)
s.t(590, 458, 'from tap to transmitter', 17, GREY)
s.t(590, 488, 'No slope: fit a low point drain', 17, A, 'bold')
fig(slug, 'pressure-sensing-lines-slope-liquid-gas-diagram',
    'pressure sensing lines slope diagram for liquid and gas service with vent and drain',
    'Diagram by Instrumentation Blog of impulse line slope at 10 cm per metre, so gas bubbles rise back in liquid service and condensate drains back in gas service.',
    'Proper Slope Requirement', s.svg())

s = S(600, 'Impulse line troubleshooting flowchart from symptom to cause and fix')
s.head('Impulse Line Fault Finding by Symptom', A2)
rows = [(['DP reads higher', 'than actual'], ['Void: air on low side', 'vent, blowdown, flush']),
        (['Slow response or', 'signal lost'], ['Blockage: deposits,', 'slurry, bent tubing']),
        (['Unstable, false', 'low pressure'], ['Leakage: check root,', 'isolation, equalizing valves']),
        (['Constant reading,', 'no response'], ['Freezing: repair heat', 'tracing and insulation'])]
s.box(40, 58, 720, 46, ['Pressure reading looks wrong: what is the symptom?'], L, A2, size=18)
for i, (sym, fix) in enumerate(rows):
    y = 130 + i * 112
    s.box(40, y, 300, 86, sym, '#ffffff', A2, size=18)
    s.ar(340, y + 43, 418, y + 43, A2); s.t(379, y + 33, 'Yes', 17, A2, 'bold')
    s.box(420, y, 340, 86, fix, L if i % 2 == 0 else '#ffffff', A, size=17)
    if i < 3: s.ar(190, y + 86, 190, y + 110, A2)
s.ln(190, 104, 190, 128, A2); s.ar(190, 104, 190, 128, A2)
fig(slug, 'pressure-sensing-lines-troubleshooting-flowchart',
    'impulse line troubleshooting flowchart for voids, blockage, leakage and freezing faults',
    'Diagram by Instrumentation Blog linking each impulse line symptom to its cause and fix, from trapped air and blockage to leaking valves and failed heat tracing.',
    'Pressure Sensing Line Problem Solving – Best Practices', s.svg())

s = S(500, 'Impulse line construction numbers: inner diameter, wall thickness, length and slope')
s.head('Impulse Line Construction Key Numbers', A2)
cards = [('1.5 to 2.0 cm', ['typical inner diameter', 'of the impulse line']), ('2 mm', ['usual wall thickness of', 'carbon steel tubing']),
         ('40 to 50 m', ['average impulse line', 'length in most plants']), ('Up to 300 m', ['length in special', 'applications']),
         ('10 cm per m', ['standard slope so gas', 'and liquid self drain']), ('1 length', ['continuous run to', 'cut leak points'])]
for i, (big, lines) in enumerate(cards):
    x = 40 + (i % 2) * 370; y = 60 + (i // 2) * 140
    card(s, x, y, 350, 122, big, lines, A if i % 2 == 0 else A2, L if i in (0, 3, 4) else '#ffffff')
fig(slug, 'pressure-sensing-lines-construction-numbers-infographic',
    'Pressure sensing lines construction numbers for diameter, wall thickness, length and slope',
    'Diagram by Instrumentation Blog of impulse line construction figures: 1.5 to 2.0 cm bore, 2 mm carbon steel wall, 40 to 50 m length and a 10 cm per metre slope.',
    'Construction and Installation of Impulse Lines', s.svg())

# ================= 2. Electrical control drawings =================
slug = 'free-training-electrical-control-drawings'
A, A2, L = '#7c3aed', '#4c1d95', '#ede9fe'

s = S(580, 'DOL motor starter power circuit and control circuit with stop, start, holding contact, contactor coil and overload')
s.head('DOL Motor Starter: Power and Control Circuit', A2)
s.t(150, 70, 'Power circuit', 20, A, 'bold'); s.t(535, 70, 'Control circuit', 20, A, 'bold')
for i, ph in enumerate(['L1', 'L2', 'L3']):
    x = 90 + i * 60
    s.t(x, 100, ph, 17, A2, 'bold')
    s.ln(x, 108, x, 420, A2, 2.5)
s.ln(90, 420, 128, 456, A2, 2.5); s.ln(210, 420, 172, 456, A2, 2.5)
for y0, nm, sub in [(130, 'MCB', 'breaker'), (230, 'K', 'main contacts'), (330, 'OL', 'overload relay')]:
    rect(s, 60, y0, 180, 60, L, A2, 2.5, 6)
    s.t(150, y0 + 26, nm, 18, A2, 'bold'); s.t(150, y0 + 48, sub, 17, A2)
circ(s, 150, 486, 40, '#ffffff', A2, 3); s.t(150, 493, 'M', 22, A2, 'bold')
s.t(150, 550, '3 phase motor', 17, GREY)
s.ln(300, 100, 300, 500, A2, 3); s.ln(770, 100, 770, 500, A2, 3)
s.t(300, 94, '230 V', 17, A2, 'bold'); s.t(770, 94, 'N', 17, A2, 'bold')
y = 170
s.ln(300, y, 320, y, A2); rect(s, 320, y - 22, 90, 44, L, A2, 2.5, 6); s.t(365, y + 6, 'OL NC', 17, A2, 'bold')
s.ln(410, y, 430, y, A2); rect(s, 430, y - 22, 80, 44, '#fee2e2', RED, 2.5, 6); s.t(470, y + 6, 'STOP', 17, RED, 'bold')
s.ln(510, y, 550, y, A2); rect(s, 550, y - 22, 80, 44, '#dcfce7', GREEN, 2.5, 6); s.t(590, y + 6, 'START', 17, GREEN, 'bold')
s.ln(630, y, 678, y, A2)
circ(s, 700, y, 22, '#ffffff', A2); s.t(700, y + 6, 'K', 18, A2, 'bold'); s.ln(722, y, 770, y, A2)
s.ln(530, y, 530, y + 80); s.ln(650, y, 650, y + 80)
s.ln(530, y + 80, 575, y + 80); s.ln(605, y + 80, 650, y + 80)
s.ln(575, y + 68, 575, y + 92); s.ln(605, y + 68, 605, y + 92)
dot(s, 530, y, A2); dot(s, 650, y, A2)
s.t(590, y + 120, 'K holding contact', 17, A2, 'bold')
s.t(470, y - 34, 'NC', 17, GREY); s.t(590, y - 34, 'NO', 17, GREY); s.t(700, y - 34, 'coil', 17, GREY)
s.t(535, 370, 'STOP and OL NC in series with the coil:', 17, GREY)
s.t(535, 394, 'either one opening drops out K', 17, GREY)
s.t(535, 450, 'START in parallel with K holding', 17, GREY)
s.t(535, 474, 'contact keeps the motor running', 17, GREY)
s.t(535, 540, 'Wire numbers on every link', 17, A, 'bold')
fig(slug, 'drawings-dol-motor-starter-power-control-circuit-diagram',
    'DOL motor starter wiring diagram with stop, start, holding contact, contactor coil and overload',
    'Diagram by Instrumentation Blog of a simple motor starter, with the power circuit from breaker to contactor, overload and motor beside the stop, start and holding contact logic.',
    'How to Draw Electrical Diagrams | Wiring Diagrams Explained', s.svg())

s = S(560, 'Four step flowchart for reading electrical drawings with common symbols legend')
s.head('How to Read Electrical Control Drawings', A2)
steps = [['1. Find the power supply', '230 V AC 1 phase or 415 V AC 3 phase'], ['2. Identify main equipment', 'motor, heater, pump, VFD, soft starter'],
         ['3. Trace current flow', 'breaker to contactor to OL to motor'], ['4. Understand the symbols', 'learn each symbol and its letter']]
vflow(s, steps, 40, 64, 420, 92, 28, L, '#ffffff', A2)
rect(s, 500, 64, 260, 452, '#ffffff', A, 2.5, 10)
s.t(630, 100, 'Symbol key', 20, A, 'bold')
circ(s, 545, 150, 22, '#ffffff', A2); s.t(545, 156, 'M', 17, A2, 'bold'); s.t(585, 156, 'Motor', 17, A2, 'normal', 'start')
rect(s, 523, 210, 44, 36, L, A2, 2.5, 4); s.t(545, 234, 'K', 17, A2, 'bold'); s.t(585, 234, 'Contactor', 17, A2, 'normal', 'start')
rect(s, 523, 290, 44, 36, L, A2, 2.5, 4); s.t(545, 314, 'OL', 17, A2, 'bold'); s.t(585, 314, 'Overload relay', 17, A2, 'normal', 'start')
rect(s, 523, 370, 44, 36, '#dcfce7', GREEN, 2.5, 4); s.t(545, 394, 'NO', 17, GREEN, 'bold'); s.t(585, 394, 'Start button, NO', 17, A2, 'normal', 'start')
rect(s, 523, 440, 44, 36, '#fee2e2', RED, 2.5, 4); s.t(545, 464, 'NC', 17, RED, 'bold'); s.t(585, 464, 'Stop button, NC', 17, A2, 'normal', 'start')
fig(slug, 'drawings-how-to-read-electrical-control-drawings-flowchart',
    'how to read electrical drawings flowchart from power supply to symbols, with symbol key',
    'Diagram by Instrumentation Blog of the four steps to read a control drawing, from the supply and main equipment to tracing current flow and learning the symbols.',
    'How to Read Electrical Drawings & Wiring Diagrams', s.svg())

s = S(480, 'Four types of electrical drawings compared: wiring diagram, schematic, single line diagram and panel layout')
s.head('4 Types of Electrical Drawings', A2)
cards = [('Wiring diagram', ['each wire between parts,', 'wire and terminal numbers']), ('Schematic', ['how the circuit works,', 'not the physical layout']),
         ('Single line diagram', ['one line for each circuit,', 'simplified power view']), ('Panel layout', ['physical position of', 'devices in the panel'])]
for i, (big, lines) in enumerate(cards):
    x = 40 + (i % 2) * 370; y = 64 + (i // 2) * 150
    card(s, x, y, 350, 130, big, lines, A if i % 2 == 0 else A2, L if i in (0, 3) else '#ffffff', 24)
s.box(40, 384, 720, 70, ['Learn schematics and wiring diagrams first:', 'schematic = logic, wiring diagram = real connections'], L, A2, size=18)
fig(slug, 'drawings-types-of-electrical-drawings-infographic',
    'types of electrical drawings: wiring diagram, schematic, single line diagram and panel layout',
    'Diagram by Instrumentation Blog comparing the four drawing types used in panel work, and why schematics show logic while wiring diagrams show real terminal connections.',
    'Types of Electrical Drawings', s.svg())

# ================= 3. Communication protocols in PLC =================
slug = 'communication-protocols-in-plc'
A, A2, L = '#0e7490', '#164e63', '#cffafe'

s = S(560, 'PLC network with Ethernet protocols to SCADA and HMI and fieldbus, serial and HART links to field devices')
s.head('Where Each PLC Communication Protocol Sits', A2)
s.box(80, 60, 260, 64, ['SCADA and HMI', 'operator level'], L, A2, size=18)
s.box(460, 60, 260, 64, ['IT and MES', 'OPC UA client'], '#ffffff', A2, size=18)
s.ln(40, 160, 760, 160, A, 5); s.t(400, 150, 'Ethernet: PROFINET, EtherNet/IP, Modbus TCP, OPC UA', 17, A2, 'bold')
s.ln(110, 124, 110, 160, A2, 3); s.ln(690, 124, 690, 160, A2, 3)
s.box(290, 200, 220, 70, ['PLC', 'controller'], A, A2, '#ffffff', 20)
s.ln(400, 160, 400, 200, A2, 3)
fields = [(40, 'Modbus RTU', 'RS 485', ['Energy', 'meters']), (230, 'PROFIBUS DP', 'fieldbus', ['Drives and', 'remote I/O']),
          (420, 'HART', 'on 4 to 20 mA', ['Smart', 'transmitter']), (610, 'DeviceNet', 'CAN bus', ['Sensors,', 'power + data'])]
s.ln(115, 310, 685, 310, A2, 3); s.ln(400, 270, 400, 310, A2, 3)
for x, p, med, dev in fields:
    cx = x + 75
    s.ln(cx, 310, cx, 326, A, 4); s.ln(cx, 382, cx, 420, A, 4)
    s.t(cx, 348, p, 17, A2, 'bold'); s.t(cx, 372, med, 17, GREY)
    s.box(x, 420, 150, 70, dev, '#ffffff', A2, size=17)
s.t(400, 530, 'Many protocols often work together in one plant', 17, A, 'bold')
fig(slug, 'communication-protocol-plc-network-layers-diagram',
    'dcs and PLC communication protocols network diagram from SCADA Ethernet to field devices',
    'Diagram by Instrumentation Blog of a PLC talking to SCADA over Ethernet and to meters, drives, smart transmitters and sensors over Modbus RTU, PROFIBUS DP, HART and DeviceNet.',
    'Understanding the Role of Communication Protocols in PLCs', s.svg())

s = S(600, 'Decision flowchart for choosing a PLC communication protocol by speed, process, utility and cost')
s.head('How to Choose a PLC Communication Protocol', A2)
ds = [(145, ['High speed', 'motion control?'], ['EtherCAT', 'microsecond sync, robots, CNC']),
      (262, ['Process plant with', 'analog instruments?'], ['HART or FOUNDATION Fieldbus', 'smart transmitter diagnostics']),
      (379, ['Substation or', 'utility SCADA?'], ['DNP3', 'RTUs over long distances']),
      (496, ['Building HVAC', 'and lighting?'], ['BACnet', 'BACnet/IP or MS/TP'])]
s.box(110, 50, 240, 40, ['Start: list the needs'], L, A2, size=18)
s.ar(230, 90, 230, 98, A2)
for cy, q, ans in ds:
    s.dia(230, cy, 250, 90, q, '#ffffff', A2, 17)
    s.ar(355, cy, 418, cy, A2); s.t(386, cy - 10, 'Yes', 17, A2, 'bold')
    s.box(420, cy - 42, 350, 84, ans, L, A, size=17)
    if cy < 490: s.ar(230, cy + 45, 230, cy + 70, A2); s.t(248, cy + 66, 'No', 17, A2, 'bold', 'start')
s.ar(230, 541, 230, 555, A2)
s.box(80, 556, 690, 38, ['No to all: Modbus RTU or TCP, simple, open and low cost'], '#ffffff', A, size=17, bold_first=False)
fig(slug, 'communication-protocol-plc-selection-flowchart',
    'Communication protocol selection flowchart for PLC: EtherCAT, HART, DNP3, BACnet or Modbus',
    'Diagram by Instrumentation Blog of a simple selection path for PLC networks, from EtherCAT for motion and HART for process plants to DNP3, BACnet and Modbus.',
    'How to Choose the Right PLC Communication Protocol', s.svg())

s = S(560, 'PLC communication protocols grouped by medium: serial, CAN, fieldbus, Ethernet and utility or building')
s.head('PLC Protocol Families by Medium', A2)
fam = [('Serial', [('Modbus RTU', 1), ('RS 485', 0), ('DF1', 1), ('point to point', 0)], A),
       ('CAN based', [('DeviceNet', 1), ('CANopen', 1), ('CAN bus', 1)], A2),
       ('Fieldbus', [('PROFIBUS DP', 1), ('PROFIBUS PA', 1), ('FOUNDATION', 1), ('Fieldbus', 0), ('HART', 1), ('on 4 to 20 mA', 0)], A),
       ('Ethernet', [('PROFINET', 1), ('EtherNet/IP', 1), ('EtherCAT', 1), ('Modbus TCP', 1), ('OPC UA', 1)], A2),
       ('Utility, BAS', [('DNP3', 1), ('utility SCADA', 0), ('BACnet', 1), ('buildings', 0)], A)]
xs = [40, 186, 332, 478, 624]
for (nm, items, c), x in zip(fam, xs):
    rect(s, x, 60, 136, 46, c, c, 2, 8); s.t(x + 68, 90, nm, 17, '#ffffff', 'bold')
    rect(s, x, 116, 136, 300, L if c == A else '#ffffff', c, 2.5, 8)
    for j, (it, bd) in enumerate(items): s.t(x + 68, 150 + j * 40, it, 17, A2, 'bold' if bd else 'normal')
s.t(400, 450, 'Choice depends on speed, distance, cost and architecture', 17, GREY)
s.box(40, 476, 720, 64, ['Ethernet APL is a physical layer for PROFINET,', 'EtherNet/IP and OPC UA in hazardous areas'], L, A2, size=17, bold_first=False)
fig(slug, 'communication-protocol-families-plc-infographic',
    'PLC protocols grouped as serial, CAN, fieldbus, Ethernet, utility and building networks',
    'Diagram by Instrumentation Blog grouping the PLC protocols in the article by medium, from Modbus RTU and DeviceNet to PROFIBUS, PROFINET, EtherCAT, DNP3 and BACnet.',
    '9. Fieldbus (General Concept)', s.svg())

# ================= 4. Pressure gauge and pressure transmitter =================
slug = 'pressure-gauge-and-pressure-transmitter'
A, A2, L = '#047857', '#064e3b', '#d1fae5'

s = S(520, 'Pressure gauge and pressure transmitter installed on one tapping point with root valve, 4 to 20 mA signal to PLC or DCS')
s.head('Gauge and Transmitter on One Tapping Point', A2)
rect(s, 40, 410, 720, 50, L, A2, 2.5); s.ar(60, 435, 150, 435, A2); s.t(105, 425, 'Flow', 17, A2, 'bold')
s.t(640, 442, 'Process pipe', 17, A2, 'bold')
s.ln(300, 410, 300, 340, A2, 4)
s.raw(f'<polygon points="288,372 312,372 300,356" fill="#ffffff" stroke="{A2}" stroke-width="2"/><polygon points="288,340 312,340 300,356" fill="#ffffff" stroke="{A2}" stroke-width="2"/>')
s.t(320, 362, 'Root valve', 17, GREY, 'normal', 'start')
s.ln(300, 340, 300, 300, A2, 4); s.ln(160, 300, 440, 300, A2, 4)
s.ln(160, 300, 160, 236, A2, 4); s.ln(440, 300, 440, 236, A2, 4)
circ(s, 160, 170, 66, '#ffffff', A2, 3)
for k in range(9):
    ang = math.radians(225 - k * 33.75)
    s.ln(160 + 52 * math.cos(ang), 170 - 52 * math.sin(ang), 160 + 62 * math.cos(ang), 170 - 62 * math.sin(ang), A2, 2)
s.ln(160, 170, 200, 135, RED, 3); dot(s, 160, 170, A2, 5)
s.t(160, 210, 'bar', 17, GREY)
s.t(160, 90, 'Pressure gauge', 18, A2, 'bold')
rect(s, 390, 120, 100, 116, L, A2, 3, 10); s.t(440, 168, 'PT', 22, A2, 'bold'); s.t(440, 194, 'powered', 17, A2)
s.t(440, 100, 'Transmitter', 18, A2, 'bold')
s.ar(490, 160, 610, 160, A, 3); s.t(550, 148, '4 to 20 mA', 17, A, 'bold')
s.box(612, 120, 148, 80, ['PLC or DCS', 'alarm, trip'], '#ffffff', A2, size=17)
s.t(160, 344, 'Local backup reading', 17, A, 'bold'); s.t(600, 260, 'System data to control room', 17, A, 'bold')
fig(slug, 'pressure-gauge-and-pressure-transmitter-same-tapping-diagram',
    'pressure gauge and pressure transmitter on one tapping with 4 to 20 mA to PLC',
    'Diagram by Instrumentation Blog of a gauge and a transmitter sharing one root valve, the gauge giving a local backup reading and the transmitter sending 4 to 20 mA to the PLC or DCS.',
    'Can Pressure Gauge and Pressure Transmitter Be Installed Together?', s.svg())

s = S(580, 'Selection flowchart: when to choose a pressure transmitter or a pressure gauge')
s.head('Pressure Gauge or Transmitter? Selection Flow', A2)
s.box(110, 50, 240, 44, ['New pressure point'], L, A2, size=18)
s.ar(230, 94, 230, 110, A2)
qs = [(160, ['Automation or', 'remote monitoring?']), (272, ['Safety interlock', 'or alarm needed?']), (384, ['High accuracy or', 'data logging?'])]
for cy, q in qs:
    s.dia(230, cy, 260, 96, q, '#ffffff', A2, 17)
    s.pl([(360, cy), (520, cy)], A2, 2.5, False); s.t(440, cy - 10, 'Yes', 17, A2, 'bold')
    s.ar(230, cy + 48, 230, cy + 62 if cy < 384 else 468, A2); s.t(248, cy + 66 if cy < 384 else cy + 74, 'No', 17, A2, 'bold', 'start')
s.ln(520, 160, 520, 384, A2, 2.5); s.ar(520, 272, 556, 272, A2)
s.box(560, 212, 200, 120, ['Pressure', 'transmitter', '4 to 20 mA,', 'HART, Modbus'], L, A, size=17)
s.box(60, 470, 340, 90, ['Pressure gauge', 'local indication, no power,', 'low budget, utility lines'], '#ffffff', A, size=17)
s.box(440, 470, 320, 90, ['Critical point?', 'fit both: gauge as local', 'backup, PT for control'], L, A2, size=17)
fig(slug, 'pressure-gauge-and-pressure-transmitter-selection-flowchart',
    'pressure gauge vs pressure transmitter selection flowchart for automation, interlocks and accuracy',
    'Diagram by Instrumentation Blog of the selection questions from the article: automation, safety interlocks, accuracy and data logging point to a transmitter, otherwise a gauge.',
    'When Should You Choose a Pressure Transmitter?', s.svg())

s = S(580, 'Comparison chart of pressure gauge and pressure transmitter by type, output, power, automation, logging, remote access and accuracy')
s.head('Pressure Gauge vs Transmitter Comparison', A2)
rowsx = [('Type', 'Mechanical', 'Electronic'), ('Output', 'Dial indication', '4 to 20 mA or digital'), ('Power supply', 'Not required', 'Required'),
         ('Automation', 'No', 'Yes'), ('Data logging', 'Not possible', 'Possible'), ('Remote access', 'No', 'Yes'), ('Accuracy', 'Moderate', 'High')]
rect(s, 230, 60, 260, 48, A2, A2, 2, 6); s.t(360, 91, 'Pressure gauge', 18, '#ffffff', 'bold')
rect(s, 500, 60, 260, 48, A, A, 2, 6); s.t(630, 91, 'Pressure transmitter', 18, '#ffffff', 'bold')
for i, (p, g, t) in enumerate(rowsx):
    y = 118 + i * 60
    fill = L if i % 2 == 0 else '#ffffff'
    rect(s, 40, y, 720, 52, fill, '#e5e7eb', 1, 4)
    s.t(56, y + 33, p, 18, A2, 'bold', 'start'); s.t(360, y + 33, g, 18, '#1a2b4a'); s.t(630, y + 33, t, 18, '#1a2b4a')
s.t(400, 564, 'Gauge = indication, transmitter = measurement + communication', 17, A, 'bold')
fig(slug, 'pressure-gauge-and-pressure-transmitter-comparison-chart',
    'pressure gauge vs pressure transmitter comparison chart: output, power, accuracy and remote access',
    'Diagram by Instrumentation Blog of the comparison table from the article, showing the mechanical gauge with dial output against the powered transmitter with a 4 to 20 mA signal.',
    'Comparison Table for Quick Reference', s.svg())

# ================= 5. NFPA 70E =================
slug = 'nfpa-70e-explained-electrical-safety'
A, A2, L = '#b91c1c', '#7f1d1d', '#fee2e2'

s = S(540, 'Approach boundaries around an exposed live part: limited approach, restricted approach and arc flash boundary')
s.head('NFPA 70E Approach Boundaries Around Live Parts', A2)
cx, cy = 70, 296
for r, c, fill in [(230, A, '#fef2f2'), (115, A2, L)]:
    s.raw(f'<path d="M{cx} {cy - r} A {r} {r} 0 0 1 {cx} {cy + r} Z" fill="{fill}" stroke="{c}" stroke-width="3"/>')
s.raw(f'<path d="M{cx} {cy - 175} A 175 175 0 0 1 {cx} {cy + 175}" fill="none" stroke="#7c3aed" stroke-width="3" stroke-dasharray="10 7"/>')
rect(s, 40, 256, 44, 80, '#fbbf24', A2, 3, 6)
s.raw(f'<path d="M68 268 L54 296 L70 296 L58 324" fill="none" stroke="{A2}" stroke-width="3"/>')
s.t(112, 360, 'Live', 17, A2, 'bold'); s.t(112, 382, 'part', 17, A2, 'bold')
num(s, cx + 115, cy, 1, A2); num(s, cx + 175, cy, 2, '#7c3aed'); num(s, cx + 230, cy, 3, A)
items = [(1, A2, 'Restricted approach', ['qualified persons only,', 'shock PPE and a plan']),
         (2, '#7c3aed', 'Arc flash boundary', ['from the arc flash study,', 'arc rated PPE inside']),
         (3, A, 'Limited approach', ['unqualified persons only', 'when escorted'])]
for i, (n, c, t, ln) in enumerate(items):
    y = 100 + i * 110
    num(s, 410, y, n, c)
    s.t(438, y + 6, t, 18, c, 'bold', 'start')
    for j, tx in enumerate(ln): s.t(438, y + 30 + j * 22, tx, 17, GREY, 'normal', 'start')
s.box(380, 430, 380, 86, ['Shock boundaries: NFPA 70E', 'voltage tables. Arc flash', 'boundary: from the study'], '#ffffff', A2, size=17, bold_first=False)
fig(slug, 'nfpa-70e-approach-boundaries-diagram',
    'NFPA 70E approach boundaries diagram with limited, restricted and arc flash boundary',
    'Diagram by Instrumentation Blog of the shock approach boundaries set by voltage and the arc flash boundary from the study, with who may cross each line.',
    'Shock and Arc Flash Protection Boundaries', s.svg())

s = S(600, 'Six step electrically safe work condition flowchart under NFPA 70E Article 120')
s.head('6 Steps to an Electrically Safe Work Condition', A2)
steps = [['1. Identify all sources', 'primary feeds, back feeds'], ['2. Interrupt the load', 'before opening isolator'], ['3. Open isolating device', 'every disconnecting means'],
         ['4. Apply lockout tagout', 'own personal lock each'], ['5. Release stored energy', 'capacitors, springs, UPS'], ['6. Prove dead', 'test every conductor']]
for i, ln in enumerate(steps):
    col, row = i // 3, i % 3
    x = 40 + col * 380; y = 70 + row * 150
    s.box(x, y, 340, 100, ln, L if i % 2 == 0 else '#ffffff', A2, size=18)
    if row < 2: s.ar(x + 170, y + 100, x + 170, y + 148, A2)
s.pl([(210, 470), (210, 520), (400, 520), (400, 50), (590, 50), (590, 68)], A2, 2.5, True)
s.box(40, 540, 720, 50, ['Test the tester on a live source before and after'], '#fff7ed', A, size=17)
fig(slug, 'nfpa-70e-electrically-safe-work-condition-flowchart',
    'NFPA 70E six step electrically safe work condition flowchart from sources to prove dead',
    'Diagram by Instrumentation Blog of the six Article 120 steps, identify sources, interrupt load, open isolator, lockout tagout, release stored energy and prove dead.',
    'The 6 Step Electrically Safe Work Condition', s.svg())

s = S(560, 'Hierarchy of risk controls in NFPA 70E from elimination to PPE as last resort')
s.head('Hierarchy of Risk Controls: PPE Is Last', A2)
lev = [('1 Elimination', 'de energise, work on a dead system'), ('2 Substitution', 'lower voltage, remote racking'), ('3 Engineering controls', 'barriers, current limiters, covers'),
       ('4 Awareness', 'arc flash labels, signs, barricades'), ('5 Administrative', 'permits, procedures, briefings'), ('6 PPE', 'arc rated clothing, gloves, shields')]
cols = ['#15803d', '#4d7c0f', '#a16207', '#c2410c', '#b91c1c', '#7f1d1d']
for i, (a, b) in enumerate(lev):
    y = 60 + i * 76; inset = i * 34
    x1, x2 = 40 + inset, 760 - inset
    rect(s, x1, y, x2 - x1, 66, cols[i], cols[i], 2, 8)
    s.t(400, y + 28, a, 19, '#ffffff', 'bold'); s.t(400, y + 52, b, 17, '#ffffff')
s.t(400, 530, 'Article 110: consider every higher control before PPE', 17, A2, 'bold')
fig(slug, 'nfpa-70e-hierarchy-of-risk-controls-infographic',
    'hierarchy of risk controls pyramid from elimination and substitution down to PPE',
    'Diagram by Instrumentation Blog of the six level hierarchy of risk controls in Article 110, where elimination is most effective and PPE is applied only as the last resort.',
    'Hierarchy of Risk Controls: The Most Important Concept in NFPA 70E', s.svg())

# ================= 6. Different types of communication protocols =================
slug = 'different-types-of-communication-protocols'
A, A2, L = '#2563eb', '#1e3a8a', '#dbeafe'

s = S(560, 'UART link between computer and microcontroller, and I2C and SPI buses on one circuit board')
s.head('Inter System vs Intra System Protocols', A2)
s.t(400, 72, 'Inter system: UART between two devices', 19, A, 'bold')
s.box(60, 90, 170, 100, ['Computer', 'Tx, Rx, GND'], L, A2, size=17)
s.box(570, 90, 170, 100, ['Micro', 'controller'], L, A2, size=17)
s.ar(230, 112, 568, 112, A2); s.t(400, 104, 'Tx to Rx', 17, A2, 'bold')
s.ar(568, 146, 232, 146, A2); s.t(400, 138, 'Rx from Tx', 17, A2, 'bold')
s.ln(230, 178, 570, 178, GREY, 2.5, '6 5'); s.t(400, 170, 'GND', 17, GREY, 'bold')
s.t(400, 218, 'Each byte: 1 start bit, 8 data bits, 1 stop bit', 17, GREY)
s.ln(40, 238, 760, 238, '#d1d5db', 2, '6 6')
s.t(400, 268, 'Intra system: chips on one circuit board', 19, A, 'bold')
s.box(330, 290, 140, 170, ['MCU', 'master'], A, A2, '#ffffff', 19)
for y, nm in [(320, 'SDA'), (360, 'SCL')]:
    s.ln(50, y, 330, y, A2, 3); s.t(298, y - 7, nm, 17, A2, 'bold')
for x0, nm in [(50, 'Sensor'), (170, 'EEPROM')]:
    s.ln(x0 + 30, 320, x0 + 30, 420, A2, 3); s.ln(x0 + 80, 360, x0 + 80, 420, A2, 3)
    dot(s, x0 + 30, 320, A2); dot(s, x0 + 80, 360, A2)
    s.box(x0, 420, 110, 50, [nm], '#ffffff', A2, size=17)
s.t(165, 500, 'I2C: 2 wire shared bus', 17, A2, 'bold')
for i, (nm, d) in enumerate([('MOSI', 1), ('MISO', -1), ('SCLK', 1), ('SS', 1)]):
    y = 312 + i * 40
    if d > 0: s.ar(470, y, 606, y, A2)
    else: s.ar(606, y, 472, y, A2)
    s.t(538, y - 7, nm, 17, A2, 'bold')
s.box(608, 290, 140, 170, ['Display', 'or memory'], '#ffffff', A2, size=17)
s.t(608, 500, 'SPI: 4 wire, full duplex', 17, A2, 'bold')
fig(slug, 'communication-protocols-uart-i2c-spi-wiring-diagram',
    'UART, I2C and SPI wiring diagram with Tx Rx, SDA SCL and MOSI MISO SCLK SS',
    'Diagram by Instrumentation Blog of an inter system UART link between a computer and a microcontroller, and intra system I2C and SPI buses linking chips on one board.',
    'Types of communication protocols?', s.svg())

s = S(560, 'Decision flowchart to pick UART, USART, USB, I2C or SPI by where the devices are and what they need')
s.head('Which Serial Communication Protocol to Use?', A2)
s.dia(400, 120, 300, 100, ['Devices on the same', 'circuit board?'], '#ffffff', A2, 17)
s.pl([(250, 120), (190, 120), (190, 186)], A2, 2.5, True); s.t(220, 110, 'Yes', 17, A2, 'bold')
s.pl([(550, 120), (610, 120), (610, 186)], A2, 2.5, True); s.t(580, 110, 'No', 17, A2, 'bold')
s.dia(190, 240, 290, 100, ['Full duplex and', 'high speed needed?'], L, A2, 17)
s.dia(610, 240, 290, 100, ['Host computer to', 'a peripheral?'], L, A2, 17)
for cx0, l, r in [(190, 105, 285), (610, 525, 695)]:
    s.pl([(cx0, 290), (cx0, 316), (l, 316), (l, 360)], A2, 2.5, True); s.pl([(cx0, 316), (r, 316), (r, 360)], A2, 2.5, True)
    s.t(l + 22, 306, 'Yes', 17, A2, 'bold'); s.t(r - 18, 306, 'No', 17, A2, 'bold')
s.box(20, 362, 170, 110, ['SPI', 'MOSI, MISO,', 'SCLK, SS'], '#ffffff', A, size=17)
s.box(200, 362, 170, 110, ['I2C', 'SDA and SCL,', 'master, slaves'], '#ffffff', A, size=17)
s.box(440, 362, 170, 110, ['USB', 'D+ and D minus,', 'mouse, printer'], '#ffffff', A, size=17)
s.box(620, 362, 170, 110, ['UART', 'Tx and Rx;', 'USART adds clock'], '#ffffff', A, size=17)
s.t(190, 510, 'Intra system protocols', 18, A2, 'bold'); s.t(610, 510, 'Inter system protocols', 18, A2, 'bold')
fig(slug, 'communication-protocols-selection-flowchart',
    'Communication protocols flowchart to choose SPI, I2C, USB or UART for a link',
    'Diagram by Instrumentation Blog of a simple choice between intra system SPI and I2C on one board and inter system USB and UART between separate devices.',
    'What are communication protocols?', s.svg())

s = S(520, 'Industrial protocol key numbers: RS 232 levels, RS 485 devices and distance, HART frequencies, Profibus nodes, Ethernet speed')
s.head('Industrial Protocol Numbers to Remember', A2)
cards = [('RS 232', ['logic 1 = minus 12 V,', 'logic 0 = plus 12 V']), ('RS 485', ['typically 32 devices,', 'up to 1200 m end to end']),
         ('HART', ['1200 Hz = 1, 2200 Hz = 0', 'on the 4 to 20 mA loop']), ('HART multidrop', ['up to 15 devices,', 'primary + secondary master']),
         ('Profibus', ['up to 126 nodes,', '244 byte max frame']), ('Profinet', ['RJ 45 jack, green cable,', 'IP, MAC and device name'])]
for i, (big, lines) in enumerate(cards):
    x = 40 + (i % 2) * 370; y = 60 + (i // 2) * 146
    card(s, x, y, 350, 128, big, lines, A if i % 2 == 0 else A2, L if i in (0, 3, 4) else '#ffffff')
fig(slug, 'communication-protocols-industrial-key-numbers-infographic',
    'industrial communication protocols numbers for RS 232, RS 485, HART, Profibus and Profinet',
    'Diagram by Instrumentation Blog of the key figures for RS 232, RS 485, HART, Profibus and Profinet networks used in process automation, taken from the article.',
    'Industrial Instrumentation Communication Protocols', s.svg())

# ================= 7. Thermowell design standard =================
slug = 'thermowell-design-standard-asme-ptc-19-3-tw-2016'
A, A2, L = '#a21caf', '#701a75', '#fae8ff'

s = S(520, 'Flow past a thermowell creating alternating vortices, wake frequency formula and resonance with natural frequency')
s.head('Thermowell Wake Frequency and Resonance', A2)
rect(s, 40, 70, 720, 250, '#f8fafc', '#e5e7eb', 1, 6)
for y in (110, 160, 240, 290):
    s.ar(50, y, 170, y, '#94a3b8', 2.5)
s.t(110, 205, 'Flow V', 18, A2, 'bold')
circ(s, 260, 200, 40, L, A2, 3); s.t(260, 207, 'B', 18, A2, 'bold')
for k, (vx, up) in enumerate([(360, 1), (450, -1), (540, 1), (630, -1), (715, 1)]):
    vy = 200 - up * 45
    s.raw(f'<path d="M{vx - 26} {vy} a 26 18 0 1 {1 if up > 0 else 0} 52 0 a 18 12 0 1 {1 if up > 0 else 0} -30 0" fill="none" stroke="{A}" stroke-width="2.5"/>')
s.ar(260, 150, 260, 96, RED, 3); s.ar(260, 250, 260, 304, RED, 3)
s.t(285, 104, 'alternating', 17, RED, 'bold', 'start'); s.t(285, 300, 'lift force', 17, RED, 'bold', 'start')
s.box(40, 340, 350, 150, ['Wake frequency', 'fs = St × V ÷ B', 'St: Strouhal number,', 'about 0.22 for a cylinder'], L, A2, size=18)
s.box(410, 340, 350, 150, ['Frequency ratio', 'r = fs ÷ fn', 'fn: natural frequency', 'fs near fn = resonance'], '#ffffff', A, size=18)
fig(slug, 'thermowell-design-standard-wake-frequency-diagram',
    'thermowell wake frequency diagram with vortex shedding and frequency ratio fs to fn',
    'Diagram by Instrumentation Blog of vortices shed behind a thermowell, the Strouhal wake frequency formula and the frequency ratio checked by ASME PTC 19.3 TW.',
    'Understanding Wake Frequency and Why It Matters', s.svg())

s = S(710, 'ASME PTC 19.3 TW thermowell calculation flowchart from process data to frequency ratio and stress checks')
s.head('ASME PTC 19.3 TW Calculation Steps', A2)
steps = [['1. Process data', 'velocity, density, P and T'], ['2. Thermowell geometry', 'length, root and tip size'], ['3. Wake frequency fs', 'from velocity and tip size'], ['4. Natural frequency fn', 'from geometry and material']]
vflow(s, steps, 40, 58, 330, 70, 22, L, '#ffffff', A2)
s.ar(205, 404, 205, 424, A2)
s.dia(205, 476, 310, 100, ['Ratio fs ÷ fn within', 'the standard limit?'], '#fff7e6', A2, 17)
s.ar(360, 476, 418, 476, RED); s.t(389, 466, 'No', 17, RED, 'bold')
s.box(420, 416, 340, 120, ['Redesign', 'shorter insertion length,', 'tapered stem, stronger', 'material'], '#fef2f2', RED, size=17)
s.pl([(590, 416), (590, 185), (374, 185)], RED, 2.5, True)
s.box(420, 58, 340, 100, ['Why it matters', 'fs near fn means resonance,', 'high vibration and failure'], '#ffffff', A, size=17)
s.ar(205, 526, 205, 556, A2); s.t(222, 548, 'Yes', 17, A2, 'bold', 'start')
s.box(40, 558, 330, 100, ['5. Stress checks', 'bending and fatigue stress,', 'pressure rating'], L, A2, size=17)
s.ar(370, 608, 418, 608, A2)
s.box(420, 558, 340, 100, ['6. Pass', 'approve with the', 'calculation report'], '#ffffff', A, size=17)
s.t(400, 690, 'Too long insertion length raises vibration risk', 17, GREY)
fig(slug, 'thermowell-design-standard-calculation-flowchart',
    'Thermowell design standard ASME PTC 19.3 TW calculation flowchart with frequency ratio check',
    'Diagram by Instrumentation Blog of the thermowell check sequence, from process data and geometry to wake and natural frequency, the ratio limit and the stress checks.',
    'Frequency Ratio and Safe Design', s.svg())

s = S(540, 'Straight, tapered and stepped thermowell shapes compared for strength and response')
s.head('Straight vs Tapered vs Stepped Thermowells', A2)
def well(s, cx, prof):
    rect(s, cx - 55, 70, 110, 22, '#e5e7eb', A2, 2.5, 3)
    s.raw(f'<polygon points="{prof(cx)}" fill="{L}" stroke="{A2}" stroke-width="3"/>')
well(s, 140, lambda c: f'{c-24},92 {c+24},92 {c+24},340 {c},356 {c-24},340')
well(s, 400, lambda c: f'{c-30},92 {c+30},92 {c+15},340 {c},352 {c-15},340')
well(s, 660, lambda c: f'{c-30},92 {c+30},92 {c+30},220 {c+15},228 {c+15},340 {c},352 {c-15},340 {c-15},228 {c-30},220')
for cx, nm, ln, c in [(140, 'Straight', ['same diameter', 'simple, low cost', 'not for high velocity'], GREY),
                      (400, 'Tapered', ['smaller tip', 'stronger, resists', 'vibration, most used'], A),
                      (660, 'Stepped', ['two diameters', 'faster response,', 'special uses'], A2)]:
    s.t(cx, 392, nm, 20, c, 'bold')
    for j, t in enumerate(ln): s.t(cx, 420 + j * 24, t, 17, '#1a2b4a')
s.t(400, 520, 'High velocity or critical service: choose tapered', 18, A, 'bold')
fig(slug, 'thermowell-design-standard-straight-tapered-stepped-infographic',
    'straight, tapered and stepped thermowell shapes compared for vibration and response',
    'Diagram by Instrumentation Blog of the three thermowell stem shapes, with the tapered design preferred for high velocity service because it resists vibration best.',
    'Types of Thermowell Designs', s.svg())

# ================= 9. Why foam affects level sensors =================
slug = 'why-foam-affects-level-sensors'
A, A2, L = '#0369a1', '#0c4a6e', '#e0f2fe'

s = S(600, 'Tank with foam layer showing ultrasonic echo absorbed, radar echo weakened and guided wave radar reaching the liquid')
s.head('Foam vs Ultrasonic, Radar and Guided Wave Radar', A2)
rect(s, 100, 130, 600, 330, '#ffffff', A2, 3, 4)
rect(s, 103, 320, 594, 137, '#bae6fd', '#bae6fd', 0)
rect(s, 103, 262, 594, 58, '#f1f5f9', '#f1f5f9', 0)
import random; random.seed(7)
for k in range(70):
    bx = 112 + random.random() * 576; by = 268 + random.random() * 46
    circ(s, round(bx), round(by), 5 + round(random.random() * 4), '#ffffff', '#94a3b8', 1.5)
s.t(708, 296, 'Foam', 17, A2, 'bold', 'start'); s.t(708, 400, 'Liquid', 17, A2, 'bold', 'start')
for cx, nm in [(230, 'Ultrasonic'), (400, 'Radar'), (570, 'GWR')]:
    rect(s, cx - 34, 96, 68, 34, L, A2, 2.5, 4); s.t(cx, 86, nm, 18, A2, 'bold')
s.ar(230, 134, 230, 256, '#9333ea', 3, '8 6')
s.ln(214, 240, 246, 272, RED, 4); s.ln(246, 240, 214, 272, RED, 4)
s.ar(388, 134, 388, 316, A, 3, '8 6'); s.ar(412, 316, 412, 140, A, 1.5, '4 6')
s.ln(570, 130, 570, 440, A2, 5)
s.ar(586, 140, 586, 314, GREEN, 3)
s.ln(556, 320, 596, 320, GREEN, 4)
s.t(230, 500, 'Ultrasonic', 18, '#9333ea', 'bold'); s.t(230, 524, 'foam absorbs sound,', 17, GREY); s.t(230, 548, 'echo lost', 17, GREY)
s.t(400, 500, 'Radar', 18, A, 'bold'); s.t(400, 524, 'passes light foam,', 17, GREY); s.t(400, 548, 'weak echo if dense', 17, GREY)
s.t(570, 500, 'Guided wave radar', 18, GREEN, 'bold'); s.t(570, 524, 'probe guides signal', 17, GREY); s.t(570, 548, 'to true liquid level', 17, GREY)
fig(slug, 'why-foam-affects-level-sensors-ultrasonic-radar-gwr-diagram',
    'Why foam affects level sensors: ultrasonic, radar and guided wave radar signals in a tank',
    'Diagram by Instrumentation Blog of a foamy tank where the ultrasonic pulse is absorbed, non contact radar returns a weak echo and guided wave radar follows the probe to the liquid.',
    'Why Foam Creates Measurement Problems', s.svg())

s = S(600, 'Foam level measurement troubleshooting flowchart: reduce foam, move sensor, stilling well, guided wave radar')
s.head('Fixing Level Readings Upset by Foam', A2)
s.box(90, 52, 280, 50, ['Level unstable with foam'], L, A2, size=18)
s.ar(230, 102, 230, 118, A2)
ds = [(170, ['Foam can be', 'reduced?'], ['Lower agitation speed,', 'fill rate and air', 'entrainment']),
      (300, ['Sensor near mixer', 'or inlet?'], ['Move the sensor away', 'from mixing and', 'turbulent zones']),
      (430, ['Turbulent surface', 'at the sensor?'], ['Fit a stilling well', 'to calm the surface', 'near the sensor'])]
for cy, txt, act in ds:
    s.dia(230, cy, 250, 100, txt, '#ffffff', A2, 17)
    s.ar(355, cy, 438, cy, A2); s.t(396, cy - 10, 'Yes', 17, A2, 'bold')
    s.box(440, cy - 52, 320, 104, act, L, A, size=17)
    s.ar(230, cy + 50, 230, cy + 78, A2); s.t(250, cy + 70, 'No', 17, A2, 'bold', 'start')
s.box(40, 508, 720, 70, ['Heavy foam remains: select guided wave radar', 'the probe keeps the signal path through the foam'], '#ffffff', A2, size=18)
fig(slug, 'why-foam-affects-level-sensors-solutions-flowchart',
    'foam level measurement solutions flowchart with stilling well, sensor position and guided wave radar',
    'Diagram by Instrumentation Blog of the fixes in order: reduce foam at the source, move the sensor from mixing zones, add a stilling well, then use guided wave radar.',
    'Industrial Solutions for Foam Problems', s.svg())

s = S(560, 'Chart of how ultrasonic, radar, guided wave radar, conductive switch and float sensors cope with foam')
s.head('How Each Level Sensor Copes with Foam', A2)
rows = [('Ultrasonic', 'Foam absorbs sound, signal lost', 'Most affected', RED),
        ('Non contact radar', 'Heavy or wet foam weakens echo', 'Better', '#d97706'),
        ('Guided wave radar', 'Signal guided along the probe', 'Most reliable', GREEN),
        ('Conductive switch', 'Wet foam makes a false path', 'False switching', RED),
        ('Float', 'Foam deposits restrict movement', 'Can stick', '#d97706')]
for i, (nm, eff, tag, c) in enumerate(rows):
    y = 62 + i * 90
    rect(s, 40, y, 720, 78, L if i % 2 == 0 else '#ffffff', '#cbd5e1', 1.5, 8)
    s.t(60, y + 32, nm, 19, A2, 'bold', 'start'); s.t(60, y + 60, eff, 17, GREY, 'normal', 'start')
    rect(s, 580, y + 20, 165, 38, c, c, 2, 19); s.t(662, y + 45, tag, 17, '#ffffff', 'bold')
s.t(400, 542, 'Wet, sticky foam is hardest: moisture absorbs microwaves', 17, A2, 'bold')
fig(slug, 'why-foam-affects-level-sensors-sensor-comparison-chart',
    'level sensor foam performance chart for ultrasonic, radar, guided wave radar, conductive and float',
    'Diagram by Instrumentation Blog comparing five level sensor types in foam, from the ultrasonic signal loss to guided wave radar as the most reliable choice.',
    'Foam Problems in Other Sensors', s.svg())

# ================= 10. Modbus function codes =================
slug = 'modbus-function-codes-explained'
A, A2, L = '#4d7c0f', '#365314', '#ecfccb'

s = S(560, 'Modbus RTU FC 03 request and reply frames byte by byte for slave 17 reading registers 40108 to 40110')
s.head('Modbus FC 03 Request and Reply Frame', A2)
s.t(40, 80, 'Request (8 bytes)', 19, A, 'bold', 'start')
req = [('11', 'Slave', 'address 17', 80), ('03', 'Function', 'code 03', 80), ('00 6B', 'Start offset', '107 = 40108', 150), ('00 03', 'Quantity', '3 registers', 150), ('76 87', 'CRC', 'check', 120)]
x = 40
for hx, a, b, w in req:
    rect(s, x, 96, w, 50, L, A2, 2.5, 4); s.t(x + w / 2, 128, hx, 19, A2, 'bold')
    s.t(x + w / 2, 170, a, 17, A2, 'bold'); s.t(x + w / 2, 192, b, 17, GREY)
    x += w + 10
s.t(40, 262, 'Reply (11 bytes)', 19, A, 'bold', 'start')
rep = [('11', 'Addr', '', 56), ('03', 'FC', '', 56), ('06', 'Bytes', '6', 64), ('AE 41', '40108', '', 104), ('56 52', '40109', '', 104), ('43 40', '40110', '', 104), ('49 AD', 'CRC', '', 104)]
x = 40
for hx, a, b, w in rep:
    rect(s, x, 278, w, 50, '#ffffff', A, 2.5, 4); s.t(x + w / 2, 310, hx, 19, A2, 'bold')
    s.t(x + w / 2, 352, a, 17, A2, 'bold')
    if b: s.t(x + w / 2, 374, b, 17, GREY)
    x += w + 8
s.box(40, 410, 720, 120, ['Reply length = address + function + byte count + data + CRC', '1 + 1 + 1 + 6 + 2 = 11 bytes', 'Each register returns 2 bytes, high byte first'], L, A2, size=18)
fig(slug, 'modbus-function-codes-fc03-frame-diagram',
    'Modbus function codes FC 03 read holding registers request and reply frame in hex',
    'Diagram by Instrumentation Blog of the worked FC 03 frames: slave 17 reads three registers from offset 006B, and the 11 byte reply carries byte count 6, the data and the CRC.',
    'Worked Frame Example: FC 03 Read', s.svg())

s = S(580, 'Modbus request and response flowchart with normal reply, exception reply and no reply cases')
s.head('Modbus Request, Reply and Exception Flow', A2)
s.box(40, 56, 330, 76, ['Master builds request', 'address, FC, data, check'], L, A2, size=17)
s.ar(205, 132, 205, 150, A2)
s.dia(205, 206, 300, 108, ['Frame OK for', 'this slave?'], '#ffffff', A2, 17)
s.ar(355, 206, 418, 206, A2); s.t(386, 196, 'No', 17, RED, 'bold')
s.box(420, 150, 340, 112, ['No reply, master times out', 'check wiring, baud rate,', 'parity, slave address'], '#fef2f2', RED, size=17)
s.ar(205, 260, 205, 288, A2); s.t(225, 282, 'Yes', 17, A2, 'bold', 'start')
s.dia(205, 344, 300, 108, ['Slave can carry', 'out the request?'], '#ffffff', A2, 17)
s.ar(355, 344, 418, 344, A2); s.t(386, 334, 'No', 17, RED, 'bold')
s.box(420, 286, 340, 116, ['Exception reply', 'FC + 0x80, e.g. 83 hex,', 'plus code 01, 02 or 03'], '#fff7ed', '#c2410c', size=17)
s.ar(205, 398, 205, 430, A2); s.t(225, 422, 'Yes', 17, A2, 'bold', 'start')
s.box(40, 432, 330, 90, ['Normal reply', 'echoes FC with data'], L, A, size=17)
s.box(420, 432, 340, 120, ['Exception codes', '01 illegal function', '02 illegal data address', '03 illegal data value'], '#ffffff', '#c2410c', size=17)
fig(slug, 'modbus-function-codes-request-response-flowchart',
    'Modbus request response flowchart with normal reply, exception code reply and timeout',
    'Diagram by Instrumentation Blog of how a slave answers a Modbus request: a bad frame gets no reply, an impossible request gets an exception and a good one echoes the function code.',
    'How a Modbus Request and Response Works', s.svg())

s = S(560, 'Modbus register addressing card: table bases, offset formula, worked example 40108 and function code limits')
s.head('Modbus Register Number to Offset', A2)
bases = [('Coils', '0xxxx', 'base 1'), ('Discrete inputs', '1xxxx', 'base 10001'), ('Input registers', '3xxxx', 'base 30001'), ('Holding registers', '4xxxx', 'base 40001')]
for i, (nm, pre, b) in enumerate(bases):
    y = 60 + i * 62
    rect(s, 40, y, 340, 52, L if i % 2 == 0 else '#ffffff', A2, 2, 6)
    s.t(56, y + 33, nm, 17, A2, 'bold', 'start'); s.t(364, y + 33, b, 17, GREY, 'normal', 'end')
s.box(410, 60, 350, 238, ['Worked example', 'Register 40108, quantity 3', 'Offset = 40108 minus 40001', '= 107 = 006B hex', 'Data = 2 × 3 = 6 bytes', 'Reply = 11 bytes'], L, A, size=18)
s.box(40, 316, 720, 60, ['Offset = register number minus table base'], '#ffffff', A2, size=19)
lim = [('2000', 'coils per FC 01'), ('125', 'registers per FC 03'), ('123', 'registers per FC 16'), ('253 bytes', 'max serial PDU')]
for i, (big, t) in enumerate(lim):
    x = 40 + i * 182
    rect(s, x, 396, 170, 140, '#ffffff', A, 2.5, 10)
    s.t(x + 85, 444, big, 26, A, 'bold'); s.t(x + 85, 480, t.split(' per ')[0] if ' per ' in t else t.split(' ')[0] + ' ' + t.split(' ')[1], 17, '#1a2b4a')
    s.t(x + 85, 504, ('per ' + t.split(' per ')[1]) if ' per ' in t else t.split(' ', 2)[2], 17, '#1a2b4a')
fig(slug, 'modbus-function-codes-register-offset-infographic',
    'Modbus 40001 register addressing to offset formula with 40108 example and FC limits',
    'Diagram by Instrumentation Blog of Modbus table bases and the offset formula, worked for register 40108 giving offset 107 or 006B hex, with the 2000, 125 and 123 item limits.',
    'Register Addressing: 40001 Versus Offset', s.svg())

if __name__ == '__main__': main()
