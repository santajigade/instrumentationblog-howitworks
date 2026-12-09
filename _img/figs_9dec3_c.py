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

def cap_v(s, x, y1, y2, c=INK, pw=44, lab_c=None):
    m = (y1 + y2) / 2
    s.ln(x, y1, x, m - 7, c); s.ln(x, m + 7, x, y2, c)
    s.ln(x - pw / 2, m - 7, x + pw / 2, m - 7, lab_c or c, 4); s.ln(x - pw / 2, m + 7, x + pw / 2, m + 7, lab_c or c, 4)
def gnd(s, x, y, c=INK):
    s.ln(x - 18, y, x + 18, y, c, 3); s.ln(x - 11, y + 7, x + 11, y + 7, c, 3); s.ln(x - 4, y + 14, x + 4, y + 14, c, 3)
def opamp(s, x, y, c, fill):
    poly(s, [(x, y - 45), (x, y + 45), (x + 90, y)], fill, c)
    lab(s, x + 32, y + 7, '×1', c, 'middle', 18, 'bold')
def rtext(s, x, y, t, c=INK, size=17, w='bold'):
    s.raw(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{w}" text-anchor="middle" transform="rotate(-90 {x} {y})">{t}</text>')

# ================= 1. VFD bearing currents =================
slug = 'vfd-motor-bearing-currents'
A, A2, L = '#b45309', '#7c2d12', '#fff7ed'

s = S(540, 'Bearing currents path from VFD common mode voltage through motor stray capacitances to the shaft and bearings')
s.head('VFD Bearing Currents: Capacitive Path to the Shaft', A2)
s.box(30, 60, 200, 100, ['VFD inverter', 'Vcm steps at the', 'carrier frequency'], L, A2, size=17)
s.ar(230, 85, 340, 85, A2); lab(s, 285, 76, 'cable', GREY)
s.box(340, 60, 160, 50, ['Stator winding'], L, A2, size=18)
s.box(600, 60, 180, 100, ['400 V drive', 'Vcm peak', 'about 270 V'], '#ffffff', A2, size=17)
cap_v(s, 420, 110, 270, INK)
lab(s, 450, 186, 'Cwr 100 pF', A2, 'start', 18, 'bold'); lab(s, 450, 210, 'winding to rotor', INK, 'start')
s.ln(330, 270, 530, 270, A2, 4); dot(s, 420, 270, A2, 6)
lab(s, 318, 262, 'Rotor and', A2, 'end', 18, 'bold'); lab(s, 318, 284, 'shaft, Vshaft', A2, 'end', 17, 'bold')
cap_v(s, 330, 270, 420, INK)
lab(s, 305, 340, 'Crf 1800 pF', INK, 'end', 18, 'bold'); lab(s, 305, 364, 'rotor to frame', INK, 'end')
cap_v(s, 530, 270, 420, INK, lab_c=RED)
lab(s, 562, 336, 'Cb 100 pF', RED, 'start', 18, 'bold'); lab(s, 562, 360, 'bearing grease film', INK, 'start')
lab(s, 562, 382, 'arcs when it breaks', RED, 'start')
s.ln(330, 420, 530, 420, INK, 3); s.ln(430, 420, 430, 440, INK, 3); gnd(s, 430, 440)
lab(s, 430, 482, 'Grounded motor frame', INK, 'middle', 18, 'bold')
lab(s, 400, 520, 'Discharge path: shaft, bearing balls and races, then frame to earth', A2, 'middle', 17)
fig(slug, 'bearing-currents-common-mode-voltage-path-diagram',
    'VFD bearing currents path from common mode voltage through Cwr, Crf and bearing capacitance',
    'Diagram by Instrumentation Blog of how inverter common mode voltage couples through winding to rotor capacitance onto the shaft and discharges through the bearing grease film to the frame.',
    'How Common Mode Voltage Reaches the Shaft', s.svg())

s = S(600, 'Flowchart to choose a bearing current fix by motor size and bonding condition for VFD fed motors')
s.head('Bearing Current Protection by Motor Size Flowchart', A2)
s.box(120, 55, 200, 46, ['VFD fed motor'], L, A2, size=18)
s.ar(220, 101, 220, 113, A2)
for cy, q, yes in [(165, ['Poor HF', 'bonding?'], ['Rotor ground current', 'HF bonding straps, symmetrical', 'cable, common mode choke']),
                   (295, ['Below', '55 kW?'], ['Capacitive EDM discharge', 'Shaft grounding ring and', 'shielded motor cable']),
                   (425, ['Above', '100 kW?'], ['Circulating HF current', 'Insulated NDE bearing plus', 'grounding ring on DE'])]:
    s.dia(220, cy, 240, 100, q, '#ffffff', A2, 18)
    s.ar(340, cy, 418, cy, A2); lab(s, 379, cy - 10, 'Yes', GREEN, 'middle', 17, 'bold')
    s.box(420, cy - 45, 360, 90, yes, L, A2, size=18)
for y in (215, 345):
    s.ar(220, y, 220, y + 30, A2); lab(s, 232, y + 22, 'No', RED, 'start', 17, 'bold')
s.ar(220, 475, 220, 503, A2); lab(s, 232, 497, 'No', RED, 'start', 17, 'bold')
s.box(60, 505, 320, 84, ['55 to 100 kW', 'Grounding ring, HF bonding,', 'consider hybrid bearings'], '#ffffff', A2, size=18)
s.box(420, 505, 360, 84, ['Never insulate both bearings', 'without a grounding ring:', 'give the shaft one path'], '#fff1f2', RED, size=17)
fig(slug, 'bearing-currents-fix-by-motor-size-flowchart',
    'Flowchart choosing bearing current protection for VFD motors by size and HF bonding',
    'Diagram by Instrumentation Blog of a selection flow for bearing current protection: HF bonding fixes, grounding rings below 55 kW and insulated NDE bearings above 100 kW.',
    'Choosing a Solution by Motor Size', s.svg())

s = S(520, 'Shaft voltage worked example from bearing voltage ratio for a 400 V and a 690 V VFD compared with the damage range')
s.head('Shaft Voltage Formula: Bearing Currents Example', A2)
card(s, 30, 62, 380, ['Vdc = 1.35 × 400 = 540 V', 'Vcm peak = 540 ÷ 2 = 270 V', 'BVR = 100 ÷ 2000 = 5 %', '*Vshaft = 0.05 × 270 = 13.5 V'], A2, L, 18, 34, 'Worked example, 400 V supply')
s.box(30, 290, 380, 96, ['BVR = Cwr ÷ (Cwr + Crf + Cb)', 'Cwr 100 pF, Crf 1800 pF,', 'Cb 100 pF'], '#ffffff', A2, size=18)
s.box(30, 402, 380, 96, ['Clarage FE 4000', 'Damage likely at 20 to 30 V,', 'failures after 3 to 12 months'], '#fff1f2', RED, size=18)
ox, oy = 490, 450
rect(s, ox, oy - 300, 290, 100, '#fee2e2', '#fee2e2', 0)
lab(s, ox + 145, oy - 270, 'Damage range 20 to 30 V', RED, 'middle', 17, 'bold')
s.ln(ox, oy, ox + 290, oy, GREY, 2.5); s.ln(ox, oy, ox, oy - 310, GREY, 2.5)
for v in (0, 10, 20, 30):
    s.ln(ox - 6, oy - v * 10, ox, oy - v * 10, GREY, 2); lab(s, ox - 10, oy - v * 10 + 6, str(v), INK, 'end')
for x, v, t in [(530, 13.5, '13.5 V'), (660, 23.3, 'about 23 V')]:
    rect(s, x, oy - v * 10, 80, v * 10, A, A2, 2, 0)
    lab(s, x + 40, oy - v * 10 - 8, t, A2, 'middle', 17, 'bold')
lab(s, 570, oy + 26, '400 V', INK); lab(s, 700, oy + 26, '690 V', INK)
lab(s, ox, 128, 'Shaft voltage, V', INK, 'start', 17, 'bold')
lab(s, 635, oy + 54, 'Supply voltage, BVR 5 %', INK, 'middle', 17)
fig(slug, 'bearing-currents-shaft-voltage-formula-infographic',
    'Shaft voltage formula example, 13.5 V at 400 V, about 23 V at 690 V',
    'Diagram by Instrumentation Blog of the shaft voltage estimate from bearing voltage ratio: 540 V DC bus, 270 V common mode peak and 5 percent BVR give 13.5 V.',
    'Bearing Voltage Ratio and Shaft Voltage Formula', s.svg())

# ================= 2. Sample and hold =================
slug = 'sample-and-hold-circuit'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'

s = S(470, 'Sample and hold circuit diagram with input buffer, analog switch, hold capacitor, output buffer and ADC')
s.head('Sample and Hold Circuit Diagram', A2)
lab(s, 40, 206, 'Vin', A2, 'start', 18, 'bold'); s.ln(80, 200, 130, 200, INK)
opamp(s, 130, 200, A2, L); lab(s, 175, 275, 'Input buffer', INK)
s.ln(220, 200, 290, 200, INK); dot(s, 290, 200); dot(s, 360, 200); s.ln(290, 200, 352, 174, A2, 3)
lab(s, 325, 140, 'Analog switch', A2, 'middle', 17, 'bold'); lab(s, 325, 162, 'JFET or MOSFET', INK)
s.ln(360, 200, 480, 200, INK); dot(s, 420, 200, A2, 6)
cap_v(s, 420, 200, 320, INK, 50, A2); gnd(s, 420, 320)
lab(s, 386, 256, 'Hold C', A2, 'end', 18, 'bold'); lab(s, 386, 280, '1 nF', INK, 'end')
opamp(s, 480, 200, A2, L); lab(s, 515, 275, 'Output buffer', INK)
s.ar(570, 200, 628, 200, INK)
s.box(630, 160, 140, 80, ['ADC', 'SAR, 12 bit'], L, A2, size=18)
s.box(220, 335, 150, 60, ['Hold command', 'clean clock'], '#ffffff', A2, size=17)
s.ar(325, 335, 325, 196, A2, 2.5, '6 5')
lab(s, 400, 432, 'Track: switch closed, capacitor follows the input.', INK, 'middle', 17)
lab(s, 400, 458, 'Hold: switch open, capacitor keeps the last voltage.', INK, 'middle', 17)
fig(slug, 'sample-and-hold-circuit-diagram-switch-capacitor',
    'Sample and hold circuit diagram with buffers, analog switch, hold capacitor and ADC',
    'Diagram by Instrumentation Blog of a sample and hold circuit: input buffer, JFET or MOSFET switch, hold capacitor, output buffer and the ADC it feeds.',
    'What Is a Sample and Hold Circuit?', s.svg())

s = S(510, 'Sample and hold operation flowchart: track, hold command, aperture delay, settling, conversion and reacquire')
s.head('Sample and Hold Operation Cycle Flowchart', A2)
B = [(30, 70, ['1 Track mode', 'Switch closed, C', 'follows the input']),
     (290, 70, ['2 Hold command', 'Logic edge opens', 'the switch']),
     (550, 70, ['3 Aperture delay', 'Switch takes a short,', 'varying time to open']),
     (550, 230, ['4 Hold settling', 'Output settles after', 'switch transient']),
     (290, 230, ['5 Conversion', 'ADC measures the', 'steady held voltage']),
     (30, 230, ['6 Reacquire', 'Switch closes, C', 'catches up to input'])]
for i, (x, y, t) in enumerate(B):
    s.box(x, y, 220, 90, t, L if i in (0, 5) else '#ffffff', A2, size=17)
s.ar(250, 115, 288, 115, A2); s.ar(510, 115, 548, 115, A2); s.ar(660, 160, 660, 228, A2)
s.ar(550, 275, 512, 275, A2); s.ar(290, 275, 252, 275, A2); s.ar(140, 230, 140, 162, A2)
s.box(30, 370, 360, 116, ['Track phase', 'LF398 acquisition: about', '4 µs to 0.1 % with 1000 pF'], L, A2, size=17)
s.box(410, 370, 360, 116, ['Hold phase', 'Droop, hold step and', 'feedthrough cause errors'], '#fff1f2', RED, size=17)
fig(slug, 'sample-and-hold-track-hold-cycle-flowchart',
    'Sample and hold track and hold cycle flowchart from hold command to reacquire',
    'Diagram by Instrumentation Blog of the six step track and hold cycle: track, hold command, aperture delay, hold settling, ADC conversion and reacquire.',
    'How the Circuit Works, Step by Step', s.svg())

s = S(540, 'Sample and hold acquisition time and droop worked example with RC charging curve for a 12 bit ADC')
s.head('Sample and Hold Acquisition Time and Droop Example', A2)
ox, oy, gw, gh = 70, 420, 300, 280
s.ln(ox, oy, ox + gw + 10, oy, GREY, 2.5); s.ln(ox, oy, ox, oy - gh - 20, GREY, 2.5)
s.ln(ox, oy - gh, ox + gw, oy - gh, A2, 2, '6 5'); lab(s, ox + 8, oy - gh - 10, 'Vin step', A2, 'start', 17, 'bold')
pts = [(ox + gw * k / 60, oy - gh * (1 - math.exp(-9.01 * k / 60))) for k in range(61)]
s.pl(pts, A, 3.5, False)
circ(s, ox + gw, pts[-1][1], 7, A, '#ffffff', 2)
s.ln(ox + gw, oy, ox + gw, oy + 6, GREY, 2); lab(s, ox + gw, oy + 26, '1.80 µs', INK)
s.ln(ox + gw * 0.111, oy, ox + gw * 0.111, oy + 6, GREY, 2); lab(s, ox + gw * 0.111 + 4, oy + 26, '1 RC', INK)
lab(s, ox, oy + 26, '0', INK)
lab(s, ox + gw / 2 + 20, oy - 110, 'Settles within', INK, 'middle', 17); lab(s, ox + gw / 2 + 20, oy - 86, 'half LSB at 9.01 RC', INK, 'middle', 17)
lab(s, ox + gw / 2, oy + 54, 'Time after hold to track', INK, 'middle', 17)
card(s, 410, 62, 370, ['t = R × C × ln(2^(N+1))', 'R 200 Ω, C 1 nF, N 12 bits', 'RC = 0.2 µs, ln(8192) = 9.01', '*t = 1.80 µs'], A2, L, 17, 31, 'Acquisition time')
card(s, 410, 262, 370, ['ΔV = I leakage × t hold ÷ C', '1 nA × 10 µs ÷ 1 nF', '*ΔV = 10 µV = 0.0041 LSB', 'LSB = 10 V ÷ 4096 = 2.44 mV'], A2, '#ffffff', 17, 31, 'Hold droop')
lab(s, 400, 520, 'Jitter limit for 12 bits at 100 kHz: about 389 ps', A2, 'middle', 18, 'bold')
fig(slug, 'sample-and-hold-acquisition-time-droop-infographic',
    'Sample and hold acquisition time 1.80 µs and droop 10 µV worked example',
    'Diagram by Instrumentation Blog of the acquisition time and droop formulas with the worked example: 200 ohm, 1 nF and 12 bits give 1.80 µs and 10 µV droop.',
    'Acquisition Time and Droop Formula', s.svg())

# ================= 3. Multipoint thermocouples =================
slug = 'multipoint-thermocouples-tank-reactor-monitoring'
A, A2, L = '#ea580c', '#9a3412', '#ffedd5'

s = S(530, 'Multipoint thermocouples shared common conductor wiring compared with individual thermocouple pairs')
s.head('Multipoint Thermocouples: Shared Conductor Wiring', A2)
for px, title in [(30, 'Individual TCs: 2N wires'), (420, 'Multipoint: N + 1 wires')]:
    rect(s, px, 60, 350, 410, L if px == 420 else '#ffffff', A2, 2, 12)
    lab(s, px + 175, 92, title, A2, 'middle', 19, 'bold')
    rect(s, px + 60, 110, 230, 40, '#ffffff', A2, 2, 6); lab(s, px + 175, 136, 'Junction box', INK, 'middle', 17)
for i in range(4):
    x = 95 + i * 75; yb = 220 + i * 55
    s.pl([(x, 150), (x, yb - 10), (x + 7, yb)], A, 3, False); s.pl([(x + 14, 150), (x + 14, yb - 10), (x + 7, yb)], GREY, 3, False)
    dot(s, x + 7, yb, RED, 6); lab(s, x + 7, yb + 26, f'J{i + 1}', INK, 'middle', 17, 'bold')
s.ln(520, 150, 520, 400, A, 8)
for i in range(4):
    x = 560 + i * 30; yb = 220 + i * 55
    s.pl([(x, 150), (x, yb), (520, yb)], GREY, 3, False); dot(s, 520, yb, RED, 7)
    lab(s, 535, yb + 24, f'J{i + 1}', INK, 'start', 17, 'bold')
lab(s, 508, 300, 'Common', A2, 'end', 17, 'bold'); lab(s, 508, 322, 'conductor', A2, 'end', 17, 'bold')
lab(s, 205, 452, '4 points = 8 wires', A2, 'middle', 18, 'bold'); lab(s, 595, 452, '4 points = 5 wires', A2, 'middle', 18, 'bold')
lab(s, 400, 508, 'N = 20 points: 40 wires individually, 21 wires multipoint', INK, 'middle', 18)
fig(slug, 'multipoint-thermocouples-shared-conductor-wiring-diagram',
    'Multipoint thermocouples shared common conductor wiring versus individual thermocouple pairs',
    'Diagram by Instrumentation Blog comparing individual thermocouple pairs needing 2N wires with a multipoint probe whose shared common conductor needs only N plus 1 wires.',
    'Why One Shared Wire Replaces Dozens', s.svg())

s = S(640, 'Selection flowchart for a multipoint thermocouple assembly from hot spot mapping to junction box and spacing checks')
s.head('Multipoint Thermocouple Selection Flowchart', A2)
s.box(90, 52, 320, 56, ['Map where hot spots develop'], L, A2, size=18)
s.ar(250, 108, 250, 129, A2)
s.box(90, 131, 320, 70, ['Set point count and spacing', '3 to 60 points per assembly'], '#ffffff', A2, size=17)
s.ar(250, 201, 250, 224, A2)
s.dia(250, 286, 260, 120, ['Sharp, independent', 'profile needed?'], '#ffffff', A2, 17)
s.ar(380, 286, 468, 286, A2); lab(s, 424, 276, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(470, 246, 310, 80, ['Individual guide tubes', 'sharper profile, more welds'], L, A2, size=17)
s.ar(250, 346, 250, 369, A2); lab(s, 262, 364, 'No', RED, 'start', 17, 'bold')
s.box(90, 371, 320, 70, ['Common thermowell', 'fewer welds, some averaging'], '#ffffff', A2, size=17)
s.ar(625, 326, 625, 468, A2); s.ar(250, 441, 250, 468, A2)
s.box(90, 470, 690, 60, ['Add a redundant sensor at each critical point'], L, A2, size=18)
s.ar(435, 530, 435, 553, A2)
s.box(90, 555, 690, 70, ['Ex junction box in hazardous areas;', 'verify spacing against catalyst bed movement'], '#ffffff', A2, size=17)
fig(slug, 'multipoint-thermocouples-selection-flowchart',
    'Multipoint thermocouple selection flowchart: point spacing, guide tubes or thermowell, redundancy',
    'Diagram by Instrumentation Blog of a selection flow for multipoint thermocouple assemblies covering hot spot mapping, point count, guide tubes versus common thermowell and redundancy.',
    "Do's and Don'ts of Multipoint Thermocouple Selection", s.svg())

s = S(525, 'Wire count chart for 5 to 60 measuring points comparing individual thermocouples with a multipoint design')
s.head('Multipoint Thermocouple Wire Count: 2N vs N + 1', A2)
ox, oy, sc = 80, 440, 2.6
s.ln(ox, oy, 770, oy, GREY, 2.5); s.ln(ox, oy, ox, oy - 330, GREY, 2.5)
for v in (0, 40, 80, 120):
    s.ln(ox - 6, oy - v * sc, ox, oy - v * sc, GREY, 2); lab(s, ox - 10, oy - v * sc + 6, str(v), INK, 'end')
for i, n in enumerate((5, 10, 20, 40, 60)):
    gx = 130 + i * 128
    for j, (v, c) in enumerate([(2 * n, GREY), (n + 1, A)]):
        rect(s, gx + j * 46, oy - v * sc, 42, v * sc, c, c, 1, 0)
        lab(s, gx + j * 46 + 21, oy - v * sc - 8, str(v), c if j else INK, 'middle', 17, 'bold')
    lab(s, gx + 44, oy + 26, f'N = {n}', INK, 'middle', 17)
rect(s, 130, 72, 20, 20, GREY, GREY, 1, 0); lab(s, 158, 89, 'Individual, 2N', INK, 'start')
rect(s, 330, 72, 20, 20, A, A, 1, 0); lab(s, 358, 89, 'Multipoint, N + 1', INK, 'start')
lab(s, 400, 505, 'N = 20: 40 wires vs 21 wires, about 48 % fewer conductors', A2, 'middle', 18, 'bold')
fig(slug, 'multipoint-thermocouples-wire-count-chart',
    'Multipoint thermocouples wire count chart, 2N versus N plus 1 for 5 to 60 points',
    'Diagram by Instrumentation Blog of conductor counts for 5 to 60 measuring points: individual thermocouples need 2N wires while the shared conductor design needs N plus 1.',
    'Wire Count: Multipoint vs Individual Thermocouples', s.svg())

# ================= 4. PID controller tuning =================
slug = 'pid-controller-tuning-guide'
A, A2, L = '#1d4ed8', '#1e3a8a', '#eff6ff'

s = S(560, 'PID controller tuning step test showing dead time L, time constant T at 63.2 percent and process gain K')
s.head('PID Controller Tuning: Step Test for K, T and L', A2)
x0, b, top = 100, 280, 110
s.ln(x0, b, 740, b, GREY, 2); s.ln(x0, 70, x0, b, GREY, 2)
pv = [(x0 + t * 0.8, b) for t in (0, 150)] + [(x0 + t * 0.8, b - 170 * (1 - math.exp(-(t - 150) / 200))) for t in range(155, 801, 5)]
s.pl(pv, A, 3.5, False)
s.ln(140, top, 740, top, GREY, 2, '6 5'); s.ln(x0, 172.6, 380, 172.6, A2, 2, '6 5'); s.ln(380, 172.6, 380, b, A2, 2, '6 5')
lab(s, 106, 164, '63.2 %', A2, 'start', 17, 'bold')
s.ar(140, 300, 218, 300, RED); s.ar(218, 300, 142, 300, RED); lab(s, 180, 324, 'L', RED, 'middle', 18, 'bold')
s.ar(222, 300, 378, 300, A2); s.ar(378, 300, 224, 300, A2); lab(s, 300, 324, 'T', A2, 'middle', 18, 'bold')
s.ar(700, b, 700, top + 2, GREEN); lab(s, 710, 200, 'ΔPV', GREEN, 'start', 18, 'bold')
lab(s, 60, 100, 'PV', INK, 'middle', 18, 'bold'); lab(s, 60, 400, 'CO', INK, 'middle', 18, 'bold')
s.ln(x0, 450, 740, 450, GREY, 2); s.ln(x0, 370, x0, 450, GREY, 2)
s.pl([(x0, 440), (140, 440), (140, 390), (740, 390)], RED, 3.5, False)
s.ln(140, 440, 700, 440, GREY, 2, '6 5'); s.ar(700, 440, 700, 392, GREEN); lab(s, 710, 422, 'ΔCO', GREEN, 'start', 18, 'bold')
lab(s, 150, 380, 'CO step', RED, 'start', 17, 'bold'); lab(s, 740, 476, 'Time', INK, 'end', 17)
lab(s, 160, 520, 'K = ΔPV ÷ ΔCO', A2, 'middle', 18, 'bold'); lab(s, 430, 520, 'T: time to 63.2 % after L', A2, 'middle', 18, 'bold'); lab(s, 680, 520, 'L: dead time', RED, 'middle', 18, 'bold')
fig(slug, 'pid-controller-tuning-fopdt-step-test-diagram',
    'PID controller tuning step test graph showing gain K, time constant T, dead time L',
    'Diagram by Instrumentation Blog of an open loop step test: PV waits for dead time L, reaches 63.2 percent of its change after T, and K equals delta PV over delta CO.',
    'The FOPDT Process Model: What K, T and L Mean', s.svg())

s = S(600, 'Flowchart for choosing a PID tuning method from the L over T ratio and whether the loop may oscillate')
s.head('PID Tuning Method Selection Flowchart', A2)
s.box(70, 52, 320, 50, ['Step test: measure K, T, L'], L, A2, size=18)
s.ar(230, 102, 230, 118, A2)
s.dia(230, 175, 260, 110, ['L ÷ T above', '0.3?'], '#ffffff', A2, 18)
s.ar(360, 175, 438, 175, A2); lab(s, 399, 165, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(440, 135, 300, 80, ['Cohen Coon', 'built for large dead time'], L, A2, size=17)
s.ar(230, 230, 230, 263, A2); lab(s, 242, 253, 'No', RED, 'start', 17, 'bold')
s.dia(230, 320, 260, 110, ['Safe to', 'oscillate?'], '#ffffff', A2, 18)
s.ar(360, 320, 438, 320, A2); lab(s, 399, 310, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(440, 275, 300, 90, ['ZN closed loop or relay', 'autotune: find Ku, Pu', 'flow and level loops'], L, A2, size=17)
s.ar(230, 375, 230, 403, A2); lab(s, 242, 395, 'No', RED, 'start', 17, 'bold')
s.box(70, 405, 320, 70, ['IMC with lambda, or', 'ZN open loop rules'], L, A2, size=18)
s.ln(740, 175, 765, 175, A2); s.ln(740, 320, 765, 320, A2); s.ar(765, 175, 765, 498, A2)
s.ar(230, 475, 230, 498, A2)
s.box(70, 500, 710, 50, ['Verify on a step response, then fine tune in the field'], '#ffffff', A2, size=18)
lab(s, 400, 582, 'Temperature, pressure, composition loops: use a step test or IMC', RED, 'middle', 17)
fig(slug, 'pid-controller-tuning-method-selection-flowchart',
    'Flowchart choosing a PID tuning method: Cohen Coon, Ziegler Nichols, relay autotune or IMC',
    'Diagram by Instrumentation Blog of how to pick a tuning rule from the L over T ratio and loop type, then verify on a step response and fine tune.',
    'Which Tuning Method Should You Use? Comparison Table', s.svg())

s = S(560, 'PID controller tuning worked example with Ziegler Nichols open loop rules for K 1.8, T 180 s and L 25 s')
s.head('PID Tuning Example: Ziegler Nichols Open Loop', A2)
card(s, 30, 60, 360, ['K = 1.8, T = 180 s, L = 25 s', 'Kp = 1.2 × 180 ÷ (1.8 × 25)', '*Kp = 216 ÷ 45 = 4.80', '*Ti = 2 × 25 = 50.0 s', '*Td = 0.5 × 25 = 12.5 s'], A2, L, 17, 31, 'Heat exchanger loop, PID')
card(s, 410, 60, 360, ['Ki = 4.80 ÷ 50.0 = 0.096 per s', 'Kd = 4.80 × 12.5 = 60.0 s', 'L ÷ T = 25 ÷ 180 = 0.139', 'Too aggressive? Kp minus', '20 % gives 3.84'], A2, '#ffffff', 17, 31, 'For DCS entry')
table(s, 30, 300, [(200, 'ZN open loop'), (220, 'Kp'), (160, 'Ti'), (160, 'Td')],
      [['P only', 'T ÷ (K × L)', 'none', '0'], ['PI', '0.9 T ÷ (K × L)', 'L ÷ 0.3', '0'], ['PID', '1.2 T ÷ (K × L)', '2 × L', '0.5 × L']], A, A2, L, 48, 17)
lab(s, 400, 520, 'Quarter decay response: a starting point to verify on plant', A2, 'middle', 17)
fig(slug, 'pid-controller-tuning-ziegler-nichols-example-infographic',
    'Ziegler Nichols open loop tuning example giving Kp 4.80, Ti 50 s, Td 12.5 s',
    'Diagram by Instrumentation Blog of the Ziegler Nichols open loop worked example for K 1.8, T 180 s and L 25 s with the rule table for P, PI and PID.',
    'Worked Examples: Full Step-by-Step Calculations', s.svg())

# ================= 5. Valve signature test =================
slug = 'control-valve-signature-test-diagnostics'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'

s = S(520, 'Valve signature test setup: handheld over HART to a smart positioner recording actuator pressure and stem travel')
s.head('Valve Signature Test Setup With a Smart Positioner', A2)
s.box(30, 70, 200, 80, ['Handheld or', 'asset software'], L, A2, size=18)
s.ar(230, 110, 328, 110, A2); lab(s, 280, 100, 'HART', A2, 'middle', 17, 'bold')
s.box(330, 70, 210, 120, ['Smart positioner', 'pressure sensors', 'travel feedback'], L, A2, size=18)
s.ar(250, 178, 328, 178, GREY); lab(s, 285, 164, 'Supply air', GREY, 'middle', 17)
s.ar(430, 190, 430, 238, A); lab(s, 420, 222, 'Air to actuator', A, 'end', 17)
rect(s, 350, 240, 160, 60, '#ffffff', A2, 2.5, 24); s.ln(350, 270, 510, 270, A2, 2, '6 4')
zz_v(s, 385, 274, 298, GREY, 4, 8); zz_v(s, 475, 274, 298, GREY, 4, 8)
s.ln(430, 300, 430, 372, INK, 5)
s.ln(300, 405, 560, 405, GREY, 8); s.raw('<ellipse cx="430" cy="405" rx="70" ry="36" fill="#ffffff" stroke="#134e4a" stroke-width="2.5"/>')
lab(s, 430, 411, 'Valve body', INK, 'middle', 17)
s.pl([(430, 335), (570, 335), (570, 150), (542, 150)], A2, 2.5)
lab(s, 580, 300, 'Feedback arm', A2, 'start', 17, 'bold'); lab(s, 580, 322, 'stem travel', A2, 'start', 17)
px, py = 640, 230
s.ln(px, py, 780, py, GREY, 2); s.ln(px, py, px, 80, GREY, 2)
s.pl([(px + 4, py - 5), (px + 4, py - 50), (772, py - 135), (772, py - 150)], A, 3, False)
s.pl([(772, py - 150), (772, py - 115), (px + 4, py - 30), (px + 4, py - 5)], RED, 3, False)
lab(s, 710, 256, 'Travel', INK, 'middle', 17); lab(s, px + 8, 74, 'psi', INK, 'start', 17)
lab(s, 400, 478, 'Slow ramp from minus 5 to 105 % input and back,', INK, 'middle', 17)
lab(s, 400, 503, 'recording actuator pressure against stem travel', INK, 'middle', 17)
fig(slug, 'valve-signature-test-smart-positioner-setup-diagram',
    'Valve signature test setup with HART handheld, smart positioner, actuator and feedback arm',
    'Diagram by Instrumentation Blog of a valve signature test: the HART tool commands a slow ramp while the smart positioner records actuator pressure against stem travel.',
    'How Pressure Versus Travel Is Recorded', s.svg())

s = S(560, 'Valve signature test field procedure flowchart from permits to baseline comparison and return to service')
s.head('Valve Signature Test Field Procedure Flowchart', A2)
R1 = [['1 Get permits', 'Bypass or shut', 'down the loop'], ['2 Check supply', 'Clean dry air at', 'rated pressure'],
      ['3 Connect tool', 'Handheld or', 'laptop, read tag'], ['4 Load baseline', 'Factory or', 'previous test']]
R2 = [['5 Run the ramp', 'Minus 5 to 105 %', 'and back'], ['6 Step tests', '0.5, 1, 2, 5 %', 'record response'], ['7 Save, report', 'Tag, date and', 'supply pressure']]
for i, t in enumerate(R1):
    s.box(25 + i * 190, 60, 170, 100, t, L if i == 0 else '#ffffff', A2, size=17)
    if i < 3: s.ar(195 + i * 190, 110, 213 + i * 190, 110, A2)
s.ar(680, 160, 680, 198, A2)
for i, t in enumerate(R2):
    x = 595 - i * 190
    s.box(x, 200, 170, 100, t, '#ffffff', A2, size=17)
    if i < 2: s.ar(x, 250, x - 18, 250, A2)
s.ar(300, 300, 300, 333, A2)
s.dia(300, 390, 240, 110, ['Matches', 'baseline?'], '#ffffff', A2, 18)
s.ar(420, 390, 468, 390, A2); lab(s, 444, 380, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(470, 350, 300, 80, ['Return the', 'positioner to service'], '#ecfdf5', GREEN, size=18)
s.ar(300, 445, 300, 468, A2); lab(s, 312, 462, 'No', RED, 'start', 17, 'bold')
s.box(60, 470, 480, 74, ['Read the pattern: packing,', 'spring, bench set or trim fault'], '#fff1f2', RED, size=18)
fig(slug, 'valve-signature-test-field-procedure-flowchart',
    'Valve signature test procedure flowchart, permits, ramp, step tests and baseline comparison',
    'Diagram by Instrumentation Blog of the seven step field procedure for a valve signature test, ending with a comparison against the factory or previous baseline.',
    'Valve Signature Test Procedure in the Field', s.svg())

s = S(560, 'Valve signature test plot of pressure versus travel with friction gap and bench set worked examples')
s.head('Valve Signature Test Plot: Friction and Bench Set', A2)
def vx(tr): return 110 + tr * 3.4
def vy(p): return 470 - p * 10
s.ln(80, 470, 470, 470, GREY, 2.5); s.ln(80, 470, 80, 110, GREY, 2.5)
for p in (0, 10, 20, 30):
    s.ln(74, vy(p), 80, vy(p), GREY, 2); lab(s, 70, vy(p) + 6, str(p), INK, 'end')
for tr in (0, 50, 100):
    s.ln(vx(tr), 470, vx(tr), 476, GREY, 2); lab(s, vx(tr), 496, str(tr), INK)
s.ln(vx(0), vy(7.5), vx(100), vy(31), GREY, 2, '6 5')
s.pl([(vx(0), vy(0)), (vx(0), vy(9)), (vx(100), vy(32.5)), (vx(100), vy(35))], A, 3.5, False)
s.pl([(vx(100), vy(35)), (vx(100), vy(29.5)), (vx(0), vy(6)), (vx(0), vy(0))], RED, 3.5, False)
s.ar(vx(50), vy(17.75), vx(50), vy(20.75) + 2, INK, 2); s.ar(vx(50), vy(20.75), vx(50), vy(17.75) - 2, INK, 2)
lab(s, 262, 214, 'Gap = 2 × friction', INK, 'end', 17, 'bold'); s.ln(266, 214, vx(50) - 3, vy(20.75) - 4, INK, 1.5)
lab(s, vx(22), vy(17.5), 'Opening', A, 'middle', 17, 'bold'); lab(s, vx(78), vy(19), 'Closing', RED, 'middle', 17, 'bold')
lab(s, 125, 452, 'Seat load', INK, 'start', 17)
lab(s, 290, 525, 'Travel, %', INK, 'middle', 17); lab(s, 84, 100, 'Pressure, psi', INK, 'start', 17, 'bold')
card(s, 490, 60, 290, ['A = 69 in²', '10.2 minus 8.6 = 1.6 psi', 'F = 1.6 ÷ 2 × 69', '*F = 55.2 lbf = 245.5 N', '*Friction ratio 8.5 %'], A2, L, 17, 30, 'Friction, example 1')
card(s, 490, 272, 290, ['Nameplate 6 to 30 psi', 'plot shows 7.5 to 31 psi', '*Seat load 7.5 × 69', '*= 517.5 lbf'], A2, '#ffffff', 17, 30, 'Bench set, example 2')
fig(slug, 'valve-signature-test-friction-bench-set-infographic',
    'Valve signature test plot, pressure versus travel with friction gap, bench set and seat load',
    'Diagram by Instrumentation Blog of a pressure versus travel signature with the friction example of 55.2 lbf on a 69 square inch actuator and a 517.5 lbf seat load.',
    'Reading the Signature Plot and Friction Formula', s.svg())

# ================= 6. Alarm management =================
slug = 'alarm-management-isa-18-2'
A, A2, L = '#be123c', '#881337', '#fff1f2'

s = S(560, 'ISA 18.2 alarm management lifecycle with ten stages from philosophy to audit in a closed loop')
s.head('ISA 18.2 Alarm Management Lifecycle, 10 Stages', A2)
names = ['Philosophy', 'Identification', 'Rationalization', 'Detailed Design', 'Implementation',
         'Operation', 'Maintenance', 'Monitoring and, Assessment', 'Management of Change', 'Audit']
ys = [70, 160, 250, 340, 430]
for i, n in enumerate(names):
    if i < 5: x, y = 70, ys[i]
    else: x, y = 450, ys[9 - i]
    rect(s, x, y, 280, 60, L if i in (0, 2) else '#ffffff', A2, 2, 10)
    num(s, x + 30, y + 30, i + 1, A, 17)
    if len(n) > 16:
        a, b2 = n.split(' ', 1) if i == 8 else n.split(', ')
        if i == 8: a, b2 = 'Management', 'of Change'
        lab(s, x + 58, y + 26, a, A2, 'start', 18, 'bold'); lab(s, x + 58, y + 49, b2, A2, 'start', 18, 'bold')
    else:
        lab(s, x + 58, y + 37, n, A2, 'start', 19, 'bold')
for i in range(4):
    s.ar(210, ys[i] + 60, 210, ys[i + 1] - 2, A2); s.ar(590, ys[i + 1], 590, ys[i] + 62, A2)
s.ar(350, 460, 448, 460, A2); s.ar(450, 100, 352, 100, A2)
lab(s, 400, 520, 'A continuous loop: later stages feed back to improve earlier ones', INK, 'middle', 17)
lab(s, 400, 546, 'The philosophy document defines what counts as an alarm', A2, 'middle', 17)
fig(slug, 'alarm-management-isa-18-2-lifecycle-diagram',
    'Alarm management lifecycle diagram with the ten ISA 18.2 stages from philosophy to audit',
    'Diagram by Instrumentation Blog of the ten stage ISA 18.2 alarm management lifecycle, from philosophy and rationalization through operation, monitoring, management of change and audit.',
    'The ISA-18.2 Alarm Management Lifecycle', s.svg())

s = S(600, 'Alarm rationalization flowchart checking operator action, consequence and priority before recording in the master alarm database')
s.head('Alarm Rationalization Decision Flowchart', A2)
s.box(60, 55, 400, 50, ['Candidate alarm from the database'], L, A2, size=18)
s.ar(260, 105, 260, 123, A2)
s.dia(260, 190, 300, 130, ['Operator action', 'required?'], '#ffffff', A2, 18)
s.ar(410, 190, 518, 190, A2); lab(s, 464, 180, 'No', RED, 'middle', 17, 'bold')
s.box(520, 145, 260, 90, ['Not an alarm', 'remove it or make it', 'a notification'], '#fff1f2', RED, size=17)
s.ar(260, 255, 260, 278, A2); lab(s, 272, 272, 'Yes', GREEN, 'start', 17, 'bold')
s.box(60, 280, 400, 84, ['Consequence if no action,', 'and how fast it becomes', 'irreversible?'], '#ffffff', A2, size=18)
s.ar(260, 364, 260, 388, A2)
s.box(60, 390, 400, 70, ['Assign priority by consequence', 'Priority 1: under 5 % of alarms'], '#ffffff', A2, size=17)
s.ar(260, 460, 260, 488, A2)
s.box(60, 490, 400, 90, ['Record in the MADB', 'setpoint, cause, consequence,', 'priority, class and action'], L, A2, size=18)
s.box(520, 280, 260, 150, ['Review team', 'process engineer,', 'control systems engineer,', 'experienced operator'], '#ffffff', A2, size=17)
s.box(520, 470, 260, 110, ['Typical result', '30 to 60 % of', 'alarms removed'], L, A2, size=18)
fig(slug, 'alarm-management-rationalization-flowchart',
    'Alarm rationalization flowchart: operator action, consequence, priority and master alarm database',
    'Diagram by Instrumentation Blog of how rationalization judges each candidate alarm: no operator action means no alarm, then consequence, priority and a master alarm database entry.',
    'What is Alarm Rationalization?', s.svg())

s = S(500, 'Alarm management benchmarks: alarm rate scale per operator per hour, flood definition and priority 1 share')
s.head('Alarm Management Benchmarks per ISA 18.2', A2)
bx, bw, mx = 60, 680, 24
def ax(v): return bx + bw * v / mx
rect(s, ax(0), 80, ax(6) - ax(0), 54, GREEN, GREEN, 0, 0)
rect(s, ax(6), 80, ax(12) - ax(6), 54, '#d97706', '#d97706', 0, 0)
rect(s, ax(12), 80, ax(24) - ax(12), 54, RED, RED, 0, 0)
lab(s, (ax(0) + ax(6)) / 2, 114, 'Acceptable', '#ffffff', 'middle', 18, 'bold')
lab(s, (ax(6) + ax(12)) / 2, 114, 'Manageable', '#ffffff', 'middle', 18, 'bold')
lab(s, (ax(12) + ax(24)) / 2, 114, 'Above the maximum', '#ffffff', 'middle', 18, 'bold')
for v in (0, 6, 12, 18, 24):
    s.ln(ax(v), 134, ax(v), 144, INK, 2); lab(s, ax(v), 164, str(v), INK, 'middle', 17)
lab(s, 400, 192, 'Alarms per operator per hour', INK, 'middle', 17, 'bold')
T = [(40, 225, L, ['Under 6 per hour', 'very likely acceptable,', 'about 1 per 10 minutes']),
     (410, 225, '#ffffff', ['Alarm flood', 'more than 10 alarms', 'in 10 minutes']),
     (40, 360, '#ffffff', ['Priority 1', 'under 5 % of', 'all alarms']),
     (410, 360, L, ['Rationalization', 'removes 30 to 60 %', 'of configured alarms'])]
for x, y, f, t in T:
    s.box(x, y, 350, 115, t, f, A2, size=18)
fig(slug, 'alarm-management-alarm-rate-benchmarks-infographic',
    'Alarm management benchmarks, under 6 alarms per hour, flood over 10 in 10 minutes',
    'Diagram by Instrumentation Blog of ISA 18.2 alarm rate benchmarks: under 6 alarms per operator per hour, 12 maximum, flood above 10 in 10 minutes and Priority 1 under 5 percent.',
    'Acceptable Alarm Rate Benchmarks', s.svg())

# ================= 7. Laser level transmitter =================
slug = 'laser-level-transmitter-working-principle'
A, A2, L = '#4d7c0f', '#365314', '#f7fee7'

s = S(560, 'Laser level transmitter on a silo roof timing an infrared pulse to the solids surface, d 15 m, H 20 m, level 5 m')
s.head('Laser Level Transmitter Time of Flight in a Silo', A2)
rect(s, 180, 388, 240, 92, '#e7e5e4', '#e7e5e4', 0, 0)
lab(s, 300, 446, 'Bulk solids', INK, 'middle', 18, 'bold')
rect(s, 180, 110, 240, 370, 'none', GREY, 4, 0)
for yy in range(140, 380, 30): s.ln(196, yy, 216, yy, GREY, 2)
s.ln(196, 130, 196, 380, GREY, 2); s.ln(216, 130, 216, 380, GREY, 2)
rect(s, 280, 80, 40, 30, A, A2, 2, 4); lab(s, 300, 66, 'Laser sensor', A2, 'middle', 17, 'bold')
s.ln(297, 110, 294, 388, RED, 2); s.ln(303, 110, 306, 388, RED, 2)
s.ar(325, 150, 325, 250, RED, 2.5); s.ar(345, 250, 345, 150, RED, 2.5)
lab(s, 360, 190, 'IR pulse', RED, 'start', 17, 'bold'); lab(s, 360, 212, 'below 0.3°', INK, 'start', 17)
s.ar(150, 110, 150, 478, INK, 2); s.ar(150, 478, 150, 112, INK, 2); lab(s, 140, 300, 'H = 20 m', INK, 'end', 18, 'bold')
s.ar(470, 110, 470, 386, A2, 2); s.ar(470, 386, 470, 112, A2, 2); lab(s, 480, 254, 'd = 15 m', A2, 'start', 18, 'bold')
s.ar(470, 390, 470, 478, GREEN, 2); s.ar(470, 478, 470, 392, GREEN, 2); lab(s, 480, 440, 'L = 5 m', GREEN, 'start', 18, 'bold')
card(s, 580, 110, 200, ['t = 100 ns', 'd = c × t ÷ 2', '= 15 m', 'L = 20 minus 15', '*= 5 m, 25 % full'], A2, L, 17, 31, 'Worked example')
lab(s, 400, 530, 'Light travels about 300,000 km/s; dividing by 2 covers the round trip', INK, 'middle', 17)
fig(slug, 'laser-level-transmitter-time-of-flight-diagram',
    'Laser level transmitter time of flight diagram in a silo, 100 ns pulse gives 15 m',
    'Diagram by Instrumentation Blog of a laser level transmitter on a silo: a 100 ns round trip gives 15 m distance, so a 20 m silo holds 5 m, 25 percent full.',
    'Time of Flight Measurement Principle', s.svg())

s = S(600, 'Laser level transmitter selection flowchart for clear liquids, dust, steam, range and hazardous areas')
s.head('Laser Level Sensor Selection Flowchart', A2)
s.box(60, 52, 360, 70, ['Tall or narrow vessel with', 'ladders, beams or buildup'], L, A2, size=18)
s.ar(240, 122, 240, 143, A2)
s.dia(240, 200, 260, 110, ['Clear', 'liquid?'], '#ffffff', A2, 18)
s.ar(370, 200, 468, 200, A2); lab(s, 419, 190, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(470, 155, 310, 90, ['Radar or a float target', 'the beam may pass', 'through clear liquid'], '#fff1f2', RED, size=17)
s.ar(240, 255, 240, 283, A2); lab(s, 252, 276, 'No', RED, 'start', 17, 'bold')
s.dia(240, 340, 260, 110, ['Heavy dust,', 'steam or foam?'], '#ffffff', A2, 17)
s.ar(370, 340, 468, 340, A2); lab(s, 419, 330, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(470, 295, 310, 90, ['Radar usually wins;', 'for laser fit a dust', 'tube or purge air'], '#fff1f2', RED, size=17)
s.ar(240, 395, 240, 418, A2); lab(s, 252, 412, 'No', RED, 'start', 17, 'bold')
s.box(60, 420, 360, 70, ['Laser: range above the', 'tallest vessel plus margin'], L, A2, size=18)
s.ar(240, 490, 240, 508, A2)
s.box(60, 510, 360, 74, ['Certified housing in hazardous', 'zones; swivel mount to aim'], '#ffffff', A2, size=17)
s.box(470, 420, 310, 164, ['Aiming tip', 'Aim slightly away', 'from the fill stream,', 'not at the wall, to', 'avoid false readings'], '#ffffff', A2, size=17)
fig(slug, 'laser-level-transmitter-selection-flowchart',
    'Laser level transmitter selection flowchart for clear liquids, dust, steam and range',
    'Diagram by Instrumentation Blog of a selection flow for laser level sensors: clear liquids and heavy dust point to radar, otherwise match range, certification and aiming.',
    '6 Reliable Selection Tips for a Laser Level Transmitter', s.svg())

s = S(470, 'Comparison chart of laser, radar and ultrasonic level measurement: beam angle, range, dust, vapour, mapping and cost')
s.head('Laser vs Radar vs Ultrasonic Level Comparison', A2)
table(s, 30, 62, [(190, 'Feature'), (180, 'Laser'), (190, 'Radar'), (180, 'Ultrasonic')],
      [['Beam angle', 'under 0.3°', '3 to 10°', '5 to 12°'], ['Range, solids', 'about 100 m', 'about 120 m', 'under 60 m'],
       ['Dust', 'needs care', 'little effect', 'moderate'], ['Vapour, steam', 'can scatter', 'little effect', 'sound speed'],
       ['Echo mapping', 'rarely', 'often', 'often'], ['Cost', 'medium', 'medium to high', 'low']], A, A2, L, 48, 17)
lab(s, 400, 438, 'Laser wins in narrow, tall vessels full of obstructions', A2, 'middle', 18, 'bold')
fig(slug, 'laser-level-transmitter-vs-radar-ultrasonic-chart',
    'Laser vs radar vs ultrasonic level comparison chart of beam angle, range, dust and cost',
    'Diagram by Instrumentation Blog comparing laser, radar and ultrasonic level sensors by beam angle, range on solids, dust and vapour effects, echo mapping and cost.',
    'Laser vs Radar vs Ultrasonic Level Measurement', s.svg())

# ================= 8. Control valve positioner =================
slug = 'control-valve-positioner-working'
A, A2, L = '#4338ca', '#312e81', '#eef2ff'

s = S(560, 'Control valve positioner assembly diagram with comparator, I/P converter, relay, diaphragm actuator and feedback arm')
s.head('Control Valve Positioner Assembly Diagram', A2)
s.box(30, 75, 180, 60, ['DCS or PLC', '4 to 20 mA'], '#ffffff', A2, size=18)
rect(s, 280, 60, 300, 190, L, A2, 2.5, 12)
lab(s, 430, 84, 'Positioner', A2, 'middle', 19, 'bold')
s.box(295, 95, 270, 55, ['Compare setpoint', 'and stem position'], '#ffffff', A2, size=17)
s.box(295, 175, 125, 58, ['I/P', 'converter'], '#ffffff', A2, size=17)
s.box(440, 175, 125, 58, ['Pneumatic', 'relay'], '#ffffff', A2, size=17)
s.ar(210, 108, 293, 108, A2); s.ar(357, 150, 357, 173, A2); s.ar(420, 204, 438, 204, A2)
s.ar(700, 204, 567, 204, GREY); lab(s, 640, 192, 'Supply air', GREY, 'middle', 17)
s.ar(502, 233, 502, 288, A); lab(s, 515, 272, 'Actuator air', A, 'start', 17)
rect(s, 250, 290, 260, 80, '#ffffff', A2, 2.5, 30)
lab(s, 380, 318, 'Diaphragm actuator', A2, 'middle', 17, 'bold')
zz_v(s, 310, 330, 366, GREY, 4, 9); zz_v(s, 450, 330, 366, GREY, 4, 9)
s.ln(380, 370, 380, 452, INK, 5)
s.ln(140, 485, 620, 485, GREY, 8)
s.raw(f'<ellipse cx="380" cy="485" rx="75" ry="36" fill="#ffffff" stroke="{A2}" stroke-width="2.5"/>')
lab(s, 380, 491, 'Plug and seat', INK, 'middle', 17)
s.pl([(380, 410), (240, 410), (240, 140), (293, 140)], A2, 2.5)
lab(s, 228, 300, 'Feedback', A2, 'end', 17, 'bold'); lab(s, 228, 322, 'arm, stem', A2, 'end', 17); lab(s, 228, 344, 'position', A2, 'end', 17)
s.box(590, 300, 190, 120, ['Closed loop', 'servo corrects', 'error until stem', 'matches setpoint'], '#ffffff', A2, size=17)
lab(s, 400, 545, 'Valve body with pipe', GREY, 'middle', 17)
fig(slug, 'control-valve-positioner-assembly-diagram',
    'Control valve positioner assembly diagram with I/P converter, relay, actuator and feedback arm',
    'Diagram by Instrumentation Blog of a control valve positioner: the 4 to 20 mA setpoint is compared with stem position, converted by the I/P stage and amplified by the relay.',
    'Control Valve Positioner Assembly', s.svg())

s = S(590, 'Control valve positioner working flowchart comparing setpoint with stem position and correcting with air')
s.head('Control Valve Positioner Working Flowchart', A2)
s.box(90, 52, 340, 55, ['4 to 20 mA setpoint from DCS'], L, A2, size=18)
s.ar(260, 107, 260, 128, A2)
s.box(90, 130, 340, 55, ['Compare with stem position'], '#ffffff', A2, size=18)
s.ar(260, 185, 260, 208, A2)
s.dia(260, 265, 240, 110, ['Position', 'error?'], '#ffffff', A2, 18)
s.ar(380, 265, 478, 265, A2); lab(s, 429, 255, 'No', RED, 'middle', 17, 'bold')
s.box(480, 220, 300, 90, ['No error: air flow', 'stops, valve holds the', 'demanded opening'], '#ecfdf5', GREEN, size=17)
s.ar(260, 320, 260, 343, A2); lab(s, 272, 337, 'Yes', GREEN, 'start', 17, 'bold')
s.box(90, 345, 340, 55, ['I/P: signal to air pressure'], '#ffffff', A2, size=18)
s.ar(260, 400, 260, 423, A2)
s.box(90, 425, 340, 55, ['Relay amplifies air volume'], '#ffffff', A2, size=18)
s.ar(260, 480, 260, 503, A2)
s.box(90, 505, 340, 55, ['Actuator moves the stem'], '#ffffff', A2, size=18)
s.pl([(90, 532), (55, 532), (55, 157), (88, 157)], A, 2.5)
rtext(s, 38, 345, 'Position feedback', A, 17)
s.box(480, 345, 300, 90, ['Example: 50 % commanded,', 'friction leaves 45 %:', 'positioner adds air'], L, A2, size=17)
s.box(480, 465, 300, 95, ['Acts like a small', 'PID controller', 'on the valve'], '#ffffff', A2, size=17)
fig(slug, 'control-valve-positioner-closed-loop-flowchart',
    'Control valve positioner closed loop flowchart from setpoint to feedback correction',
    'Diagram by Instrumentation Blog of the positioner servo loop: compare the 4 to 20 mA setpoint with stem position, then I/P, relay and actuator correct any error.',
    '1. What Is a Control Valve Positioner?', s.svg())

s = S(500, 'Control valve positioner signal conversion: 4, 12 and 20 mA to 3, 9 and 15 psi and 0, 50 and 100 percent open')
s.head('Control Valve Positioner: mA to psi to Travel', A2)
X = [150, 400, 650]
for x, t in zip(X, ['Control signal', 'Pneumatic output', 'Valve position']):
    lab(s, x, 76, t, A2, 'middle', 18, 'bold')
    rect(s, x - 18, 120, 36, 300, L, A2, 2, 6)
vals = [['4 mA', '3 psi', '0 % open'], ['12 mA', '9 psi', '50 % open'], ['20 mA', '15 psi', '100 % open']]
for (y, row) in zip([420, 270, 120], vals):
    for k, (x, v) in enumerate(zip(X, row)):
        circ(s, x, y, 8, A, '#ffffff', 2)
        lab(s, x + 26, y - 10, v, INK, 'start', 17, 'bold')
        if k < 2: s.ln(x + 18, y, X[k + 1] - 18, y, GREY, 2, '6 5')
lab(s, 400, 466, '50 % commanded, 45 % reached due to friction:', INK, 'middle', 17)
lab(s, 400, 490, 'the positioner raises pressure until 50 % is achieved', INK, 'middle', 17)
fig(slug, 'control-valve-positioner-signal-conversion-infographic',
    'Positioner signal conversion, 4 to 20 mA to 3 to 15 psi and valve opening percent',
    'Diagram by Instrumentation Blog of positioner signal conversion: 4, 12 and 20 mA give 3, 9 and 15 psi and 0, 50 and 100 percent valve opening.',
    '7. Example of Signal Conversion', s.svg())

# ================= 9. Analog vs digital signals =================
slug = 'analog-vs-digital-signals-instrumentation'
A, A2, L = '#0891b2', '#155e75', '#ecfeff'

s = S(520, 'Analog 4 to 20 mA two wire current loop wiring with 24 V supply, transmitter and 250 ohm input resistor')
s.head('Analog Signal: 4 to 20 mA Two Wire Loop Diagram', A2)
rect(s, 30, 60, 300, 370, '#ffffff', GREY, 2, 10, '8 6'); lab(s, 180, 85, 'Control room, DCS card', GREY, 'middle', 17, 'bold')
rect(s, 480, 150, 300, 210, '#ffffff', GREY, 2, 10, '8 6'); lab(s, 630, 175, 'Field', GREY, 'middle', 17, 'bold')
s.box(60, 110, 120, 90, ['24 V DC', 'supply'], L, A2, size=18)
lab(s, 190, 132, '+', A2, 'middle', 20, 'bold')
s.box(560, 200, 200, 110, ['Pressure', 'transmitter', '2 wire'], L, A2, size=18)
s.pl([(180, 140), (470, 140), (470, 230), (560, 230)], RED, 3, False)
s.pl([(560, 280), (250, 280)], INK, 3, False)
zz_v(s, 250, 280, 380, A2, 8, 12)
s.pl([(250, 380), (250, 400), (120, 400), (120, 200)], INK, 3, False)
lab(s, 270, 336, '250 Ω', A2, 'start', 18, 'bold')
lab(s, 230, 318, 'V = I × R', INK, 'end', 17); lab(s, 230, 342, '1 to 5 V', INK, 'end', 17, 'bold')
s.ar(330, 140, 400, 140, RED); lab(s, 400, 128, 'I = 4 to 20 mA', RED, 'middle', 17, 'bold')
lab(s, 400, 470, 'Live zero: 4 mA = 0 %, 20 mA = 100 %, under 3.6 mA = fault', INK, 'middle', 17)
lab(s, 400, 498, 'Current stays the same along the loop at 5 m or 500 m', INK, 'middle', 17)
fig(slug, 'analog-vs-digital-signals-4-20-ma-loop-diagram',
    'Analog 4 to 20 mA loop wiring diagram with supply, transmitter and 250 ohm resistor',
    'Diagram by Instrumentation Blog of the analog 4 to 20 mA two wire loop: the transmitter sets loop current and the DCS reads 1 to 5 V across 250 ohms.',
    'The 4-20 mA Current Loop: The Global Analog Standard', s.svg())

s = S(615, 'Flowchart for choosing analog 4 to 20 mA, HART, fieldbus or discrete signals in a process plant')
s.head('Choosing Analog vs Digital Signals Flowchart', A2)
s.dia(230, 110, 280, 110, ['On or off', 'state only?'], '#ffffff', A2, 18)
s.ar(370, 110, 448, 110, A2); lab(s, 409, 100, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(450, 70, 330, 80, ['Discrete DI or DO', '24 V DC, one bit'], L, A2, size=18)
s.ar(230, 165, 230, 203, A2); lab(s, 242, 190, 'No', RED, 'start', 17, 'bold')
s.dia(230, 260, 280, 110, ['Diagnostics or', 'remote config?'], '#ffffff', A2, 18)
s.ar(370, 260, 448, 260, A2); lab(s, 409, 250, 'No', RED, 'middle', 17, 'bold')
s.box(450, 215, 330, 90, ['4 to 20 mA analog', 'one value per pair,', 'multimeter checks'], L, A2, size=18)
s.ar(230, 315, 230, 353, A2); lab(s, 242, 340, 'Yes', GREEN, 'start', 17, 'bold')
s.dia(230, 410, 280, 110, ['Keep 4 to 20 mA', 'wiring and cards?'], '#ffffff', A2, 17)
s.ar(370, 410, 448, 410, A2); lab(s, 409, 400, 'Yes', GREEN, 'middle', 17, 'bold')
s.box(450, 365, 330, 90, ['HART on 4 to 20 mA', 'PV, SV, TV, QV plus', 'diagnostics'], L, A2, size=18)
s.ar(230, 465, 230, 493, A2); lab(s, 242, 486, 'No', RED, 'start', 17, 'bold')
s.box(60, 495, 720, 100, ['Fully digital fieldbus', 'Foundation Fieldbus or PROFIBUS PA: up to 32 devices per segment', 'Modbus RTU for meters, drives and analysers'], '#ffffff', A2, size=17)
fig(slug, 'analog-vs-digital-signals-selection-flowchart',
    'Flowchart choosing analog vs digital signals: DI DO, 4 to 20 mA, HART or fieldbus',
    'Diagram by Instrumentation Blog of how to choose a signal type: discrete DI and DO for on or off devices, 4 to 20 mA, HART or a fieldbus.',
    'How to Choose Between Analog and Digital Signals', s.svg())

s = S(510, 'Comparison chart of analog 4 to 20 mA and digital fieldbus signals: values, devices, resolution, faults, speed, cost')
s.head('Analog vs Digital Signals Comparison Chart', A2)
table(s, 30, 58, [(230, 'Criteria'), (250, 'Analog 4 to 20 mA'), (260, 'Digital fieldbus')],
      [['Values per pair', 'one PV', 'PV plus diagnostics'], ['Devices per pair', 'one', 'up to 32, FF H1'],
       ['Resolution', '12 to 16 bit, card', '15 to 16 bit, device'], ['Fault detection', 'under 3.6 mA', 'detailed fault codes'],
       ['Speed', 'continuous', 'HART about 2 per s'], ['Troubleshooting', 'multimeter', 'protocol tools'],
       ['Wiring cost', 'low', 'higher']], A, A2, L, 48, 17)
lab(s, 400, 482, 'HART puts digital FSK on top of the analog 4 to 20 mA signal', A2, 'middle', 18, 'bold')
fig(slug, 'analog-vs-digital-signals-comparison-chart',
    'Analog vs digital signals comparison chart for 4 to 20 mA and fieldbus instrumentation',
    'Diagram by Instrumentation Blog comparing analog 4 to 20 mA and digital fieldbus signals by values per pair, devices, resolution, fault detection, speed, troubleshooting and wiring cost.',
    'Analog vs Digital Signals: Side-by-Side Comparison', s.svg())

# ================= 10. Plate heat exchanger =================
slug = 'plate-heat-exchanger-working-principle'
A, A2, L = '#334155', '#1e293b', '#f1f5f9'
HOT, COLD = '#dc2626', '#2563eb'

s = S(545, 'Plate heat exchanger counterflow diagram with hot 60 to 40 C and cold 20 to 35 C in alternate channels')
s.head('Plate Heat Exchanger Counterflow Diagram', A2)
P = [110, 170, 230, 290, 350, 410, 470, 530]
for i in range(7):
    hot = i % 2 == 0
    rect(s, P[i], 120, 60, 300, '#fee2e2' if hot else '#dbeafe', '#ffffff', 0, 0)
rect(s, 70, 95, 30, 350, A, A2, 2, 3); rect(s, 540, 95, 30, 350, A, A2, 2, 3)
for x in P: s.ln(x, 120, x, 420, GREY, 3)
for i in range(7):
    m = P[i] + 30
    if i % 2 == 0:
        s.ar(m, 170, m, 370, HOT, 3)
        s.ar(m, 100, m, 118, HOT, 3); s.ln(m, 422, m, 440, HOT, 3)
    else:
        s.ar(m, 370, m, 170, COLD, 3)
s.ar(600, 100, 140, 100, HOT, 3)
s.ln(140, 440, 600, 440, HOT, 3)
for i in (1, 3, 5):
    m = P[i] + 30
    s.ln(m, 120, m, 80, '#ffffff', 9); s.ln(m, 120, m, 80, COLD, 3)
    s.ln(m, 420, m, 460, '#ffffff', 9); s.ln(m, 460, m, 422, COLD, 3)
s.ln(200, 80, 600, 80, COLD, 3); s.ln(200, 460, 600, 460, COLD, 3); s.ar(570, 80, 602, 80, COLD, 3); s.ar(570, 440, 602, 440, HOT, 3); s.ar(602, 460, 578, 460, COLD, 3)
lab(s, 610, 106, 'Hot in 60 °C', HOT, 'start', 17, 'bold'); lab(s, 610, 84, 'Cold out 35 °C', COLD, 'start', 17, 'bold')
lab(s, 610, 445, 'Hot out 40 °C', HOT, 'start', 17, 'bold'); lab(s, 610, 467, 'Cold in 20 °C', COLD, 'start', 17, 'bold')
lab(s, 85, 495, 'Pressure plate', A2, 'middle', 17, 'bold'); lab(s, 555, 495, 'Frame plate, ports', A2, 'middle', 17, 'bold')
lab(s, 400, 530, 'Hot and cold fluids flow in alternate channels and never mix', INK, 'middle', 17)
fig(slug, 'plate-heat-exchanger-counterflow-channels-diagram',
    'Plate heat exchanger counterflow diagram with hot and cold alternate channels',
    'Diagram by Instrumentation Blog of a plate heat exchanger with hot and cold fluids flowing in opposite directions through alternate channels between the frame and pressure plates.',
    'How a Plate Heat Exchanger Works', s.svg())

s = S(565, 'Plate heat exchanger fouling monitoring flowchart using differential pressure baseline, trend and alarm')
s.head('PHE Fouling Monitoring Flowchart With DP', A2)
s.box(60, 55, 360, 70, ['Commissioning: record', 'clean DP on each side'], L, A2, size=18)
s.ar(240, 125, 240, 148, A2)
s.box(60, 150, 360, 55, ['Trend DP on each side'], '#ffffff', A2, size=18)
s.ar(240, 205, 240, 228, A2)
s.dia(240, 290, 300, 120, ['DP up 20 to 50 %', 'above baseline?'], '#ffffff', A2, 17)
s.ar(390, 290, 468, 290, A2); lab(s, 429, 280, 'No', RED, 'middle', 17, 'bold')
s.box(470, 245, 310, 90, ['Keep trending; check', 'Q hot = Q cold with', 'RTDs and flow meters'], '#ffffff', A2, size=17)
s.ar(240, 350, 240, 378, A2); lab(s, 252, 372, 'Yes', GREEN, 'start', 17, 'bold')
s.box(60, 380, 360, 70, ['High DP alarm at', '150 % of baseline'], '#fff1f2', RED, size=18)
s.ar(240, 450, 240, 473, A2)
s.box(60, 475, 360, 75, ['Clean: open gasketed unit,', 'chemical clean brazed unit'], L, A2, size=18)
s.box(470, 380, 310, 170, ['Fouling causes', 'calcium carbonate', 'scale on cooling', 'water, biofouling in', 'open tower circuits'], '#ffffff', A2, size=17)
fig(slug, 'plate-heat-exchanger-fouling-dp-monitoring-flowchart',
    'Plate heat exchanger fouling detection flowchart using differential pressure baseline and alarm',
    'Diagram by Instrumentation Blog of fouling monitoring on a plate heat exchanger: record clean DP, trend each side and act on a 20 to 50 percent rise.',
    'Instrumentation on a PHE Circuit', s.svg())

s = S(540, 'Plate heat exchanger LMTD worked example with counterflow temperature profile, delta T1 25 and delta T2 20')
s.head('Plate Heat Exchanger LMTD Worked Example', A2)
def ty(T): return 440 - (T - 15) * 6.4
s.ln(80, 440, 400, 440, GREY, 2.5); s.ln(80, 440, 80, 110, GREY, 2.5)
for T in (20, 40, 60):
    s.ln(74, ty(T), 80, ty(T), GREY, 2); lab(s, 70, ty(T) + 6, str(T), INK, 'end')
s.ln(95, ty(60), 385, ty(40), HOT, 3.5); s.ln(95, ty(35), 385, ty(20), COLD, 3.5)
s.ar(200, ty(54.5) - 16, 280, ty(49) - 16, HOT, 2.5); s.ar(280, ty(26.1) + 16, 200, ty(30.2) + 16, COLD, 2.5)
s.ar(95, ty(60) + 3, 95, ty(35) - 3, INK, 2); s.ar(95, ty(35) - 3, 95, ty(60) + 3, INK, 2)
lab(s, 108, 240, 'ΔT1 = 25', INK, 'start', 17, 'bold')
s.ar(385, ty(40) + 3, 385, ty(20) - 3, INK, 2); s.ar(385, ty(20) - 3, 385, ty(40) + 3, INK, 2)
lab(s, 372, 352, 'ΔT2 = 20', INK, 'end', 17, 'bold')
lab(s, 240, 168, 'Hot 60 to 40 °C', HOT, 'middle', 17, 'bold'); lab(s, 240, 405, 'Cold 35 to 20 °C', COLD, 'middle', 17, 'bold')
lab(s, 240, 470, 'Position along the plates', INK, 'middle', 17); lab(s, 84, 100, '°C', INK, 'start', 17, 'bold')
card(s, 425, 60, 355, ['ΔT1 = 60 minus 35 = 25 °C', 'ΔT2 = 40 minus 20 = 20 °C', 'LMTD = (25 minus 20) ÷ ln(1.25)', '= 5 ÷ 0.223', '*LMTD ≈ 22.4 °C'], A2, L, 17, 31, 'LMTD, counterflow')
s.box(425, 290, 355, 110, ['Q = U × A × LMTD', 'U water to water PHE', '3,000 to 6,000 W/m²·K'], '#ffffff', A2, size=17)
s.box(425, 415, 355, 110, ['Approach temperature', 'PHE 1 to 3 °C,', 'shell and tube 5 to 10 °C'], '#fff1f2', HOT, size=17)
fig(slug, 'plate-heat-exchanger-lmtd-calculation-infographic',
    'Plate heat exchanger LMTD calculation example, counterflow 60 to 40 °C and 20 to 35 °C',
    'Diagram by Instrumentation Blog of the counterflow LMTD worked example: delta T1 of 25 °C and delta T2 of 20 °C give an LMTD of about 22.4 °C.',
    'Key Heat Transfer Formulas', s.svg())

main()
