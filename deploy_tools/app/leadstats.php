<?php
/*
 * מדידת לידים (2.12.2026, לבקשת אריאל) – מודול משותף לאלוף הגז, פינוי צ'יק צ'ק וענק המשלוחים.
 *  - טפסים: הפניות שכבר נשמרות בממשק הניהול של האתר (דרך ls_site_form_leads של האתר).
 *  - ווצאפ וחיוג: כל לחיצה על קישור ווצאפ או טלפון באתר נשלחת ל-/_lt ונשמרת (פעם אחת לאותו גולש בחצי שעה).
 *    לחיצות של מנהל מחובר, ושל רובוטים, לא נספרות.
 *  - שיחות: מספר השיחות שהגיעו לקו של האתר בפייקול, מהמוקד (sgirot.org.il, pub/site-calls) עם מפתח שאריאל מדביק בהגדרות.
 *  - דוח PDF לכל חודש (להורדה מהממשק), ופעם בחודש (ב-1 לחודש מ-08:00) הדוח של החודש הקודם נשלח במייל עם PDF מצורף.
 * הנתונים נשמרים בקובץ SQLite נפרד (LS_DB_FILE), מחוץ לתיקיית האתר. ה-PDF נבנה עם mPDF (LS_PDFKIT).
 *
 * האתר מגדיר לפני הטעינה: LS_DB_FILE, LS_PDFKIT, LS_ADMIN (כתובת העמוד בממשק, למשל /admin/stats)
 * ואת הפונקציות: ls_site() [name, domain, from, color, report_to = כתובת ברירת המחדל לדוח],
 * ls_site_form_leads($from, $to) (זמנים בשעון ישראל), ls_site_admin_page($title, $html), ls_site_csrf_field(), ls_site_is_admin().
 */
if ( ! defined( 'LS_DB_FILE' ) ) { exit; }

function ls_tz() { return new DateTimeZone( 'Asia/Jerusalem' ); }
function ls_dt( $s = 'now' ) { return new DateTimeImmutable( $s, ls_tz() ); }
function ls_now() { return ls_dt()->format( 'Y-m-d H:i:s' ); }
function ls_h( $s ) { return htmlspecialchars( (string) $s, ENT_QUOTES | ENT_SUBSTITUTE, 'UTF-8' ); }

function ls_db() {
	static $db = null;
	if ( null === $db ) {
		if ( ! is_dir( dirname( LS_DB_FILE ) ) ) { @mkdir( dirname( LS_DB_FILE ), 0750, true ); }
		$db = new PDO( 'sqlite:' . LS_DB_FILE );
		$db->setAttribute( PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION );
		$db->setAttribute( PDO::ATTR_DEFAULT_FETCH_MODE, PDO::FETCH_ASSOC );
		$db->exec( 'PRAGMA busy_timeout = 3000' );
		$db->exec( "CREATE TABLE IF NOT EXISTS lead_clicks ( id INTEGER PRIMARY KEY AUTOINCREMENT, created TEXT NOT NULL, kind TEXT NOT NULL, path TEXT NOT NULL DEFAULT '', vk TEXT NOT NULL DEFAULT '' );
			CREATE INDEX IF NOT EXISTS idx_lc_created ON lead_clicks(created);
			CREATE TABLE IF NOT EXISTS ls_kv ( k TEXT PRIMARY KEY, v TEXT NOT NULL DEFAULT '' );" );
	}
	return $db;
}
function ls_q( $sql, $a = array() ) { $s = ls_db()->prepare( $sql ); $s->execute( $a ); return $s; }
function ls_get( $k, $d = '' ) { $r = ls_q( 'SELECT v FROM ls_kv WHERE k = ?', array( $k ) )->fetch(); return $r ? $r['v'] : $d; }
function ls_set( $k, $v ) { ls_q( 'INSERT OR REPLACE INTO ls_kv (k, v) VALUES (?, ?)', array( $k, (string) $v ) ); }
function ls_secret() { $s = ls_get( 'secret' ); if ( '' === $s ) { $s = bin2hex( random_bytes( 16 ) ); ls_set( 'secret', $s ); } return $s; }

/* ---------- סקריפט המעקב (נכנס לפני </body> בכל עמוד) ---------- */
function ls_snippet() {
	return '<script>document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a[href]");if(!a||!navigator.sendBeacon)return;var h=a.getAttribute("href")||"",k=/^tel:/i.test(h)?"tel":(/wa\.me\/|whatsapp\.com|^whatsapp:/i.test(h)?"wa":"");if(!k)return;var f=new FormData();f.append("k",k);f.append("p",location.pathname);navigator.sendBeacon("/_lt",f)},true);</script>';
}

/* ---------- קליטת לחיצה: POST /_lt ---------- */
function ls_track() {
	header( 'Cache-Control: no-store' );
	$kind = (string) ( $_POST['k'] ?? '' );
	$ua   = (string) ( $_SERVER['HTTP_USER_AGENT'] ?? '' );
	if ( 'POST' === ( $_SERVER['REQUEST_METHOD'] ?? '' ) && in_array( $kind, array( 'wa', 'tel' ), true )
		&& ! preg_match( '/bot|crawl|spider|slurp|lighthouse|headless|preview/i', $ua ) && ! ls_site_is_admin() ) {
		$path = rawurldecode( (string) parse_url( (string) ( $_POST['p'] ?? '' ), PHP_URL_PATH ) );
		$path = mb_check_encoding( $path, 'UTF-8' ) ? mb_substr( $path, 0, 200 ) : '/';
		$ip   = (string) ( $_SERVER['HTTP_CF_CONNECTING_IP'] ?? $_SERVER['REMOTE_ADDR'] ?? '' );
		$vk   = substr( hash_hmac( 'sha256', $ip . '|' . $ua, ls_secret() ), 0, 16 );
		$since = ls_dt( '-30 minutes' )->format( 'Y-m-d H:i:s' );
		$dup  = ls_q( 'SELECT 1 FROM lead_clicks WHERE vk = ? AND kind = ? AND created > ? LIMIT 1', array( $vk, $kind, $since ) )->fetch();
		if ( ! $dup ) { ls_q( 'INSERT INTO lead_clicks (created, kind, path, vk) VALUES (?, ?, ?, ?)', array( ls_now(), $kind, $path ?: '/', $vk ) ); }
	}
	http_response_code( 204 );
	exit;
}

/* ---------- שיחות מפייקול (דרך המוקד), פעם בחודש ----------
 * רק חודש שנגמר. נמשך פעם אחת ונשמר; אם המשיכה נכשלה מנסים שוב לכל היותר פעם ב-6 שעות. */
function ls_calls( $month, $force = false ) {
	$key = ls_get( 'crm_key' );
	if ( '' === $key ) { return array( 'ok' => false, 'err' => 'עוד לא הודבק מפתח שיחות מהמוקד (בהגדרות הדוח למטה).' ); }
	if ( ls_dt( $month . '-01' )->modify( '+1 month' ) > ls_dt() ) { return array( 'ok' => false, 'pending' => true, 'err' => 'מספר השיחות מתעדכן פעם בחודש מפייקול, אחרי שהחודש נגמר. השיחות של ' . ls_month_name( $month ) . ' יופיעו ב-1 לחודש הבא.' ); }
	$cache = json_decode( ls_get( 'calls_' . $month ), true );
	if ( ! $force && is_array( $cache ) && isset( $cache['d'] ) ) { return $cache['d'] + array( 'ok' => true ); }
	$tried = ls_get( 'calls_try_' . $month );
	if ( ! $force && $tried && ls_dt( $tried ) > ls_dt( '-6 hours' ) ) { return array( 'ok' => false, 'err' => 'לא הצלחתי למשוך את השיחות מפייקול. אנסה שוב בעוד כמה שעות.' ); }
	ls_set( 'calls_try_' . $month, ls_now() );
	$url = rtrim( ls_get( 'crm_url', 'https://sgirot.org.il' ), '/' ) . '/wp-json/mcrm/v1/pub/site-calls?month=' . $month;
	$ch  = curl_init( $url );
	curl_setopt_array( $ch, array( CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 60, CURLOPT_CONNECTTIMEOUT => 6,
		CURLOPT_HTTPHEADER => array( 'X-Site-Key: ' . $key, 'Accept: application/json' ), CURLOPT_USERAGENT => 'leadstats/1.1' ) );
	$body = curl_exec( $ch );
	$code = (int) curl_getinfo( $ch, CURLINFO_HTTP_CODE );
	curl_close( $ch );
	$d = json_decode( (string) $body, true );
	if ( 200 === $code && is_array( $d ) && isset( $d['total'] ) ) {
		$keep = array( 'total' => (int) $d['total'], 'answered' => (int) $d['answered'], 'missed' => (int) $d['missed'], 'weeks' => (array) ( $d['weeks'] ?? array() ) );
		ls_set( 'calls_' . $month, json_encode( array( 'at' => ls_now(), 'd' => $keep ), JSON_UNESCAPED_UNICODE ) );
		return $keep + array( 'ok' => true );
	}
	return array( 'ok' => false, 'err' => 401 === $code ? 'המוקד לא מכיר את המפתח שהודבק. צריך ליצור מפתח חדש במוקד ולהדביק אותו כאן.' : 'לא הצלחתי למשוך את השיחות מפייקול (קוד ' . $code . '). אנסה שוב בעוד כמה שעות.' );
}

/* ---------- חישוב החודש ---------- */
function ls_months_he() { return array( 1 => 'ינואר', 'פברואר', 'מרץ', 'אפריל', 'מאי', 'יוני', 'יולי', 'אוגוסט', 'ספטמבר', 'אוקטובר', 'נובמבר', 'דצמבר' ); }
function ls_month_name( $m ) { $p = explode( '-', $m ); return ls_months_he()[ (int) $p[1] ] . ' ' . $p[0]; }
function ls_valid_month( $m ) { return is_string( $m ) && preg_match( '/^20\d\d-(0[1-9]|1[0-2])$/', $m ) ? $m : ls_dt()->format( 'Y-m' ); }

function ls_stats( $month, $with_calls = true ) {
	$from = $month . '-01 00:00:00';
	$endD = ls_dt( $month . '-01' )->modify( '+1 month' );
	$to   = $endD->format( 'Y-m-d' ) . ' 00:00:00';
	$n    = (int) ls_dt( $month . '-01' )->format( 't' );
	$days = array();
	for ( $i = 1; $i <= $n; $i++ ) { $days[ $i ] = array( 'f' => 0, 'w' => 0, 'c' => 0, 't' => 0 ); }
	$pages = array();
	$pg = function ( $p ) use ( &$pages ) { $p = $p ?: '/'; if ( ! isset( $pages[ $p ] ) ) { $pages[ $p ] = array( 'f' => 0, 'w' => 0, 't' => 0 ); } return $p; };

	$forms = ls_site_form_leads( $from, $to );
	foreach ( $forms as $l ) { $days[ (int) substr( $l['created'], 8, 2 ) ]['f']++; $pages[ $pg( $l['path'] ?? '/' ) ]['f']++; }
	$wa = 0; $tel = 0;
	foreach ( ls_q( 'SELECT created, kind, path FROM lead_clicks WHERE created >= ? AND created < ?', array( $from, $to ) )->fetchAll() as $c ) {
		$d = (int) substr( $c['created'], 8, 2 );
		if ( 'wa' === $c['kind'] ) { $wa++; $days[ $d ]['w']++; $pages[ $pg( $c['path'] ) ]['w']++; }
		else { $tel++; $days[ $d ]['t']++; $pages[ $pg( $c['path'] ) ]['t']++; }
	}
	$calls = $with_calls ? ls_calls( $month ) : ls_calls_cached( $month );
	uasort( $pages, function ( $a, $b ) { return ( $b['f'] + $b['w'] + $b['t'] ) <=> ( $a['f'] + $a['w'] + $a['t'] ); } );
	$c = ! empty( $calls['ok'] ) ? (int) $calls['total'] : 0;
	return array( 'month' => $month, 'forms' => $forms, 'f' => count( $forms ), 'w' => $wa, 'tel' => $tel, 'c' => $c, 'calls' => $calls,
		'total' => count( $forms ) + $wa + $c, 'days' => $days, 'pages' => $pages, 'partial' => ls_dt() < $endD );
}

/* מה שכבר נשמר, בלי למשוך (להשוואה לחודש הקודם) */
function ls_calls_cached( $month ) { $c = json_decode( ls_get( 'calls_' . $month ), true ); return is_array( $c ) && isset( $c['d'] ) ? $c['d'] + array( 'ok' => true ) : array( 'ok' => false, 'err' => '' ); }
/* שיחות בשבוע שמתחיל ביום $a */
function ls_week_calls( $calls, $a ) { return ! empty( $calls['ok'] ) ? (int) ( $calls['weeks'][ (string) $a ]['total'] ?? 0 ) : 0; }
/* טבלת השבועות: [ימים, טפסים, ווצאפ, שיחות] */
function ls_weeks( $s ) {
	$n = count( $s['days'] ); $out = array();
	for ( $a = 1; $a <= $n; $a += 7 ) {
		$b = min( $n, $a + 6 ); $f = $w = 0;
		for ( $d = $a; $d <= $b; $d++ ) { $f += $s['days'][ $d ]['f']; $w += $s['days'][ $d ]['w']; }
		$out[] = array( $a, $b, $f, $w, ls_week_calls( $s['calls'], $a ) );
	}
	return $out;
}

function ls_page_name( $p ) { return '/' === $p ? 'דף הבית' : trim( str_replace( '-', ' ', $p ), '/' ); }

/* ---------- PDF ---------- */
function ls_pdf( $month, $with_list, $dest = 'D' ) {
	$s    = ls_stats( $month );
	$site = ls_site();
	$col  = $site['color'] ?? '#0f1b2d';
	$c    = $s['calls'];
	$cok  = ! empty( $c['ok'] );
	$th   = 'background:' . $col . ';color:#fff;font-weight:bold;padding:6px 8px;border:1px solid ' . $col . ';text-align:right';
	$td   = 'padding:5px 8px;border:1px solid #b9c4d3;text-align:right';
	$tn   = 'padding:5px 8px;border:1px solid #b9c4d3;text-align:center';
	$h  = '<html dir="rtl"><body style="font-family:dejavusans;color:#0f1b2d;font-size:10.5pt">';
	$h .= '<table width="100%" style="border-bottom:2.5pt solid ' . $col . ';margin-bottom:10pt"><tr><td style="font-size:20pt;font-weight:bold;text-align:right">' . ls_h( $site['name'] ) . '</td>'
		. '<td style="text-align:left;color:#5a6a80;font-size:9pt">דוח לידים חודשי<br>הופק ב-' . ls_dt()->format( 'd/m/Y' ) . '</td></tr></table>';
	$h .= '<h1 style="font-size:17pt;margin:0 0 4pt">סיכום לידים – ' . ls_month_name( $month ) . '</h1>';
	$h .= '<p style="color:#34445a;margin:0 0 10pt">כל הפניות שהגיעו מהאתר ' . ls_h( $site['domain'] ) . ' במהלך החודש: טפסים, הודעות ווצאפ ושיחות טלפון.' . ( $s['partial'] ? ' החודש עוד לא הסתיים, המספרים נכונים להיום.' : '' ) . '</p>';
	$box = function ( $label, $num, $sub, $dark = false ) use ( $col ) {
		return '<td width="25%" style="border:1.5pt solid ' . ( $dark ? $col : '#b9c4d3' ) . ';background:' . ( $dark ? $col : '#ffffff' ) . ';padding:8pt;text-align:right;color:' . ( $dark ? '#ffffff' : '#0f1b2d' ) . '">'
			. '<div style="font-size:9pt">' . $label . '</div><div style="font-size:24pt;font-weight:bold">' . $num . '</div><div style="font-size:8pt">' . $sub . '</div></td>';
	};
	$h .= '<table width="100%" style="border-collapse:separate;border-spacing:5pt 0"><tr>'
		. $box( 'סה"כ לידים', $s['total'], '&nbsp;', true )
		. $box( 'טפסים באתר', $s['f'], 'נשלחו במייל' )
		. $box( 'ווצאפ', $s['w'], 'לחיצות על כפתור הווצאפ' )
		. $box( 'שיחות טלפון', $cok ? $s['c'] : '—', $cok ? 'נענו ' . (int) $c['answered'] . ' · לא נענו ' . (int) $c['missed'] : ( ! empty( $c['pending'] ) ? 'מתעדכן אחרי סוף החודש' : 'אין נתונים מפייקול' ) )
		. '</tr></table>';

	$h .= '<h2 style="font-size:13pt;margin:14pt 0 5pt">פירוט לפי שבוע</h2><table width="100%" style="border-collapse:collapse"><tr><th style="' . $th . '">ימים</th><th style="' . $th . '">טפסים</th><th style="' . $th . '">ווצאפ</th><th style="' . $th . '">שיחות</th><th style="' . $th . '">סה"כ</th></tr>';
	$mn = ls_months_he()[ (int) substr( $month, 5, 2 ) ]; $z = 0;
	foreach ( ls_weeks( $s ) as $wk ) {
		list( $a, $b, $f, $w, $cc ) = $wk;
		$bg = ( $z++ % 2 ) ? 'background:#f1f4f8;' : '';
		$h .= '<tr><td style="' . $bg . $td . '">' . $a . ' עד ' . $b . ' ב' . $mn . '</td><td style="' . $bg . $tn . '">' . $f . '</td><td style="' . $bg . $tn . '">' . $w . '</td><td style="' . $bg . $tn . '">' . ( $cok ? $cc : '—' ) . '</td><td style="' . $bg . $tn . '"><b>' . ( $f + $w + $cc ) . '</b></td></tr>';
	}
	$sum = 'font-weight:bold;background:#e3e9f1;';
	$h .= '<tr><td style="' . $sum . $td . '">סה"כ החודש</td><td style="' . $sum . $tn . '">' . $s['f'] . '</td><td style="' . $sum . $tn . '">' . $s['w'] . '</td><td style="' . $sum . $tn . '">' . ( $cok ? $s['c'] : '—' ) . '</td><td style="' . $sum . $tn . '">' . $s['total'] . '</td></tr></table>';

	$top = array_slice( $s['pages'], 0, 10, true );
	if ( $top ) {
		$h .= '<h2 style="font-size:13pt;margin:14pt 0 5pt">מאילו עמודים באתר פנו</h2><table width="100%" style="border-collapse:collapse"><tr><th style="' . $th . '">עמוד</th><th style="' . $th . '">טפסים</th><th style="' . $th . '">ווצאפ</th><th style="' . $th . '">לחיצות חיוג</th></tr>';
		$z = 0;
		foreach ( $top as $p => $v ) { $bg = ( $z++ % 2 ) ? 'background:#f1f4f8;' : ''; $h .= '<tr><td style="' . $bg . $td . '">' . ls_h( ls_page_name( $p ) ) . '</td><td style="' . $bg . $tn . '">' . $v['f'] . '</td><td style="' . $bg . $tn . '">' . $v['w'] . '</td><td style="' . $bg . $tn . '">' . $v['t'] . '</td></tr>'; }
		$h .= '</table>';
	}
	if ( $with_list && $s['forms'] ) {
		$h .= '<h2 style="font-size:13pt;margin:14pt 0 5pt">הפניות מהטפסים</h2><table width="100%" style="border-collapse:collapse"><tr><th style="' . $th . '">תאריך</th><th style="' . $th . '">שם</th><th style="' . $th . '">טלפון</th><th style="' . $th . '">פרטים</th></tr>';
		$z = 0;
		foreach ( $s['forms'] as $l ) {
			$bg = ( $z++ % 2 ) ? 'background:#f1f4f8;' : '';
			$h .= '<tr><td style="' . $bg . $td . '" dir="ltr">' . ls_h( ls_dt( $l['created'] )->format( 'd/m/Y H:i' ) ) . '</td><td style="' . $bg . $td . '">' . ls_h( $l['name'] ) . '</td><td style="' . $bg . $tn . '" dir="ltr">' . ls_h( $l['phone'] ) . '</td><td style="' . $bg . $td . '">' . ls_h( $l['info'] ?? '' ) . '</td></tr>';
		}
		$h .= '</table>';
	}
	$h .= '</body></html>';

	require_once LS_PDFKIT . '/autoload.php';
	$tmp = sys_get_temp_dir() . '/ls-mpdf-' . substr( md5( LS_DB_FILE ), 0, 8 );
	if ( ! is_dir( $tmp ) ) { @mkdir( $tmp, 0700, true ); }
	$m = new \Mpdf\Mpdf( array( 'mode' => 'utf-8', 'format' => 'A4', 'margin_left' => 14, 'margin_right' => 14, 'margin_top' => 14, 'margin_bottom' => 16, 'tempDir' => $tmp,
		'fontDir' => array( LS_PDFKIT . '/ttfonts' ), 'fontdata' => array( 'dejavusans' => array( 'R' => 'DejaVuSans.ttf', 'B' => 'DejaVuSans-Bold.ttf', 'useOTL' => 0xFF ) ), 'default_font' => 'dejavusans' ) );
	$m->SetDirectionality( 'rtl' );
	$m->SetTitle( 'דוח לידים – ' . $site['name'] . ' – ' . ls_month_name( $month ) );
	$m->SetHTMLFooter( '<table width="100%" style="font-size:8pt;color:#5a6a80;border-top:0.5pt solid #b9c4d3"><tr><td style="text-align:right">' . ls_h( $site['domain'] ) . '</td><td style="text-align:left">עמוד {PAGENO} מתוך {nbpg}</td></tr></table>' );
	$m->WriteHTML( $h );
	$file = 'leads-' . preg_replace( '/[^a-z0-9]+/i', '-', $site['domain'] ) . '-' . $month . '.pdf';
	if ( 'S' === $dest ) { return array( $file, $m->Output( '', 'S' ) ); }
	$m->Output( $file, 'D' );
	exit;
}

/* ---------- מייל עם PDF מצורף ---------- */
function ls_mail_pdf( $to, $subject, $text, $fname, $pdf ) {
	$site = ls_site();
	$b    = 'ls' . bin2hex( random_bytes( 8 ) );
	$h    = 'From: =?UTF-8?B?' . base64_encode( $site['name'] ) . '?= <' . $site['from'] . ">\r\nMIME-Version: 1.0\r\nContent-Type: multipart/mixed; boundary=\"$b\"\r\n";
	$m    = "--$b\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n" . chunk_split( base64_encode( $text ) )
		. "--$b\r\nContent-Type: application/pdf; name=\"$fname\"\r\nContent-Transfer-Encoding: base64\r\nContent-Disposition: attachment; filename=\"$fname\"\r\n\r\n" . chunk_split( base64_encode( $pdf ) ) . "--$b--";
	return @mail( implode( ', ', (array) $to ), '=?UTF-8?B?' . base64_encode( $subject ) . '?=', $m, $h, '-f' . $site['from'] );
}
function ls_report_to_raw() { $s = ls_site(); return ls_get( 'report_to', (string) ( $s['report_to'] ?? '' ) ); }
function ls_report_to() {
	$l = preg_split( '/[\s,;]+/', ls_report_to_raw(), -1, PREG_SPLIT_NO_EMPTY );
	return array_values( array_filter( $l, function ( $e ) { return filter_var( $e, FILTER_VALIDATE_EMAIL ); } ) );
}
function ls_send_report( $month ) {
	$to = ls_report_to();
	if ( ! $to ) { return false; }
	$s = ls_stats( $month, true );
	list( $fname, $pdf ) = ls_pdf( $month, true, 'S' );
	$site = ls_site();
	$c = $s['calls'];
	$text = "דוח הלידים של {$site['name']} לחודש " . ls_month_name( $month ) . ":\n\n"
		. "סה\"כ לידים: {$s['total']}\nטפסים באתר: {$s['f']}\nווצאפ: {$s['w']}\n"
		. 'שיחות טלפון: ' . ( ! empty( $c['ok'] ) ? $s['c'] . ' (נענו ' . (int) $c['answered'] . ', לא נענו ' . (int) $c['missed'] . ')' : 'אין נתונים מפייקול' ) . "\n\nהדוח המלא מצורף כקובץ PDF.";
	return ls_mail_pdf( $to, 'דוח לידים חודשי – ' . $site['name'] . ' – ' . ls_month_name( $month ), $text, $fname, $pdf );
}

/* ב-1 לחודש מ-08:00 (ואם אין כניסות, בכניסה הראשונה אחר כך): הדוח של החודש הקודם, פעם אחת. רץ אחרי שהגולש קיבל את העמוד. */
function ls_monthly_tick() {
	try {
		$prev = ls_dt( 'first day of last month' )->format( 'Y-m' );
		if ( ls_get( 'sent_month' ) === $prev ) { return; }
		if ( '' === ls_get( 'sent_month' ) ) { ls_set( 'sent_month', $prev ); return; } // התקנה ראשונה: מתחילים מהחודש הבא
		if ( '01' === ls_dt()->format( 'd' ) && (int) ls_dt()->format( 'G' ) < 8 ) { return; }
		$lock = ls_get( 'sending' );
		if ( $lock && ls_dt( $lock ) > ls_dt( '-15 minutes' ) ) { return; }
		ls_set( 'sending', ls_now() );
		register_shutdown_function( function () use ( $prev ) {
			if ( function_exists( 'fastcgi_finish_request' ) ) { fastcgi_finish_request(); }
			try { $ok = ls_send_report( $prev ); ls_set( 'sent_month', $prev ); ls_set( 'sent_log', 'הדוח האוטומטי האחרון: ' . ls_month_name( $prev ) . ', ' . ( $ok ? 'נשלח' : 'השליחה נכשלה' ) . ' ב-' . ls_dt()->format( 'd/m/Y H:i' ) ); }
			catch ( Throwable $e ) { ls_set( 'sent_log', 'שגיאה בדוח האוטומטי: ' . mb_substr( $e->getMessage(), 0, 200 ) ); }
			ls_set( 'sending', '' );
		} );
	} catch ( Throwable $e ) { /* שום תקלה כאן לא פוגעת בעמוד */ }
}

/* ---------- העמוד בממשק הניהול ---------- */
function ls_admin() {
	$msg = '';
	if ( 'POST' === ( $_SERVER['REQUEST_METHOD'] ?? '' ) ) {
		$a = (string) ( $_POST['ls_act'] ?? '' );
		if ( 'settings' === $a ) {
			$k = trim( (string) ( $_POST['crm_key'] ?? '' ) );
			if ( '' !== $k ) { ls_set( 'crm_key', $k ); ls_q( "DELETE FROM ls_kv WHERE k LIKE 'calls_%'" ); }
			ls_set( 'report_to', trim( (string) ( $_POST['report_to'] ?? '' ) ) );
			$msg = '<div class="ls-note ok">✅ ההגדרות נשמרו.</div>';
		} elseif ( 'send' === $a ) {
			$pm  = ls_valid_month( (string) ( $_POST['m'] ?? '' ) );
			$ok  = ls_send_report( $pm );
			$msg = '<div class="ls-note ' . ( $ok ? 'ok' : 'err' ) . '">' . ( $ok ? '✅ הדוח של ' . ls_month_name( $pm ) . ' נשלח אל ' . ls_h( implode( ', ', ls_report_to() ) ) . '.' : 'השליחה נכשלה. צריך לבדוק שיש כתובת מייל בהגדרות הדוח.' ) . '</div>';
		}
	}
	$m = ls_valid_month( (string) ( $_GET['m'] ?? '' ) );
	if ( isset( $_GET['pdf'] ) ) { ls_pdf( $m, ! empty( $_GET['list'] ) ); }
	$s = ls_stats( $m );
	$c = $s['calls'];

	$opts = '';
	for ( $i = 0; $i < 12; $i++ ) { $v = ls_dt( 'first day of this month' )->modify( "-$i month" )->format( 'Y-m' ); $opts .= '<option value="' . $v . '"' . ( $v === $m ? ' selected' : '' ) . '>' . ls_month_name( $v ) . '</option>'; }
	$prevM = ls_dt( $m . '-01' )->modify( '-1 month' )->format( 'Y-m' );
	$ps = ls_stats( $prevM, false );
	$prevTotal = $ps['total'];
	$cmp = $prevTotal > 0 ? ( $s['total'] >= $prevTotal ? 'עלייה של ' : 'ירידה של ' ) . abs( round( ( $s['total'] - $prevTotal ) / $prevTotal * 100 ) ) . '% מ' . ls_months_he()[ (int) substr( $prevM, 5, 2 ) ] : '&nbsp;';

	$b  = '<style>.ls-k{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin:14px 0}.ls-k>div{border:2px solid #c9d3e0;border-radius:12px;padding:12px 14px;background:#fff;color:#0f1b2d}.ls-k b{display:block;font-size:38px;line-height:1.05;font-weight:800}.ls-k span{color:#5a6a80;font-size:14px}.ls-k small{display:block;color:#5a6a80;font-size:13px}.ls-k .t{background:#0f1b2d;border-color:#0f1b2d;color:#fff}.ls-k .t span,.ls-k .t small{color:#c6d3e6}.ls-k .f b{color:#2563eb}.ls-k .w b{color:#1a9a4c}.ls-k .c b{color:#d9650a}'
		. '.ls-bar{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:8px 0 4px;padding:12px;border:2px solid #c9d3e0;border-radius:12px;background:#fff}.ls-bar select,.ls-bar input[type=text]{min-height:42px;font:inherit;font-size:16px;border:2px solid #0f1b2d;border-radius:9px;padding:4px 10px;background:#fff}.ls-bar label{display:flex;gap:6px;align-items:center}.ls-bar input[type=checkbox]{width:20px;height:20px}'
		. '.ls-btn{display:inline-flex;align-items:center;min-height:42px;font:inherit;font-weight:700;border:2px solid #0f1b2d;border-radius:9px;background:#0f1b2d;color:#fff;padding:4px 16px;cursor:pointer;text-decoration:none}.ls-btn.l{background:#fff;color:#0f1b2d}'
		. '.ls-days{display:flex;align-items:flex-end;gap:3px;height:150px;border-bottom:2px solid #c9d3e0;margin-top:8px}.ls-days>div{flex:1;display:flex;flex-direction:column-reverse;height:100%}.ls-days i{display:block}.ls-dl{display:flex;gap:3px;font-size:11px;color:#5a6a80}.ls-dl span{flex:1;text-align:center}'
		. '.ls-leg{display:flex;gap:16px;flex-wrap:wrap;font-size:14px;margin:6px 0 0}.ls-leg i{display:inline-block;width:12px;height:12px;border-radius:3px;margin-inline-end:6px}'
		. '.ls-t{width:100%;border-collapse:collapse;border:2px solid #0f1b2d;background:#fff;margin:6px 0}.ls-t th{background:#0f1b2d;color:#fff;padding:8px;text-align:start;border:1px solid #31445f}.ls-t td{padding:7px 8px;border:1px solid #c9d3e0}.ls-t tr:nth-child(even) td{background:#f1f4f8}.ls-t td.n{text-align:center;white-space:nowrap}'
		. '.ls-note{padding:10px 14px;border-radius:10px;margin:8px 0;border:2px solid}.ls-note.ok{background:#e9f8ef;border-color:#1a9a4c}.ls-note.err{background:#fff4e5;border-color:#d9650a}.ls-note.info{background:#eef3fb;border-color:#9fb3d1}.ls-sc{overflow-x:auto}.ls-help{color:#5a6a80;font-size:14px}'
		. '@media(max-width:700px){.ls-k{grid-template-columns:repeat(2,minmax(0,1fr))}.ls-k b{font-size:30px}.ls-dl span:nth-child(even){visibility:hidden}.ls-t{font-size:13px}}</style>';
	$b .= $msg;
	$b .= '<form class="ls-bar" method="get" action="' . LS_ADMIN . '"><label>חודש <select name="m" onchange="this.form.submit()">' . $opts . '</select></label>'
		. '<label><input type="checkbox" id="ls-list" checked> לכלול בדוח את רשימת הפניות מהטפסים</label>'
		. '<a class="ls-btn" id="ls-pdf" href="' . LS_ADMIN . '?m=' . $m . '&amp;pdf=1&amp;list=1">הורדת דוח PDF לבעל המקצוע</a></form>'
		. '<script>document.getElementById("ls-list").addEventListener("change",function(){var a=document.getElementById("ls-pdf");a.href=a.href.replace(/list=\d/,"list="+(this.checked?1:0))});</script>';
	if ( $s['partial'] ) { $b .= '<p class="ls-help">החודש עוד לא הסתיים, המספרים נכונים להיום.</p>'; }
	$b .= '<div class="ls-k"><div class="t"><span>סה"כ לידים</span><b>' . $s['total'] . '</b><small>' . $cmp . '</small></div>'
		. '<div class="f"><span>טפסים באתר (מייל)</span><b>' . $s['f'] . '</b></div>'
		. '<div class="w"><span>ווצאפ</span><b>' . $s['w'] . '</b><small>לחיצות על כפתור הווצאפ</small></div>'
		. '<div class="c"><span>שיחות טלפון (פייקול)</span><b>' . ( ! empty( $c['ok'] ) ? $s['c'] : '—' ) . '</b><small>' . ( ! empty( $c['ok'] ) ? 'נענו ' . (int) $c['answered'] . ' · לא נענו ' . (int) $c['missed'] : ( ! empty( $c['pending'] ) ? 'מתעדכן פעם בחודש' : 'אין נתונים' ) ) . '</small></div></div>';
	if ( empty( $c['ok'] ) ) { $b .= '<div class="ls-note ' . ( ! empty( $c['pending'] ) ? 'info' : 'err' ) . '">' . ls_h( $c['err'] ?? '' ) . '</div>'; }

	$mx = 1;
	foreach ( $s['days'] as $d ) { $mx = max( $mx, $d['f'] + $d['w'] ); }
	$b .= '<h2>לפי ימים</h2><div class="ls-days">';
	foreach ( $s['days'] as $i => $d ) {
		$b .= '<div title="' . $i . ' בחודש: ' . $d['f'] . ' טפסים, ' . $d['w'] . ' ווצאפ"><i style="height:' . round( $d['f'] / $mx * 100, 1 ) . '%;background:#2563eb"></i><i style="height:' . round( $d['w'] / $mx * 100, 1 ) . '%;background:#1a9a4c"></i></div>';
	}
	$b .= '</div><div class="ls-dl">' . implode( '', array_map( function ( $i ) { return '<span>' . $i . '</span>'; }, array_keys( $s['days'] ) ) ) . '</div>'
		. '<div class="ls-leg"><span><i style="background:#2563eb"></i>טפסים</span><span><i style="background:#1a9a4c"></i>ווצאפ</span></div>';
	$b .= '<h2>לפי שבוע</h2><div class="ls-sc"><table class="ls-t"><thead><tr><th>ימים</th><th>טפסים</th><th>ווצאפ</th><th>שיחות</th><th>סה"כ</th></tr></thead><tbody>';
	$mn = ls_months_he()[ (int) substr( $m, 5, 2 ) ];
	foreach ( ls_weeks( $s ) as $wk ) { $b .= '<tr><td>' . $wk[0] . ' עד ' . $wk[1] . ' ב' . $mn . '</td><td class="n">' . $wk[2] . '</td><td class="n">' . $wk[3] . '</td><td class="n">' . ( ! empty( $c['ok'] ) ? $wk[4] : '—' ) . '</td><td class="n"><b>' . ( $wk[2] + $wk[3] + $wk[4] ) . '</b></td></tr>'; }
	$b .= '</tbody></table></div><p class="ls-help">השיחות נספרות מפייקול פעם בחודש, לפי שבוע. כל השיחות שהגיעו למספר של האתר, נענו ולא נענו.</p>';

	$b .= '<h2>מאילו עמודים פנו</h2>';
	if ( $s['pages'] ) {
		$b .= '<div class="ls-sc"><table class="ls-t"><thead><tr><th>עמוד</th><th>טפסים</th><th>ווצאפ</th><th>לחיצות חיוג</th><th>סה"כ</th></tr></thead><tbody>';
		foreach ( array_slice( $s['pages'], 0, 30, true ) as $p => $v ) { $b .= '<tr><td><a href="' . ls_h( $p ) . '" target="_blank">' . ls_h( ls_page_name( $p ) ) . '</a></td><td class="n">' . $v['f'] . '</td><td class="n">' . $v['w'] . '</td><td class="n">' . $v['t'] . '</td><td class="n"><b>' . ( $v['f'] + $v['w'] + $v['t'] ) . '</b></td></tr>'; }
		$b .= '</tbody></table></div><p class="ls-help">לחיצות חיוג מראות מאיזה עמוד התקשרו. מספר השיחות עצמו מגיע מפייקול.</p>';
	} else { $b .= '<p class="ls-help">עוד אין פניות בחודש הזה.</p>'; }

	$b .= '<h2>הגדרות הדוח</h2><form method="post" class="ls-bar" style="display:grid;gap:10px">' . ls_site_csrf_field() . '<input type="hidden" name="ls_act" value="settings">'
		. '<label style="display:grid;gap:4px">מפתח שיחות מהמוקד ' . ( ls_get( 'crm_key' ) ? '(מוגדר ✓ – מדביקים רק כדי להחליף)' : '(עוד לא הודבק)' ) . '<input type="text" name="crm_key" autocomplete="off" dir="ltr" placeholder="מדביקים כאן את המפתח מעמוד המפתחות במוקד"></label>'
		. '<label style="display:grid;gap:4px">הדוח החודשי נשלח ב-1 לחודש אל (כמה כתובות מופרדות בפסיק)<input type="text" name="report_to" dir="ltr" value="' . ls_h( ls_report_to_raw() ) . '"></label>'
		. '<div><button class="ls-btn">שמירה</button></div></form>';
	$b .= '<form method="post" class="ls-bar">' . ls_site_csrf_field() . '<input type="hidden" name="ls_act" value="send"><input type="hidden" name="m" value="' . $m . '">'
		. '<button class="ls-btn l">שליחת הדוח של ' . ls_month_name( $m ) . ' למייל עכשיו</button><span class="ls-help">' . ls_h( ls_get( 'sent_log', 'הדוח האוטומטי הראשון יישלח ב-1 לחודש הבא.' ) ) . '</span></form>';
	ls_site_admin_page( 'מדידת לידים', $b );
}
