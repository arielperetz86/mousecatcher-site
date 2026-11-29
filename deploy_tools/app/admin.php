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
function page($title, $html) {
    echo '<!DOCTYPE html><html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>' . h($title) . ' | ניהול הלוכד</title><style>'
       . 'body{font:16px/1.6 Arial,sans-serif;margin:0;background:#f6f3ea;color:#1d1d1b}header{background:#1d1d1b;color:#fff;padding:12px 20px;display:flex;gap:18px;flex-wrap:wrap;align-items:center}header a{color:#ffd23f}main{max-width:1100px;margin:20px auto;padding:0 16px}'
       . 'input,textarea{width:100%;box-sizing:border-box;font:16px Arial;padding:10px;border:2px solid #1d1d1b;border-radius:10px;margin:4px 0 12px;background:#fff}input[type=tel]{text-align:right}textarea{min-height:460px;font-family:monospace;font-size:13px;direction:ltr;text-align:left}'
       . 'button{background:#e8a317;color:#1d1d1b;border:2px solid #1d1d1b;border-radius:10px;padding:11px 22px;font:700 16px Arial;cursor:pointer}table{width:100%;border-collapse:collapse;background:#fff}th,td{border:1px solid #1d1d1b33;padding:8px;text-align:right;vertical-align:top}th{background:#ffd23f55}'
       . '.box{background:#fff;border:2px solid #1d1d1b;border-radius:14px;padding:18px;margin-bottom:16px}label{font-weight:700}.ok{background:#e4f6e6;border:2px solid #2e8b3d;padding:10px;border-radius:10px}.wrap{overflow-x:auto}</style></head><body>';
    if (ok()) echo '<header><b>ניהול הלוכד</b><a href="/admin">עמודים</a><a href="/admin/leads">לידים</a><a href="/" target="_blank">לאתר</a><a href="/admin/logout">יציאה</a></header>';
    echo '<main><h1>' . h($title) . '</h1>' . $html . '</main></body></html>'; exit;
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
        if (mb_strlen($pw) < 10 || $pw !== (string) ($_POST['pw2'] ?? '')) page('הגדרת סיסמה', '<p class="ok">הסיסמה צריכה להיות לפחות 10 תווים ולהתאים בשתי השורות.</p>');
        file_put_contents($auth, "<?php return " . var_export(password_hash($pw, PASSWORD_DEFAULT), true) . ";\n");
        @unlink($tf);
        header('Location: /admin', true, 303); exit;
    }
    page('הגדרת סיסמה לממשק הניהול', '<form method="post" class="box"><input type="password" name="pw" placeholder="סיסמה חדשה (לפחות 10 תווים)" required minlength="10" autocomplete="new-password"><input type="password" name="pw2" placeholder="שוב את הסיסמה" required autocomplete="new-password"><button>שמירה</button></form>');
}
if ($sub === 'logout') { setcookie(CK, '', ['expires' => 1, 'path' => '/', 'secure' => true, 'httponly' => true, 'samesite' => 'Lax']); header('Location: /admin', true, 303); exit; }
if (!ok()) {
    $form = '<form method="post" class="box"><input type="password" name="pw" placeholder="סיסמה" required autofocus autocomplete="current-password"><button>כניסה</button></form>';
    if ($_SERVER['REQUEST_METHOD'] === 'POST') {
        usleep(500000);
        if (password_verify((string) ($_POST['pw'] ?? ''), (string) include $auth)) {
            $exp = time() + 14 * 86400;
            setcookie(CK, $exp . '.' . sign('adm|' . $exp), ['expires' => $exp, 'path' => '/', 'secure' => true, 'httponly' => true, 'samesite' => 'Lax']);
            header('Location: /admin', true, 303); exit;
        }
        page('כניסה', '<p class="ok">הסיסמה שגויה.</p>' . $form);
    }
    page('כניסה', $form);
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
        $s = file_get_contents($f->getPathname(), false, null, 0, 6000);
        preg_match('~<title>(.*?)</title>~s', $s, $m);
        $out[$rel] = ['path' => $rel, 'title' => html_entity_decode($m[1] ?? $rel), 'mtime' => $f->getMTime()];
    }
    ksort($out); return $out;
}
function pfile($p) { if (strpos($p, '..') !== false) return null; $f = ROOT . '/p' . ($p === '/' ? '' : $p) . '/index.html'; return is_file($f) ? $f : null; }

if ($sub === 'edit') {
    $p = (string) ($_GET['p'] ?? ''); $f = pfile($p);
    if (!$f) page('לא נמצא', '<p>העמוד לא נמצא.</p>');
    $s = file_get_contents($f); $msg = '';
    if ($_SERVER['REQUEST_METHOD'] === 'POST') {
        chk('edit|' . $p);
        @mkdir(DATA . '/history', 0750, true);
        copy($f, DATA . '/history/' . date('Ymd-His') . '-' . substr(md5($p), 0, 8) . '.html.php');
        $title = trim((string) $_POST['title']); $desc = trim((string) $_POST['desc']); $h1 = trim((string) $_POST['h1']); $main = str_replace("\r\n", "\n", (string) $_POST['main']);
        $s = preg_replace('~<title>.*?</title>~s', '<title>' . h($title) . '</title>', $s, 1);
        $s = preg_replace('~(<meta name="description" content=")[^"]*(")~', '${1}' . h($desc) . '$2', $s, 1);
        $s = preg_replace('~(<h1[^>]*>).*?(</h1>)~s', '${1}' . h($h1) . '$2', $s, 1);
        $s = preg_replace_callback('~(<main[^>]*>).*(</main>)~s', fn($m) => $m[1] . $main . $m[2], $s, 1);
        if (!empty($_POST['bump'])) {
            $d = date('Y-m-d'); $dv = date('d.m.Y');
            $s = preg_replace('~("dateModified"\s*:\s*")[^"]*(")~', '${1}' . $d . '$2', $s);
            $s = preg_replace('~(עודכן\s*)\d{2}\.\d{2}\.\d{4}~u', '${1}' . $dv, $s, 1);
        }
        $msg = file_put_contents($f, $s) !== false ? '<p class="ok">נשמר.' . (!empty($_POST['bump']) ? ' תאריך העדכון עודכן להיום.' : ' תאריך העדכון לא השתנה.') . '</p>' : '<p class="ok">השמירה נכשלה.</p>';
    }
    preg_match('~<title>(.*?)</title>~s', $s, $t); preg_match('~<meta name="description" content="([^"]*)"~', $s, $d); preg_match('~<h1[^>]*>(.*?)</h1>~s', $s, $h); preg_match('~<main[^>]*>(.*)</main>~s', $s, $mm);
    $v = fn($x) => h(html_entity_decode(strip_tags($x ?? ''), ENT_QUOTES, 'UTF-8'));
    page('עריכה: ' . html_entity_decode(strip_tags($h[1] ?? $p)), $msg . '<p><a href="' . h(implode('/', array_map('rawurlencode', explode('/', $p)))) . '" target="_blank">לצפייה בעמוד</a></p><form method="post" class="box"><input type="hidden" name="tk" value="' . tk('edit|' . $p) . '">'
        . '<label>כותרת לגוגל (title)</label><input name="title" value="' . $v($t[1] ?? '') . '"><label>תיאור לגוגל (meta description)</label><input name="desc" value="' . $v($d[1] ?? '') . '"><label>כותרת ראשית (H1)</label><input name="h1" value="' . $v($h[1] ?? '') . '">'
        . '<label>תוכן העמוד (HTML)</label><textarea name="main">' . h($mm[1] ?? '') . '</textarea>'
        . '<p><label><input type="checkbox" name="bump" value="1" style="width:auto"> נוסף תוכן מהותי (משפט ומעלה, או תמונה): לעדכן את תאריך העדכון של העמוד</label></p><button>שמירה</button></form>');
}

$t = '<div class="wrap"><table><tr><th>עמוד</th><th>כתובת</th><th>שונה בשרת</th><th></th></tr>';
foreach (pages() as $p) $t .= '<tr><td>' . h($p['title']) . '</td><td>' . h($p['path']) . '</td><td>' . date('d.m.Y', $p['mtime']) . '</td><td><a href="/admin/edit?p=' . rawurlencode($p['path']) . '">עריכה</a></td></tr>';
page('עמודי האתר', $t . '</table></div>');
