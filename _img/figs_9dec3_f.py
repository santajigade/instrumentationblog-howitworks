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
def ell(s, x, y, rx, ry, stroke, sw=2):
    s.raw(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="none" stroke="{stroke}" stroke-width="{sw}"/>')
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
def zz_v(s, x, y1, y2, c, n=6, a=10):
    st = (y2 - y1) / n
    pts = [(x, y1)] + [(x + (a if i % 2 == 0 else -a), y1 + st * (i + 0.5)) for i in range(n)] + [(x, y2)]
    s.pl(pts, c, 2.5, False)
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
def meander(s, x0, n, step, ytop, ybot, c, sw=3):
    pts = []
    for i in range(n):
        x = x0 + i * step
        pts += [(x, ybot), (x, ytop)] if i % 2 == 0 else [(x, ytop), (x, ybot)]
    s.pl(pts, c, sw, False)
    return pts

# ================= 1. RTD tolerance class =================
slug = 'rtd-tolerance-class-iec-60751'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'

s = S(560, 'RTD tolerance class wire wound and thin film element construction with IEC 60751 valid temperature ranges')
s.head('RTD Tolerance Class: Wire Wound vs Thin Film Ranges', A2)
for x0, ttl in [(25, 'Wire wound element (W)'), (410, 'Thin film element (F)')]:
    rect(s, x0, 52, 365, 238, L, A2, 2, 12); lab(s, x0 + 182, 82, ttl, A2, 'middle', 19, 'bold')
rect(s, 50, 104, 270, 100, '#f5f5f4', GREY, 2, 30)
for cy in (134, 174):
    rect(s, 70, cy - 15, 236, 30, '#ffffff', '#a8a29e', 1.5, 10)
    for i in range(11): ell(s, 84 + i * 21, cy, 8, 12, A, 2)
s.pl([(84, 134), (64, 134), (64, 174), (84, 174)], A, 2, False)
s.ln(294, 134, 375, 134, A2, 2.5); s.ln(294, 174, 375, 174, A2, 2.5)
lab(s, 207, 238, 'Platinum coil sits almost', INK); lab(s, 207, 262, 'strain free in a ceramic former', INK)
rect(s, 435, 104, 270, 100, '#e7e5e4', GREY, 2, 4)
meander(s, 455, 13, 18, 122, 184, A, 3)
s.pl([(455, 184), (455, 195), (690, 195), (690, 176)], A, 3, False)
rect(s, 682, 114, 20, 18, '#9ca3af', GREY, 1.5, 2); rect(s, 682, 162, 20, 18, '#9ca3af', GREY, 1.5, 2)
s.ln(671, 122, 682, 122, A, 3)
s.ln(702, 123, 772, 123, A2, 2.5); s.ln(702, 171, 772, 171, A2, 2.5)
lab(s, 592, 238, 'Platinum film bonded to a', INK); lab(s, 592, 262, 'ceramic substrate, narrower range', INK)
lab(s, 400, 316, 'Valid range of each class in IEC 60751', A2, 'middle', 19, 'bold')
table(s, 25, 332, [(150, 'Class'), (300, 'Wire wound (W)'), (300, 'Thin film (F)')],
      [('AA', 'minus 50 to 250 °C', '0 to 150 °C'), ('A', 'minus 100 to 450 °C', 'minus 30 to 300 °C'),
       ('B', 'minus 196 to 600 °C', 'minus 50 to 500 °C'), ('C', 'minus 196 to 600 °C', 'minus 50 to 600 °C')], A, A2, L, rh=42)
fig(slug, 'rtd-tolerance-class-wire-wound-vs-thin-film-range-diagram',
    'RTD tolerance class wire wound vs thin film element with IEC 60751 valid ranges',
    'Diagram by Instrumentation Blog of a wire wound coil and a thin film platinum element with the IEC 60751 temperature range in which each class from AA to C is valid.',
    'Wire Wound and Thin Film: Why the Ranges Differ', s.svg())

s = S(590, 'Flowchart for choosing a Pt100 accuracy class for a 250 degree C hot oil heater')
s.head('Choosing a Pt100 Accuracy Class: 250 °C Example', A2)
s.box(40, 60, 340, 58, ['1. Define the need', 'error below 1 °C at 250 °C'], L, A2, size=17)
s.ar(210, 118, 210, 138)
s.box(40, 140, 340, 58, ['2. Class B limit at 250 °C', '0.3 + 0.005 × 250 = 1.55 °C'], L, A2, size=17)
s.ar(210, 198, 210, 216)
s.dia(210, 262, 260, 88, ['Below', '1 °C?'], '#fff7e6', A2, 18)
s.ar(340, 262, 428, 262); lab(s, 384, 252, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(430, 230, 340, 64, ['Yes: Class B is enough', 'for utility points'], '#ecfdf5', GREEN, size=17)
s.ar(210, 306, 210, 328); lab(s, 224, 322, 'No', RED, 'start', 17, 'bold')
s.box(40, 330, 340, 58, ['3. Class A limit at 250 °C', '0.15 + 0.002 × 250 = 0.65 °C'], L, A2, size=17)
s.ar(380, 359, 428, 359)
s.box(430, 312, 340, 100, ['4. Check the range', 'W: minus 100 to 450 °C', 'F: minus 30 to 300 °C', 'both hold Class A'], L, A2, size=17)
s.ar(600, 412, 600, 430)
s.box(430, 432, 340, 58, ['5. Add transmitter error', 'by root sum of squares'], L, A2, size=17)
s.ar(600, 490, 600, 508)
s.box(430, 510, 340, 58, ['6. Datasheet: Class A, W,', 'IEC 60751, range in °C'], A, A2, '#ffffff', 17)
s.box(40, 410, 340, 158, ['Why not Class AA?', '0.1 + 0.0017 × 250 = 0.525 °C', 'but thin film AA is valid', 'only from 0 to 150 °C, so', 'it must be wire wound'], '#ffffff', A2, size=17)
fig(slug, 'rtd-tolerance-class-selection-flowchart',
    'RTD tolerance class selection flowchart for a 250 °C hot oil heater with 1 °C target',
    'Diagram by Instrumentation Blog of choosing a Pt100 grade for a 250 °C heater: Class B gives 1.55 °C and fails, Class A gives 0.65 °C and passes inside its range.',
    'How to Choose an RTD Tolerance Class for a Loop', s.svg())

s = S(560, 'Graph of allowed Pt100 error against temperature for Class AA, A, B and C with values at 100 degree C')
s.head('Pt100 Tolerance Formula and Allowed Error Graph', A2)
ox, oy, gw, gh = 80, 470, 380, 380
k = gh / 3.6
for v in (1, 2, 3):
    s.ln(ox, oy - k * v, ox + gw, oy - k * v, '#e5e7eb', 1)
s.ln(ox, oy, ox + gw + 10, oy, GREY, 2.5); s.ln(ox, oy, ox, oy - gh - 10, GREY, 2.5)
for t in (0, 100, 200, 300):
    px = ox + gw * t / 300
    s.ln(px, oy, px, oy + 6, GREY, 2); lab(s, px, oy + 24, str(t), INK)
for v in (0, 1, 2, 3):
    py = oy - k * v
    s.ln(ox - 6, py, ox, py, GREY, 2); lab(s, ox - 10, py + 6, str(v), INK, 'end')
p100 = ox + gw / 3
s.ln(p100, oy, p100, oy - gh, GREY, 1.5, '5 4'); lab(s, p100, 80, '100 °C', GREY, 'middle', 17, 'bold')
cls = [('AA', 0.1, 0.0017, 250, '#0891b2'), ('A', 0.15, 0.002, 300, A), ('B', 0.3, 0.005, 300, '#d97706'), ('C', 0.6, 0.01, 300, RED)]
for n, a, b, tmax, c in cls:
    s.ln(ox, oy - k * a, ox + gw * tmax / 300, oy - k * (a + b * tmax), c, 3.5)
    dot(s, p100, oy - k * (a + b * 100), c, 5)
lab(s, 468, oy - k * 3.6 + 6, 'C', RED, 'start', 18, 'bold')
lab(s, 468, oy - k * 1.8 + 6, 'B', '#d97706', 'start', 18, 'bold')
lab(s, 468, oy - k * 0.75 + 6, 'A', A, 'start', 18, 'bold')
lab(s, ox + gw * 250 / 300, 440, 'AA', '#0891b2', 'middle', 18, 'bold')
lab(s, 270, 530, 'Process temperature, °C', INK)
lab(s, 40, 80, '± °C', INK, 'middle', 17, 'bold')
s.box(490, 62, 290, 56, ['Tolerance = ± (a + b × |t|)'], A, A2, '#ffffff', 18)
card(s, 490, 136, 290, ['AA: 0.1 + 0.17 = ± 0.27 °C', 'A: 0.15 + 0.20 = ± 0.35 °C', 'B: 0.3 + 0.50 = ± 0.80 °C', 'C: 0.6 + 1.00 = ± 1.60 °C', '*0.30 °C meets A, fails AA'], A2, L, 17, 32, 'At t = 100 °C')
s.box(490, 360, 290, 84, ['Band widens away', 'from 0 °C on both sides'], '#ffffff', A2, size=17)
fig(slug, 'rtd-tolerance-class-formula-graph-infographic',
    'Pt100 class AA, A, B and C allowed error graph with 100 °C values',
    'Diagram by Instrumentation Blog of the IEC 60751 tolerance formula with allowed error at 100 °C of 0.27, 0.35, 0.80 and 1.60 °C for Class AA, A, B and C.',
    'How to Calculate RTD Tolerance Class Limits', s.svg())

# ================= 2. De energize to trip =================
slug = 'de-energize-to-trip-vs-energize-to-trip'
A, A2, L = '#b91c1c', '#7f1d1d', '#fef2f2'

s = S(560, 'Normally energized ESD loop with transmitter, safety PLC, solenoid valve and spring return valve')
s.head('De Energize to Trip ESD Loop: Normally Energized Chain', A2)
circ(s, 80, 160, 32, L, A2); lab(s, 80, 167, 'PT', A2, 'middle', 18, 'bold')
lab(s, 80, 218, 'Pressure', INK); lab(s, 80, 240, 'transmitter', INK)
s.ln(112, 160, 165, 160, A2, 2.5)
s.box(165, 115, 150, 90, ['Safety PLC', 'output on'], L, A2, size=18)
s.ln(315, 160, 405, 160, A2, 2.5); lab(s, 360, 150, '24 V DC', RED, 'middle', 17, 'bold')
s.box(405, 115, 120, 90, ['Solenoid', 'energized'], L, A2, size=18)
s.ar(465, 62, 465, 113, BLUE); lab(s, 455, 82, 'Air supply', BLUE, 'end', 17)
s.pl([(525, 160), (560, 160), (560, 192), (600, 192)], BLUE, 3, False); lab(s, 545, 150, 'Air', BLUE, 'middle', 17, 'bold')
rect(s, 600, 110, 150, 100, '#ffffff', A2, 2.5, 10)
s.ln(600, 178, 750, 178, A2, 2.5)
zz_v(s, 675, 112, 176, A2, 6, 14)
s.ln(675, 210, 675, 288, A2, 4)
s.ln(545, 300, 645, 300, GREY, 8); s.ln(705, 300, 790, 300, GREY, 8)
poly(s, [(645, 283), (645, 317), (675, 300)], '#ffffff', A2)
poly(s, [(705, 283), (705, 317), (675, 300)], '#ffffff', A2)
lab(s, 675, 345, 'Spring return ESD valve', INK, 'middle', 17, 'bold'); lab(s, 675, 368, 'held open', INK)
lab(s, 280, 292, 'Wire break or power loss', RED, 'middle', 17, 'bold')
lab(s, 280, 316, 'vents air: spring closes valve', RED, 'middle', 17)
s.box(25, 395, 365, 140, ['Normal running', '24 V on the coil, air holds', 'the spring compressed,', 'valve held open'], '#ecfdf5', GREEN, size=17)
s.box(410, 395, 365, 140, ['Where it is used', 'ESD valves, burner', 'management, compressor', 'and turbine trips'], L, A2, size=17)
fig(slug, 'de-energize-to-trip-esd-solenoid-valve-loop-diagram',
    'De energize to trip ESD loop with safety PLC, solenoid and spring return valve',
    'Diagram by Instrumentation Blog of a normally energized shutdown loop where 24 V holds the solenoid on and air holds the valve open, so any lost link closes it.',
    'How a Normally Energized Loop Holds the Plant Running', s.svg())

s = S(600, 'Flowchart for choosing de energize to trip or energize to trip for a safety function')
s.head('Choosing the Trip Mode for a Safety Function', A2)
s.box(180, 58, 440, 64, ['1. Start from the hazard', 'HAZOP and LOPA set the safe state'], L, A2, size=17)
s.ar(400, 122, 400, 140)
s.dia(400, 200, 300, 120, ['Spurious action', 'harmful to people', 'or plant?'], '#fff7e6', A2, 17)
s.pl([(250, 200), (190, 200), (190, 278)]); lab(s, 218, 190, 'No', GREEN, 'middle', 17, 'bold')
s.pl([(550, 200), (610, 200), (610, 278)]); lab(s, 582, 190, 'Yes', RED, 'middle', 17, 'bold')
s.box(25, 280, 330, 64, ['No: de energize to trip', 'the default, fail safe'], '#ecfdf5', GREEN, size=17)
s.ar(190, 344, 190, 366)
s.box(25, 368, 330, 64, ['Set sensor failure toward', 'the trip side, NE43 levels'], L, A2, size=17)
s.box(445, 280, 330, 64, ['Yes: energize to trip', 'write down the reason'], '#fff1f2', RED, size=17)
s.ar(610, 344, 610, 364)
s.box(445, 366, 330, 64, ['Line monitoring for', 'open and short circuits'], L, A2, size=17)
s.ar(610, 430, 610, 450)
s.box(445, 452, 330, 64, ['Alarmed, redundant and', 'battery backed supply'], L, A2, size=17)
s.pl([(190, 432), (190, 561), (238, 561)])
s.pl([(610, 516), (610, 561), (562, 561)])
s.box(240, 535, 320, 52, ['Record each trip mode in SRS'], A, A2, '#ffffff', 18)
fig(slug, 'de-energize-to-trip-vs-energize-to-trip-selection-flowchart',
    'De energize to trip vs energize to trip selection flowchart from hazard study to SRS',
    'Diagram by Instrumentation Blog of choosing the trip mode: default to de energize to trip, and use energize to trip only with line monitoring and backed up power.',
    '7 Smart Rules for Choosing the Trip Mode', s.svg())

s = S(600, 'End of line resistor line monitoring circuit with idle and contact closed supervision currents')
s.head('Energize to Trip Line Monitoring: End of Line Resistor', A2)
s.box(25, 90, 150, 240, ['Input card', '24 V supply', 'logic solver'], L, A2, size=18)
s.ln(175, 120, 430, 120, A2, 2.5); s.ln(175, 300, 430, 300, A2, 2.5)
rect(s, 245, 80, 320, 280, 'none', A2, 2, 8, '8 5')
s.ln(300, 120, 300, 165, A2, 2.5); zz_v(s, 300, 165, 255, A, 6, 11); s.ln(300, 255, 300, 300, A2, 2.5)
lab(s, 318, 215, 'Rp 10 kΩ', A, 'start', 17, 'bold')
s.ln(430, 120, 430, 140, A2, 2.5); dot(s, 430, 140, A2, 4); s.ln(430, 140, 452, 172, A2, 3); dot(s, 430, 180, A2, 4)
s.ln(430, 180, 430, 205, A2, 2.5); zz_v(s, 430, 205, 265, A, 4, 11); s.ln(430, 265, 430, 300, A2, 2.5)
lab(s, 456, 166, 'Contact', INK, 'start', 17)
lab(s, 448, 240, 'Rs 4.7 kΩ', A, 'start', 17, 'bold')
dot(s, 300, 120, A2); dot(s, 300, 300, A2)
lab(s, 405, 385, 'Last field device', A2, 'middle', 17, 'bold')
for y, ttl, val, fc, sc in [(80, 'Open wire', 'about 0 mA', '#fff1f2', RED), (156, 'Healthy idle', '2.40 mA', '#ecfdf5', GREEN),
                            (232, 'Contact closed', '7.51 mA', '#fffbeb', '#b45309'), (308, 'Short circuit', 'far above 7.51 mA', '#fff1f2', RED)]:
    s.box(590, y, 190, 64, [ttl, val], fc, sc, size=17)
card(s, 25, 410, 380, ['*I idle = V ÷ Rp', '24 ÷ 10 = 2.40 mA', '*I active = V ÷ (Rp parallel Rs)', '47 ÷ 14.7 = 3.197 kΩ', '24 ÷ 3.197 = 7.51 mA'], A2, L, 17, 30)
s.box(425, 420, 355, 110, ['Rp goes at the last field', 'device, never in the panel,', 'so the whole cable is supervised'], '#ffffff', A2, size=17)
fig(slug, 'de-energize-to-trip-end-of-line-resistor-infographic',
    'End of line resistor circuit with 2.40 mA idle and 7.51 mA active current',
    'Diagram by Instrumentation Blog of line monitoring for an energize to trip loop with a 10 kΩ end of line resistor and 4.7 kΩ series resistor on 24 V.',
    'Line Monitoring With End of Line Resistors', s.svg())

# ================= 3. Intrinsic safety calculation =================
slug = 'intrinsic-safety-calculation'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

s = S(565, 'Intrinsically safe loop with shunt diode barrier, cable and transmitter showing entity parameters')
s.head('Intrinsic Safety Calculation: Barrier, Cable and Device', A2)
rect(s, 400, 52, 390, 288, '#fefce8', '#ca8a04', 1.5, 8)
lab(s, 595, 80, 'Hazardous area, Zone 0 or 1, IIC', '#854d0e', 'middle', 17, 'bold')
lab(s, 40, 75, 'Safe area', INK, 'start', 17, 'bold')
lab(s, 185, 103, 'Shunt diode barrier', A2, 'middle', 18, 'bold')
rect(s, 40, 115, 290, 185, '#ffffff', A2, 2.5, 10)
s.ln(40, 165, 70, 165, INK, 2.5); rect(s, 70, 157, 40, 16, '#e5e7eb', INK, 2, 3); s.ln(110, 165, 140, 165, INK, 2.5)
s.ln(140, 165, 210, 165, INK, 2.5); rect(s, 210, 155, 60, 20, '#ffffff', INK, 2, 2); s.ln(270, 165, 330, 165, INK, 2.5)
lab(s, 90, 148, 'Fuse', INK); lab(s, 240, 146, '300 Ω', INK, 'middle', 17, 'bold')
s.ln(40, 255, 330, 255, INK, 2.5)
s.ln(160, 165, 160, 200, INK, 2.5); poly(s, [(148, 218), (172, 218), (160, 200)], A, A2, 2); s.ln(146, 200, 174, 200, A2, 3)
s.ln(160, 218, 160, 255, INK, 2.5); lab(s, 180, 214, 'Zener', INK, 'start', 17)
dot(s, 160, 165); dot(s, 160, 255)
s.ln(160, 255, 160, 318, INK, 2.5)
s.ln(142, 318, 178, 318, INK, 3); s.ln(148, 326, 172, 326, INK, 3); s.ln(154, 334, 166, 334, INK, 3)
lab(s, 185, 332, 'IS earth', INK, 'start', 17, 'bold')
s.ln(330, 165, 600, 165, A, 3.5); s.ln(330, 255, 600, 255, A, 3.5)
lab(s, 500, 150, 'Cable 300 m', A2, 'middle', 17, 'bold'); lab(s, 500, 282, '200 pF/m and 1 µH/m', A2, 'middle', 17)
s.box(600, 130, 170, 160, ['Transmitter', 'Ex ia IIC'], L, A2, size=18)
card(s, 25, 355, 360, ['Uo 28 V, Io 93 mA', 'Po 0.65 W', 'Co 83 nF, Lo 4.2 mH'], A2, L, 17, 30, 'Barrier output')
card(s, 415, 355, 360, ['Ui 30 V, Ii 100 mA', 'Pi 0.75 W', 'Ci 10 nF, Li 0'], A2, L, 17, 30, 'Field device input')
s.box(25, 502, 750, 48, ['Uo ≤ Ui, Io ≤ Ii, Po ≤ Pi, Ci + Ccable ≤ Co, Li + Lcable ≤ Lo'], A, A2, '#ffffff', 17)
fig(slug, 'intrinsic-safety-calculation-zener-barrier-loop-diagram',
    'Intrinsic safety calculation loop with Zener barrier, 300 m cable and transmitter entity parameters',
    'Diagram by Instrumentation Blog of a 28 V shunt diode barrier feeding a transmitter over 300 m of cable, with barrier outputs compared against device inputs.',
    'Entity Parameters: Uo, Io, Po, Co and Lo', s.svg())

s = S(600, 'Seven step flowchart for checking an intrinsically safe loop including the 1 percent rule')
s.head('Intrinsically Safe Loop Check in 7 Steps', A2)
steps = [['1. Collect certificates', 'IECEx or ATEX, both devices'], ['2. Group, zone, T class', 'from the area drawing'],
         ['3. Compare U, I and P', 'Uo ≤ Ui, Io ≤ Ii, Po ≤ Pi'], ['4. Add the cable', '200 pF/m and 1 µH/m']]
for i, st in enumerate(steps):
    y = 60 + i * 78
    s.box(40, y, 340, 58, st, L, A2, size=17)
    s.ar(210, y + 58, 210, y + 76 if i < 3 else y + 70)
s.dia(210, 432, 300, 120, ['5. Ci and Li both', 'above 1 % of', 'Co and Lo?'], '#fff7e6', A2, 17)
s.ar(360, 432, 428, 432); lab(s, 394, 422, 'Yes', A2, 'middle', 17, 'bold')
s.box(430, 402, 340, 60, ['Yes: halve Co and Lo', '83 to 41.5 nF, 4.2 to 2.1 mH'], L, A2, size=17)
s.ar(210, 492, 210, 518); lab(s, 224, 512, 'No', A2, 'start', 17, 'bold')
s.ar(590, 462, 590, 518)
s.box(200, 520, 400, 58, ['6. Check C and L, 7. Document', 'values on the loop sheet'], A, A2, '#ffffff', 17)
s.box(430, 62, 340, 130, ['Any check fails?', 'Change the barrier or the', 'device, or shorten the cable,', 'then repeat the check'], '#fff1f2', RED, size=17)
s.box(430, 215, 340, 100, ['Zener barriers need a', 'tested IS earth; galvanic', 'isolators do not'], '#ffffff', A2, size=17)
fig(slug, 'intrinsic-safety-calculation-design-steps-flowchart',
    'Intrinsic safety calculation flowchart in 7 steps with the 1 percent rule for Co and Lo',
    'Diagram by Instrumentation Blog of the seven design steps for an intrinsically safe loop, from certificates and U, I, P checks to the 1 percent rule and documentation.',
    'Intrinsic Safety Calculation in 7 Design Steps', s.svg())

s = S(580, 'Solved intrinsically safe loop check table with maximum cable length bars of 365 m and 157 m')
s.head('IS Loop Solved Example: Entity Check and Cable Length', A2)
table(s, 25, 62, [(170, 'Check'), (170, 'Barrier'), (250, 'Device and cable'), (160, 'Result')],
      [('Voltage', 'Uo 28 V', 'Ui 30 V', 'Pass'), ('Current', 'Io 93 mA', 'Ii 100 mA', 'Pass'), ('Power', 'Po 0.65 W', 'Pi 0.75 W', 'Pass'),
       ('Capacitance', 'Co 83 nF', '10 + 60 = 70 nF', 'Pass'), ('Inductance', 'Lo 4.2 mH', '0 + 0.30 = 0.30 mH', 'Pass')], A, A2, L, rh=44)
lab(s, 25, 360, 'Transmitter Ci 10 nF, Li 0: max cable 365 m', INK, 'start', 17, 'bold')
rect(s, 25, 372, 456, 30, A, A2, 1.5, 4)
lab(s, 540, 394, '365 m: 300 m passes', GREEN, 'start', 17, 'bold')
lab(s, 25, 440, 'Device with Li 0.5 mH, Co and Lo halved: max 157 m', INK, 'start', 17, 'bold')
rect(s, 25, 452, 196, 30, RED, '#991b1b', 1.5, 4)
lab(s, 540, 474, '157 m: 300 m fails', RED, 'start', 17, 'bold')
s.ln(400, 368, 400, 408, INK, 2, '6 4'); s.ln(400, 448, 400, 490, INK, 2, '6 4')
lab(s, 400, 510, '300 m route', INK, 'middle', 17, 'bold')
s.box(25, 524, 750, 46, ['Max length by C = (83 minus 10) × 1000 ÷ 200 = 365 m'], L, A2, size=17)
fig(slug, 'intrinsic-safety-calculation-cable-length-infographic',
    'Solved IS loop check with five passes and maximum cable length 365 m and 157 m',
    'Diagram by Instrumentation Blog of the solved 28 V barrier loop: all five entity checks pass, capacitance limits the cable to 365 m, and a 0.5 mH device cuts it to 157 m.',
    'Intrinsic Safety Calculation Solved Example', s.svg())

# ================= 4. Per unit system =================
slug = 'per-unit-system-power-system'
A, A2, L = '#15803d', '#14532d', '#f0fdf4'

s = S(560, 'One line and impedance diagram of a 10 MVA 8 percent transformer fault with per unit values')
s.head('Per Unit Fault Example: 10 MVA Transformer, Z = 8 %', A2)
circ(s, 90, 140, 30, '#ffffff', A2); lab(s, 90, 149, '~', A2, 'middle', 28, 'bold')
s.ln(120, 140, 274, 140, A2, 3)
circ(s, 300, 140, 26, 'none', A2); circ(s, 338, 140, 26, 'none', A2)
s.ln(364, 140, 560, 140, A2, 3)
s.pl([(560, 140), (546, 172), (572, 172), (558, 210)], RED, 3)
lab(s, 90, 198, 'Infinite source', INK); lab(s, 319, 198, '10 MVA, 11 kV, Z 8 %', INK, 'middle', 17, 'bold')
lab(s, 585, 200, 'Bolted fault F', RED, 'start', 17, 'bold')
lab(s, 660, 100, 'System base 100 MVA', A2, 'middle', 17, 'bold')
lab(s, 40, 252, 'Impedance diagram on own base', A2, 'start', 17, 'bold')
circ(s, 90, 300, 28, '#ffffff', A2); lab(s, 90, 306, '1 pu', A2, 'middle', 17, 'bold')
s.ln(118, 300, 200, 300, A2, 3); rect(s, 200, 286, 160, 28, L, A2, 2, 4); s.ln(360, 300, 520, 300, A2, 3)
lab(s, 280, 278, 'Z = 0.08 pu', A2, 'middle', 17, 'bold')
s.ar(390, 300, 500, 300, RED, 3); lab(s, 445, 290, 'I f = 12.5 pu', RED, 'middle', 17, 'bold')
s.pl([(520, 300), (520, 370), (90, 370), (90, 328)], A2, 2.5, False)
lab(s, 305, 362, 'Reference', GREY)
s.box(560, 250, 220, 130, ['Infinite source', 'no source', 'impedance, so the', 'real fault is lower'], '#ffffff', A2, size=17)
card(s, 25, 400, 750, ['*Change of base: 0.08 × (100 ÷ 10) = 0.8 pu on 100 MVA', 'I fault = 1 ÷ 0.08 = 12.5 × rated current on own base',
                       'Rated current = 10 MVA ÷ (√3 × 11 kV) = 524.9 A', '*I fault = 12.5 × 524.9 A ≈ 6.56 kA'], A2, L, 17, 30)
fig(slug, 'per-unit-system-transformer-fault-diagram',
    'Per unit system fault diagram for a 10 MVA 8 percent transformer giving 6.56 kA',
    'Diagram by Instrumentation Blog of a transformer terminal fault in per unit: 0.08 pu becomes 0.8 pu on 100 MVA and the fault current is 12.5 times rated, about 6.56 kA.',
    'Change of Base Formula With Example', s.svg())

s = S(540, 'Flowchart converting cable ohms to per unit impedance and fault current on a 100 MVA 11 kV base')
s.head('Per Unit Impedance Calculation: Ohms to Fault kA', A2)
steps = [['1. Choose the bases', '100 MVA and 11 kV for the zone'], ['2. Base impedance', 'Z base = 11² ÷ 100 = 1.21 Ω'],
         ['3. Per unit impedance', 'cable 0.5 Ω: 0.5 ÷ 1.21 = 0.413 pu'], ['4. Base current', '100 × 1000 ÷ (1.732 × 11) = 5249 A'],
         ['5. Fault current in pu', 'I f = 1 ÷ 0.413 = 2.42 pu'], ['6. Back to amps', '2.42 × 5249 A ≈ 12.7 kA']]
for i, st in enumerate(steps):
    y = 60 + i * 78
    s.box(40, y, 400, 58, st, A if i == 5 else L, A2, '#ffffff' if i == 5 else INK, 17)
    if i < 5: s.ar(240, y + 58, 240, y + 76)
s.box(480, 150, 300, 130, ['Different rating?', 'Z new = Z old ×', '(MVA new ÷ MVA old)', '× (kV old ÷ kV new)²'], '#ffffff', A2, size=17)
s.ln(440, 249, 480, 222, GREY, 2, '5 4')
s.box(480, 330, 300, 120, ['Several elements?', 'Add all pu values on', 'one base, then divide', '1 by the total'], '#ffffff', A2, size=17)
s.ln(440, 405, 480, 390, GREY, 2, '5 4')
fig(slug, 'per-unit-system-impedance-calculation-flowchart',
    'Per unit system impedance calculation flowchart from 0.5 ohm cable to 12.7 kA fault',
    'Diagram by Instrumentation Blog of converting an 11 kV cable of 0.5 Ω to 0.413 pu on a 100 MVA base and finding a fault current of about 12.7 kA.',
    'What Is Per Unit System Impedance and How to Calculate It', s.svg())

s = S(540, 'Range chart of typical per unit impedances for transformers, generators and induction motors')
s.head('Typical Per Unit Impedances of Power System Equipment', A2)
x0, k = 310, 18
for p in range(0, 26, 5):
    x = x0 + p * k
    s.ln(x, 70, x, 385, '#e5e7eb', 1); lab(s, x, 410, f'{p}', INK)
rows = [('Distribution transformer', 4, 6, '#16a34a'), ('Power transformer', 8, 15, A2), ('Generator subtransient', 10, 25, '#0d9488'), ('Induction motor locked rotor', 15, 20, '#65a30d')]
for i, (n, lo, hi, c) in enumerate(rows):
    y = 80 + i * 85
    lab(s, 25, y + 20, n, A2, 'start', 17, 'bold'); lab(s, 25, y + 44, f'{lo} to {hi} % on own rating', GREY, 'start', 17)
    rect(s, x0 + lo * k, y + 4, (hi - lo) * k, 34, c, c, 1, 6)
lab(s, 535, 438, 'Impedance, percent on own rating', INK)
s.box(25, 458, 750, 64, ['8 % on a nameplate = 0.08 pu on its own rating', 'A transformer value of 80 % signals a typing error'], L, A2, size=17)
fig(slug, 'per-unit-system-typical-impedance-chart',
    'Typical per unit impedance ranges for transformers, generators and motors',
    'Diagram by Instrumentation Blog of typical impedances on own rating: distribution transformers 4 to 6 percent, power transformers 8 to 15, generators 10 to 25 and motors 15 to 20.',
    'Typical Per Unit Impedances', s.svg())

# ================= 5. Platinum RTD =================
slug = 'top-5-advantages-of-platinum-rtds'
A, A2, L = '#b45309', '#78350f', '#fffbeb'

s = S(530, 'Platinum RTD probe with connection head, stainless steel sheath, lead wires and element types')
s.head('Platinum RTD Probe Construction and Element Types', A2)
rect(s, 110, 135, 560, 50, '#f3f4f6', GREY, 2, 25)
s.ln(130, 153, 560, 153, A2, 2); s.ln(130, 167, 560, 167, A2, 2)
rect(s, 560, 148, 90, 24, A, A2, 1.5, 4)
rect(s, 25, 105, 110, 110, '#e5e7eb', GREY, 2.5, 10)
lab(s, 605, 90, 'Platinum element', A2, 'middle', 17, 'bold'); s.ln(605, 98, 605, 146, A2, 1.5)
lab(s, 330, 100, 'Lead wires', INK, 'middle', 17, 'bold'); s.ln(330, 108, 330, 151, INK, 1.5)
lab(s, 390, 226, 'Stainless steel sheath', INK, 'middle', 17, 'bold'); s.ln(390, 187, 390, 208, INK, 1.5)
lab(s, 80, 240, 'Connection head', INK, 'middle', 17, 'bold')
for x0, ttl in [(25, 'Wire wound element'), (410, 'Thin film element')]:
    rect(s, x0, 268, 365, 242, L, A2, 2, 12); lab(s, x0 + 182, 298, ttl, A2, 'middle', 19, 'bold')
rect(s, 60, 325, 290, 50, '#f5f5f4', GREY, 2, 25)
for i in range(12): ell(s, 85 + i * 22, 350, 7, 22, A, 2)
lab(s, 207, 420, 'Fine platinum wire coiled', INK); lab(s, 207, 446, 'on a ceramic former, for', INK); lab(s, 207, 472, 'high end laboratory use', INK)
rect(s, 445, 320, 290, 60, '#e7e5e4', GREY, 2, 4)
meander(s, 465, 13, 20, 332, 368, A, 3)
s.ln(705, 332, 770, 332, A2, 2.5); s.ln(735, 368, 770, 368, A2, 2.5); s.ln(465, 368, 465, 374, A, 3)
s.pl([(465, 374), (735, 374), (735, 368)], A, 3, False)
lab(s, 592, 420, 'Thin platinum film on a', INK); lab(s, 592, 446, 'ceramic base, ultra compact', INK); lab(s, 592, 472, 'for tight spaces', INK)
fig(slug, 'platinum-rtd-probe-construction-diagram',
    'Platinum RTD probe construction with sheath, lead wires, wire wound and thin film element',
    'Diagram by Instrumentation Blog of a platinum RTD probe with connection head, lead wires and stainless steel sheath, plus the wire wound and thin film element styles.',
    'Excellent Mechanical Workability', s.svg())

s = S(570, 'Flowchart for choosing a platinum RTD and then a Pt100 or Pt1000 element')
s.head('Platinum RTD Selection: Cost, Pt100 or Pt1000', A2)
s.box(200, 56, 400, 50, ['Selecting a temperature sensor'], L, A2, size=18)
s.ar(400, 106, 400, 120)
s.dia(400, 170, 320, 100, ['Need accuracy and', 'long term stability?'], '#fff7e6', A2, 17)
s.ar(560, 170, 588, 170); lab(s, 574, 160, 'No', GREY, 'middle', 17, 'bold')
s.box(590, 130, 190, 80, ['No: thermocouple', 'or copper RTD,', 'lower cost'], '#ffffff', GREY, size=17)
s.ar(400, 220, 400, 238); lab(s, 414, 234, 'Yes', A2, 'start', 17, 'bold')
s.box(200, 240, 400, 56, ['Platinum RTD: higher cost,', 'less calibration and drift'], L, A2, size=17)
s.ar(400, 296, 400, 312)
s.dia(400, 365, 360, 106, ['Long cable or', '2 wire install?'], '#fff7e6', A2, 17)
s.pl([(220, 365), (140, 365), (140, 440)]); lab(s, 180, 355, 'No', A2, 'middle', 17, 'bold')
s.pl([(580, 365), (660, 365), (660, 440)]); lab(s, 620, 355, 'Yes', A2, 'middle', 17, 'bold')
s.box(25, 442, 330, 110, ['Pt100', '100 Ω at 0 °C, lower signal,', 'needs 3 or 4 wire,', 'cost slightly lower'], L, A2, size=17)
s.box(445, 442, 330, 110, ['Pt1000', '1000 Ω at 0 °C, stronger', 'signal, works with 2 wire,', 'cost slightly higher'], A, A2, '#ffffff', 17)
fig(slug, 'platinum-rtd-pt100-vs-pt1000-selection-flowchart',
    'Platinum RTD selection flowchart weighing cost, then Pt100 or Pt1000 for cable length',
    'Diagram by Instrumentation Blog of choosing a platinum RTD when accuracy and stability justify the cost, then Pt1000 for long cables or 2 wire and Pt100 otherwise.',
    'Are There Any Drawbacks?', s.svg())

s = S(560, 'Pt100 resistance versus temperature curve with resistance ratio 0.385 calculation')
s.head('Pt100 Resistance vs Temperature and Resistance Ratio', A2)
ox, oy, gw, gh = 90, 470, 380, 380
def ppx(t): return ox + (t + 200) / 800 * gw
def ppy(r): return oy - r / 350 * gh
for r in (100, 200, 300): s.ln(ox, ppy(r), ox + gw, ppy(r), '#e5e7eb', 1)
s.ln(ox, oy, ox + gw + 10, oy, GREY, 2.5); s.ln(ox, oy, ox, oy - gh - 10, GREY, 2.5)
for t, tl in [(-200, 'minus 200'), (0, '0'), (200, '200'), (400, '400'), (600, '600')]:
    s.ln(ppx(t), oy, ppx(t), oy + 6, GREY, 2); lab(s, ppx(t), oy + 26, tl, INK)
for r in (0, 100, 200, 300):
    s.ln(ox - 6, ppy(r), ox, ppy(r), GREY, 2); lab(s, ox - 10, ppy(r) + 6, str(r), INK, 'end')
pts = [(-200, 18.52), (0, 100), (100, 138.51), (200, 175.86), (300, 212.05), (400, 247.09), (500, 280.98), (600, 313.71)]
s.pl([(ppx(t), ppy(r)) for t, r in pts], A, 3.5, False)
for t, r in pts: dot(s, ppx(t), ppy(r), A2, 4)
dot(s, ppx(0), ppy(100), RED, 7); dot(s, ppx(100), ppy(138.51), RED, 7)
lab(s, 200, 392, '100 Ω at 0 °C', RED, 'start', 17, 'bold')
lab(s, 250, 338, '138.5 Ω at 100 °C', RED, 'start', 17, 'bold')
lab(s, 280, 530, 'Temperature, °C', INK); lab(s, 60, 80, 'R, Ω', INK, 'middle', 17, 'bold')
card(s, 490, 70, 290, ['(R100 minus R0) ÷ R0', '(138.5 minus 100) ÷ 100', '*= 0.385', '*Average sensitivity', '0.385 Ω per °C'], A2, L, 17, 32, 'Resistance ratio')
s.box(490, 295, 290, 100, ['Typical range', 'minus 200 to 600 °C', 'tolerance down to ± 0.1 °C'], '#ffffff', A2, size=17)
fig(slug, 'platinum-rtd-resistance-vs-temperature-infographic',
    'Pt100 resistance vs temperature curve, 100 Ω at 0 °C and 138.5 Ω at 100 °C',
    'Diagram by Instrumentation Blog of the IEC 60751 Pt100 curve with the resistance ratio (138.5 minus 100) divided by 100 giving 0.385, about 0.385 Ω per °C.',
    'RTD resistance ratio', s.svg())

# ================= 6. Insertion vs full bore =================
slug = 'insertion-vs-full-bore-flow-meter'
A, A2, L = '#1d4ed8', '#1e3a8a', '#eff6ff'
TEAL = '#0d9488'

def profile(s, x, yc, half, c):
    for dy in (-34, -17, 0, 17, 34):
        Lh = 95 * (1 - (dy / (half + 4)) ** 2)
        s.ar(x, yc + dy, x + Lh, yc + dy, c, 2.5)
    s.pl([(x + 95 * (1 - ((y - yc) / (half + 4)) ** 2), y) for y in range(yc - half + 2, yc + half - 1, 4)], c, 2, False)
    s.ln(x, yc - half, x, yc + half, c, 2)

s = S(560, 'Insertion flow meter with hot tap probe compared with full bore flow meter spool piece')
s.head('Insertion vs Full Bore Flow Meter Construction', A2)
lab(s, 40, 72, 'Insertion flow meter', A2, 'start', 19, 'bold')
rect(s, 40, 140, 720, 100, '#f8fafc', '#f8fafc', 0, 0)
s.ln(40, 140, 760, 140, GREY, 5); s.ln(40, 240, 760, 240, GREY, 5)
rect(s, 382, 118, 36, 22, '#e5e7eb', GREY, 2, 2)
valve_v(s, 400, 100, A2)
rect(s, 394, 74, 12, 116, A2, A2, 1, 2)
rect(s, 372, 48, 56, 26, '#ffffff', A2, 2, 6)
circ(s, 400, 190, 9, A, A2, 2)
profile(s, 110, 190, 48, A)
lab(s, 440, 96, 'Hot tap fitting with', INK, 'start', 17); lab(s, 440, 118, 'isolation valve', INK, 'start', 17)
lab(s, 520, 182, 'Tip at the centerline', A2, 'start', 17, 'bold'); lab(s, 520, 206, 'reads one point velocity', A2, 'start', 17)
lab(s, 40, 305, 'Full bore flow meter', A2, 'start', 19, 'bold')
rect(s, 40, 360, 720, 100, '#f8fafc', '#f8fafc', 0, 0)
s.ln(40, 360, 296, 360, GREY, 5); s.ln(40, 460, 296, 460, GREY, 5); s.ln(504, 360, 760, 360, GREY, 5); s.ln(504, 460, 760, 460, GREY, 5)
rect(s, 310, 346, 180, 128, L, A2, 2.5, 6)
rect(s, 296, 334, 14, 152, '#cbd5e1', GREY, 2, 2); rect(s, 490, 334, 14, 152, '#cbd5e1', GREY, 2, 2)
rect(s, 394, 318, 12, 28, A2, A2, 1, 1); rect(s, 362, 292, 76, 28, '#ffffff', A2, 2, 6)
lab(s, 400, 405, 'All fluid', A2, 'middle', 17, 'bold'); lab(s, 400, 429, 'passes', A2, 'middle', 17, 'bold')
profile(s, 110, 410, 48, TEAL)
lab(s, 520, 402, 'Measures the whole', TEAL, 'start', 17, 'bold'); lab(s, 520, 426, 'velocity profile', TEAL, 'start', 17)
lab(s, 400, 510, 'Flanged spool piece replaces a section of pipe', INK)
lab(s, 400, 536, 'Hot tap needs no shutdown; a spool needs a pipe break', INK)
fig(slug, 'full-bore-flow-meter-vs-insertion-flow-meter-diagram',
    'Full bore flow meter spool piece vs insertion flow meter hot tap probe diagram',
    'Diagram by Instrumentation Blog of an insertion probe hot tapped to the pipe centerline beside a flanged full bore meter that measures the whole velocity profile.',
    'Insertion Flow Meter vs Full Bore Flow Meter: What Each One Is', s.svg())

s = S(550, 'Selection flowchart for insertion or full bore flow meter by custody transfer, accuracy, fluid and pipe size')
s.head('Insertion or Full Bore Flow Meter Selection Flow', A2)
s.dia(230, 110, 300, 110, ['Custody', 'transfer?'], '#fff7e6', A2, 18)
s.ar(380, 110, 468, 110); lab(s, 424, 100, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(470, 70, 300, 200, ['Full bore meter', '0.2 to 0.5 % of reading', 'traceable calibration', 'lined mag handles slurry'], '#ecfdf5', GREEN, size=17)
s.ar(230, 165, 230, 188); lab(s, 244, 182, 'No', GREY, 'start', 17, 'bold')
s.dia(230, 245, 300, 110, ['Better than 1 %', 'accuracy or', 'dirty fluid?'], '#fff7e6', A2, 17)
s.ar(380, 245, 468, 245); lab(s, 424, 235, 'Yes', GREEN, 'middle', 17, 'bold')
s.ar(230, 300, 230, 323); lab(s, 244, 318, 'No', GREY, 'start', 17, 'bold')
s.dia(230, 380, 300, 110, ['Pipe 300 mm or', 'more and no', 'shutdown?'], '#fff7e6', A2, 17)
s.ar(380, 380, 468, 380); lab(s, 424, 370, 'Yes', A, 'middle', 17, 'bold')
s.box(470, 330, 300, 100, ['Insertion meter', 'hot tap, 1 to 3 % for a', 'single point probe'], L, A2, size=17)
s.ar(230, 435, 230, 463); lab(s, 244, 456, 'No', GREY, 'start', 17, 'bold')
s.box(80, 465, 300, 64, ['No: full bore meter', 'sized for the pipe'], '#ecfdf5', GREEN, size=17)
s.box(470, 450, 300, 80, ['Insertion: give straight', 'run so the profile factor', 'stays valid'], '#ffffff', A2, size=17)
fig(slug, 'full-bore-flow-meter-selection-flowchart',
    'Full bore flow meter or insertion meter selection flowchart by accuracy and pipe size',
    'Diagram by Instrumentation Blog of choosing a meter type: custody transfer, accuracy better than 1 percent or dirty fluid need full bore, large live pipes suit insertion.',
    'When to Choose Each Type in Practice', s.svg())

s = S(580, 'Comparison chart of insertion and full bore flow meters by pipe size, accuracy, shutdown, cost and pressure loss')
s.head('Insertion vs Full Bore Flow Meter Comparison', A2)
lab(s, 25, 80, 'Best pipe size, mm', A2, 'start', 19, 'bold')
rect(s, 312, 95, 448, 30, A, A, 1, 4); lab(s, 536, 116, '200 mm and above', '#ffffff', 'middle', 17, 'bold'); lab(s, 190, 116, 'Insertion', INK, 'end', 17, 'bold')
rect(s, 208, 135, 328, 30, TEAL, TEAL, 1, 4); lab(s, 372, 156, '15 to 600 mm', '#ffffff', 'middle', 17, 'bold'); lab(s, 190, 156, 'Full bore', INK, 'end', 17, 'bold')
for v in range(0, 1001, 200):
    x = 200 + v * 0.56; s.ln(x, 170, x, 176, GREY, 2); lab(s, x, 196, str(v), INK)
lab(s, 25, 235, 'Typical accuracy, % of reading', A2, 'start', 19, 'bold')
rect(s, 360, 250, 320, 30, A, A, 1, 4); lab(s, 520, 271, '1 to 3 %', '#ffffff', 'middle', 17, 'bold'); lab(s, 190, 271, 'Insertion', INK, 'end', 17, 'bold')
rect(s, 232, 290, 48, 30, TEAL, TEAL, 1, 4); lab(s, 290, 311, '0.2 to 0.5 %', TEAL, 'start', 17, 'bold'); lab(s, 190, 311, 'Full bore', INK, 'end', 17, 'bold')
for v in range(4):
    x = 200 + v * 160; s.ln(x, 325, x, 331, GREY, 2); lab(s, x, 350, f'{v} %', INK)
table(s, 25, 365, [(220, 'Factor'), (265, 'Insertion'), (265, 'Full bore')],
      [('Shutdown to install', 'No, hot tap', 'Yes, pipe break'), ('Installation cost', 'Low', 'High'),
       ('Pressure loss', 'Negligible', 'Zero to high'), ('Custody transfer', 'Not accepted', 'Accepted')], A, A2, L, rh=40)
fig(slug, 'full-bore-flow-meter-comparison-infographic',
    'Full bore flow meter vs insertion meter comparison of pipe size, accuracy and cost',
    'Diagram by Instrumentation Blog comparing insertion and full bore meters: pipe size ranges, 1 to 3 against 0.2 to 0.5 percent accuracy, shutdown, cost, pressure loss and custody transfer.',
    'Key Factors That Drive the Selection', s.svg())

# ================= 7. LDR =================
slug = 'ldr-light-dependent-resistor-working-principle'
A, A2, L = '#be185d', '#831843', '#fdf2f8'
CDS = '#f59e0b'

s = S(540, 'Light dependent resistor construction with zig zag cadmium sulfide track, metal contacts and leads')
s.head('Light Dependent Resistor Construction', A2)
circ(s, 230, 270, 180, '#f5f5f4', GREY, 2.5)
circ(s, 230, 270, 186, 'none', '#60a5fa', 3, '8 5')
rows = [170, 210, 250, 290, 330]
pts = []
for i, y in enumerate(rows):
    pts += [(130, y), (330, y)] if i % 2 == 0 else [(330, y), (130, y)]
s.pl(pts, CDS, 14, False)
rect(s, 100, 156, 30, 28, '#6b7280', GREY, 1.5, 3); rect(s, 330, 316, 30, 28, '#6b7280', GREY, 1.5, 3)
s.ln(190, 456, 190, 528, GREY, 3); s.ln(270, 456, 270, 528, GREY, 3)
for x1, y1, x2, y2 in [(40, 70, 105, 135), (95, 58, 150, 118), (150, 50, 195, 105)]:
    s.ar(x1, y1, x2, y2, '#ca8a04', 3)
lab(s, 38, 120, 'Light', '#ca8a04', 'middle', 17, 'bold')
for y, t, px, py in [(140, 'Zig zag CdS track', 334, 170), (215, 'Metal contact at each end', 362, 322),
                     (290, 'Clear protective coating', 414, 300), (365, 'Ceramic base', 334, 388), (470, 'Two leads, no polarity', 275, 482)]:
    lab(s, 470, y, t, A2, 'start', 17, 'bold'); s.ln(462, y - 6, px, py, A2, 1.5)
fig(slug, 'light-dependent-resistor-construction-diagram',
    'Light dependent resistor construction with zig zag CdS track and metal contacts',
    'Diagram by Instrumentation Blog of an LDR with a zig zag cadmium sulfide track between two metal contacts on a ceramic base, under a clear protective coating.',
    'How Light Dependent Resistors Are Made', s.svg())

s = S(585, 'Flowchart for testing an LDR with a multimeter in light and darkness')
s.head('How to Test an LDR With a Multimeter', A2)
steps = [['1. Multimeter on ohms', 'digital or analog meter'], ['2. Probes on either leg', 'no polarity to worry about'],
         ['3. Shine a torch on it', 'note the reading'], ['4. Cover it in darkness', 'note the new reading']]
for i, st in enumerate(steps):
    y = 60 + i * 80
    s.box(40, y, 360, 58, st, L, A2, size=17)
    s.ar(220, y + 58, 220, y + 78 if i < 3 else y + 70)
s.dia(220, 430, 320, 116, ['Low in light,', 'high in dark?'], '#fff7e6', A2, 18)
s.ar(380, 430, 468, 430); lab(s, 424, 420, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(470, 398, 310, 64, ['Yes: LDR is working', 'large resistance swing'], '#ecfdf5', GREEN, size=17)
s.ar(220, 488, 220, 508); lab(s, 234, 502, 'No', RED, 'start', 17, 'bold')
s.box(40, 510, 360, 58, ['No: faulty LDR', 'little change, replace it'], '#fff1f2', RED, size=17)
card(s, 440, 62, 340, ['*Bright light', 'as low as 100 Ω', '*Darkness', 'hundreds of kΩ to MΩ', '*Light to dark', 'settles in up to about 1 s'], A2, L, 17, 30, 'Typical readings')
fig(slug, 'light-dependent-resistor-testing-flowchart',
    'Light dependent resistor test flowchart with multimeter readings in light and dark',
    'Diagram by Instrumentation Blog of testing an LDR: set ohms, connect either way, read under a torch and in darkness, then compare a low and a high reading.',
    'How to Test an LDR', s.svg())

s = S(550, 'LDR voltage divider circuit with 10 kilohm fixed resistor and output in bright and dark conditions')
s.head('LDR Voltage Divider Circuit With Worked Example', A2)
lab(s, 150, 70, '+5 V', A2, 'middle', 18, 'bold')
s.ln(110, 80, 190, 80, INK, 3); s.ln(150, 80, 150, 128, INK, 2.5)
circ(s, 150, 170, 42, '#ffffff', A2, 2.5)
zz_v(s, 150, 128, 212, A, 6, 10)
s.ar(70, 105, 110, 138, '#ca8a04', 2.5); s.ar(60, 140, 102, 166, '#ca8a04', 2.5)
lab(s, 205, 166, 'LDR', A2, 'start', 18, 'bold')
s.ln(150, 212, 150, 300, INK, 2.5)
dot(s, 150, 260, INK, 6); s.ar(150, 260, 282, 260, A2, 2.5)
lab(s, 292, 266, 'Vout to ADC', A2, 'start', 17, 'bold')
zz_v(s, 150, 300, 400, INK, 6, 10); lab(s, 175, 355, '10 kΩ fixed', INK, 'start', 17, 'bold')
s.ln(150, 400, 150, 440, INK, 2.5)
s.ln(125, 440, 175, 440, INK, 3); s.ln(135, 450, 165, 450, INK, 3); s.ln(145, 460, 155, 460, INK, 3)
card(s, 430, 62, 350, ['Vout = 5 × 10 ÷ (1 + 10)', '*about 4.5 V'], A2, '#fefce8', 18, 34, 'Bright: LDR 1 kΩ')
card(s, 430, 192, 350, ['Vout = 5 × 10 ÷ (1000 + 10)', '*about 0.05 V'], A2, '#eef2ff', 18, 34, 'Dark: LDR 1 MΩ')
s.box(430, 325, 350, 90, ['Swap the two parts', 'to make the output', 'rise in darkness'], '#ffffff', A2, size=17)
s.box(25, 475, 755, 56, ['Vout = Vin × R fixed ÷ (R LDR + R fixed)'], A, A2, '#ffffff', 19)
fig(slug, 'light-dependent-resistor-voltage-divider-infographic',
    'Light dependent resistor voltage divider giving 4.5 V in bright light and 0.05 V in dark',
    'Diagram by Instrumentation Blog of an LDR divider on 5 V with a 10 kΩ resistor to ground: 1 kΩ in bright light gives about 4.5 V and 1 MΩ in darkness about 0.05 V.',
    'Wiring an LDR: The Voltage Divider Circuit', s.svg())

# ================= 8. HAZOP study =================
slug = 'hazop-study-explained'
A, A2, L = '#0369a1', '#0c4a6e', '#f0f9ff'

s = S(580, 'HAZOP study nodes on a storage vessel and reactor feed line with two example deviations')
s.head('HAZOP Study Nodes and Deviations on a Feed System', A2)
rect(s, 55, 85, 200, 325, 'none', A, 2, 10, '8 5'); lab(s, 155, 75, 'Node 2: storage vessel', A2, 'middle', 17, 'bold')
rect(s, 268, 295, 332, 125, 'none', A, 2, 10, '8 5'); lab(s, 434, 444, 'Node 1: feed line into reactor', A2, 'middle', 17, 'bold')
rect(s, 70, 130, 120, 200, L, A2, 2.5, 28); lab(s, 130, 236, 'Vessel', A2, 'middle', 18, 'bold')
s.ar(12, 180, 70, 180); lab(s, 10, 166, 'Feed', INK, 'start', 17)
s.ln(130, 130, 130, 112, INK, 2.5); poly(s, [(120, 112), (140, 112), (130, 96)], '#ffffff', RED, 2); lab(s, 146, 108, 'PSV', RED, 'start', 17, 'bold')
circ(s, 218, 170, 22, '#ffffff', A2, 2); lab(s, 218, 176, 'PT', A2, 'middle', 17, 'bold'); s.ln(190, 170, 196, 170, A2, 2)
lab(s, 218, 214, 'PAH', RED, 'middle', 17, 'bold')
s.pl([(130, 330), (130, 380), (274, 380)], INK, 3, False)
poly(s, [(185, 368), (185, 392), (200, 380)], '#ffffff', INK, 2); poly(s, [(215, 368), (215, 392), (200, 380)], '#ffffff', INK, 2)
circ(s, 300, 380, 26, '#ffffff', A2, 2.5); lab(s, 300, 386, 'P', A2, 'middle', 18, 'bold')
s.ln(326, 380, 600, 380, INK, 3); s.ar(570, 380, 618, 380, INK, 3)
circ(s, 460, 330, 22, '#ffffff', A2, 2); lab(s, 460, 336, 'FT', A2, 'middle', 17, 'bold'); s.ln(460, 352, 460, 380, A2, 2)
lab(s, 488, 322, 'FAL', RED, 'start', 17, 'bold')
s.pl([(438, 330), (300, 330), (300, 352)], RED, 2, True, '6 4'); lab(s, 370, 322, 'Interlock', RED, 'middle', 17)
rect(s, 620, 190, 130, 240, L, A2, 2.5, 28); lab(s, 685, 316, 'Reactor', A2, 'middle', 18, 'bold')
s.box(25, 462, 365, 104, ['No + Flow = No Flow', 'Cause: pump fails, line blocked', 'Safeguard: low flow alarm', 'and pump interlock'], L, A2, size=17)
s.box(410, 462, 365, 104, ['More + Pressure = More Pressure', 'Cause: outlet valve fails closed', 'Safeguard: PSV and high', 'pressure alarm'], '#fff1f2', RED, size=17)
fig(slug, 'hazop-study-node-deviation-diagram',
    'HAZOP study node diagram with No Flow and More Pressure deviations and safeguards',
    'Diagram by Instrumentation Blog of two HAZOP nodes, a reactor feed line and a storage vessel, with causes and safeguards for No Flow and More Pressure.',
    'How a Node Turns Into a Deviation', s.svg())

s = S(580, 'HAZOP study procedure flowchart from scope and nodes to guide words, causes, safeguards and documents')
s.head('HAZOP Study Procedure Step by Step', A2)
left = [['1. Define scope', 'record the design intent'], ['2. Split into nodes', 'pipe runs and vessels'],
        ['3. List parameters', 'flow, pressure, temperature'], ['4. Guide word + parameter', 'gives one deviation']]
for i, st in enumerate(left):
    y = 60 + i * 90
    s.box(40, y, 340, 58, st, L, A2, size=17)
    if i < 3: s.ar(210, y + 58, 210, y + 88)
s.pl([(380, 345), (410, 345), (410, 90), (438, 90)])
right = [['5. Record causes', 'realistic ones only'], ['6. Trace consequences', 'to worst credible outcome'], ['7. Check safeguards', 'raise recommendations']]
for i, st in enumerate(right):
    y = 60 + i * 90
    s.box(440, y, 340, 58, st, L, A2, size=17)
    s.ar(610, y + 58, 610, y + 88 if i < 2 else y + 86)
s.dia(610, 380, 300, 104, ['More guide', 'words or nodes?'], '#fff7e6', A2, 17)
s.ar(460, 375, 382, 375); lab(s, 421, 398, 'Yes', A2, 'start', 17, 'bold')
s.ar(610, 432, 610, 478); lab(s, 624, 460, 'No', A2, 'start', 17, 'bold')
s.box(440, 480, 340, 80, ['8. Document', 'node register, worksheets,', 'action and assumptions'], A, A2, '#ffffff', 17)
s.box(40, 440, 340, 120, ['HAZOP team, 3 to 8 people', 'facilitator, scribe, process,', 'operations, maintenance and', 'control systems'], '#ffffff', A2, size=17)
fig(slug, 'hazop-study-procedure-flowchart',
    'HAZOP study procedure flowchart with nodes, guide words, causes and safeguards',
    'Diagram by Instrumentation Blog of the eight step HAZOP procedure, looping through every guide word and node before documenting registers and actions.',
    'The HAZOP Study Procedure Step by Step', s.svg())

s = S(530, 'Seven HAZOP guide words with meaning and example deviation for each')
s.head('Seven HAZOP Guide Words With Example Deviations', A2)
s.box(150, 56, 500, 50, ['Deviation = Guide Word + Parameter'], A, A2, '#ffffff', 20)
words = [('No', 'Complete absence of function', 'Example: No Flow'), ('More', 'Quantitative increase', 'Example: More Pressure'),
         ('Less', 'Quantitative decrease', 'Example: Less Temperature'), ('As Well As', 'Something extra occurs too', 'Example: Contaminant Present'),
         ('Part Of', 'Only part of intent achieved', 'Example: Composition Missing'), ('Reverse', 'Opposite action or direction', 'Example: Reverse Flow'),
         ('Other Than', 'Something entirely different', 'Example: Other Than Design Fluid'), ('Parameters', 'flow, pressure, temperature,', 'level and composition')]
for i, (w, m, e) in enumerate(words):
    x = 25 + (i % 2) * 385; y = 122 + (i // 2) * 100
    if i == 7: s.box(x, y, 365, 90, [w, m, e], A2, A2, '#ffffff', 17)
    else: s.box(x, y, 365, 90, [w, m, e], L if (i // 2 + i % 2) % 2 == 0 else '#ffffff', A2, size=17)
fig(slug, 'hazop-study-guide-words-infographic',
    'HAZOP study seven guide words No, More, Less, Reverse with example deviations',
    'Diagram by Instrumentation Blog of the seven HAZOP guide words with the meaning of each and an example deviation, applied to flow, pressure, temperature, level and composition.',
    'The Seven Guide Words That Drive Every HAZOP', s.svg())

main()
