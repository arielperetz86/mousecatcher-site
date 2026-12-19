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
        $nl = leads_new_count();
        $nav = ['' => ['ראשי', '🏠'], 'pages' => ['עמודים', '📄'], 'leads' => ['לידים' . ($nl ? ' <i class="bdg">' . $nl . '</i>' : ''), '📥'], 'stats' => ['מדידת לידים', '📊'], 'menu' => ['תפריט', '☰'], 'settings' => ['הגדרות', '⚙️']];
        echo '<header class="ah"><a class="ah-logo" href="/admin">ניהול <b>הלוכד</b></a><nav>';
        foreach ($nav as $k => $v) echo '<a href="/admin' . ($k ? '/' . $k : '') . '"' . (($cur === $k || ($k === 'pages' && $cur === 'edit')) ? ' class="on"' : '') . '><span aria-hidden="true">' . $v[1] . '</span>' . $v[0] . '</a>';
        echo '</nav><div class="ah-end"><a href="/" target="_blank">לאתר ↗</a><a href="/admin/logout">יציאה</a></div></header>';
    }
    echo '<main class="am' . ($wide ? ' wide' : '') . '"><h1>' . h($title) . '</h1>' . $html . '</main><script src="/adm-assets/admin.js?v=' . @filemtime(ROOT . '/adm-assets/admin.js') . '"></script></body></html>'; exit;
}

// ── לידים: סטטוס (חדש / טופל), סל מחזור ומחיקה ─────────────────
const LEADS = DATA . '/leads.csv.php';
const LMETA = DATA . '/leads-meta.json.php';
function leads_load() { $rows = []; if (is_file(LEADS) && ($fp = fopen(LEADS, 'r'))) { fgets($fp); while (($r = fgetcsv($fp)) !== false) if (count($r) >= 3) $rows[] = $r; fclose($fp); } return $rows; }
function lead_id($r) { return substr(sha1(implode("\x1f", $r)), 0, 12); }
function lmeta() { if (!is_file(LMETA)) return []; $j = json_decode(preg_replace('~^<\?php exit; \?>\n~', '', (string) file_get_contents(LMETA)), true); return is_array($j) ? $j : []; }
function lmeta_save($m) { file_put_contents(LMETA, "<?php exit; ?>\n" . json_encode($m, JSON_UNESCAPED_UNICODE), LOCK_EX); }
function leads_purge($ids) { // מחיקה לצמיתות מהקובץ
    if (!$ids || !is_file(LEADS)) return 0;
    $fp = fopen(LEADS, 'c+'); if (!$fp) return 0; flock($fp, LOCK_EX);
    $head = fgets($fp); $keep = []; $n = 0;
    while (($r = fgetcsv($fp)) !== false) { if (count($r) >= 3 && isset($ids[lead_id($r)])) { $n++; continue; } $keep[] = $r; }
    ftruncate($fp, 0); rewind($fp); fwrite($fp, $head ?: "<?php exit; ?>\n"); foreach ($keep as $r) fputcsv($fp, $r);
    fflush($fp); flock($fp, LOCK_UN); fclose($fp); return $n;
}
function leads_new_count() { $m = lmeta(); $n = 0; foreach (leads_load() as $r) { $x = $m[lead_id($r)] ?? []; if (empty($x['done']) && empty($x['trash'])) $n++; } return $n; }
function wa_link($ph) { $d = preg_replace('/\D/', '', (string) $ph); if (strpos($d, '0') === 0) $d = '972' . substr($d, 1); return 'https://wa.me/' . $d; }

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

if ($sub === 'stats') { require_once __DIR__ . '/leadstats-site.php'; if ($_SERVER['REQUEST_METHOD'] === 'POST') chk('stats'); ls_admin(); }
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
    $m = lmeta(); $msg = '';
    // ניקוי אוטומטי: מה שבסל מחזור יותר מ-30 יום נמחק לצמיתות
    $old = []; foreach ($m as $id => $x) if (!empty($x['trash']) && $x['trash'] < time() - 30 * 86400) $old[$id] = 1;
    if ($old) { leads_purge($old); foreach ($old as $id => $_) unset($m[$id]); lmeta_save($m); }
    if ($_SERVER['REQUEST_METHOD'] === 'POST') {
        chk('leads');
        [$act, $one] = array_pad(explode(':', (string) ($_POST['one'] ?? $_POST['bulk'] ?? '')), 2, '');
        $ids = $one !== '' ? [$one] : array_map('strval', (array) ($_POST['ids'] ?? []));
        $ids = array_values(array_filter($ids, fn($i) => preg_match('/^[a-f0-9]{12}$/', $i)));
        if ($act === 'empty') { foreach ($m as $id => $x) if (!empty($x['trash'])) $ids[] = $id; }
        $n = count($ids);
        if (!$n) $msg = '<div class="note bad">לא סומן אף ליד.</div>';
        elseif ($act === 'done' || $act === 'undone') { foreach ($ids as $id) { if ($act === 'done') $m[$id]['done'] = time(); else unset($m[$id]['done']); } lmeta_save($m); $msg = '<div class="note ok toast">✅ ' . ($act === 'done' ? 'סומן כטופל' : 'הוחזר ל"חדש"') . ($n > 1 ? ' (' . $n . ' לידים)' : '') . '</div>'; }
        elseif ($act === 'del') { foreach ($ids as $id) $m[$id]['trash'] = time(); lmeta_save($m); $msg = '<div class="note ok toast">🗑 ' . ($n > 1 ? $n . ' לידים הועברו' : 'הליד הועבר') . ' לסל המחזור. אפשר לשחזר עד 30 יום.</div>'; }
        elseif ($act === 'restore') { foreach ($ids as $id) unset($m[$id]['trash']); lmeta_save($m); $msg = '<div class="note ok toast">↩️ שוחזר' . ($n > 1 ? 'ו ' . $n . ' לידים' : '') . '.</div>'; }
        elseif ($act === 'purge' || $act === 'empty') { $set = array_fill_keys($ids, 1); leads_purge($set); foreach ($ids as $id) unset($m[$id]); lmeta_save($m); $msg = '<div class="note ok toast">נמחק לצמיתות' . ($n > 1 ? ' (' . $n . ')' : '') . '.</div>'; }
    }
    $f = in_array($_GET['f'] ?? '', ['new', 'done', 'trash'], true) ? $_GET['f'] : 'all';
    $all = array_reverse(leads_load()); $cnt = ['all' => 0, 'new' => 0, 'done' => 0, 'trash' => 0]; $show = [];
    foreach ($all as $r) {
        $id = lead_id($r); $x = $m[$id] ?? []; $st = !empty($x['trash']) ? 'trash' : (!empty($x['done']) ? 'done' : 'new');
        $cnt[$st]++; if ($st !== 'trash') $cnt['all']++;
        if ($f === $st || ($f === 'all' && $st !== 'trash')) $show[] = [$id, $r, $st];
    }
    if (($_GET['x'] ?? '') === 'csv') {
        header('Content-Type: text/csv; charset=utf-8'); header('Content-Disposition: attachment; filename="mousecatcher-leads.csv"');
        echo "\xEF\xBB\xBF"; $o = fopen('php://output', 'w'); fputcsv($o, ['זמן', 'שם', 'טלפון', 'עיר', 'מה מצאו', 'עמוד', 'מייל נשלח', 'מצב']);
        foreach ($show as [$id, $r, $st]) fputcsv($o, array_merge(array_pad($r, 7, ''), [['new' => 'חדש', 'done' => 'טופל', 'trash' => 'בסל המחזור'][$st]])); exit;
    }
    $tabs = ['all' => 'כל הלידים', 'new' => 'חדשים', 'done' => 'טופלו', 'trash' => '🗑 סל מחזור'];
    $t = '<div class="ltabs">'; foreach ($tabs as $k => $lab) $t .= '<a href="/admin/leads' . ($k === 'all' ? '' : '?f=' . $k) . '"' . ($f === $k ? ' class="on"' : '') . '>' . $lab . ' <i>' . $cnt[$k] . '</i></a>'; $t .= '</div>';
    $t .= '<form method="post" id="leadsform"><input type="hidden" name="tk" value="' . tk('leads') . '">';
    if ($show) {
        $t .= '<div class="lbar"><input type="search" id="lq" placeholder="🔎 חיפוש לפי שם, טלפון או עיר…" aria-label="חיפוש ליד">'
            . '<label class="chk selall"><input type="checkbox" id="lall"> סימון הכל</label><span class="lbulk" hidden>'
            . ($f === 'trash'
                ? '<button name="bulk" value="restore:" class="btn-sec">↩️ שחזור המסומנים</button><button name="bulk" value="purge:" class="btn-del" data-confirm="למחוק לצמיתות את הלידים המסומנים? אי אפשר לשחזר אותם אחר כך.">מחיקה לצמיתות</button>'
                : '<button name="bulk" value="done:" class="btn-sec">✔ סימון כטופלו</button><button name="bulk" value="del:" class="btn-del" data-confirm="להעביר את הלידים המסומנים לסל המחזור?">🗑 מחיקת המסומנים</button>')
            . '</span><a class="btn-sec xl" href="/admin/leads?x=csv' . ($f === 'all' ? '' : '&f=' . $f) . '">⬇ ייצוא לאקסל</a></div><div class="leads">';
        foreach ($show as [$id, $r, $st]) {
            [$tm, $nm, $ph, $city, $what, $pg, $ml] = array_pad($r, 7, '');
            $tel = preg_replace('/[^\d+]/', '', $ph);
            $t .= '<article class="lead ' . $st . '" data-q="' . h(mb_strtolower($nm . ' ' . $ph . ' ' . $city . ' ' . $what . ' ' . $pg)) . '">'
                . '<label class="lsel" title="סימון"><input type="checkbox" name="ids[]" value="' . $id . '" aria-label="סימון הליד של ' . h($nm) . '"></label>'
                . '<div class="lmain"><div class="lh"><b>' . h($nm ?: 'ללא שם') . '</b><span class="lst">' . ['new' => '🟡 חדש', 'done' => '✅ טופל', 'trash' => '🗑 בסל המחזור'][$st] . '</span><span class="ltm">' . h($tm) . '</span></div>'
                . '<div class="linfo"><a class="lph" href="tel:' . h($tel) . '">' . h($ph) . '</a>' . ($city !== '' ? '<span>📍 ' . h($city) . '</span>' : '') . ($what !== '' ? '<span>🔍 ' . h($what) . '</span>' : '') . ($pg !== '' ? '<span>📄 ' . h($pg) . '</span>' : '') . '<span class="muted">' . ($ml === '1' ? 'נשלח למייל' : 'לא נשלח למייל') . '</span></div></div>'
                . '<div class="lact">';
            if ($st === 'trash') {
                $t .= '<button name="one" value="restore:' . $id . '" class="btn-sec">↩️ שחזור</button><button name="one" value="purge:' . $id . '" class="btn-del" data-confirm="למחוק לצמיתות את הליד של ' . h($nm) . '? אי אפשר לשחזר אחר כך.">מחיקה לצמיתות</button>';
            } else {
                $t .= '<a class="btn-sec" href="tel:' . h($tel) . '">📞 התקשרות</a><a class="btn-sec wa" href="' . h(wa_link($ph)) . '" target="_blank" rel="noopener">💬 וואטסאפ</a>'
                    . ($st === 'new' ? '<button name="one" value="done:' . $id . '" class="btn-sec">✔ טופל</button>' : '<button name="one" value="undone:' . $id . '" class="btn-sec">↺ החזרה לחדש</button>')
                    . '<button name="one" value="del:' . $id . '" class="btn-del" data-confirm="להעביר את הליד של ' . h($nm) . ' לסל המחזור?">🗑 מחיקה</button>';
            }
            $t .= '</div></article>';
        }
        $t .= '</div>' . ($f === 'trash' ? '<p class="muted">לידים בסל המחזור נמחקים לצמיתות אחרי 30 יום. <button name="bulk" value="empty:" class="linkbtn" data-confirm="לרוקן את סל המחזור? כל הלידים שבו יימחקו לצמיתות.">ריקון סל המחזור</button></p>' : '');
    } else {
        $t .= '<div class="empty">' . ['all' => 'עדיין אין לידים. כשמישהו ישאיר פרטים באתר – הוא יופיע כאן.', 'new' => '👏 אין לידים חדשים שמחכים לטיפול.', 'done' => 'עוד לא סימנתם לידים כ"טופל".', 'trash' => 'סל המחזור ריק.'][$f] . '</div>';
    }
    page('לידים מהאתר', $msg . $t . '</form>');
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
function hist_save($f, $hk) { // שמירת גרסה – שם ייחודי גם כששומרים פעמיים באותה שנייה
    @mkdir(DATA . '/history', 0750, true); $t = time();
    while (is_file(DATA . '/history/' . date('Ymd-His', $t) . '-' . $hk . '.html.php')) $t++;
    copy($f, DATA . '/history/' . date('Ymd-His', $t) . '-' . $hk . '.html.php');
}
function hist_box($p, $hk) {
    $fs = glob(DATA . '/history/*-' . $hk . '.html.php') ?: []; rsort($fs); $fs = array_slice($fs, 0, 8);
    $o = '<section class="card"><h2>גרסאות קודמות</h2><p class="hint">טעיתם? אפשר להחזיר את העמוד למצב שהיה לפני שמירה.</p>';
    if (!$fs) return $o . '<p class="muted">עוד אין גרסאות קודמות – הן נשמרות אוטומטית בכל שמירה.</p></section>';
    $o .= '<ul class="hist">';
    foreach ($fs as $f) { $b = basename($f); $d = DateTime::createFromFormat('Ymd-His', substr($b, 0, 15)); $o .= '<li><span>' . ($d ? $d->format('d.m.Y H:i') : h($b)) . '</span><button type="submit" form="restoreform" name="restore" value="' . h($b) . '" class="linkbtn" data-confirm="להחזיר את העמוד לגרסה מ-' . ($d ? $d->format('d.m.Y H:i') : '') . '?">↩️ החזרה לגרסה זו</button></li>'; }
    return $o . '</ul></section>';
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
    $s = file_get_contents($f); $msg = ''; $hk = substr(md5($p), 0, 8);
    if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_POST['restore'])) {
        chk('edit|' . $p);
        $rf = DATA . '/history/' . basename((string) $_POST['restore']);
        if (substr(basename($rf), -18) === '-' . $hk . '.html.php' && is_file($rf)) {
            $snap = file_get_contents($rf); hist_save($f, $hk);
            file_put_contents($f, $snap); $s = file_get_contents($f);
            $msg = '<div class="note ok toast">↩️ העמוד הוחזר לגרסה הקודמת. (הגרסה שהייתה לפני כן נשמרה גם היא ברשימת הגרסאות.) <a href="' . h(purl($p)) . '" target="_blank">לצפייה ↗</a></div>';
        }
    } elseif ($_SERVER['REQUEST_METHOD'] === 'POST') {
        chk('edit|' . $p);
        hist_save($f, $hk);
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
        $msg = $okw ? '<div class="note ok toast">✅ נשמר! העמוד באתר עודכן.' . (!empty($_POST['bump']) ? ' תאריך העדכון עודכן להיום.' : ' תאריך העדכון לא השתנה.') . ' <a href="' . h(purl($p)) . '" target="_blank">לצפייה בעמוד ↗</a></div>' : '<div class="note bad">השמירה נכשלה.</div>';
    }
    preg_match('~<title>(.*?)</title>~s', $s, $t); preg_match('~<meta name="description" content="([^"]*)"~', $s, $d); preg_match('~<h1[^>]*>(.*?)</h1>~s', $s, $hh); preg_match('~<main[^>]*>(.*)</main>~s', $s, $mm);
    $v = fn($x) => h(html_entity_decode(strip_tags($x ?? ''), ENT_QUOTES, 'UTF-8'));
    $noi = strpos($s, '<meta name="robots" content="noindex') !== false;
    $url = 'www.mousecatcher.co.il' . ($p === '/' ? '' : ' › ' . implode(' › ', array_filter(explode('/', $p))));
    $html = $msg . '<p class="back"><a href="/admin/pages">→ חזרה לרשימת העמודים</a></p><form method="post" class="edit" id="editform"><input type="hidden" name="tk" value="' . tk('edit|' . $p) . '">'
        . '<div class="ed-main"><input type="hidden" name="h1o" value="' . $v($hh[1] ?? '') . '"><input class="h1in" name="h1" value="' . $v($hh[1] ?? '') . '" placeholder="הכותרת הגדולה של העמוד" aria-label="הכותרת הגדולה של העמוד"><p class="hint">👆 הכותרת הגדולה שמופיעה בראש העמוד. 👇 מתחת: תוכן העמוד – כותבים ומעצבים בדיוק כמו בוורד. להוספת תמונה: לוחצים על סמל התמונה בסרגל או פשוט גוררים תמונה לתוך הטקסט.</p>'
        . '<textarea id="ed" name="main" data-upload-tk="' . h(tk('upload')) . '">' . h($mm[1] ?? '') . '</textarea></div>'
        . '<aside class="ed-side">'
        . '<section class="card"><h2>פרסום</h2><p class="muted">שונה לאחרונה: ' . date('d.m.Y H:i', filemtime($f)) . '</p>'
        . '<label class="chk"><input type="checkbox" name="bump" value="1"> הוספתי תוכן חדש (משפט ומעלה או תמונה) – לעדכן את תאריך "עודכן" בעמוד</label><p class="hint">תיקון קטן (מילה, מחיר, שגיאת כתיב)? לא מסמנים.</p>'
        . '<button class="btn-main big" type="submit">💾 שמירה ועדכון באתר</button><a class="btn-sec" href="' . h(purl($p)) . '" target="_blank">צפייה בעמוד ↗</a></section>'
        . '<section class="card"><h2>איך העמוד ייראה בגוגל</h2><p class="hint">כך העמוד מופיע בתוצאות החיפוש. משנים בשדות למטה – והתצוגה מתעדכנת מיד.</p>'
        . '<div class="serp" aria-hidden="true"><div class="serp-url">' . h($url) . '</div><div class="serp-t" data-from="title"></div><div class="serp-d" data-from="desc"></div></div>'
        . '<label for="ti">כותרת בגוגל <span class="hint-i">(השורה הכחולה)</span></label><input id="ti" name="title" value="' . $v($t[1] ?? '') . '" data-count="60"><div class="cnt" data-for="ti"></div>'
        . '<label for="de">תיאור בגוגל <span class="hint-i">(שתי השורות האפורות)</span></label><textarea id="de" name="desc" rows="4" data-count="155">' . $v($d[1] ?? '') . '</textarea><div class="cnt" data-for="de"></div>'
        . '<label class="chk"><input type="checkbox" name="noindex" value="1"' . ($noi ? ' checked' : '') . '> להסתיר את העמוד מגוגל</label><p class="hint">⚠️ מסמנים רק אם לא רוצים שהעמוד יופיע בגוגל בכלל.</p></section>'
        . '' . hist_box($p, $hk) . '<section class="card"><h2>כתובת העמוד</h2><p class="mono">' . h($p) . '</p><p class="muted">שינוי כתובת דורש הפניה, ולכן נעשה דרכי.</p></section>'
        . '</aside></form><form method="post" id="restoreform"><input type="hidden" name="tk" value="' . tk('edit|' . $p) . '"></form>'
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
    /* רווח קבוע בין התפריט לכפתור הטלפון במחשב. תפריט נופל רחב: כשיש יותר מ-8 קישורים הם מוצגים בעמודות; בנייד נפתח בלחיצה על החץ. העיצוב נכתב בתוך התפריט כדי שיתעדכן בכל העמודים יחד איתו */
    $css = '<style>@media(min-width:1440px){nav.menu{flex-shrink:0;max-width:none;margin-inline-end:22px}}nav.menu{position:relative}.dd:has(li:nth-child(9)){position:static}.dd:has(li:nth-child(9)) ul{display:grid!important;grid-template-columns:repeat(3,minmax(0,1fr));gap:2px 8px;inset-inline-start:auto;inset-inline-end:0;width:min(760px,94vw)}.dd:has(li:nth-child(30)) ul{grid-template-columns:repeat(4,minmax(0,1fr))}.dd:has(li:nth-child(9)) ul a{padding:7px 10px;font-size:15px}@media(max-width:1439px){nav.menu.open .dd:has(li:nth-child(9)) ul{display:none!important;width:auto}nav.menu.open .dd.open:has(li:nth-child(9)) ul{display:grid!important;grid-template-columns:repeat(2,minmax(0,1fr))}nav.menu.open .dd:has(li:nth-child(9)){display:flex;flex-wrap:wrap;align-items:center}nav.menu.open .dd:has(li:nth-child(9))>a{flex:1}nav.menu.open .dd:has(li:nth-child(9))>.ddb{display:block;padding:10px 16px!important;font-size:16px!important;transition:transform .2s}nav.menu.open .dd.open:has(li:nth-child(9))>.ddb{transform:rotate(180deg)}nav.menu.open .dd:has(li:nth-child(9))>ul{flex-basis:100%}}</style>';
    return '<nav class="menu" id="menu" aria-label="תפריט ראשי">' . "\n" . $css . "\n" . implode("\n", $out) . '</nav>';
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

$allp = pages();
if ($sub === 'pages') {
    $rows = '';
    uasort($allp, fn($a, $b) => $b['mtime'] <=> $a['mtime']);
    foreach ($allp as $p) {
        $rows .= '<div class="prow" data-q="' . h(mb_strtolower($p['title'] . ' ' . $p['h1'] . ' ' . $p['path'])) . '"><div class="pinfo"><a class="pt" href="/admin/edit?p=' . rawurlencode($p['path']) . '">' . h($p['h1'] ?: $p['title']) . '</a>' . ($p['noindex'] ? ' <span class="tag">מוסתר מגוגל</span>' : '')
            . '<div class="muted small">' . ($p['path'] === '/' ? 'דף הבית' : h($p['path'])) . ' · שונה ' . date('d.m.Y', $p['mtime']) . '</div></div>'
            . '<div class="pact"><a class="btn-main" href="/admin/edit?p=' . rawurlencode($p['path']) . '">✏️ עריכה</a><a class="btn-sec" href="' . h(purl($p['path'])) . '" target="_blank">👁 צפייה</a></div></div>';
    }
    page('עמודי האתר (' . count($allp) . ')', '<p class="hint">בוחרים עמוד ולוחצים "עריכה". העמודים שעודכנו לאחרונה מופיעים ראשונים.</p><div class="tools"><input type="search" id="pq" class="bigsearch" placeholder="🔎 איזה עמוד מחפשים? הקלידו מילה מהשם…" aria-label="חיפוש עמוד"></div><div class="plist">' . $rows . '</div><p class="empty" id="pnone" hidden>לא נמצא עמוד כזה. נסו מילה אחרת.</p>');
}

// ── מסך ראשי ──
$m = lmeta(); $newl = []; foreach (array_reverse(leads_load()) as $r) { $x = $m[lead_id($r)] ?? []; if (empty($x['done']) && empty($x['trash'])) $newl[] = $r; }
uasort($allp, fn($a, $b) => $b['mtime'] <=> $a['mtime']);
$h = (int) date('G'); $hi = $h < 12 ? 'בוקר טוב' : ($h < 17 ? 'צהריים טובים' : ($h < 21 ? 'ערב טוב' : 'לילה טוב'));
$o = '<p class="lead-in">' . $hi . '! מה תרצו לעשות?</p><div class="tiles">'
   . '<a class="tile" href="/admin/leads?f=new"><span class="ti">📥</span><b>לידים חדשים</b><span class="tn">' . count($newl) . '</span><small>פניות שמחכות לטיפול</small></a>'
   . '<a class="tile" href="/admin/pages"><span class="ti">✏️</span><b>עריכת עמוד</b><span class="tn">' . count($allp) . '</span><small>שינוי טקסט, תמונות וכותרות</small></a>'
   . '<a class="tile" href="/admin/menu"><span class="ti">☰</span><b>התפריט העליון</b><small>הוספה, הסרה וסידור קישורים</small></a>'
   . '<a class="tile" href="/admin/settings"><span class="ti">⚙️</span><b>הגדרות</b><small>חיבור לווטסאפ</small></a></div>';
$o .= '<div class="dash"><section class="card"><h2>📥 לידים שמחכים לטיפול</h2>';
if ($newl) { $o .= '<ul class="dl">'; foreach (array_slice($newl, 0, 5) as $r) $o .= '<li><b>' . h($r[1] ?? '') . '</b> · <a href="tel:' . h(preg_replace('/[^\d+]/', '', $r[2] ?? '')) . '">' . h($r[2] ?? '') . '</a> · ' . h($r[3] ?? '') . '<span class="muted small"> ' . h($r[0] ?? '') . '</span></li>'; $o .= '</ul><a class="btn-sec" href="/admin/leads?f=new">לכל הלידים החדשים ←</a>'; }
else $o .= '<p class="muted">👏 אין לידים שמחכים. הכל מטופל.</p>';
$o .= '</section><section class="card"><h2>📄 עמודים שעודכנו לאחרונה</h2><ul class="dl">';
foreach (array_slice($allp, 0, 5) as $pp) $o .= '<li><a href="/admin/edit?p=' . rawurlencode($pp['path']) . '">' . h($pp['h1'] ?: $pp['title']) . '</a><span class="muted small"> ' . date('d.m.Y', $pp['mtime']) . '</span></li>';
$o .= '</ul><a class="btn-sec" href="/admin/pages">לכל העמודים ←</a></section></div>';
$o .= '<details class="card help"><summary>❓ איך עושים את זה? (עזרה מהירה)</summary><ol>'
    . '<li><b>לשנות טקסט בעמוד:</b> "עריכת עמוד" ← מחפשים את העמוד ← "עריכה" ← משנים ← "שמירה ועדכון באתר".</li>'
    . '<li><b>להוסיף תמונה:</b> בעורך לוחצים על סמל התמונה, או גוררים תמונה מהמחשב לתוך הטקסט.</li>'
    . '<li><b>טעיתם?</b> בעמוד העריכה, בצד, יש "גרסאות קודמות" – לוחצים "החזרה לגרסה זו".</li>'
    . '<li><b>ליד שטיפלתם בו:</b> בעמוד הלידים לוחצים "✔ טופל". ליד מיותר – "🗑 מחיקה" (אפשר לשחזר מסל המחזור עד 30 יום).</li>'
    . '<li><b>לשנות את התפריט:</b> "התפריט העליון" ← גוררים לסידור, משנים שם או קישור ← "שמירת התפריט".</li></ol></details>';
page('ממשק הניהול', $o);
