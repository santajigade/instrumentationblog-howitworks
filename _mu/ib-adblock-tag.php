<?php
/**
 * Plugin Name: IB ad blocking recovery tag
 * Description: Google AdSense ad blocking recovery tag (measurement; message stays in Draft in AdSense).
 */
if ( ! defined( 'ABSPATH' ) ) { exit; }
add_action( 'wp_head', function () {
	echo '<script async src="https://fundingchoicesmessages.google.com/i/pub-3931314195561246?ers=1"></script><script>(function() {function signalGooglefcPresent() {if (!window.frames[\'googlefcPresent\']) {if (document.body) {const iframe = document.createElement(\'iframe\'); iframe.style = \'width: 0; height: 0; border: none; z-index: -1000; left: -1000px; top: -1000px;\'; iframe.style.display = \'none\'; iframe.name = \'googlefcPresent\'; document.body.appendChild(iframe);} else {setTimeout(signalGooglefcPresent, 0);}}}signalGooglefcPresent();})();</script>' . "\n";
}, 1 );
