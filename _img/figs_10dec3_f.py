import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'
BLUE = '#2563eb'
INK = '#1a2b4a'

def dot(s, x, y, c=INK, r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke=INK, sw=2.5, rx=0, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def circ(s, x, y, r, fill='#ffffff', stroke=INK, sw=2.5, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def poly(s, pts, fill, stroke, sw=2.5):
    s.raw(f'<polygon points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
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
            if len(v) * 0.55 * size > w - 8: WARN.append(f'cell overflow {v!r}')
            s.t(x + w / 2, y + rh / 2 + 6, v, size, A2, 'bold' if j == 0 else 'normal'); x += w
    x = x0
    for w, _ in cols[:-1]:
        x += w; s.ln(x, y0, x, y0 + rh * (len(rows) + 1), A2, 1.5)
def lab(s, x, y, t, c=INK, anchor='middle', size=17, w='normal'): s.t(x, y, t, size, c, w, anchor)
def card(s, x, y, w, lines, A2, L, size=18, lh=32, title=None):
    h = lh * len(lines) + (44 if title else 20)
    rect(s, x, y, w, h, L, A2, 2.5, 12)
    yy = y + 30
    if title:
        lab(s, x + w / 2, yy, title, A2, 'middle', 19, 'bold'); yy += 38
    for ln in lines:
        bold = ln.startswith('*'); ln = ln.lstrip('*')
        if len(ln) * 0.55 * size > w - 16: WARN.append(f'card overflow {ln!r}')
        lab(s, x + w / 2, yy, ln, A2 if bold else INK, 'middle', size, 'bold' if bold else 'normal'); yy += lh
    return y + h

def arc(s, d, c=INK, w=2): s.raw(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}"/>')

ORANGE = '#c2410c'

def hvalve(s, x, y, c=INK, fill='#ffffff'):
    poly(s, [(x - 14, y - 10), (x - 14, y + 10), (x, y)], fill, c, 2)
    poly(s, [(x + 14, y - 10), (x + 14, y + 10), (x, y)], fill, c, 2)

def zig(s, x1, x2, y, c=INK):
    n = 8; dx = (x2 - x1) / n; pts = [(x1, y)]
    for i in range(1, n):
        pts.append((x1 + i * dx, y + (-10 if i % 2 else 10)))
    pts.append((x2, y)); s.pl(pts, c, 2.5, False)

# ================= 1. ORIFICE PLATE BIDIRECTIONAL =================
slug = 'orifice-plate-bidirectional-flow'
A, A2, L = '#0e7490', '#164e63', '#ecfeff'

s = S(470, 'Beveled standard orifice plate versus symmetrical square edged orifice plate cross section with flow directions')
s.head('Beveled vs Symmetrical Orifice Plate Cross Section', A2)
for x0, ttl in ((30, 'Standard beveled plate'), (420, 'Symmetrical square edged plate')):
    lab(s, x0 + 175, 80, ttl, A2, 'middle', 19, 'bold')
    rect(s, x0, 110, 350, 230, '#f8fafc', '#f8fafc', 0)
    s.ln(x0, 110, x0 + 350, 110, INK, 4); s.ln(x0, 340, x0 + 350, 340, INK, 4)
# beveled plate
poly(s, [(200, 110), (216, 110), (216, 190), (206, 210), (200, 210)], '#94a3b8', INK, 2)
poly(s, [(200, 340), (216, 340), (216, 260), (206, 240), (200, 240)], '#94a3b8', INK, 2)
s.ar(60, 225, 360, 225, GREEN, 3)
lab(s, 110, 170, 'Flow', GREEN, 'middle', 17, 'bold')
lab(s, 226, 170, 'Bevel', A2, 'start', 17, 'bold')
lab(s, 205, 375, 'Square edge upstream,', INK); lab(s, 205, 399, 'bevel on downstream face', INK)
lab(s, 205, 430, 'C valid one way only', RED, 'middle', 17, 'bold')
# symmetrical plate
rect(s, 587, 110, 16, 100, '#94a3b8', INK, 2); rect(s, 587, 240, 16, 100, '#94a3b8', INK, 2)
s.ar(450, 218, 740, 218, GREEN, 3); s.ar(740, 232, 450, 232, ORANGE, 3)
lab(s, 500, 170, 'Forward', GREEN, 'middle', 17, 'bold')
lab(s, 690, 300, 'Reverse', ORANGE, 'middle', 17, 'bold')
lab(s, 595, 375, 'Square edge on both faces,', INK); lab(s, 595, 399, 'same shape from either side', INK)
lab(s, 595, 430, 'C set by calibration', A2, 'middle', 17, 'bold')
fig(slug, 'orifice-plate-bidirectional-flow-beveled-vs-symmetrical-diagram',
    'Orifice plate bidirectional flow cross section comparing beveled and symmetrical square edged plates',
    'Diagram by Instrumentation Blog of a standard beveled orifice plate valid in one direction next to a symmetrical square edged plate that handles forward and reverse flow.',
    'Beveled vs Symmetrical Plate: Cross-Section Comparison', s.svg())

s = S(600, 'Bidirectional orifice installation steps from symmetrical plate to sign of differential pressure giving flow direction')
s.head('Bidirectional Orifice Flow Measurement in 4 Steps', A2)
steps = [['1  Symmetrical plate installed', 'Square edges, no bevel on either face'],
         ['2  Flow passes either direction', 'Same restriction creates a ΔP'],
         ['3  DP transmitter reads the ΔP', 'Rated for positive or negative ΔP'],
         ['4  Control system checks the sign', 'Flow size Q is found from |ΔP|']]
for i, st in enumerate(steps):
    y = 56 + i * 82
    s.box(150, y, 500, 62, st, L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.ar(400, y + 62, 400, y + 80)
s.dia(400, 430, 300, 100, ['Sign of ΔP?'], '#fff7e6', A2, 18)
s.pl([(250, 430), (230, 430), (230, 500)], GREEN)
s.pl([(550, 430), (570, 430), (570, 500)], ORANGE)
s.box(120, 502, 220, 64, ['ΔP positive', 'Forward flow'], '#ecfdf5', GREEN, size=17)
s.box(460, 502, 220, 64, ['ΔP negative', 'Reverse flow'], '#fff7ed', ORANGE, size=17)
fig(slug, 'orifice-plate-bidirectional-flow-working-steps-flowchart',
    'Flowchart of a bidirectional orifice installation where the sign of differential pressure shows flow direction',
    'Diagram by Instrumentation Blog of the four steps of a bidirectional orifice installation, ending with the sign of the differential pressure deciding forward or reverse flow.',
    'How a Bidirectional Orifice Installation Works: 4 Steps', s.svg())

s = S(570, 'Orifice flow rate formula Q equals C times A times root of 2 delta P over density with worked example 3.4 litres per second')
s.head('Orifice Plate Flow Rate Formula With Example', A2)
s.box(80, 56, 640, 60, ['Q = C × A × √(2 × |ΔP| ÷ ρ)'], L, A2, size=24)
table(s, 80, 136, [(120, 'Term'), (300, 'Meaning'), (220, 'Example')],
      [('C', 'Discharge coefficient', '0.60'), ('A', 'Orifice bore area', '0.002 m²'),
       ('ΔP', 'Differential pressure', '4,000 Pa'), ('ρ', 'Fluid density', '1,000 kg/m³')], A, A2, L, 44, 17)
s.box(80, 376, 640, 50, ['Step 1: √(2 × 4,000 ÷ 1,000) = √8 = 2.83'], '#ffffff', A2, size=18, bold_first=False)
s.box(80, 436, 640, 50, ['Step 2: Q = 0.60 × 0.002 × 2.83 = 0.0034 m³/s'], '#ffffff', A2, size=18, bold_first=False)
s.box(80, 496, 640, 52, ['Q = 3.4 L/s, the sign of ΔP gives the direction'], A, A2, '#ffffff', 18)
fig(slug, 'orifice-plate-bidirectional-flow-rate-formula-infographic',
    'Orifice flow rate formula with worked example giving 3.4 litres per second from 4000 Pa',
    'Diagram by Instrumentation Blog of the orifice flow equation using C 0.60, bore area 0.002 square metres, 4,000 Pa and water density to get 3.4 litres per second.',
    'Orifice Flow Rate Formula', s.svg())

# ================= 2. MEMBRANE LEVEL SWITCH =================
slug = 'working-principle-membrane-level-switch'
A, A2, L = '#a16207', '#713f12', '#fefce8'

s = S(570, 'Membrane level switch mounted on a silo wall with membrane, pressure plate, linkage, microswitch, housing and cable gland')
s.head('Membrane Level Switch Parts on a Silo Wall', A2)
lab(s, 170, 80, 'Inside silo', GREY, 'middle', 17, 'bold')
poly(s, [(40, 520), (40, 330), (320, 225), (320, 520)], '#e7d3a8', '#b08d4a', 2)
rect(s, 320, 60, 20, 200, '#9ca3af', INK, 2); rect(s, 320, 320, 20, 200, '#9ca3af', INK, 2)
arc(s, 'M 324 260 Q 312 290 324 320', A, 6)
for y in (272, 290, 308): s.ar(230, y, 306, y, ORANGE, 2.5)
lab(s, 150, 370, 'Material', ORANGE, 'middle', 17, 'bold'); lab(s, 150, 394, 'pressure', ORANGE, 'middle', 17, 'bold')
lab(s, 170, 470, 'Bulk solids', INK, 'middle', 17, 'bold')
rect(s, 340, 230, 180, 120, '#f1f5f9', INK, 2.5, 8)
rect(s, 346, 255, 8, 70, A2, A2, 1)
s.ln(354, 290, 420, 290, INK, 4)
rect(s, 420, 272, 60, 36, '#ffffff', INK, 2, 4)
rect(s, 520, 280, 26, 20, '#6b7280', INK, 2)
s.ln(546, 290, 620, 290, INK, 3)
s.ar(620, 290, 760, 290, INK, 3)
lab(s, 560, 325, 'To control system', INK, 'start', 17)
for n, (x, y) in enumerate([(330, 232), (380, 322), (392, 264), (450, 252), (506, 214), (533, 262)], 1):
    num(s, x, y, n, A)
rect(s, 570, 56, 210, 214, L, A2, 2.5, 12)
lab(s, 675, 84, 'Parts', A2, 'middle', 19, 'bold')
for i, t in enumerate(['Membrane', 'Pressure plate', 'Linkage', 'Microswitch', 'Housing', 'Cable gland']):
    num(s, 596, 110 + i * 27, i + 1, A, 11); lab(s, 616, 116 + i * 27, t, INK, 'start', 17)
lab(s, 330, 552, 'Silo wall', INK, 'middle', 17, 'bold')
fig(slug, 'membrane-level-switch-parts-diagram',
    'Membrane level switch parts diagram on a silo wall with membrane, linkage and microswitch',
    'Diagram by Instrumentation Blog of a membrane level switch on a silo wall, where bulk solids press the membrane and a pressure plate and linkage operate the microswitch.',
    'Main Parts of a Membrane Level Switch', s.svg())

s = S(610, 'Membrane level switch working sequence from material rising to microswitch signal and reset when level falls')
s.head('Membrane Level Switch Working Sequence', A2)
steps = [['1  Material level rises', 'Bulk solids reach the switch'],
         ['2  Membrane deflects inward', 'Pressure exceeds the preset value'],
         ['3  Pressure plate and linkage move', 'Force goes to the microswitch'],
         ['4  Microswitch changes state', 'Contacts open or close'],
         ['5  Control system gets the signal', 'High or low level is indicated']]
for i, st in enumerate(steps):
    y = 56 + i * 74
    s.box(60, y, 440, 56, st, L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.ar(280, y + 56, 280, y + 72)
s.dia(280, 470, 300, 90, ['Material level', 'falls below switch?'], '#fff7e6', A2, 17)
s.ar(430, 470, 558, 470); lab(s, 494, 460, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(560, 430, 210, 80, ['Reset', 'Membrane returns,', 'microswitch resets'], '#ecfdf5', GREEN, size=17)
s.pl([(665, 430), (665, 84), (502, 84)], GREEN)
s.ar(280, 515, 280, 545); lab(s, 292, 538, 'No', RED, 'start', 17, 'bold')
s.box(60, 547, 440, 46, ['Signal held, level point reached'], '#ffffff', A2, size=17, bold_first=False)
fig(slug, 'membrane-level-switch-working-sequence-flowchart',
    'Membrane level switch working principle flowchart from membrane deflection to microswitch signal and reset',
    'Diagram by Instrumentation Blog of the five step membrane level switch sequence, from rising bulk solids deflecting the membrane to the microswitch signal and reset.',
    'Step-by-Step Working Sequence', s.svg())

s = S(490, 'Point level switch comparison table: membrane, float, vibrating fork, capacitance and rotary paddle sensing principles')
s.head('Membrane Level Switch vs Other Point Level Switches', A2)
table(s, 20, 64, [(170, 'Switch type'), (340, 'Sensing principle'), (250, 'Typical media')],
      [('Membrane', 'Material pressure on a diaphragm', 'Powders, granules'),
       ('Float', 'Buoyancy lifts a float', 'Clean liquids'),
       ('Vibrating fork', 'Vibration damped when covered', 'Liquids, fine solids'),
       ('Capacitance', 'Capacitance rises with material', 'Liquids, slurries, solids'),
       ('Rotary paddle', 'Motor paddle stalls when buried', 'Bulk solids in silos')], A, A2, L, 50, 17)
s.box(20, 390, 760, 74, ['Membrane type needs enough bulk density', 'Very light powders may not deflect the diaphragm'], A, A2, '#ffffff', 18)
fig(slug, 'membrane-level-switch-vs-point-level-switches-infographic',
    'Level switch working principle compared for membrane, float, vibrating fork, capacitance and paddle types',
    'Diagram by Instrumentation Blog comparing the sensing principle and typical media of membrane, float, vibrating fork, capacitance and rotary paddle point level switches.',
    'Level Switch Working Principle Compared With Other Point Level Switches', s.svg())

# ================= 3. TIER IV =================
slug = 'tier-iv-data-center-power-architecture'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'
BA, BB, LA, LB = '#1d4ed8', '#c2410c', '#eff6ff', '#fff7ed'

s = S(560, 'Tier IV data center power architecture with independent Path A and Path B feeding a dual corded server')
s.head('Tier IV Data Center Power: A and B Paths', A2)
for x0, c, l, p in ((60, BA, LA, 'A'), (460, BB, LB, 'B')):
    for i, t in enumerate([f'Utility {p}', f'Transformer and switchgear {p}', f'Generator {p}', f'UPS {p}', f'PDU {p}, Feed {p}']):
        y = 60 + i * 66
        s.box(x0, y, 280, 46, [t], l, c, size=17)
        if i < 4: s.ar(x0 + 140, y + 46, x0 + 140, y + 64, c)
s.ln(400, 60, 400, 380, GREY, 2, '6,6')
lab(s, 400, 405, 'No shared point', GREY, 'middle', 17, 'bold')
s.pl([(200, 370), (200, 455), (258, 455)], BA)
s.pl([(600, 370), (600, 455), (542, 455)], BB)
s.box(260, 420, 280, 70, ['Dual corded server', 'Feed A and Feed B'], L, A2, size=18)
lab(s, 400, 530, 'Each path is sized for the full critical IT load', A2, 'middle', 18, 'bold')
fig(slug, 'tier-iv-data-center-power-architecture-a-b-paths-diagram',
    'Tier IV data center power architecture with Path A and Path B to dual corded server',
    'Diagram by Instrumentation Blog of two independent power paths, each with utility, transformer, generator, UPS and PDU, feeding one dual corded server.',
    'Tracing the A and B Power Paths', s.svg())

s = S(500, 'Tier IV power path availability calculation: 99.9 percent single path to 99.9999 percent for two independent paths')
s.head('Tier IV Power Path Availability Calculation', A2)
s.box(80, 56, 440, 58, ['Single Path A availability', '99.9 percent'], L, A2, size=17)
s.ar(300, 114, 300, 132)
s.box(80, 134, 440, 58, ['Unavailability of one path', '100 minus 99.9 = 0.1 percent = 0.001'], '#ffffff', A2, size=17)
s.ar(300, 192, 300, 216)
s.dia(300, 260, 300, 84, ['Paths truly', 'independent?'], '#fff7e6', A2, 17)
s.ar(450, 260, 528, 260); lab(s, 489, 250, 'No', RED, 'middle', 17, 'bold')
s.box(530, 222, 240, 76, ['Common cause', 'Shared tray or control', 'can drop both paths'], '#fef2f2', RED, size=17)
s.ar(300, 302, 300, 328); lab(s, 312, 320, 'Yes', GREEN, 'start', 17, 'bold')
s.box(80, 330, 440, 58, ['Both paths must fail together', '0.001 × 0.001 = 0.000001'], '#ffffff', A2, size=17)
s.ar(300, 388, 300, 406)
s.box(80, 408, 440, 62, ['Combined availability 99.9999 percent', 'Two paths act near six nines'], A, A2, '#ffffff', 17)
fig(slug, 'tier-iv-data-center-power-architecture-availability-flowchart',
    'Flowchart calculating combined availability of two independent 99.9 percent power paths',
    'Diagram by Instrumentation Blog of the availability estimate where two independent 99.9 percent paths give 99.9999 percent, unless a shared tray or control links them.',
    'Estimating Path Availability', s.svg())

s = S(510, 'Tier I to Tier IV comparison table with redundancy, concurrent maintainability, fault tolerance and availability')
s.head('Tier I to Tier IV Data Center Comparison', A2)
table(s, 20, 64, [(110, 'Tier'), (150, 'Redundancy'), (190, 'Maintainable'), (150, 'Fault tolerant'), (160, 'Availability')],
      [('Tier I', 'N', 'No', 'No', '99.671 %'), ('Tier II', 'N+1', 'No', 'No', '99.741 %'),
       ('Tier III', 'N+1', 'Yes', 'No', '99.982 %'), ('Tier IV', '2N or 2N+1', 'Yes', 'Yes', '99.995 %')], A, A2, L, 52, 17)
s.box(20, 344, 760, 72, ['Maintainable: one component can go offline for work', 'Fault tolerant: also rides through an unplanned failure'], '#ffffff', A2, size=17, bold_first=False)
s.box(20, 432, 760, 54, ['Tier IV target: about 26 minutes of downtime a year'], A, A2, '#ffffff', 18)
fig(slug, 'tier-iv-data-center-power-architecture-tier-comparison-infographic',
    'Data center Tier I to Tier IV comparison of redundancy, fault tolerance and availability',
    'Diagram by Instrumentation Blog comparing Tier I to Tier IV redundancy, concurrent maintainability, fault tolerance and availability from 99.671 to 99.995 percent.',
    'Tier I Through Tier IV Compared', s.svg())

# ================= 4. SIL vs ATEX =================
slug = 'sil-vs-atex-iecex'
A, A2, L = '#be123c', '#881337', '#fff1f2'

s = S(570, 'Tank pressure safety loop where the transmitter needs ATEX or IECEx and the whole trip loop needs a SIL rating')
s.head('SIL vs ATEX/IECEx in One Tank Pressure Loop', A2)
rect(s, 250, 120, 180, 280, '#f8fafc', INK, 3, 24)
lab(s, 340, 250, 'Tank', INK, 'middle', 18, 'bold')
lab(s, 340, 280, 'Pressure rising', RED, 'middle', 17, 'bold')
s.ln(20, 170, 250, 170, INK, 4)
hvalve(s, 70, 170, INK); hvalve(s, 180, 170, GREEN, '#dcfce7')
lab(s, 20, 210, 'Control valve', RED, 'start', 17, 'bold'); lab(s, 20, 232, 'stuck open', RED, 'start', 17)
lab(s, 178, 140, 'Shutdown valve', GREEN, 'middle', 17, 'bold')
s.ln(340, 120, 340, 100, INK, 3)
circ(s, 340, 80, 20, '#fff7ed', ORANGE, 2.5); lab(s, 340, 86, 'PT', ORANGE, 'middle', 17, 'bold')
lab(s, 312, 74, 'Pressure transmitter', INK, 'end', 17, 'bold')
lab(s, 312, 98, 'ATEX/IECEx device', ORANGE, 'end', 17, 'bold')
s.pl([(360, 80), (620, 80), (620, 178)], GREEN, 2.5, True, '7,5')
s.box(520, 180, 200, 70, ['Logic solver', 'SIS'], '#ecfdf5', GREEN, size=17)
s.pl([(620, 250), (620, 440), (180, 440), (180, 184)], GREEN, 2.5, True, '7,5')
lab(s, 640, 350, 'Trip signal', GREEN, 'start', 17, 'bold')
s.box(20, 470, 360, 80, ['ATEX/IECEx', 'Transmitter is not a', 'spark or hot surface'], '#fff7ed', ORANGE, size=17)
s.box(420, 470, 360, 80, ['SIL', 'Whole loop trips in time:', 'PT, logic solver, valve'], '#ecfdf5', GREEN, size=17)
fig(slug, 'sil-vs-atex-iecex-tank-pressure-loop-diagram',
    'SIL vs ATEX example with an Ex transmitter inside a SIL rated tank pressure trip loop',
    'Diagram by Instrumentation Blog of a tank with a stuck open control valve, where the transmitter needs ATEX or IECEx and the trip loop needs a SIL rating.',
    'A Real Scenario Where Both Certifications Matter at Once', s.svg())

s = S(615, 'Flowchart deciding when an instrument needs ATEX or IECEx certification, a SIL target, or both')
s.head('SIL and ATEX/IECEx Specification Flowchart', A2)
s.box(40, 56, 420, 48, ['New instrument for a process plant'], L, A2, size=17)
s.ar(250, 104, 250, 120)
s.dia(250, 170, 380, 96, ['Flammable atmosphere', 'possible at the device?'], '#fff7e6', A2, 17)
s.ar(440, 170, 528, 170); lab(s, 484, 160, 'No', RED, 'middle', 17, 'bold')
s.box(530, 140, 240, 60, ['No Ex marking needed'], '#ffffff', GREY, size=17)
s.ar(250, 218, 250, 238); lab(s, 262, 232, 'Yes', GREEN, 'start', 17, 'bold')
s.box(40, 240, 420, 66, ['ATEX/IECEx certified device', 'Match zone, gas group, T class'], '#fff7ed', ORANGE, size=17)
s.pl([(650, 200), (650, 318), (252, 318)], GREY, 2.5, False)
s.ar(250, 306, 250, 330)
s.dia(250, 380, 380, 96, ['Part of a safety', 'instrumented function?'], '#fff7e6', A2, 17)
s.pl([(440, 380), (650, 380), (650, 450)], GREY); lab(s, 545, 370, 'No', RED, 'middle', 17, 'bold')
s.box(530, 452, 240, 66, ['Basic control duty,', 'no SIL target'], '#ffffff', GREY, size=17)
s.ar(250, 428, 250, 450); lab(s, 262, 444, 'Yes', GREEN, 'start', 17, 'bold')
s.box(40, 452, 420, 66, ['SIL target from risk assessment', 'Verify PFD of the whole loop'], '#ecfdf5', GREEN, size=17)
s.box(40, 540, 730, 50, ['Both answers can be yes: one device then needs both'], A, A2, '#ffffff', 18)
fig(slug, 'sil-vs-atex-iecex-specification-flowchart',
    'Flowchart for specifying ATEX IECEx certification and a SIL target for one instrument',
    'Diagram by Instrumentation Blog of the two separate questions when specifying an instrument: hazardous zone for ATEX or IECEx, and safety function duty for a SIL target.',
    "Do's and Don'ts When Specifying SIL and ATEX/IECEx Together", s.svg())

s = S(500, 'SIL vs ATEX and IECEx comparison table of hazard, scope, standards, result and marking')
s.head('SIL vs ATEX/IECEx Comparison Table', A2)
table(s, 20, 60, [(200, 'Aspect'), (280, 'ATEX / IECEx'), (280, 'SIL')],
      [('Protects against', 'Device as ignition source', 'Safety function failing'),
       ('Scope', 'Single component', 'Whole safety function'),
       ('Standards', '2014/34/EU, IEC 60079', 'IEC 61508, IEC 61511'),
       ('Result', 'Pass or fail', 'SIL 1 to SIL 4 by PFD'),
       ('Marking', 'II 2G Ex db IIC T6...T1 Gb', 'SIL 2 capable'),
       ('Replaces other?', 'No', 'No')], A, A2, L, 48, 17)
s.box(20, 420, 760, 56, ['Neither certification replaces the other'], A, A2, '#ffffff', 19)
fig(slug, 'sil-vs-atex-iecex-comparison-table-infographic',
    'Difference between ATEX IECEx and SIL in hazard, scope, standards, result and marking',
    'Diagram by Instrumentation Blog comparing ATEX and IECEx ignition protection at device level with SIL functional safety for a whole loop, including standards and markings.',
    'Full Comparison Table: SIL vs ATEX/IECEx', s.svg())

# ================= 5. TEMPERATURE GAUGE CALIBRATION =================
slug = 'temperature-gauge-calibration'
A, A2, L = '#b91c1c', '#7f1d1d', '#fef2f2'

s = S(590, 'Temperature gauge calibration setup with dry block, reference PRT, readout and bimetal gauge immersed 220 mm')
s.head('Temperature Gauge Calibration Setup With Dry Block', A2)
rect(s, 200, 200, 220, 300, '#e5e7eb', INK, 2.5, 10)
for wx in (270, 350): rect(s, wx - 11, 200, 22, 250, '#ffffff', GREY, 1.5, 0, '5,4')
lab(s, 310, 482, 'Dry block', INK, 'middle', 17, 'bold')
s.ln(270, 150, 270, 445, BLUE, 6)
rect(s, 262, 140, 16, 20, BLUE, BLUE, 1)
s.pl([(270, 140), (270, 130), (170, 130), (170, 140)], BLUE, 2.5, False)
rect(s, 40, 140, 140, 66, '#eff6ff', BLUE, 2.5, 8)
lab(s, 110, 166, 'Readout', BLUE, 'middle', 17, 'bold'); lab(s, 110, 192, '80.0 °C', INK, 'middle', 18, 'bold')
lab(s, 40, 232, 'Reference PRT', BLUE, 'start', 17, 'bold')
s.ln(350, 165, 350, 450, GREY, 6)
s.ln(350, 390, 350, 450, A, 8)
circ(s, 350, 110, 55, '#ffffff', INK, 3)
for k in range(9):
    an = math.radians(225 - k * 33.75)
    s.ln(350 + 44 * math.cos(an), 110 - 44 * math.sin(an), 350 + 52 * math.cos(an), 110 - 52 * math.sin(an), INK, 2)
s.ln(350, 110, 384, 82, A, 3); dot(s, 350, 110, INK, 5)
lab(s, 420, 100, 'Gauge under test', INK, 'start', 17, 'bold')
lab(s, 420, 124, 'Bimetal dial thermometer', INK, 'start', 17)
s.ar(440, 325, 440, 202, A2); s.ar(440, 325, 440, 448, A2)
lab(s, 460, 270, 'Immersion depth', A2, 'start', 18, 'bold')
lab(s, 460, 296, '20 × OD + sensor length', INK, 'start', 17)
lab(s, 460, 322, '8 mm stem, 60 mm sensor', INK, 'start', 17)
lab(s, 460, 348, '160 + 60 = 220 mm', A2, 'start', 17, 'bold')
rect(s, 460, 402, 26, 14, A, A, 1); lab(s, 496, 415, 'Sensitive length', INK, 'start', 17)
s.box(40, 520, 720, 50, ['Wait until both readings are stable before recording'], L, A2, size=18, bold_first=False)
fig(slug, 'temperature-gauge-calibration-dry-block-setup-diagram',
    'Temperature gauge calibration setup with dry block, reference PRT and immersed gauge stem',
    'Diagram by Instrumentation Blog of a dial thermometer and reference PRT immersed side by side in a dry block, with 220 mm immersion for an 8 mm stem.',
    'Temperature Gauge Calibration Setup: Dry Block or Bath', s.svg())

s = S(700, 'Temperature gauge calibration procedure flowchart from inspection and as found readings to pass or adjust decision')
s.head('Temperature Gauge Calibration Procedure Flowchart', A2)
steps = [['1  Inspect', 'Dial, glass, pointer and stem'], ['2  Record as found', 'Tag, range, class, ambient reading'],
         ['3  Insert', 'Gauge and reference at same depth'], ['4  Set point 1', 'Lowest point, wait for stability'],
         ['5  Read', 'Reference and gauge, no parallax'], ['6  Next points', '25, 50, 75 and 100 % of range'],
         ['7  Come back down', 'Repeat points to see hysteresis']]
for i, st in enumerate(steps):
    y = 56 + i * 64
    s.box(30, y, 440, 50, st, L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.ar(250, y + 50, 250, y + 62)
s.dia(250, 555, 320, 90, ['8  Error within', 'tolerance?'], '#fff7e6', A2, 17)
s.ar(410, 555, 520, 555); lab(s, 465, 545, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(522, 525, 250, 60, ['Pass', 'Record as left'], '#ecfdf5', GREEN, size=17)
s.ar(250, 600, 250, 625); lab(s, 262, 618, 'No', RED, 'start', 17, 'bold')
s.box(30, 627, 440, 56, ['Offset: reset pointer, else replace'], '#ffffff', RED, size=17, bold_first=False)
card(s, 520, 56, 250, ['Range 0 to 120 °C', '0 % = 0 °C', '25 % = 30 °C', '50 % = 60 °C', '75 % = 90 °C', '100 % = 120 °C', '*Then a few points down'], A2, L, 17, 30, 'Test points')
fig(slug, 'temperature-gauge-calibration-procedure-flowchart',
    'Dial thermometer calibration procedure flowchart with test points at 25, 50, 75 and 100 percent',
    'Diagram by Instrumentation Blog of the eight temperature gauge calibration steps, from inspection and as found readings to the tolerance decision and as left record.',
    'Temperature Gauge Calibration Procedure', s.svg())

s = S(520, 'Temperature gauge calibration error example: reference 80.0 C, gauge 81.5 C, error 1.5 C equal to 1.25 percent of span')
s.head('Temperature Gauge Calibration Error Example', A2)
s.box(60, 54, 680, 76, ['Error = Reading minus Reference', 'Error % of span = Error ÷ (High minus Low) × 100'], L, A2, size=18)
X = lambda t: 100 + (t - 76) * 75
rect(s, X(78.8), 226, X(81.2) - X(78.8), 30, '#dcfce7', GREEN, 1.5)
s.ln(X(76), 260, X(84), 260, INK, 2.5)
for t in range(76, 85):
    s.ln(X(t), 254, X(t), 266, INK, 2); lab(s, X(t), 288, str(t), INK, 'middle', 17)
s.ln(X(80), 214, X(80), 260, BLUE, 3); poly(s, [(X(80) - 8, 214), (X(80) + 8, 214), (X(80), 226)], BLUE, BLUE, 1)
lab(s, X(80), 204, 'Reference 80.0 °C', BLUE, 'middle', 17, 'bold')
s.ln(X(81.5), 186, X(81.5), 260, RED, 3); poly(s, [(X(81.5) - 8, 186), (X(81.5) + 8, 186), (X(81.5), 198)], RED, RED, 1)
lab(s, X(81.5), 176, 'Gauge 81.5 °C', RED, 'middle', 17, 'bold')
lab(s, X(80), 318, 'Tolerance band ±1.2 °C', GREEN, 'middle', 17, 'bold')
for i, (h, v, c) in enumerate([('Error', '1.5 °C', A2), ('% of span', '1.25 %', A2), ('Verdict', 'Adjust or reject', RED)]):
    x = 30 + i * 255
    s.box(x, 346, 230, 78, [h, v], '#ffffff', c, c, 18)
s.box(30, 442, 740, 54, ['Range 0 to 120 °C: 1.5 ÷ 120 × 100 = 1.25 % of span'], A, A2, '#ffffff', 18)
fig(slug, 'temperature-gauge-calibration-error-example-infographic',
    'Temperature gauge calibration error example with 1.5 degree error outside a 1.2 degree tolerance',
    'Diagram by Instrumentation Blog of a 0 to 120 °C gauge reading 81.5 °C against an 80.0 °C reference, a 1.25 percent span error outside the ±1.2 °C tolerance.',
    'EN 13190 Accuracy Class and Error Limits', s.svg())

# ================= 6. PRESSURE SIGNAL OUTPUT =================
slug = 'types-of-pressure-signal-outputs'
A, A2, L = '#15803d', '#14532d', '#f0fdf4'

s = S(610, '4 to 20 mA pressure transmitter loop wiring with 24 V supply, 20 ohm line and 250 ohm load, minimum voltage 17.4 V')
s.head('4 to 20 mA Pressure Signal Output Loop Wiring', A2)
s.box(40, 150, 140, 100, ['Loop supply', '24 V DC'], L, A2, size=17)
s.box(560, 150, 200, 100, ['Transmitter', 'Vs min 12 V'], L, A2, size=17)
s.ln(110, 150, 110, 120, INK); s.ln(110, 120, 330, 120, INK); zig(s, 330, 450, 120, ORANGE); s.ln(450, 120, 660, 120, INK); s.ln(660, 120, 660, 150, INK)
s.ar(490, 120, 540, 120, BLUE, 3)
lab(s, 360, 100, 'R line 20 Ω, both wires', ORANGE, 'middle', 17, 'bold')
lab(s, 580, 100, 'I up to 20 mA', BLUE, 'middle', 17, 'bold')
s.ln(660, 250, 660, 330, INK); s.ln(660, 330, 450, 330, INK); zig(s, 330, 450, 330, A); s.ln(330, 330, 110, 330, INK); s.ln(110, 330, 110, 250, INK)
lab(s, 390, 366, 'R load 250 Ω', A2, 'middle', 17, 'bold')
lab(s, 390, 390, '1 to 5 V at 4 to 20 mA', INK, 'middle', 17)
lab(s, 124, 142, '+', INK, 'start', 20, 'bold'); lab(s, 674, 142, '+', INK, 'start', 20, 'bold')
s.box(40, 414, 720, 50, ['Vmin = 0.020 A × (R line + R load) + Vs'], '#ffffff', A2, size=18, bold_first=False)
s.box(40, 474, 720, 50, ['0.020 × (20 + 250) + 12 = 5.4 + 12 = 17.4 V'], '#ffffff', A2, size=18, bold_first=False)
s.box(40, 534, 720, 52, ['24 V supply leaves 6.6 V of headroom'], A, A2, '#ffffff', 19)
fig(slug, 'pressure-signal-output-4-20-ma-loop-wiring-diagram',
    'Pressure signal output 4 to 20 mA loop wiring diagram with supply, line and load resistance',
    'Diagram by Instrumentation Blog of a two wire 4 to 20 mA pressure transmitter loop, where 20 ohm line and 250 ohm load need at least 17.4 V.',
    'The Real Formula Behind Current Loop Wiring', s.svg())

s = S(560, 'Flowchart to choose millivolt, voltage, digital or 4 to 20 mA pressure transmitter output type')
s.head('How to Choose a Pressure Transmitter Output', A2)
outs = [(['Short cable,', 'low noise?'], ['Millivolt (mV/V)', 'Compact rugged sensor']),
        (['Voltage input', 'on the host?'], ['Voltage output', '0 to 5 V, 0 to 10 V, 1 to 5 V']),
        (['Diagnostics or', 'remote config?'], ['Digital output', 'Modbus RS 485, CAN, HART'])]
for i, (q, o) in enumerate(outs):
    cy = 110 + i * 140
    s.dia(230, cy, 340, 90, q, '#fff7e6', A2, 17)
    s.ar(400, cy, 468, cy); lab(s, 434, cy - 10, 'Yes', GREEN, 'middle', 17, 'bold')
    s.box(470, cy - 30, 300, 60, o, L, A2, size=17)
    s.ar(230, cy + 45, 230, cy + 93 if i < 2 else cy + 100); lab(s, 242, cy + 75, 'No', RED, 'start', 17, 'bold')
s.box(60, 492, 340, 60, ['4 to 20 mA current loop', 'Long runs, noisy plants'], A, A2, '#ffffff', 17)
s.box(470, 492, 300, 60, ['Also match the host', 'input card'], '#ffffff', GREY, size=17)
fig(slug, 'pressure-signal-output-selection-flowchart',
    'Pressure transmitter types by output: choosing millivolt, voltage, digital or 4 to 20 mA',
    'Diagram by Instrumentation Blog of the questions that pick a pressure signal output, from cable length and noise to host input and diagnostics needs.',
    '4 Key Facts About Choosing the Right Pressure Signal Output', s.svg())

s = S(460, 'Pressure signal output types comparison of millivolt, voltage, 4 to 20 mA and digital range, distance and noise')
s.head('Pressure Signal Output Types Compared', A2)
table(s, 20, 64, [(200, 'Output type'), (210, 'Typical range'), (190, 'Max distance'), (160, 'Noise immunity')],
      [('Millivolt', 'Ratiometric mV/V', 'About 60 m', 'Low'), ('Voltage', '0 to 10 V, 1 to 5 V', 'Moderate', 'Medium'),
       ('Current', '4 to 20 mA', 'Hundreds of m', 'High'), ('Digital', 'Protocol based', 'Often long', 'Very high')], A, A2, L, 54, 17)
s.box(20, 360, 760, 76, ['4 mA live zero: a broken wire reads 0 mA', '250 Ω turns 4 to 20 mA into 1 to 5 V'], A, A2, '#ffffff', 18)
fig(slug, 'pressure-signal-output-types-comparison-infographic',
    'Pressure signal output comparison of millivolt, voltage, 4 to 20 mA and digital types',
    'Diagram by Instrumentation Blog comparing typical range, practical cable distance and noise immunity of millivolt, voltage, current loop and digital pressure outputs.',
    'Full Comparison Table: Pressure Signal Output Types', s.svg())

# ================= 7. DP LEVEL =================
slug = 'dp-level-measurement-varying-density'
A, A2, L = '#0369a1', '#0c4a6e', '#f0f9ff'

s = S(570, 'DP level measurement in a closed tank with high pressure tap at bottom and low pressure tap in vapor space')
s.head('DP Level Measurement Principle in a Closed Tank', A2)
rect(s, 200, 220, 220, 240, '#bae6fd', '#bae6fd', 0)
rect(s, 200, 80, 220, 380, 'none', INK, 3, 14)
s.ln(200, 220, 420, 220, A, 2.5)
lab(s, 310, 160, 'Vapor space', GREY, 'middle', 17, 'bold')
lab(s, 310, 330, 'Liquid, SG', A2, 'middle', 18, 'bold')
s.ln(200, 430, 170, 430, INK, 3)
s.pl([(200, 110), (115, 110), (115, 398)], INK, 3, False)
s.box(30, 400, 140, 70, ['DP', 'transmitter'], L, A2, size=17)
lab(s, 186, 420, 'H', RED, 'middle', 17, 'bold'); lab(s, 157, 100, 'L', BLUE, 'middle', 17, 'bold')
s.ar(440, 325, 440, 222, A2); s.ar(440, 325, 440, 428, A2)
lab(s, 452, 330, 'h', A2, 'start', 20, 'bold')
lab(s, 490, 150, 'Open vessel', A2, 'start', 18, 'bold')
lab(s, 490, 176, 'Pressure = h × SG', INK, 'start', 17)
lab(s, 490, 230, 'Closed vessel', A2, 'start', 18, 'bold')
lab(s, 490, 256, 'Level = DP ÷ SG', INK, 'start', 17)
lab(s, 490, 310, 'Valid only when SG', RED, 'start', 17, 'bold')
lab(s, 490, 334, 'is known and constant', RED, 'start', 17, 'bold')
s.box(30, 496, 740, 52, ['A DP transmitter measures hydrostatic pressure, not level'], A, A2, '#ffffff', 18)
fig(slug, 'dp-level-measurement-closed-tank-diagram',
    'Closed tank level measurement using DP transmitter with high and low pressure taps',
    'Diagram by Instrumentation Blog of a closed tank DP level transmitter, where level equals differential pressure divided by specific gravity, valid only at constant density.',
    'How DP Level Measurement Works', s.svg())

s = S(590, 'Flowchart to choose guided wave radar, non contact radar, ultrasonic or displacer when liquid density varies')
s.head('DP Level Measurement Alternatives Flowchart', A2)
qs = [(['Density varies', 'in service?'], ['DP level is fine', 'Density stays stable'], 'No'),
      (['Foam, vapor or', 'reactor service?'], ['Guided wave radar', 'Travel time, not density'], 'Yes'),
      (['Large, corrosive', 'or hot tank?'], ['Non contact radar', 'Measures distance from top'], 'Yes'),
      (['Open tank with', 'clean liquid?'], ['Ultrasonic sensor', 'Echo time, open tank'], 'Yes')]
for i, (q, o, side) in enumerate(qs):
    cy = 100 + i * 112
    s.dia(220, cy, 320, 84, q, '#fff7e6', A2, 17)
    s.ar(380, cy, 448, cy); lab(s, 414, cy - 10, side, GREEN if side == 'Yes' else RED, 'middle', 17, 'bold')
    s.box(450, cy - 30, 320, 60, o, L if i else '#ffffff', A2, size=17)
    down = 'Yes' if i == 0 else 'No'
    s.ar(220, cy + 42, 220, cy + 68 if i < 3 else cy + 76); lab(s, 232, cy + 62, down, GREEN if down == 'Yes' else RED, 'start', 17, 'bold')
s.box(30, 514, 380, 60, ['Displacer with compensation', 'Known density profile, narrow range'], A, A2, '#ffffff', 17)
fig(slug, 'dp-level-measurement-alternatives-flowchart',
    'Flowchart choosing guided wave radar, radar, ultrasonic or displacer instead of DP level',
    'Diagram by Instrumentation Blog of the selection questions when density varies, leading to guided wave radar, non contact radar, ultrasonic or a compensated displacer.',
    'Making the Right Technology Choice', s.svg())

s = S(540, 'DP level measurement error with varying density: same 2.0 m level reads 1.8, 2.0 or 2.2 m at SG 0.9, 1.0 and 1.1')
s.head('How Density Shifts DP Level Measurement', A2)
for i, (sg, rd, msg, c, fill) in enumerate([('0.9', '1.8 m', 'Reads low', ORANGE, '#e0f2fe'), ('1.0', '2.0 m', 'Correct', GREEN, '#bae6fd'), ('1.1', '2.2 m', 'Reads high', RED, '#7dd3fc')]):
    x = 50 + i * 260
    rect(s, x, 170, 180, 160, fill, fill, 0)
    rect(s, x, 80, 180, 250, 'none', INK, 3, 10)
    s.ln(x, 170, x + 180, 170, A, 2.5)
    lab(s, x + 90, 260, f'SG {sg}', A2, 'middle', 20, 'bold')
    lab(s, x + 90, 365, f'Indicated {rd}', c, 'middle', 18, 'bold')
    lab(s, x + 90, 391, msg, c, 'middle', 17, 'bold')
s.box(50, 414, 700, 50, ['True level 2.0 m in all tanks, calibrated for SG 1.0'], L, A2, size=17, bold_first=False)
s.box(50, 474, 700, 50, ['Recalibration treats the symptom, not the cause'], A, A2, '#ffffff', 18)
fig(slug, 'dp-level-measurement-density-error-infographic',
    'DP level measurement error when specific gravity changes from 0.9 to 1.1 at the same level',
    'Diagram by Instrumentation Blog of one 2.0 m level read as 1.8, 2.0 or 2.2 m when density changes, because DP cannot tell level from density.',
    'The Fundamental Problem in Varying Density Applications', s.svg())

# ================= 8. OPC UA =================
slug = 'opc-ua-explained'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

s = S(590, 'OPC UA client server versus pub sub architecture with HMI, PLC, broker, SCADA, historian and cloud')
s.head('OPC UA Client Server vs Pub Sub Architecture', A2)
lab(s, 200, 76, 'Client server', A2, 'middle', 20, 'bold')
s.box(90, 100, 220, 60, ['HMI client', 'OPC UA client'], L, A2, size=17)
s.box(90, 300, 220, 60, ['PLC server', 'Address space'], L, A2, size=17)
s.ar(160, 162, 160, 298, A2); s.ar(240, 298, 240, 162, A)
lab(s, 150, 235, 'Request', A2, 'end', 17, 'bold'); lab(s, 250, 235, 'Response', A, 'start', 17, 'bold')
lab(s, 200, 400, 'One to one', INK, 'middle', 18, 'bold')
s.ln(400, 60, 400, 410, GREY, 2, '6,6')
lab(s, 590, 76, 'Pub sub', A2, 'middle', 20, 'bold')
s.box(490, 100, 200, 60, ['PLC publisher'], L, A2, size=17)
s.ar(590, 162, 590, 208, A2)
s.box(440, 210, 300, 50, ['Network or message broker'], '#ffffff', A2, size=17)
for x, t in ((480, 'SCADA'), (595, 'Historian'), (710, 'Cloud')):
    s.ar(x, 262, x, 318, A2); s.box(x - 52, 320, 104, 50, [t], L, A2, size=17)
lab(s, 590, 400, 'One to many', INK, 'middle', 18, 'bold')
s.box(20, 430, 760, 80, ['Every value carries its meaning', 'Data type, relationships and methods in the address space'], '#ffffff', A2, size=17)
s.box(20, 524, 760, 46, ['Certificates, encryption and signing built in'], A, A2, '#ffffff', 18)
fig(slug, 'opc-ua-client-server-vs-pub-sub-diagram',
    'OPC UA protocol explained with client server and pub sub architecture diagram',
    'Diagram by Instrumentation Blog of OPC UA client server, with an HMI querying a PLC, beside pub sub, with one PLC publishing to SCADA, historian and cloud.',
    'Client-Server vs Pub-Sub', s.svg())

s = S(580, 'OPC UA client server session flowchart from endpoint and certificates to secure channel, browse, read and subscribe')
s.head('OPC UA Client Server Session Flowchart', A2)
s.box(60, 56, 440, 56, ['1  Client finds the server', 'Endpoint URL and security policy'], L, A2, size=17)
s.ar(280, 112, 280, 139)
s.dia(280, 186, 340, 90, ['2  Certificates', 'trusted?'], '#fff7e6', A2, 17)
s.ar(450, 186, 558, 186); lab(s, 504, 176, 'No', RED, 'middle', 17, 'bold')
s.box(560, 156, 210, 60, ['Connection', 'rejected'], '#fef2f2', RED, size=17)
s.ar(280, 231, 280, 254); lab(s, 292, 248, 'Yes', GREEN, 'start', 17, 'bold')
rest = [['3  Secure channel opens', 'Messages signed and encrypted'], ['4  Session and browse', 'Client reads the address space'],
        ['5  Read, write or call', 'Values and methods on objects'], ['6  Subscribe', 'Server notifies on value change']]
for i, st in enumerate(rest):
    y = 256 + i * 80
    s.box(60, y, 440, 56, st, '#ffffff' if i % 2 == 0 else L, A2, size=17)
    if i < 3: s.ar(280, y + 56, 280, y + 78)
card(s, 560, 256, 210, ['Objects', 'Variables', 'Methods', 'References'], A2, L, 17, 30, 'Address space')
fig(slug, 'opc-ua-client-server-session-flowchart',
    'OPC UA client server session steps with certificate check, secure channel and subscription',
    'Diagram by Instrumentation Blog of an OPC UA client server session, from certificate trust and an encrypted secure channel to browsing, reading and subscribing to changes.',
    'What is OPC UA?', s.svg())

s = S(460, 'OPC UA vs Modbus vs Foundation Fieldbus comparison of data model, security, communication style and layer')
s.head('OPC UA vs Modbus vs Foundation Fieldbus', A2)
table(s, 20, 64, [(140, 'Feature'), (240, 'OPC UA'), (170, 'Modbus'), (210, 'Foundation Fieldbus')],
      [('Data model', 'Self describing', 'Raw registers', 'Function blocks'), ('Security', 'Certificates, encryption', 'None natively', 'Limited'),
       ('Style', 'Client server, pub sub', 'Master slave', 'Cyclic, LAS'), ('Layer', 'Controller to cloud', 'Field devices', 'Field devices')], A, A2, L, 54, 17)
s.box(20, 356, 760, 78, ['OPC UA and MQTT are often combined', 'OPC UA models the data, MQTT carries it'], A, A2, '#ffffff', 18)
fig(slug, 'opc-ua-vs-modbus-vs-foundation-fieldbus-infographic',
    'OPC UA vs Modbus vs Foundation Fieldbus comparison of data model, security and layer',
    'Diagram by Instrumentation Blog comparing OPC UA, Modbus and Foundation Fieldbus by information model, built in security, communication style and typical network layer.',
    'OPC-UA vs Modbus vs Foundation Fieldbus', s.svg())

# ================= 9. WHAT IS RESISTANCE =================
slug = 'what-is-resistance'
A, A2, L = '#d97706', '#78350f', '#fffbeb'

s = S(560, 'What is resistance: free electrons colliding with fixed atoms in a conductor and turning energy into heat')
s.head('What is Resistance: Electrons Hitting Atoms', A2)
s.box(40, 210, 120, 80, ['Battery', '12 V'], L, A2, size=17)
s.ln(160, 250, 260, 250, INK, 3); s.ln(640, 250, 720, 250, INK, 3); s.ln(720, 250, 720, 380, INK, 3)
s.ln(720, 380, 100, 380, INK, 3); s.ln(100, 380, 100, 290, INK, 3)
lab(s, 420, 408, 'Current I = 2 A', BLUE, 'middle', 17, 'bold')
rect(s, 260, 185, 380, 130, '#f8fafc', INK, 3, 8)
for i in range(9):
    for y in (205, 295):
        circ(s, 290 + i * 42, y, 11, '#d1d5db', GREY, 2)
pts = [(262, 250)] + [(290 + i * 42, 218 if i % 2 == 0 else 282) for i in range(9)] + [(636, 250)]
s.pl(pts, BLUE, 2.5, True)
for i in (0, 2, 4, 6): dot(s, 311 + i * 42, 250, BLUE, 6)
for x in (330, 420, 510, 600):
    arc(s, f'M {x} 175 q 8 -10 0 -20 q -8 -10 0 -20', RED, 3)
lab(s, 450, 116, 'Heat: P = I² × R = 24 W', RED, 'middle', 18, 'bold')
circ(s, 70, 452, 11, '#d1d5db', GREY, 2); lab(s, 90, 458, 'Fixed atoms', INK, 'start', 17)
dot(s, 270, 452, BLUE, 6); lab(s, 286, 458, 'Free electrons', INK, 'start', 17)
arc(s, 'M 470 462 q 8 -10 0 -20', RED, 3); lab(s, 488, 458, 'Joule heating', INK, 'start', 17)
s.box(40, 486, 720, 50, ['R = V ÷ I = 12 ÷ 2 = 6 Ω'], A, A2, '#ffffff', 19)
fig(slug, 'what-is-resistance-electron-collision-diagram',
    'What is resistance diagram with electrons colliding with atoms in a conductor and producing heat',
    'Diagram by Instrumentation Blog of a 12 V battery driving 2 A through a conductor, where free electrons collide with fixed atoms and 24 W turns into heat.',
    'What is Resistance? How It Turns Current Into Heat', s.svg())

s = S(600, 'Resistance and power calculation flowchart for 12 V and 2 A giving 6 ohm and 24 W by three power formulas')
s.head('Resistance and Power Calculation Steps', A2)
steps = [['1  Measure two values', 'V = 12 V and I = 2 A'], ['2  Resistance', 'R = V ÷ I = 12 ÷ 2 = 6 Ω'],
         ['3  Power from V and I', 'P = V × I = 12 × 2 = 24 W'], ['4  Check with I and R', 'P = I² × R = 4 × 6 = 24 W'],
         ['5  Check with V and R', 'P = V² ÷ R = 144 ÷ 6 = 24 W']]
for i, st in enumerate(steps):
    y = 56 + i * 72
    s.box(40, y, 480, 56, st, L if i % 2 == 0 else '#ffffff', A2, size=17)
    s.ar(280, y + 56, 280, y + 70 if i < 4 else y + 72)
s.dia(280, 460, 300, 84, ['All three', 'agree?'], '#fff7e6', A2, 17)
s.ar(430, 460, 558, 460); lab(s, 494, 450, 'No', RED, 'middle', 17, 'bold')
s.box(560, 430, 210, 60, ['Recheck the', 'measured values'], '#fef2f2', RED, size=17)
s.ar(280, 502, 280, 524); lab(s, 292, 518, 'Yes', GREEN, 'start', 17, 'bold')
s.box(40, 526, 480, 52, ['All 24 W is turned into heat'], A, A2, '#ffffff', 18)
card(s, 560, 56, 210, ['R = V ÷ I', 'P = V × I', 'P = I² × R', 'P = V² ÷ R'], A2, L, 18, 32, 'Formulas')
fig(slug, 'what-is-resistance-power-calculation-flowchart',
    'Resistance and power formula steps with 12 V and 2 A worked example giving 6 ohm',
    'Diagram by Instrumentation Blog of the Ohm law steps for 12 V and 2 A, giving 6 ohm and 24 W, checked with all three power formulas.',
    'Resistance and Power Formulas', s.svg())

s = S(580, 'AC resistance versus DC resistance bar chart and skin effect cross section of a conductor')
s.head('AC vs DC Resistance and the Skin Effect', A2)
for i, (t, v) in enumerate([('DC resistance', 1.0), ('AC, low frequency', 1.1), ('AC, higher frequency', 1.6)]):
    y = 70 + i * 74
    lab(s, 245, y + 32, t, INK, 'end', 17, 'bold')
    rect(s, 260, y, v * 280, 48, [L, '#fcd34d', A][i], A2, 2, 4)
    lab(s, 270 + v * 280, y + 32, f'{v:.1f}x', A2, 'start', 18, 'bold')
lab(s, 400, 312, 'Typical effective resistance, DC = 1.0x', GREY, 'middle', 17)
circ(s, 230, 400, 60, A, A2, 2.5)
circ(s, 530, 400, 60, A, A2, 2.5); circ(s, 530, 400, 38, '#ffffff', A2, 1.5, '4,4')
lab(s, 230, 492, 'DC: whole cross section', INK, 'middle', 17, 'bold')
lab(s, 530, 492, 'High frequency AC: near surface', INK, 'middle', 17, 'bold')
s.box(40, 512, 720, 48, ['Skin effect shrinks the used area, so R rises'], A, A2, '#ffffff', 18)
fig(slug, 'what-is-resistance-ac-vs-dc-skin-effect-chart',
    'What is resistance at AC versus DC, with skin effect raising effective resistance to 1.6 times',
    'Diagram by Instrumentation Blog of DC resistance at 1.0x rising to about 1.1x and 1.6x with AC frequency, as current crowds to the conductor surface.',
    'AC Resistance vs DC Resistance', s.svg())

# ================= 10. INDUSTRIAL FIBER OPTIC =================
slug = 'industrial-fiber-optic-network'
A, A2, L = '#0891b2', '#155e75', '#ecfeff'

s = S(560, 'Single mode and multimode fiber cross section with 9 micron and 62.5 micron cores in 125 micron cladding')
s.head('Single Mode vs Multimode Fiber Cross Section', A2)
for cx, ttl, core, col, info in ((200, 'Single mode', 8, '#facc15', ['Core about 9 µm', 'Laser at 1310 or 1550 nm', '40 to 100+ km', 'Yellow jacket']),
                                  (600, 'Multimode', 55, '#fb923c', ['Core 50 or 62.5 µm', 'LED or VCSEL at 850 nm', 'Mostly under 1 to 2 km', 'Orange or aqua jacket'])):
    lab(s, cx, 90, ttl, A2, 'middle', 20, 'bold')
    circ(s, cx, 240, 130, '#d1d5db', GREY, 2)
    circ(s, cx, 240, 110, L, A, 2.5)
    circ(s, cx, 240, core, col, A2, 2)
    lab(s, cx, 320, 'Cladding', A2, 'middle', 17, 'bold')
    for k, t in enumerate(info): lab(s, cx, 400 + k * 26, t, INK if k else A2, 'middle', 17, 'bold' if k == 0 else 'normal')
lab(s, 200, 280, 'Core', A2, 'middle', 17, 'bold')
lab(s, 600, 246, 'Core', A2, 'middle', 17, 'bold')
s.box(40, 504, 720, 46, ['Both use 125 µm cladding, the core size is the difference'], A, A2, '#ffffff', 17)
fig(slug, 'industrial-fiber-optic-single-mode-vs-multimode-diagram',
    'Industrial fiber optic cable cross section comparing single mode 9 micron and multimode 62.5 micron cores',
    'Diagram by Instrumentation Blog of single mode and multimode fiber cross sections, with core size, light source, typical reach and jacket colour for each.',
    'Single Mode vs Multimode Fiber', s.svg())

s = S(670, 'Fiber optic link install and test flowchart with fiber choice, cleaning, loss test and 3 dB margin check')
s.head('Industrial Fiber Link Install and Test Flowchart', A2)
s.dia(300, 105, 300, 86, ['Link longer than', '1 to 2 km?'], '#fff7e6', A2, 17)
s.pl([(150, 105), (90, 105), (90, 168)], A2); lab(s, 120, 95, 'Yes', GREEN, 'middle', 17, 'bold')
s.pl([(450, 105), (510, 105), (510, 168)], A2); lab(s, 480, 95, 'No', RED, 'middle', 17, 'bold')
s.box(30, 170, 230, 56, ['Single mode', '9 µm core'], L, A2, size=17)
s.box(340, 170, 230, 56, ['Multimode', 'Cheaper indoors'], L, A2, size=17)
s.pl([(145, 226), (145, 250), (455, 250), (455, 226)], A2, 2.5, False); s.ar(300, 250, 300, 270, A2)
for i, t in enumerate(['Install: respect bend radius, build rings', 'Inspect and clean every end face', 'Test loss: light source and power meter']):
    y = 272 + i * 70
    s.box(80, y, 440, 50, [t], '#ffffff' if i % 2 == 0 else L, A2, size=17, bold_first=False)
    s.ar(300, y + 50, 300, y + 68 if i < 2 else y + 64)
s.dia(300, 530, 300, 90, ['Margin 3 dB', 'or more?'], '#fff7e6', A2, 17)
s.ar(450, 530, 558, 530); lab(s, 504, 520, 'No', RED, 'middle', 17, 'bold')
s.box(560, 495, 210, 70, ['Clean, then find', 'fault with OTDR'], '#fef2f2', RED, size=17)
s.pl([(665, 495), (665, 437), (522, 437)], RED)
s.ar(300, 575, 300, 598); lab(s, 312, 592, 'Yes', GREEN, 'start', 17, 'bold')
s.box(80, 600, 440, 50, ['Record results, link OK'], A, A2, '#ffffff', 18)
fig(slug, 'industrial-fiber-optic-link-test-flowchart',
    'Industrial fiber optic link flowchart for fiber choice, connector cleaning and loss testing',
    'Diagram by Instrumentation Blog of choosing single mode or multimode, then cleaning, loss testing and checking a 3 dB margin, with OTDR fault finding if it fails.',
    '5 Proven Tips for Industrial Fiber Optic Links', s.svg())

s = S(610, 'Optical loss budget example: 19 dB budget, 9.6 dB link loss and 9.4 dB margin for a 20 km single mode link')
s.head('Industrial Fiber Optic Loss Budget Example', A2)
P = lambda d: 60 + d * 680 / 19
segs = [(0, 7.0, A2, 'Fiber 7.0 dB'), (7.0, 9.0, '#f59e0b', '2.0'), (9.0, 9.6, RED, ''), (9.6, 19, '#22c55e', 'Margin 9.4 dB')]
for a, b, c, t in segs:
    rect(s, P(a), 110, P(b) - P(a), 60, c, '#ffffff', 1.5)
    if t: lab(s, (P(a) + P(min(b, 16))) / 2, 146, t, '#ffffff', 'middle', 18, 'bold')
lab(s, (P(7) + P(9)) / 2, 196, 'Connectors 2.0 dB', '#b45309', 'middle', 17, 'bold')
lab(s, P(9.3) + 20, 222, 'Splices 0.6 dB', RED, 'middle', 17, 'bold')
s.ln(P(16), 100, P(16), 180, INK, 2.5, '6,4')
lab(s, P(16), 94, '3 dB minimum margin', INK, 'middle', 17, 'bold')
s.ln(60, 250, 740, 250, INK, 2)
for d in (0, 5, 10, 15, 19):
    s.ln(P(d), 244, P(d), 256, INK, 2); lab(s, P(d), 276, f'{d} dB', INK, 'middle', 17)
table(s, 20, 300, [(300, 'Item'), (260, 'Calculation'), (200, 'Loss')],
      [('Fiber at 1310 nm', '0.35 × 20 km', '7.0 dB'), ('Connectors', '4 × 0.5', '2.0 dB'), ('Splices', '6 × 0.1', '0.6 dB'),
       ('Link loss', 'Sum', '9.6 dB'), ('Power budget', 'Tx minus 5, Rx minus 24', '19 dB'), ('Margin', '19 minus 9.6', '9.4 dB')], A, A2, L, 40, 17)
fig(slug, 'industrial-fiber-optic-loss-budget-infographic',
    'Optical loss budget example with 19 dB budget, 9.6 dB loss and 9.4 dB margin',
    'Diagram by Instrumentation Blog of a 20 km single mode link at 1310 nm, where fiber, connectors and splices lose 9.6 dB of a 19 dB budget.',
    'Optical Loss Budget Formula', s.svg())


main()
