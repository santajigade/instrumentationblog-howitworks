import sys, math; sys.path.insert(0, '/home/claude/instrumentationblog-howitworks/_img'); from figs_24nov_common import *
GREY = '#4b5563'
RED = '#dc2626'
GREEN = '#15803d'
INK = '#1a2b4a'

def dot(s, x, y, c=INK, r=5): s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def rect(s, x, y, w, h, fill='#ffffff', stroke=INK, sw=2.5, rx=0, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    s.raw(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>')
def circ(s, x, y, r, fill='#ffffff', stroke=INK, sw=2.5):
    s.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def ground(s, x, y, c=INK):
    s.ln(x - 18, y, x + 18, y, c, 3); s.ln(x - 11, y + 8, x + 11, y + 8, c, 3); s.ln(x - 4, y + 16, x + 4, y + 16, c, 3)
def card(s, x, y, w, h, big, lines, c, fill='#ffffff', bsize=26):
    rect(s, x, y, w, h, fill, c, 2.5, 10)
    s.t(x + w / 2, y + 38, big, bsize, c, 'bold')
    for i, ln in enumerate(lines): s.t(x + w / 2, y + 68 + i * 23, ln, 17, INK)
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
def plus(s, x, y, c=INK): s.ln(x - 6, y, x + 6, y, c, 2.5); s.ln(x, y - 6, x, y + 6, c, 2.5)
def minus(s, x, y, c=INK): s.ln(x - 6, y, x + 6, y, c, 2.5)
def opamp(s, x, y, name, c, top_plus=True, w=90, h=90):
    s.raw(f'<polygon points="{x},{y-h/2} {x},{y+h/2} {x+w},{y}" fill="#ffffff" stroke="{c}" stroke-width="2.5"/>')
    if top_plus: plus(s, x + 12, y - 22, c); minus(s, x + 12, y + 22, c)
    else: minus(s, x + 12, y - 22, c); plus(s, x + 12, y + 22, c)
    s.t(x + 38, y + 6, name, 17, c, 'bold')
def res_h(s, x1, x2, y, c, fill='#ffffff'):
    rect(s, x1, y - 9, x2 - x1, 18, fill, c, 2.5)
def res_v(s, x, y1, y2, c, fill='#ffffff'):
    rect(s, x - 10, y1, 20, y2 - y1, fill, c, 2.5)

# ================= 1. Logic level shifter =================
slug = 'logic-level-shifter-3v3-5v'
A, A2, L = '#0f766e', '#134e4a', '#ccfbf1'

s = S(560, 'Logic level shifter circuit: BSS138 N channel MOSFET with pull up resistors between a 3.3 V I2C line and a 5 V I2C line')
s.head('BSS138 Logic Level Shifter Circuit for I2C', A2)
s.ln(80, 110, 400, 110, RED, 3); s.t(80, 96, '3.3 V supply', 18, RED, 'bold', 'start')
s.ln(500, 110, 720, 110, RED, 3); s.t(720, 96, '5 V supply', 18, RED, 'bold', 'end')
# pull ups
s.ln(200, 110, 200, 165, A2, 2.5); res_v(s, 200, 165, 235, A2, L); s.ln(200, 235, 200, 300, A2, 2.5)
s.t(218, 206, 'R1 pull up', 17, A2, 'bold', 'start')
s.ln(600, 110, 600, 165, A2, 2.5); res_v(s, 600, 165, 235, A2, L); s.ln(600, 235, 600, 300, A2, 2.5)
s.t(618, 206, 'R2 pull up', 17, A2, 'bold', 'start')
# lines
s.ln(50, 300, 360, 300, A, 3.5); s.ln(440, 300, 750, 300, A, 3.5)
dot(s, 200, 300, A2); dot(s, 600, 300, A2); dot(s, 400, 110, RED)
s.t(55, 330, 'Low side SDA', 18, A, 'bold', 'start'); s.t(55, 353, '3.3 V device', 17, GREY, 'normal', 'start')
s.t(745, 330, 'High side SDA', 18, A, 'bold', 'end'); s.t(745, 353, '5 V device', 17, GREY, 'normal', 'end')
# MOSFET
s.ln(360, 300, 360, 272, A2, 3); s.ln(440, 300, 440, 272, A2, 3)
s.ln(360, 272, 440, 272, A2, 4); s.ln(366, 259, 434, 259, A2, 4); s.ln(400, 259, 400, 110, A2, 2.5)
s.t(410, 196, 'G', 17, A2, 'bold', 'start'); s.t(352, 290, 'S', 17, A2, 'bold', 'end'); s.t(448, 290, 'D', 17, A2, 'bold', 'start')
s.t(452, 236, 'Q1 BSS138', 17, A2, 'bold', 'start')
# body diode
dot(s, 330, 300, A2); dot(s, 470, 300, A2)
s.ln(330, 300, 330, 385, A2, 2.5); s.ln(470, 300, 470, 385, A2, 2.5)
s.ln(330, 385, 388, 385, A2, 2.5); s.ln(412, 385, 470, 385, A2, 2.5)
s.raw(f'<polygon points="388,373 388,397 410,385" fill="{L}" stroke="{A2}" stroke-width="2.5"/>'); s.ln(411, 372, 411, 398, A2, 3)
s.t(400, 420, 'Body diode', 17, A2, 'bold')
s.box(25, 440, 230, 100, ['Both sides high', 'VGS = 0 V', 'MOSFET off'], L, A2, size=17)
s.box(285, 440, 230, 100, ['Low side pulls low', 'VGS = 3.3 V', 'MOSFET on'], L, A2, size=17)
s.box(545, 440, 230, 100, ['High side pulls low', 'diode to about 0.7 V', 'then channel on'], L, A2, size=17)
fig(slug, 'logic-level-shifter-bss138-i2c-circuit-diagram',
    'Logic level shifter circuit using a BSS138 MOSFET for 3.3 V to 5 V I2C',
    'Diagram by Instrumentation Blog of the BSS138 bidirectional level shifter from NXP AN97055, showing gate to 3.3 V, two pull ups, the body diode and its three states.',
    'How the BSS138 Logic Level Shifter Works on I2C', s.svg())

s = S(570, 'Flowchart for choosing a 3.3 V to 5 V level shifter method by bus type and direction')
s.head('Choosing a 3.3 V to 5 V Level Shifter Method', A2)
s.dia(330, 105, 220, 90, ['Bus type?'], L, A2)
s.pl([(220, 105), (150, 105), (150, 168)], A2); s.t(160, 145, 'Open drain', 17, A2, 'bold', 'start')
s.box(20, 170, 260, 80, ['BSS138 or TXS0108E', 'I2C, SMBus, MDIO'], '#ffffff', A2, size=17)
s.pl([(440, 105), (515, 105), (515, 183)], A2); s.t(525, 145, 'Push pull', 17, A2, 'bold', 'start')
s.dia(515, 230, 240, 90, ['Direction?'], L, A2)
s.pl([(395, 230), (325, 230), (325, 328)], A2)
s.ar(515, 275, 515, 328, A2)
s.pl([(635, 230), (705, 230), (705, 328)], A2)
s.box(240, 330, 170, 80, ['Divider', '5 V into 3.3 V'], '#ffffff', A2, size=17)
s.box(430, 330, 170, 80, ['74HCT buffer', '3.3 V into 5 V'], '#ffffff', A2, size=17)
s.box(620, 330, 170, 80, ['TXB0108', 'two way, fast'], '#ffffff', A2, size=17)
for x, y0 in ((150, 250), (325, 410), (515, 410), (705, 410)): s.ar(x, y0, x, 458, A2)
s.box(60, 460, 680, 80, ['Then check speed, supplies and margins', 'VCCA at or below VCCB, VOH minus VIH on both sides'], L, A2, size=17)
fig(slug, 'logic-level-shifter-selection-flowchart',
    'Flowchart choosing between divider, BSS138, 74HCT buffer and TXB0108 for 3.3 V and 5 V signals',
    'Diagram by Instrumentation Blog of a selection flow: open drain buses use a MOSFET or TXS0108E, push pull links use a divider, 74HCT buffer or TXB0108.',
    'Selecting the Right Translator', s.svg())

s = S(570, 'Voltage divider level shift example: 1 kOhm and 2 kOhm from 5 V give 3.33 V with 1.02 V margin above VIH')
s.head('Voltage Divider Level Shift: Margin Check', A2)
s.t(150, 80, '5 V output', 18, A2, 'bold')
s.ln(150, 90, 150, 125, A2, 2.5); res_v(s, 150, 125, 195, A2, L); s.t(172, 166, 'R1 = 1 kΩ', 17, A2, 'bold', 'start')
s.ln(150, 195, 150, 270, A2, 2.5); dot(s, 150, 240, A2); s.ar(150, 240, 290, 240, A2)
s.t(172, 230, 'to 3.3 V pin', 17, GREY, 'normal', 'start'); s.t(172, 264, 'Vout', 17, A, 'bold', 'start')
res_v(s, 150, 270, 340, A2, L); s.t(172, 311, 'R2 = 2 kΩ', 17, A2, 'bold', 'start')
s.ln(150, 340, 150, 370, A2, 2.5); ground(s, 150, 370, A2)
s.box(330, 65, 440, 330, ['Vout = Vin × R2 ÷ (R1 + R2)', 'Vout = 5 × 2 ÷ 3 = 3.33 V', 'VIH = 0.7 × 3.3 = 2.31 V', 'Margin = 3.33 minus 2.31', '= 1.02 V, safe', 'Abs max = 3.3 + 0.3 = 3.6 V', '3.33 V is below 3.6 V'], L, A2, size=19)
x0, k = 80, 128
def vx(v): return x0 + v * k
rect(s, vx(2.31), 462, vx(3.6) - vx(2.31), 22, '#bbf7d0', GREEN, 1.5)
s.ln(x0, 473, vx(5), 473, A2, 3)
for v in (0, 5): s.ln(vx(v), 460, vx(v), 486, A2, 2.5)
s.t(vx(0), 512, '0 V', 17, GREY); s.t(vx(5), 512, '5 V', 17, GREY)
s.ln(vx(2.31), 450, vx(2.31), 496, A2, 2.5); s.t(vx(2.31), 512, 'VIH 2.31 V', 17, A2, 'bold')
s.ln(vx(3.6), 450, vx(3.6), 496, RED, 2.5); s.t(vx(3.6), 512, 'Max 3.6 V', 17, RED, 'bold')
dot(s, vx(3.33), 473, A, 8); s.t(vx(3.33), 440, 'Vout 3.33 V', 17, A, 'bold')
s.t(400, 548, 'Green band: a valid high that stays below the absolute maximum', 17, GREEN, 'bold')
fig(slug, 'logic-level-shifter-voltage-divider-margin-infographic',
    'Voltage divider level shift from 5 V to 3.3 V with 1.02 V high level margin',
    'Diagram by Instrumentation Blog of the worked divider example: 5 V through 1 kΩ and 2 kΩ gives 3.33 V, 1.02 V above VIH and below the 3.6 V limit.',
    'Divider Formula and Margin Check', s.svg())

# ================= 2. Capacitor working principle =================
slug = 'capacitor-working-principle'
A, A2, L = '#1d4ed8', '#1e3a8a', '#dbeafe'

s = S(600, 'Capacitor working principle: two plates and a dielectric charged from a DC supply through a resistor')
s.head('Capacitor Working Principle: Plates and Dielectric', A2)
s.ln(120, 100, 120, 232, A2, 2.5); s.ln(95, 232, 145, 232, A2, 4); s.ln(107, 252, 133, 252, A2, 4); s.ln(120, 252, 120, 420, A2, 2.5)
plus(s, 160, 226, A2); s.t(100, 290, 'DC', 17, A2, 'bold', 'end'); s.t(100, 312, 'supply', 17, A2, 'bold', 'end'); s.t(100, 334, 'Vs', 17, A2, 'bold', 'end')
s.ln(120, 100, 230, 100, A2, 2.5); res_h(s, 230, 330, 100, A2, L); s.t(280, 80, 'R', 18, A2, 'bold'); s.ln(330, 100, 430, 100, A2, 2.5)
s.ln(430, 100, 430, 140, A2, 2.5)
s.ln(120, 420, 530, 420, A2, 2.5); s.ln(530, 420, 530, 360, A2, 2.5)
rect(s, 440, 140, 80, 220, '#fef9c3', '#a16207', 1.5)
rect(s, 420, 140, 20, 220, A, A2, 2); rect(s, 520, 140, 20, 220, A, A2, 2)
for y in (180, 230, 280): s.ar(446, y, 514, y, '#a16207', 2.5)
s.t(480, 335, 'E field', 17, '#a16207', 'bold'); s.t(480, 128, 'Dielectric', 17, '#a16207', 'bold')
for y in (170, 210, 250, 290, 330): plus(s, 406, y, RED); minus(s, 556, y, A)
s.t(390, 196, 'Positive plate', 17, RED, 'bold', 'end'); s.t(390, 218, 'electrons leave', 17, GREY, 'normal', 'end')
s.t(575, 196, 'Negative plate', 17, A, 'bold', 'start'); s.t(575, 218, 'electrons collect', 17, GREY, 'normal', 'start')
s.ar(240, 442, 400, 442, A); s.t(320, 468, 'electron flow', 17, A, 'bold')
s.box(30, 495, 230, 80, ['Q = C × V', 'charge stored'], L, A2, size=18)
s.box(285, 495, 230, 80, ['τ = R × C', 'sets the charge speed'], L, A2, size=18)
s.box(540, 495, 230, 80, ['E = ½ × C × V²', 'energy in the field'], L, A2, size=18)
fig(slug, 'capacitor-working-principle-parallel-plate-diagram',
    'Capacitor working principle diagram with two plates, dielectric, electric field and DC supply through a resistor',
    'Diagram by Instrumentation Blog of a parallel plate capacitor charging from a DC supply, with charge separation on the plates and energy stored in the dielectric field.',
    'How a Capacitor Works', s.svg())

s = S(480, 'Capacitor charging and discharging sequence in an RC circuit, from switch closed to 5 time constants')
s.head('How a Capacitor Charges and Discharges in an RC Circuit', A2)
st = [['1. Switch closed', 'V = 0, I = Vs ÷ R', 'current is maximum'], ['2. Charging', 'V rises, I falls', 'both exponential'], ['3. After 1τ', 'V = 63.2% of Vs', 'current at 36.8%'],
      ['4. After 5τ', 'V = 99.3% of Vs', 'open circuit to DC'], ['5. Discharge via R', 'V falls from V₀', 'current reverses'], ['6. After 5τ', '0.7% of V₀ left', 'fully discharged']]
xs = (30, 290, 550)
for i in range(3): s.box(xs[i], 80, 220, 110, st[i], L if i % 2 == 0 else '#ffffff', A2, size=18)
for i in range(3): s.box(xs[2 - i], 280, 220, 110, st[3 + i], '#fef3c7' if i % 2 == 0 else '#ffffff', '#b45309', size=18)
s.ar(250, 135, 288, 135, A2); s.ar(510, 135, 548, 135, A2)
s.ar(660, 190, 660, 278, A2)
s.ar(550, 335, 512, 335, '#b45309'); s.ar(290, 335, 252, 335, '#b45309')
s.t(400, 440, 'τ = R × C sets the speed of every step, in seconds with R in ohms and C in farads', 17, A2, 'bold')
fig(slug, 'capacitor-working-principle-charging-discharging-flowchart',
    'Capacitor charging and discharging steps reaching 63.2 percent at 1τ and 99.3 percent at 5τ',
    'Diagram by Instrumentation Blog of the RC sequence: maximum current at switch on, 63.2 percent after 1τ, 99.3 percent after 5τ, then discharge to 0.7 percent.',
    'Charging and Discharging Equations', s.svg())

s = S(570, 'RC time constant chart: capacitor voltage in percent of supply at 0 to 5 time constants for charging and discharging')
s.head('RC Time Constant Chart: Charging and Discharging', A2)
gx0, gy0, kx, ky = 90, 440, 76, 3.2
def cx(t): return gx0 + t * kx
def cy(p): return gy0 - p * ky
for p in (0, 50, 100):
    s.ln(gx0, cy(p), cx(5), cy(p), '#e5e7eb', 1.5); s.t(gx0 - 10, cy(p) + 6, f'{p}%', 17, GREY, 'normal', 'end')
for t in range(6): s.t(cx(t), 466, f'{t}τ', 17, GREY)
s.ln(gx0, gy0, cx(5) + 10, gy0, A2, 2.5); s.ln(gx0, gy0, gx0, 105, A2, 2.5)
s.t(gx0, 92, 'Voltage, % of supply', 17, A2, 'bold', 'start'); s.t(280, 496, 'Time in time constants', 17, A2, 'bold')
s.pl([(cx(t / 20), cy(100 * (1 - math.exp(-t / 20)))) for t in range(101)], A, 3.5, False)
s.pl([(cx(t / 20), cy(100 * math.exp(-t / 20))) for t in range(101)], '#b45309', 3.5, False, '9 6')
s.ln(gx0, cy(63.2), cx(1), cy(63.2), A, 1.5, '5 4'); s.ln(gx0, cy(36.8), cx(1), cy(36.8), '#b45309', 1.5, '5 4')
s.ln(cx(1), cy(63.2), cx(1), gy0, GREY, 1.5, '5 4')
s.t(gx0 - 10, cy(63.2) + 6, '63.2%', 17, A, 'bold', 'end'); s.t(gx0 - 10, cy(36.8) + 6, '36.8%', 17, '#b45309', 'bold', 'end')
dot(s, cx(1), cy(63.2), A, 6); dot(s, cx(1), cy(36.8), '#b45309', 6)
s.t(300, 195, 'Charging, V rises', 18, A, 'bold'); s.t(330, 388, 'Discharging', 18, '#b45309', 'bold')
table(s, 505, 90, [(70, 'Time'), (100, 'Charged'), (100, 'Left')],
      [('0τ', '0%', '100%'), ('1τ', '63.2%', '36.8%'), ('2τ', '86.5%', '13.5%'), ('3τ', '95.0%', '5.0%'), ('4τ', '98.2%', '1.8%'), ('5τ', '99.3%', '0.7%')], A, A2, L, rh=44)
s.t(400, 545, 'Energy example: E = ½ × C × V² = 0.5 × 470 µF × 400² = 37.6 J', 17, A2, 'bold')
fig(slug, 'capacitor-working-principle-rc-time-constant-chart',
    'RC time constant chart of capacitor voltage while charging and discharging over five time constants',
    'Diagram by Instrumentation Blog of capacitor charging and discharging curves with the article table: 63.2, 86.5, 95.0, 98.2 and 99.3 percent at 1 to 5 time constants.',
    'RC Time Constant: Voltage at Each Time Step', s.svg())

# ================= 3. Burner management system =================
slug = 'what-is-burner-management-system'
A, A2, L = '#c2410c', '#7c2d12', '#ffedd5'

s = S(520, 'Burner management system block diagram: flame detector and process inputs to BMS logic, outputs to igniter and fuel valves')
s.head('Burner Management System Block Diagram', A2)
s.t(120, 68, 'Field inputs', 18, A2, 'bold'); s.t(680, 100, 'Final elements', 18, A2, 'bold')
for i, tx in enumerate(['Flame detector', 'Pressure switches', 'Temperature', 'Airflow proving']):
    y = 80 + i * 80
    s.box(20, y, 200, 60, [tx], '#ffffff', A2, size=17); s.ar(220, y + 30, 298, y + 30, A2)
s.box(300, 100, 200, 280, ['BMS logic', 'safety PLC', 'purge check', 'interlocks', 'start sequence', 'continuous', 'monitoring'], L, A2, size=18)
for i, tx in enumerate(['Igniter', 'Fuel shutoff valves', 'Actuators, dampers']):
    y = 120 + i * 90
    s.ar(500, y + 30, 578, y + 30, A2); s.box(580, y, 200, 60, [tx], '#ffffff', A2, size=17)
s.ar(400, 380, 400, 418, RED)
s.box(40, 420, 720, 75, ['Master Fuel Trip (MFT)', 'flame lost or unsafe condition: fuel shut off immediately'], '#fee2e2', RED, size=18)
fig(slug, 'burner-management-system-block-diagram',
    'Burner management system block diagram with flame detector, pressure and airflow inputs and fuel valve outputs',
    'Diagram by Instrumentation Blog of a burner management system: field sensors feed the BMS logic, which drives the igniter, fuel valves and dampers and trips fuel on MFT.',
    'How Does a Burner Management System Work?', s.svg())

s = S(600, 'Burner management system start up sequence flowchart with interlock, purge and flame proving checks')
s.head('BMS Start Up Sequence and Master Fuel Trip', A2)
s.box(180, 60, 240, 50, ['Start request'], L, A2, size=18)
s.ar(300, 110, 300, 125, A2); s.dia(300, 165, 240, 80, ['Interlocks OK?'], '#ffffff', A2)
s.ar(300, 205, 300, 225, A2); s.t(310, 220, 'Yes', 17, GREEN, 'bold', 'start')
s.dia(300, 265, 240, 80, ['Purge complete?'], '#ffffff', A2)
s.ar(300, 305, 300, 323, A2); s.t(310, 320, 'Yes', 17, GREEN, 'bold', 'start')
s.box(160, 325, 280, 60, ['Ignition trial', 'igniter on, fuel valve open'], L, A2, size=17)
s.ar(300, 385, 300, 403, A2)
s.dia(300, 445, 240, 80, ['Flame proven?'], '#ffffff', A2)
s.ar(300, 485, 300, 503, A2); s.t(310, 500, 'Yes', 17, GREEN, 'bold', 'start')
s.box(160, 505, 280, 60, ['Run', 'continuous monitoring'], L, A2, size=17)
s.box(560, 140, 210, 150, ['Start blocked', 'no ignition', 'allowed until', 'all conditions OK'], '#ffffff', A2, size=17)
s.ar(420, 165, 558, 165, RED); s.t(490, 155, 'No', 17, RED, 'bold')
s.ar(420, 265, 558, 265, RED); s.t(490, 255, 'No', 17, RED, 'bold')
s.box(560, 400, 210, 90, ['Master Fuel Trip', 'fuel shut off'], '#fee2e2', RED, size=18)
s.ar(420, 445, 558, 445, RED); s.t(490, 435, 'No', 17, RED, 'bold')
s.pl([(440, 535), (665, 535), (665, 492)], RED); s.t(552, 560, 'Unsafe condition', 17, RED, 'bold')
fig(slug, 'burner-management-system-startup-sequence-flowchart',
    'BMS start up flowchart with interlocks, furnace purge, ignition trial, flame proving and fuel trip',
    'Diagram by Instrumentation Blog of the BMS sequence: no ignition until interlocks and purge are proven, and a Master Fuel Trip if the flame is lost or conditions turn unsafe.',
    'Main Functions of BMS', s.svg())

s = S(540, 'Separated versus integrated burner management system comparison of SIS and BPCS architecture')
s.head('Separated vs Integrated Burner Management System', A2)
for x0, title in ((30, 'Separated BMS'), (410, 'Integrated BMS')):
    rect(s, x0, 60, 360, 420, '#ffffff', A2, 2.5, 12); rect(s, x0, 60, 360, 46, A2, A2, 2, 12)
    s.t(x0 + 180, 91, title, 20, '#ffffff', 'bold')
s.box(60, 130, 120, 60, ['SIS'], L, A2); s.box(250, 130, 120, 60, ['BPCS'], L, A2)
s.ln(180, 160, 250, 160, A2, 2.5, '6 4'); s.t(215, 215, 'network link', 17, GREY)
s.box(470, 125, 240, 70, ['SIS and BPCS', 'in one safety PLC'], L, A2, size=17); s.t(590, 220, 'SIL 3 rated', 17, GREY)
def blist(x0, items):
    for i, (good, tx) in enumerate(items):
        y = 270 + i * 44
        dot(s, x0 + 25, y - 6, GREEN if good else RED, 7); s.t(x0 + 42, y, tx, 17, INK, 'normal', 'start')
blist(30, [(True, 'Separate upkeep can be simpler'), (True, 'One runs if the other fails'), (True, 'Easier to modify'), (False, 'Two systems to buy'), (False, 'Two systems to learn')])
blist(410, [(True, 'Lower hardware cost'), (True, 'Faster response, easy recovery'), (True, 'One system to maintain'), (False, 'Less flexible to modify'), (False, 'A failure can affect all')])
dot(s, 270, 510, GREEN, 7); s.t(287, 516, 'advantage', 17, GREY, 'normal', 'start')
dot(s, 440, 510, RED, 7); s.t(457, 516, 'limitation', 17, GREY, 'normal', 'start')
fig(slug, 'burner-management-system-separated-vs-integrated-infographic',
    'Separated vs integrated BMS comparison showing SIS and BPCS layout with advantages and limitations',
    'Diagram by Instrumentation Blog comparing a separated BMS with its own SIS and BPCS against an integrated BMS in one SIL 3 safety PLC.',
    'Types of Burner Management System (BMS)', s.svg())

# ================= 4. Control narrative =================
slug = 'control-narrative-functional-specification'
A, A2, L = '#7c3aed', '#4c1d95', '#ede9fe'

s = S(540, 'Control narrative in a DCS project: inputs from P&ID and control philosophy, links to cause and effect matrix and SRS, outputs to DCS configuration and FAT')
s.head('Control Narrative and Related Project Documents', A2)
s.box(250, 58, 300, 62, ['Control system philosophy', 'redundancy, naming, alarms'], '#ffffff', A2, size=17)
s.ar(400, 120, 400, 168, A2)
s.box(20, 225, 210, 80, ['P&ID and', 'instrument index'], '#ffffff', A2, size=17); s.ar(230, 265, 268, 265, A2)
s.box(270, 170, 260, 200, ['Control narrative', 'loops and modes', 'interlocks', 'sequences, alarms', 'failure responses'], L, A2, size=18)
s.box(570, 160, 210, 80, ['Cause and effect', 'matrix: trip grid'], '#ffffff', A2, size=17); s.ln(530, 200, 570, 200, A2, 2.5)
s.box(570, 290, 210, 80, ['Safety requirements', 'spec: referenced'], '#ffffff', A2, size=17); s.ln(530, 330, 570, 330, A2, 2.5, '6 4')
s.ln(400, 370, 400, 405, A2, 2.5); s.ln(145, 405, 655, 405, A2, 2.5)
for x in (145, 400, 655): s.ar(x, 405, x, 438, A2)
s.box(30, 440, 230, 70, ['DCS configuration', 'programmer builds logic'], '#ffffff', A2, size=17)
s.box(285, 440, 230, 70, ['FAT and SAT', 'clause by clause tests'], '#ffffff', A2, size=17)
s.box(540, 440, 230, 70, ['Operations manual', 'once finalised'], '#ffffff', A2, size=17)
fig(slug, 'control-narrative-related-documents-diagram',
    'Control narrative diagram linking P&ID, control philosophy, cause and effect matrix, DCS logic and FAT',
    'Diagram by Instrumentation Blog of where a control narrative sits: fed by the P&ID and control philosophy, linked to the cause and effect matrix and SRS, driving DCS logic and FAT.',
    'Control Narrative Versus Related Documents', s.svg())

s = S(500, 'Control narrative workflow from draft and review to DCS configuration, FAT, SAT and as built update')
s.head('Control Narrative Workflow: From Draft to As Built', A2)
st = [['1. Draft', 'process engineer', 'writes intent'], ['2. Table top', 'review with', 'operations team'], ['3. Record', 'comments, issue', 'new revision'], ['4. Freeze', 'approved', 'revision'],
      ['5. Configure', 'DCS logic from', 'the clauses'], ['6. FAT', 'test and sign', 'each clause'], ['7. SAT and', 'cold and hot', 'loop tests'], ['8. As built', 'update with', 'site changes']]
xs = (25, 220, 415, 610)
for i in range(4): s.box(xs[i], 80, 170, 120, st[i], L, A2, size=17)
for i in range(4): s.box(xs[3 - i], 290, 170, 120, st[4 + i], '#ffffff', A2, size=17)
for i in range(3): s.ar(xs[i] + 170, 140, xs[i + 1] - 2, 140, A2)
s.ar(695, 200, 695, 288, A2)
for i in range(3): s.ar(xs[3 - i], 350, xs[2 - i] + 172, 350, A2)
s.t(400, 455, 'Every later change goes through a formal change request', 18, A2, 'bold')
fig(slug, 'control-narrative-review-to-fat-flowchart',
    'Control narrative workflow from draft and review to DCS logic, FAT, SAT and as built',
    'Diagram by Instrumentation Blog of the control narrative life cycle: draft, operations review, frozen revision, configuration, FAT and SAT, then an as built update.',
    'From Narrative to FAT and Commissioning', s.svg())

s = S(520, 'Control narrative effort estimate: 40 loops, 25 interlocks and 4 sequences give 117 hours; dosing skid gives 42 hours')
s.head('Control Narrative Effort Estimate in Hours', A2)
s.box(30, 55, 740, 75, ['Hours = loops × 1.5 h + interlocks × 1 h + sequences × 8 h', 'Working days = hours ÷ 8, rounded up'], L, A2, size=18)
C1, C2, C3 = A, '#0891b2', '#d97706'
k = 5
def bar(y, vals, x0=30):
    x = x0
    for v, c in zip(vals, (C1, C2, C3)):
        rect(s, x, y, v * k, 50, c, c, 1)
        s.t(x + v * k / 2, y + 32, f'{v:g} h', 17, '#ffffff', 'bold'); x += v * k
    return x
s.t(30, 180, 'Process unit: 40 loops, 25 interlocks, 4 sequences', 18, A2, 'bold', 'start')
xe = bar(195, [60, 25, 32]); s.t(xe + 15, 215, '117 h', 20, A2, 'bold', 'start'); s.t(xe + 15, 240, '15 days', 17, GREY, 'normal', 'start')
s.t(30, 310, 'Dosing skid: 12 loops, 8 interlocks, 2 sequences', 18, A2, 'bold', 'start')
xe = bar(325, [18, 8, 16]); s.t(xe + 15, 345, '42 h', 20, A2, 'bold', 'start'); s.t(xe + 15, 370, '5.25 rounds up to 6 days', 17, GREY, 'normal', 'start')
for i, (c, tx) in enumerate(((C1, 'Loops'), (C2, 'Interlocks'), (C3, 'Sequences'))):
    rect(s, 150 + i * 190, 420, 22, 22, c, c, 1); s.t(182 + i * 190, 438, tx, 17, INK, 'normal', 'start')
s.t(400, 490, 'Hours per item are company planning norms, not industry figures', 17, GREY)
fig(slug, 'control-narrative-effort-estimate-infographic',
    'Control narrative effort estimate bars: 117 hours for a process unit, 42 for a skid',
    'Diagram by Instrumentation Blog of the effort formula applied twice: 60, 25 and 32 hours give 117 hours or 15 days, and a small skid needs 42 hours or 6 days.',
    'Effort Formula for a Control Narrative', s.svg())

# ================= 5. Flow rate formula =================
slug = 'flow-rate-formula'
A, A2, L = '#15803d', '#14532d', '#dcfce7'

s = S(560, 'Flow rate formula Q = A x V shown on a 2 inch Sch 40 pipe with velocity profile and inside area')
s.head('Flow Rate Formula: Pipe Area Times Velocity', A2)
s.ln(50, 140, 520, 140, A2, 6); s.ln(50, 340, 520, 340, A2, 6)
rect(s, 50, 143, 470, 194, L, L, 0)
tips = []
for y in range(160, 330, 21):
    d = abs(y - 240) / 100
    ln = 60 + 170 * (1 - d ** 4)
    s.ar(110, y, 110 + ln, y, A, 2.5); tips.append((110 + ln, y))
s.pl(tips, A2, 2, False, '6 4')
s.t(285, 125, 'Average velocity V = 2 m/s', 18, A2, 'bold')
s.t(285, 372, 'Centre moves faster than the wall', 17, GREY)
circ(s, 660, 240, 100, '#ffffff', A2, 6); circ(s, 660, 240, 90, L, L, 0)
s.ar(660, 240, 750, 240, A2); s.ar(660, 240, 570, 240, A2)
s.t(660, 226, 'D = 52.5 mm', 17, A2, 'bold'); s.t(660, 272, 'A = π × D² ÷ 4', 17, A2, 'bold')
s.t(660, 372, 'Inside area A', 17, GREY)
s.box(60, 400, 680, 140, ['Q = A × V', 'A = π × 0.0525² ÷ 4 = 0.002165 m²', 'Q = 0.002165 × 2 = 0.004329 m³/s', '= 15.59 m³/h = 4.33 L/s'], '#ffffff', A2, size=18)
fig(slug, 'flow-rate-formula-pipe-area-velocity-diagram',
    'Flow rate formula diagram Q = A × V with pipe inside diameter and velocity profile',
    'Diagram by Instrumentation Blog of Q = A × V on a 2 inch Sch 40 pipe: 52.5 mm inside diameter and 2 m/s average velocity give 15.59 m³/h.',
    'Flow Rate Formula With Area and Velocity', s.svg())

s = S(600, 'Calculate velocity from flow rate: 200 US GPM in a 3 inch Sch 40 pipe gives 2.65 m/s')
s.head('Calculate Velocity From Flow Rate, Step by Step', A2)
s.box(40, 70, 460, 70, ['1. Convert flow to m³/s', '200 × 0.2271 = 45.42 m³/h = 0.01262 m³/s'], L, A2, size=17)
s.box(40, 160, 460, 70, ['2. Take the inside diameter', '3 inch Sch 40: ID = 77.9 mm = 0.0779 m'], L, A2, size=17)
s.box(40, 250, 460, 70, ['3. Find the inside area', 'A = π × 0.0779² ÷ 4 = 0.004766 m²'], L, A2, size=17)
s.box(40, 340, 460, 70, ['4. Divide flow by area', 'V = 0.01262 ÷ 0.004766 = 2.65 m/s'], L, A2, size=17)
for y in (140, 230, 320): s.ar(270, y, 270, y + 18, A2)
s.ar(270, 410, 270, 423, A2)
s.dia(270, 470, 300, 90, ['Within 1 to 2.5 m/s?'], '#ffffff', A2, size=17)
s.ar(420, 470, 558, 470, RED); s.t(490, 460, 'No', 17, RED, 'bold')
s.box(560, 425, 220, 90, ['Slightly above', '2.5 m/s water guide'], '#fee2e2', RED, size=17)
s.ar(270, 515, 270, 538, GREEN); s.t(282, 532, 'Yes', 17, GREEN, 'bold', 'start')
s.box(150, 540, 240, 50, ['Velocity acceptable'], '#ffffff', GREEN, size=17)
s.box(540, 80, 240, 250, ['Given', '200 US GPM', '3 inch Sch 40 pipe', 'water service', 'V = Q ÷ A'], '#ffffff', A2, size=18)
fig(slug, 'flow-rate-formula-calculate-velocity-flowchart',
    'Calculate velocity from flow rate: 200 GPM in a 3 inch Sch 40 pipe',
    'Diagram by Instrumentation Blog of the article example: convert 200 US GPM to m³/s, take the 77.9 mm inside diameter, find the area and get 2.65 m/s.',
    'Solved Examples Using the Flow Rate Formula', s.svg())

s = S(600, 'Recommended pipe velocity ranges for water, pump suction, air, saturated steam and wet gas')
s.head('Recommended Pipe Velocity Limits by Fluid', A2)
def panel(y_ax, vmax, step, rows, title, ty):
    kx = 500 / vmax
    def vx(v): return 250 + v * kx
    s.t(30, ty, title, 19, A, 'bold', 'start')
    v = 0
    while v <= vmax + 1e-9:
        s.ln(vx(v), ty - 10, vx(v), y_ax, '#e5e7eb', 1.5); s.t(vx(v), y_ax + 24, f'{v:g}', 17, GREY); v += step
    s.ln(250, y_ax, 750, y_ax, A2, 2.5)
    for i, (nm, rg, a, b, c) in enumerate(rows):
        y = ty + 34 + i * 60
        s.t(30, y + 4, nm, 18, A2, 'bold', 'start'); s.t(30, y + 26, rg, 17, GREY, 'normal', 'start')
        rect(s, vx(a), y - 8, vx(b) - vx(a), 26, c, c, 1, 4)
    return vx
vx = panel(220, 3, 0.5, [('Water, process', '1 to 2.5 m/s', 1, 2.5, A), ('Pump suction', '0.5 to 1.5 m/s', 0.5, 1.5, '#0891b2')], 'Liquids', 72)
dot(s, vx(2.65), 111, RED, 7); s.t(vx(2.65) + 8, 87, '2.65 m/s example', 17, RED, 'bold', 'end')
panel(480, 40, 10, [('Wet gas', 'about 18 m/s', 17.6, 18.4, '#7c3aed'), ('Air, dry gas', '10 to 30 m/s', 10, 30, '#d97706'), ('Saturated steam', '20 to 40 m/s', 20, 40, RED)], 'Gases and steam', 290)
s.t(500, 534, 'Velocity, m/s', 17, A2, 'bold')
s.t(400, 578, 'Too fast: erosion, noise, pressure drop. Too slow: solids settle', 17, A2, 'bold')
fig(slug, 'flow-rate-formula-velocity-limits-chart',
    'Pipe velocity limits chart for water, pump suction, air, steam and wet gas',
    'Diagram by Instrumentation Blog of typical design velocities: water 1 to 2.5 m/s, pump suction 0.5 to 1.5, air 10 to 30, steam 20 to 40 and wet gas about 18 m/s.',
    'Recommended Velocity Limits for Liquids and Gases', s.svg())

# ================= 6. UPS capacity =================
slug = 'ups-capacity-kva-calculation'
A, A2, L = '#0369a1', '#0c4a6e', '#e0f2fe'

s = S(530, 'UPS capacity power triangle: 40 kW real power at 0.8 power factor needs 50 kVA apparent power')
s.head('UPS Capacity: kW, kVA and Power Factor', A2)
ox, oy, kk = 100, 420, 9
s.raw(f'<polygon points="{ox},{oy} {ox+40*kk},{oy} {ox+40*kk},{oy-30*kk}" fill="{L}" stroke="none"/>')
s.ln(ox, oy, ox + 40 * kk, oy, A2, 4); s.ln(ox + 40 * kk, oy, ox + 40 * kk, oy - 30 * kk, '#d97706', 4); s.ln(ox, oy, ox + 40 * kk, oy - 30 * kk, RED, 4)
s.raw(f'<path d="M{ox+70} {oy} A70 70 0 0 0 {ox+70*0.8} {oy-70*0.6}" fill="none" stroke="{A2}" stroke-width="2"/>')
s.t(ox + 85, oy - 12, 'φ', 18, A2, 'bold', 'start')
s.t(ox + 20 * kk, oy + 30, 'Real power 40 kW', 18, A2, 'bold')
s.t(ox + 40 * kk + 14, oy - 160, 'Reactive', 17, '#d97706', 'bold', 'start'); s.t(ox + 40 * kk + 14, oy - 138, '30 kVAR', 17, '#d97706', 'bold', 'start')
s.t(240, 238, 'Apparent power', 18, RED, 'bold', 'end'); s.t(240, 262, '50 kVA', 18, RED, 'bold', 'end')
s.t(ox + 130, oy - 22, 'PF = 40 ÷ 50 = 0.8', 17, A2, 'bold', 'start')
for i, (pf, tx) in enumerate((('0.7 to 0.8', 'legacy IT, mixed'), ('0.9 to 0.95', 'modern IT'), ('1.0', 'resistive load'))):
    s.box(600, 80 + i * 105, 185, 85, [f'PF {pf}', tx], L if i % 2 == 0 else '#ffffff', A2, size=17)
s.t(400, 500, 'The UPS must deliver 50 kVA, not just 40 kW, before any margin', 18, A2, 'bold')
fig(slug, 'ups-capacity-kw-kva-power-triangle-diagram',
    'UPS capacity power triangle showing 40 kW, 50 kVA and 0.8 power factor',
    'Diagram by Instrumentation Blog of the power triangle behind UPS sizing: 40 kW at 0.8 power factor needs 50 kVA, with typical load power factors listed.',
    'The UPS Capacity Formula', s.svg())

s = S(470, 'UPS kVA sizing steps: 40 kW, divide by 0.8, add 25 percent margin, round up to 80 kVA')
s.head('UPS Capacity Sizing Steps With Example', A2)
st = [['Step 1', 'Total load', '40 kW'], ['Step 2', 'Divide by PF', '40 ÷ 0.8 = 50 kVA'], ['Step 3', 'Add 25% margin', '50 × 1.25 = 62.5'], ['Step 4', 'Round up to', '80 kVA standard']]
xs = (15, 210, 405, 600)
for i in range(4): s.box(xs[i], 80, 180, 120, st[i], L if i < 3 else '#dcfce7', A2 if i < 3 else GREEN, size=17)
for i in range(3): s.ar(xs[i] + 180, 140, xs[i + 1] - 2, 140, A2)
s.ln(690, 200, 690, 240, A2, 2.5); s.ln(690, 240, 400, 240, A2, 2.5); s.ar(400, 240, 400, 263, A2)
s.dia(400, 310, 260, 90, ['N+1 redundant?'], '#ffffff', A2)
s.pl([(270, 310), (120, 310), (120, 353)], A2); s.t(195, 300, 'No', 17, A2, 'bold')
s.pl([(530, 310), (680, 310), (680, 353)], A2); s.t(605, 300, 'Yes', 17, A2, 'bold')
s.box(20, 355, 200, 75, ['Single UPS', '80 kVA'], '#ffffff', A2, size=17)
s.box(570, 355, 210, 75, ['Each module', 'carries full load'], '#ffffff', A2, size=17)
s.t(400, 455, 'Sizing on kW alone would give 40 kVA: undersized', 17, RED, 'bold')
fig(slug, 'ups-capacity-kva-sizing-steps-flowchart',
    'UPS kVA sizing flowchart from 40 kW load to an 80 kVA unit with margin',
    'Diagram by Instrumentation Blog of the four UPS sizing steps with the article example, plus the N+1 rule that each module must carry the full load.',
    'From Connected Load to Final UPS Rating', s.svg())

s = S(590, 'UPS capacity worked example bars: 40 kW, 50 kVA, 62.5 kVA, 80 kVA selected, and 40 kVA undersized if sized on kW')
s.head('UPS Capacity Worked Example: 40 kW Server Room', A2)
base, kb = 400, 3.6
s.ln(40, base, 770, base, A2, 2.5)
bars = [(40, '40 kW', 'Real', 'load', A), (50, '50 kVA', 'After PF', '0.8', A), (62.5, '62.5 kVA', 'Plus 25%', 'margin', '#0891b2'), (80, '80 kVA', 'Selected', 'UPS', GREEN), (40, '40 kVA', 'kW only', 'undersized', RED)]
for i, (v, lab, n1, n2, c) in enumerate(bars):
    x = 70 + i * 140
    rect(s, x, base - v * kb, 100, v * kb, c, c, 1, 4)
    s.t(x + 50, base - v * kb - 10, lab, 18, c, 'bold'); s.t(x + 50, base + 26, n1, 17, A2, 'bold'); s.t(x + 50, base + 48, n2, 17, GREY)
s.box(30, 480, 240, 80, ['6 to 20 kVA', 'small server rooms'], L, A2, size=17)
s.box(280, 480, 240, 80, ['40 to 120 kVA', 'mid size, light industry'], L, A2, size=17)
s.box(530, 480, 240, 80, ['160 to 500+ kVA', 'data halls, hospitals'], L, A2, size=17)
fig(slug, 'ups-capacity-worked-example-infographic',
    'UPS sizing worked example chart comparing 40 kW, 50 kVA, 62.5 kVA and 80 kVA',
    'Diagram by Instrumentation Blog of the 40 kW, 0.8 power factor example: 50 kVA, 62.5 kVA with 25 percent margin, an 80 kVA unit, and standard UPS tiers.',
    'A Real Worked Example', s.svg())

# ================= 7. Instrumentation amplifier vs op amp =================
slug = 'instrumentation-amplifier-vs-op-amp-key-differences'
A, A2, L = '#be185d', '#831843', '#fce7f3'

s = S(560, 'Three op amp instrumentation amplifier circuit with input buffers, gain resistor RG and difference stage')
s.head('Three Op Amp Instrumentation Amplifier Circuit', A2)
opamp(s, 200, 130, 'A1', A2, True); opamp(s, 200, 370, 'A2', A2, False); opamp(s, 520, 250, 'A3', A2, False)
s.ln(60, 108, 200, 108, A2, 2.5); s.t(50, 114, 'V1', 18, A, 'bold', 'end')
s.ln(60, 392, 200, 392, A2, 2.5); s.t(50, 398, 'V2', 18, A, 'bold', 'end')
# A1 feedback and RG
s.ln(200, 152, 170, 152, A2, 2.5); s.ln(170, 152, 170, 220, A2, 2.5)
s.ln(290, 130, 320, 130, A2, 2.5); s.ln(320, 130, 320, 200, A2, 2.5); s.ln(320, 200, 290, 200, A2, 2.5); res_h(s, 200, 290, 200, A2, L); s.ln(200, 200, 170, 200, A2, 2.5)
dot(s, 170, 200, A2); dot(s, 320, 130, A2)
res_v(s, 170, 220, 280, A2, '#fde68a'); s.t(150, 256, 'RG', 18, '#b45309', 'bold', 'end')
s.ln(170, 280, 170, 348, A2, 2.5); s.ln(170, 348, 200, 348, A2, 2.5)
s.ln(170, 300, 200, 300, A2, 2.5); res_h(s, 200, 290, 300, A2, L); s.ln(290, 300, 320, 300, A2, 2.5); s.ln(320, 300, 320, 370, A2, 2.5); s.ln(290, 370, 320, 370, A2, 2.5)
dot(s, 170, 300, A2); dot(s, 320, 370, A2)
s.t(245, 230, 'R1', 17, A2, 'bold'); s.t(245, 285, 'R1', 17, A2, 'bold')
# difference stage
s.ln(320, 130, 360, 130, A2, 2.5); res_h(s, 360, 420, 130, A2, L); s.ln(420, 130, 470, 130, A2, 2.5); s.ln(470, 130, 470, 228, A2, 2.5); s.ln(470, 228, 520, 228, A2, 2.5)
s.ln(320, 370, 360, 370, A2, 2.5); res_h(s, 360, 420, 370, A2, L); s.ln(420, 370, 470, 370, A2, 2.5); s.ln(470, 370, 470, 272, A2, 2.5); s.ln(470, 272, 520, 272, A2, 2.5)
s.t(390, 114, 'R2', 17, A2, 'bold'); s.t(390, 400, 'R2', 17, A2, 'bold')
dot(s, 495, 228, A2); s.ln(495, 228, 495, 180, A2, 2.5); s.ln(495, 180, 530, 180, A2, 2.5); res_h(s, 530, 590, 180, A2, L); s.ln(590, 180, 640, 180, A2, 2.5); s.ln(640, 180, 640, 250, A2, 2.5)
s.t(560, 164, 'R3', 17, A2, 'bold')
dot(s, 495, 272, A2); s.ln(495, 272, 495, 300, A2, 2.5); res_v(s, 495, 300, 350, A2, L); s.ln(495, 350, 495, 372, A2, 2.5); ground(s, 495, 372, A2)
s.t(515, 332, 'R3', 17, A2, 'bold', 'start'); s.t(520, 392, 'REF', 17, GREY, 'bold', 'start')
s.ln(610, 250, 690, 250, A2, 2.5); dot(s, 640, 250, A2); s.t(700, 256, 'Vout', 18, A, 'bold', 'start')
s.t(30, 452, 'A1, A2 input buffers: input impedance of millions of ohms', 17, A2, 'normal', 'start')
s.t(30, 482, 'RG: one external resistor sets the gain', 17, '#b45309', 'normal', 'start')
s.t(30, 512, 'A3 difference stage: laser trimmed resistors, CMRR 80 to over 100 dB', 17, A2, 'normal', 'start')
s.t(30, 542, 'Vout = gain × (V2 minus V1), common mode voltage rejected', 17, A, 'bold', 'start')
fig(slug, 'instrumentation-amplifier-vs-op-amp-three-op-amp-circuit-diagram',
    'Instrumentation amplifier circuit diagram with two input buffers, gain resistor RG and a difference amplifier stage',
    'Diagram by Instrumentation Blog of the three op amp instrumentation amplifier: buffered inputs, one gain resistor RG and a trimmed difference stage that rejects common mode voltage.',
    'Instrumentation Amplifier vs Op Amp', s.svg())

s = S(600, 'Selection flowchart: instrumentation amplifier for small differential signals, plain op amp for general gain and filters')
s.head('Instrumentation Amplifier or Op Amp: How to Choose', A2)
s.box(250, 58, 300, 50, ['Signal to amplify'], L, A2, size=18)
s.ar(400, 108, 400, 118, A2)
s.dia(400, 170, 300, 104, ['Small signal on', 'big common mode?'], '#ffffff', A2, size=17)
s.pl([(250, 170), (190, 170), (190, 268)], GREEN); s.t(220, 160, 'Yes', 17, GREEN, 'bold')
s.pl([(550, 170), (610, 170), (610, 268)], A2); s.t(580, 160, 'No', 17, A2, 'bold')
s.box(30, 270, 320, 90, ['Instrumentation amplifier', 'bridge, ECG, current shunt'], L, A2, size=17)
s.box(450, 270, 320, 90, ['Plain op amp', 'filters, integrators, fast RF'], '#ffffff', A2, size=17)
s.ar(190, 360, 190, 398, A2); s.ar(610, 360, 610, 398, A2)
s.box(30, 400, 320, 150, ['Then check', 'CMRR at the real gain', 'supply range', 'offset drift', 'bias return to ground'], '#ffffff', A2, size=17)
s.box(450, 400, 320, 150, ['Then check', 'resistor tolerance', 'limits CMRR', 'bandwidth needed', 'cost target'], '#ffffff', A2, size=17)
s.t(400, 585, 'Many front ends use both: in amp first, then an op amp filter', 17, A, 'bold')
fig(slug, 'instrumentation-amplifier-vs-op-amp-selection-flowchart',
    'Instrumentation amplifier vs op amp selection flowchart based on common mode noise, function and cost',
    'Diagram by Instrumentation Blog of a selection flow: small signals on large common mode go to an instrumentation amplifier, general gain and filter jobs to a plain op amp.',
    'Instrumentation Amplifier vs Op Amp: Quick Selection', s.svg())

s = S(500, 'Comparison of op amp difference circuit and instrumentation amplifier with a strain gauge bridge example')
s.head('Op Amp Difference Circuit vs Instrumentation Amplifier', A2)
table(s, 20, 62, [(180, 'Property'), (290, 'Op amp circuit'), (290, 'Instrumentation amp')],
      [('Input impedance', 'about 100 kΩ', 'millions of ohms'), ('Gain setting', 'four matched resistors', 'one external resistor'),
       ('CMRR', 'limited by 1% resistors', '80 to over 100 dB'), ('Parts', 'one op amp, four resistors', 'single packaged chip'),
       ('Best for', 'gain stages, filters', 'bridges, small signals')], A, A2, L, rh=46)
s.box(20, 360, 760, 115, ['Bridge example', '2 mV/V × 10 V excitation = 20 mV bridge signal', '100 dB CMRR cuts chassis noise about 100,000 times'], '#ffffff', A2, size=18)
fig(slug, 'instrumentation-amplifier-vs-op-amp-comparison-infographic',
    'Instrumentation amplifier vs op amp comparison table of input impedance, gain setting, CMRR and bridge example',
    'Diagram by Instrumentation Blog comparing a four resistor op amp difference circuit with an instrumentation amplifier, plus the 20 mV strain gauge bridge example from the article.',
    'A Real Bridge Sensor Comparison', s.svg())

# ================= 8. Wet vs dry calibration =================
slug = 'flow-meter-wet-vs-dry-calibration'
A, A2, L = '#0e7490', '#164e63', '#cffafe'

s = S(540, 'Wet vs dry calibration of a flow meter: wet tests the full measurement chain, dry tests transmitter and output only')
s.head('Flow Meter Calibration: What Wet and Dry Test', A2)
s.t(400, 92, 'Wet calibration tests the full chain', 18, A, 'bold')
s.t(400, 116, 'output compared with a reference standard', 17, GREY)
s.ln(15, 150, 775, 150, A, 3); s.ln(15, 150, 15, 170, A, 3); s.ln(775, 150, 775, 170, A, 3)
bl = [['Process fluid', 'flow profile'], ['Primary sensor', 'liner, electrodes'], ['Transmitter', 'signal processing'], ['Output', '4 to 20 mA, pulse']]
xs = (15, 210, 405, 600)
for i in range(4): s.box(xs[i], 200, 175, 90, bl[i], L if i < 2 else '#ffffff', A2, size=17)
for i in range(3): s.ar(xs[i] + 175, 245, xs[i + 1] - 2, 245, A2)
rect(s, 396, 190, 388, 110, 'none', '#d97706', 2.5, 8, '8 5')
s.t(612, 328, 'Dry calibration: electronics only', 18, '#d97706', 'bold')
s.t(202, 328, 'Bypassed by a dry check', 17, RED, 'bold')
s.box(60, 390, 270, 80, ['Simulated signal', 'mV, pulse or coil'], '#fef3c7', '#d97706', size=17)
s.pl([(330, 430), (430, 430), (430, 302)], '#d97706')
s.t(400, 515, 'A dry pass does not prove the liner and electrodes are healthy', 17, A2, 'bold')
fig(slug, 'wet-vs-dry-calibration-flow-meter-chain-diagram',
    'Wet vs dry calibration diagram showing which flow meter parts each method tests',
    'Diagram by Instrumentation Blog of a flow meter chain: wet calibration covers fluid, primary sensor, transmitter and output, while dry calibration injects a signal into the electronics only.',
    'Wet Calibration vs Dry Calibration: What Each Method Means', s.svg())

s = S(570, 'Gas and liquid flow meter calibration method selection flowchart: wet or dry calibration')
s.head('Flow Meter Calibration: Wet or Dry?', A2)
qs = [['Custody transfer', 'or fiscal meter?'], ['Sensor replaced', 'or repaired?'], ['Need better than 1%', 'or reading shifted?']]
for i, q in enumerate(qs):
    cy0 = 110 + i * 120
    s.dia(230, cy0, 320, 90, q, '#ffffff', A2, size=17)
    s.ar(390, cy0, 518, cy0, A); s.t(455, cy0 - 10, 'Yes', 17, A, 'bold')
    s.ar(230, cy0 + 45, 230, cy0 + 73, A2); s.t(242, cy0 + 66, 'No', 17, A2, 'bold', 'start')
s.box(520, 70, 260, 320, ['Wet calibration', 'real fluid against', 'a reference standard', 'API 4.2 prover', 'ISO 4185 weighing', 'ISO 6817 magmeter'], L, A2, size=17)
s.box(70, 425, 320, 110, ['Dry calibration', 'transmitter and loop check', 'utility meters, 1 to 2%'], '#fef3c7', '#d97706', size=17)
s.ar(390, 480, 478, 480, '#d97706', dash='6 4')
s.box(480, 430, 300, 100, ['Utility meters', 'wet every 2 to 5 years', 'or when readings drift'], '#ffffff', A2, size=17)
fig(slug, 'wet-vs-dry-calibration-method-selection-flowchart',
    'Gas flow meter calibration flowchart choosing wet or dry calibration for custody transfer, repairs and utilities',
    'Diagram by Instrumentation Blog of how to pick a calibration method: custody transfer, sensor work or tight accuracy need wet calibration; routine utility checks can be dry.',
    'Which Method to Use and When', s.svg())

s = S(530, 'Wet calibration methods and their uncertainty: gravimetric, volumetric, master meter and pipe prover')
s.head('Wet Calibration Methods and Uncertainty', A2)
gx0, ku = 300, 1400
def ux(v): return gx0 + v * ku
for v in (0, 0.1, 0.2, 0.3):
    s.ln(ux(v), 75, ux(v), 400, '#e5e7eb', 1.5); s.t(ux(v), 426, f'{v:g}%', 17, GREY)
s.ln(gx0, 400, ux(0.33), 400, A2, 2.5); s.t(ux(0.15), 456, 'Uncertainty, % of reading', 17, A2, 'bold')
rows = [('Gravimetric', 'weigh tank, mass ÷ time', 0.02, 0.05, A, '0.02 to 0.05%'), ('Volumetric', 'calibrated volume tank', 0.1, 0.2, '#0891b2', '0.1 to 0.2%'),
        ('Master meter', 'reference meter in series', 0.1, 0.3, '#7c3aed', '0.1 to 0.3%')]
for i, (nm, d, a, b, c, lab) in enumerate(rows):
    y = 105 + i * 85
    s.t(30, y + 4, nm, 18, A2, 'bold', 'start'); s.t(30, y + 27, d, 17, GREY, 'normal', 'start')
    rect(s, ux(a), y - 10, ux(b) - ux(a), 30, c, c, 1, 4)
    if b - a > 0.08: s.t((ux(a) + ux(b)) / 2, y + 11, lab, 17, '#ffffff', 'bold')
    else: s.t(ux(b) + 10, y + 11, lab, 17, c, 'bold', 'start')
s.t(30, 362, 'Pipe prover', 18, A2, 'bold', 'start'); s.t(30, 385, 'K factor from a known volume', 17, GREY, 'normal', 'start')
s.t(ux(0.02), 372, 'oil and gas fiscal metering, API 4.2', 17, A2, 'normal', 'start')
s.box(60, 470, 680, 50, ['Dry calibration cannot confirm total system accuracy'], '#fef3c7', '#d97706', size=18)
fig(slug, 'wet-vs-dry-calibration-uncertainty-chart',
    'Flow meter wet calibration uncertainty chart for gravimetric, volumetric, master meter and pipe prover methods',
    'Diagram by Instrumentation Blog of wet calibration uncertainty: gravimetric 0.02 to 0.05 percent, volumetric 0.1 to 0.2 percent and master meter 0.1 to 0.3 percent.',
    'Wet Calibration: Methods and Equipment Used', s.svg())

# ================= 9. NPSH and cavitation =================
slug = 'npsh-and-cavitation-explained'
A, A2, L = '#4338ca', '#312e81', '#e0e7ff'

s = S(540, 'NPSH available diagram: tank 3 m above pump, atmospheric head, suction friction and vapor pressure terms')
s.head('NPSH Available: Terms on a Pump Suction', A2)
s.t(170, 82, 'Ha = 10.33 m at sea level', 17, A2, 'bold')
rect(s, 80, 120, 180, 140, '#ffffff', A2, 3)
rect(s, 82, 160, 176, 98, L, L, 0); s.ln(82, 160, 258, 160, A, 2.5)
for x in (115, 170, 225): s.ar(x, 92, x, 157, A2)
s.t(170, 220, 'Tank', 17, A2, 'bold')
s.ln(220, 260, 220, 420, A, 12); s.ln(214, 420, 515, 420, A, 12)
s.ln(30, 420, 790, 420, GREY, 1.5, '8 6'); s.t(790, 405, 'Pump centerline', 17, GREY, 'normal', 'end')
s.ln(45, 160, 45, 420, RED, 2.5); s.ar(45, 290, 45, 162, RED); s.ar(45, 290, 45, 418, RED)
s.t(55, 300, 'Hz = 3 m', 17, RED, 'bold', 'start')
s.t(370, 456, 'Hf = 0.8 m friction loss', 17, A2, 'bold')
circ(s, 560, 420, 45, L, A2, 3); s.t(560, 426, 'Pump', 17, A2, 'bold')
s.ln(560, 375, 560, 300, A, 12); s.ln(554, 300, 790, 300, A, 12)
s.t(560, 495, 'Hvp = 0.32 m, water at 25°C', 17, A2, 'bold')
s.box(400, 70, 385, 140, ['NPSHa = Ha ± Hz minus Hf minus Hvp', '10.33 + 3 minus 0.8 minus 0.32', '= 12.21 m'], L, A2, size=18)
fig(slug, 'npsh-and-cavitation-suction-head-diagram',
    'NPSH and cavitation diagram of pump suction head, static head, friction and vapor pressure',
    'Diagram by Instrumentation Blog of the NPSHa terms on a pump suction: 10.33 m atmospheric head plus 3 m static head, minus 0.8 m friction and 0.32 m vapor pressure.',
    'NPSH Available Formula', s.svg())

s = S(590, 'How cavitation happens in a centrifugal pump when NPSH available falls below NPSH required')
s.head('How Pump Cavitation Happens, Step by Step', A2)
st = [['1. Suction pressure', 'falls: lift, friction', 'or hot liquid'], ['2. NPSHa drops', 'below NPSHr', 'of the pump'], ['3. Liquid boils', 'at the pump inlet', 'vapor bubbles form'],
      ['4. Bubbles travel', 'into high pressure', 'impeller zone'], ['5. Bubbles collapse', 'shockwave and', 'micro jet of liquid'], ['6. Damage', 'pitting, noise,', 'seal and bearing wear']]
xs = (25, 285, 545)
for i in range(3): s.box(xs[i], 70, 230, 100, st[i], L, A2, size=17)
for i in range(3): s.box(xs[2 - i], 240, 230, 100, st[3 + i], '#fee2e2' if i else '#ffffff', RED if i else A2, size=17)
s.ar(255, 120, 283, 120, A2); s.ar(515, 120, 543, 120, A2); s.ar(660, 170, 660, 238, A2)
s.ar(545, 290, 517, 290, RED); s.ar(285, 290, 257, 290, RED)
s.box(60, 395, 680, 165, ['Prevention', 'keep NPSHa above NPSHr by 0.5 to 1.0 m or 10%', 'larger, shorter suction line with fewer elbows', 'check Hvp at the worst case liquid temperature', 'remember NPSHr already allows a 3% head drop'], '#dcfce7', GREEN, size=18)
fig(slug, 'npsh-and-cavitation-mechanism-flowchart',
    'Pump cavitation flowchart from low suction pressure to bubble collapse and impeller damage, with prevention steps',
    'Diagram by Instrumentation Blog of how cavitation develops when NPSHa falls below NPSHr, from boiling at the inlet to bubble collapse, and how to prevent it.',
    'What is NPSH and Cavitation?', s.svg())

s = S(560, 'NPSHa worked example waterfall: 10.33 plus 3 minus 0.8 minus 0.32 equals 12.21 m against NPSHr 4.5 m, margin 7.71 m')
s.head('NPSHa vs NPSHr Worked Example', A2)
base, km = 470, 25
def my(m): return base - m * km
for m in range(0, 15, 2):
    s.ln(70, my(m), 760, my(m), '#e5e7eb', 1.5); s.t(60, my(m) + 6, str(m), 17, GREY, 'normal', 'end')
s.t(30, 92, 'Head, m', 17, A2, 'bold', 'start')
s.ln(70, base, 760, base, A2, 2.5)
wf = [('Ha', 0, 10.33, A, '10.33'), ('Hz', 10.33, 13.33, GREEN, '+3'), ('Hf', 12.53, 13.33, RED, '0.8'), ('Hvp', 12.21, 12.53, RED, '0.32')]
for i, (nm, lo, hi, c, lab) in enumerate(wf):
    x = 90 + i * 95
    rect(s, x, my(hi), 75, (hi - lo) * km, c, c, 1)
    s.t(x + 37, my(hi) - 10 if i != 3 else my(13.33) - 10, lab, 17, c, 'bold'); s.t(x + 37, base + 26, nm, 18, A2, 'bold')
    if i < 3:
        lv = hi if i < 2 else lo
        s.ln(x + 75, my(lv), x + 95, my(lv), GREY, 1.5, '4 3')
rect(s, 490, my(12.21), 80, 12.21 * km, A2, A2, 1); s.t(530, my(12.21) - 10, '12.21', 17, A2, 'bold'); s.t(530, base + 26, 'NPSHa', 18, A2, 'bold')
rect(s, 600, my(4.5), 80, 4.5 * km, '#d97706', '#d97706', 1); s.t(640, my(4.5) - 10, '4.5', 17, '#d97706', 'bold'); s.t(640, base + 26, 'NPSHr', 18, '#d97706', 'bold')
s.ln(570, my(12.21), 715, my(12.21), GREY, 1.5, '5 4'); s.ln(680, my(4.5), 715, my(4.5), GREY, 1.5, '5 4')
s.ar(712, (my(12.21) + my(4.5)) / 2, 712, my(12.21) + 2, GREEN); s.ar(712, (my(12.21) + my(4.5)) / 2, 712, my(4.5) - 2, GREEN)
s.t(722, 250, 'Margin', 17, GREEN, 'bold', 'start'); s.t(722, 272, '7.71 m', 17, GREEN, 'bold', 'start'); s.t(722, 294, 'safe', 17, GREEN, 'normal', 'start')
s.t(400, 535, 'Rule: NPSHa must exceed NPSHr by 0.5 to 1.0 m or 10%', 18, A2, 'bold')
fig(slug, 'npsh-and-cavitation-npsha-calculation-infographic',
    'NPSHa calculation chart giving 12.21 m against a 4.5 m NPSHr with safe margin',
    'Diagram by Instrumentation Blog of the worked example as a head budget: NPSHa of 12.21 m against an NPSHr of 4.5 m leaves a safe 7.71 m margin.',
    'Difference between NPSHa and NPSHr', s.svg())

# ================= 10. Control valve troubleshooting =================
slug = 'control-valve-troubleshooting'
A, A2, L = '#a16207', '#713f12', '#fef9c3'

s = S(540, 'Control valve diagram for troubleshooting: DCS output, marshalling fuse, positioner, instrument air, AFR, accessories, actuator and valve body')
s.head('Control Valve Signal and Air Path for Troubleshooting', A2)
s.box(20, 90, 180, 70, ['DCS or PLC', 'analog output'], L, A2, size=17)
s.box(290, 90, 180, 70, ['Marshalling', 'cabinet fuse'], '#ffffff', A2, size=17)
s.box(570, 90, 200, 70, ['Valve positioner', '4 to 20 mA in'], L, A2, size=17)
s.ar(200, 125, 288, 125, A2); s.ar(470, 125, 568, 125, A2); s.t(519, 115, 'cable', 17, GREY)
s.pl([(670, 90), (670, 70), (110, 70), (110, 88)], '#0891b2', 2.5, True, '6 4'); s.t(390, 62, 'Position feedback 0 to 100%', 17, '#0891b2', 'bold')
s.box(20, 230, 180, 70, ['Instrument air', 'header valve'], '#ffffff', A2, size=17)
s.box(290, 230, 180, 70, ['Air filter', 'regulator (AFR)'], L, A2, size=17)
s.ar(200, 265, 288, 265, '#0891b2'); s.pl([(470, 265), (640, 265), (640, 162)], '#0891b2'); s.t(555, 290, 'set to datasheet', 17, GREY)
s.ar(720, 160, 720, 330, A2)
s.raw(f'<ellipse cx="690" cy="360" rx="80" ry="30" fill="{L}" stroke="{A2}" stroke-width="2.5"/>'); s.t(690, 366, 'Actuator', 17, A2, 'bold')
s.ln(690, 390, 690, 456, A2, 4)
s.ln(560, 470, 790, 470, A2, 6)
s.raw(f'<polygon points="660,452 660,488 690,470" fill="#ffffff" stroke="{A2}" stroke-width="2.5"/>')
s.raw(f'<polygon points="720,452 720,488 690,470" fill="#ffffff" stroke="{A2}" stroke-width="2.5"/>')
s.t(690, 515, 'Valve body', 17, A2, 'bold')
s.box(250, 335, 260, 90, ['Accessories', 'booster, quick exhaust', 'trip valve, vent port'], '#ffffff', A2, size=17)
s.ln(510, 380, 610, 380, A2, 2.5, '6 4')
fig(slug, 'control-valve-troubleshooting-parts-diagram',
    'Control valve diagram with DCS signal, fuse, positioner, air filter regulator, accessories, actuator and valve body',
    'Diagram by Instrumentation Blog of the control valve parts checked during troubleshooting: DCS signal and fuse, positioner, instrument air and AFR, accessories, actuator and valve body.',
    'Understanding How a Control Valve Works', s.svg())

s = S(600, 'Control valve troubleshooting decision flowchart: air supply, DCS command, feedback, actuator and valve body')
s.head('Control Valve Troubleshooting Decision Flow', A2)
s.box(80, 52, 400, 50, ['Visual check: leaks, tubing, fittings'], L, A2, size=17)
s.ar(280, 102, 280, 118, A2)
qs = [['Air supply at', 'positioner?'], ['Valve moves on', 'DCS command?'], ['Command equals', 'feedback?'], ['Stroke smooth,', 'no sticking?']]
acts = [['Open header valve,', 'set AFR to datasheet'], ['Check interlocks, fuse,', 'cable and mA signal'], ['Calibrate, or replace', 'positioner, recalibrate'], ['External air on actuator:', 'passing: overhaul it,', 'else inspect valve body']]
for i in range(4):
    cy0 = 160 + i * 100
    s.dia(280, cy0, 330, 80, qs[i], '#ffffff', A2, size=17)
    s.ar(445, cy0, 498, cy0, RED); s.t(470, cy0 - 10, 'No', 17, RED, 'bold')
    s.box(500, cy0 - 38, 280, 76, acts[i], '#fee2e2' if i == 3 else '#ffffff', RED if i == 3 else A2, size=17)
    s.ar(280, cy0 + 40, 280, cy0 + 58, A2); s.t(292, cy0 + 54, 'Yes', 17, GREEN, 'bold', 'start')
s.box(80, 518, 400, 64, ['Final stroke test', 'command, movement, feedback in sync'], L, A2, size=17)
fig(slug, 'control-valve-troubleshooting-decision-flowchart',
    'Control valve troubleshooting flowchart checking air supply, DCS command, feedback, actuator and valve body',
    'Diagram by Instrumentation Blog of a troubleshooting flow: start at air supply and signal, then positioner feedback, then external air on the actuator, and finally the valve body.',
    'Step-by-Step Control-Valve Troubleshooting', s.svg())

s = S(490, 'Control valve troubleshooting: 24 steps grouped into six areas from air supply to valve body')
s.head('24 Control Valve Troubleshooting Steps in 6 Groups', A2)
cards = [('Air supply', ['Steps 1 to 4', 'leaks, tubing, AFR', 'pressure per datasheet']), ('Signal and wiring', ['Steps 5 to 7, 11, 13', 'fuse, cable, interlocks', 'mA at positioner']),
         ('Stroke, feedback', ['Steps 8 to 10, 12', '0 to 100% stroke test', 'calibrate feedback']), ('Positioner, parts', ['Steps 14 to 16', 'booster, quick exhaust', 'trip valve, vent port']),
         ('Actuator', ['Steps 17 to 20', 'external air, passing', 'bench set, fail action']), ('Valve body', ['Steps 21 to 24', 'decouple, inspect body', 'mark, remove, retest'])]
cols = [A, '#0891b2', '#7c3aed', '#15803d', '#c2410c', '#be185d']
for i, (t, ls) in enumerate(cards):
    x = 20 + (i % 3) * 260; y = 65 + (i // 3) * 180
    rect(s, x, y, 240, 150, '#ffffff', cols[i], 2.5, 10)
    num(s, x + 22, y + 30, i + 1, cols[i])
    s.t(x + 137, y + 38, t, 20, cols[i], 'bold')
    for k2, ln in enumerate(ls): s.t(x + 120, y + 72 + k2 * 23, ln, 17, INK)
s.t(400, 460, 'Work from the air supply and signal toward the valve body', 18, A2, 'bold')
fig(slug, 'control-valve-troubleshooting-24-steps-infographic',
    'Control valve troubleshooting infographic grouping 24 steps into air, signal, feedback, positioner, actuator and body',
    'Diagram by Instrumentation Blog grouping the 24 control valve troubleshooting steps into six areas, from instrument air and signal checks through to valve body overhaul.',
    'Control Valve Troubleshooting Guide: 24 Common Problems and Practical Solutions', s.svg())

main()
