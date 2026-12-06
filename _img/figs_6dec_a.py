import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'

def dot(s, x, y, c='#1a2b4a', r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke='#1a2b4a', sw=2.5, rx=0, extra=''):
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{extra}/>')

# ================= 1. Actual flow, standard flow, normal flow =================
slug = 'actual-flow-standard-flow-normal-flow'
A, A2, L = '#0f766e', '#134e4a', '#f0fdfa'

s = S(520, 'Same gas stated as actual flow in the pipe and as standard or normal flow at reference conditions')
s.head('One Gas Flow, Three Ways to State It', A2)
# pipe with dense molecules
rect(s, 40, 110, 300, 120, '#ccfbf1', A2, 3, 8)
import random; random.seed(4)
for i in range(46):
    dot(s, 55 + random.random() * 270, 122 + random.random() * 96, A, 4)
s.ar(150, 250, 230, 250, A2, 3)
s.t(190, 95, 'Pipe at operating conditions', 18, A2, 'bold')
s.t(190, 280, 'Gas flow direction', 17, GREY)
s.box(40, 300, 300, 100, ['Actual flow', 'Am³/h or ACFM', 'example 50 bar and 35°C'], L, A, size=18)
s.t(190, 430, 'Changes with every change', 17, GREY)
s.t(190, 454, 'in pressure or temperature', 17, GREY)
# reference boxes
s.box(470, 80, 300, 130, ['Standard flow', 'Sm³/h or SCFM', 'STP: 0°C', '100 kPa or 101.325 kPa'], '#ffffff', A, size=18)
s.box(470, 270, 300, 130, ['Normal flow', 'Nm³/h', 'NTP: 20°C', '101.325 kPa'], '#ffffff', A, size=18)
s.pl([(340, 160), (400, 160), (400, 145), (466, 145)], A2)
s.pl([(340, 190), (400, 190), (400, 335), (466, 335)], A2)
s.t(405, 245, 'correct', 17, A2, 'bold', 'start')
s.t(405, 268, 'to', 17, A2, 'bold', 'start')
s.box(470, 420, 300, 70, ['Same gas quantity,', 'fixed reference basis'], A, A2, '#ffffff', size=18)
s.t(190, 494, 'Billing uses standard or normal flow', 17, A2, 'bold')
fig(slug, 'actual-flow-vs-standard-normal-flow-diagram',
    'actual flow in the pipe compared with standard flow and normal flow reference conditions',
    'Diagram by Instrumentation Blog showing one gas flow stated as actual flow in Am³/h and corrected to STP as Sm³/h or to NTP as Nm³/h.',
    'Actual Flow vs Standard Flow vs Normal Flow', s.svg())

s = S(580, 'Flowchart converting actual gas flow to normal flow with absolute pressure and kelvin temperature')
s.head('Converting Actual Flow to Nm³/h', A2)
s.box(40, 60, 330, 66, ['1 Read actual flow', 'Q act in Am³/h'], L, A, size=18)
s.ar(205, 126, 205, 148)
s.box(40, 150, 330, 66, ['2 Pressure to absolute', 'P act in bar a'], L, A, size=18)
s.ar(205, 216, 205, 238)
s.box(40, 240, 330, 66, ['3 Temperature to kelvin', 'T act = °C + 273.15'], L, A, size=18)
s.ar(205, 306, 205, 330)
s.dia(205, 385, 290, 104, ['Reference', 'STP or NTP?'], '#ffffff', A2, size=18)
s.pl([(60, 385), (30, 385), (30, 470), (38, 470)], A2)
s.t(36, 375, 'STP', 17, A2, 'bold', 'start')
s.pl([(350, 385), (392, 385), (392, 470), (384, 470)], A2)
s.t(312, 375, 'NTP', 17, A2, 'bold', 'end')
s.box(40, 440, 160, 66, ['273.15 K', '1.01325 bar'], '#ffffff', A, size=17, bold_first=False)
s.box(212, 440, 172, 66, ['293.15 K', '1.01325 bar'], '#ffffff', A, size=17, bold_first=False)
s.pl([(120, 506), (120, 530), (410, 530), (410, 120), (426, 120)], A2)
s.ln(298, 506, 298, 530, A2, 2.5)
s.box(430, 60, 340, 120, ['4 Apply ideal gas ratio', 'Q ref = Q act', '× (P act ÷ P ref)', '× (T ref ÷ T act)'], A, A2, '#ffffff', size=18)
s.ar(600, 180, 600, 208)
s.box(430, 210, 340, 50, ['5 Report Nm³/h with basis'], L, A, size=18)
s.box(430, 300, 340, 130, ['Example, ideal gas', '100 Am³/h at 50 bar a', 'and 35°C to NTP', 'about 4,694 Nm³/h'], '#ffffff', A2, size=18)
s.t(600, 470, 'Real gas: also divide by', 17, GREY)
s.t(600, 494, 'compressibility Z', 17, GREY)
fig(slug, 'actual-flow-to-normal-flow-conversion-flowchart',
    'flowchart to convert actual flow to Nm³/h using absolute pressure and kelvin temperature',
    'Diagram by Instrumentation Blog of the steps to correct actual gas flow to NTP using absolute pressure, kelvin temperature and the ideal gas ratio.',
    'Why Flow Must Be Converted to Reference Conditions', s.svg())

s = S(540, 'Infographic of reference conditions, molar volumes and the mass of one cubic metre of air')
s.head('Reference Conditions at a Glance', A2)
cols = [('STP, IUPAC', '0°C', '100 kPa', '22.711'), ('STP, 1 atm', '0°C', '101.325 kPa', '22.414'), ('NTP', '20°C', '101.325 kPa', '24.055')]
for i, (n, t, p, v) in enumerate(cols):
    x = 40 + i * 250
    rect(s, x, 60, 220, 220, L, A, 2.5, 12)
    rect(s, x, 60, 220, 46, A, A, 2.5, 12)
    s.t(x + 110, 91, n, 19, '#ffffff', 'bold')
    s.t(x + 110, 140, t, 22, A2, 'bold')
    s.t(x + 110, 172, p, 19, A2)
    s.t(x + 110, 222, v + ' m³/kmol', 20, A, 'bold')
    s.t(x + 110, 252, 'molar volume', 17, GREY)
s.t(400, 318, 'One cubic metre of air holds very different amounts of gas', 18, A2, 'bold')
def cube(x, y, sz, fill, nd):
    rect(s, x, y, sz, sz, fill, A2, 2.5, 4)
    s.raw(f'<polyline points="{x},{y} {x+18},{y-18} {x+sz+18},{y-18} {x+sz+18},{y+sz-18} {x+sz},{y+sz}" fill="none" stroke="{A2}" stroke-width="2.5"/>')
    s.ln(x + sz, y, x + sz + 18, y - 18, A2, 2.5)
    random.seed(nd)
    for i in range(nd): dot(s, x + 8 + random.random() * (sz - 16), y + 8 + random.random() * (sz - 16), A, 3)
cube(110, 370, 110, '#ccfbf1', 90)
cube(500, 370, 110, '#ffffff', 4)
s.t(250, 405, 'about 112 kg', 22, A2, 'bold', 'start')
s.t(250, 435, 'at 100 bar, 40°C', 17, GREY, 'normal', 'start')
s.t(640, 405, 'about 1.3 kg', 22, A2, 'bold', 'start')
s.t(640, 435, 'at 1 atm, 0°C', 17, GREY, 'normal', 'start')
s.t(400, 522, 'State the reference: Nm³/h at NTP or Sm³/h at STP', 18, A, 'bold')
fig(slug, 'actual-flow-reference-conditions-molar-volume-infographic',
    'STP and NTP reference conditions with molar volume and mass of one cubic metre of air',
    'Diagram by Instrumentation Blog comparing STP and NTP reference conditions, their molar volumes, and the mass of one cubic metre of air at two conditions.',
    'Molar Volume at Reference Conditions', s.svg())

# ================= 2. Boost converter =================
slug = 'boost-converter-working-principle'
A, A2, L = '#7c3aed', '#4c1d95', '#f5f3ff'
ON, OFF = '#ea580c', GREEN

s = S(520, 'Boost converter circuit with inductor, MOSFET, diode and output capacitor showing ON and OFF current paths')
s.head('Boost Converter Current Paths', A2)
yt, yb = 160, 340
# battery
s.ln(80, yt, 80, 225); s.ln(80, 275, 80, yb)
s.ln(58, 225, 102, 225, A2, 4); s.ln(68, 240, 92, 240, A2, 4); s.ln(58, 255, 102, 255, A2, 4); s.ln(68, 270, 92, 270, A2, 4)
s.ln(80, 270, 80, 275)
s.t(52, 222, '+', 18, A2, 'bold')
s.t(80, 372, 'Vin 3.3 V', 18, A2, 'bold')
# top rail and inductor
s.ln(80, yt, 160, yt)
s.raw(f'<path d="M160 {yt} a17.5 17.5 0 0 1 35 0 a17.5 17.5 0 0 1 35 0 a17.5 17.5 0 0 1 35 0 a17.5 17.5 0 0 1 35 0" fill="none" stroke="{A2}" stroke-width="3"/>')
s.t(230, 205, 'L', 20, A2, 'bold')
s.ln(300, yt, 400, yt)
dot(s, 340, yt, A2)
# diode
s.raw(f'<polygon points="400,{yt-16} 400,{yt+16} 432,{yt}" fill="{A}" stroke="{A2}" stroke-width="2"/>')
s.ln(433, yt - 16, 433, yt + 16, A2, 3)
s.ln(433, yt, 690, yt)
s.t(416, 125, 'D', 20, A2, 'bold')
dot(s, 560, yt, A2); dot(s, 560, yb, A2)
# MOSFET switch
s.ln(340, yt, 340, 220)
rect(s, 318, 220, 44, 60, L, A2, 2.5, 4)
s.t(340, 257, 'Q', 20, A2, 'bold')
s.ln(340, 280, 340, yb)
s.ln(300, 250, 318, 250, A2, 2.5)
s.t(296, 256, 'gate', 17, GREY, 'normal', 'end')
# capacitor
s.ln(560, yt, 560, 238); s.ln(536, 238, 584, 238, A2, 4); s.ln(536, 254, 584, 254, A2, 4); s.ln(560, 254, 560, yb)
s.t(596, 252, 'Co', 20, A2, 'bold', 'start')
# load
s.ln(690, yt, 690, 205)
s.pl([(690, 205), (705, 213), (675, 228), (705, 243), (675, 258), (705, 273), (690, 281)], A2, 2.5, False)
s.ln(690, 281, 690, yb)
s.t(714, 248, 'Load', 18, A2, 'bold', 'start')
s.t(714, 272, '1 A', 17, GREY, 'normal', 'start')
s.ln(80, yb, 690, yb)
s.t(690, 140, 'Vout 12 V', 18, A2, 'bold')
# ON path
s.pl([(96, 175), (325, 175), (325, 205)], ON, 3, True, '8 5')
s.pl([(325, 296), (325, 325), (96, 325)], ON, 3, True, '8 5')
# OFF path
s.pl([(100, 128), (300, 128)], OFF, 3, True)
s.pl([(455, 175), (540, 175), (540, 220)], OFF, 3, True)
s.pl([(665, 175), (665, 205)], OFF, 3, True)
# legend
s.ln(40, 420, 90, 420, ON, 3, '8 5')
s.t(100, 426, 'ON for D × T: Q conducts, inductor current rises', 18, A2, 'normal', 'start')
s.ln(40, 460, 90, 460, OFF, 3)
s.t(100, 466, 'OFF for (1 minus D) × T: L adds to Vin, D conducts', 18, A2, 'normal', 'start')
s.t(400, 504, 'During ON the output capacitor alone feeds the load', 17, GREY)
fig(slug, 'boost-converter-on-off-current-path-diagram',
    'boost converter circuit diagram with ON and OFF current paths through inductor, MOSFET and diode',
    'Diagram by Instrumentation Blog of a boost converter: inductor current builds through the MOSFET when ON and flows through the diode to the load when OFF.',
    'How a Boost Converter Works: The 2-Phase Switching Cycle', s.svg())

s = S(560, 'Flowchart of boost converter design steps using the 3.3 V to 12 V, 1 A, 300 kHz example')
s.head('Boost Converter Design: 3.3 V to 12 V at 1 A', A2)
s.box(30, 56, 350, 62, ['1 Duty cycle', 'D = 1 minus 3.3 ÷ 12 = 0.725'], L, A, size=17)
s.ar(205, 118, 205, 140)
s.dia(205, 186, 250, 90, ['D below 0.85?'], '#ffffff', A2, size=18)
s.ar(330, 186, 438, 186); s.t(384, 176, 'No', 17, RED, 'bold')
s.box(440, 156, 330, 62, ['Raise Vin or', 'change topology'], '#fee2e2', RED, size=17)
s.ar(205, 231, 205, 254); s.t(222, 248, 'Yes', 17, GREEN, 'bold', 'start')
s.box(30, 256, 350, 62, ['2 Input current', 'Iin = 1 A ÷ 0.275 = 3.64 A'], L, A, size=17)
s.ar(205, 318, 205, 336)
s.box(30, 338, 350, 62, ['3 Ripple current', 'ΔIL = 0.30 × 3.64 = 1.09 A'], L, A, size=17)
s.ar(205, 400, 205, 418)
s.box(30, 420, 350, 62, ['4 Inductance', 'L = 7.32 µH, fit 10 µH'], L, A, size=17)
s.pl([(205, 482), (205, 504), (405, 504), (405, 287), (438, 287)], A2)
s.box(440, 256, 330, 62, ['5 Peak current', 'Ipeak = 3.64 + 0.545 = 4.19 A'], L, A, size=17)
s.ar(605, 318, 605, 336)
s.box(440, 338, 330, 62, ['6 MOSFET rating', '12 V × 1.3 = 15.6 V, use 20 V'], L, A, size=17)
s.ar(605, 400, 605, 418)
s.box(440, 420, 330, 62, ['7 Output capacitor', 'Co = 48.3 µF, fit 100 µF'], A, A2, '#ffffff', size=17)
s.t(400, 540, 'Rate L and Q for the 3.64 A input current, not the 1 A output', 17, A2, 'bold')
fig(slug, 'boost-converter-design-steps-flowchart',
    'boost converter design flowchart from duty cycle to inductor, MOSFET and capacitor selection',
    'Diagram by Instrumentation Blog of the boost converter design steps with the article example: 3.3 V to 12 V, 1 A, 300 kHz and 0.30 ripple ratio.',
    'Boost Converter Design Checklist', s.svg())

s = S(520, 'Graph of boost converter gain against duty cycle with the 72.5 percent example and the 0.85 limit')
s.head('Boost Converter Gain vs Duty Cycle', A2)
x0, x1, yb0, yt0 = 100, 520, 440, 90
def X(d): return x0 + d / 0.9 * (x1 - x0)
def Y(g): return yb0 - (g - 1) / 9 * (yb0 - yt0)
rect(s, X(0.85), yt0, X(0.9) - X(0.85), yb0 - yt0, '#fee2e2', '#fee2e2', 1)
s.ln(x0, yb0, x1, yb0, A2, 2.5); s.ln(x0, yb0, x0, yt0 - 10, A2, 2.5)
for d in (0, 0.2, 0.4, 0.6, 0.8):
    s.ln(X(d), yb0, X(d), yb0 + 6, A2, 2); s.t(X(d), yb0 + 26, f'{d:g}', 17, A2)
for g in (1, 4, 7, 10):
    s.ln(x0 - 6, Y(g), x0, Y(g), A2, 2); s.t(x0 - 12, Y(g) + 6, str(g), 17, A2, 'normal', 'end')
    if g > 1: s.ln(x0, Y(g), x1, Y(g), '#e5e7eb', 1)
pts = [(X(d / 100), Y(1 / (1 - d / 100))) for d in range(0, 91, 2)]
s.pl(pts, A, 3.5, False)
d0 = 0.725; g0 = 1 / (1 - d0)
s.ln(X(d0), yb0, X(d0), Y(g0), A2, 2, '6 4'); s.ln(x0, Y(g0), X(d0), Y(g0), A2, 2, '6 4')
dot(s, X(d0), Y(g0), RED, 7)
s.t(X(d0) - 10, Y(g0) - 14, 'D = 0.725, gain 3.64', 17, RED, 'bold', 'end')
s.t(X(0.875), yt0 + 24, 'above', 17, RED, 'bold')
s.t(X(0.875), yt0 + 46, '0.85', 17, RED, 'bold')
s.t((x0 + x1) / 2, yb0 + 54, 'Duty cycle D', 18, A2, 'bold')
s.raw(f'<text x="40" y="265" font-size="18" fill="{A2}" font-weight="bold" text-anchor="middle" transform="rotate(-90 40 265)">Gain Vout ÷ Vin</text>')
rect(s, 560, 90, 220, 350, L, A, 2.5, 12)
s.t(670, 126, 'Formula', 19, A2, 'bold')
s.t(670, 160, 'Vout = Vin ÷', 18, A2)
s.t(670, 184, '(1 minus D)', 18, A2)
s.ln(580, 206, 760, 206, A, 1.5)
s.t(670, 236, 'Example', 19, A2, 'bold')
s.t(670, 268, '3.3 V ÷ 0.275', 18, A2)
s.t(670, 296, '= 12 V', 22, A, 'bold')
s.t(670, 330, 'D = 72.5 %', 18, A2)
s.ln(580, 352, 760, 352, A, 1.5)
s.t(670, 382, 'Keep D below', 18, RED, 'bold')
s.t(670, 408, '0.85', 18, RED, 'bold')
fig(slug, 'boost-converter-output-voltage-gain-curve-infographic',
    'boost converter output voltage gain curve against duty cycle with 3.3 V to 12 V example',
    'Diagram by Instrumentation Blog plotting boost converter gain 1 divided by (1 minus D), marking the 72.5 percent example and the 0.85 duty cycle limit.',
    'Boost Converter Output Voltage Formula', s.svg())

# ================= 3. Calibration error calculation =================
slug = 'calibration-error-calculation'
A, A2, L = '#b45309', '#78350f', '#fffbeb'

s = S(520, 'Calibration test setup with pressure calibrator, transmitter and milliamp meter and the error calculation')
s.head('Calibration Error at the 7.5 bar Test Point', A2)
s.box(30, 70, 200, 110, ['Pressure', 'calibrator', 'applies 7.5 bar'], L, A, size=18)
s.ln(230, 125, 300, 125, A2, 7)
s.box(300, 70, 190, 110, ['Transmitter', '0 to 10 bar', '4 to 20 mA'], '#ffffff', A2, size=18)
s.box(570, 60, 200, 56, ['24 V DC supply'], '#ffffff', A2, size=17)
s.box(570, 136, 200, 70, ['mA meter', 'reads 16.090 mA'], L, A, size=17)
s.pl([(490, 100), (530, 100), (530, 88), (568, 88)], A2, 2.5, False)
s.pl([(490, 155), (530, 155), (530, 171), (568, 171)], A2, 2.5, False)
s.pl([(770, 88), (785, 88), (785, 171), (770, 171)], A2, 2.5, False)
s.t(130, 210, 'reference standard', 17, GREY)
s.t(395, 210, 'instrument under test', 17, GREY)
s.box(30, 260, 230, 110, ['Ideal output', '4 + 16 × 7.5 ÷ 10', '= 16.000 mA'], '#ffffff', A, size=18)
s.ar(260, 315, 286, 315)
s.box(288, 260, 224, 110, ['Error', '16.090 minus 16.000', '= 0.090 mA'], '#ffffff', A, size=18)
s.ar(512, 315, 538, 315)
s.box(540, 260, 230, 110, ['Percent of span', '0.090 ÷ 16 × 100', '= 0.56 %'], A, A2, '#ffffff', size=18)
s.box(130, 400, 540, 66, ['0.56 % is above the ± 0.5 % tolerance: FAIL'], '#fee2e2', RED, RED, size=19)
s.t(400, 500, 'Same error: 0.056 bar in units, 0.75 % of reading', 17, GREY)
fig(slug, 'calibration-error-calculation-test-setup-diagram',
    'calibration error calculation test setup with pressure calibrator, transmitter and mA meter',
    'Diagram by Instrumentation Blog of a 0 to 10 bar transmitter tested at 7.5 bar, giving 0.090 mA error or 0.56 percent of span, a fail.',
    'Percent of Span Calibration Error Calculation for 4 to 20 mA', s.svg())

s = S(530, 'Flowchart of the calibration error calculation procedure with as found test, pass or fail decision and as left run')
s.head('Calibration Error Calculation Procedure', A2)
steps = [['1 Note range', 'LRV, URV, tolerance basis'], ['2 Check the standard', 'about 4 to 1 better'],
         ['3 Run the test', '0 to 100 % up, then down'], ['4 Calculate errors', 'reading minus ideal, % span']]
for i, st in enumerate(steps):
    y = 56 + i * 82
    s.box(30, y, 340, 62, st, L, A, size=17)
    if i < 3: s.ar(200, y + 62, 200, y + 80)
s.dia(600, 343, 310, 104, ['Largest error', 'within tolerance?'], '#ffffff', A2, size=18)
s.ar(370, 343, 443, 343)
s.box(440, 160, 330, 70, ['5 Adjust zero and span', 'then rerun as left'], '#ffffff', A, size=17)
s.ar(600, 291, 600, 234); s.t(612, 270, 'No', 17, RED, 'bold', 'start')
s.pl([(440, 195), (400, 195), (400, 231), (374, 231)], A2)
s.ar(600, 395, 600, 438); s.t(612, 422, 'Yes', 17, GREEN, 'bold', 'start')
s.box(440, 440, 330, 70, ['6 Pass: record as found', 'and as left, return'], '#dcfce7', GREEN, size=17)
s.box(30, 420, 340, 90, ['As found example', 'max 0.56 % at 7.5 bar', 'down, so adjust'], '#fee2e2', RED, size=17)
fig(slug, 'calibration-error-calculation-procedure-flowchart',
    'calibration error calculation procedure flowchart with as found test, pass or fail and as left',
    'Diagram by Instrumentation Blog of the calibration procedure: record range and tolerance, run the up and down test, calculate errors and decide pass or fail.',
    'Step by Step Calibration Error Calculation Procedure', s.svg())

s = S(560, 'Bar chart of the five point up and down calibration errors against the 0.5 percent of span tolerance')
s.head('5 Point As Found Errors vs Tolerance', A2)
x0, x1, yb0 = 110, 700, 440
def Yc(v): return yb0 - v / 0.6 * 320
s.ln(x0, yb0, x1, yb0, A2, 2.5); s.ln(x0, yb0, x0, Yc(0.6) - 6, A2, 2.5)
for v in (0, 0.2, 0.4, 0.6):
    s.ln(x0 - 6, Yc(v), x0, Yc(v), A2, 2); s.t(x0 - 12, Yc(v) + 6, f'{v:.1f}', 17, A2, 'normal', 'end')
up = [0.13, 0.19, 0.31, 0.38, 0.50]; dn = [0.19, 0.31, 0.50, 0.56, 0.50]
ins = ['0', '2.5', '5', '7.5', '10']
for i in range(5):
    gx = x0 + 20 + i * 115
    for j, (v, c) in enumerate(((up[i], A), (dn[i], A2))):
        bx = gx + j * 48
        col = RED if (j == 1 and v > 0.5) else c
        rect(s, bx, Yc(v), 40, yb0 - Yc(v), col, col, 1)
        s.t(bx + 20, Yc(v) - 8, f'{v:.2f}', 17, col, 'bold')
    s.t(gx + 44, yb0 + 26, ins[i], 17, A2)
s.ln(x0, Yc(0.5), x1, Yc(0.5), RED, 2.5, '8 5')
s.t(x1 + 6, Yc(0.5) + 6, '0.5 %', 17, RED, 'bold', 'start')
s.t(x1 + 6, Yc(0.5) + 28, 'limit', 17, RED, 'bold', 'start')
s.t((x0 + x1) / 2, yb0 + 54, 'Input, bar', 18, A2, 'bold')
s.raw(f'<text x="40" y="280" font-size="18" fill="{A2}" font-weight="bold" text-anchor="middle" transform="rotate(-90 40 280)">Error, % of span</text>')
rect(s, x0 + 10, 64, 18, 18, A, A, 1); s.t(x0 + 36, 79, 'Up', 17, A2, 'normal', 'start')
rect(s, x0 + 90, 64, 18, 18, A2, A2, 1); s.t(x0 + 116, 79, 'Down', 17, A2, 'normal', 'start')
s.t(x1, 79, 'Hysteresis at 7.5 bar: 0.030 mA = 0.19 %', 17, A2, 'normal', 'end')
s.t(400, 540, 'Max 0.56 % at 7.5 bar going down is outside ± 0.5 %: FAIL', 18, RED, 'bold')
fig(slug, 'calibration-error-calculation-5-point-errors-chart',
    'five point up and down calibration errors in percent of span against 0.5 percent limit',
    'Diagram by Instrumentation Blog charting the as found errors of a 0 to 10 bar transmitter; the 0.56 percent downscale point at 7.5 bar fails.',
    'Solved 5 Point Calibration Error Calculation Example', s.svg())

# ================= 4. Communication protocols in DCS =================
slug = 'communication-protocols-in-dcs-systems'
A, A2, L = '#1d4ed8', '#1e3a8a', '#eff6ff'

s = S(590, 'DCS network layers from field protocols to the redundant control network and OPC UA')
s.head('Where Each Protocol Sits in a DCS', A2)
s.box(150, 50, 220, 48, ['MES and ERP'], '#ffffff', A2, size=18)
s.box(430, 50, 220, 48, ['Cloud and analytics'], '#ffffff', A2, size=18)
s.ln(260, 98, 260, 132, A, 3); s.ln(540, 98, 540, 132, A, 3); s.ln(260, 132, 640, 132, A, 3)
s.ln(640, 132, 640, 150, A, 3)
s.t(400, 124, 'OPC UA', 18, A, 'bold')
for i, n in enumerate(['Operator HMI', 'Engineering', 'Historian']):
    x = 60 + i * 240
    s.box(x, 150, 200, 50, [n], L, A, size=18)
    s.ln(x + 100, 200, x + 100, 242, A2, 2.5)
s.ln(40, 225, 760, 225, A, 4); s.ln(40, 242, 760, 242, '#60a5fa', 4)
s.t(40, 270, 'Redundant network A and B', 17, A2, 'bold', 'start')
s.ln(400, 242, 400, 290, A2, 2.5)
s.box(250, 290, 300, 56, ['DCS controllers, redundant'], A, A2, '#ffffff', size=18)
s.ln(400, 346, 400, 372, A2, 2.5); s.ln(90, 372, 710, 372, A2, 2.5)
field = [(['HART', '4 to 20 mA', 'plus FSK'], 'transmitters'), (['Modbus', 'RTU RS485', 'or TCP'], 'meters, VFDs'),
         (['Profibus', 'DP and PA'], 'remote I/O'), (['FOUNDATION', 'Fieldbus H1'], 'field devices'), (['Profinet,', 'EtherNet/IP'], 'drives, I/O')]
for i, (lines, ex) in enumerate(field):
    x = 20 + i * 155
    s.ln(x + 70, 372, x + 70, 400, A2, 2.5)
    s.box(x, 400, 140, 96, lines, '#ffffff', A, size=17)
    s.t(x + 70, 524, ex, 17, GREY)
s.t(400, 568, 'Field level: 4 to 20 mA plus digital, buses and industrial Ethernet', 17, A2, 'bold')
fig(slug, 'communication-protocols-in-dcs-systems-network-layers-diagram',
    'communication protocols in DCS systems from HART and Modbus field level up to OPC UA',
    'Diagram by Instrumentation Blog of DCS network layers: field protocols, redundant controllers and control network, operator stations, and OPC UA to MES and cloud.',
    'Why Communication Protocols are Important in DCS Systems', s.svg())

s = S(600, 'Troubleshooting flowchart for DCS communication faults covering wiring, baud rate, address, termination and grounding')
s.head('Troubleshooting a DCS Communication Fault', A2)
s.box(80, 48, 300, 46, ['Device lost or bad data'], A, A2, '#ffffff', size=18)
s.ar(230, 94, 230, 108)
dz = [(155, ['Wiring damaged', 'or loose?'], 'Yes', 'No', ['Repair cable, tighten', 'terminals']),
      (265, ['Baud rate and', 'address correct?'], 'No', 'Yes', ['Match baud rate, clear', 'address conflicts']),
      (375, ['Termination', 'correct?'], 'No', 'Yes', ['Terminator at each', 'segment end only']),
      (485, ['Grounding and', 'noise OK?'], 'No', 'Yes', ['Fix grounding, route', 'away from power cable'])]
for cy, q, side, down, fix in dz:
    s.dia(230, cy, 300, 92, q, '#ffffff', A2, size=17)
    s.ar(380, cy, 458, cy); s.t(418, cy - 10, side, 17, RED if side != 'Yes' else RED, 'bold')
    s.box(460, cy - 34, 310, 68, fix, L, A, size=17)
    if cy < 485:
        s.ar(230, cy + 46, 230, cy + 62); s.t(242, cy + 60, down, 17, GREEN, 'bold', 'start')
s.ar(230, 531, 230, 548); s.t(242, 546, 'Yes', 17, GREEN, 'bold', 'start')
s.box(60, 550, 340, 42, ['Check switches and power supply'], '#ffffff', A2, size=17)
fig(slug, 'communication-protocols-in-dcs-systems-troubleshooting-flowchart',
    'DCS communication troubleshooting flowchart for wiring, baud rate, address, termination and grounding faults',
    'Diagram by Instrumentation Blog of a step by step check for DCS communication faults: wiring, baud rate, address conflicts, termination, grounding, switches and power.',
    'Common Communication Problems in DCS Systems', s.svg())

s = S(500, 'HART FSK signal superimposed on a steady 12 mA analog current, 1200 Hz for one and 2200 Hz for zero')
s.head('How HART Rides on the 4 to 20 mA Loop', A2)
x0, bw, yc, amp = 80, 100, 260, 70
s.ln(x0 - 10, yc, x0 + 5 * bw + 10, yc, GREY, 2, '6 5')
s.t(x0 - 14, yc + 6, '12 mA', 17, A2, 'bold', 'end')
bits = [1, 0, 1, 1, 0]; ph = 0; pts = []
for i, b in enumerate(bits):
    cyc = 1 if b else 2200 / 1200
    for k in range(41):
        if i > 0 and k == 0: continue
        pts.append((x0 + i * bw + k * bw / 40, yc - amp * math.sin(ph + 2 * math.pi * cyc * k / 40)))
    ph += 2 * math.pi * cyc
    s.t(x0 + i * bw + bw / 2, 132, str(b), 24, A if b else '#ea580c', 'bold')
    s.t(x0 + i * bw + bw / 2, 160, '1200 Hz' if b else '2200 Hz', 17, GREY)
    if i: s.ln(x0 + i * bw, 172, x0 + i * bw, 350, '#cbd5e1', 1.5)
s.pl(pts, A, 3, False)
s.ln(x0 + 5 * bw + 30, yc - amp, x0 + 5 * bw + 30, yc + amp, A2, 2)
s.t(x0 + 5 * bw + 38, yc - 6, 'about', 17, A2, 'normal', 'start')
s.t(x0 + 5 * bw + 38, yc + 16, '± 0.5 mA', 17, A2, 'bold', 'start')
s.box(40, 380, 230, 96, ['Bell 202 FSK', '1 = 1200 Hz', '0 = 2200 Hz'], L, A, size=18)
s.box(285, 380, 230, 96, ['Averages to zero', 'analog value', 'unchanged'], L, A, size=18)
s.box(530, 380, 230, 96, ['About 1200 bit/s', 'tag, range and', 'diagnostics'], L, A, size=18)
fig(slug, 'communication-protocols-in-dcs-systems-hart-fsk-infographic',
    'HART FSK signal on a 4 to 20 mA current loop',
    'Diagram by Instrumentation Blog of HART frequency shift keying: 1200 Hz and 2200 Hz tones ride on the analog current and average to zero.',
    '1) HART Protocol', s.svg())

# ================= 5. Coriolis flow meter troubleshooting =================
slug = 'coriolis-flow-meter-troubleshooting'
A, A2, L = '#be123c', '#881337', '#fff1f2'

s = S(560, 'Coriolis flow meter installation with block valve, flexible spools, drive and pickoff coils, supports and back pressure valve')
s.head('Coriolis Meter Installation Checkpoints', A2)
yp = 300
s.ln(20, yp, 300, yp, A2, 12); s.ln(500, yp, 780, yp, A2, 12)
def bowtie(x, y):
    s.raw(f'<polygon points="{x-18},{y-16} {x-18},{y+16} {x+18},{y-16} {x+18},{y+16}" fill="#ffffff" stroke="{A2}" stroke-width="2.5"/>')
    s.ln(x, y, x, y - 30, A2, 2.5); s.ln(x - 12, y - 30, x + 12, y - 30, A2, 3)
bowtie(90, yp); bowtie(700, yp)
for x in (190, 580):
    rect(s, x, yp - 16, 50, 32, '#fde68a', A2, 2, 4)
    s.pl([(x + 8, yp - 16), (x + 15, yp + 16), (x + 25, yp - 16), (x + 35, yp + 16), (x + 42, yp - 16)], A2, 1.5, False)
rect(s, 300, 200, 200, 130, L, A, 2.5, 10)
for off in (0, 14):
    s.pl([(300, yp - 4 + off / 3), (322 + off, yp - 4 + off / 3), (322 + off, 222 + off), (478 - off, 222 + off), (478 - off, yp - 4 + off / 3), (500, yp - 4 + off / 3)], A, 3, False)
rect(s, 386, 236, 28, 18, A2, A2, 1, 3)
rect(s, 340, 256, 20, 26, '#ffffff', A2, 2, 3); rect(s, 440, 256, 20, 26, '#ffffff', A2, 2, 3)
s.ln(400, 200, 400, 160, A2, 2.5)
s.box(320, 110, 160, 50, ['Transmitter'], '#ffffff', A2, size=18)
for x in (275, 525):
    s.raw(f'<polygon points="{x},{yp+8} {x-16},{yp+44} {x+16},{yp+44}" fill="#e5e7eb" stroke="{A2}" stroke-width="2"/>')
s.ar(150, 250, 250, 250, A2, 2.5); s.t(150, 240, 'flow', 17, GREY, 'normal', 'start')
s.ln(540, 190, 414, 245, A, 2); s.ln(255, 200, 340, 266, A, 2)
num(s, 90, 240, 1, A); num(s, 215, 345, 2, A); num(s, 540, 190, 3, A)
num(s, 255, 200, 4, A); num(s, 525, 375, 5, A); num(s, 700, 240, 6, A)
leg = ['1 Block valve: zero at dead stop', '2 Flexible spools both sides', '3 Drive coil at resonance',
       '4 Pickoff coils sense phase', '5 Supports, no pipe strain', '6 Back pressure valve stops flashing']
for i, t in enumerate(leg):
    s.t(40 + (i % 2) * 390, 430 + (i // 2) * 34, t, 18, A2, 'normal', 'start')
s.t(400, 540, 'Keep pumps and compressors isolated within 3 m of the meter', 17, GREY)
fig(slug, 'coriolis-flow-meter-troubleshooting-installation-diagram',
    'coriolis flow meter troubleshooting installation diagram with spools, supports and back pressure valve',
    'Diagram by Instrumentation Blog of a Coriolis meter installation showing block valve, flexible spools, drive and pickoff coils, supports and a downstream back pressure valve.',
    'How Coriolis Meters Fail: What Technicians Get Wrong', s.svg())

s = S(580, 'Flowchart of the correct Coriolis meter re zero procedure with leak by and zero offset checks')
s.head('Re Zeroing a Coriolis Meter Correctly', A2)
s.box(30, 52, 340, 56, ['1 Close upstream block valve'], L, A, size=17)
s.ar(200, 108, 200, 124)
s.dia(200, 172, 300, 92, ['Leak by', 'confirmed zero?'], '#ffffff', A2, size=17)
s.ar(350, 172, 438, 172); s.t(394, 162, 'No', 17, RED, 'bold')
s.box(440, 138, 330, 68, ['Fix or isolate the valve,', 'do not zero yet'], '#fee2e2', RED, size=17)
s.ar(200, 218, 200, 236); s.t(212, 232, 'Yes', 17, GREEN, 'bold', 'start')
st = [['2 Stabilise temperature', 'meter at fluid temperature'], ['3 Tubes full at pressure', 'no air pockets'],
      ['4 Start zero, 30 to 120 s', 'touch nothing'], ['5 Record zero offset', 'in microseconds']]
for i, t in enumerate(st):
    y = 238 + i * 82
    s.box(30, y, 340, 62, t, L, A, size=17)
    if i < 3: s.ar(200, y + 62, 200, y + 80)
s.pl([(370, 515), (410, 515), (410, 420), (443, 420)], A2)
s.dia(600, 420, 310, 100, ['Within 10 to 20 µs', 'of factory zero?'], '#ffffff', A2, size=17)
s.ar(600, 370, 600, 334); s.t(612, 358, 'No', 17, RED, 'bold', 'start')
s.box(440, 262, 330, 70, ['Check pipe stress,', 'supports and coating'], '#fee2e2', RED, size=17)
s.ar(600, 470, 600, 496); s.t(612, 490, 'Yes', 17, GREEN, 'bold', 'start')
s.box(440, 498, 330, 56, ['Accept the new zero'], '#dcfce7', GREEN, size=17)
fig(slug, 'coriolis-flow-meter-troubleshooting-re-zero-flowchart',
    'Coriolis flow meter re zero flowchart with leak by check and zero offset check',
    'Diagram by Instrumentation Blog of the five step Coriolis re zero procedure, from confirming no leak by to comparing the zero offset with the factory value.',
    'How to Re Zero a Coriolis Flow Meter Correctly', s.svg())

s = S(580, 'Infographic table of six Coriolis meter faults with the key sign and the first action for each')
s.head('6 Coriolis Faults: Sign and First Action', A2)
cx = [20, 225, 500, 780]
heads = ['Fault', 'Key sign', 'First action']
rect(s, 20, 56, 760, 44, A, A, 1)
for i, h in enumerate(heads): s.t((cx[i] + cx[i + 1]) / 2, 85, h, 18, '#ffffff', 'bold')
rows = [('Zero drift', ['Reads flow at', 'dead stop'], ['Shut in, confirm no', 'leak by, re zero']),
        ('Erratic output', ['Density also erratic,', 'drive gain rising'], ['Look for gas, add', 'back pressure valve']),
        ('Meter stall', ['Drive gain at 100 %', 'output to failsafe'], ['Purge gas slugs,', 'check for blockage']),
        ('Density low', ['2 to 5 % below the', 'known fluid value'], ['Check temperature input', 'and micro bubbles']),
        ('Mass flow low', ['Steady 1 to 5 % low', 'not erratic'], ['Verify FCF, check', 'for coating']),
        ('Vibration alarm', ['Worse when nearby', 'pumps are running'], ['Flexible spools,', 'isolate machinery'])]
for r, (f, sg, ac) in enumerate(rows):
    y = 100 + r * 66
    rect(s, 20, y, 760, 66, L if r % 2 == 0 else '#ffffff', '#fecdd3', 1)
    s.t(122, y + 39, f, 18, A2, 'bold')
    for j, lines in ((1, sg), (2, ac)):
        for k, ln_ in enumerate(lines):
            s.t((cx[j] + cx[j + 1]) / 2, y + 28 + k * 22, ln_, 17, A2)
s.ln(225, 100, 225, 496, '#fecdd3', 1); s.ln(500, 100, 500, 496, '#fecdd3', 1)
s.box(20, 512, 760, 56, ['Zero error cost: 1 % on 1000 kg/min = 10 kg/min = 14,400 kg per day'], '#ffffff', A, A2, size=17)
fig(slug, 'coriolis-flow-meter-troubleshooting-fault-signs-infographic',
    'six Coriolis meter faults with the key symptom and first corrective action',
    'Diagram by Instrumentation Blog listing six common Coriolis meter faults, the sign that identifies each one, and the first corrective action to take.',
    '6 Common Coriolis Flow Meter Faults: Causes and Fixes', s.svg())

# ================= 6. CT burden =================
slug = 'ct-burden-calculation-va'
A, A2, L = '#0e7490', '#164e63', '#ecfeff'

s = S(540, 'CT secondary loop with 50 m lead cable, test terminal block and relay, showing each burden in VA')
s.head('What Makes Up CT Burden: 5 A Example', A2)
s.ln(100, 60, 100, 300, A2, 6)
s.t(100, 320, 'Primary', 17, GREY)
s.raw(f'<ellipse cx="100" cy="180" rx="46" ry="18" fill="none" stroke="{A}" stroke-width="8"/>')
s.t(160, 140, 'CT, 5 A secondary', 17, A2, 'bold', 'start')
s.pl([(140, 186), (180, 186), (180, 200), (560, 200)], A2, 2.5, False)
s.pl([(132, 172), (200, 172), (200, 224), (560, 224)], A2, 2.5, False)
s.ar(300, 186, 400, 186, A, 2); s.ar(400, 238, 300, 238, A, 2)
s.t(350, 262, '50 m out, 50 m back, 2.5 mm² copper', 17, A2, 'normal')
rect(s, 560, 188, 40, 48, '#e5e7eb', A2, 2, 3)
s.t(580, 266, 'TTB', 17, GREY)
s.ln(600, 200, 640, 200); s.ln(600, 224, 640, 224)
s.box(640, 170, 140, 80, ['Relay', '1 VA'], L, A, size=18)
x0, sc = 80, 600 / 20
rect(s, x0, 330, 17.54 * sc, 50, A, A2, 1.5)
rect(s, x0 + 17.54 * sc, 330, 1 * sc, 50, '#f59e0b', A2, 1.5)
s.ln(x0 + 20 * sc, 316, x0 + 20 * sc, 394, RED, 3, '6 4')
s.t(x0 + 20 * sc, 412, '20 VA', 17, RED, 'bold')
s.t(x0 + 8.77 * sc, 362, 'Lead loop 17.54 VA', 18, '#ffffff', 'bold')
s.t(x0 + 18.04 * sc, 316, 'Relay 1', 17, '#b45309', 'bold')
s.t(400, 450, 'R loop = 2 × 50 ÷ (57 × 2.5) = 0.702 Ω, lead VA = 5² × 0.702', 17, A2)
s.t(400, 482, 'Total 18.54 VA, so choose a 20 VA CT', 19, A2, 'bold')
s.t(400, 514, 'The leads take almost 95 percent of the burden', 17, GREY)
fig(slug, 'ct-burden-secondary-loop-lead-relay-diagram',
    'CT burden secondary loop with 50 m lead cable, test terminals and 1 VA relay',
    'Diagram by Instrumentation Blog of a 5 A CT secondary loop where 50 m of 2.5 mm² copper adds 17.54 VA to a 1 VA relay.',
    'Components of Total CT Burden', s.svg())

s = S(560, 'Flowchart of six steps to size CT burden with the 5 A, 50 m example and the ALF check')
s.head('6 Steps to Size CT Burden', A2)
st = [['1 List every device', 'relay 1 VA at 5 A'], ['2 Measure the route', '50 m one way'],
      ['3 Lead loop', '2 × 50 ÷ (57 × 2.5) = 0.702 Ω'], ['4 Add all loads', '1 + 17.54 = 18.54 VA']]
for i, t in enumerate(st):
    y = 56 + i * 90
    s.box(30, y, 350, 64, t, L, A, size=17)
    if i < 3: s.ar(205, y + 64, 205, y + 88)
s.pl([(205, 390), (205, 412), (405, 412), (405, 88), (438, 88)], A2)
s.box(440, 56, 330, 64, ['5 Select rated VA', 'next standard: 20 VA'], L, A, size=17)
s.ar(605, 120, 605, 140)
s.dia(605, 192, 300, 100, ['6 Actual ALF covers', 'fault current?'], '#ffffff', A2, size=17)
s.ar(605, 242, 605, 268); s.t(617, 262, 'Yes', 17, GREEN, 'bold', 'start')
s.box(440, 270, 330, 56, ['CT core accepted'], '#dcfce7', GREEN, size=17)
s.pl([(455, 192), (420, 192), (420, 370), (438, 370)], A2); s.t(430, 182, 'No', 17, RED, 'bold', 'end')
s.box(440, 340, 330, 64, ['Raise VA, use 1 A', 'or thicker cable'], '#fee2e2', RED, size=17)
s.box(30, 440, 740, 96, ['ALF example: 5P20, 15 VA core, Rct 0.2 Ω', 'Fa = 20 × (5 + 15) ÷ (5 + 18.54) = 16.99', 'so only about 17 times rated current, not 20'], '#ffffff', A2, size=17)
fig(slug, 'ct-burden-sizing-steps-flowchart',
    'CT burden sizing flowchart from device list and lead loop to VA rating and ALF check',
    'Diagram by Instrumentation Blog of the six CT burden sizing steps with the 5 A, 50 m, 2.5 mm² example and the actual ALF check.',
    '6 Proven Steps to Size CT Burden', s.svg())

s = S(500, 'Bar comparison of CT burden for 5 A and 1 A secondaries on the same 50 m cable')
s.head('5 A vs 1 A Secondary on the Same Cable', A2)
x0, sc = 150, 600 / 20
for y, lead, dev, rate, lab in ((110, 17.54, 1.0, 20, '5 A'), (250, 0.70, 0.5, 2.5, '1 A')):
    s.t(x0 - 20, y + 34, lab, 24, A2, 'bold', 'end')
    rect(s, x0, y, lead * sc, 50, A, A2, 1.5)
    rect(s, x0 + lead * sc, y, dev * sc, 50, '#f59e0b', A2, 1.5)
    s.ln(x0 + rate * sc, y - 14, x0 + rate * sc, y + 64, RED, 3, '6 4')
    tot = lead + dev
    s.t(x0 + rate * sc, y + 86, f'{rate:g} VA CT', 17, RED, 'bold')
    if lab == '5 A':
        s.t(x0 + lead * sc / 2, y + 32, 'leads 17.54 VA', 18, '#ffffff', 'bold')
        s.t(x0, y + 86, 'plus relay 1 VA = 18.54 VA', 17, A2, 'normal', 'start')
    else:
        s.t(x0 + 140, y + 32, 'leads 0.70 VA plus relay 0.5 VA = 1.20 VA', 17, A2, 'normal', 'start')
s.ln(x0, 380, x0 + 600, 380, A2, 2)
for v in (0, 5, 10, 15, 20):
    s.ln(x0 + v * sc, 380, x0 + v * sc, 388, A2, 2); s.t(x0 + v * sc, 408, str(v), 17, A2)
s.t(x0 + 300, 434, 'VA', 17, A2, 'bold')
s.box(60, 448, 680, 44, ['Lead VA = I² × 0.702 Ω, so a 1 A secondary has 25 times less lead loss'], L, A, size=17)
fig(slug, 'ct-burden-5a-vs-1a-secondary-comparison-chart',
    'CT burden of 5 A and 1 A secondary compared on the same 50 m cable',
    'Diagram by Instrumentation Blog comparing CT burden: 18.54 VA on a 5 A secondary against 1.20 VA on a 1 A secondary with the same 50 m cable.',
    'Choosing Between 1 A and 5 A Secondary', s.svg())

# ================= 7. Displacer level transmitter =================
slug = 'displacer-level-transmitter-working-principle'
A, A2, L = '#4d7c0f', '#365314', '#f7fee7'
LIQ = '#bfdbfe'

s = S(560, 'Caged displacer level transmitter with vessel, external cage, displacer, torque tube arm and transmitter head')
s.head('Caged Displacer Level Transmitter', A2)
ylev = 300
rect(s, 40, 70, 170, 420, '#ffffff', A2, 3, 14)
rect(s, 43, ylev, 164, 187, LIQ, LIQ, 0)
s.t(125, 110, 'Vessel', 18, A2, 'bold')
for y in (140, 440): s.ln(210, y, 330, y, A2, 10)
rect(s, 330, 110, 80, 360, '#ffffff', A2, 3, 6)
rect(s, 333, ylev, 74, 167, LIQ, LIQ, 0)
s.ln(40, ylev, 210, ylev, '#1d4ed8', 2.5, '8 5'); s.ln(330, ylev, 410, ylev, '#1d4ed8', 2.5, '8 5')
s.ln(370, 100, 370, 170, A2, 2.5)
rect(s, 352, 170, 36, 250, '#a3a3a3', A2, 2.5, 6)
s.ln(370, 100, 450, 100, A2, 4)
rect(s, 440, 82, 90, 36, '#d9f99d', A2, 2.5, 4)
s.ln(530, 100, 560, 100, A2, 4)
s.box(560, 60, 210, 80, ['Transmitter head', '4 to 20 mA'], L, A, size=18)
s.ar(370, 200, 370, 262, '#ffffff', 3); s.t(322, 238, 'W', 20, RED, 'bold', 'end')
s.ar(370, 405, 370, 340, '#ffffff', 3); s.t(322, 380, 'Fb', 20, '#1d4ed8', 'bold', 'end')
num(s, 370, 440 - 4, 1, A); num(s, 440, 200, 2, A); num(s, 485, 145, 3, A); num(s, 125, ylev - 22, 4, A); num(s, 665, 165, 5, A)
leg = ['1 Displacer, heavier than liquid', '2 External cage', '3 Torque tube and arm', '4 Liquid level', '5 Transmitter head']
for i, t in enumerate(leg): s.t(470, 250 + i * 34, t, 18, A2, 'normal', 'start')
s.t(400, 530, 'Level rises, Fb grows, apparent weight Wa = W minus Fb falls', 18, A2, 'bold')
fig(slug, 'displacer-level-transmitter-working-principle-cage-diagram',
    'displacer level transmitter working principle with cage, displacer, torque tube and buoyant force',
    'Diagram by Instrumentation Blog of a caged displacer: rising level increases buoyant force Fb and lowers the apparent weight sensed by the torque tube.',
    'Torque Tube vs Spring/LVDT Displacer Designs', s.svg())

s = S(570, 'Flowchart of calibrating a displacer level transmitter with water for a 0.85 specific gravity process fluid')
s.head('Water Calibration for an SG 0.85 Fluid', A2)
s.box(30, 54, 350, 62, ['1 Note design fluid', 'specific gravity 0.85'], L, A, size=17)
s.ar(205, 116, 205, 134)
s.box(30, 136, 350, 62, ['2 Equivalent water level', 'level × 0.85 ÷ 1.0'], L, A, size=17)
s.ar(205, 198, 205, 216)
s.box(30, 218, 350, 62, ['3 100 % on water', '0.85 of displacer length'], L, A, size=17)
s.ar(205, 280, 205, 296)
s.dia(205, 344, 300, 92, ['Wet or dry', 'calibration?'], '#ffffff', A2, size=17)
s.ar(205, 390, 205, 412); s.t(217, 406, 'Wet', 17, A2, 'bold', 'start')
s.box(30, 414, 350, 62, ['Cage drained to 0 %', 'set 4 mA'], '#ffffff', A, size=17)
s.ar(205, 476, 205, 494)
s.box(30, 496, 350, 62, ['Water to 0.85 of length', 'set 20 mA'], A, A2, '#ffffff', size=17)
s.ar(355, 344, 438, 344); s.t(396, 334, 'Dry', 17, A2, 'bold')
s.box(440, 310, 330, 80, ['Hang displacer on a scale', 'pull up by the', 'calculated force'], '#ffffff', A, size=17)
s.ar(605, 390, 605, 412)
s.box(440, 414, 330, 62, ['Set 4 mA and 20 mA', 'at the two forces'], A, A2, '#ffffff', size=17)
s.box(440, 54, 330, 226, ['Why correct?', 'Water is denser, so a', 'full column of water', 'gives more buoyancy than', 'the 0.85 SG fluid the', 'transmitter expects'], '#ffffff', A2, size=17)
fig(slug, 'displacer-level-transmitter-working-principle-calibration-flowchart',
    'displacer level transmitter water calibration flowchart for a 0.85 specific gravity fluid',
    'Diagram by Instrumentation Blog of displacer calibration with water: find the equivalent water level for SG 0.85, then set 4 and 20 mA wet or dry.',
    'Calibrating a Displacer Level Transmitter', s.svg())

s = S(520, 'Buoyant force and apparent weight worked example for a 38 mm displacer submerged 0.3 m')
s.head('Buoyant Force Worked Example', A2)
rect(s, 60, 230, 200, 250, LIQ, '#1d4ed8', 2, 0)
s.ln(60, 230, 260, 230, '#1d4ed8', 2.5, '8 5')
s.ln(160, 60, 160, 90, A2, 2.5)
rect(s, 142, 90, 36, 330, '#a3a3a3', A2, 2.5, 6)
s.raw(f'<line x1="122" y1="233" x2="122" y2="417" stroke="{A2}" stroke-width="2" marker-end="url(#ah)" marker-start="url(#ah)"/>')
s.t(114, 330, 'h 0.3 m', 17, A2, 'bold', 'end')
s.t(188, 112, 'dia 38 mm', 17, A2, 'bold', 'start')
s.t(160, 470, 'ρ = 850 kg/m³', 18, '#1d4ed8', 'bold')
steps = [['Area', 'A = π × 0.019² = 0.001134 m²'], ['Buoyant force', 'Fb = 850 × 9.81 × 0.001134 × 0.3', '= 2.84 N'],
         ['Apparent weight', 'Wa = 25 minus 2.84 = 22.16 N']]
ys = [70, 166, 290]; hs = [74, 102, 74]
for (t, y, h) in zip(steps, ys, hs):
    s.box(300, y, 470, h, t, L, A, size=18)
s.ar(535, 144, 535, 164); s.ar(535, 268, 535, 288)
x0, sc = 300, 470 / 25
rect(s, x0, 400, 25 * sc, 30, '#d4d4d4', A2, 1.5); s.t(x0 + 8, 421, 'W in air 25 N', 17, A2, 'bold', 'start')
rect(s, x0, 440, 22.16 * sc, 30, A, A2, 1.5); s.t(x0 + 8, 461, 'Wa 22.16 N', 17, '#ffffff', 'bold', 'start')
s.t(x0 + 22.16 * sc + 6, 461, '2.84 N', 17, '#1d4ed8', 'bold', 'start')
s.t(535, 500, 'The transmitter reads the 2.84 N loss', 17, GREY)
fig(slug, 'displacer-level-transmitter-working-principle-buoyancy-infographic',
    'displacer buoyant force and apparent weight example with 38 mm displacer in 850 kg/m³ liquid',
    'Diagram by Instrumentation Blog working the article example: a 38 mm displacer submerged 0.3 m in 850 kg/m³ liquid gives 2.84 N and 22.16 N.',
    'Buoyant Force and Apparent Weight Formula', s.svg())

# ================= 8. DSP vs DAC =================
slug = 'dsp-vs-dac-differences'
A, A2, L = '#c026d3', '#701a75', '#fdf4ff'

s = S(470, 'Signal chain with analog input, ADC, DSP, DAC and analog output, showing where DSP and DAC work')
s.head('DSP vs DAC in One Signal Chain', A2)
names = [('Analog in', 'sensor, sound'), ('ADC', 'samples to bits'), ('DSP', 'filters, computes'), ('DAC', 'bits to voltage'), ('Analog out', 'speaker, loop')]
for i, (n, sub) in enumerate(names):
    x = 20 + i * 156
    dig = 1 <= i <= 3
    rect(s, x, 130, 136, 130, L if dig else '#ffffff', A if dig else A2, 2.5, 10)
    s.t(x + 68, 290, n, 19, A2, 'bold'); s.t(x + 68, 314, sub, 17, GREY)
    if i < 4: s.ar(x + 136, 195, x + 154, 195)
    cx, cy = x + 68, 195
    if i in (0, 4):
        s.pl([(cx - 55 + k * 2.75, cy - 38 * math.sin(k / 40 * 2 * math.pi)) for k in range(41)], A2, 3, False)
    elif i == 1:
        s.ln(cx - 55, cy, cx + 55, cy, '#cbd5e1', 1.5)
        for k in range(9):
            xx = cx - 52 + k * 13; yy = cy - 38 * math.sin(k / 8 * 2 * math.pi)
            s.ln(xx, cy, xx, yy, A, 2); dot(s, xx, yy, A, 4)
    elif i == 2:
        for k, b in enumerate(['1011', '0110', '1101']): s.t(cx, cy - 22 + k * 26, b, 18, A2, 'bold')
    else:
        pts = []
        for k in range(8):
            v = -38 * math.sin((k + 0.5) / 8 * 2 * math.pi); xx = cx - 52 + k * 13
            pts += [(xx, cy + v), (xx + 13, cy + v)]
        s.pl(pts, A, 3, False)
s.ln(176, 112, 644, 112, A, 2.5)
s.ln(176, 112, 176, 124, A, 2.5); s.ln(644, 112, 644, 124, A, 2.5)
s.t(410, 100, 'Digital domain', 18, A, 'bold')
s.box(40, 350, 340, 90, ['DSP', 'computes on digital data,', 'reprogrammable, more power'], L, A, size=17)
s.box(420, 350, 340, 90, ['DAC', 'converts one value to analog,', 'fixed function, less power'], L, A, size=17)
fig(slug, 'dsp-vs-dac-signal-chain-diagram',
    'DSP vs DAC in a signal chain from ADC through DSP to DAC and analog output',
    'Diagram by Instrumentation Blog of the ADC, DSP and DAC signal chain: the DSP processes digital samples and the DAC rebuilds the analog output.',
    'Signal Chain: ADC, DSP and DAC Working Together', s.svg())

s = S(540, 'Decision flowchart for whether a design needs a DSP, a DAC or both')
s.head('Do You Need a DSP, a DAC or Both?', A2)
s.box(60, 50, 340, 48, ['Digital data in the design'], A, A2, '#ffffff', size=18)
s.ar(230, 98, 230, 116)
s.dia(230, 172, 340, 108, ['Must the data be', 'filtered or analysed?'], '#ffffff', A2, size=17)
s.ar(400, 172, 458, 172); s.t(428, 162, 'Yes', 17, GREEN, 'bold')
s.box(460, 132, 310, 80, ['Add a DSP', 'algorithm can change', 'without new hardware'], L, A, size=17)
s.pl([(615, 212), (615, 252), (230, 252)], A2, 2.5, False)
s.ar(230, 226, 230, 282); s.t(242, 244, 'No', 17, RED, 'bold', 'start')
s.dia(230, 338, 340, 108, ['Must the output drive', 'an analog load?'], '#ffffff', A2, size=17)
s.ar(400, 338, 458, 338); s.t(428, 328, 'Yes', 17, GREEN, 'bold')
s.box(460, 298, 310, 80, ['Add a DAC', 'match bits to the', 'real accuracy need'], L, A, size=17)
s.ar(230, 392, 230, 420); s.t(242, 412, 'No', 17, RED, 'bold', 'start')
s.box(60, 422, 340, 56, ['Digital output only'], '#ffffff', A2, size=17)
s.box(460, 422, 310, 98, ['If both are used', 'chain is ADC, DSP,', 'then DAC'], A, A2, '#ffffff', size=17)
s.ar(615, 378, 615, 420)
fig(slug, 'dsp-vs-dac-selection-flowchart',
    'flowchart to decide between a DSP, a DAC or both in a design',
    'Diagram by Instrumentation Blog of a simple decision: add a DSP when data must be processed and a DAC when the output must be analog.',
    'Where DSP and DAC Are Actually Used', s.svg())

s = S(540, 'DAC resolution infographic with a 3 bit staircase and a table of levels and step size at 5 V')
s.head('DAC Resolution and Step Size', A2)
x0, yb0, w = 60, 380, 300
s.ln(x0, yb0, x0 + w, yb0, A2, 2.5); s.ln(x0, yb0, x0, 90, A2, 2.5)
pts = []
for k in range(8):
    y = yb0 - k * 38; xx = x0 + k * 36
    pts += [(xx, y), (xx + 36, y)]
    s.t(x0 - 8, y + 6, str(k), 17, A2, 'normal', 'end')
s.pl(pts, A, 3.5, False)
s.raw(f'<line x1="{x0+7*36+48}" y1="{yb0-6*38}" x2="{x0+7*36+48}" y2="{yb0-7*38}" stroke="{A2}" stroke-width="2" marker-end="url(#ah)" marker-start="url(#ah)"/>')
s.t(x0 + 7 * 36 + 40, yb0 - 7 * 38 - 18, '1 LSB', 17, A2, 'bold')
s.t(x0 + w / 2, yb0 + 30, '3 bit DAC: 8 levels', 18, A2, 'bold')
s.box(40, 440, 340, 84, ['Levels = 2^N', 'Step = Vref ÷ (2^N minus 1)'], L, A, size=18)
cx = [420, 500, 620, 780]
rect(s, 420, 70, 360, 46, A, A, 1)
for i, h in enumerate(['Bits', 'Levels', 'Step at 5 V']): s.t((cx[i] + cx[i + 1]) / 2, 100, h, 18, '#ffffff', 'bold')
rows = [('8', '256', '19.61 mV'), ('10', '1,024', '4.888 mV'), ('12', '4,096', '1.221 mV'), ('16', '65,536', '0.0763 mV')]
for r, row in enumerate(rows):
    y = 116 + r * 60
    hl = row[0] == '12'
    rect(s, 420, y, 360, 60, '#f5d0fe' if hl else (L if r % 2 else '#ffffff'), '#f0abfc', 1)
    for i, v in enumerate(row): s.t((cx[i] + cx[i + 1]) / 2, y + 37, v, 18, A2, 'bold' if hl else 'normal')
s.t(600, 390, 'Article example: 12 bit, 5 V', 17, A2, 'bold')
s.t(600, 416, '5 ÷ 4,095 = 1.221 mV', 17, A2)
s.t(600, 470, 'More bits: finer steps,', 17, GREY)
s.t(600, 494, 'higher cost, tighter reference', 17, GREY)
fig(slug, 'dsp-vs-dac-resolution-step-size-infographic',
    'DAC resolution staircase and step size table for 8, 10, 12 and 16 bit converters',
    'Diagram by Instrumentation Blog of DAC resolution: 2 to the N output levels and step size Vref divided by 2 to the N minus 1, at 5 V.',
    'DAC Resolution Formula', s.svg())

# ================= 9. Earth leakage relay =================
slug = 'earth-leakage-relay-elr-cbct'
A, A2, L = '#047857', '#064e3b', '#ecfdf5'

s = S(540, 'Earth leakage relay wiring with phases and neutral through the CBCT, PE outside and shunt trip to the MCCB')
s.head('Earth Leakage Relay and CBCT Wiring', A2)
labs = ['L1', 'L2', 'L3', 'N']
for i, lb in enumerate(labs):
    y = 100 + i * 30
    s.ln(60, y, 640, y, '#1d4ed8' if lb == 'N' else A2, 3)
    s.t(50, y + 6, lb, 17, A2, 'bold', 'end')
rect(s, 130, 84, 70, 122, '#ffffff', A2, 2.5, 6)
s.t(165, 74, 'MCCB', 17, A2, 'bold')
s.raw(f'<ellipse cx="350" cy="145" rx="28" ry="78" fill="none" stroke="{A}" stroke-width="10"/>')
s.t(388, 80, 'CBCT', 18, A, 'bold', 'start')
s.box(640, 80, 140, 130, ['Load'], '#ffffff', A2, size=18)
s.ln(20, 270, 780, 270, '#ca8a04', 4, '12 6')
s.t(780, 296, 'PE outside the CBCT', 17, '#a16207', 'bold', 'end')
s.pl([(700, 210), (690, 232), (712, 236), (700, 266)], RED, 3, True)
s.t(722, 244, 'leakage', 17, RED, 'bold', 'start')
s.pl([(340, 222), (330, 250), (346, 280), (334, 310), (334, 340)], A2, 2, False)
s.pl([(360, 222), (370, 250), (354, 280), (366, 310), (366, 340)], A2, 2, False)
s.t(390, 320, 'twisted shielded pair, under 1 m', 17, GREY, 'normal', 'start')
s.box(270, 340, 160, 70, ['ELR', 'IΔn and delay'], L, A, size=18)
s.pl([(270, 375), (165, 375), (165, 212)], RED, 2.5, True, '8 5')
s.t(160, 400, 'trip contact to', 17, RED, 'bold', 'end')
s.t(160, 422, 'shunt trip', 17, RED, 'bold', 'end')
s.t(400, 470, 'Healthy: phase and neutral currents cancel in the CBCT', 18, A2, 'bold')
s.t(400, 500, 'Leak to earth returns outside the window and leaves a residual signal', 17, GREY)
fig(slug, 'earth-leakage-relay-cbct-wiring-diagram',
    'earth leakage relay wiring with CBCT around phases and neutral and shunt trip to MCCB',
    'Diagram by Instrumentation Blog of an ELR: all phases and neutral pass through the CBCT, PE stays outside, and the relay trips the MCCB shunt coil.',
    'How an Earth Leakage Relay Works With a CBCT', s.svg())

s = S(580, 'Flowchart for troubleshooting earth leakage relay nuisance tripping')
s.head('Fixing ELR Nuisance Tripping', A2)
s.box(60, 48, 340, 46, ['ELR trips with no real fault'], A, A2, '#ffffff', size=18)
s.ar(230, 94, 230, 104)
dz = [(150, ['Standing leakage', 'above 30 % of IΔn?'], ['Split loads over', 'more circuits']),
      (256, ['Neutral earthed again', 'downstream?'], ['Remove the extra', 'neutral to earth link']),
      (362, ['PE or armour', 'through the CBCT?'], ['PE outside, armour', 'back through window']),
      (468, ['Trips on motor', 'start or randomly?'], ['Centre cables, short', 'twisted leads, delay'])]
for cy, q, fix in dz:
    s.dia(230, cy, 340, 92, q, '#ffffff', A2, size=17)
    s.ar(400, cy, 458, cy); s.t(428, cy - 10, 'Yes', 17, RED, 'bold')
    s.box(460, cy - 34, 310, 68, fix, L, A, size=17)
    if cy < 468: s.ar(230, cy + 46, 230, cy + 60); s.t(242, cy + 58, 'No', 17, GREEN, 'bold', 'start')
s.ar(230, 514, 230, 528); s.t(242, 526, 'No', 17, GREEN, 'bold', 'start')
s.box(40, 530, 380, 44, ['Insulation test the feeder'], '#ffffff', A2, size=17)
fig(slug, 'earth-leakage-relay-nuisance-tripping-flowchart',
    'earth leakage relay nuisance tripping troubleshooting flowchart',
    'Diagram by Instrumentation Blog of the checks for ELR nuisance trips: standing leakage, neutral earthed downstream, PE routing and inrush or noise on CBCT leads.',
    'Troubleshooting Nuisance Tripping', s.svg())

s = S(560, 'Leakage margin gauges for a 300 mA feeder and a 30 mA office circuit with the 30 percent target and trip band')
s.head('Standing Leakage vs ELR Setting', A2)
x0, wd = 60, 680
def gauge(y, title, sub, val, setv, unit, ok):
    s.t(x0, y - 16, title, 18, A2, 'bold', 'start')
    s.t(x0 + wd, y - 16, sub, 17, GREY, 'normal', 'end')
    rect(s, x0, y, wd * 0.3, 40, '#bbf7d0', A2, 1)
    rect(s, x0 + wd * 0.3, y, wd * 0.5, 40, '#fef3c7', A2, 1)
    rect(s, x0 + wd * 0.8, y, wd * 0.2, 40, '#fecaca', A2, 1)
    f = val / setv
    rect(s, x0, y + 10, wd * f, 20, A2, A2, 1)
    s.ln(x0 + wd * f, y - 4, x0 + wd * f, y + 44, A2, 3)
    s.t(x0 + wd * f + 8, y + 70, f'{val:g} {unit} = {f*100:.0f} %', 18, GREEN if ok else RED, 'bold', 'start')
    for p in (0, 30, 80, 100):
        s.t(x0 + wd * p / 100, y + 92, f'{p} %', 17, A2, 'normal', 'middle' if 0 < p < 100 else ('start' if p == 0 else 'end'))
gauge(100, 'Feeder: 12 loads × 3.5 mA', 'IΔn 300 mA', 42, 300, 'mA', True)
gauge(260, 'Office: 10 PCs × 1.5 mA', 'IΔn 30 mA', 15, 30, 'mA', False)
for i, (c, t) in enumerate((('#bbf7d0', 'target up to 30 %'), ('#fef3c7', 'margin shrinking'), ('#fecaca', 'may trip, 80 to 100 %'))):
    rect(s, 60 + i * 240, 400, 22, 22, c, A2, 1); s.t(90 + i * 240, 417, t, 17, A2, 'normal', 'start')
s.box(60, 450, 680, 86, ['TT system check: RA × IΔn ≤ 50 V', 'RA max = 50 ÷ 0.3 = 166.7 Ω at 300 mA'], L, A, size=18)
fig(slug, 'earth-leakage-relay-leakage-margin-infographic',
    'earth leakage relay standing leakage margin against setting for 300 mA and 30 mA examples',
    'Diagram by Instrumentation Blog comparing standing leakage with the ELR setting: 42 mA on 300 mA is 14 percent, 15 mA on 30 mA is 50 percent.',
    'Leakage Margin and Earth Resistance Formula', s.svg())


if __name__ == '__main__': main()
