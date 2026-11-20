<?php
/**
 * Links blog posts to the location pages (owner, 20 Nov 2026).
 * The first mention of a city in a post's text becomes a link to /white-label-water-bottles-<city>/, at most three
 * cities per post. Text inside links, headings, code and scripts is left alone, and a post that already links to a
 * city page is not linked to it again. Nothing is written to the database: the links are added when the post renders.
 */
if (!defined('ABSPATH')) exit;

function gtp_city_link_map() {
    // pattern (whole words, case-insensitive) => location page slug
    return [
        'New Delhi|Delhi NCR|Delhi' => 'delhi',
        'Kerala|Kochi|Cochin|Thiruvananthapuram|Alappuzha|Munnar' => 'kerala',
        'Bengaluru|Bangalore|Karnataka' => 'bengaluru',
        'Goa' => 'goa',
        'Hyderabad|Telangana' => 'hyderabad',
        'Chennai' => 'chennai',
        'Coimbatore' => 'coimbatore',
        'Gurgaon|Gurugram' => 'gurgaon',
        'Chandigarh|Mohali|Panchkula' => 'chandigarh',
        'Punjab|Ludhiana|Amritsar|Jalandhar' => 'punjab',
        'Indore' => 'indore',
        'Gujarat|Ahmedabad|Surat|Vadodara' => 'gujarat',
        'Himachal Pradesh|Himachal|Shimla|Manali' => 'himachal-pradesh',
    ];
}

function gtp_city_links($html, $max = 3) {
    $map = gtp_city_link_map();
    $done = [];
    foreach ($map as $slug) {
        if (strpos($html, '/white-label-water-bottles-' . $slug . '/') !== false) $done[$slug] = true; // already linked
    }
    $added = 0;
    $parts = preg_split('/(<[^>]+>)/', $html, -1, PREG_SPLIT_DELIM_CAPTURE);
    $skip = 0; // depth inside a, h1-h6, code, pre, script, style, figcaption
    foreach ($parts as $i => $part) {
        if ($added >= $max) break;
        if ($part === '') continue;
        if ($part[0] === '<') {
            if (preg_match('#^<(a|h[1-6]|code|pre|script|style|figcaption|button)\b#i', $part)) $skip++;
            elseif (preg_match('#^</(a|h[1-6]|code|pre|script|style|figcaption|button)>#i', $part)) $skip = max(0, $skip - 1);
            continue;
        }
        if ($skip) continue;
        $out = ''; $rest = $part;
        while ($added < $max) {
            $best = null; // earliest unlinked city in what is left of this text
            foreach ($map as $pattern => $slug) {
                if (isset($done[$slug])) continue;
                if (preg_match('/\b(' . $pattern . ')\b/i', $rest, $m, PREG_OFFSET_CAPTURE) && ($best === null || $m[1][1] < $best[1])) {
                    $best = [$m[1][0], $m[1][1], $slug];
                }
            }
            if ($best === null) break;
            [$word, $pos, $slug] = $best;
            $out .= substr($rest, 0, $pos) . '<a href="/white-label-water-bottles-' . $slug . '/">' . $word . '</a>';
            $rest = substr($rest, $pos + strlen($word));
            $done[$slug] = true;
            $added++;
        }
        $parts[$i] = $out . $rest;
    }
    return implode('', $parts);
}

add_filter('the_content', function ($content) {
    if (!is_singular('post') || !in_the_loop() || !is_main_query()) return $content;
    return gtp_city_links($content);
}, 15);
