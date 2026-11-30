<?php
// הלוכד – קבלת לידים מהטפסים ושליחה למייל (בלי קישורים בגוף המייל)
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: no-store');
if ($_SERVER['REQUEST_METHOD'] !== 'POST') { http_response_code(405); echo '{"ok":false}'; exit; }
function v($k, $max = 80) { $s = isset($_POST[$k]) ? trim((string)$_POST[$k]) : ''; $s = strip_tags($s); $s = preg_replace('/[\r\n\t]+/u', ' ', $s); $s = preg_replace('~https?://\S+|www\.\S+~iu', '', $s); return mb_substr($s, 0, $max); }
$name = v('n'); $phone = v('p', 30); $city = v('c'); $what = v('s'); $page = v('pg', 120);
$t = (int)(isset($_POST['t']) ? $_POST['t'] : 0);
$digits = preg_replace('/\D/', '', $phone);
// הגנה מרובוטים: חותמת זמן מהדפדפן, שדה מלכודת ריק, מספר טלפון תקין
if (!empty($_POST['w']) || $t <= 0 || (time() * 1000 - $t) < 2500 || strlen($digits) < 9 || strlen($digits) > 13 || $name === '') { http_response_code(400); echo '{"ok":false}'; exit; }
// הגבלה: ליד אחד לכל כתובת IP כל 20 שניות
$ipf = sys_get_temp_dir() . '/mc_lead_' . md5($_SERVER['REMOTE_ADDR'] ?? '');
if (file_exists($ipf) && time() - filemtime($ipf) < 20) { echo '{"ok":true}'; exit; }
@touch($ipf);
$to = 'arielperetz86@gmail.com';
$subject = '=?UTF-8?B?' . base64_encode('ליד חדש מהאתר הלוכד – ' . $name) . '?=';
$lines = ['האתר: הלוכד', 'שם: ' . $name, 'טלפון: ' . $phone];
if ($city !== '') $lines[] = 'עיר: ' . $city;
if ($what !== '') $lines[] = 'מה מצאו: ' . $what;
if ($page !== '') $lines[] = 'העמוד: ' . $page;
date_default_timezone_set('Asia/Jerusalem');
$lines[] = 'זמן: ' . date('d.m.Y H:i');
$body = implode("\n", $lines) . "\n";
$headers = "From: =?UTF-8?B?" . base64_encode('הלוכד') . "?= <office@mousecatcher.co.il>\r\nMIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: 8bit";
$ok = @mail($to, $subject, $body, $headers, '-f office@mousecatcher.co.il');
$df = __DIR__ . '/data'; if (!is_dir($df)) @mkdir($df, 0750, true);
// שליחה לקבוצת הווטסאפ "מיילים הדברה" דרך מערכת העבודות (כמו בשאר האתרים). הכתובת נשמרת בממשק הניהול > הגדרות
$wf = $df . '/weblead.php'; $wa = 0;
if (is_file($wf) && function_exists('curl_init')) {
    $wu = (string) include $wf;
    if (strpos($wu, 'https://') === 0) {
        $wu .= (strpos($wu, '?') !== false ? '&' : '?') . 'site=' . rawurlencode('הלוכד');
        $fl = ['שם' => $name, 'טלפון' => $phone];
        if ($city !== '') $fl['עיר'] = $city;
        if ($what !== '') $fl['מה מצאו'] = $what;
        $wb = ['fields' => array_map(function ($x) { return ['value' => (string) $x]; }, $fl), 'meta' => ['page_url' => ['value' => $page]]];
        $ch = curl_init($wu);
        curl_setopt_array($ch, [CURLOPT_POST => true, CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 6, CURLOPT_HTTPHEADER => ['Content-Type: application/json'], CURLOPT_POSTFIELDS => json_encode($wb, JSON_UNESCAPED_UNICODE)]);
        curl_exec($ch); $code = (int) curl_getinfo($ch, CURLINFO_HTTP_CODE); curl_close($ch);
        $wa = ($code >= 200 && $code < 300) ? 1 : -$code;
        @file_put_contents($df . '/weblead-last.txt', date('d.m.Y H:i') . ' — ' . ($wa === 1 ? 'הצליחה' : 'נכשלה (' . $code . ')'));
    }
}
$cf = $df . '/leads.csv.php'; $new = !is_file($cf);
if ($fh = @fopen($cf, 'a')) { if ($new) fwrite($fh, "<?php exit; ?>\n"); fputcsv($fh, [date('d.m.Y H:i'), $name, $phone, $city, $what, $page, $ok ? '1' : '0']); fclose($fh); }
@file_put_contents(dirname(__DIR__, 2) . '/mc-leads.log', date('c') . "\t" . ($ok ? 'sent' : 'FAIL') . "\t" . str_replace("\n", ' | ', $body), FILE_APPEND | LOCK_EX);
echo json_encode(['ok' => (bool)$ok || $wa === 1]);
