import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'

# ================= 1. Deaerator =================
slug = 'deaerator-working-principle'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'
W = '#bfdbfe'
s = S(580, 'Tray type deaerator cross section with spray nozzles, trays, steam pipe, vent and storage tank')
s.head('Tray Type Deaerator: Inside View', A2)
# storage tank
s.raw(f'<rect x="120" y="330" width="480" height="140" rx="60" fill="#ffffff" stroke="{A2}" stroke-width="3"/>')
s.raw(f'<path d="M125 385 H595 V420 Q595 465 540 465 H180 Q125 465 125 420 Z" fill="{W}"/>')
s.t(360, 420, 'Storage section: hot water near saturation', 17, A2, 'bold')
# deaeration head
s.raw(f'<path d="M250 340 V110 Q325 70 400 110 V340" fill="{L}" stroke="{A2}" stroke-width="3"/>')
# vent
s.ln(325, 90, 325, 62, A2, 3); s.ar(325, 62, 420, 62, A)
s.t(430, 68, 'Vent: O2 and CO2 out', 17, A2, 'bold', 'start')
# feedwater and spray header
s.ar(50, 125, 262, 125, '#1d4ed8', 3); s.t(50, 112, 'Feedwater in', 17, '#1d4ed8', 'bold', 'start')
s.ln(262, 125, 390, 125, '#1d4ed8', 3)
for x in (280, 310, 340, 370):
    s.raw(f'<polygon points="{x-6},{125} {x+6},{125} {x},{136}" fill="#1d4ed8"/>')
    for dx, dy in ((-6, 146), (4, 152), (-2, 160)): s.raw(f'<circle cx="{x+dx}" cy="{dy}" r="2.5" fill="#1d4ed8"/>')
# trays
for i, y in enumerate((180, 210, 240, 270)):
    x = 252 if i % 2 == 0 else 298
    s.raw(f'<rect x="{x}" y="{y}" width="100" height="7" fill="{A}"/>')
    s.raw(f'<rect x="{x}" y="{y-4}" width="100" height="4" fill="{W}"/>')
# steam in and distributor
s.ar(640, 305, 402, 305, '#b91c1c', 3); s.t(470, 295, 'LP steam in', 17, '#b91c1c', 'bold', 'start')
s.ln(262, 305, 400, 305, '#b91c1c', 4)
for x in (285, 325, 365): s.ar(x, 300, x, 286, '#b91c1c', 2)
# callouts right
s.ln(400, 150, 425, 150, GREY, 1.5); s.t(430, 156, 'Spray nozzles: fine droplets', 17, A2, 'normal', 'start')
s.ln(400, 228, 425, 228, GREY, 1.5); s.t(430, 234, 'Trays: thin water layers', 17, A2, 'normal', 'start')
s.t(240, 205, 'Deaeration', 17, A2, 'bold', 'end'); s.t(240, 227, 'head', 17, A2, 'bold', 'end')
# outlet to pump
s.pl([(540, 470), (540, 505), (650, 505)], '#1d4ed8', 3, arrow=False)
s.raw('<circle cx="676" cy="505" r="24" fill="#ffffff" stroke="#1d4ed8" stroke-width="3"/>')
s.raw('<polygon points="666,492 666,518 690,505" fill="#1d4ed8"/>')
s.t(676, 555, 'To boiler feed pump', 17, '#1d4ed8', 'bold')
s.t(250, 520, 'Steam rises through the trays,', 17, GREY); s.t(250, 545, 'water falls and is stripped of gas', 17, GREY)
fig(slug, 'deaerator-tray-type-cross-section-diagram',
    'tray type deaerator cross section with spray nozzles, trays, steam inlet, vent and storage tank',
    'Diagram by Instrumentation Blog of a tray type deaerator: feedwater is sprayed over trays, low pressure steam rises from below and released gases leave through the top vent.',
    '2) Tray Type', s.svg())

s = S(520, 'Deaerator working principle flowchart in six steps')
s.head('Deaerator Working Principle Step by Step', A2)
steps = [['1 Feedwater enters', 'sprayed as droplets', 'or spread on trays'],
         ['2 Steam heats water', 'close to saturation', 'temperature'],
         ['3 Gas solubility', 'drops sharply as', 'temperature rises'],
         ['4 Steam fills vessel', 'O2 and CO2 partial', 'pressure falls'],
         ['5 Gases leave water', 'and are vented', 'through top vent'],
         ['6 Deaerated water', 'stored hot, pumped', 'to the boiler']]
xs = [30, 290, 550]
for i, st in enumerate(steps[:3]): s.box(xs[i], 70, 220, 110, st, L, A, size=17)
for i, st in enumerate(steps[3:]): s.box(xs[2 - i], 250, 220, 110, st, A if i == 2 else L, A2, '#ffffff' if i == 2 else '#1a2b4a', size=17)
s.ar(250, 125, 288, 125); s.ar(510, 125, 548, 125); s.ar(660, 180, 660, 248)
s.ar(550, 305, 512, 305); s.ar(290, 305, 252, 305)
s.box(90, 400, 620, 80, ["Henry's Law: dissolved gas is proportional to the", 'partial pressure of that gas above the water'], '#ffffff', A, size=17)
fig(slug, 'deaerator-working-principle-flowchart',
    'deaerator working principle flowchart from feedwater spray to gas venting and hot storage',
    "Diagram by Instrumentation Blog showing how a deaerator heats feedwater with steam, lowers gas solubility and partial pressure, vents oxygen and CO2, then stores hot water.",
    'Deaerator working principle', s.svg())

s = S(580, 'Spray, tray and vacuum type deaerator comparison')
s.head('3 Types of Deaerator Compared', A2)
cols = [('Spray type', [['Fine droplets', 'from spray nozzles'], ['Steam heats water,', 'gases vented at top'], ['Moderate', 'deaeration'], ['Smaller boilers,', 'simple layout']]),
        ('Tray type', [['Spray nozzles', 'plus trays'], ['Rising steam', 'strips each tray'], ['Most complete', 'O2 and CO2 removal'], ['Large industrial', 'and power plants']]),
        ('Vacuum type', [['Trays and', 'spray nozzles'], ['Vacuum pump', 'on the vent line'], ['Lower vent', 'steam loss'], ['Low temperature', 'feedwater']])]
labels = ['Water contact', 'Gas removal', 'Result', 'Used in']
for i, (h, rows) in enumerate(cols):
    x = 30 + i * 250
    s.raw(f'<rect x="{x}" y="60" width="240" height="450" rx="14" fill="{L}" stroke="{A}" stroke-width="2.5"/>')
    s.raw(f'<rect x="{x}" y="60" width="240" height="50" rx="14" fill="{A if i != 1 else A2}"/>'); s.raw(f'<rect x="{x}" y="96" width="240" height="14" fill="{A if i != 1 else A2}"/>')
    s.t(x + 120, 93, h, 21, '#ffffff', 'bold')
    for j, r in enumerate(rows):
        y = 140 + j * 92
        if j: s.ln(x + 20, y - 22, x + 220, y - 22, '#99f6e4', 1.5)
        s.t(x + 120, y, labels[j], 17, GREY)
        s.t(x + 120, y + 26, r[0], 18, '#1a2b4a', 'bold'); s.t(x + 120, y + 50, r[1], 18, '#1a2b4a')
s.t(400, 548, 'All three heat feedwater with low pressure steam close to saturation', 17, GREY)
fig(slug, 'deaerator-spray-tray-vacuum-types-infographic',
    'comparison of spray, tray and vacuum deaerator types by contact method, gas removal and use',
    'Diagram by Instrumentation Blog comparing spray, tray and vacuum type deaerators by water contact, gas removal method, result and typical boiler application.',
    'Types of Deaerator Used in Boiler Systems', s.svg())

# ================= 2. Hall effect sensor =================
slug = 'how-a-hall-effect-sensor-works'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'
s = S(540, 'Hall effect principle: current through a plate, magnetic field at 90 degrees, Hall voltage across the sides')
s.head('Hall Effect Sensor Principle', A2)
s.raw(f'<rect x="200" y="170" width="360" height="160" rx="6" fill="{L}" stroke="{A2}" stroke-width="3"/>')
for x, y in ((240, 215), (520, 215), (240, 295), (520, 295)):
    s.raw(f'<circle cx="{x}" cy="{y}" r="11" fill="#ffffff" stroke="{A}" stroke-width="2"/>')
    s.ln(x - 7, y - 7, x + 7, y + 7, A, 2); s.ln(x - 7, y + 7, x + 7, y - 7, A, 2)
for x in (260, 310, 360, 410, 460, 510): s.t(x, 192, '−', 22, '#b91c1c', 'bold')
for x in (260, 310, 360, 410, 460, 510): s.t(x, 324, '+', 22, '#1d4ed8', 'bold')
s.raw(f'<path d="M500 262 Q400 262 320 205" fill="none" stroke="#b91c1c" stroke-width="2.5" stroke-dasharray="6 4" marker-end="url(#ah)"/>')
s.t(380, 290, 'electrons pushed sideways', 17, '#b91c1c', 'bold')
# current
s.ar(60, 250, 198, 250, '#1a2b4a', 3); s.t(60, 238, 'Current I in', 17, '#1a2b4a', 'bold', 'start')
s.ar(562, 250, 690, 250, '#1a2b4a', 3); s.t(626, 238, 'I out', 17, '#1a2b4a', 'bold')
# voltmeter
s.pl([(480, 170), (480, 100), (732, 100)], arrow=False)
s.pl([(480, 330), (480, 390), (758, 390), (758, 126)], arrow=False)
s.raw('<circle cx="758" cy="100" r="26" fill="#ffffff" stroke="#1a2b4a" stroke-width="2.5"/>'); s.t(758, 107, 'VH', 18, A2, 'bold')
s.t(620, 88, 'Hall voltage', 17, A2, 'bold')
s.t(300, 360, 'Hall element (semiconductor)', 17, GREY)
s.t(60, 130, 'B into page', 17, A, 'bold', 'start'); s.t(60, 152, 'at 90° to current', 17, A, 'normal', 'start')
s.box(60, 420, 680, 90, ['VH = (I × B) ÷ (n × q × t)', 'n carrier density, q charge, t plate thickness'], '#ffffff', A, size=18)
fig(slug, 'hall-effect-sensor-principle-diagram',
    'hall effect sensor principle with current, perpendicular magnetic field and hall voltage across plate',
    'Diagram by Instrumentation Blog of the Hall effect: a magnetic field at 90 degrees to the current pushes electrons to one side, giving a Hall voltage across the plate.',
    'How does Hall Effect Sensor Works?', s.svg())

s = S(580, 'Hall effect sensor signal flowchart for analog and digital output types')
s.head('From Magnetic Field to Sensor Output', A2)
s.box(30, 70, 220, 100, ['Magnetic field', 'magnet, vane, gear', 'tooth or current'], L, A, size=17)
s.box(290, 70, 220, 100, ['Hall element', 'gives a small', 'Hall voltage'], L, A, size=17)
s.box(550, 70, 220, 100, ['Amplifier', 'boosts the', 'tiny signal'], L, A, size=17)
s.ar(250, 120, 288, 120); s.ar(510, 120, 548, 120)
s.pl([(660, 170), (660, 200), (400, 200), (400, 228)])
s.dia(400, 290, 160, 120, ['Output', 'type?'], '#ffffff', A2, size=18)
s.ar(320, 290, 252, 290); s.t(286, 278, 'Analog', 17, A2, 'bold')
s.ar(480, 290, 548, 290); s.t(514, 278, 'Digital', 17, A2, 'bold')
s.box(30, 240, 220, 100, ['Analog sensor', 'voltage changes in', 'proportion to field'], L, A, size=17)
s.box(550, 240, 220, 100, ['Hall switch', 'field crosses a', 'threshold level'], L, A, size=17)
s.ar(140, 340, 140, 398); s.ar(660, 340, 660, 398)
s.box(30, 400, 220, 100, ['Continuous signal', 'position, field,', 'DC current'], A, A2, '#ffffff', size=17)
s.box(550, 400, 220, 100, ['Output High or Low', 'proximity, speed,', 'counting'], A, A2, '#ffffff', size=17)
s.t(400, 440, 'Same Hall element,', 17, GREY); s.t(400, 464, 'different output stage', 17, GREY)
s.t(400, 550, 'No contact and no moving parts, so long life and low maintenance', 17, GREY)
fig(slug, 'hall-effect-sensor-analog-digital-output-flowchart',
    'flowchart of hall effect sensor signal path to analog output or digital hall switch',
    'Diagram by Instrumentation Blog showing how a Hall effect sensor turns a magnetic field into an analog voltage or, in a Hall switch, a High or Low output.',
    'Types of Hall Effect Sensors', s.svg())

s = S(540, 'Five Hall effect sensor types with output, sensing method and applications')
s.head('Hall Effect Sensor Types and Uses', A2)
cx = [(30, 220), (250, 120), (370, 200), (570, 200)]
hd = ['Type', 'Output', 'How it senses', 'Used for']
s.raw(f'<rect x="30" y="56" width="740" height="46" rx="8" fill="{A2}"/>')
for (x, w), h in zip(cx, hd): s.t(x + w / 2, 86, h, 19, '#ffffff', 'bold')
rows = [(['Vane operated'], ['Digital'], ['Ferrous vane cuts', 'the magnet field'], ['Timing, speed,', 'position']),
        (['Digital current'], ['Digital'], ['Field around a', 'conductor'], ['Overcurrent', 'protection']),
        (['Linear current'], ['Analog'], ['Field rises', 'with current'], ['Motor control,', 'battery monitoring']),
        (['Closed loop'], ['Analog'], ['Opposing field', 'nulls the field'], ['Precision lab', 'and industry']),
        (['Gear tooth'], ['Pulses'], ['Each tooth', 'changes the field'], ['RPM, shaft', 'position'])]
for i, r in enumerate(rows):
    y = 106 + i * 68
    s.raw(f'<rect x="30" y="{y}" width="740" height="64" rx="6" fill="{L if i % 2 == 0 else "#ffffff"}" stroke="#c7d2fe" stroke-width="1.5"/>')
    for j, ((x, w), cell) in enumerate(zip(cx, r)):
        if len(cell) == 1: s.t(x + w / 2, y + 39, cell[0], 18, A2 if j < 2 else '#1a2b4a', 'bold')
        else:
            s.t(x + w / 2, y + 27, cell[0], 17, '#1a2b4a'); s.t(x + w / 2, y + 50, cell[1], 17, '#1a2b4a')
s.box(110, 460, 580, 56, ['Gear tooth speed: RPM = pulses per second × 60 ÷ teeth'], '#ffffff', A, size=18)
fig(slug, 'hall-effect-sensor-types-applications-chart',
    'chart of five hall effect sensor types with output type, sensing method and uses',
    'Diagram by Instrumentation Blog comparing vane operated, digital current, linear current, closed loop and gear tooth Hall sensors by output, sensing method and application.',
    'Applications of Hall Effect Sensors', s.svg())

# ================= 3. PCC panel =================
slug = 'pcc-panel-power-control-centre'
A, A2, L = '#b91c1c', '#7f1d1d', '#fef2f2'

def brk(s, x, y, c=A2):
    s.raw(f'<rect x="{x-12}" y="{y-12}" width="24" height="24" fill="#ffffff" stroke="{c}" stroke-width="2.5"/>')
    s.ln(x - 8, y + 8, x + 8, y - 8, c, 2)

def tr(s, x, y):
    s.raw(f'<circle cx="{x}" cy="{y}" r="18" fill="none" stroke="#1a2b4a" stroke-width="2.5"/>')
    s.raw(f'<circle cx="{x}" cy="{y+24}" r="18" fill="none" stroke="#1a2b4a" stroke-width="2.5"/>')

s = S(570, 'PCC panel single line diagram with two transformer incomers, bus coupler, DG incomer and outgoing feeders')
s.head('PCC Panel Single Line Diagram', A2)
for x, lab, anc, lx in ((220, 'TR1 11 kV/433 V', 'start', 248), (580, 'TR2 11 kV/433 V', 'end', 552)):
    s.ln(x, 56, x, 70); tr(s, x, 88); s.t(lx, 110, lab, 17, '#1a2b4a', 'bold', anc)
    s.ln(x, 130, x, 178); brk(s, x, 190); s.ln(x, 202, x, 260)
s.t(204, 196, 'I1 ACB', 17, A2, 'bold', 'end'); s.t(564, 196, 'I2 ACB', 17, A2, 'bold', 'end')
s.raw('<circle cx="720" cy="110" r="20" fill="#ffffff" stroke="#1a2b4a" stroke-width="2.5"/>'); s.t(720, 117, 'G', 18, '#1a2b4a', 'bold')
s.t(720, 78, 'DG set', 17, '#1a2b4a', 'bold')
s.ln(720, 130, 720, 178); brk(s, 720, 190); s.ln(720, 202, 720, 260); s.t(704, 196, 'DG ACB', 17, A2, 'bold', 'end')
s.ln(50, 260, 372, 260, A, 7); s.ln(428, 260, 760, 260, A, 7)
s.ln(372, 260, 388, 260, A2, 3); brk(s, 400, 260); s.ln(412, 260, 428, 260, A2, 3)
s.t(400, 236, 'BC', 18, A2, 'bold'); s.t(60, 248, 'Bus A', 17, A, 'bold', 'start'); s.t(440, 248, 'Bus B', 17, A, 'bold', 'start')
for x, nm, sub in ((100, 'MCC 1', 'motors'), (210, 'PDB', 'sub DBs'), (320, 'APFC', 'PF bank'),
                   (480, 'MCC 2', 'motors'), (590, 'DB', 'lighting'), (700, 'Chiller', 'HVAC')):
    s.ln(x, 260, x, 298); brk(s, x, 310); s.ar(x, 322, x, 356)
    s.box(x - 50, 358, 100, 62, [nm, sub], L, A, size=17)
s.t(400, 448, 'Outgoing feeders: MCCB or ACB', 17, GREY)
s.box(30, 470, 740, 80, ['Two of three interlock: only two of I1, I2 and BC closed', 'Normal: I1 and I2 closed, BC open, each transformer feeds its bus'], '#ffffff', A, size=17)
fig(slug, 'pcc-panel-single-line-diagram',
    'pcc panel single line diagram with two ACB incomers, bus coupler, DG incomer and feeders',
    'Diagram by Instrumentation Blog of a PCC panel: two transformer ACB incomers and a DG incomer feed bus sections A and B, joined by a bus coupler.',
    'How Power Flows Through a PCC Panel', s.svg())

s = S(560, 'PCC panel bus coupler operating mode decision flowchart')
s.head('PCC Panel Bus Coupler Modes', A2)
s.dia(210, 145, 280, 120, ['Both transformers', 'healthy?'], '#ffffff', A2, size=18)
s.ar(350, 145, 418, 145); s.t(384, 133, 'Yes', 17, A2, 'bold')
s.box(420, 90, 350, 110, ['Normal mode', 'I1 and I2 closed, BC open,', 'each transformer feeds', 'its own bus section'], L, A, size=17)
s.ar(210, 205, 210, 258); s.t(224, 238, 'No', 17, A2, 'bold', 'start')
s.dia(210, 320, 280, 120, ['One transformer', 'available?'], '#ffffff', A2, size=18)
s.ar(350, 320, 418, 320); s.t(384, 308, 'Yes', 17, A2, 'bold')
s.box(420, 265, 350, 110, ['Maintenance mode', 'faulty side incomer open,', 'BC closed: one transformer', 'feeds both sections'], L, A, size=17)
s.ar(210, 380, 210, 428); s.t(224, 410, 'No', 17, A2, 'bold', 'start')
s.box(50, 430, 320, 100, ['DG mode', 'mains incomers open,', 'DG incomer feeds', 'the essential bus'], A, A2, '#ffffff', size=17)
s.raw(f'<rect x="420" y="420" width="350" height="110" rx="10" fill="#ffffff" stroke="{A}" stroke-width="2" stroke-dasharray="7 5"/>')
for i, ln_ in enumerate(['Two of three rule', 'never close I1, I2 and BC', 'together: paralleling roughly', 'doubles the fault current']):
    s.t(595, 452 + i * 23, ln_, 17, A2 if i == 0 else '#1a2b4a', 'bold' if i == 0 else 'normal')
fig(slug, 'pcc-panel-bus-coupler-interlock-flowchart',
    'flowchart of PCC panel bus coupler modes: normal, maintenance and DG with two of three interlock',
    'Diagram by Instrumentation Blog of PCC panel operating modes: normal with bus coupler open, maintenance with one transformer feeding both sections, and DG mode on grid failure.',
    'Bus Coupler and Interlock Logic', s.svg())

s = S(590, 'PCC panel incomer sizing and fault level formula card with two worked examples')
s.head('PCC Panel Incomer and Fault Level', A2)
s.box(30, 58, 740, 84, ['Full load current I = kVA × 1000 ÷ (√3 × V)', 'Fault current Isc ≈ I × 100 ÷ Z percent'], A, A2, '#ffffff', size=19)
ex = [('Example 1', '1600 kVA, 433 V, Z 6.25%', 'I = 1600 × 1000 ÷ (1.732 × 433)', '2133.4 A', 'Next ACB frame: 2500 A', 'Isc = 2133.4 × 100 ÷ 6.25', '34.1 kA'),
      ('Example 2', '1000 kVA, 433 V, Z 5%', 'I = 1000 × 1000 ÷ (1.732 × 433)', '1333.4 A', 'ACB frame: 1600 A', 'Isc = 1333.4 × 100 ÷ 5', '26.7 kA')]
for i, e in enumerate(ex):
    x = 30 + i * 380
    s.raw(f'<rect x="{x}" y="160" width="360" height="350" rx="14" fill="{L}" stroke="{A}" stroke-width="2.5"/>')
    s.t(x + 180, 192, e[0], 20, A2, 'bold'); s.t(x + 180, 220, e[1], 18, '#1a2b4a', 'bold')
    s.t(x + 180, 258, e[2], 17, '#1a2b4a'); s.t(x + 180, 300, e[3], 32, A, 'bold')
    s.t(x + 180, 334, e[4], 18, '#1a2b4a', 'bold')
    s.ln(x + 30, 356, x + 330, 356, '#fecaca', 1.5)
    s.t(x + 180, 390, e[5], 17, '#1a2b4a'); s.t(x + 180, 434, e[6], 32, A, 'bold')
    s.t(x + 180, 470, 'busbars and breakers', 17, GREY); s.t(x + 180, 493, 'must be rated above this', 17, GREY)
s.t(400, 545, 'Assumes an infinite upstream source, so it gives a safe upper value', 17, GREY)
s.t(400, 572, 'Breaking capacity of the ACB must exceed the fault level', 17, GREY)
fig(slug, 'pcc-panel-incomer-sizing-fault-level-infographic',
    'pcc panel incomer sizing card with full load current, ACB frame and fault level examples',
    'Diagram by Instrumentation Blog of PCC panel incomer sizing for 1600 kVA and 1000 kVA transformers at 433 V: full load current, ACB frame and prospective fault level.',
    'Sizing the Incomer and Fault Level', s.svg())

if __name__ == '__main__': main()
