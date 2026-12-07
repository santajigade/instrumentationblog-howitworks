/* Instrumentation Blog house promo: when AdSense leaves one of OUR manual ad boxes unfilled,
   show a small eBook card there instead of an empty gap. Real ads are never touched or re-requested. */
(function () {
  if (window.__ibHouse) return; window.__ibHouse = 1;
  var S = 'https://www.instrumentationblog.in/instrumentation-ebooks/', U = 'https://www.instrumentationblog.in/wp-content/uploads/';
  var B = [
    ['field-instruments-calibration-ebook', 'Practical Guide to Field Instruments and Calibration', '$4.99', '2026/11/field-instruments-calibration-ebook-cover.webp', /calibrat|transmitter|field-instrument/],
    ['plc-and-control-systems-ebook', 'PLC and Control Systems', '$5.99', '2026/11/plc-control-systems-ebook-cover.webp', /plc|ladder|automation|logic/],
    ['control-valve-sizing-selection-ebook', 'Control Valve Sizing and Selection', '$5.99', '2026/11/control-valve-sizing-selection-ebook-cover.webp', /valve|actuator|positioner|cv-|cavitation/],
    ['functional-safety-sis-sil-ebook', 'Functional Safety in Practice: SIS, SIL and SIF', '$6.99', '2026/11/functional-safety-ebook-cover.webp', /sil|sis|safety|sif|61511|61508|interlock|esd/],
    ['hazardous-area-instrumentation-ebook', 'Hazardous Area Instrumentation', '$5.99', '2026/11/hazardous-area-instrumentation-ebook-cover.webp', /hazard|atex|explosion|intrinsic|zone|ex-d|flameproof/],
    ['instrumentation-interview-questions-ebook', 'Instrumentation Interview Guide', '$2.99', '2026/11/instrumentation-interview-guide-cover.webp', /interview|question|viva|mcq|basics/],
    ['flow-measurement-ebook', 'Flow Measurement Guide', '$6.99', '2026/11/flow-measurement-ebook-cover.webp', /flow|orifice|venturi|magnetic|vortex|rotameter/],
    ['pressure-measurement-ebook', 'Pressure Measurement Guide', '$6.99', '2026/11/pressure-measurement-ebook-cover-v2.webp', /pressure|gauge|vacuum|manometer|diaphragm/],
    ['level-measurement-ebook', 'Level Measurement Guide', '$6.99', '2026/11/level-measurement-ebook-cover-v2.webp', /level|radar|ultrasonic|float|displacer|tank|bridle/],
    ['temperature-measurement-ebook', 'Temperature Measurement Guide', '$6.99', '2026/11/temperature-measurement-ebook-cover.webp', /temperature|rtd|pt100|thermocouple|thermowell|thermistor|pyrometer/],
    ['industrial-communication-protocols-ebook', 'Industrial Communication Protocols in Practice', '$6.99', '2026/12/industrial-communication-protocols-ebook-cover.webp', /modbus|profibus|profinet|hart|fieldbus|opc|io-link|ethernet|protocol|rs485|rs-485|communication/],
    ['process-control-pid-tuning-ebook', 'Process Control and PID Tuning', '$6.99', '2026/12/process-control-pid-tuning-ebook-cover.webp', /pid|tuning|cascade|feedforward|control-loop|ratio-control|split-range|process-control/],
    ['instrumentation-design-documentation-ebook', 'Instrumentation Design and Documentation', '$7.99', '2026/12/instrumentation-design-documentation-ebook-cover.webp', /p-id|p&id|pid-symbol|datasheet|loop-diagram|hook-up|hookup|cable-schedule|instrument-index|symbol|documentation|isa-5/],
    ['process-analyzers-ebook', 'Process Analyzers in Practice', '$7.99', '2026/12/process-analyzers-ebook-cover.webp', /analy[sz]er|ph-|conductivity|dissolved|oxygen|chromatograph|turbidity|cems|moisture|dew-point|gas-detect/],
    ['dcs-scada-systems-ebook', 'DCS and SCADA Systems in Practice', '$7.99', '2026/12/dcs-scada-systems-ebook-cover.webp', /dcs|scada|hmi|rtu|historian|alarm-management|distributed-control/],
    ['vfd-motor-control-ebook', 'VFDs and Motor Control in Practice', '$7.99', '2026/12/vfd-motor-control-ebook-cover.webp', /vfd|drive|motor|inverter|starter|soft-start|harmonic|induction/],
    ['vibration-monitoring-machinery-protection-ebook', 'Vibration Monitoring and Machinery Protection in Practice', '$7.99', '2026/12/vibration-monitoring-machinery-protection-ebook-cover.webp', /vibration|accelerometer|proximity|bearing|balancing|alignment|api-670|machinery/],
    ['boiler-combustion-control-ebook', 'Boiler and Combustion Control in Practice', '$7.99', '2026/12/boiler-combustion-control-ebook-cover.webp', /boiler|combustion|burner|drum|steam|flame|furnace|feedwater/],
    ['industrial-cybersecurity-iec-62443-ebook', 'Industrial Cybersecurity (IEC 62443) in Practice', '$7.99', '2026/12/industrial-cybersecurity-iec-62443-ebook-cover.webp', /cyber|security|62443|firewall|network-segment|ot-security/],
    ['loop-checking-commissioning-ebook', 'Loop Checking and Commissioning in Practice', '$7.99', '2026/12/loop-checking-commissioning-ebook-cover.webp', /loop-check|commissioning|loop-test|4-20|loop-test/],
    ['custody-transfer-fiscal-metering-ebook', 'Custody Transfer and Fiscal Metering in Practice', '$7.99', '2026/12/custody-transfer-fiscal-metering-ebook-cover.webp', /custody|fiscal|metering|prover|flow-computer|coriolis|ultrasonic-flow|gas-meter|billing/],
    ['instrumentation-engineers-toolkit', "Instrumentation Engineer's Toolkit", '$9.99', '2026/11/instrumentation-engineers-toolkit-cover-v2.webp', /tool|template|excel|checklist|download/]
  ];
  var path = (location.pathname + ' ' + document.title).toLowerCase();
  if (path.indexOf('/instrumentation-ebooks/') >= 0) return;           // shop pages sell books already
  var order = B.map(function (b, i) { return [b[4].test(path) ? 0 : 1, (i * 7 + path.length) % B.length, b]; })
    .sort(function (a, b) { return a[0] - b[0] || a[1] - b[1]; }).map(function (x) { return x[2]; });
  var used = 0;
  var css = '.ibhp-house{display:block !important}' +
    '.whc-ad.ibhp-house:has(ins[data-ad-status="unfilled"]),.ibuc-ad.ibhp-house:has(ins[data-ad-status="unfilled"]),.ibsx-ad.ibhp-house:has(ins[data-ad-status="unfilled"]),.ibsb-ad.ibhp-house:has(ins[data-ad-status="unfilled"]),.ibar-ad.ibhp-house:has(ins[data-ad-status="unfilled"]),.ibsx-wad.ibhp-house:has(ins[data-ad-status="unfilled"]){display:block !important}' +
    '.ibhp-house ins.adsbygoogle{display:none !important}' +
    '.ibhp-card{display:flex !important;flex-direction:row !important;gap:16px;align-items:center;max-width:620px;margin:6px auto 0;padding:14px 16px;background:#f6f8fc;border:1px solid #dde3ee;border-radius:14px;text-align:left;font-family:"Segoe UI",Arial,sans-serif;text-decoration:none !important;color:#1f2733 !important;transition:box-shadow .15s,transform .15s}' +
    '.ibhp-card:hover{box-shadow:0 8px 22px rgba(11,37,64,.12);transform:translateY(-2px)}' +
    '.ibhp-card img{width:72px;height:auto;flex:none;border-radius:4px;box-shadow:0 6px 14px rgba(0,0,0,.25);margin:0 !important}' +
    '.ibhp-txt{display:flex !important;flex-direction:column;gap:4px;min-width:0;text-align:left}.ibhp-tag{font-size:12px;font-weight:700;color:#0077c0;text-transform:uppercase;letter-spacing:.05em}' +
    '.ibhp-t{font-size:17px;font-weight:800;line-height:1.3;color:#0b2540}.ibhp-row{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin-top:4px}' +
    '.ibhp-p{font-weight:800;color:#1f9d55}.ibhp-btn{display:inline-block;background:#ffed00;color:#0b2540;font-weight:800;font-size:14px;padding:7px 14px;border-radius:8px}' +
    '.ibsx .ibhp-card,.ibsb .ibhp-card{flex-direction:column !important;text-align:center}.ibsx .ibhp-txt,.ibsb .ibhp-txt{text-align:center;align-items:center}.ibsx .ibhp-card img,.ibsb .ibhp-card img{width:110px}.ibsx .ibhp-row,.ibsb .ibhp-row{justify-content:center}';
  var st = document.createElement('style'); st.id = 'ibhp-css'; st.textContent = css; document.head.appendChild(st);
  function box(ins) { return ins.closest('.whc-ad,.ibuc-ad,.ibsx-ad,.ibsb-ad,.ibar-ad'); }
  function fill(ins) {
    var b = box(ins); if (!b || b.classList.contains('ibhp-house')) return;
    var k = order[used++ % order.length];
    b.classList.add('ibhp-house');
    var w = b.querySelectorAll('span,div');
    for (var i = 0; i < w.length; i++) { if (!w[i].children.length && /^\s*advertisement\s*$/i.test(w[i].textContent)) w[i].textContent = 'From Instrumentation Blog'; }
    var a = document.createElement('a'); a.className = 'ibhp-card'; a.href = S + k[0] + '/';
    a.innerHTML = '<img src="' + U + k[3] + '" alt="' + k[1] + ' eBook cover" width="72" height="102" loading="lazy">' +
      '<span class="ibhp-txt"><span class="ibhp-tag">eBook</span><span class="ibhp-t">' + k[1] + '</span>' +
      '<span class="ibhp-row"><span class="ibhp-p">' + k[2] + '</span><span class="ibhp-btn">Get the eBook &#8594;</span></span></span>';
    ins.parentNode.insertBefore(a, ins.nextSibling);
  }
  function scan() { var l = document.querySelectorAll('ins.adsbygoogle[data-ad-status="unfilled"]'); for (var i = 0; i < l.length; i++) fill(l[i]); }
  new MutationObserver(function (m) { for (var i = 0; i < m.length; i++) { var t = m[i].target; if (t.tagName === 'INS' && t.getAttribute('data-ad-status') === 'unfilled') fill(t); } })
    .observe(document.documentElement, { subtree: true, attributes: true, attributeFilter: ['data-ad-status'] });
  scan(); setTimeout(scan, 4000);
})();
