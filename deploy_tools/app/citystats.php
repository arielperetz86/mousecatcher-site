<?php
/* הלוכד – נתוני "<עיר> במספרים" בעמודי הערים מתעדכנים אוטומטית פעם בחודש ממערכת העבודות (sgirot.org.il).
 * מקבלים רק מספרים מסוכמים לפי עיר (בלי פרטי לקוחות) ושומרים בקובץ פרטי. כשמגישים עמוד עיר, המספרים בכרטיס
 * מוחלפים לפי הנתונים העדכניים, כך שהם חלק מקוד העמוד (גוגל קורא אותם). שאר הכרטיס – הכותרות והטקסט – לא משתנה. */
if (!defined('MC_STATS_FILE')) define('MC_STATS_FILE', __DIR__ . '/data/city-stats.json.php');
const MC_STATS_URL = 'https://sgirot.org.il/wp-json/mcrm/v1/pub/city-stats?kind=rodent';

function mc_stats() {
    static $s = null;
    if ($s !== null) return $s;
    $s = [];
    if (is_file(MC_STATS_FILE)) { $j = json_decode(substr((string) file_get_contents(MC_STATS_FILE), 15), true); if (is_array($j)) $s = $j; }
    return $s;
}
/* פעם בחודש; כשעוד אין נתונים (או שהניסיון נכשל) – ניסיון חוזר אחרי 10 דקות */
function mc_stats_due() {
    $s = mc_stats(); $t = (int) ($s['_time'] ?? 0);
    return time() - $t > (!empty($s['cities']) ? 30 * 86400 : 600);
}
function mc_stats_refresh() {
    $old = mc_stats();
    $old['_time'] = time();   /* נעילה – שלא ינסו כמה בקשות במקביל */
    @mkdir(dirname(MC_STATS_FILE), 0750, true);
    @file_put_contents(MC_STATS_FILE, "<?php exit; ?>\n" . json_encode($old, JSON_UNESCAPED_UNICODE));
    $ctx = stream_context_create(['http' => ['timeout' => 15, 'header' => "User-Agent: MousecatcherStats/1.0\r\n"]]);
    $body = @file_get_contents(MC_STATS_URL, false, $ctx);
    $j = json_decode((string) $body, true);
    if (!is_array($j) || empty($j['cities']) || !is_array($j['cities'])) { $old['_time'] = time() - 30 * 86400 + 600; @file_put_contents(MC_STATS_FILE, "<?php exit; ?>\n" . json_encode($old, JSON_UNESCAPED_UNICODE)); return; }
    $clean = ['cities' => [], 'updated' => preg_replace('/[^0-9-]/', '', (string) ($j['updated'] ?? '')), '_time' => time()];
    foreach ($j['cities'] as $c => $x) {
        if (!is_array($x) || mb_strlen((string) $c) > 30) continue;
        $m = []; for ($i = 1; $i <= 12; $i++) $m[$i] = max(0, (int) ($x['m'][$i] ?? $x['m'][(string) $i] ?? 0));
        $kw = []; foreach ((array) ($x['kw'] ?? []) as $k => $v) $kw[(string) $k] = max(0, (int) $v);
        $clean['cities'][(string) $c] = ['n' => (int) $x['n'], 'p25' => (int) ($x['p25'] ?? 0), 'p75' => (int) ($x['p75'] ?? 0), 'kw' => $kw, 'm' => $m];
    }
    @file_put_contents(MC_STATS_FILE, "<?php exit; ?>\n" . json_encode($clean, JSON_UNESCAPED_UNICODE));
}

function mc_field_live($h) {
    $s = mc_stats();
    if (empty($s['cities'])) return $h;
    if (!preg_match('~<div class="fbig"><b>[\d,]+</b><span>[^<]*?מכרסמים ב([^<]+)</span>~u', $h, $cm)) return $h;
    $city = trim($cm[1]);
    $d = $s['cities'][$city] ?? null;
    if (!$d || $d['n'] < 20) return $h;   /* כרטיס נתונים רק לערים עם מספיק עבודות */
    $MONTHS = ['ינואר', 'פברואר', 'מרץ', 'אפריל', 'מאי', 'יוני', 'יולי', 'אוגוסט', 'ספטמבר', 'אוקטובר', 'נובמבר', 'דצמבר'];
    $SHORT = ['ינו׳', 'פבר׳', 'מרץ׳', 'אפר׳', 'מאי׳', 'יונ׳', 'יול׳', 'אוג׳', 'ספט׳', 'אוק׳', 'נוב׳', 'דצמ׳'];
    $PLACES = ['אסלה' => 'אסלה, ביוב וצנרת', 'חצר' => 'חצר וגינה', 'מטבח' => 'מטבח וארונות', 'תקרה' => 'תקרה וגג', 'מרפסת' => 'מרפסת', 'עסק' => 'עסקים ומשרדים', 'מחסן' => 'מחסן', 'מזגן' => 'מזגן', 'רכב' => 'רכב', 'קיר' => 'קיר'];
    $kw = $d['kw'];
    /* מספר העבודות */
    $h = preg_replace('~(<div class="fbig"><b>)[\d,]+(</b>)~u', '${1}' . number_format($d['n']) . '${2}', $h, 1);
    /* טווח המחיר – לא פחות מ-350 ₪ (המחיר ההתחלתי באתר) */
    if ($d['p25'] && $d['p75']) { $lo = max(350, $d['p25']); $hi = max($lo, $d['p75']); $h = preg_replace('~(<div class="fprice"><span>[^<]*</span><b>)[\d,]+–[\d,]+ ₪(</b>)~u', '${1}' . number_format($lo) . '–' . number_format($hi) . ' ₪${2}', $h, 1); }
    /* חולדות מול עכברים */
    $rat = $kw['חולדה'] ?? 0; $mouse = $kw['עכבר'] ?? 0;
    if ($rat + $mouse > 0) {
        $rp = (int) round(100 * $rat / ($rat + $mouse));
        $h = preg_replace('~(<div class="bar" aria-hidden="true"><i style="width:)\d+(%"></i>)~u', '${1}' . $rp . '${2}', $h, 1);
        $h = preg_replace('~<b>חולדות \d+%</b><b>עכברים \d+%</b>~u', '<b>חולדות ' . $rp . '%</b><b>עכברים ' . (100 - $rp) . '%</b>', $h, 1);
    }
    /* איפה מצאנו אותם */
    $pl = []; foreach ($PLACES as $k => $t) if (!empty($kw[$k])) $pl[] = [$kw[$k], $t];
    usort($pl, function ($a, $b) { return $b[0] <=> $a[0]; });
    $pt = array_sum(array_column($pl, 0));
    if ($pt > 0) {
        $li = ''; foreach (array_slice($pl, 0, 6) as $p) $li .= '<li>' . $p[1] . '<b>' . (int) round(100 * $p[0] / $pt) . '%</b></li>';
        $h = preg_replace('~<ul class="fplaces">.*?</ul>~su', '<ul class="fplaces">' . $li . '</ul>', $h, 1);
    }
    /* מתי הכי הרבה קריאות */
    $m = $d['m']; $mx = max($m);
    if ($mx > 0) {
        $order = array_keys($m); usort($order, function ($a, $b) use ($m) { return $m[$b] <=> $m[$a] ?: $a <=> $b; });
        $top = array_slice($order, 0, 3);
        $li = ''; for ($i = 1; $i <= 12; $i++) $li .= '<li' . (in_array($i, $top, true) ? ' class="hot"' : '') . '><span style="--h:' . (int) round(100 * $m[$i] / $mx) . '%"></span><b>' . $SHORT[$i - 1] . '</b><i>' . $m[$i] . '</i></li>';
        $h = preg_replace('~(<ul class="fmonths"[^>]*>).*?</ul>~su', '${1}' . $li . '</ul>', $h, 1);
        $h = preg_replace('~(<p class="fnote">החודשים העמוסים ב[^:]+: )[^<]*(</p>)~u', '${1}' . $MONTHS[$top[0] - 1] . ', ' . $MONTHS[$top[1] - 1] . ' ו' . $MONTHS[$top[2] - 1] . '.${2}', $h, 1);
    }
    return $h;
}
