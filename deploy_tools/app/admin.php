<?php
// הלוכד – ממשק ניהול: כניסה בעוגייה חתומה לשבועיים (בלי סשן בשרת), עריכת עמודים, לידים
header('Cache-Control: no-store, private');
header('X-Robots-Tag: noindex, nofollow');
header('Content-Type: text/html; charset=utf-8');
const ROOT = __DIR__ . '/..';
const DATA = __DIR__ . '/data';
if (!is_dir(DATA)) @mkdir(DATA, 0750, true);
function h($s) { return htmlspecialchars((string) $s, ENT_QUOTES, 'UTF-8'); }
function secret() { $f = DATA . '/secret.php'; if (!is_file($f)) file_put_contents($f, "<?php return '" . bin2hex(random_bytes(32)) . "';\n"); return (string) include $f; }
function sign($v) { return hash_hmac('sha256', $v, secret()); }
const CK = 'mc_adm';
function ok() { $p = explode('.', (string) ($_COOKIE[CK] ?? '')); return count($p) === 2 && (int) $p[0] > time() && hash_equals(sign('adm|' . $p[0]), $p[1]); }
function tk($a) { return sign('csrf|' . $a . '|' . ($_COOKIE[CK] ?? '')); }
function chk($a) { if (!hash_equals(tk($a), (string) ($_POST['tk'] ?? ''))) { http_response_code(403); exit('הטופס פג תוקף. רעננו את העמוד ונסו שוב.'); } }
function page($title, $html, $wide = false) {
    echo '<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>' . h($title) . ' | ניהול הלוכד</title>'
       . '<link rel="stylesheet" href="/adm-assets/admin.css?v=' . @filemtime(ROOT . '/adm-assets/admin.css') . '"></head><body>';
    if (ok()) {
        global $sub; $cur = explode('/', (string) $sub)[0];
        $nav = ['' => ['עמודים', '📄'], 'menu' => ['תפריט', '☰'], 'leads' => ['לידים', '📥'], 'settings' => ['הגדרות', '⚙️']];
        echo '<header class="ah"><a class="ah-logo" href="/admin">ניהול <b>הלוכד</b></a><nav>';
        foreach ($nav as $k => $v) echo '<a href="/admin' . ($k ? '/' . $k : '') . '"' . (($cur === $k || ($k === '' && $cur === 'edit')) ? ' class="on"' : '') . '><span aria-hidden="true">' . $v[1] . '</span>' . $v[0] . '</a>';
        echo '</nav><div class="ah-end"><a href="/" target="_blank">לאתר ↗</a><a href="/admin/logout">יציאה</a></div></header>';
    }
    echo '<main class="am' . ($wide ? ' wide' : '') . '"><h1>' . h($title) . '</h1>' . $html . '</main><script src="/adm-assets/admin.js?v=' . @filemtime(ROOT . '/adm-assets/admin.js') . '"></script></body></html>'; exit;
}
$path = rawurldecode(parse_url($_SERVER['REQUEST_URI'] ?? '/', PHP_URL_PATH) ?: '/');
$sub = trim(substr($path, 6), '/');
$auth = DATA . '/admin-pass.php';

if (!is_file($auth)) {
    $tf = __DIR__ . '/setup-token.php';
    $tok = is_file($tf) ? (string) include $tf : '';
    if ($tok === '' || $sub !== 'setup' || !hash_equals($tok, (string) ($_GET['k'] ?? ''))) page('הממשק עוד לא הוגדר', '<p>פתחו את קישור ההגדרה החד-פעמי שקיבלתם.</p>');
    if ($_SERVER['REQUEST_METHOD'] === 'POST') {
        $pw = (string) ($_POST['pw'] ?? '');
        if (mb_strlen($pw) < 10 || $pw !== (string) ($_POST['pw2'] ?? '')) page('הגדרת סיסמה', '<p class="note ok">הסיסמה צריכה להיות לפחות 10 תווים ולהתאים בשתי השורות.</p>');
        file_put_contents($auth, "<?php return " . var_export(password_hash($pw, PASSWORD_DEFAULT), true) . ";\n");
        @unlink($tf);
        header('Location: /admin', true, 303); exit;
    }
    page('הגדרת סיסמה לממשק הניהול', '<form method="post" class="card"><input type="password" name="pw" placeholder="סיסמה חדשה (לפחות 10 תווים)" required minlength="10" autocomplete="new-password"><input type="password" name="pw2" placeholder="שוב את הסיסמה" required autocomplete="new-password"><button>שמירה</button></form>');
}
if ($sub === 'logout') { setcookie(CK, '', ['expires' => 1, 'path' => '/', 'secure' => true, 'httponly' => true, 'samesite' => 'Lax']); header('Location: /admin', true, 303); exit; }
if (!ok()) {
    $form = '<form method="post" class="card"><input type="password" name="pw" placeholder="סיסמה" required autofocus autocomplete="current-password"><button>כניסה</button></form>';
    if ($_SERVER['REQUEST_METHOD'] === 'POST') {
        usleep(500000);
        if (password_verify((string) ($_POST['pw'] ?? ''), (string) include $auth)) {
            $exp = time() + 14 * 86400;
            setcookie(CK, $exp . '.' . sign('adm|' . $exp), ['expires' => $exp, 'path' => '/', 'secure' => true, 'httponly' => true, 'samesite' => 'Lax']);
            header('Location: /admin', true, 303); exit;
        }
        page('כניסה', '<p class="note ok">הסיסמה שגויה.</p>' . $form);
    }
    page('כניסה', $form);
}

if ($sub === 'settings') {
    $wf = DATA . '/weblead.php'; $msg = '';
    if ($_SERVER['REQUEST_METHOD'] === 'POST') {
        chk('settings');
        $u = trim((string) ($_POST['wu'] ?? ''));
        if ($u === '') { $msg = '<p class="note ok">לא שונה דבר.</p>'; }
        elseif (strpos($u, 'https://') !== 0 || strlen($u) > 500) { $msg = '<p class="note ok">הכתובת צריכה להתחיל ב-https://</p>'; }
        else { file_put_contents($wf, "<?php return " . var_export($u, true) . ";\n"); $msg = '<p class="note ok">נשמר. מעכשיו כל ליד נשלח גם לקבוצת הווטסאפ.</p>'; }
    }
    $last = is_file(DATA . '/weblead-last.txt') ? h(file_get_contents(DATA . '/weblead-last.txt')) : 'עוד לא נשלח ליד';
    page('הגדרות', $msg . '<form method="post" class="card"><input type="hidden" name="tk" value="' . tk('settings') . '"><label>שליחת לידים לקבוצת הווטסאפ "מיילים הדברה"</label>'
        . '<input type="password" name="wu" value="" autocomplete="off" placeholder="' . (is_file($wf) ? 'מחובר ✅ – להחלפה הדביקו כתובת חדשה' : 'הדביקו כאן את כתובת קבלת הלידים ממערכת העבודות') . '">'
        . '<p style="margin:0 0 12px;font-size:.9rem">שליחה אחרונה: ' . $last . '</p><button>שמירה</button></form>');
}
if ($sub === 'leads') {
    $rows = [];
    $f = DATA . '/leads.csv.php';
    if (is_file($f)) { $fp = fopen($f, 'r'); fgets($fp); while (($r = fgetcsv($fp)) !== false) $rows[] = $r; fclose($fp); }
    $rows = array_reverse($rows);
    if (($_GET['x'] ?? '') === 'csv') {
        header('Content-Type: text/csv; charset=utf-8'); header('Content-Disposition: attachment; filename="mousecatcher-leads.csv"');
        echo "\xEF\xBB\xBF"; $o = fopen('php://output', 'w'); fputcsv($o, ['זמן', 'שם', 'טלפון', 'עיר', 'מה מצאו', 'עמוד', 'מייל נשלח']); foreach ($rows as $r) fputcsv($o, $r); exit;
    }
    $t = '<p><a href="/admin/leads?x=csv">ייצוא לאקסל</a></p><div class="wrap"><table><tr><th>זמן</th><th>שם</th><th>טלפון</th><th>עיר</th><th>מה מצאו</th><th>עמוד</th><th>מייל</th></tr>';
    foreach ($rows as $r) $t .= '<tr><td>' . h($r[0] ?? '') . '</td><td>' . h($r[1] ?? '') . '</td><td><a href="tel:' . h(preg_replace('/\D/', '', $r[2] ?? '')) . '">' . h($r[2] ?? '') . '</a></td><td>' . h($r[3] ?? '') . '</td><td>' . h($r[4] ?? '') . '</td><td>' . h($r[5] ?? '') . '</td><td>' . (($r[6] ?? '') === '1' ? 'נשלח' : 'לא נשלח') . '</td></tr>';
    page('לידים מהטפסים (' . count($rows) . ')', $rows ? $t . '</table></div>' : '<p>עדיין אין לידים.</p>');
}

function pages() {
    $out = [];
    $it = new RecursiveIteratorIterator(new RecursiveDirectoryIterator(ROOT . '/p', FilesystemIterator::SKIP_DOTS));
    foreach ($it as $f) {
        if ($f->getFilename() !== 'index.html') continue;
        $rel = substr(dirname($f->getPathname()), strlen(ROOT . '/p')); if ($rel === '') $rel = '/';
        $s = file_get_contents($f->getPathname(), false, null, 0, 9000);
        preg_match('~<title>(.*?)</title>~s', $s, $m); preg_match('~<h1[^>]*>(.*?)</h1>~s', file_get_contents($f->getPathname()), $hh);
        $out[$rel] = ['path' => $rel, 'title' => html_entity_decode($m[1] ?? $rel, ENT_QUOTES, 'UTF-8'), 'h1' => trim(html_entity_decode(strip_tags($hh[1] ?? ''), ENT_QUOTES, 'UTF-8')), 'mtime' => $f->getMTime(), 'noindex' => strpos($s, '<meta name="robots" content="noindex') !== false];
    }
    ksort($out); return $out;
}
function pfile($p) { if (strpos($p, '..') !== false) return null; $f = ROOT . '/p' . ($p === '/' ? '' : $p) . '/index.html'; return is_file($f) ? $f : null; }
function purl($p) { return $p === '/' ? '/' : implode('/', array_map('rawurlencode', explode('/', $p))); }
function jflag() { return JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_HEX_TAG | JSON_HEX_AMP; }

// העלאת תמונה מתוך העורך
if ($sub === 'upload') {
    header('Content-Type: application/json; charset=utf-8');
    if (!hash_equals(tk('upload'), (string) ($_SERVER['HTTP_X_TK'] ?? ''))) { http_response_code(403); exit('{"error":"פג תוקף"}'); }
    $u = $_FILES['file'] ?? null;
    if (!$u || $u['error'] !== UPLOAD_ERR_OK || $u['size'] > 8 * 1024 * 1024) { http_response_code(400); exit('{"error":"הקובץ גדול מדי או לא הועלה"}'); }
    $info = @getimagesize($u['tmp_name']); $ext = ['image/jpeg' => 'jpg', 'image/png' => 'png', 'image/webp' => 'webp', 'image/gif' => 'gif'][$info['mime'] ?? ''] ?? '';
    if ($ext === '') { http_response_code(400); exit('{"error":"אפשר להעלות רק תמונות"}'); }
    $base = preg_replace('~[^\p{L}\p{N}]+~u', '-', pathinfo($u['name'], PATHINFO_FILENAME)); $base = trim(mb_substr($base, 0, 60), '-') ?: 'img';
    $dir = '/img/up/' . date('Y-m'); @mkdir(ROOT . $dir, 0755, true);
    $name = $base . '.' . $ext; $i = 1; while (is_file(ROOT . $dir . '/' . $name)) $name = $base . '-' . (++$i) . '.' . $ext;
    if (!move_uploaded_file($u['tmp_name'], ROOT . $dir . '/' . $name)) { http_response_code(500); exit('{"error":"השמירה נכשלה"}'); }
    echo json_encode(['location' => $dir . '/' . rawurlencode($name)]); exit;
}

if ($sub === 'edit') {
    $p = (string) ($_GET['p'] ?? ''); $f = pfile($p);
    if (!$f) page('לא נמצא', '<p>העמוד לא נמצא.</p>');
    $s = file_get_contents($f); $msg = '';
    if ($_SERVER['REQUEST_METHOD'] === 'POST') {
        chk('edit|' . $p);
        @mkdir(DATA . '/history', 0750, true);
        copy($f, DATA . '/history/' . date('Ymd-His') . '-' . substr(md5($p), 0, 8) . '.html.php');
        $title = trim((string) $_POST['title']); $desc = trim(preg_replace('~\s+~u', ' ', (string) $_POST['desc'])); $h1 = trim((string) $_POST['h1']); $main = str_replace("\r\n", "\n", (string) $_POST['main']);
        $s = preg_replace('~<title>.*?</title>~s', '<title>' . h($title) . '</title>', $s, 1);
        $s = preg_replace('~(<meta name="description" content=")[^"]*(")~', '${1}' . h($desc) . '$2', $s, 1);
        $s = preg_replace('~(<meta property="og:title" content=")[^"]*(")~', '${1}' . h($title) . '$2', $s, 1);
        $s = preg_replace('~(<meta property="og:description" content=")[^"]*(")~', '${1}' . h($desc) . '$2', $s, 1);
        $s = preg_replace('~(<meta name="twitter:title" content=")[^"]*(")~', '${1}' . h($title) . '$2', $s, 1);
        $s = preg_replace('~(<meta name="twitter:description" content=")[^"]*(")~', '${1}' . h($desc) . '$2', $s, 1);
        $s = preg_replace_callback('~<main([^>]*)>.*</main>~s', fn($m) => '<main' . $m[1] . '>' . $main . '</main>', $s, 1);
        // H1 אחרי התוכן, כי לפעמים הוא נמצא בתוך התוכן עצמו
        if ($h1 !== '' && $h1 !== trim((string) ($_POST['h1o'] ?? ''))) $s = preg_replace('~(<h1[^>]*>).*?(</h1>)~s', '${1}' . h($h1) . '$2', $s, 1);
        $s = preg_replace('~\s*<meta name="robots" content="noindex[^"]*">~', '', $s);
        if (!empty($_POST['noindex'])) $s = preg_replace('~(<meta name="description")~', '<meta name="robots" content="noindex, follow">$1', $s, 1);
        if (!empty($_POST['bump'])) {
            $d = date('Y-m-d'); $dv = date('d.m.Y');
            $s = preg_replace('~("dateModified"\s*:\s*")[^"]*(")~', '${1}' . $d . '$2', $s);
            $s = preg_replace('~(עודכן\s*)\d{2}\.\d{2}\.\d{4}~u', '${1}' . $dv, $s, 1);
        }
        $okw = file_put_contents($f, $s) !== false;
        $msg = $okw ? '<div class="note ok">✅ העמוד עודכן.' . (!empty($_POST['bump']) ? ' תאריך העדכון עודכן להיום.' : ' תאריך העדכון לא השתנה.') . ' <a href="' . h(purl($p)) . '" target="_blank">לצפייה בעמוד ↗</a></div>' : '<div class="note bad">השמירה נכשלה.</div>';
    }
    preg_match('~<title>(.*?)</title>~s', $s, $t); preg_match('~<meta name="description" content="([^"]*)"~', $s, $d); preg_match('~<h1[^>]*>(.*?)</h1>~s', $s, $hh); preg_match('~<main[^>]*>(.*)</main>~s', $s, $mm);
    $v = fn($x) => h(html_entity_decode(strip_tags($x ?? ''), ENT_QUOTES, 'UTF-8'));
    $noi = strpos($s, '<meta name="robots" content="noindex') !== false;
    $url = 'www.mousecatcher.co.il' . ($p === '/' ? '' : ' › ' . implode(' › ', array_filter(explode('/', $p))));
    $html = $msg . '<form method="post" class="edit" id="editform"><input type="hidden" name="tk" value="' . tk('edit|' . $p) . '">'
        . '<div class="ed-main"><input type="hidden" name="h1o" value="' . $v($hh[1] ?? '') . '"><input class="h1in" name="h1" value="' . $v($hh[1] ?? '') . '" placeholder="כותרת ראשית של העמוד (H1)" aria-label="כותרת ראשית (H1)">'
        . '<textarea id="ed" name="main" data-upload-tk="' . h(tk('upload')) . '">' . h($mm[1] ?? '') . '</textarea></div>'
        . '<aside class="ed-side">'
        . '<section class="card"><h2>פרסום</h2><p class="muted">שונה לאחרונה: ' . date('d.m.Y H:i', filemtime($f)) . '</p>'
        . '<label class="chk"><input type="checkbox" name="bump" value="1"> נוסף תוכן מהותי (משפט ומעלה או תמונה) – לעדכן את תאריך "עודכן" בעמוד</label>'
        . '<button class="btn-main" type="submit">עדכון העמוד</button><a class="btn-sec" href="' . h(purl($p)) . '" target="_blank">צפייה בעמוד ↗</a></section>'
        . '<section class="card"><h2>קידום בגוגל</h2>'
        . '<div class="serp" aria-hidden="true"><div class="serp-url">' . h($url) . '</div><div class="serp-t" data-from="title"></div><div class="serp-d" data-from="desc"></div></div>'
        . '<label for="ti">כותרת לגוגל</label><input id="ti" name="title" value="' . $v($t[1] ?? '') . '" data-count="60"><div class="cnt" data-for="ti"></div>'
        . '<label for="de">תיאור לגוגל</label><textarea id="de" name="desc" rows="4" data-count="155">' . $v($d[1] ?? '') . '</textarea><div class="cnt" data-for="de"></div>'
        . '<label class="chk"><input type="checkbox" name="noindex" value="1"' . ($noi ? ' checked' : '') . '> להסתיר את העמוד מגוגל (לא לאנדקס)</label></section>'
        . '<section class="card"><h2>כתובת העמוד</h2><p class="mono">' . h($p) . '</p><p class="muted">שינוי כתובת דורש הפניה, ולכן נעשה דרכי.</p></section>'
        . '</aside></form>'
        . '<script src="/adm-assets/tinymce/tinymce.min.js?v=8"></script>';
    page('עריכה: ' . html_entity_decode(strip_tags($hh[1] ?? $p), ENT_QUOTES, 'UTF-8'), $html, true);
}

// ── עורך התפריט ─────────────────────────────────────────────
function nav_parse($html) {
    $items = [];
    if (!preg_match('~<nav class="menu"[^>]*>(.*?)</nav>~s', $html, $m)) return $items;
    $body = $m[1];
    preg_match_all('~<div class="dd">(.*?)</ul></div>|<a [^>]*href="([^"]*)"[^>]*>(.*?)</a>~s', $body, $mm, PREG_SET_ORDER);
    foreach ($mm as $x) {
        if (!empty($x[1])) {
            preg_match('~^<a [^>]*href="([^"]*)"[^>]*>(.*?)</a>~s', $x[1], $top);
            preg_match_all('~<li><a [^>]*href="([^"]*)"[^>]*>(.*?)</a></li>~s', $x[1], $cs, PREG_SET_ORDER);
            $items[] = ['t' => html_entity_decode(strip_tags($top[2] ?? ''), ENT_QUOTES, 'UTF-8'), 'u' => rawurldecode($top[1] ?? '#'), 'c' => array_map(fn($c) => ['t' => html_entity_decode(strip_tags($c[2]), ENT_QUOTES, 'UTF-8'), 'u' => rawurldecode($c[1])], $cs)];
        } else {
            $items[] = ['t' => html_entity_decode(strip_tags($x[3]), ENT_QUOTES, 'UTF-8'), 'u' => rawurldecode($x[2]), 'c' => []];
        }
    }
    return $items;
}
function nav_url($u) { if (preg_match('~^(https?:|tel:|mailto:|#)~', $u)) return $u; return implode('/', array_map('rawurlencode', explode('/', $u))); }
function nav_build($items, $cur) {
    $a = function ($it, $cls = '') use ($cur) { $u = nav_url($it['u']); return '<a ' . ($cls ? 'class="' . $cls . '" ' : '') . (rawurldecode($u) === $cur ? 'aria-current="page" ' : '') . 'href="' . h($u) . '">' . h($it['t']) . '</a>'; };
    $out = []; $line = '';
    foreach ($items as $it) {
        if (!empty($it['c'])) {
            if ($line !== '') { $out[] = $line; $line = ''; }
            $o = '<div class="dd">' . $a($it) . '<button type="button" class="ddb" aria-expanded="false" aria-label="תת-תפריט ' . h($it['t']) . '">▾</button><ul>';
            foreach ($it['c'] as $c) $o .= '<li>' . $a($c) . '</li>';
            $out[] = $o . '</ul></div>';
        } else $line .= $a($it);
    }
    if ($line !== '') $out[] = $line;
    return '<nav class="menu" id="menu" aria-label="תפריט ראשי">' . "\n" . implode("\n", $out) . '</nav>';
}
if ($sub === 'menu') {
    $home = ROOT . '/p/index.html'; $msg = '';
    if ($_SERVER['REQUEST_METHOD'] === 'POST') {
        chk('menu');
        $items = json_decode((string) ($_POST['menu'] ?? ''), true);
        $clean = function ($it) { $t = trim(mb_substr((string) ($it['t'] ?? ''), 0, 60)); $u = trim(mb_substr((string) ($it['u'] ?? ''), 0, 300)); return ($t === '' || $u === '') ? null : ['t' => $t, 'u' => $u]; };
        $list = [];
        foreach ((array) $items as $it) { $x = $clean($it); if (!$x) continue; $x['c'] = []; foreach ((array) ($it['c'] ?? []) as $c) { $y = $clean($c); if ($y) $x['c'][] = $y; } $list[] = $x; }
        if (!$list) { $msg = '<div class="note bad">התפריט ריק – לא נשמר.</div>'; }
        else {
            @mkdir(DATA . '/history', 0750, true);
            file_put_contents(DATA . '/history/' . date('Ymd-His') . '-menu.json.php', "<?php exit; ?>\n" . json_encode(nav_parse(file_get_contents($home)), jflag()));
            $files = []; foreach (pages() as $pp) $files[$pp['path']] = pfile($pp['path']); $files['/404'] = ROOT . '/404.html';
            $n = 0;
            foreach ($files as $path => $file) {
                $s = file_get_contents($file);
                $s2 = preg_replace_callback('~<nav class="menu"[^>]*>.*?</nav>~s', fn() => nav_build($list, $path), $s, 1, $c);
                if ($c && $s2 !== $s) { file_put_contents($file, $s2); $n++; }
            }
            $msg = '<div class="note ok">✅ התפריט נשמר ועודכן ב-' . $n . ' עמודים. <a href="/" target="_blank">לבדיקה באתר ↗</a></div>';
        }
    }
    $items = nav_parse(file_get_contents($home));
    $opts = ''; foreach (pages() as $pp) $opts .= '<option value="' . h($pp['path']) . '">' . h($pp['h1'] ?: $pp['title']) . '</option>';
    page('תפריט האתר', $msg . '<p class="muted">גוררים כדי לסדר, או משתמשים בחצים. אפשר לבחור עמוד מהרשימה או להדביק כתובת. פריט עם תת-פריטים נפתח בתפריט כרשימה.</p>'
        . '<form method="post" id="menuform"><input type="hidden" name="tk" value="' . tk('menu') . '"><input type="hidden" name="menu" id="menujson">'
        . '<div id="mtree" data-items="' . h(json_encode($items, jflag())) . '"></div><datalist id="pagelist">' . $opts . '</datalist>'
        . '<div class="mbar"><button type="button" class="btn-sec" id="madd">+ פריט חדש בתפריט</button><button class="btn-main" type="submit">שמירת התפריט</button></div></form>'
        . '<section class="card mprev"><h2>כך זה ייראה באתר</h2><div id="mpreview"></div></section>');
}

$rows = '';
foreach (pages() as $p) {
    $rows .= '<tr data-q="' . h(mb_strtolower($p['title'] . ' ' . $p['h1'] . ' ' . $p['path'])) . '"><td><a class="pt" href="/admin/edit?p=' . rawurlencode($p['path']) . '">' . h($p['h1'] ?: $p['title']) . '</a>' . ($p['noindex'] ? ' <span class="tag">מוסתר מגוגל</span>' : '') . '<div class="muted small">' . h($p['title']) . '</div></td>'
        . '<td class="mono small">' . h($p['path']) . '</td><td class="small">' . date('d.m.Y', $p['mtime']) . '</td>'
        . '<td class="acts"><a href="/admin/edit?p=' . rawurlencode($p['path']) . '">עריכה</a><a href="' . h(purl($p['path'])) . '" target="_blank">צפייה ↗</a></td></tr>';
}
page('עמודי האתר', '<div class="tools"><input type="search" id="pq" placeholder="חיפוש עמוד לפי שם או כתובת…" aria-label="חיפוש עמוד"></div><div class="card nopad"><div class="wrap"><table class="pages"><thead><tr><th>עמוד</th><th>כתובת</th><th>שונה</th><th></th></tr></thead><tbody>' . $rows . '</tbody></table></div></div>');
