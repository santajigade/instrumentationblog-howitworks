import sys; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'

def circ(s, x, y, r, txt, fill, stroke, tc='#1a2b4a', size=17):
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2.5"/>')
    s.t(x, y + size * 0.35, txt, size, tc, 'bold')

# ================= 1. Boiler drum level control =================
slug = 'boiler-drum-level-control'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'
W = '#0369a1'
s = S(540, 'Three element boiler drum level control loop with level, steam flow and feedwater flow')
s.head('Three Element Drum Level Control Loop', A2)
# drum
s.raw(f'<rect x="220" y="105" width="260" height="95" rx="40" fill="#ffffff" stroke="#1a2b4a" stroke-width="2.5"/>')
s.raw(f'<path d="M222 160 L478 160 L478 162 Q478 198 440 198 L260 198 Q222 198 222 162 Z" fill="#bfdbfe"/>')
s.ln(222, 160, 478, 160, W, 2)
s.t(350, 140, 'Steam drum', 18, A2, 'bold'); s.t(350, 188, 'water', 17, W)
# steam out
s.pl([(440, 105), (440, 75), (780, 75)], '#6b7280', 5)
s.t(560, 62, 'Steam to load', 17, GREY)
circ(s, 700, 75, 22, 'FT', '#ffffff', A2)
s.t(688, 130, 'Steam flow', 17, A2, 'bold', 'end')
# level transmitter
s.ln(480, 160, 516, 160, '#1a2b4a', 2.5)
circ(s, 540, 160, 24, 'LT', '#ffffff', A2)
s.t(540, 122, 'Drum level', 17, A2, 'bold')
# feedwater line into drum left
s.ln(30, 180, 222, 180, W, 5)
s.t(20, 150, 'Feedwater in', 17, W, 'bold', 'start')
circ(s, 80, 180, 20, 'FT', '#ffffff', W)
s.raw(f'<polygon points="148,170 148,190 160,180" fill="#ffffff" stroke="#1a2b4a" stroke-width="2"/>')
s.raw(f'<polygon points="172,170 172,190 160,180" fill="#ffffff" stroke="#1a2b4a" stroke-width="2"/>')
# controllers
s.pl([(540, 184), (540, 238)], A2, 2.5, dash='7 5')
s.box(480, 240, 140, 56, ['LIC', 'level control'], L, A, size=17)
s.ar(440, 268, 478, 268, A2); s.t(432, 274, 'SP', 17, A2, 'bold', 'end')
s.raw(f'<circle cx="700" cy="268" r="22" fill="#ffffff" stroke="{A2}" stroke-width="2.5"/>'); s.t(700, 275, 'Σ', 20, A2, 'bold')
s.ar(620, 268, 676, 268, A2)
s.ar(700, 99, 700, 244, A2, dash='7 5')
s.t(712, 200, 'feed', 17, A2, 'normal', 'start'); s.t(712, 222, 'forward', 17, A2, 'normal', 'start')
s.box(480, 352, 140, 56, ['FIC', 'feedwater'], A, A2, '#ffffff', size=17)
s.pl([(700, 292), (700, 380), (624, 380)], A2, 2.5)
s.t(712, 345, 'flow SP', 17, A2, 'normal', 'start')
s.pl([(80, 202), (80, 440), (550, 440), (550, 412)], W, 2.5, dash='7 5')
s.pl([(480, 380), (160, 380), (160, 193)], A, 2.5)
s.t(320, 370, 'valve signal', 17, A, 'bold')
s.t(300, 430, 'feedwater flow', 17, W, 'bold')
s.t(400, 485, 'Level and steam flow set the feedwater flow setpoint (cascade)', 18, '#1a2b4a')
s.t(400, 515, 'The feedwater flow loop corrects feedwater pressure changes fast', 18, GREY)
fig(slug, 'boiler-drum-level-control-three-element-loop-diagram',
    'boiler drum level control three element loop with level, steam flow and feedwater flow transmitters',
    'Diagram by Instrumentation Blog showing three element drum level control: level controller plus steam flow feedforward set the feedwater flow controller, which drives the feedwater valve.',
    'Three Element Boiler Drum Level Control', s.svg())

s = S(580, 'Flowchart for choosing single, two or three element drum level control')
s.head('Which Drum Level Control Type to Use?', A2)
s.box(270, 55, 260, 50, ['Select the control type'], A, A2, '#ffffff', size=18)
s.ar(400, 105, 400, 122)
s.dia(400, 180, 400, 110, ['Single boiler, single pump', 'and stable steam load?'], L, A, size=18)
s.ar(600, 180, 628, 180); s.t(614, 168, 'Yes', 17, A2, 'bold')
s.box(630, 145, 160, 70, ['Single element', 'level only'], '#ffffff', A, size=17)
s.ar(400, 235, 400, 268); s.t(412, 258, 'No', 17, A2, 'bold', 'start')
s.dia(400, 325, 400, 110, ['Feedwater pressure', 'steady?'], L, A, size=18)
s.ar(600, 325, 628, 325); s.t(614, 313, 'Yes', 17, A2, 'bold')
s.box(630, 285, 160, 80, ['Two element', 'level and', 'steam flow'], '#ffffff', A, size=17)
s.ar(400, 380, 400, 412); s.t(412, 402, 'No', 17, A2, 'bold', 'start')
s.box(260, 414, 280, 86, ['Three element', 'level, steam flow', 'and feedwater flow'], A, A2, '#ffffff', size=18)
s.t(130, 445, 'Varying loads,', 17, GREY); s.t(130, 467, 'pressure or', 17, GREY); s.t(130, 489, 'many pumps', 17, GREY)
s.t(400, 545, 'Each added element handles load changes and shrink and swell better', 18, '#1a2b4a')
fig(slug, 'boiler-drum-level-control-type-selection-flowchart',
    'flowchart to choose single, two or three element boiler drum level control',
    'Diagram by Instrumentation Blog showing how to pick single element, two element or three element drum level control from the load, pump and feedwater pressure conditions.',
    'Types of Boiler Drum Level Control', s.svg())

s = S(520, 'Infographic of drum level limits and drum level controller functions')
s.head('Why the Drum Level Must Stay in Band', A2)
gx, gy0, gy1 = 60, 75, 465
s.raw(f'<rect x="{gx}" y="{gy0}" width="110" height="{gy1-gy0}" rx="12" fill="#ffffff" stroke="#1a2b4a" stroke-width="2.5"/>')
s.raw(f'<rect x="{gx+3}" y="250" width="104" height="{gy1-253}" rx="10" fill="#bfdbfe"/>')
s.ln(gx, 250, gx + 110, 250, W, 3)
s.ln(gx - 15, 140, gx + 125, 140, '#dc2626', 3, '8 5'); s.ln(gx - 15, 385, gx + 125, 385, '#dc2626', 3, '8 5')
s.t(115, 132, 'High alarm', 17, '#dc2626', 'bold'); s.t(115, 410, 'Low alarm', 17, '#dc2626', 'bold')
s.t(115, 240, 'Setpoint', 17, W, 'bold')
s.ar(200, 140, 238, 120, '#dc2626'); s.ar(200, 385, 238, 405, '#dc2626'); s.ar(200, 250, 238, 262, A2)
cards = [(70, 'Level too high', ['Water mixes with the steam', 'Boiler efficiency drops', 'Moisture reaches turbine'], '#fef2f2', '#dc2626'),
         (205, 'Controller keeps it steady', ['Holds the setpoint automatically', 'Compensates shrink and swell', 'Auto and manual valve control'], L, A),
         (340, 'Level too low', ['Boiler tubes are exposed', 'Tubes overheat', 'Serious tube damage'], '#fef2f2', '#dc2626')]
for y, h, ls, f, c in cards:
    s.raw(f'<rect x="245" y="{y}" width="530" height="120" rx="12" fill="{f}" stroke="{c}" stroke-width="2.5"/>')
    s.t(270, y + 32, h, 20, c if c != A else A2, 'bold', 'start')
    for j, l in enumerate(ls): s.t(270, y + 60 + j * 22, l, 17, '#1a2b4a', 'normal', 'start')
s.t(400, 500, 'The controller also shows level, steam flow, valve position and alarms', 18, GREY)
fig(slug, 'boiler-drum-level-control-high-low-level-infographic',
    'drum level high and low alarm effects and the drum level controller functions',
    'Diagram by Instrumentation Blog showing what happens when drum level goes too high or too low and how the drum level controller holds the setpoint.',
    'Main Functions of the Drum Level Controller', s.svg())

# ================= 2. Motor efficiency classes =================
slug = 'motor-efficiency-classes-iec-60034'
A, A2, L = '#15803d', '#14532d', '#f0fdf4'
s = S(560, 'Power flow and losses of a 7.5 kW motor in IE1 and IE3 classes')
s.head('Where the Power Goes: 7.5 kW Motor, IE1 vs IE3', A2)
for y, cls, eff, inp, loss, c in [(62, 'IE1', '86.0%', '8.72 kW', '1.22 kW', '#b45309'), (186, 'IE3', '90.4%', '8.30 kW', '0.80 kW', A)]:
    s.box(20, y, 120, 70, [cls, eff], c, c, '#ffffff', size=18)
    s.box(170, y, 160, 70, ['Electrical in', inp], '#ffffff', c, size=18)
    s.ar(330, y + 35, 368, y + 35, c)
    s.box(370, y, 130, 70, ['Motor'], L, c, size=18)
    s.ar(500, y + 35, 538, y + 35, c)
    s.box(540, y, 170, 70, ['Shaft output', '7.5 kW'], '#ffffff', c, size=18)
    s.ar(435, y + 70, 435, y + 104, '#dc2626', 3)
    s.t(450, y + 98, 'Losses ' + loss + ' as heat', 17, '#dc2626', 'bold', 'start')
s.t(400, 338, 'Four loss sources the IE class must keep low', 18, A2, 'bold')
for i, ls in enumerate([['Copper', 'I squared R'], ['Iron', 'core losses'], ['Friction', 'and windage'], ['Stray load', 'losses']]):
    s.box(20 + i * 195, 352, 175, 66, ls, L, A, size=17)
s.t(400, 455, 'Loss cut: (1.22 minus 0.80) / 1.22 = 34.4% fewer losses', 19, A2, 'bold')
s.t(400, 487, 'Efficiency rises only 4.4 points, yet losses fall by about a third', 18, '#1a2b4a')
s.t(400, 519, 'Power saved 0.42 kW, or 3360 kWh per year at 8000 h', 18, GREY)
fig(slug, 'motor-efficiency-classes-ie1-ie3-power-loss-diagram',
    'motor efficiency classes compared: power flow and heat losses of 7.5 kW IE1 and IE3 motors',
    'Diagram by Instrumentation Blog showing a 7.5 kW motor taking 8.72 kW at IE1 and 8.30 kW at IE3, cutting losses from 1.22 to 0.80 kW.',
    'How Motor Efficiency Classes Affect Energy Losses', s.svg())

s = S(570, 'Flowchart to verify an IE class claim from the motor nameplate')
s.head('How to Verify an IE Class on a Nameplate', A2)
s.box(150, 58, 500, 62, ['Step 1: read the nameplate', 'rated kW, pole count, 50 or 60 Hz'], L, A, size=18)
s.ar(400, 120, 400, 140)
s.box(150, 142, 500, 62, ['Step 2: look up the minimum', 'IEC 60034 30 1 table for that class'], L, A, size=18)
s.ar(400, 204, 400, 228)
s.dia(400, 290, 420, 120, ['Step 3: nameplate efficiency', 'at or above the minimum?'], '#ffffff', A, size=18)
s.ar(190, 290, 172, 290, '#dc2626'); s.t(181, 278, 'No', 17, '#dc2626', 'bold')
s.box(15, 250, 155, 80, ['Not valid', 'IE marking', 'is wrong'], '#fef2f2', '#dc2626', size=17)
s.ar(400, 350, 400, 376); s.t(412, 368, 'Yes', 17, A2, 'bold', 'start')
s.box(150, 378, 500, 62, ['Step 4: ask for the test certificate', 'measured per IEC 60034 2 1, accredited lab'], L, A, size=18)
s.ar(400, 440, 400, 462)
s.box(250, 464, 300, 50, ['IE class verified'], A, A2, '#ffffff', size=19)
s.t(400, 548, 'A nameplate alone is not enough proof for compliance', 18, GREY)
fig(slug, 'motor-efficiency-classes-nameplate-verification-flowchart',
    'flowchart to verify an IE motor efficiency class from nameplate, standard table and test certificate',
    'Diagram by Instrumentation Blog showing four steps to verify an IE class: read the nameplate, look up the minimum, compare efficiency and check the test certificate.',
    'How to Read the IE Class from a Motor Nameplate', s.svg())

s = S(550, 'Bar chart of IEC 60034 30 1 minimum efficiencies for IE1 to IE4')
s.head('Minimum Efficiency by IE Class (4 Pole, 50 Hz)', A2)
cols = ['#a8a29e', '#86efac', '#22c55e', '#14532d']
for i, c in enumerate(cols):
    x = 210 + i * 100
    s.raw(f'<rect x="{x}" y="56" width="18" height="18" fill="{c}"/>'); s.t(x + 26, 71, f'IE{i+1}', 17, '#1a2b4a', 'bold', 'start')
def Y(v): return 440 - (v - 75) * 13
for v in (75, 80, 85, 90, 95, 100):
    s.ln(85, Y(v), 775, Y(v), '#e5e7eb', 1.5); s.t(78, Y(v) + 6, str(v), 17, GREY, 'normal', 'end')
s.ln(85, 440, 775, 440, '#1a2b4a', 2)
data = [('1.5 kW', [77.2, 82.8, 85.3, 88.7]), ('7.5 kW', [86.0, 88.7, 90.4, 92.6]), ('75 kW', [92.7, 94.1, 95.0, 96.1]), ('375 kW', [94.7, 95.8, 96.5, 97.3])]
for g, (lab, vals) in enumerate(data):
    x0 = 100 + g * 170
    for i, v in enumerate(vals):
        x = x0 + i * 40
        s.raw(f'<rect x="{x}" y="{Y(v):.1f}" width="37" height="{440-Y(v):.1f}" fill="{cols[i]}"/>')
        s.t(x + 18.5, Y(v) - 6, f'{v:.1f}', 17, '#1a2b4a')
    s.t(x0 + 78, 464, lab, 18, '#1a2b4a', 'bold')
s.t(40, 110, '%', 18, GREY, 'bold')
s.t(400, 502, 'IE1 to IE3 gap: 8.1 points at 1.5 kW, only 1.8 points at 375 kW', 18, A2, 'bold')
s.t(400, 532, 'IE3 is the mandatory minimum in the EU and India above 0.75 kW', 18, GREY)
fig(slug, 'motor-efficiency-classes-minimum-efficiency-chart',
    'motor efficiency classes chart of IE1 to IE4 efficiency at 1.5, 7.5, 75 and 375 kW',
    'Diagram by Instrumentation Blog charting IEC 60034 30 1 minimum efficiencies for 4 pole 50 Hz motors, showing the class gap narrowing at higher power ratings.',
    'Real Efficiency Numbers: What the IEC 60034-30-1 Table Says', s.svg())

# ================= 3. Karnaugh map =================
slug = 'karnaugh-map-explained'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'
s = S(490, 'Three variable Karnaugh maps with Gray code columns and two groups of four')
s.head('3 Variable Karnaugh Map in Gray Code', A2)
order = ['00', '01', '11', '10']; mval = {'00': 0, '01': 1, '11': 3, '10': 2}
def kmap(x0, ones, title):
    y0, c = 150, 70
    s.t(x0 + 140, 90, title, 19, A2, 'bold')
    s.t(x0 + 140, 118, 'BC', 17, GREY, 'bold')
    s.t(x0 - 48, y0 + 75, 'A', 17, GREY, 'bold')
    for j, g in enumerate(order): s.t(x0 + j * c + 35, 142, g, 17, '#1a2b4a', 'bold')
    for r in range(2):
        s.t(x0 - 18, y0 + r * c + 42, str(r), 17, '#1a2b4a', 'bold')
        for j, g in enumerate(order):
            m = 4 * r + mval[g]; on = m in ones
            s.raw(f'<rect x="{x0+j*c}" y="{y0+r*c}" width="{c}" height="{c}" fill="{L if on else "#ffffff"}" stroke="#1a2b4a" stroke-width="1.5"/>')
            s.t(x0 + j * c + 35, y0 + r * c + 36, '1' if on else '0', 24, A2 if on else '#9ca3af', 'bold')
            s.t(x0 + j * c + 35, y0 + r * c + 60, f'm{m}', 17, GREY)
kmap(70, {1, 3, 5, 7}, 'Group 1, 3, 5, 7')
s.raw(f'<rect x="146" y="156" width="128" height="128" rx="18" fill="none" stroke="{A}" stroke-width="4"/>')
s.t(210, 330, 'F = C', 24, A2, 'bold'); s.t(210, 360, 'C stays 1; A and B change', 17, GREY)
kmap(450, {0, 2, 4, 6}, 'Group 0, 2, 4, 6')
s.raw(f'<path d="M 516 156 L 470 156 Q 456 156 456 170 L 456 270 Q 456 284 470 284 L 516 284" fill="none" stroke="{A}" stroke-width="4"/>')
s.raw(f'<path d="M 664 156 L 710 156 Q 724 156 724 170 L 724 270 Q 724 284 710 284 L 664 284" fill="none" stroke="{A}" stroke-width="4"/>')
s.t(590, 330, "F = C'", 24, A2, 'bold'); s.t(590, 360, 'Edge columns wrap; C stays 0', 17, GREY)
s.t(400, 415, 'Columns run 00, 01, 11, 10: neighbours differ by one bit', 18, '#1a2b4a', 'bold')
s.t(400, 447, 'The left and right columns are neighbours too, so groups can wrap', 18, GREY)
fig(slug, 'karnaugh-map-gray-code-grouping-diagram',
    'three variable Karnaugh map with Gray code columns and groups giving F equals C',
    'Diagram by Instrumentation Blog showing a 3 variable Karnaugh map in Gray code, with minterms 1, 3, 5, 7 grouped to C and wrapped minterms 0, 2, 4, 6 to C prime.',
    'How Cells Are Arranged Using Gray Code', s.svg())

s = S(600, 'Flowchart of the Karnaugh map simplification procedure')
s.head('Simplifying With a Karnaugh Map', A2)
s.box(200, 58, 400, 64, ['1. Fill the Gray code grid', 'one cell per truth table row'], L, A, size=18)
s.ar(400, 122, 400, 144)
s.box(200, 146, 400, 84, ['2. Circle the largest group', '1, 2, 4, 8 or 16 adjacent cells', 'edges wrap, no diagonals'], L, A, size=18)
s.ar(400, 230, 400, 254)
s.dia(400, 315, 380, 120, ['Every 1 in at least', 'one group?'], '#ffffff', A, size=18)
s.pl([(590, 315), (690, 315), (690, 188), (602, 188)], A2, 2.5); s.t(630, 303, 'No', 17, A2, 'bold')
s.t(702, 250, 'group', 17, A2, 'normal', 'start'); s.t(702, 272, 'the rest', 17, A2, 'normal', 'start')
s.t(105, 285, "Don't care", 17, A2, 'bold'); s.t(105, 308, 'cells: use only', 17, GREY); s.t(105, 331, 'if they make a', 17, GREY); s.t(105, 354, 'bigger group', 17, GREY)
s.ar(400, 375, 400, 400); s.t(412, 393, 'Yes', 17, A2, 'bold', 'start')
s.box(200, 402, 400, 64, ['3. Read each group', 'keep variables that stay constant'], L, A, size=18)
s.ar(400, 466, 400, 488)
s.box(200, 490, 400, 60, ['4. OR the group terms', 'minimal SOP expression'], A, A2, '#ffffff', size=18)
s.t(400, 582, "Example: minterms 0, 1, 2, 3 keep only A = 0, so F = A'", 18, GREY)
fig(slug, 'karnaugh-map-simplification-steps-flowchart',
    'Karnaugh map simplification steps flowchart from filling the grid to the final SOP expression',
    'Diagram by Instrumentation Blog showing how to simplify with a Karnaugh map: fill the grid, circle the largest groups, cover every 1, read and OR the terms.',
    'Grouping Rules That Make Simplification Work', s.svg())

s = S(500, 'Infographic of Karnaugh map sizes and valid group sizes')
s.head('K Map Sizes and Valid Group Sizes', A2)
def grid(x, y, r, c, sz=34):
    for i in range(r):
        for j in range(c):
            s.raw(f'<rect x="{x+j*sz}" y="{y+i*sz}" width="{sz}" height="{sz}" fill="{L}" stroke="{A}" stroke-width="1.5"/>')
grid(140 - 34, 115, 2, 2); grid(400 - 68, 115, 2, 4); grid(660 - 68, 80, 4, 4)
for x, a, b in [(140, '2 variables', '4 cells, 2 by 2'), (400, '3 variables', '8 cells, 2 by 4'), (660, '4 variables', '16 cells, 4 by 4')]:
    s.t(x, 248, a, 19, A2, 'bold'); s.t(x, 272, b, 17, GREY)
s.ln(30, 296, 770, 296, '#e5e7eb', 2)
s.t(220, 330, 'Valid group sizes', 19, '#15803d', 'bold'); s.t(600, 330, 'Never valid', 19, '#dc2626', 'bold')
for i, n in enumerate([1, 2, 4, 8, 16]):
    circ(s, 100 + i * 60, 375, 24, str(n), '#dcfce7', '#15803d', '#14532d', 18)
for i, n in enumerate([3, 5, 6]):
    x = 540 + i * 60
    s.raw(f'<circle cx="{x}" cy="375" r="24" fill="#fee2e2" stroke="#dc2626" stroke-width="2.5"/>')
    s.ln(x - 17, 392, x + 17, 358, '#fca5a5', 3)
    s.t(x, 381, str(n), 18, '#7f1d1d', 'bold')
s.t(400, 438, 'In a 4 variable map, a group of 2 drops 1 variable, 4 drops 2, 8 drops 3', 18, '#1a2b4a')
s.t(400, 470, 'Each added variable doubles the cells; pick the largest group first', 18, GREY)
fig(slug, 'karnaugh-map-sizes-and-group-rules-infographic',
    'Karnaugh map sizes for 2, 3 and 4 variables with valid and invalid group sizes',
    'Diagram by Instrumentation Blog showing 2, 3 and 4 variable Karnaugh map grids and the valid power of two group sizes 1, 2, 4, 8 and 16.',
    'K Map Sizes for 2, 3, and 4 Variables', s.svg())

# ================= 4. IEC 61850 =================
slug = 'iec-61850-substation-automation-goose-mms-sampled-values'
A, A2, L = '#0369a1', '#0c4a6e', '#f0f9ff'
O = '#b45309'
s = S(570, 'IEC 61850 substation architecture with station bus and process bus')
s.head('IEC 61850 Substation Architecture', A2)
s.t(30, 58, 'Station level', 17, GREY, 'bold', 'start')
for x, ls in [(40, ['SCADA HMI', 'MMS client']), (220, ['Gateway', 'control centre']), (400, ['Engineering', 'PC, SCL files'])]:
    s.box(x, 66, 160, 64, ls, L, A, size=17); s.ln(x + 80, 130, x + 80, 165, A2, 2.5)
s.ln(30, 165, 570, 165, A2, 6)
s.t(585, 160, 'Station bus', 18, A2, 'bold', 'start'); s.t(585, 184, 'GOOSE: under 4 ms', 17, '#1a2b4a', 'normal', 'start'); s.t(585, 206, 'MMS: TCP/IP port 102', 17, '#1a2b4a', 'normal', 'start')
s.t(30, 196, 'Bay level', 17, GREY, 'bold', 'start')
for x, ls in [(40, ['Protection', 'IED']), (220, ['Bay', 'controller']), (400, ['Protection', 'IED'])]:
    s.ln(x + 80, 165, x + 80, 205, A2, 2.5); s.box(x, 205, 160, 64, ls, A, A2, '#ffffff', size=17); s.ln(x + 80, 269, x + 80, 310, O, 2.5)
s.ln(30, 310, 570, 310, O, 6)
s.t(585, 305, 'Process bus', 18, O, 'bold', 'start'); s.t(585, 329, 'Sampled Values', 17, '#1a2b4a', 'normal', 'start'); s.t(585, 351, '80 or 256 per cycle', 17, '#1a2b4a', 'normal', 'start'); s.t(585, 373, 'PTP within 1 µs', 17, '#1a2b4a', 'normal', 'start')
s.t(30, 342, 'Process level', 17, GREY, 'bold', 'start')
for x in (130, 330):
    s.ln(x + 80, 310, x + 80, 350, O, 2.5); s.box(x, 350, 160, 60, ['Merging unit', 'digitises'], '#fff7ed', O, size=17)
    s.ln(x + 80, 410, x + 80, 440, '#1a2b4a', 2.5); s.box(x, 440, 160, 50, ['CT and VT'], '#ffffff', '#1a2b4a', size=17)
s.t(400, 530, 'A GOOSE trip under 4 ms replaces hardwired copper trip wires', 18, '#1a2b4a', 'bold')
s.t(400, 558, 'SV streams replace analogue CT and VT cables to each relay', 17, GREY)
fig(slug, 'iec-61850-substation-architecture-station-process-bus-diagram',
    'IEC 61850 substation architecture with station bus, process bus, IEDs and merging units',
    'Diagram by Instrumentation Blog showing an IEC 61850 substation: SCADA and gateway on the station bus, protection IEDs, and merging units streaming Sampled Values on the process bus.',
    'What IEC 61850 Replaced and Why It Matters', s.svg())

s = S(590, 'Flowchart of GOOSE heartbeat and retransmission burst after a state change')
s.head('GOOSE Message Behaviour After an Event', A2)
s.box(200, 58, 400, 64, ['Normal state', 'heartbeat every T0 = 1000 ms'], L, A, size=18)
s.ar(400, 122, 400, 152)
s.dia(400, 210, 360, 110, ['State change,', 'such as a trip?'], '#ffffff', A, size=18)
s.pl([(220, 210), (120, 210), (120, 90), (198, 90)], A2, 2.5); s.t(170, 198, 'No', 17, A2, 'bold')
s.ar(400, 265, 400, 290); s.t(412, 284, 'Yes', 17, A2, 'bold', 'start')
s.box(200, 292, 400, 64, ['Publish at once, t = 0', 'new StNum, multicast on the LAN'], A, A2, '#ffffff', size=18)
s.ar(400, 356, 400, 380)
s.box(200, 382, 400, 64, ['Retransmission burst', 'after 2 ms, 4 ms, 8 ms, doubling'], L, A, size=18)
s.ar(400, 446, 400, 470)
s.box(200, 472, 400, 64, ['Back to heartbeat', 'interval grows until T0 again'], L, A, size=18)
s.pl([(600, 504), (690, 504), (690, 90), (602, 90)], A2, 2.5, dash='7 5')
s.t(400, 572, 'Subscribers act at once and use StNum and SqNum to spot lost frames', 17, GREY)
fig(slug, 'iec-61850-goose-retransmission-flowchart',
    'IEC 61850 GOOSE heartbeat and retransmission burst flowchart after a protection trip',
    'Diagram by Instrumentation Blog showing GOOSE behaviour: 1000 ms heartbeat, immediate publish on a state change, then repeats after 2, 4 and 8 ms until T0.',
    'GOOSE: Generic Object-Oriented Substation Event', s.svg())

s = S(520, 'Comparison cards for GOOSE, MMS and Sampled Values')
s.head('GOOSE vs MMS vs Sampled Values', A2)
rows = ['Layer', 'Model', 'Timing', 'Network', 'Replaces']
cards = [('GOOSE', 'protection events', A, ['Layer 2 multicast', 'Publisher, subscriber', 'Under 4 ms (P1)', 'Substation LAN only', 'Hardwired trip wires']),
         ('MMS', 'SCADA data', '#15803d', ['Layer 7 over TCP/IP', 'Client and server', '100 ms to seconds', 'Crosses routers', 'DNP3 or Modbus links']),
         ('Sampled Values', 'CT and VT samples', O, ['Layer 2 stream', 'Publisher, subscriber', '0.25 ms per sample', 'Process bus only', 'CT and VT cables'])]
for i, (n, sub, c, vals) in enumerate(cards):
    x = 20 + i * 258
    s.raw(f'<rect x="{x}" y="62" width="244" height="410" rx="14" fill="#ffffff" stroke="{c}" stroke-width="2.5"/>')
    s.raw(f'<path d="M{x} 76 Q{x} 62 {x+14} 62 L{x+230} 62 Q{x+244} 62 {x+244} 76 L{x+244} 130 L{x} 130 Z" fill="{c}"/>')
    s.t(x + 122, 92, n, 22, '#ffffff', 'bold'); s.t(x + 122, 118, sub, 17, '#ffffff')
    for j, (r, v) in enumerate(zip(rows, vals)):
        y = 160 + j * 62
        s.t(x + 18, y, r, 17, GREY, 'bold', 'start'); s.t(x + 18, y + 24, v, 18, '#1a2b4a', 'normal', 'start')
        if j < 4: s.ln(x + 14, y + 38, x + 230, y + 38, '#e5e7eb', 1.5)
s.t(400, 505, 'GOOSE and SV stay on Layer 2; only MMS can be routed to the control centre', 17, GREY)
fig(slug, 'iec-61850-goose-mms-sampled-values-comparison-infographic',
    'IEC 61850 GOOSE vs MMS vs Sampled Values comparison of layer, timing and use',
    'Diagram by Instrumentation Blog comparing the three IEC 61850 services by network layer, communication model, timing, network scope and the wiring each one replaces.',
    'GOOSE vs MMS vs Sampled Values: Protocol Comparison', s.svg())

# ================= 5. LVDT =================
slug = 'lvdt-linear-variable-differential-transformer'
A, A2, L = '#be185d', '#831843', '#fdf2f8'
C1, C2 = '#fbcfe8', '#fde68a'
s = S(540, 'LVDT construction with primary, two secondaries, movable core and output wiring')
s.head('LVDT Construction and Wiring', A2)
circ(s, 400, 78, 22, '~', '#ffffff', A2, A2, 22)
s.pl([(372, 135), (372, 78), (378, 78)], A2, 2.5, False); s.pl([(428, 135), (428, 78), (422, 78)], A2, 2.5, False)
s.t(445, 72, 'AC 5 to 12 V', 17, A2, 'bold', 'start'); s.t(445, 94, '50 to 400 Hz', 17, A2, 'normal', 'start')
s.raw(f'<rect x="150" y="175" width="500" height="70" fill="#f3f4f6" stroke="#1a2b4a" stroke-width="2"/>')
for x, lab, f in [(160, 'S1', C1), (330, 'Primary', C2), (500, 'S2', C1)]:
    s.raw(f'<rect x="{x}" y="135" width="140" height="40" fill="{f}" stroke="#1a2b4a" stroke-width="2"/>')
    s.raw(f'<rect x="{x}" y="245" width="140" height="40" fill="{f}" stroke="#1a2b4a" stroke-width="2"/>')
    s.t(x + 70, 162, lab, 18, '#1a2b4a', 'bold')
s.raw(f'<rect x="310" y="196" width="180" height="28" rx="4" fill="#9ca3af" stroke="#1a2b4a" stroke-width="2"/>')
s.t(400, 216, 'Soft iron core', 17, '#ffffff', 'bold')
s.ln(490, 210, 740, 210, '#4b5563', 4)
s.ar(715, 250, 765, 250, A2); s.ar(715, 250, 668, 250, A2)
s.t(715, 280, 'Displacement', 17, A2, 'bold')
s.t(100, 216, 'Former', 17, GREY, 'bold')
s.pl([(280, 285), (280, 320), (520, 320), (520, 285)], A, 2.5, False)
s.t(400, 312, 'series opposition', 17, A, 'bold')
s.pl([(180, 285), (180, 395)], A, 2.5, False); s.pl([(620, 285), (620, 395)], A, 2.5, False)
s.raw(f'<circle cx="180" cy="400" r="6" fill="#ffffff" stroke="{A}" stroke-width="2.5"/><circle cx="620" cy="400" r="6" fill="#ffffff" stroke="{A}" stroke-width="2.5"/>')
s.t(400, 407, 'Vout = Vs1 minus Vs2', 20, A2, 'bold')
s.t(400, 470, 'S1 and S2 have equal turns, wound in opposite directions', 18, '#1a2b4a')
s.t(400, 502, 'Core at centre: Vs1 equals Vs2, so Vout is nearly zero (null)', 18, GREY)
fig(slug, 'lvdt-construction-and-wiring-diagram',
    'LVDT construction diagram with primary coil, secondaries S1 and S2 and movable soft iron core',
    'Diagram by Instrumentation Blog showing LVDT construction: central primary on AC excitation, two secondaries in series opposition and a movable soft iron core giving Vout.',
    'Construction of LVDT', s.svg())

s = S(570, 'Flowchart of LVDT working steps from excitation to output phase')
s.head('LVDT Working Step by Step', A2)
steps = ['AC excitation on the primary winding', 'Primary sets up alternating flux in the core', 'Flux induces Vs1 in S1 and Vs2 in S2',
         'Series opposition: Vo = Vs1 minus Vs2', 'Null position: equal coupling, Vo near zero', 'Core moves: Vo rises with displacement']
for i, st in enumerate(steps):
    y = 58 + i * 68
    s.box(150, y, 500, 50, [st], L if i % 2 == 0 else '#ffffff', A, size=18)
    num(s, 120, y + 25, i + 1, A)
    if i < 5: s.ar(400, y + 50, 400, y + 66)
s.pl([(400, 448), (400, 466), (245, 466), (245, 488)], A2, 2.5); s.pl([(400, 466), (555, 466), (555, 488)], A2, 2.5)
s.box(110, 490, 270, 62, ['Towards S1', 'in phase with primary'], A, A2, '#ffffff', size=17)
s.box(420, 490, 270, 62, ['Towards S2', '180° out of phase'], A2, A2, '#ffffff', size=17)
fig(slug, 'lvdt-working-steps-flowchart',
    'LVDT working steps flowchart from AC excitation to differential output and phase',
    'Diagram by Instrumentation Blog showing the six working steps of an LVDT and how the output phase shows whether the core moved towards S1 or S2.',
    'Construction and Working of LVDT in Simple Steps', s.svg())

s = S(520, 'LVDT output voltage against core position graph with example and key specs')
s.head('LVDT Output vs Core Position', A2)
s.ln(60, 400, 460, 400, '#1a2b4a', 2); s.ln(260, 400, 260, 110, '#9ca3af', 2, '6 5')
s.pl([(90, 140), (260, 395), (430, 140)], A, 4, False)
s.t(260, 95, 'Output voltage size', 17, GREY, 'bold')
s.t(260, 428, 'Null', 17, A2, 'bold'); s.t(120, 428, 'Towards S2', 17, '#1a2b4a', 'bold'); s.t(400, 428, 'Towards S1', 17, '#1a2b4a', 'bold')
s.t(105, 270, '180°', 17, A2, 'bold'); s.t(105, 292, 'out of', 17, A2); s.t(105, 314, 'phase', 17, A2)
s.t(415, 270, 'in', 17, A2, 'bold'); s.t(415, 292, 'phase', 17, A2)
s.raw(f'<rect x="490" y="70" width="290" height="140" rx="12" fill="{L}" stroke="{A}" stroke-width="2.5"/>')
s.t(510, 100, 'Example', 20, A2, 'bold', 'start')
s.t(510, 132, 'Vs1 = 3 V, Vs2 = 2 V', 18, '#1a2b4a', 'normal', 'start')
s.t(510, 162, 'Vout = 3 V minus 2 V', 18, '#1a2b4a', 'normal', 'start')
s.t(510, 192, 'Vout = 1 V', 18, A2, 'bold', 'start')
s.raw(f'<rect x="490" y="230" width="290" height="190" rx="12" fill="#ffffff" stroke="{A}" stroke-width="2.5"/>')
s.t(510, 260, 'Typical figures', 20, A2, 'bold', 'start')
for j, l in enumerate(['Range 1.25 to 250 mm', 'Excitation 5 to 12 V AC', 'Frequency 50 to 400 Hz', 'Power about 1 W']):
    s.t(510, 292 + j * 32, l, 18, '#1a2b4a', 'normal', 'start')
s.t(400, 480, 'A phase sensitive demodulator gives a DC signal whose sign shows direction', 17, GREY)
fig(slug, 'lvdt-output-voltage-vs-core-position-infographic',
    'LVDT output voltage vs core position graph with null point, phase and worked example',
    'Diagram by Instrumentation Blog plotting LVDT output size against core position, with phase on each side of null, a 3 V minus 2 V example and typical figures.',
    'How Does an LVDT Work?', s.svg())

if __name__ == '__main__': main()
