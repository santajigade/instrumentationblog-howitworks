// IB download leads with email code check (used by /assets/ib-dl-limit.js).
// POST /wp-json/ib/v1/lead/start  {email, website (honeypot), page, file}  sends a 6 digit code
// POST /wp-json/ib/v1/lead/verify {email, code}                          saves the verified lead
// GET  /wp-json/ib/v1/leads (admins only) returns the stored list.
function ib_lead_check_email( $raw ) {
	$email = strtolower( trim( (string) $raw ) );
	if ( strlen( $email ) > 100 || ! is_email( $email ) || ! preg_match( '/^[a-z0-9._%+\-]+@[a-z0-9.\-]+\.[a-z]{2,}$/', $email ) ) {
		return new WP_Error( 'bad_email', 'Please enter a valid email address.', array( 'status' => 400 ) );
	}
	list( $local, $domain ) = explode( '@', $email, 2 );
	$typos = array(
		'gmial.com' => 'gmail.com', 'gamil.com' => 'gmail.com', 'gmai.com' => 'gmail.com', 'gmail.co' => 'gmail.com', 'gmail.con' => 'gmail.com', 'gmal.com' => 'gmail.com', 'gnail.com' => 'gmail.com', 'gmail.cm' => 'gmail.com',
		'yahoo.co' => 'yahoo.com', 'yaho.com' => 'yahoo.com', 'yahoo.con' => 'yahoo.com', 'hotmial.com' => 'hotmail.com', 'hotmal.com' => 'hotmail.com', 'outlok.com' => 'outlook.com', 'outlook.co' => 'outlook.com', 'rediffmal.com' => 'rediffmail.com',
	);
	if ( isset( $typos[ $domain ] ) ) {
		return new WP_Error( 'typo', 'Did you mean ' . $local . '@' . $typos[ $domain ] . '?', array( 'status' => 400 ) );
	}
	$fake = array( 'example.com', 'example.org', 'example.net', 'test.com', 'test.in', 'abc.com', 'xyz.com', 'asdf.com', 'email.com', 'domain.com', 'company.com', 'localhost' );
	$disposable = array( 'mailinator.com', 'guerrillamail.com', 'guerrillamail.net', 'sharklasers.com', 'grr.la', '10minutemail.com', '10minutemail.net', 'tempmail.com', 'temp-mail.org', 'temp-mail.io', 'tempmail.net', 'tempail.com', 'tempr.email', 'yopmail.com', 'yopmail.net', 'trashmail.com', 'getnada.com', 'nada.email', 'dispostable.com', 'maildrop.cc', 'fakeinbox.com', 'throwawaymail.com', 'mintemail.com', 'emailondeck.com', 'moakt.com', 'mohmal.com', 'burnermail.io', 'mailnesia.com', 'mytemp.email', 'discard.email', 'mailcatch.com', 'inboxkitten.com', 'mail.tm', 'spamgourmet.com', 'getairmail.com', 'tmpmail.org', 'tmpmail.net', 'emailfake.com', 'fakemail.net', 'mailpoof.com', 'spambox.us', 'trash-mail.com', 'linshiyouxiang.net', 'dropmail.me', 'minuteinbox.com', 'mail7.io', 'mailsac.com' );
	if ( in_array( $domain, $fake, true ) || preg_match( '/^(test|testing|asdf|abc|xyz|none|noemail|no-reply|noreply|fake|null)$/', $local ) ) {
		return new WP_Error( 'fake_email', 'Please use your real email address.', array( 'status' => 400 ) );
	}
	if ( in_array( $domain, $disposable, true ) ) {
		return new WP_Error( 'disposable', 'Temporary email addresses are not accepted. Please use your work or personal email.', array( 'status' => 400 ) );
	}
	if ( function_exists( 'checkdnsrr' ) && ! checkdnsrr( $domain, 'MX' ) && ! checkdnsrr( $domain, 'A' ) ) {
		return new WP_Error( 'no_mx', 'This email domain does not accept mail. Please check the address.', array( 'status' => 400 ) );
	}
	return $email;
}
function ib_lead_ip() {
	if ( isset( $_SERVER['HTTP_CF_CONNECTING_IP'] ) ) {
		return $_SERVER['HTTP_CF_CONNECTING_IP'];
	}
	return isset( $_SERVER['REMOTE_ADDR'] ) ? $_SERVER['REMOTE_ADDR'] : '';
}
function ib_lead_bump( $key, $max, $ttl ) {
	$n = (int) get_transient( $key );
	if ( $n >= $max ) {
		return false;
	}
	set_transient( $key, $n + 1, $ttl );
	return true;
}
add_action( 'rest_api_init', function () {
	register_rest_route( 'ib/v1', '/lead/start', array(
		'methods'             => 'POST',
		'permission_callback' => '__return_true',
		'callback'            => function ( WP_REST_Request $r ) {
			if ( trim( (string) $r->get_param( 'website' ) ) !== '' ) {
				return array( 'ok' => true ); // bot filled the hidden field
			}
			$email = ib_lead_check_email( $r->get_param( 'email' ) );
			if ( is_wp_error( $email ) ) {
				return $email;
			}
			$tm = new WP_Error( 'too_many', 'Too many codes requested. Please try again in an hour.', array( 'status' => 429 ) );
			if ( ! ib_lead_bump( 'ib_otp_ip_' . md5( ib_lead_ip() ), 6, HOUR_IN_SECONDS ) ) {
				return $tm;
			}
			if ( ! ib_lead_bump( 'ib_otp_em_' . md5( $email ), 3, HOUR_IN_SECONDS ) ) {
				return $tm;
			}
			$code = (string) wp_rand( 100000, 999999 );
			set_transient( 'ib_otp_' . md5( $email ), array(
				'h'    => hash_hmac( 'sha256', $code, wp_salt( 'auth' ) ),
				'try'  => 0,
				'page' => sanitize_text_field( (string) $r->get_param( 'page' ) ),
				'file' => sanitize_file_name( (string) $r->get_param( 'file' ) ),
			), 15 * MINUTE_IN_SECONDS );
			$subject = 'Your download code: ' . $code;
			$body    = '<div style="font-family:Segoe UI,Arial,sans-serif;font-size:16px;color:#1f2937">'
				. '<p>Hello,</p><p>Your code to unlock downloads on <strong>instrumentationblog.in</strong> is:</p>'
				. '<p style="font-size:30px;font-weight:700;letter-spacing:6px;color:#0b2540">' . $code . '</p>'
				. '<p>The code is valid for 15 minutes. If you did not ask for it, you can ignore this email.</p>'
				. '<p>Instrumentation Blog<br><a href="https://www.instrumentationblog.in/">www.instrumentationblog.in</a></p></div>';
			$headers = array( 'Content-Type: text/html; charset=UTF-8', 'From: Instrumentation Blog <noreply@instrumentationblog.in>' );
			if ( ! wp_mail( $email, $subject, $body, $headers ) ) {
				return new WP_Error( 'mail_failed', 'We could not send the code right now. Please try again later.', array( 'status' => 500 ) );
			}
			return array( 'ok' => true, 'sent' => true );
		},
	) );
	register_rest_route( 'ib/v1', '/lead/verify', array(
		'methods'             => 'POST',
		'permission_callback' => '__return_true',
		'callback'            => function ( WP_REST_Request $r ) {
			$email = strtolower( trim( (string) $r->get_param( 'email' ) ) );
			$code  = preg_replace( '/\D/', '', (string) $r->get_param( 'code' ) );
			$key   = 'ib_otp_' . md5( $email );
			$otp   = get_transient( $key );
			if ( ! is_array( $otp ) ) {
				return new WP_Error( 'expired', 'This code has expired. Please request a new one.', array( 'status' => 400 ) );
			}
			if ( $otp['try'] >= 5 ) {
				delete_transient( $key );
				return new WP_Error( 'expired', 'Too many wrong codes. Please request a new one.', array( 'status' => 400 ) );
			}
			if ( strlen( $code ) !== 6 || ! hash_equals( $otp['h'], hash_hmac( 'sha256', $code, wp_salt( 'auth' ) ) ) ) {
				$otp['try']++;
				set_transient( $key, $otp, 15 * MINUTE_IN_SECONDS );
				return new WP_Error( 'wrong_code', 'That code is not correct. Please check the email and try again.', array( 'status' => 400 ) );
			}
			delete_transient( $key );
			$leads = get_option( 'ib_dl_leads', array() );
			if ( ! is_array( $leads ) ) {
				$leads = array();
			}
			$leads[] = array( 'email' => $email, 'verified' => 1, 'page' => $otp['page'], 'file' => $otp['file'], 'time' => current_time( 'mysql' ) );
			if ( count( $leads ) > 5000 ) {
				$leads = array_slice( $leads, -5000 );
			}
			update_option( 'ib_dl_leads', $leads, false );
			return array( 'ok' => true );
		},
	) );
	// old popup (cached in some browsers for a few hours) called /lead: ask for a refresh
	register_rest_route( 'ib/v1', '/lead', array(
		'methods'             => 'POST',
		'permission_callback' => '__return_true',
		'callback'            => function () {
			return new WP_Error( 'refresh', 'Please refresh the page (Ctrl + F5) and try again.', array( 'status' => 400 ) );
		},
	) );
	register_rest_route( 'ib/v1', '/leads', array(
		'methods'             => 'GET',
		'permission_callback' => function () { return current_user_can( 'manage_options' ); },
		'callback'            => function () { return get_option( 'ib_dl_leads', array() ); },
	) );
} );
