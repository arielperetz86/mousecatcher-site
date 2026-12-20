<?php
/**
 * faq-guard.php — כלל קבוע לכל האתרים (אריאל, 19.12.2026):
 * סכמת FAQPage (שאלות ותשובות) נשארת רק כשחלק השאלות נמצא בסוף העמוד.
 *
 * מורידים את הסכמה כש:
 *  1. השאלות שבסכמה לא מוצגות בעמוד, או
 *  2. אחרי השאלה האחרונה יש פרק תוכן אמיתי: כותרת H2 שמתחתיה יותר מ-200 תווים של טקסט
 *     בפסקאות, ברשימות או בטבלאות (טקסט של קישורים לא נספר).
 * באנר הנעה לפעולה, רשת קישורים, תיבת עורך, עמודי המשך ופוטר אחרי השאלות לא מורידים את הסכמה.
 *
 * שימוש: $html = faq_guard($html);  (על ה-HTML הסופי של העמוד, לפני ההדפסה)
 * פרמטר שני אופציונלי: ביטוי רגולרי של class/id נוספים שלא נחשבים תוכן באתר מסוים.
 * תקלה בבדיקה לא מפילה את העמוד: מחזירים את ה-HTML כמו שהוא.
 */

if (!function_exists('faq_guard')) {

function faq_guard_norm(string $s): string
{
    $s = html_entity_decode(str_replace("\xC2\xA0", ' ', $s), ENT_QUOTES | ENT_HTML5, 'UTF-8');
    return trim((string) preg_replace('~\s+~u', ' ', $s));
}

function faq_guard_len(string $s): int
{
    return function_exists('mb_strlen') ? mb_strlen($s, 'UTF-8') : strlen($s);
}

/** שמות השאלות מכל צומת FAQPage בתוך מבנה JSON */
function faq_guard_collect($v, array &$out): void
{
    if (!is_array($v)) {
        return;
    }
    $type = $v['@type'] ?? null;
    if ($type === 'FAQPage' || (is_array($type) && in_array('FAQPage', $type, true))) {
        $ents = $v['mainEntity'] ?? [];
        if (isset($ents['@type'])) {
            $ents = [$ents];
        }
        foreach ((array) $ents as $q) {
            if (is_array($q) && isset($q['name']) && is_string($q['name'])) {
                $out[] = faq_guard_norm(strip_tags($q['name']));
            }
        }
    }
    foreach ($v as $c) {
        if (is_array($c)) {
            faq_guard_collect($c, $out);
        }
    }
}

/** מסיר צמתי FAQPage ממבנה JSON. מחזיר null אם לא נשאר כלום */
function faq_guard_strip($v)
{
    if (!is_array($v)) {
        return $v;
    }
    $type = $v['@type'] ?? null;
    if ($type === 'FAQPage' || (is_array($type) && in_array('FAQPage', $type, true))) {
        return null;
    }
    $isList = array_keys($v) === range(0, count($v) - 1);
    $res = [];
    foreach ($v as $k => $c) {
        $s = is_array($c) ? faq_guard_strip($c) : $c;
        if ($s === null && is_array($c)) {
            continue;
        }
        $res[$k] = $s;
    }
    if ($isList) {
        $res = array_values($res);
        return $res ? $res : null;
    }
    if (isset($res['@graph']) && $res['@graph'] === []) {
        unset($res['@graph']);
    }
    $meaningful = array_diff(array_keys($res), ['@context']);
    return $meaningful ? $res : null;
}

/** האם צריך להוריד את הסכמה בעמוד הזה */
function faq_guard_should_remove(string $html, array $questions, string $extraSkip = ''): bool
{
    if (!$questions || !class_exists('DOMDocument')) {
        return false;
    }
    $prev = libxml_use_internal_errors(true);
    $dom = new DOMDocument();
    $ok = $dom->loadHTML('<?xml encoding="utf-8" ?>' . $html, LIBXML_NONET | LIBXML_COMPACT);
    libxml_clear_errors();
    libxml_use_internal_errors($prev);
    if (!$ok) {
        return false;
    }
    // אזורים קבועים שלא נחשבים תוכן: תיבת עורך, פוטר, קישורים, תוכן עניינים, סרגל צד, "מה חדש באתר", המלצות
    $skipRe = '~author|editor|footer|related|children|breadcrumb|share|toc|sidebar|side-card|site-nav|menu|wnew|whatsnew|recommendation|method-link|wpcf7' .($extraSkip !== '' ? '|' . $extraSkip : '') . '~i';
    $skip = function (DOMNode $n) use ($skipRe): bool {
        for ($p = $n; $p instanceof DOMElement; $p = $p->parentNode) {
            $tag = strtolower($p->tagName);
            if ($tag === 'body' || $tag === 'html') {
                break; // מחלקות של body (למשל שם תבנית עם footer) לא קובעות
            }
            if (in_array($tag, ['footer', 'nav', 'aside', 'header', 'form', 'script', 'style', 'noscript', 'template'], true)
                || preg_match($skipRe, $p->getAttribute('id') . ' ' . $p->getAttribute('class'))) {
                return true;
            }
        }
        return false;
    };
    $qs = array_fill_keys($questions, true);
    $isQ = function (string $t) use ($qs): bool {
        if ($t === '') {
            return false;
        }
        if (isset($qs[$t])) {
            return true;
        }
        $lt = faq_guard_len($t);
        foreach ($qs as $q => $_) {
            if (strpos($t, $q) === 0 && $lt <= faq_guard_len($q) + 4) {
                return true;
            }
        }
        return false;
    };
    $body = $dom->getElementsByTagName('body')->item(0);
    if (!$body) {
        return false;
    }
    $xp = new DOMXPath($dom);
    // שורש התוכן: אזור ה-main כשיש כזה (באנר עוגיות, נגישות ופוטר שמחוצה לו לא נחשבים)
    $mainEl = $xp->query('//main')->item(0);
    $root = $mainEl instanceof DOMElement ? $mainEl : $body;
    $qTags = ['h2', 'h3', 'h4', 'h5', 'summary', 'button', 'dt', 'strong', 'b', 'p', 'span', 'div', 'a'];
    // סורקים קודם בתוך main; אם השאלות לא שם - בכל הגוף
    foreach ($root === $body ? [$body] : [$root, $body] as $scan) {
        $all = $xp->query('.//*', $scan);
        $i = 0;
        $lastQ = -1;
        $h2s = [];
        $blocks = [];
        $links = [];
        foreach ($all as $el) {
            $tag = strtolower($el->tagName);
            if (in_array($tag, $qTags, true)) {
                $t = faq_guard_norm($el->textContent);
                if (faq_guard_len($t) < 400 && $isQ($t) && !$skip($el)) {
                    $lastQ = $i;
                }
            }
            if ($tag === 'h2') {
                $h2s[] = [$i, $el];
            }
            if ($tag === 'p' || $tag === 'li' || $tag === 'td') {
                $blocks[] = [$i, $el];
            }
            if ($tag === 'a') {
                $links[] = $i;
            }
            $i++;
        }
        if ($lastQ >= 0) {
            break;
        }
    }
    if ($lastQ < 0) {
        return true; // השאלות לא מוצגות בעמוד
    }
    $n = count($h2s);
    for ($k = 0; $k < $n; $k++) {
        [$pos, $h] = $h2s[$k];
        $ht = faq_guard_norm($h->textContent);
        if ($pos <= $lastQ || $skip($h) || $isQ($ht)) {
            continue;
        }
        // בלוק קישורים ("עוד על…", "מאמרים"): תקצירי מאמרים לא נחשבים, אבל רשימה או טבלה (למשל מחירים) כן
        $end = $k + 1 < $n ? $h2s[$k + 1][0] : PHP_INT_MAX;
        $linkCount = 0;
        foreach ($links as $lp) {
            if ($lp > $pos && $lp < $end) {
                $linkCount++;
            }
        }
        // נחשב בלוק קישורים רק כשבאמת יש בו קישורים (לפחות 2)
        $linkBlock = $linkCount >= 2 && preg_match('~^(עוד |מאמרים|כתבות|קראו גם|אולי יעניין|מהבלוג|עמודים קשורים|נושאים קשורים)~u', $ht);
        $len = 0;
        foreach ($blocks as [$bp, $b]) {
            if ($bp <= $pos) {
                continue;
            }
            if ($bp >= $end) {
                break;
            }
            if ($skip($b)) {
                continue;
            }
            $tag = strtolower($b->tagName);
            if ($linkBlock && $tag === 'p') {
                continue; // תקצירי מאמרים בבלוק קישורים לא נחשבים; רשימות וטבלאות כן
            }
            // לא סופרים פעמיים פסקה שנמצאת בתוך פריט רשימה או תא
            if ($tag !== 'td') {
                for ($p = $b->parentNode; $p instanceof DOMElement; $p = $p->parentNode) {
                    $pt = strtolower($p->tagName);
                    if ($pt === 'li' || $pt === 'td') {
                        continue 2;
                    }
                }
            }
            $t = faq_guard_norm($b->textContent);
            if ($isQ($t)) {
                continue;
            }
            $l = faq_guard_len($t);
            foreach ($b->getElementsByTagName('a') as $a) {
                $l -= faq_guard_len(faq_guard_norm($a->textContent));
            }
            $len += max(0, $l);
        }
        if ($len > 200) {
            return true; // יש פרק תוכן אחרי השאלות
        }
    }
    return false;
}

function faq_guard(string $html, string $extraSkip = ''): string
{
    try {
        if (stripos($html, 'FAQPage') === false) {
            return $html;
        }
        $questions = [];
        $scripts = [];
        if (preg_match_all('~<script\b[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>~is', $html, $m, PREG_OFFSET_CAPTURE | PREG_SET_ORDER)) {
            foreach ($m as $s) {
                if (stripos($s[1][0], 'FAQPage') === false) {
                    continue;
                }
                $json = json_decode(trim($s[1][0]), true);
                if (!is_array($json)) {
                    continue;
                }
                $before = count($questions);
                faq_guard_collect($json, $questions);
                $scripts[] = [$s[0][0], $s[0][1], $json, count($questions) > $before];
            }
        }
        $micro = (bool) preg_match('~itemtype=["\']https?://schema\.org/FAQPage["\']~i', $html);
        if ($micro && preg_match_all('~itemtype=["\']https?://schema\.org/Question["\'][^>]*>.*?itemprop=["\']name["\'][^>]*>(.*?)</~is', $html, $mm)) {
            foreach ($mm[1] as $q) {
                $questions[] = faq_guard_norm(strip_tags($q));
            }
        }
        $questions = array_values(array_unique(array_filter($questions)));
        if (!$questions && !$scripts && !$micro) {
            return $html;
        }
        if (!faq_guard_should_remove($html, $questions, $extraSkip)) {
            return $html;
        }
        // הורדת הסכמה: מהסוף להתחלה כדי שהמיקומים לא יזוזו
        foreach (array_reverse($scripts) as [$tag, $off, $json]) {
            $rest = faq_guard_strip($json);
            if ($rest === null) {
                $new = '';
            } else {
                $enc = json_encode($rest, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES | JSON_HEX_TAG);
                if ($enc === false) {
                    continue;
                }
                $open = substr($tag, 0, strpos($tag, '>') + 1);
                $new = $open . $enc . '</script>';
            }
            $html = substr_replace($html, $new, $off, strlen($tag));
        }
        if ($micro) {
            // מיקרו-דאטה: מורידים את סימון FAQPage/Question/Answer ומשאירים את התוכן כמו שהוא
            $html = preg_replace('~\s+itemscope(?:=["\'][^"\']*["\'])?(?=[^>]*itemtype=["\']https?://schema\.org/(?:FAQPage|Question|Answer)["\'])~i', '', $html) ?? $html;
            $html = preg_replace('~\s+itemtype=["\']https?://schema\.org/(?:FAQPage|Question|Answer)["\']~i', '', $html) ?? $html;
            $html = preg_replace('~\s+itemprop=["\'](?:mainEntity|acceptedAnswer|suggestedAnswer)["\']~i', '', $html) ?? $html;
        }
        return $html;
    } catch (\Throwable $e) {
        return $html;
    }
}

}
