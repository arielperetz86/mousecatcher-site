<?php
// הלוכד – תיקון חד-פעמי: מציג בנייד את החץ שפותח את תפריטי הערים והמדריכים.
// מעדכן את העיצוב שמערכת הניהול כותבת בתפריט, ואת אותו עיצוב בכל העמודים – בלי לשנות את תאריך השינוי שלהם.
// רץ דרך קובץ טוען שמגדיר MC_ROOT, וגם מקומית: php menufix.php <תיקיית-שורש>
if (!defined('MC_ROOT')) define('MC_ROOT', rtrim($argv[1] ?? __DIR__, '/'));
if (PHP_SAPI !== 'cli') header('Content-Type: text/plain; charset=utf-8');
$old = 'nav.menu.open .dd.open:has(li:nth-child(9)) ul{display:grid!important;grid-template-columns:repeat(2,minmax(0,1fr))}}</style>';
$add = 'nav.menu.open .dd:has(li:nth-child(9)){display:flex;flex-wrap:wrap;align-items:center}nav.menu.open .dd:has(li:nth-child(9))>a{flex:1}nav.menu.open .dd:has(li:nth-child(9))>.ddb{display:block;padding:10px 16px!important;font-size:16px!important;transition:transform .2s}nav.menu.open .dd.open:has(li:nth-child(9))>.ddb{transform:rotate(180deg)}nav.menu.open .dd:has(li:nth-child(9))>ul{flex-basis:100%}';
$new = substr($old, 0, -strlen('}</style>')) . $add . '}</style>';
$n = 0; $f = 0;
$files = [MC_ROOT . '/_app/admin.php', MC_ROOT . '/404.html'];
$it = new RecursiveIteratorIterator(new RecursiveDirectoryIterator(MC_ROOT . '/p', FilesystemIterator::SKIP_DOTS));
foreach ($it as $x) if (substr($x->getFilename(), -5) === '.html') $files[] = $x->getPathname();
foreach ($files as $p) {
    if (!is_file($p)) continue;
    $s = file_get_contents($p);
    if (strpos($s, $add) !== false) continue;            // כבר תוקן
    $c = substr_count($s, $old); if (!$c) continue;
    $mt = filemtime($p); file_put_contents($p, str_replace($old, $new, $s)); touch($p, $mt);
    $f++; $n += $c;
}
if (function_exists('opcache_reset')) opcache_reset();
echo "תוקנו $n מקומות ב-$f קבצים\n";
