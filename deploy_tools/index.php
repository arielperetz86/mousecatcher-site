<?php
// הלוכד – נתב יחיד: מגיש את העמודים מתוך p/ בכתובות בלי לוכסן בסוף, ומקבל לידים ב-/lead
$uri  = $_SERVER['REQUEST_URI'] ?? '/';
$path = rawurldecode(parse_url($uri, PHP_URL_PATH) ?: '/');
$qs   = parse_url($uri, PHP_URL_QUERY);
$host = strtolower($_SERVER['HTTP_HOST'] ?? '');
function enc($p) { return implode('/', array_map('rawurlencode', explode('/', $p))); }
function go($p, $qs) { header('Location: ' . enc($p) . ($qs ? '?' . $qs : ''), true, 301); exit; }
if ($host === 'mousecatcher.co.il') { header('Location: https://www.mousecatcher.co.il' . $uri, true, 301); exit; }
if ($path === '/lead') { require __DIR__ . '/_app/lead.php'; exit; }
// קישור מקוצר להשארת ביקורת בגוגל (302 כדי שאפשר יהיה לשנות יעד בעתיד)
if ($path === '/review' || $path === '/review/') { header('X-Robots-Tag: noindex'); header('Location: https://search.google.com/local/writereview?placeid=ChIJ5ddUrGyzAhURLERS6UJwDHI', true, 302); exit; }
if ($path === '/admin' || strpos($path, '/admin/') === 0) { require __DIR__ . '/_app/admin.php'; exit; }
// מדידת לידים: לחיצות ווצאפ/חיוג, והדוח החודשי במייל (19.12.2026)
require_once __DIR__ . '/_app/leadstats-site.php';
if ($path === '/_lt') ls_track();
if (($_SERVER['REQUEST_METHOD'] ?? '') === 'GET') { if ($host === 'www.mousecatcher.co.il') ls_monthly_tick(); ls_site_inject(); }
// הפניות 301 מכתובות המערכת הישנה (ArtVision)
$legacy = ['/legal/privacypolicy' => '/מדיניות-פרטיות', '/legal/termsofuse' => '/תנאי-שימוש', '/legal/regulation' => '/תנאי-שימוש', '/לוכד-' => '/', '/default.aspx' => '/', '/home' => '/', '/home/default.aspx' => '/'];
$lp = rtrim($path, '/'); if ($lp === '') $lp = '/';
if (isset($legacy[$lp])) go($legacy[$lp], null);
if (stripos($path, '/home/doc.aspx') === 0 || stripos($path, '/home/') === 0 || preg_match('~\.aspx$~i', $path)) {
    parse_str((string) $qs, $q); $c = $q['mCatID'] ?? ''; $i = $q['icID'] ?? '';
    $map = ['75002' => '/מדיניות-פרטיות', '75001' => '/תנאי-שימוש', '75003' => '/תנאי-שימוש', '80' => '/אזורי-שירות', '81' => '/בלוג', '75' => '/המלצות', '51' => '/צור-קשר'];
    $ic = ['194' => '/הדברת-מכרסמים', '196' => '/הרחקת-מכרסמים', '195' => '/לוכד-חולדות', '197' => '/מחירון', '202' => '/אזורי-שירות', '201' => '/בלוג'];
    go($ic[$i] ?? ($map[$c] ?? '/'), null);
}
// תמונות של האתר הישן (‎/vault, ‎/sysvault, ‎/viewimg) ← התמונה שהחליפה אותן באותו עמוד
if (preg_match('~^/(vault|sysvault|viewimg)/~i', $path)) {
    $im = (array) @include __DIR__ . '/_app/imgmap.php';
    $t = $im[$path] ?? $im[preg_replace('~^/viewimg/[^/]+/~', '', $path)] ?? null;
    if ($t !== null) go($t, null);
}
// כתובת עם /doc/, קו תחתון או רווח ← הכתובת הנקייה (רק מקפים, בלי doc), כמו בשאר האתרים
$clean = str_replace(['_', ' '], '-', preg_replace('~^/doc(?=/|$)~iu', '', rtrim($path, '/')));
if ($clean === '') $clean = '/'; if (rtrim($path, '/') === '') $clean = '';
if ($clean !== rtrim($path, '/') && ($clean === '/' || is_file(__DIR__ . '/p' . $clean . '/index.html'))) go($clean, $qs);
if (strpos($path, '..') !== false || strpos($path, "\0") !== false) { $path = '/__none'; }
if (preg_match('~^(.*)/index\.(html?|php)$~u', $path, $m)) go($m[1] === '' ? '/' : $m[1], $qs);
if ($path !== '/' && substr($path, -1) === '/') go(rtrim($path, '/'), $qs);
$f = __DIR__ . '/p' . ($path === '/' ? '' : $path) . '/index.html';
header('Content-Type: text/html; charset=utf-8');
header('X-Content-Type-Options: nosniff');
if (is_file($f)) {
    header('Cache-Control: public, max-age=600');
    header('Last-Modified: ' . gmdate('D, d M Y H:i:s', filemtime($f)) . ' GMT');
    $h = file_get_contents($f);
    if (strpos($h, '<section class="field"') !== false) { require_once __DIR__ . '/_app/citystats.php'; $h = mc_field_live($h); }
    echo $h;
    if (function_exists('mc_stats_due') && mc_stats_due()) { if (function_exists('fastcgi_finish_request')) fastcgi_finish_request(); mc_stats_refresh(); }
} else {
    http_response_code(404);
    header('Cache-Control: no-store');
    readfile(__DIR__ . '/404.html');
}
