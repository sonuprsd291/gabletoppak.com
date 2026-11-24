<?php
/**
 * Delhi, Kerala and Bengaluru city pages. These articles already rank, so they stay WordPress posts at their URLs with
 * their text, title and Rank Math data untouched. This adds a city section after the article, and Service + FAQ schema.
 * No LocalBusiness schema: Kerala and Bengaluru have no office (owner's decision, 6 Nov 2026). Delhi's address is in the site's Organization data.
 */
if (!defined('ABSPATH')) exit;

function gtp_city_post() {
    if (!is_singular('post')) return null;
    static $cities = null;
    if ($cities === null) {
        $file = __DIR__ . '/city-content.json';
        $cities = is_readable($file) ? json_decode(file_get_contents($file), true) : [];
        if (!is_array($cities)) $cities = [];
    }
    return $cities[get_post_field('post_name', get_queried_object_id())] ?? null;
}

add_filter('the_content', function ($content) {
    $c = gtp_city_post();
    if (!$c || !in_the_loop() || !is_main_query()) return $content;
    $name = esc_html($c['city']);
    $html = '<section class="citybox"><h2>Custom branded water carton manufacturers serving ' . $name . '</h2><p>' . esc_html($c['lead']) . '</p><p>' . esc_html($c['planning']) . '</p><ul>';
    foreach ($c['uses'] as [$label, $url]) $html .= '<li><a href="' . esc_url($url) . '">' . esc_html($label) . '</a></li>';
    $html .= '<li><a href="/white-label-carton-water/">White label water in carton bottles</a></li></ul><h3>' . $name . ' questions</h3>';
    foreach ($c['faq'] as [$q, $a]) $html .= '<h4>' . esc_html($q) . '</h4><p>' . esc_html($a) . '</p>';
    $html .= '<p><a class="btn" href="/get-a-quote/"><span>Get a quote</span></a></p></section>';
    return $content . $html;
}, 20);

add_action('wp_head', function () {
    $c = gtp_city_post();
    if (!$c) return;
    $url = get_permalink();
    $graph = [
        ['@type' => 'Service', '@id' => $url . '#service', 'name' => 'Custom branded water carton manufacturing for ' . $c['city'], 'serviceType' => 'White-label and private-label water in paper carton bottles',
         'provider' => ['@type' => 'Organization', 'name' => 'Gable Top Pak', 'url' => home_url('/')], 'areaServed' => $c['city'] === 'Bengaluru' ? [['@type' => 'City', 'name' => 'Bengaluru'], ['@type' => 'State', 'name' => 'Karnataka']] : ['@type' => $c['type'], 'name' => $c['city']]],
        ['@type' => 'FAQPage', '@id' => $url . '#faq', 'mainEntity' => array_map(fn($x) => ['@type' => 'Question', 'name' => $x[0], 'acceptedAnswer' => ['@type' => 'Answer', 'text' => $x[1]]], $c['faq'])],
    ];
    echo '<script type="application/ld+json">' . wp_json_encode(['@context' => 'https://schema.org', '@graph' => $graph], JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE) . "</script>\n";
}, 30);
