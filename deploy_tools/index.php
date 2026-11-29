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
if (strpos($path, '..') !== false || strpos($path, "\0") !== false) { $path = '/__none'; }
if (preg_match('~^(.*)/index\.(html?|php)$~u', $path, $m)) go($m[1] === '' ? '/' : $m[1], $qs);
if ($path !== '/' && substr($path, -1) === '/') go(rtrim($path, '/'), $qs);
$f = __DIR__ . '/p' . ($path === '/' ? '' : $path) . '/index.html';
header('Content-Type: text/html; charset=utf-8');
header('X-Content-Type-Options: nosniff');
if (is_file($f)) {
    header('Cache-Control: public, max-age=600');
    header('Last-Modified: ' . gmdate('D, d M Y H:i:s', filemtime($f)) . ' GMT');
    readfile($f);
} else {
    http_response_code(404);
    header('Cache-Control: no-store');
    readfile(__DIR__ . '/404.html');
}
