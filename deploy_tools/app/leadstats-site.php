<?php
/* מדידת לידים – החיבור של הלוכד למודול המשותף (inc/leadstats.php). 19.12.2026
 * מסד הנתונים של המדידה מחוץ לתיקיית האתר (../mcdata). אם אין הרשאה לשם – בתיקייה בשם אקראי בתוך data. */
if (!function_exists('enc')) { http_response_code(404); exit; }
(function () {
    $root = dirname(__DIR__);
    $out = dirname($root) . '/mcdata';
    if (is_dir($out) || @mkdir($out, 0750, true)) { if (is_writable($out)) { define('LS_DB_FILE', $out . '/leadstats.sqlite'); return; } }
    $nf = __DIR__ . '/data' . '/ls-dbname.php';
    $name = is_file($nf) ? trim(preg_replace('~^<\?php[^\n]*\n~', '', (string) file_get_contents($nf))) : '';
    if (!preg_match('/^ls_[a-f0-9]{24}$/', $name)) { $name = 'ls_' . bin2hex(random_bytes(12)); @file_put_contents($nf, "<?php http_response_code(404); exit; ?>\n" . $name); }
    define('LS_DB_FILE', __DIR__ . '/data' . '/' . $name . '/leadstats.sqlite');
})();
define('LS_PDFKIT', __DIR__ . '/pdfkit');
define('LS_ADMIN', '/admin/stats');
require_once __DIR__ . '/leadstats.php';

function ls_site() {
    $r = ['arielperetz86@gmail.com'];
    return ['name' => 'הלוכד', 'domain' => 'mousecatcher.co.il', 'color' => '#14301f', 'from' => 'no-reply@mousecatcher.co.il', 'report_to' => (string) ($r[0] ?? '')];
}
/* הלידים בקובץ leads.csv.php. לידים שהועברו לפח בממשק לא נספרים. */
function ls_site_form_leads($from, $to) {
    $f = __DIR__ . '/data' . '/leads.csv.php';
    $mf = __DIR__ . '/data' . '/leads-meta.json.php';
    $meta = is_file($mf) ? (json_decode(preg_replace('~^<\?php exit; \?>\n~', '', (string) file_get_contents($mf)), true) ?: []) : [];
    $out = [];
    if (!is_file($f) || !($fp = fopen($f, 'r'))) return $out;
    fgets($fp);
    while (($r = fgetcsv($fp)) !== false) {
        if (count($r) < 6) continue;
        $id = substr(sha1(implode("\x1f", $r)), 0, 12);
        if (!empty($meta[$id]['trash'])) continue;
        $d = DateTime::createFromFormat('d.m.Y H:i', (string) ($r[0] ?? ''), ls_tz());
        if (!$d) continue;
        $t = $d->format('Y-m-d H:i:s');
        if ($t < $from || $t >= $to) continue;
        $p = (string) ($r[5] ?? '/');
        $out[] = ['created' => $t, 'name' => (string) ($r[1] ?? ''), 'phone' => (string) ($r[2] ?? ''), 'path' => ($p !== '' && $p[0] === '/') ? $p : '/', 'info' => trim(implode(' · ', array_filter([$r[3] ?? '', $r[4] ?? ''])))];
    }
    fclose($fp);
    usort($out, fn($a, $b) => strcmp($a['created'], $b['created']));
    return $out;
}
function ls_site_admin_page($title, $html) { page($title, $html, true); }
function ls_site_csrf_field() { return '<input type="hidden" name="tk" value="' . tk('stats') . '">'; }
function ls_site_is_admin() { return false; } // עוגיית הניהול נשלחת רק ל-/admin, ולכן לא מגיעה עם הלחיצות
/* סקריפט המעקב נכנס לפני </body> בכל עמוד דרך מאגר הפלט, בלי לגעת בתבנית */
function ls_site_inject() {
    ob_start(function ($h) {
        if (!is_string($h) || stripos($h, '</body>') === false || strpos($h, 'sendBeacon("/_lt"') !== false) return $h;
        $i = strripos($h, '</body>');
        return substr($h, 0, $i) . ls_snippet() . substr($h, $i);
    });
}

