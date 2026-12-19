<?php
// 19.12.2026: מריצים לפני כל העלאה: php deploy_tools/faq-guard-apply.php site write — מוריד סכמת FAQPage מעמודים שהשאלות בהם לא בסוף
require __DIR__ . '/faq-guard.php';
$dry = ($argv[2] ?? '') !== 'write';
$it = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($argv[1], FilesystemIterator::SKIP_DOTS));
foreach ($it as $f) { if (substr($f, -5) !== '.html') continue; $h = file_get_contents($f); if (stripos($h,'FAQPage')===false) continue; $o = faq_guard($h); if ($o !== $h) { echo "שונה: ", substr($f, strlen($argv[1])), "\n"; if (!$dry) file_put_contents($f, $o); } }
