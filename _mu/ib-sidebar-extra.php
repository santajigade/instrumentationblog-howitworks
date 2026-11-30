<?php
/**
 * Plugin Name: IB sidebar extra sections
 * Description: Adds four more sections to the article sidebar (after the IB Sidebar snippet), with an IB_Sidebar ad between each.
 */
if ( ! defined( 'ABSPATH' ) ) { exit; }
function ibsx_ad() {
	return '<div class="ibsb-ad ibsx-wad"><div class="ibsx-adl">Advertisement</div><ins class="adsbygoogle" style="display:block" data-ad-client="ca-pub-3931314195561246" data-ad-slot="6904203044" data-ad-format="auto" data-full-width-responsive="true"></ins><script>(adsbygoogle = window.adsbygoogle || []).push({});</script></div>';
}
function ibsx_list( $h, $rows, $play = false ) {
	$s = home_url( '/' );
	$o = '<div class="ibsb-box"><div class="ibsb-h">' . esc_html( $h ) . '</div>';
	foreach ( $rows as $r ) {
		$o .= '<a class="' . ( $play ? 'ibsx-hw' : 'ibsb-line' ) . '" href="' . esc_url( $s . $r[0] ) . '">' . ( $play ? '<span class="ibsx-play">&#9654;</span>' : '' ) . '<span class="ibsb-t">' . esc_html( $r[1] ) . '</span>' . ( ! empty( $r[2] ) ? '<span class="ibsb-m">' . esc_html( $r[2] ) . '</span>' : '' ) . '</a>';
	}
	return $o;
}
add_action( 'dynamic_sidebar_after', function ( $index ) {
	if ( 'sidebar' !== $index || is_admin() || ! is_singular( 'post' ) ) { return; }
	$o  = ibsx_ad();
	$o .= ibsx_list( 'Free Excel tools and cheat sheets', array(
		array( 'downloads/excel-calculators/', 'Excel calculation tools', 'Ready to use engineering workbooks' ),
		array( 'downloads/cheat-sheets/', 'Cheat sheets', 'One page references for the field' ),
		array( 'downloads/templates/', 'Templates and downloads', 'Datasheets, checklists and forms' ),
		array( 'downloads/fault-finding-guides/', 'Fault finding guides', 'Step by step troubleshooting' ),
	) ) . '</div>';
	$o .= ibsx_ad();
	$o .= ibsx_list( 'Practice tests', array(
		array( 'tools/practice-tests/flow-measurement-quiz/', 'Flow Measurement Quiz', '15 questions, instant score' ),
		array( 'tools/practice-tests/pressure-measurement-quiz/', 'Pressure Measurement Quiz', '15 questions, instant score' ),
		array( 'tools/practice-tests/level-measurement-quiz/', 'Level Measurement Quiz', '15 questions, instant score' ),
		array( 'tools/practice-tests/plc-and-signals-quiz/', 'PLC, 4 to 20 mA and Modbus Quiz', '15 questions, instant score' ),
	) ) . '<a class="ibsx-more" href="' . esc_url( home_url( '/tools/practice-tests/' ) ) . '">All practice tests &#8594;</a></div>';
	$o .= ibsx_ad();
	$o .= ibsx_list( 'How It Works animations', array(
		array( 'how-it-works/orifice-plate/', 'How an Orifice Plate Works' ),
		array( 'how-it-works/magnetic-flow-meter/', 'How a Magnetic Flow Meter Works' ),
		array( 'how-it-works/vortex-flow-meter/', 'How a Vortex Flow Meter Works' ),
		array( 'how-it-works/coriolis-flow-meter/', 'How a Coriolis Flow Meter Works' ),
	), true ) . '<a class="ibsx-more" href="' . esc_url( home_url( '/how-it-works/' ) ) . '">See all animations &#8594;</a></div>';
	$o .= ibsx_ad();
	$o .= ibsx_list( 'Engineering glossary', array(
		array( 'glossary/vena-contracta/', 'Vena Contracta', 'Flow measurement' ),
		array( 'glossary/specific-gravity/', 'Specific Gravity', 'Process basics' ),
		array( 'glossary/absolute-pressure/', 'Absolute Pressure', 'Pressure measurement' ),
		array( 'glossary/adc-resolution/', 'ADC Resolution', 'Signals and PLC' ),
		array( 'glossary/ip-converter/', 'I/P Converter', 'Control valves' ),
	) ) . '<a class="ibsx-more" href="' . esc_url( home_url( '/glossary/' ) ) . '">Browse the A to Z glossary &#8594;</a></div>';
	$o .= ibsx_ad();
	echo '<div class="ibsb ibsx-extra">' . $o . '</div>'; // phpcs:ignore
}, 100 );
add_action( 'wp_head', function () {
	if ( ! is_singular( 'post' ) ) { return; }
	echo '<style id="ibsx-extra-css">.ibsx-extra{margin-top:22px}.ibsx-adl{font-size:11px;letter-spacing:.12em;color:#9ca3af;text-transform:uppercase;margin-bottom:6px}.ibsx-hw{display:flex;align-items:center;gap:10px;padding:9px 0;border-bottom:1px dashed #e5e7eb}.ibsx-play{flex:none;width:28px;height:28px;border-radius:50%;background:#f97316;color:#fff;font-size:11px;display:flex;align-items:center;justify-content:center}.ibsx-more{display:block;margin-top:10px;font-weight:700;font-size:14px;color:#0077c0 !important}.ibsx-wad:has(ins[data-ad-status="unfilled"]){display:none}</style>' . "\n";
} );
