<?php
// הלוכד – המרה חד-פעמית: מוציא את כל העמודים מ-/doc/ לשורש ומעדכן כל קישור באתר.
// שומר את תאריכי השינוי של הקבצים (לא משנה את "עודכן לאחרונה"), ויוצר גיבוי ZIP לפני כל שינוי.
// הרצה בשרת: קובץ טוען קצר שמגדיר MC_ROOT ו-MC_SRC ומריץ את הסקריפט הזה מ-GitHub — ולמחוק אותו מיד אחרי.
// הרצה מקומית: php nodoc-migrate.php <תיקיית-שורש> <תיקיית-עמודים>
$cli = PHP_SAPI === 'cli';
if (defined('MC_ROOT')) { $cli = false; header('Content-Type: text/plain; charset=utf-8'); $ROOT = MC_ROOT; $PAGES = MC_ROOT . '/p'; }
elseif ($cli) { $ROOT = rtrim($argv[1], '/'); $PAGES = rtrim($argv[2], '/'); }
else {
    if (!hash_equals('KEY_PLACEHOLDER', (string) ($_GET['k'] ?? ''))) { http_response_code(404); exit; }
    header('Content-Type: text/plain; charset=utf-8');
    $ROOT = __DIR__; $PAGES = __DIR__ . '/p';
}
$out = function ($s) { echo $s, "\n"; };
$doc = $PAGES . '/doc';
if (!is_dir($doc)) { $out('אין תיקיית doc – ההמרה כבר בוצעה.'); exit; }
$names = array_values(array_filter(scandir($doc), fn($n) => $n[0] !== '.' && is_dir("$doc/$n")));
foreach ($names as $n) if (file_exists("$PAGES/$n")) { $out("עצירה: כבר קיים $PAGES/$n"); exit(1); }

// גיבוי
if (!$cli) {
    @mkdir($ROOT . '/_app/data/backups', 0750, true);
    $zf = $ROOT . '/_app/data/backups/pre-nodoc-' . date('Ymd-His') . '.zip';
    $z = new ZipArchive(); if ($z->open($zf, ZipArchive::CREATE) !== true) { $out('עצירה: הגיבוי נכשל'); exit(1); }
    $it = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($PAGES, FilesystemIterator::SKIP_DOTS));
    foreach ($it as $f) if (preg_match('~\.(html|js|css|xml|json)$~', $f)) $z->addFile($f->getPathname(), 'p' . substr($f->getPathname(), strlen($PAGES)));
    foreach (['sitemap.xml', '404.html', 'common.js', 'index.php'] as $f) if (is_file("$ROOT/$f")) $z->addFile("$ROOT/$f", $f);
    $z->close(); $out('גיבוי: ' . $zf . ' (' . round(filesize($zf) / 1024) . ' KB)');
}

// בשרת: הורדת הקבצים החדשים מ-GitHub בגרסה נעולה, ובדיקה לפני כתיבה
if (!$cli) {
    $src = defined('MC_SRC') ? MC_SRC : 'https://raw.githubusercontent.com/arielperetz86/mousecatcher-site/COMMIT_PLACEHOLDER/';
    $want = ['deploy_tools/index.php' => 'index.php', 'deploy_tools/app/imgmap.php' => '_app/imgmap.php', 'site/style.css' => 'style.css'];
    $got = [];
    foreach ($want as $from => $to) {
        $t = @file_get_contents($src . $from);
        if ($t === false || strlen($t) < 500 || ($to !== 'style.css' && strpos($t, '<?php') !== 0)) { $out("עצירה: הורדה נכשלה $from"); exit(1); }
        $got[$to] = $t;
    }
    foreach ($got as $to => $t) { file_put_contents("$ROOT/$to", $t); $out("עודכן $to (" . strlen($t) . ' bytes)'); }
    if (function_exists('opcache_reset')) opcache_reset();
}

// העברת התיקיות (שומר תאריכים)
foreach ($names as $n) { if (!rename("$doc/$n", "$PAGES/$n")) { $out("עצירה: העברה נכשלה $n"); exit(1); } }
$left = array_diff(scandir($doc), ['.', '..']);
if (!$left) rmdir($doc);
$out('הועברו ' . count($names) . ' עמודים' . ($left ? ' (נשארו בתיקייה: ' . implode(',', $left) . ')' : ''));

// עדכון קישורים בכל הקבצים, בלי לשנות את תאריך השינוי שלהם
$skip = '~/(_app|data|img|fonts|adm-assets|\.git)(/|$)~';
$re = '~/doc/(?=%D7|%d7|[\x{0590}-\x{05FF}])~u';
$files = 0; $hits = 0;
$it = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($ROOT, FilesystemIterator::SKIP_DOTS));
foreach ($it as $f) {
    $p = $f->getPathname();
    if (preg_match($skip, substr($p, strlen($ROOT))) || !preg_match('~\.(html|js|css|xml|json|txt)$~', $p)) continue;
    $s = file_get_contents($p); $s2 = preg_replace($re, '/', $s, -1, $k);
    if ($k) { $mt = filemtime($p); file_put_contents($p, $s2); touch($p, $mt); $files++; $hits += $k; }
}
$out("עודכנו $hits קישורים ב-$files קבצים");
