<?php
/**
 * Plugin Name: IB menu columns
 * Description: Shows the long Tools and Calculators dropdowns in two columns on desktop.
 */
if ( ! defined( 'ABSPATH' ) ) { exit; }
add_action( 'wp_head', function () {
	echo '<style id="ib-menu-cols">@media (min-width:992px){#menu-item-19423>.sub-menu{columns:2;column-gap:0;width:560px !important;min-width:560px !important}#menu-item-19423>.sub-menu>li{break-inside:avoid;width:auto !important}}</style>' . "\n";
}, 99 );
