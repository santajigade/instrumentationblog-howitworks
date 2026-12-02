import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'

def bubble(s, x, y, tag, c, r=24):
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ffffff" stroke="{c}" stroke-width="2.5"/>')
    s.t(x, y + 6, tag, 17, c, 'bold')

def rect(s, x, y, w, h, fill, stroke, sw=2, r=6, extra=''):
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{extra}/>')

# ================= 1. PLC wiring =================
slug = 'plc-wiring-field-instrument-to-system-cabinet'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'

s = S(560, 'PLC wiring from field transmitters through junction box and marshalling cabinet to system cabinet and HMI')
s.head('PLC Wiring: From Field to Control Room', A2)
s.t(30, 72, 'FIELD', 18, A2, 'bold', 'start'); s.t(350, 72, 'CONTROL ROOM', 18, A2, 'bold', 'start')
s.ln(300, 60, 300, 195, '#9ca3af', 2, '8 6'); s.ln(300, 290, 300, 430, '#9ca3af', 2, '8 6')
tags = ['PT', 'TT', 'FT', 'LT', 'AT']
for i, tg in enumerate(tags):
    y = 120 + i * 62
    s.ln(74, y - 4, 140, y - 4, '#b91c1c', 2); s.ln(74, y + 4, 140, y + 4, '#1a2b4a', 2)
    bubble(s, 50, y, tg, A)
rect(s, 140, 95, 95, 300, L, A, 2.5, 8)
s.t(187, 235, 'Field', 18, A2, 'bold'); s.t(187, 258, 'JB', 18, A2, 'bold')
s.ln(235, 245, 350, 245, A2, 7)
s.t(268, 222, 'Main cable', 17, A2, 'bold'); s.t(268, 280, '6 or 12 pair', 17, A2, 'bold')
rect(s, 350, 95, 125, 300, L, A, 2.5, 8)
s.t(412, 122, 'Marshalling', 17, A2, 'bold'); s.t(412, 144, 'cabinet', 17, A2, 'bold')
for k in range(8):
    y = 165 + k * 27
    rect(s, 372, y, 80, 16, '#ffffff', '#94a3b8', 1.5, 3)
for k in range(4):
    y = 165 + (k + 1) * 27 + 8
    s.pl([(452, y), (500, y), (500 + k * 6, 212 + k * 8), (535, 212 + k * 8)], '#1a2b4a', 1.8, False)
rect(s, 520, 95, 140, 300, '#ffffff', A, 2.5, 8)
s.t(590, 122, 'System cabinet', 17, A2, 'bold')
for k, (nm, f) in enumerate([('CPU', A), ('AI card', L), ('AO card', L), ('Comm card', L)]):
    y = 140 + k * 62
    rect(s, 535, y, 110, 48, f, A, 2, 6)
    s.t(590, y + 30, nm, 18, '#ffffff' if f == A else A2, 'bold')
s.pl([(645, 164), (770, 164), (770, 428)], A2)
s.t(762, 300, 'Ethernet', 17, A2, 'bold', 'end')
rect(s, 690, 430, 100, 70, A, A2, 2, 8)
s.t(740, 460, 'HMI', 18, '#ffffff', 'bold'); s.t(740, 484, 'operator', 17, '#ffffff')
s.t(30, 430, 'Branch cables, 1 pair each', 17, A2, 'bold', 'start')
s.t(30, 458, '(red +, dark −)', 17, GREY, 'normal', 'start')
s.t(530, 425, 'Internal wiring to AI card', 17, GREY, 'normal', 'end')
s.t(400, 530, 'Five 4 to 20 mA transmitters share one main cable with spare pairs', 17, GREY)
fig(slug, 'plc-wiring-field-junction-box-marshalling-diagram',
    'plc wiring diagram from field transmitters to junction box, marshalling cabinet, system cabinet and HMI',
    'Diagram by Instrumentation Blog of PLC wiring: five transmitters on one pair branch cables, a 6 or 12 pair main cable, marshalling cabinet, system cabinet and HMI.',
    'How Signals Travel in a PLC or DCS System', s.svg())

s = S(590, 'Flowchart of a 4 to 20 mA signal path from field transmitter to HMI')
s.head('PLC Wiring Signal Path, Step by Step', A2)
row1 = [['1 Transmitter', 'measures PV,', 'sends 4 to 20 mA'], ['2 Branch cable', 'one pair per', 'signal, + and −'],
        ['3 Junction box', 'groups nearby', 'field signals'], ['4 Main cable', 'home run with', 'spare pairs']]
row2 = [['5 Marshalling', 'terminates and', 're routes'], ['6 Internal', 'wiring to the', 'system cabinet'],
        ['7 AI card', 'converts analog', 'to digital'], ['8 Processor', 'runs the stored', 'program']]
xs = [20, 210, 400, 590]
for i, ln in enumerate(row1):
    s.box(xs[i], 70, 170, 110, ln, L, A, size=17)
for i, ln in enumerate(row2):
    s.box(xs[3 - i], 260, 170, 110, ln, A if i == 3 else L, A2, '#ffffff' if i == 3 else '#1a2b4a', size=17)
for i in range(3): s.ar(xs[i] + 170, 125, xs[i + 1] - 2, 125)
s.ar(675, 180, 675, 258)
for i in range(3): s.ar(xs[3 - i], 315, xs[2 - i] + 172, 315)
s.ar(105, 370, 105, 448); s.t(115, 415, 'Ethernet', 17, A2, 'bold', 'start')
s.box(20, 450, 250, 100, ['9 HMI workstation', 'operator monitors', 'and controls'], A, A2, '#ffffff', size=17)
s.box(320, 450, 460, 100, ['Field side: steps 1 to 4', 'Control room: steps 5 to 9', 'Same path for every analog input'], '#ffffff', A, size=17)
fig(slug, 'plc-wiring-signal-path-flowchart',
    'flowchart of a 4 to 20 mA signal path from transmitter through marshalling to HMI',
    'Diagram by Instrumentation Blog tracing one analog signal: transmitter, branch cable, junction box, main cable, marshalling, internal wiring, AI card, processor and HMI.',
    'How Signals Flow from Marshalling to System Cabinet', s.svg())

s = S(520, 'PLC wiring key numbers for branch cables, main cables and marshalling cabinets')
s.head('PLC Wiring by the Numbers', A2)
cards = [('1 pair', 'per signal', ['Branch cable from', 'each transmitter:', 'one + wire,', 'one − wire']),
         ('5 signals', 'in one JB', ['need at least a', '5 pair main cable,', 'choose 6 or 12 pair', 'to keep spares']),
         ('100 JBs', 'in a plant', ['give 100 main cables', 'to the control room,', 'too many to land', 'on I/O cards'])]
for i, (big, sub, lines) in enumerate(cards):
    x = 30 + i * 253
    rect(s, x, 60, 234, 230, L, A, 2.5, 14)
    s.t(x + 117, 105, big, 32, A, 'bold'); s.t(x + 117, 132, sub, 18, A2, 'bold')
    s.ln(x + 20, 148, x + 214, 148, '#99f6e4', 2)
    for j, l in enumerate(lines): s.t(x + 117, 178 + j * 26, l, 17)
s.box(30, 310, 360, 150, ['Without marshalling', 'every main cable lands', 'straight on I/O cards,', 'hard to manage'], '#ffffff', '#9ca3af', size=17)
s.box(410, 310, 360, 150, ['With marshalling', 'cables terminate in one', 'cabinet, neat internal wiring', 'to I/O, easier maintenance'], A, A2, '#ffffff', size=17)
s.t(400, 495, 'Spare pairs in the main cable cover future signals', 17, GREY)
fig(slug, 'plc-wiring-cable-pairs-marshalling-infographic',
    'plc wiring numbers: one pair per signal, 6 or 12 pair main cable, why marshalling',
    'Diagram by Instrumentation Blog of the key PLC wiring numbers: one pair per signal, a 6 or 12 pair main cable for five signals, and why marshalling cabinets help.',
    'What does a Marshalling Cabinet do?', s.svg())

# ================= 2. Types of instrumentation =================
slug = 'types-of-instrumentation'
A, A2, L = '#1d4ed8', '#1e3a8a', '#eff6ff'

s = S(580, 'Types of instrumentation on a simple process line: level, pressure, flow, temperature and control valve')
s.head('Types of Instrumentation on a Process Line', A2)
# tank
rect(s, 60, 130, 140, 270, '#ffffff', '#1a2b4a', 2.5, 10)
s.raw(f'<rect x="62" y="240" width="136" height="158" rx="8" fill="#bfdbfe"/>')
s.t(130, 330, 'Tank', 18, A2, 'bold')
# LT
s.pl([(200, 150), (250, 150), (250, 236)], A2, 2, False); s.pl([(200, 370), (250, 370), (250, 284)], A2, 2, False)
bubble(s, 250, 260, 'LT', A)
s.t(130, 432, 'Level', 18, A, 'bold')
# pump
s.ln(200, 385, 290, 385, '#64748b', 7)
s.raw('<circle cx="315" cy="385" r="26" fill="#ffffff" stroke="#1a2b4a" stroke-width="2.5"/>')
s.raw('<polygon points="303,371 303,399 331,385" fill="#1a2b4a"/>')
s.t(315, 437, 'Pump', 18, GREY)
s.pl([(315, 359), (315, 210), (790, 210)], '#64748b', 7, False)
s.raw('<polygon points="775,198 795,210 775,222" fill="#64748b"/>')
# PI
s.ln(380, 206, 380, 156, '#1a2b4a', 2.5); bubble(s, 380, 132, 'PI', A)
s.t(380, 250, 'Pressure', 18, A, 'bold')
# orifice + FT
s.raw('<rect x="476" y="186" width="8" height="48" fill="#1a2b4a"/>')
s.ln(466, 206, 466, 150, '#1a2b4a', 2); s.ln(494, 206, 494, 150, '#1a2b4a', 2)
bubble(s, 480, 132, 'FT', A)
s.t(480, 250, 'Flow', 18, A, 'bold')
# TT
s.ln(575, 160, 575, 218, '#1a2b4a', 5); bubble(s, 575, 132, 'TT', A)
s.t(575, 250, 'Temperature', 18, A, 'bold')
# control valve
s.raw('<polygon points="690,196 690,224 718,210" fill="#ffffff" stroke="#1a2b4a" stroke-width="2.5"/>')
s.raw('<polygon points="746,196 746,224 718,210" fill="#ffffff" stroke="#1a2b4a" stroke-width="2.5"/>')
s.ln(718, 210, 718, 160, '#1a2b4a', 2.5)
s.raw('<path d="M694 160 A24 24 0 0 1 742 160 Z" fill="#ffffff" stroke="#1a2b4a" stroke-width="2.5"/>')
s.t(718, 250, 'Control valve', 18, A, 'bold')
s.box(400, 300, 380, 110, ['Signals', 'transmitters send 4 to 20 mA', 'to PLC, DCS or SCADA'], L, A, size=17)
s.box(60, 470, 720, 60, ['Tag first letter = variable: P pressure, F flow, T temperature, L level'], '#ffffff', A2, size=17, bold_first=False)
fig(slug, 'types-of-instrumentation-process-line-diagram',
    'types of instrumentation on a process line with level, pressure, flow and temperature instruments',
    'Diagram by Instrumentation Blog of a tank, pump and pipe with a level transmitter, pressure gauge, orifice flow transmitter, temperature transmitter and control valve.',
    'Types of Instrumentation', s.svg())

s = S(600, 'Flowchart for choosing a pressure instrument type: transmitter, switch or local gauge')
s.head('Which Pressure Instrument Do You Need?', A2)
s.box(270, 55, 260, 60, ['Pressure measurement'], A, A2, '#ffffff', size=18)
s.ar(400, 115, 400, 136)
s.dia(400, 188, 270, 100, ['Remote 4 to 20 mA', 'signal needed?'], '#ffffff', A2, size=17)
s.pl([(535, 188), (660, 188), (660, 226)]); s.t(575, 178, 'Yes', 17, A, 'bold')
s.dia(660, 270, 220, 86, ['Measured', 'against?'], '#ffffff', A2, size=17)
s.pl([(660, 313), (660, 335), (560, 335), (560, 535)], arrow=False)
pts = [(['Gauge PT', 'vs atmosphere'], 385), (['Absolute PT', 'vs vacuum'], 460), (['DP transmitter', 'two process points'], 535)]
for lines, y in pts:
    s.box(580, y - 32, 205, 64, lines, L, A, size=17)
    s.ar(560, y, 578, y)
s.ar(400, 238, 400, 270); s.t(410, 260, 'No', 17, A, 'bold', 'start')
s.dia(400, 320, 240, 96, ['ON/OFF at a', 'set limit?'], '#ffffff', A2, size=17)
s.ar(280, 320, 247, 320); s.t(264, 306, 'Yes', 17, A, 'bold')
s.box(20, 278, 225, 84, ['Pressure switch', 'alarm, pump control,', 'safety interlock'], A, A2, '#ffffff', size=17)
s.pl([(400, 368), (400, 405)], arrow=False); s.t(410, 392, 'No: local gauge', 17, A, 'bold', 'start')
s.ln(102, 405, 452, 405)
for x in (102, 277, 452): s.ar(x, 405, x, 428)
s.box(20, 430, 165, 110, ['Bourdon', 'medium and', 'high pressure'], L, A, size=17)
s.box(195, 430, 165, 110, ['Diaphragm', 'low pressure,', 'corrosive fluid'], L, A, size=17)
s.box(370, 430, 165, 110, ['Capsule', 'very low', 'pressure, vacuum'], L, A, size=17)
s.t(400, 591, 'Compound gauges read both vacuum and positive pressure', 17, GREY)
fig(slug, 'types-of-instrumentation-pressure-selection-flowchart',
    'flowchart choosing between pressure transmitters, pressure switches and Bourdon, diaphragm or capsule gauges',
    'Diagram by Instrumentation Blog for picking a pressure instrument: gauge, absolute or DP transmitter for remote signals, a switch for limits, or a local gauge.',
    'Pressure Instruments', s.svg())

s = S(580, 'Types of instrumentation for flow grouped into five measuring principles')
s.head('Flow Instrument Types by Principle', A2)
fam = [('#1d4ed8', ['Differential', 'pressure'], 'Orifice, Venturi, flow nozzle, pitot, averaging pitot', 'Pressure drop at a restriction; liquid, gas, steam'),
       ('#0e7490', ['Positive', 'displacement'], 'Oval gear, rotary vane', 'Traps fixed volumes; viscous oils, fuels, syrups'),
       ('#7c3aed', ['Velocity'], 'Turbine, vortex, electromagnetic, ultrasonic', 'Clean liquids, steam, conductive liquids, large pipes'),
       ('#b45309', ['Mass'], 'Coriolis, thermal mass', 'Direct mass flow; custody transfer, gas, compressed air'),
       ('#15803d', ['Variable area,', 'open channel'], 'Rotameter, open channel meter, weirs, flumes', 'Local indication, low flow, wastewater channels')]
for i, (c, lab, mem, use) in enumerate(fam):
    y = 62 + i * 96
    rect(s, 30, y, 740, 86, '#ffffff', c, 2, 10)
    rect(s, 30, y, 190, 86, c, c, 2, 10)
    if len(lab) == 1: s.t(125, y + 50, lab[0], 18, '#ffffff', 'bold')
    else:
        s.t(125, y + 38, lab[0], 18, '#ffffff', 'bold'); s.t(125, y + 62, lab[1], 18, '#ffffff', 'bold')
    s.t(236, y + 36, mem, 18, '#1a2b4a', 'bold', 'start')
    s.t(236, y + 66, use, 17, GREY, 'normal', 'start')
s.t(400, 560, 'Electromagnetic meters work only on conductive liquids', 17, GREY)
fig(slug, 'types-of-instrumentation-flow-meter-families-infographic',
    'flow meter types grouped as differential pressure, positive displacement, velocity, mass and open channel',
    'Diagram by Instrumentation Blog grouping flow instruments into five families, with the meters in each family and the fluids or duties each one suits.',
    'Flow Instruments', s.svg())

# ================= 3. Types of level transmitters =================
slug = 'types-of-level-transmitters'
A, A2, L = '#15803d', '#14532d', '#f0fdf4'
NC = '#c2410c'

s = S(570, 'Types of level transmitters mounted on one tank: radar, ultrasonic, guided wave radar, capacitance, DP, displacer and hydrostatic')
s.head('Types of Level Transmitters on One Tank', A2)
rect(s, 170, 150, 300, 350, '#ffffff', '#1a2b4a', 2.5, 10)
s.raw('<rect x="172" y="300" width="296" height="198" rx="8" fill="#bbf7d0"/>')
s.ln(172, 300, 468, 300, A, 2)
s.t(290, 405, 'Liquid', 18, A2, 'bold')
# 1 radar
rect(s, 200, 115, 30, 35, '#ffffff', NC, 2, 4)
s.raw(f'<polygon points="205,150 225,150 235,175 195,175" fill="#ffffff" stroke="{NC}" stroke-width="2"/>')
s.ar(210, 180, 210, 296, NC, 2, '6 4'); s.ar(222, 296, 222, 182, NC, 2, '6 4')
# 2 ultrasonic
rect(s, 270, 115, 30, 35, '#ffffff', NC, 2, 4)
s.raw(f'<rect x="273" y="150" width="24" height="10" fill="{NC}"/>')
s.ar(280, 165, 280, 296, NC, 2, '3 5'); s.ar(292, 296, 292, 167, NC, 2, '3 5')
# 3 GWR
rect(s, 330, 115, 30, 35, '#ffffff', A, 2, 4)
s.ln(345, 150, 345, 485, '#1a2b4a', 3)
# 4 capacitance
rect(s, 390, 115, 30, 35, '#ffffff', A, 2, 4)
s.ln(405, 150, 405, 470, '#64748b', 8)
# 5 DP
s.pl([(170, 470), (95, 470), (95, 350)], A2, 2, False); s.pl([(170, 175), (95, 175), (95, 290)], A2, 2, False)
rect(s, 60, 290, 70, 60, L, A, 2.5, 6); s.t(95, 327, 'DP', 18, A2, 'bold')
s.t(132, 462, 'HP', 17, A2, 'bold'); s.t(132, 167, 'LP', 17, A2, 'bold')
# 6 displacer cage
s.ln(470, 250, 500, 250, '#1a2b4a', 3); s.ln(470, 420, 500, 420, '#1a2b4a', 3)
rect(s, 500, 230, 40, 200, '#ffffff', '#1a2b4a', 2.5, 4)
s.raw('<rect x="502" y="300" width="36" height="128" fill="#bbf7d0"/>')
rect(s, 495, 195, 50, 35, L, A, 2, 4)
s.ln(520, 230, 520, 262, '#1a2b4a', 2)
rect(s, 510, 262, 20, 140, '#94a3b8', '#1a2b4a', 2, 4)
# 7 hydrostatic
s.pl([(232, 487), (185, 487), (185, 140), (185, 110)], '#1a2b4a', 2, False)
rect(s, 232, 477, 34, 20, '#64748b', '#1a2b4a', 2, 5)
for n, (x, y) in enumerate([(215, 92), (285, 92), (345, 92), (405, 92), (40, 320), (520, 172), (250, 455)], 1):
    num(s, x, y, n, NC if n <= 2 else A)
s.t(585, 140, 'Non contact', 19, NC, 'bold', 'start')
s.t(585, 170, '1  Radar', 18, '#1a2b4a', 'normal', 'start')
s.t(585, 198, '2  Ultrasonic', 18, '#1a2b4a', 'normal', 'start')
s.t(585, 245, 'Contact', 19, A, 'bold', 'start')
for k, nm in enumerate(['3  Guided wave radar', '4  Capacitance', '5  DP transmitter', '6  Displacer', '7  Hydrostatic']):
    s.t(585, 275 + k * 28, nm, 18, '#1a2b4a', 'normal', 'start')
s.t(400, 545, 'Each one turns tank level into a 4 to 20 mA signal for a PLC or DCS', 17, GREY)
fig(slug, 'types-of-level-transmitters-tank-mounting-diagram',
    'types of level transmitters on one tank, contact and non contact, numbered',
    'Diagram by Instrumentation Blog of seven level transmitter types on one tank: radar and ultrasonic without contact, plus guided wave radar, capacitance, DP, displacer and hydrostatic.',
    'Types of Level Transmitters', s.svg())

s = S(600, 'Flowchart for selecting a level transmitter type by contact, temperature, vessel and material')
s.head('Choosing a Level Transmitter Type', A2)
s.box(250, 52, 300, 52, ['Select a level transmitter'], A, A2, '#ffffff', size=18)
s.ar(400, 104, 400, 118)
s.dia(400, 168, 300, 96, ['Sensor must', 'avoid contact?'], '#ffffff', A2, size=17)
s.pl([(550, 168), (645, 168), (645, 220)]); s.t(585, 158, 'Yes', 17, NC, 'bold')
s.dia(645, 268, 270, 96, ['High temp, pressure', 'or steam?'], '#ffffff', A2, size=17)
s.ar(645, 314, 645, 358); s.t(655, 342, 'Yes', 17, NC, 'bold', 'start')
s.box(540, 360, 210, 70, ['Radar', 'microwave echo'], L, NC, size=17)
s.pl([(780, 268), (792, 268), (792, 505), (762, 505)]); s.t(784, 256, 'No', 17, NC, 'bold')
s.box(540, 470, 220, 70, ['Ultrasonic', 'water, sewage'], L, NC, size=17)
s.pl([(250, 168), (150, 168), (150, 222)]); s.t(215, 158, 'No', 17, A, 'bold')
s.dia(150, 268, 250, 92, ['Closed tank', 'or vessel?'], '#ffffff', A2, size=17)
s.ar(275, 268, 308, 268); s.t(290, 258, 'Yes', 17, A, 'bold')
s.box(310, 236, 190, 64, ['DP transmitter', 'boiler drum level'], L, A, size=17)
s.ar(150, 314, 150, 338); s.t(160, 332, 'No', 17, A, 'bold', 'start')
s.dia(150, 385, 250, 92, ['Bulk solids', 'or powder?'], '#ffffff', A2, size=17)
s.ar(275, 385, 308, 385); s.t(290, 375, 'Yes', 17, A, 'bold')
s.box(310, 353, 190, 64, ['Capacitance', 'silos, slurries'], L, A, size=17)
s.pl([(150, 431), (150, 452)], arrow=False); s.t(160, 448, 'No', 17, A, 'bold', 'start')
s.ln(130, 455, 385, 455)
s.ar(130, 455, 130, 470); s.ar(385, 455, 385, 470)
s.box(20, 472, 220, 76, ['Hydrostatic', 'water, open tanks'], L, A, size=17)
s.box(270, 472, 230, 76, ['Displacer', 'stable density'], L, A, size=17)
s.t(400, 582, 'Also weigh tank size, accuracy and material type', 17, GREY)
fig(slug, 'types-of-level-transmitters-selection-flowchart',
    'flowchart for choosing radar, ultrasonic, DP, capacitance, hydrostatic or displacer level transmitters',
    'Diagram by Instrumentation Blog of a level transmitter selection path based on contact, temperature, pressure, vessel type and the material being measured.',
    'Contact vs Non-Contact Level Measurement', s.svg())

s = S(540, 'Three basic principles behind level transmitters with worked examples')
s.head('3 Principles Behind Level Transmitters', A2)
cards = [('1 Weight of fluid', ['P = ρ × g × h'], ['ρ density, g gravity,', 'h liquid height', '', 'Water, h = 2 m:', 'P = 1000 × 9.81 × 2', 'P = 19.6 kPa'], 'Hydrostatic, DP'),
         ('2 Pressure head', ['Higher column,', 'higher pressure'], ['Water, ρ = 1000 kg/m³', '', 'h = 1 m: 9.81 kPa', 'h = 2 m: 19.62 kPa', 'h = 3 m: 29.43 kPa', ''], 'Hydrostatic'),
         ('3 Surface position', ['Level = H − d'], ['d = v × t ÷ 2', '', 'Ultrasonic, air 20 °C:', 'v = 343 m/s, t = 10 ms', 'd = 1.715 m', 'H = 5 m: level 3.285 m'], 'Ultrasonic, radar, GWR')]
for i, (hd, big, lines, used) in enumerate(cards):
    x = 30 + i * 253
    rect(s, x, 60, 234, 440, L, A, 2.5, 14)
    s.raw(f'<rect x="{x}" y="60" width="234" height="50" rx="14" fill="{A}"/>'); s.raw(f'<rect x="{x}" y="96" width="234" height="14" fill="{A}"/>')
    s.t(x + 117, 92, hd, 20, '#ffffff', 'bold')
    for j, b in enumerate(big): s.t(x + 117, 150 + j * 26, b, 20 if len(big) == 1 else 18, A2, 'bold')
    for j, l in enumerate(lines):
        if l: s.t(x + 117, 215 + j * 32, l, 17, '#1a2b4a', 'bold' if j == len(lines) - 1 and i != 1 else 'normal')
    s.ln(x + 20, 430, x + 214, 430, '#86efac', 2)
    s.t(x + 117, 462, 'Used by:', 17, GREY); s.t(x + 117, 486, used, 17, A2, 'bold')
s.t(400, 528, 'H is the sensor to tank bottom height, d the sensor to surface distance', 17, GREY)
fig(slug, 'types-of-level-transmitters-working-principles-infographic',
    'level measurement principles: hydrostatic pressure formula and ultrasonic echo time worked examples',
    'Diagram by Instrumentation Blog of the three level principles: fluid weight, pressure head and surface position, with water pressure and ultrasonic echo worked examples.',
    'Working Principle of Level Transmitters', s.svg())

if __name__ == '__main__': main()
