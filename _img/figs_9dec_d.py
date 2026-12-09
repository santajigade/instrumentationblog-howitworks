import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'
CAP = 'Diagram by Instrumentation Blog '

def dot(s, x, y, c='#1a2b4a', r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke='#1a2b4a', sw=2.5, rx=0, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def circ(s, x, y, r, fill='#ffffff', stroke='#1a2b4a', sw=2.5):
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def poly(s, pts, fill, stroke, sw=2.5):
    s.raw(f'<polygon points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def card(s, x, y, w, h, big, lines, c, fill='#ffffff', bsize=26):
    rect(s, x, y, w, h, fill, c, 2.5, 10)
    s.t(x + w / 2, y + 38, big, bsize, c, 'bold')
    for i, ln in enumerate(lines): s.t(x + w / 2, y + 68 + i * 23, ln, 17, '#1a2b4a')

# ================= 1. Oil in water analyzer =================
slug = 'oil-in-water-analyzer-working'
A, A2, L = '#0369a1', '#0c4a6e', '#e0f2fe'
UV, EM = '#7c3aed', '#16a34a'

s = S(545, 'UV fluorescence oil in water analyzer with UV source, sample flow cell, optical filter, photodiode and 4 to 20 mA output')
s.head('UV Fluorescence Oil in Water Analyzer Diagram', A2)
rect(s, 330, 150, 160, 230, L, A2, 2.5, 8)
s.t(410, 180, 'Flow cell', 17, A2, 'bold')
for (x, y, r) in [(355, 215, 7), (440, 228, 9), (385, 262, 6), (465, 290, 7), (350, 315, 8), (420, 330, 6), (400, 300, 5), (372, 345, 5)]:
    circ(s, x, y, r, '#f59e0b', '#b45309', 1.5)
s.t(410, 370, 'Oil droplets', 17, A2)
s.ar(410, 472, 410, 384, A2, 3)
s.t(425, 465, 'Sample water in', 17, A2, 'normal', 'start')
s.ar(410, 148, 410, 66, A2, 3)
s.t(425, 100, 'To drain', 17, A2, 'normal', 'start')
s.box(30, 215, 200, 90, ['UV source', '200 to 300 nm'], '#f5f3ff', UV)
s.ar(232, 260, 326, 260, UV, 3)
s.t(279, 248, 'UV light', 17, UV, 'bold')
s.ar(494, 260, 582, 260, EM, 3)
s.t(538, 226, 'Emitted', 17, EM, 'bold'); s.t(538, 246, 'light', 17, EM, 'bold')
rect(s, 586, 205, 14, 110, '#bbf7d0', EM, 2)
s.t(593, 340, 'Optical filter', 17, EM)
s.ln(600, 260, 612, 260, EM, 3)
s.box(612, 215, 170, 90, ['Photodiode', 'detector'], L, A2)
s.ar(697, 305, 697, 384, A2, 3)
s.box(600, 388, 190, 100, ['Output to DCS', '4 to 20 mA', 'and alarms'], '#ffffff', A2, size=17)
s.t(130, 345, 'Solids and bubbles', 17, GREY); s.t(130, 368, 'do not fluoresce', 17, GREY)
s.t(400, 525, 'Aromatic hydrocarbons absorb UV and emit light at a longer wavelength', 17, A2, 'bold')
fig(slug, 'oil-in-water-analyzer-uv-fluorescence-diagram',
    'oil in water analyzer diagram with UV source, flow cell, optical filter and photodiode',
    CAP + 'of a UV fluorescence oil in water analyzer: UV light at 200 to 300 nm excites oil in the flow cell and a photodiode measures the emitted light.',
    'How a UV Fluorescence Oil in Water Analyzer Works', s.svg())

s = S(520, 'Six installation steps for an online oil in water analyzer, from sample point selection to hazardous area rating')
s.head('Oil in Water Analyzer Installation Flowchart', A2)
steps = [['Pick the sample point', 'Side of a well mixed line, never top or bottom'],
         ['Keep sample lines short', 'Short smooth tubing so oil does not stick'],
         ['Set flow and pressure', 'At least 1 L/min (5 L/min best), 2 to 100 psi'],
         ['Let the outlet drain freely', 'Gravity drain with no back pressure'],
         ['Provide access', 'Room to open the cell and wipe the optics'],
         ['Check the area rating', 'Zone 1 needs a flameproof or purged design']]
for i, st in enumerate(steps):
    y = 60 + i * 74
    s.box(70, y, 460, 56, st, L if i % 2 == 0 else '#ffffff', A2, size=17)
    num(s, 40, y + 28, i + 1, A)
    if i < 5: s.ar(300, y + 56, 300, y + 72, A2)
s.box(560, 60, 220, 140, ['Why the side?', 'Free oil rises', 'to the top,', 'solids settle', 'to the bottom'], '#fff7ed', '#c2410c', size=17)
s.ln(530, 88, 560, 88, '#c2410c', 2, '5 4')
s.box(560, 300, 220, 130, ['Quick tip', 'Add an isolation', 'valve and a flush', 'water connection'], '#ecfdf5', GREEN, size=17)
s.ln(530, 384, 560, 384, GREEN, 2, '5 4')
fig(slug, 'oil-in-water-analyzer-installation-steps-flowchart',
    'Online oil in water monitor installation steps from sample point to area rating',
    CAP + 'of the six installation steps for an online oil in water monitor, including side sample taps, 1 L/min minimum flow and free draining.',
    'Installing the Analyzer Correctly', s.svg())

s = S(560, 'Oil discharge load formula with a 240 kg per day worked example, a condensate example, a fluorescence reading and discharge limits')
s.head('Oil in Water Discharge Load Formula and Limits', A2)
rect(s, 30, 58, 740, 170, L, A2, 2.5, 10)
s.t(400, 96, 'Oil load (kg per day) = C × Q × 24 ÷ 1000', 22, A2, 'bold')
s.t(400, 128, 'Percent of limit = C ÷ limit × 100', 20, A2, 'bold')
s.t(400, 164, 'C = 25 mg/L, Q = 400 m³/h, limit = 30 mg/L', 17)
s.t(400, 200, 'Load = 25 × 400 × 24 ÷ 1000 = 240 kg per day, 83.3 percent of limit', 17, A, 'bold')
card(s, 30, 248, 360, 150, '2.4 kg per day', ['Condensate return: 2 ppm', 'at 50 m³/h after a tube leak', '2 × 50 × 24 ÷ 1000'], '#c2410c', '#fff7ed')
card(s, 410, 248, 360, 150, '24 ppm', ['UV fluorescence reading', 'k × (F sample minus F blank)', '0.02 × (1450 minus 250)'], UV, '#f5f3ff')
for i, (big, l1, l2) in enumerate([('30 mg/L', 'OSPAR', 'produced water'), ('15 ppm', 'IMO MARPOL', 'bilge discharge'),
                                   ('10 mg/L', 'India inland', 'surface water'), ('5 ppm', 'Canada', 'Great Lakes')]):
    card(s, 30 + i * 190, 418, 170, 122, big, [l1, l2], A2, '#ffffff', 24)
fig(slug, 'oil-in-water-analyzer-discharge-load-infographic',
    'Oil in water discharge load formula with 240 kg per day example and permit limits',
    CAP + 'of the oil discharge load formula, 25 mg/L at 400 m³/h giving 240 kg per day, plus condensate and fluorescence examples and discharge limits.',
    'Oil Discharge Load Formula', s.svg())

# ================= 2. Bulk solids level =================
slug = 'bulk-solids-level-measurement-silo'
A, A2, L = '#c2410c', '#7c2d12', '#fff7ed'
MAT = '#fcd34d'

s = S(580, 'Silo with 80 GHz radar, guided wave radar cable, vibrating rod and rotary paddle switches and load cells under the legs')
s.head('Bulk Solids Level Sensors on a Silo', A2)
poly(s, [(300, 230), (400, 185), (500, 230), (500, 380), (415, 470), (385, 470), (300, 380)], MAT, MAT, 1)
s.pl([(300, 120), (300, 380), (385, 470), (385, 500)], A2, 3, False)
s.pl([(500, 120), (500, 380), (415, 470), (415, 500)], A2, 3, False)
s.ln(300, 120, 500, 120, A2, 3)
rect(s, 380, 82, 40, 38, A, A2, 2, 4)
s.ln(396, 120, 389, 183, A, 2, '5 4'); s.ln(404, 120, 411, 183, A, 2, '5 4')
s.t(40, 95, '80 GHz radar', 17, A2, 'bold', 'start'); s.t(40, 118, 'beam down to 3 degrees', 17, A2, 'normal', 'start')
s.ln(252, 101, 376, 101, GREY, 1.5)
s.t(40, 200, 'Cone at angle of repose', 17, A2, 'bold', 'start')
s.ln(256, 205, 338, 212, GREY, 1.5)
s.ln(440, 120, 440, 360, '#1a2b4a', 2.5); circ(s, 440, 366, 6, '#1a2b4a', '#1a2b4a', 1)
s.t(530, 245, 'Guided wave radar', 17, A2, 'bold', 'start'); s.t(530, 268, 'cable in material', 17, A2, 'normal', 'start')
s.ln(526, 250, 444, 250, GREY, 1.5)
s.ln(470, 120, 470, 70, A2, 3); s.ln(470, 70, 600, 70, A2, 3)
s.t(610, 76, 'Filling inlet', 17, A2, 'normal', 'start')
rect(s, 500, 150, 20, 20, A, A2, 2); s.ln(500, 160, 452, 160, '#1a2b4a', 4)
s.t(530, 155, 'Vibrating rod', 17, A2, 'bold', 'start'); s.t(530, 178, 'high level alarm', 17, A2, 'normal', 'start')
rect(s, 500, 340, 20, 20, A, A2, 2); s.ln(500, 350, 462, 350, '#1a2b4a', 3); s.ln(462, 336, 462, 364, '#1a2b4a', 4)
s.t(530, 345, 'Rotary paddle', 17, A2, 'bold', 'start'); s.t(530, 368, 'low level alarm', 17, A2, 'normal', 'start')
s.ln(305, 380, 305, 505, A2, 4); s.ln(495, 380, 495, 505, A2, 4)
rect(s, 290, 505, 30, 20, A, A2, 2); rect(s, 480, 505, 30, 20, A, A2, 2)
s.t(530, 500, 'Load cells under legs', 17, A2, 'bold', 'start'); s.t(530, 523, 'weigh the true mass', 17, A2, 'normal', 'start')
s.t(400, 522, 'Outlet', 17, A2)
s.t(400, 562, 'Point switches give alarms, radar gives level, load cells give mass', 17, GREY)
fig(slug, 'bulk-solids-level-silo-sensors-diagram',
    'bulk solids level sensors on a silo: 80 GHz radar, guided wave radar, switches, load cells',
    CAP + 'of a silo with 80 GHz radar, a guided wave radar cable, vibrating rod and paddle level switches and load cells under the legs.',
    '6 Practical Sensors for Silos', s.svg())

s = S(560, 'Flowchart converting silo level to volume and mass, with load cells or a weigh feeder when true tonnes are needed')
s.head('Silo Level to Mass Inventory Flowchart', A2)
s.box(210, 58, 380, 66, ['Measure the level', 'height of material from the outlet'], L, A2, size=17)
s.ar(400, 124, 400, 148, A2)
s.box(210, 150, 380, 66, ['Convert height to volume', 'cone plus cylinder silo geometry'], L, A2, size=17)
s.ar(400, 216, 400, 238, A2)
s.box(210, 240, 380, 66, ['Multiply by bulk density', 'mass = volume × bulk density'], L, A2, size=17)
s.ar(400, 306, 400, 328, A2)
s.dia(400, 380, 280, 100, ['True tonnes', 'needed?'], '#fef3c7', A2)
s.ar(540, 380, 598, 380, A2); s.t(568, 370, 'Yes', 17, GREEN, 'bold')
s.box(600, 335, 180, 90, ['Load cells', 'or weigh feeder', 'true mass'], '#ecfdf5', GREEN, size=17)
s.ar(400, 430, 400, 466, A2); s.t(412, 455, 'No', 17, RED, 'bold', 'start')
s.box(190, 468, 420, 66, ['Level based mass', 'an estimate, density varies 10% or more'], '#fee2e2', RED, size=17)
s.box(20, 230, 170, 124, ['Density varies', 'compaction', 'moisture', 'particle size'], '#ffffff', A, size=17)
fig(slug, 'bulk-solids-level-to-mass-flowchart',
    'Silo level to volume and mass flowchart with load cell option for true inventory',
    CAP + 'showing how a bulk solids level reading becomes volume and mass, and when load cells or a weigh feeder are needed for true tonnes.',
    'Why Volume Is Not Mass', s.svg())

s = S(560, 'Silo volume and mass formula worked for a 4 m diameter silo with a 3 m cone, 10 m level and 750 kg per cubic metre bulk density')
s.head('Silo Volume and Mass Formula Worked Example', A2)
poly(s, [(120, 200), (280, 200), (280, 410), (215, 500), (185, 500), (120, 410)], MAT, MAT, 1)
s.pl([(120, 130), (120, 410), (185, 500)], A2, 3, False); s.pl([(280, 130), (280, 410), (215, 500)], A2, 3, False)
s.ln(120, 130, 280, 130, A2, 3)
s.ln(120, 410, 280, 410, A2, 1.5, '5 4')
s.ln(124, 112, 276, 112, A2, 2); s.ar(200, 112, 122, 112, A2, 2); s.ar(200, 112, 278, 112, A2, 2)
s.t(200, 100, 'D = 4 m, R = 2 m', 17, A2, 'bold')
s.ar(95, 350, 95, 202, A2, 2); s.ar(95, 350, 95, 498, A2, 2)
s.t(86, 356, 'L = 10 m', 17, A2, 'bold', 'end')
s.ar(305, 455, 305, 412, A2, 2); s.ar(305, 455, 305, 498, A2, 2)
s.t(315, 461, 'Hc = 3 m', 17, A2, 'bold', 'start')
s.ar(305, 305, 305, 202, A2, 2); s.ar(305, 305, 305, 408, A2, 2)
s.t(315, 311, '7 m', 17, A2, 'bold', 'start')
s.t(200, 530, 'Level 10 m from outlet', 17, A2)
x0 = 400
s.t(x0, 92, 'V cone = π × R² × Hc ÷ 3', 20, A2, 'bold', 'start')
s.t(x0, 122, '= π × 4 × 3 ÷ 3 = 12.57 m³', 18, '#1a2b4a', 'normal', 'start')
s.t(x0, 166, 'V cylinder = π × R² × (L minus Hc)', 20, A2, 'bold', 'start')
s.t(x0, 196, '= π × 4 × 7 = 87.96 m³', 18, '#1a2b4a', 'normal', 'start')
s.t(x0, 240, 'Total V = 100.5 m³', 20, A2, 'bold', 'start')
s.t(x0, 284, 'Mass = V × bulk density', 20, A2, 'bold', 'start')
s.t(x0, 314, '= 100.5 m³ × 750 kg/m³', 18, '#1a2b4a', 'normal', 'start')
rect(s, 390, 340, 380, 110, L, A, 2.5, 10)
s.t(580, 388, '75.4 tonnes', 30, A, 'bold'); s.t(580, 424, 'stored in the silo', 17)
s.t(580, 490, 'Flat surface assumed: a repose cone', 17, GREY); s.t(580, 513, 'adds some error at the top', 17, GREY)
fig(slug, 'bulk-solids-level-silo-volume-mass-infographic',
    'Silo volume and mass formula example: 100.5 m³ of solids at 750 kg/m³ is 75.4 tonnes',
    CAP + 'of the silo cone plus cylinder volume formula for a 4 m silo at 10 m level, giving 100.5 m³ and 75.4 tonnes at 750 kg/m³.',
    'Silo Volume and Mass Formula', s.svg())

# ================= 3. Industrial DMZ =================
slug = 'industrial-dmz-it-ot-level-3-5'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

s = S(600, 'Industrial DMZ at Purdue level 3.5 between the enterprise network and the control network with two firewalls and broker servers')
s.head('Industrial DMZ at Purdue Level 3.5 Diagram', A2)
rect(s, 20, 58, 760, 82, '#eff6ff', '#1d4ed8', 2.5, 8)
s.t(400, 92, 'Enterprise IT network, Purdue levels 4 and 5', 18, '#1d4ed8', 'bold')
s.t(400, 122, 'Office users, ERP, business reports', 17)
s.ar(360, 140, 360, 158, '#1a2b4a')
s.box(260, 160, 200, 48, ['IT side firewall'], '#fee2e2', RED, size=17)
s.ar(360, 208, 360, 228, '#1a2b4a')
rect(s, 20, 230, 680, 172, L, A, 2.5, 8)
s.t(360, 258, 'Industrial DMZ, level 3.5: every session ends here', 18, A2, 'bold')
for i, ln in enumerate([['Replicated', 'historian', 'copy for IT'], ['Jump host', 'with MFA', 'recorded'],
                        ['Patch and', 'AV servers', 'stage updates'], ['File transfer', 'broker', 'scanned, logged']]):
    s.box(30 + i * 168, 280, 155, 108, ln, '#ffffff', A2, size=17)
s.ar(360, 402, 360, 420, '#1a2b4a')
s.box(260, 422, 200, 48, ['OT side firewall'], '#fee2e2', RED, size=17)
s.ar(360, 470, 360, 488, '#1a2b4a')
rect(s, 20, 490, 760, 82, '#ecfdf5', GREEN, 2.5, 8)
s.t(400, 524, 'Control network, Purdue level 3 and below', 18, GREEN, 'bold')
s.t(400, 554, 'DCS, PLCs, process historian, HMIs', 17)
s.ln(745, 145, 745, 485, RED, 3, '8 6')
circ(s, 745, 316, 20, '#ffffff', RED, 3)
s.ln(733, 304, 757, 328, RED, 3); s.ln(757, 304, 733, 328, RED, 3)
s.t(730, 192, 'Direct path blocked', 17, RED, 'bold', 'end')
fig(slug, 'industrial-dmz-purdue-level-3-5-diagram',
    'industrial DMZ diagram at Purdue level 3.5 with IT and OT firewalls and broker servers',
    CAP + 'of an industrial DMZ at Purdue level 3.5, with back to back firewalls, a replicated historian, jump host, patch servers and file broker.',
    'Firewall Designs', s.svg())

s = S(580, 'Industrial DMZ firewall rule decision flowchart: deny by default, no direct IT to OT traffic, terminate in a DMZ broker and log')
s.head('Industrial DMZ Firewall Rule Decision Flowchart', A2)
s.box(250, 56, 300, 50, ['New connection request'], L, A2, size=17)
s.ar(400, 106, 400, 128, A2)
s.dia(400, 182, 320, 104, ['Documented port', 'between named hosts?'], '#fef3c7', A2, 17)
s.ar(560, 182, 598, 182, A2); s.t(578, 172, 'No', 17, RED, 'bold')
s.box(600, 150, 180, 64, ['Deny', 'deny by default'], '#fee2e2', RED, size=17)
s.ar(400, 234, 400, 266, A2); s.t(412, 256, 'Yes', 17, GREEN, 'bold', 'start')
s.dia(400, 320, 320, 104, ['Crosses straight', 'from IT to OT?'], '#fef3c7', A2, 17)
s.ar(560, 320, 598, 320, A2); s.t(578, 310, 'Yes', 17, RED, 'bold')
s.box(600, 288, 180, 64, ['Deny', 'no direct traffic'], '#fee2e2', RED, size=17)
s.ar(400, 372, 400, 400, A2); s.t(412, 392, 'No', 17, GREEN, 'bold', 'start')
s.box(220, 402, 360, 64, ['Terminate in a DMZ broker', 'historian, jump host, file broker'], L, A2, size=17)
s.ar(400, 466, 400, 492, A2)
s.box(220, 494, 360, 64, ['Allow and log', 'send logs to security monitoring'], '#ecfdf5', GREEN, size=17)
s.box(20, 380, 180, 130, ['Vendors', 'MFA on the', 'jump host,', 'time limited', 'sessions'], '#ffffff', A, size=17)
s.ln(200, 434, 220, 434, A, 2, '5 4')
fig(slug, 'industrial-dmz-firewall-rules-flowchart',
    'Industrial DMZ firewall rule flowchart: deny by default and broker every IT to OT session',
    CAP + 'of the industrial DMZ firewall rule logic: undocumented or direct IT to OT flows are denied, and allowed flows end in a broker and are logged.',
    '6 Essential Industrial DMZ Rules', s.svg())

s = S(500, 'Bar chart of 240 direct firewall paths versus 46 brokered paths for 6 OT data sources and 40 IT consumers')
s.head('Industrial DMZ Connection Count: Direct vs Brokered', A2)
s.t(400, 84, 'Direct paths = OT servers × IT consumers', 20, RED, 'bold')
s.t(400, 114, 'Brokered paths = OT servers + IT consumers', 20, A2, 'bold')
s.t(400, 150, 'Example: 6 OT data sources and 40 IT consumers', 17)
s.t(225, 226, 'Direct design', 18, RED, 'bold', 'end')
rect(s, 240, 190, 480, 60, RED, RED, 1, 4)
s.t(480, 227, '6 × 40 = 240 paths', 20, '#ffffff', 'bold')
s.t(225, 316, 'Industrial DMZ', 18, A2, 'bold', 'end')
rect(s, 240, 280, 92, 60, A, A, 1, 4)
s.t(345, 317, '6 + 40 = 46 paths', 20, A2, 'bold', 'start')
card(s, 130, 365, 540, 114, '81 percent fewer paths', ['Fewer firewall rules, simpler audits', 'and a smaller attack surface'], A2, L, 28)
fig(slug, 'industrial-dmz-connection-count-infographic',
    'Industrial DMZ connection count chart: 240 direct paths cut to 46 brokered paths',
    CAP + 'comparing 6 × 40 = 240 direct firewall paths with 6 + 40 = 46 brokered paths through an industrial DMZ, about 81 percent fewer.',
    'Why Brokers Reduce Connections', s.svg())

# ================= 4. Analog signal resolution =================
slug = 'analog-signal-resolution-in-plc'
A, A2, L = '#15803d', '#14532d', '#f0fdf4'

s = S(425, 'Block diagram from a 0 to 10 bar transmitter through the 4 to 20 mA loop, ADC and raw counts to PLC scaling')
s.head('Analog Signal Resolution: Transmitter to PLC', A2)
blocks = [['Transmitter', '0 to 10 bar', '4 to 20 mA out'], ['ADC in AI card', 'n bits gives', '2ⁿ steps'],
          ['Raw counts', '4 mA ≈ 0', '20 mA ≈ 27648', 'or 32767'], ['PLC scaling', 'counts to bar', 'on the HMI']]
for i, b in enumerate(blocks):
    x = 20 + i * 195
    s.box(x, 70, 175, 120, b, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 3: s.ar(x + 175, 130, x + 193, 130, A2)
rect(s, 40, 220, 720, 185, L, A, 2.5, 10)
s.t(400, 262, 'Resolution = Signal span ÷ 2ⁿ', 24, A2, 'bold')
s.t(400, 306, '12 bit: 16 mA ÷ 4096 = 0.0039 mA per count', 18)
s.t(400, 340, '16 bit: 16 mA ÷ 65536 = 0.000244 mA per count', 18)
s.t(400, 382, 'The smallest change in signal the PLC can detect', 17, A, 'bold')
fig(slug, 'analog-signal-resolution-plc-input-diagram',
    'Analog signal resolution diagram from 4 to 20 mA transmitter through ADC to PLC counts',
    CAP + 'of the analog input path from a 0 to 10 bar transmitter through the ADC to raw counts, with the resolution formula for 12 and 16 bit cards.',
    'What Is Analog Signal Resolution in PLC?', s.svg())

s = S(600, 'Five step flowchart to calculate PLC analog resolution for 12 bit and 16 bit cards on a 4 to 20 mA, 0 to 10 bar signal')
s.head('How to Calculate PLC Analog Resolution in 5 Steps', A2)
rows = [(['Signal range', '4 to 20 mA'], ['Span', '20 mA minus 4 mA = 16 mA']),
        (['Bit resolution', 'from the AI card manual'], ['Two common cards', '12 bit and 16 bit']),
        (['Digital counts', '2ⁿ'], ['Counts', '2¹² = 4096, 2¹⁶ = 65536']),
        (['Resolution', 'span ÷ counts'], ['mA per count', '0.0039 mA and 0.000244 mA']),
        (['Engineering units', '0 to 10 bar: 1 mA = 0.625 bar'], ['bar per count', '0.00244 bar and 0.00015 bar'])]
for i, (l, r) in enumerate(rows):
    y = 58 + i * 92
    num(s, 40, y + 35, i + 1, A)
    s.box(70, y, 310, 70, l, L, A2, size=17)
    s.ar(380, y + 35, 418, y + 35, A2)
    s.box(420, y, 360, 70, r, '#ffffff', A, size=17)
    if i < 4: s.ar(225, y + 70, 225, y + 90, A2)
s.t(400, 548, 'Higher bit resolution gives better signal sensitivity', 17, A2, 'bold')
s.t(400, 576, 'Resolution alone does not guarantee accuracy', 17, GREY)
fig(slug, 'analog-signal-resolution-calculation-steps-flowchart',
    'Five step analog signal resolution calculation for 12 bit and 16 bit PLC inputs',
    CAP + 'of the five steps to calculate PLC analog resolution, from a 16 mA span to 0.0039 mA and 0.000244 mA per count and pressure per count.',
    'Step 4: Calculate Analog Resolution (Important Formula)', s.svg())

s = S(540, '12 bit versus 16 bit PLC analog input comparison with counts, mA per count, bar per count and an illustrative step plot')
s.head('12 Bit vs 16 Bit PLC Analog Resolution', A2)
for j, (title, c, vals) in enumerate([('12 bit', '#b45309', ['4096 counts', '0.0039 mA per count', '0.00244 bar per count', 'Basic automation', 'Lower cost']),
                                      ('16 bit', A, ['65536 counts', '0.000244 mA per count', '0.00015 bar per count', 'High accuracy control', 'Higher cost'])]):
    x = 30 + j * 385
    rect(s, x, 58, 355, 270, '#ffffff', c, 2.5, 10)
    rect(s, x, 58, 355, 52, c, c, 1, 10)
    s.t(x + 177, 93, title, 24, '#ffffff', 'bold')
    for k, v in enumerate(vals):
        s.t(x + 177, 146 + k * 38, v, 18, c if k < 3 else '#1a2b4a', 'bold' if k < 3 else 'normal')
    px, py, pw, ph = x + 40, 350, 275, 130
    s.ln(px, py + ph, px + pw, py + ph, GREY, 2); s.ln(px, py, px, py + ph, GREY, 2)
    s.ln(px, py + ph, px + pw, py, '#9ca3af', 1.5, '5 4')
    n = 6 if j == 0 else 20
    pts = []
    for k in range(n):
        xa, xb = px + pw * k / n, px + pw * (k + 1) / n
        yv = py + ph - ph * k / n
        pts += [(round(xa, 1), round(yv, 1)), (round(xb, 1), round(yv, 1))]
    s.pl(pts, c, 3, False)
    s.t(x + 177, 510, 'Coarse steps' if j == 0 else 'Fine steps', 17, c, 'bold')
s.t(400, 534, 'Step plots are illustrative, real steps are far smaller', 17, GREY)
fig(slug, 'analog-signal-resolution-12-bit-vs-16-bit-infographic',
    'Analog signal resolution of 12 bit vs 16 bit PLC cards on 4 to 20 mA',
    CAP + 'comparing 12 bit and 16 bit PLC analog inputs: 4096 versus 65536 counts, 0.0039 versus 0.000244 mA and 0.00244 versus 0.00015 bar per count.',
    'Quick Comparison: 12-Bit vs 16-Bit PLC Resolution', s.svg())

# ================= 5. Active vs passive components =================
slug = 'active-vs-passive-components'
A, A2, L = '#be185d', '#831843', '#fdf2f8'
P, P2, PL = '#0f766e', '#134e4a', '#f0fdfa'

s = S(530, 'Classification tree of active components such as transistors, ICs, op amps, SCRs and batteries and passive components such as resistors, capacitors, inductors and transformers')
s.head('Active vs Passive Components Classification', '#1a2b4a')
s.box(275, 56, 250, 52, ['Electronic components'], '#f3f4f6', '#1a2b4a', size=18)
s.pl([(400, 108), (400, 135), (210, 135), (210, 166)], '#1a2b4a', 2.5)
s.pl([(400, 135), (590, 135), (590, 166)], '#1a2b4a', 2.5)
s.box(60, 168, 300, 110, ['Active components', 'need external power', 'power gain above 1'], L, A, tc=A2, size=18)
s.box(440, 168, 300, 110, ['Passive components', 'no external power', 'power gain 1 or less'], PL, P, tc=P2, size=18)
for k, (a, p) in enumerate(zip(['Transistor (BJT, MOSFET)', 'Integrated circuit', 'Operational amplifier', 'SCR or thyristor', 'Battery or voltage source'],
                               ['Resistor', 'Capacitor', 'Inductor', 'Transformer', 'Rectifier diode (usually)'])):
    y = 296 + k * 44
    s.box(80, y, 260, 36, [a], '#ffffff', A, tc=A2, size=17, r=18)
    s.box(460, y, 260, 36, [p], '#ffffff', P, tc=P2, size=17, r=18)
fig(slug, 'active-vs-passive-components-classification-diagram',
    'active vs passive components classification tree with transistor, IC, resistor and capacitor examples',
    CAP + 'classifying active components such as transistors, ICs, op amps, SCRs and batteries against passive resistors, capacitors, inductors and transformers.',
    'Active vs Passive Components: Core Definitions', s.svg())

s = S(560, 'Flowchart to decide whether a component is active or passive by asking if it adds net energy or lets another signal control its current')
s.head('Active or Passive Component Test Flowchart', '#1a2b4a')
s.box(300, 54, 200, 48, ['Pick a component'], '#f3f4f6', '#1a2b4a', size=17)
s.ar(400, 102, 400, 118, '#1a2b4a')
s.dia(400, 178, 340, 116, ['Can it add net', 'energy to the circuit?'], '#fef3c7', '#1a2b4a', 17)
s.pl([(570, 178), (690, 178), (690, 198)], A, 2.5); s.t(588, 168, 'Yes', 17, A, 'bold', 'start')
s.box(600, 200, 180, 140, ['ACTIVE', 'transistor, IC,', 'op amp, SCR,', 'battery'], L, A, tc=A2, size=17)
s.ar(400, 236, 400, 270, '#1a2b4a'); s.t(412, 260, 'No', 17, P, 'bold', 'start')
s.dia(400, 330, 340, 116, ['Can another signal', 'control its current?'], '#fef3c7', '#1a2b4a', 17)
s.ar(570, 330, 598, 330, A, 2.5); s.t(584, 318, 'Yes', 17, A, 'bold')
s.ar(400, 388, 400, 428, '#1a2b4a'); s.t(412, 416, 'No', 17, P, 'bold', 'start')
s.box(250, 430, 300, 100, ['PASSIVE', 'resistor, capacitor, inductor,', 'transformer'], PL, P, tc=P2, size=17)
s.box(20, 430, 200, 100, ['Diode', 'gray area:', 'most texts', 'say passive'], '#ffffff', GREY, size=17)
s.ln(220, 480, 250, 480, GREY, 2, '5 4')
fig(slug, 'active-vs-passive-components-test-flowchart',
    'Flowchart to tell active from passive components by energy and current control',
    CAP + 'testing a component: if it adds net energy or another signal controls its current it is active, otherwise it is passive, with diodes a gray area.',
    'Try It: Component Classifier Tool', s.svg())

s = S(480, 'Log scale bar chart of power gain: passive parts 1 or less, transistor stage 10 to 1000, op amp open loop 100,000 and up')
s.head('Power Gain: Active vs Passive Components', '#1a2b4a')
ticks = ['1', '10', '100', '1,000', '10,000', '100,000']
for k, tk in enumerate(ticks):
    x = 300 + k * 90
    s.ln(x, 70, x, 360, '#d1d5db', 1.5, '4 4')
    s.t(x, 386, tk, 17, GREY)
s.ln(300, 360, 770, 360, GREY, 2)
s.t(280, 108, 'Resistor, capacitor,', 17, P2, 'bold', 'end'); s.t(280, 131, 'inductor', 17, P2, 'bold', 'end')
rect(s, 288, 95, 12, 44, P, P, 1, 2)
s.t(312, 124, 'Gain 1 or less', 18, P2, 'bold', 'start')
s.t(280, 188, 'Transistor', 17, A2, 'bold', 'end'); s.t(280, 211, 'amplifier stage', 17, A2, 'bold', 'end')
rect(s, 390, 175, 180, 44, A, A, 1, 4)
s.t(480, 204, 'Gain 10 to 1,000', 17, '#ffffff', 'bold')
s.t(280, 284, 'Op amp,', 17, A2, 'bold', 'end'); s.t(280, 307, 'open loop', 17, A2, 'bold', 'end')
rect(s, 300, 272, 450, 44, A2, A2, 1, 4)
s.raw(f'<polygon points="750,264 775,294 750,324" fill="{A2}"/>')
s.t(525, 301, 'Gain 100,000 and up', 18, '#ffffff', 'bold')
s.t(535, 414, 'Power gain, log scale', 17, GREY, 'bold')
s.t(400, 456, 'Chains of passive parts never amplify: output never exceeds input', 17, '#1a2b4a')
fig(slug, 'active-vs-passive-components-power-gain-chart',
    'Power gain chart comparing passive parts, transistor stages and op amps on a log scale',
    CAP + 'of power gain on a log scale: resistors, capacitors and inductors stay at 1 or less, a transistor stage gives 10 to 1,000 and an op amp 100,000 and up.',
    'Power Gain Compared Across Components', s.svg())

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

# ================= 6. Gas chromatograph =================
slug = 'gas-chromatograph-basics-process-analytics'
A, A2, L = '#b45309', '#78350f', '#fffbeb'

s = S(520, 'Process gas chromatograph components: sample handling, carrier gas and injection valve, column in a heated oven, detector and controller')
s.head('Process Gas Chromatograph Components Diagram', A2)
s.ln(20, 90, 220, 90, A2, 5); s.t(120, 78, 'Process line', 17, A2, 'bold')
s.ar(115, 92, 115, 128, A2)
s.box(20, 130, 190, 110, ['Sample handling', 'filter, dry', 'and regulate'], L, A2, size=17)
s.ar(210, 185, 248, 185, A2)
s.box(250, 130, 170, 110, ['Injection valve', 'timed sample', 'slug'], '#ffffff', A2, size=17)
s.box(250, 300, 170, 80, ['Carrier gas', 'He, N2 or H2'], '#ffffff', A, size=17)
s.ar(335, 300, 335, 242, A)
s.ar(420, 185, 468, 185, A2)
rect(s, 470, 110, 150, 150, '#fef3c7', A2, 2.5, 8)
s.t(545, 134, 'Heated oven', 17, A2, 'bold')
for k in range(5): s.raw(f'<ellipse cx="545" cy="{152 + k * 16}" rx="50" ry="8" fill="none" stroke="{A}" stroke-width="2.5"/>')
s.t(545, 248, 'Column', 17, A2)
s.ar(620, 185, 658, 185, A2)
s.box(660, 130, 120, 110, ['Detector', 'TCD or FID'], L, A2, size=17)
s.ar(720, 240, 720, 298, A2)
s.box(600, 300, 180, 90, ['Controller', 'builds the', 'chromatogram'], '#ffffff', A2, size=17)
s.ar(690, 390, 690, 428, A2)
s.box(600, 430, 180, 56, ['Results to DCS'], L, A2, size=17)
for (x, y, n) in [(40, 112, 1), (270, 112, 2), (490, 92, 3), (680, 112, 4), (620, 282, 5)]: num(s, x, y, n, A)
s.t(300, 440, 'Components leave the column', 17, A2)
s.t(300, 463, 'at different retention times', 17, A2)
fig(slug, 'gas-chromatograph-process-gc-components-diagram',
    'gas chromatograph components diagram: sample handling, injection valve, column oven, detector, controller',
    CAP + 'of the five parts of a process gas chromatograph: sample handling, carrier gas and injection valve, column in a heated oven, TCD or FID detector and controller.',
    'The 5 Essential Components of a Process Gas Chromatograph', s.svg())

s = S(560, 'Process gas chromatograph analysis cycle from sample conditioning, injection and separation to detection, peak identification and reporting')
s.head('Process Gas Chromatograph Analysis Cycle', A2)
cyc = [['1 Condition the sample', 'filter, dry and regulate'], ['2 Inject a timed slug', 'carrier gas pushes it on'],
       ['3 Separate in the column', 'by retention time'], ['4 Detect each component', 'TCD or FID signal'],
       ['5 Identify and measure', 'time names it, area sizes it'], ['6 Report to the DCS', 'composition and BTU value']]
pos = [(40, 70), (40, 200), (40, 330), (440, 330), (440, 200), (440, 70)]
for (x, y), c in zip(pos, cyc): s.box(x, y, 320, 90, c, L if x == 40 else '#ffffff', A2, size=17)
s.ar(200, 160, 200, 198, A2); s.ar(200, 290, 200, 328, A2)
s.ar(360, 375, 438, 375, A2)
s.ar(600, 330, 600, 292, A2); s.ar(600, 200, 600, 162, A2)
s.ar(440, 115, 362, 115, A); s.t(400, 104, 'Repeat', 17, A, 'bold')
s.box(100, 452, 600, 76, ['Why fixed cycle timing matters', 'fixed timing identifies peaks, drift can misidentify them'], '#fee2e2', RED, size=17)
fig(slug, 'gas-chromatograph-analysis-cycle-flowchart',
    'Process gas chromatograph analysis cycle flowchart from sample injection to DCS report',
    CAP + 'of the repeating process gas chromatograph cycle: condition, inject, separate by retention time, detect, identify peaks and report composition and BTU to the DCS.',
    'Why Process Analytics Depends on Consistent Cycle Timing', s.svg())

s = S(600, 'Simplified natural gas chromatogram with C1, N2, C2, C3 and C4 plus peaks by retention time, and gross heating values in BTU per scf')
s.head('Natural Gas Chromatogram Peaks by Retention Time', A2)
x0, x1, yb = 80, 760, 360
s.ln(x0, yb, x1, yb, '#1a2b4a', 2.5); s.ln(x0, 70, x0, yb, '#1a2b4a', 2.5)
s.t(90, 70, 'Detector signal', 17, GREY, 'bold', 'start')
s.t(670, 388, 'Retention time', 17, GREY, 'bold')
peaks = [(170, 250, 11, 'C1'), (250, 60, 11, 'N2'), (360, 115, 13, 'C2'), (480, 75, 15, 'C3'), (620, 45, 20, 'C4+')]
pts = []
for k in range(0, 681, 2):
    x = x0 + k
    y = yb - sum(h * math.exp(-((x - c) ** 2) / (2 * sg * sg)) for c, h, sg, _ in peaks)
    pts.append((x, round(y, 1)))
s.pl(pts, A, 3, False)
for c, h, sg, lab in peaks: s.t(c, yb - h - 12, lab, 18, A2, 'bold')
for (xa, xb, l1, l2) in [(130, 290, 'Fast', 'methane, nitrogen'), (320, 520, 'Mid', 'ethane, propane'), (560, 700, 'Slow', 'butanes, heavier')]:
    s.pl([(xa, 400), (xa, 410), (xb, 410), (xb, 400)], A2, 2, False)
    s.t((xa + xb) / 2, 434, l1, 17, A2, 'bold'); s.t((xa + xb) / 2, 457, l2, 17, A2)
s.t(400, 492, 'Gross heating value, BTU per scf, weighted by mole fraction', 17, A2, 'bold')
for i, (v, n) in enumerate([('1010.0', 'Methane C1'), ('1769.6', 'Ethane C2'), ('2516.1', 'Propane C3'), ('3262.3', 'n Butane C4'), ('0.0', 'N2, CO2')]):
    card(s, 30 + i * 150, 505, 140, 82, v, [n], A, L, 22)
fig(slug, 'gas-chromatograph-natural-gas-chromatogram-chart',
    'Natural gas chromatogram with methane, nitrogen, ethane, propane and butane peaks by retention time',
    CAP + 'of a simplified natural gas chromatogram, peaks in order of retention time, with the gross heating value of each component used in the BTU calculation.',
    'Reading a Gas Chromatograph Chromatogram', s.svg())

# ================= 7. How to tune a PID controller =================
slug = 'how-to-tune-a-pid-controller'
A, A2, L = '#1d4ed8', '#1e3a8a', '#eff6ff'

s = S(385, 'PID closed loop block diagram with setpoint, error, PID controller, control valve, process and transmitter feedback')
s.head('PID Control Loop Block Diagram', A2)
s.box(20, 100, 110, 60, ['Setpoint', 'SP'], L, A2, size=17)
s.ar(130, 130, 156, 130, A2)
circ(s, 180, 130, 22, '#ffffff', A2); s.t(180, 137, 'Σ', 20, A2, 'bold')
s.ar(202, 130, 248, 130, A2); s.t(225, 118, 'Error', 17, A, 'bold')
s.box(250, 95, 180, 70, ['PID controller', 'P + I + D'], L, A2, size=17)
s.ar(430, 130, 468, 130, A2)
s.box(470, 95, 140, 70, ['Control', 'valve'], '#ffffff', A2, size=17)
s.ar(610, 130, 648, 130, A2)
s.box(650, 95, 130, 70, ['Process'], L, A2, size=17)
s.ar(715, 165, 715, 198, A2)
s.box(650, 200, 130, 56, ['Transmitter'], '#ffffff', A2, size=17)
s.pl([(650, 228), (180, 228), (180, 154)], A2, 2.5)
s.t(415, 218, 'PV feedback, error = SP minus PV', 17, A2, 'bold')
for i, (big, l1, c) in enumerate([('P: reacts to now', 'sets speed of response', A), ('I: fixes the past', 'removes the offset', GREEN), ('D: predicts', 'reduces overshoot', '#b45309')]):
    card(s, 20 + i * 260, 275, 240, 95, big, [l1], c, '#ffffff', 20)
fig(slug, 'how-to-tune-a-pid-controller-control-loop-diagram',
    'PID control loop block diagram with setpoint, error, controller, valve, process and feedback',
    CAP + 'of a PID closed loop: the controller acts on error equal to SP minus PV and drives the control valve, with P, I and D roles summarised.',
    'What Do P, I and D Actually Do?', s.svg())

s = S(600, 'Manual trial and error PID tuning flowchart: start values, setpoint step, raise Kp, back off, add integral, add derivative if needed, test a disturbance')
s.head('Manual PID Tuning Flowchart, Trial and Error', A2)
mt = [['Set safe start values', 'I at minimum, D = 0, Kp = 0.5'], ['Switch to auto, step the SP', '5 to 10% of span, e.g. 50% to 55%'],
      ['Raise Kp step by step', 'until the PV just oscillates steadily'], ['Back off Kp by 30 to 50%', 'a small offset remains'],
      ['Add integral slowly', 'until the offset disappears']]
for i, m in enumerate(mt):
    y = 56 + i * 74
    s.box(60, y, 380, 56, m, L if i % 2 == 0 else '#ffffff', A2, size=17)
    num(s, 34, y + 28, i + 1, A)
    s.ar(250, y + 56, 250, y + 72 if i < 4 else y + 70, A2)
s.dia(250, 466, 260, 90, ['Still', 'overshooting?'], '#fef3c7', A2, 17)
s.ar(380, 466, 518, 466, A2); s.t(450, 456, 'Yes', 17, GREEN, 'bold')
s.box(520, 421, 250, 90, ['Add a little D', 'if output gets noisy,', 'set D back to 0'], '#fff7ed', '#c2410c', size=17)
s.pl([(645, 511), (645, 558), (442, 558)], A2, 2.5)
s.ar(250, 511, 250, 528, A2); s.t(262, 526, 'No', 17, RED, 'bold', 'start')
s.box(60, 530, 380, 56, ['Test a real load disturbance', 'loop settles without oscillation'], '#ecfdf5', GREEN, size=17)
num(s, 34, 558, 6, A)
s.box(500, 60, 270, 150, ['Gain or PB?', 'Kp = 100 ÷ PB', 'PB 50% = gain 2', 'higher Kp = lower PB'], '#ffffff', A, size=17)
fig(slug, 'how-to-tune-a-pid-controller-manual-tuning-flowchart',
    'how to tune a PID controller manually: trial and error flowchart for Kp, I and D',
    CAP + 'of manual PID tuning: start at Kp 0.5 with no I or D, raise Kp to steady oscillation, back off, add integral, then derivative only if needed.',
    'Method 1: How to Tune a PID Controller Manually (Trial and Error)', s.svg())

s = S(520, 'Ziegler Nichols closed loop tuning formulas for P, PI and PID with a worked PI example for Ku 4.0 and Pu 2.4 minutes')
s.head('Ziegler Nichols PID Tuning Formulas and Example', A2)
table(s, 40, 58, [(200, 'Controller'), (180, 'Kp'), (180, 'Ti'), (160, 'Td')],
      [['P only', '0.5 × Ku', 'none', 'none'], ['PI', '0.45 × Ku', 'Pu ÷ 1.2', 'none'], ['PID', '0.6 × Ku', 'Pu ÷ 2', 'Pu ÷ 8']], A, A2, L, rh=50, size=18)
s.t(400, 290, 'Ku = ultimate gain, Pu = ultimate period in minutes', 17, GREY)
rect(s, 40, 312, 720, 190, L, A, 2.5, 10)
s.t(400, 348, 'Worked example: Ku = 4.0, Pu = 2.4 minutes', 20, A2, 'bold')
s.t(400, 388, 'PI: Kp = 0.45 × 4.0 = 1.8', 20, A, 'bold')
s.t(400, 424, 'PI: Ti = 2.4 ÷ 1.2 = 2.0 minutes', 20, A, 'bold')
s.t(400, 466, 'Starting point only: reduce by 20 to 30% for most real loops', 17, '#c2410c', 'bold')
fig(slug, 'how-to-tune-a-pid-controller-ziegler-nichols-infographic',
    'Ziegler Nichols PID tuning table with worked PI example, Ku 4.0 and Pu 2.4 minutes',
    CAP + 'of the Ziegler Nichols tuning formulas for P, PI and PID, worked for Ku 4.0 and Pu 2.4 minutes to give Kp 1.8 and Ti 2.0 minutes.',
    'Method 2: Ziegler-Nichols Method to Tune a PID Controller', s.svg())

# ================= 8. Control system philosophy =================
slug = 'control-system-philosophy-30-key-concerns'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'

s = S(560, 'Control system architecture with separate DCS and SIS, independent control and safety instruments, hardwired console, package UCP and hardwired trips')
s.head('Control System Philosophy: DCS and SIS Split', A2)
s.box(60, 58, 260, 70, ['Operator HMI', 'alarms, first in record'], L, A2, size=17)
s.box(480, 58, 260, 70, ['Hardwired console', 'ESD buttons, standby start'], '#fee2e2', RED, size=17)
s.ar(190, 128, 190, 188, A2)
s.ar(610, 128, 610, 188, RED); s.t(620, 164, 'hardwired', 17, RED, 'normal', 'start')
s.box(60, 190, 260, 90, ['DCS (BPCS)', 'redundant CPU, IO,', 'power, network'], L, A2, size=17)
s.box(480, 190, 260, 90, ['SIS', 'target SIL 3,', 'fast scan time'], '#fee2e2', RED, size=17)
s.ln(320, 250, 480, 250, GREY, 2.5, '6 5')
s.t(400, 222, 'Data link,', 17, GREY, 'bold'); s.t(400, 242, 'reset only', 17, GREY, 'bold')
s.box(335, 350, 130, 70, ['Package', 'UCP or PLC'], '#ffffff', A, size=17)
s.pl([(400, 350), (400, 270), (322, 270)], A, 2.5)
s.box(60, 350, 260, 70, ['Control instruments', 'wired to DCS only'], L, A2, size=17)
s.box(480, 350, 260, 70, ['Safety instruments', 'wired to SIS only'], '#fee2e2', RED, size=17)
s.ar(190, 350, 190, 282, A2); s.ar(610, 350, 610, 282, RED)
s.box(60, 470, 260, 64, ['Control valves, VFDs'], L, A2, size=17)
s.box(480, 470, 260, 64, ['Shutdown valves, MCC trips'], '#fee2e2', RED, size=17)
s.pl([(60, 235), (35, 235), (35, 502), (58, 502)], A2, 2.5)
s.pl([(740, 235), (765, 235), (765, 502), (742, 502)], RED, 2.5)
s.t(610, 452, 'Hardwired trip outputs', 17, RED, 'bold')
fig(slug, 'control-system-philosophy-dcs-sis-split-diagram',
    'control system philosophy diagram with separate DCS and SIS instruments and hardwired trips',
    CAP + 'of the DCS and SIS split in a control system philosophy: each instrument feeds one system, trips are hardwired and a data link carries resets only.',
    'Choosing the Right Control System Architecture (Points 1 to 4)', s.svg())

s = S(600, 'Six stage flowchart grouping the 30 control system philosophy concerns from architecture to MCC interfacing')
s.head('Control System Philosophy: 30 Concerns in 6 Stages', A2)
stg = [['Points 1 to 4: Architecture', 'technology, packages, DCS or SIS split, hardwired trips'],
       ['Points 5 to 7: Safety system', 'SIL verification, redundancy, scan time'],
       ['Points 8 to 13: Operator and alarms', 'hardwired console, local panels, standby, fail safe'],
       ['Points 14 to 21: Field wiring', 'SPDT contacts, 24 VDC, earthing, shields, cables'],
       ['Points 22 to 25: Areas and rooms', 'hazardous area, IP rating, control room, HVAC'],
       ['Points 26 to 30: Interfaces', 'overrides, fieldbus, cable entries, position, MCC']]
for i, st in enumerate(stg):
    y = 56 + i * 86
    s.box(110, y, 580, 64, st, L if i % 2 == 0 else '#ffffff', A2, size=17)
    num(s, 76, y + 32, i + 1, A)
    if i < 5: s.ar(400, y + 64, 400, y + 84, A2)
s.t(400, 586, 'Settle all 30 before detailed design starts', 17, A, 'bold')
fig(slug, 'control-system-philosophy-30-concerns-flowchart',
    'Flowchart of the 30 control system philosophy concerns grouped into six design stages',
    CAP + 'grouping the 30 control system philosophy concerns into six stages: architecture, safety system, operator and alarms, field wiring, areas and interfaces.',
    'What Is Control System Philosophy in Process Automation?', s.svg())

s = S(470, 'Key control system philosophy wiring numbers: 24 VDC supply, 1 ohm instrument earth, 10 ohm electrical earth, single end shield grounding and standard cable sizes')
s.head('Control System Wiring and Earthing Rules', A2)
cards = [('24 VDC', ['standard field', 'instrument supply'], A), ('1 ohm', ['instrument earth', 'clean reference'], GREEN),
         ('10 ohms', ['electrical earth', 'fault and lightning'], '#c2410c'), ('One end', ['shield grounded at', 'system end only'], A),
         ('90 degrees', ['cross power cables', 'at a right angle'], '#7c3aed'), ('5 sizes', ['1, 3, 5, 10 and 20', 'pair cable list'], A2)]
for i, (big, ln, c) in enumerate(cards):
    card(s, 30 + (i % 3) * 252, 60 + (i // 3) * 140, 235, 122, big, ln, c, '#ffffff', 28)
rect(s, 30, 350, 740, 100, L, A, 2.5, 10)
s.t(400, 390, 'Analog and digital signals in separate cables and junction boxes', 17, A2, 'bold')
s.t(400, 426, 'Cable armor is tied to electrical protection earth', 17, A2, 'bold')
fig(slug, 'control-system-philosophy-wiring-earthing-infographic',
    'Control system philosophy wiring rules: 24 VDC, 1 ohm instrument earth, 10 ohm electrical earth',
    CAP + 'of control system philosophy wiring rules: 24 VDC supply, 1 ohm instrument earth, 10 ohm electrical earth, shields grounded at one end and standard cable sizes.',
    'Field Wiring, Earthing and Signal Separation Rules (Points 14 to 21)', s.svg())

# ================= 9. Serial communication =================
slug = 'what-is-serial-communication'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'

s = S(470, 'Asynchronous serial frame 8N1 waveform with idle line, start bit, eight data bits sent LSB first and a stop bit')
s.head('Asynchronous Serial Frame: 8N1 Example', A2)
s.t(400, 78, 'Example byte 01000001, LSB first: 10 bits on the wire for 8 data bits', 17, GREY)
hi, lo, bw, xs = 150, 230, 58, 110
bits = [('Start', 0)] + [(f'D{k}', v) for k, v in enumerate([1, 0, 0, 0, 0, 0, 1, 0])] + [('Stop', 1)]
for k in range(len(bits) + 1): s.ln(xs + k * bw, 140, xs + k * bw, 245, '#d1d5db', 1.5, '4 4')
pts = [(50, hi)]
x = xs
for lab, v in bits:
    y = hi if v else lo
    pts += [(x, pts[-1][1]), (x, y)]
    x += bw
pts += [(x, pts[-1][1]), (x, hi), (750, hi)]
s.pl(pts, A, 3, False)
s.t(80, 140, 'Idle', 17, GREY, 'bold'); s.t(720, 140, 'Idle', 17, GREY, 'bold')
for k, (lab, v) in enumerate(bits):
    cx = xs + k * bw + bw / 2
    s.t(cx, 200, str(v), 18, A2 if 0 < k < 9 else RED, 'bold')
    s.t(cx, 266, lab, 17, A2 if 0 < k < 9 else RED, 'bold')
s.pl([(170, 282), (170, 292), (630, 292), (630, 282)], A2, 2, False)
s.t(400, 316, 'Data bits: 8, least significant bit first', 17, A2, 'bold')
for i, (big, ln) in enumerate([('8', ['data bits']), ('N', ['no parity']), ('1', ['stop bit']), ('9600', ['bps, must match'])]):
    card(s, 30 + i * 190, 340, 170, 110, big, ln, A if i < 3 else RED, L, 28)
fig(slug, 'serial-communication-8n1-frame-diagram',
    'serial communication 8N1 frame diagram with start bit, 8 data bits and stop bit',
    CAP + 'of an asynchronous 8N1 serial frame: the idle line drops for a start bit, 8 data bits follow LSB first, then one stop bit returns it high.',
    'Synchronous vs Asynchronous Transmission', s.svg())

s = S(560, 'Serial port setup flowchart: set baud rate, data bits, parity and stop bits, then check that both devices match')
s.head('Serial Port Setup Flowchart', A2)
ps = [['Set the baud rate', '9600 or 19200 bps for Modbus RTU'], ['Set the data bits', 'almost always 8'],
      ['Set the parity', 'usually None'], ['Set the stop bits', 'usually 1, giving 8N1']]
for i, p in enumerate(ps):
    y = 56 + i * 74
    s.box(150, y, 380, 56, p, L if i % 2 == 0 else '#ffffff', A2, size=17)
    num(s, 120, y + 28, i + 1, A)
    s.ar(340, y + 56, 340, y + 72 if i < 3 else y + 76, A2)
s.dia(340, 400, 300, 100, ['Same on both', 'devices?'], '#fef3c7', A2, 17)
s.ar(490, 400, 578, 400, RED); s.t(534, 390, 'No', 17, RED, 'bold')
s.box(580, 360, 200, 80, ['Bytes garbled', 'fix the settings'], '#fee2e2', RED, size=17)
s.pl([(680, 360), (680, 84), (532, 84)], RED, 2.5)
s.ar(340, 450, 340, 474, A2); s.t(352, 468, 'Yes', 17, GREEN, 'bold', 'start')
s.box(150, 476, 380, 64, ['Communication works', 'half duplex: master asks, slave replies'], '#ecfdf5', GREEN, size=17)
fig(slug, 'serial-communication-port-setup-flowchart',
    'Serial port setup flowchart for baud rate, data bits, parity and stop bits',
    CAP + 'of serial port setup: baud rate, data bits, parity and stop bits must match on both devices, otherwise every received byte is garbled.',
    'Key Parameters You Configure for Serial Communication', s.svg())

s = S(480, 'Comparison of RS232, RS485, HART and Modbus RTU serial standards by duplex mode, maximum distance and number of devices')
s.head('Serial Communication Standards Compared', A2)
table(s, 30, 58, [(170, 'Standard'), (190, 'Duplex'), (200, 'Max distance'), (180, 'Max devices')],
      [['RS232', 'Full', '15 m', '2 only'], ['RS485', 'Half (2 wire)', '1200 m', '32 standard'],
       ['HART', 'Half, FSK', 'loop resistance', '15 multidrop'], ['Modbus RTU', 'Half, on RS485', '1200 m', '247 addresses']], A, A2, L, rh=50)
for i, (big, ln, c) in enumerate([('1200 m', ['RS485 reach,', 'differential A minus B'], A), ('15 m', ['RS232 reach,', 'single ended'], RED),
                                  ('1200 bps', ['HART FSK at', '1200 and 2200 Hz'], GREEN)]):
    card(s, 30 + i * 255, 336, 230, 120, big, ln, c, '#ffffff', 28)
fig(slug, 'serial-communication-standards-comparison-infographic',
    'Serial communication standards compared: RS232, RS485, HART and Modbus RTU distance and devices',
    CAP + 'comparing serial standards: RS232 full duplex to 15 m, RS485 and Modbus RTU half duplex to 1200 m, and HART FSK at 1200 bps.',
    'Serial Communication Standards Used in Process Plants', s.svg())

# ================= 10. SCADA architecture =================
slug = '4-generations-of-scada-architecture'
A, A2, L = '#0891b2', '#155e75', '#ecfeff'

s = S(600, 'Four SCADA architecture generations: monolithic master and RTUs, distributed servers on a LAN, networked sites over a WAN and cloud based with a gateway')
s.head('SCADA Architecture: 4 Generations Diagram', A2)
def panel(x, y, title):
    rect(s, x, y, 370, 255, '#ffffff', A, 2.5, 10); s.t(x + 185, y + 28, title, 18, A2, 'bold')
def bus(x, y, xs_, ytop, ybot):
    s.ln(min(xs_), y, max(xs_), y, A2, 2.5)
    for xx in xs_: s.ln(xx, ytop, xx, ybot, A2, 2.5)
x, y = 20, 55
panel(x, y, 'Gen 1: Monolithic')
s.box(x + 105, y + 48, 160, 50, ['SCADA master'], L, A2, size=17)
s.ln(x + 185, y + 98, x + 185, y + 140, A2, 2.5)
bus(x, y + 140, [x + 65, x + 185, x + 305], y + 140, y + 180)
for k in range(3): s.box(x + 20 + k * 120, y + 180, 90, 44, ['RTU'], '#ffffff', A2, size=17)
x, y = 410, 55
panel(x, y, 'Gen 2: Distributed')
for k, b in enumerate([['Operator', 'station'], ['Process', 'server'], ['Historian']]):
    s.box(x + 15 + k * 117, y + 45, 105, 56, b, L, A2, size=17)
bus(x, y + 125, [x + 67, x + 184, x + 301], y + 101, y + 125)
s.ln(x + 20, y + 125, x + 350, y + 125, A2, 2.5)
s.t(x + 350, y + 117, 'LAN', 17, A, 'bold', 'end')
for k in range(3):
    s.ln(x + 67 + k * 117, y + 125, x + 67 + k * 117, y + 180, A2, 2.5)
    s.box(x + 22 + k * 117, y + 180, 90, 44, ['RTU'], '#ffffff', A2, size=17)
x, y = 20, 325
panel(x, y, 'Gen 3: Networked')
s.box(x + 110, y + 45, 150, 50, ['Control center'], L, A2, size=17)
s.ln(x + 185, y + 95, x + 185, y + 140, A2, 2.5)
bus(x, y + 140, [x + 65, x + 185, x + 305], y + 140, y + 175)
s.t(x + 355, y + 132, 'WAN or Ethernet', 17, A, 'bold', 'end')
for k, n in enumerate(['A', 'B', 'C']): s.box(x + 20 + k * 120, y + 175, 90, 56, [f'Site {n}', 'RTUs'], '#ffffff', A2, size=17)
x, y = 410, 325
panel(x, y, 'Gen 4: Cloud based')
s.box(x + 15, y + 165, 150, 56, ['Field', 'devices'], '#ffffff', A2, size=17)
s.box(x + 205, y + 165, 150, 56, ['Edge', 'gateway'], L, A2, size=17)
s.box(x + 205, y + 50, 150, 56, ['Cloud', 'server'], L, A2, size=17, r=28)
s.box(x + 15, y + 50, 150, 56, ['Phone or', 'web browser'], '#ffffff', A2, size=17)
s.ar(x + 165, y + 193, x + 203, y + 193, A2); s.ar(x + 280, y + 165, x + 280, y + 108, A2); s.ar(x + 205, y + 78, x + 167, y + 78, A2)
fig(slug, 'scada-architecture-4-generations-diagram',
    'SCADA architecture diagram of the four generations: monolithic, distributed, networked and cloud based',
    CAP + 'of the four SCADA architecture generations: one master with RTUs, servers on a LAN, sites linked over a WAN and field devices reaching the cloud through a gateway.',
    'Generation 1: Monolithic SCADA Architecture', s.svg())

s = S(540, 'SCADA data flow from field sensors through RTUs and PLCs, the communication network and servers to HMIs and the historian, with operator commands returning')
s.head('SCADA Data Flow Through Common Components', A2)
fl = [['Field sensors and actuators', 'process values and equipment'], ['RTUs and PLCs', 'collect field data'],
      ['Communication network', 'Modbus, DNP3, IEC 61850, OPC UA'], ['SCADA servers', 'process incoming data']]
for i, f in enumerate(fl):
    y = 56 + i * 80
    s.box(190, y, 420, 56, f, L if i % 2 == 0 else '#ffffff', A2, size=17)
    if i < 3: s.ar(400, y + 56, 400, y + 78, A2)
s.ln(400, 352, 400, 376, A2, 2.5); s.ln(240, 376, 560, 376, A2, 2.5)
s.ar(240, 376, 240, 398, A2); s.ar(560, 376, 560, 398, A2)
s.box(110, 400, 260, 60, ['HMIs', 'operator interaction'], '#ffffff', A2, size=17)
s.box(430, 400, 260, 60, ['Historian', 'long term data analysis'], '#ffffff', A2, size=17)
s.pl([(110, 430), (60, 430), (60, 164), (188, 164)], A, 2.5, True, '6 4')
s.t(70, 290, 'Operator', 17, A, 'bold', 'start'); s.t(70, 313, 'commands', 17, A, 'bold', 'start')
s.t(400, 510, 'The same building blocks run in every SCADA generation', 17, A2, 'bold')
fig(slug, 'scada-architecture-data-flow-flowchart',
    'SCADA data flow flowchart from field devices and RTUs through servers to HMI and historian',
    CAP + 'of SCADA data flow common to every generation: field devices, RTUs and PLCs, the communication network, SCADA servers, HMIs and the historian.',
    'Components Common to Every SCADA Generation', s.svg())

s = S(580, 'Comparison of the four SCADA architecture generations by core design, key strength, key limitation and typical use')
s.head('SCADA Architecture Generations Compared', A2)
cols = [('Monolithic', ['One central', 'computer'], ['Simple to', 'operate'], ['Single point', 'of failure'], ['Early plants,', '1970s and 1980s']),
        ('Distributed', ['Multiple servers', 'over a LAN'], ['More reliable,', 'redundant'], ['Still limited', 'to one site'], ['Manufacturing', 'plants']),
        ('Networked', ['Many sites', 'over a WAN'], ['Enterprise wide', 'integration'], ['New cyber', 'security exposure'], ['Utilities and', 'regional centers']),
        ('Cloud based', ['Field devices,', 'gateway, cloud'], ['Access from', 'anywhere, scales'], ['Internet and', 'cloud security'], ['Smart grids,', 'renewable plants'])]
for i, (t, core, st, lim, use) in enumerate(cols):
    x = 20 + i * 192
    rect(s, x, 58, 176, 400, '#ffffff', A, 2.5, 10)
    rect(s, x, 58, 176, 50, A2, A2, 1, 10)
    s.t(x + 88, 91, t, 19, '#ffffff', 'bold')
    for j, (lab, lines, c) in enumerate([('Core design', core, GREY), ('Strength', st, GREEN), ('Limitation', lim, RED), ('Used in', use, A2)]):
        yy = 138 + j * 82
        s.t(x + 88, yy, lab, 17, c, 'bold')
        for k, ln in enumerate(lines): s.t(x + 88, yy + 25 + k * 23, ln, 17)
s.ar(20, 490, 776, 490, A2, 3)
for i in range(4):
    cx = 20 + i * 192 + 88
    circ(s, cx, 490, 9, A, A2, 2); s.t(cx, 520, f'Gen {i + 1}', 17, A2, 'bold')
s.t(400, 560, 'Every generation still uses RTUs, PLCs, servers, HMIs and historians', 17, GREY)
fig(slug, 'scada-architecture-generations-comparison-infographic',
    'SCADA architecture generations compared by core design, strength, limitation and typical use',
    CAP + 'comparing monolithic, distributed, networked and cloud based SCADA architecture by core design, key strength, key limitation and where each generation is used.',
    'All Four SCADA Generations Compared', s.svg())


main()
