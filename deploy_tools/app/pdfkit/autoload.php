<?php
/* ספריית mPDF (רישיון GPL) לדוח הלידים החודשי, בלי composer. רק גופן DejaVu Sans (כולל עברית). */
spl_autoload_register( function ( $c ) {
	static $map = null;
	if ( null === $map ) {
		$b = __DIR__;
		$map = array(
			'Mpdf\\PsrLogAwareTrait\\' => $b . '/lib/plat/', 'Mpdf\\PsrHttpMessageShim\\' => $b . '/lib/shim/',
			'Mpdf\\' => $b . '/mpdf/src/', 'setasign\\Fpdi\\' => $b . '/lib/fpdi/', 'DeepCopy\\' => $b . '/lib/DeepCopy/',
			'Psr\\Log\\' => $b . '/lib/Psr/Log/', 'Psr\\Http\\Message\\' => $b . '/lib/http-message/',
		);
	}
	foreach ( $map as $p => $d ) {
		if ( 0 === strpos( $c, $p ) ) { $f = $d . str_replace( '\\', '/', substr( $c, strlen( $p ) ) ) . '.php'; if ( is_file( $f ) ) { require $f; } return; }
	}
} );
require_once __DIR__ . '/lib/DeepCopy/deep_copy.php';
