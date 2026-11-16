<?php
/**
 * Delhi, Kerala and Bengaluru city pages. These articles already rank, so they stay WordPress posts at their URLs with
 * their text, title and Rank Math data untouched. This adds a city section after the article, and Service + FAQ schema.
 * No LocalBusiness schema: Kerala and Bengaluru have no office (owner's decision, 6 Nov 2026). Delhi's address is in the site's Organization data.
 */
if (!defined('ABSPATH')) exit;

function gtp_city_post() {
    if (!is_singular('post')) return null;
    $cities = [
        'white-label-water-bottles-in-delhi-build-your-own-brand-easily' => [
            'city' => 'Delhi', 'type' => 'City',
            'lead' => 'Looking for white label water bottles in Delhi? Order your own branded water in paperboard cartons for weddings, hotel rooms and corporate meetings. Our sales office is in Dwarka, New Delhi; share your size, quantity and delivery address to plan the order.',
            'uses' => [['Wedding water in Delhi', '/wedding-water/'], ['Hotel water in Delhi', '/hotel-water/'], ['Corporate water in Delhi', '/corporate-water/']],
            'faq' => [
                ['Where is Gable Top Pak located in Delhi?', 'Our communication address is Unit No. 582, Vegas Mall, Sector 14, Dwarka, New Delhi 110078.'],
                ['Where is water for Delhi orders produced?', 'The filling site depends on the water type, order volume and delivery plan. Ask our team to confirm the production plant and available water specifications in your quotation.'],
                ['How long does a white label water order take in Delhi?', 'First delivery typically takes 3 to 5 weeks from artwork approval, depending on quantity and design.'],
            ],
        ],
        'white-label-water-bottles-in-kerala-custom-branding-private-label-packaging' => [
            'city' => 'Kerala', 'type' => 'State',
            'lead' => 'White label water bottles in Kerala can be supplied as printed paper cartons for resorts, houseboats, restaurants and weddings. Share the property location, expected guest usage and required delivery date so the team can prepare a supply proposal.',
            'uses' => [['Hotel water in Kerala', '/hotel-water/'], ['Restaurant water in Kerala', '/restaurant-water/'], ['Private label water in Kerala', '/private-label-water/']],
            'faq' => [
                ['Can I get gable top carton water in Kerala?', 'Yes. Gable Top Pak prints your design on paper water cartons, fills them and delivers. Share your location and volume on the quote form.'],
                ['Where is water for Kerala orders produced?', 'Our existing packaged drinking water production includes Coimbatore, Tamil Nadu. The team will confirm the filling plant and delivery plan for your Kerala order.'],
                ['What is the paper water carton made of?', 'Each carton is 74% FSC-certified paperboard, 21% polyethylene and 5% aluminium, and it is BPA-free.'],
            ],
        ],
        'best-private-label-bottled-water-manufacturer-in-karnataka-for-growing-brands' => [
            'city' => 'Bengaluru', 'type' => 'City',
            'lead' => 'For private label water in Bengaluru and Karnataka, start with your market and sales channel. Gable Top Pak coordinates branded paper cartons, water sourcing, filling and delivery for retail brands, hospitality and office supply.',
            'uses' => [['Private label water in Bengaluru', '/private-label-water/'], ['Corporate water in Bengaluru', '/corporate-water/'], ['Cafe water in Bengaluru', '/cafe-water/']],
            'faq' => [
                ['Do you supply private label water in Bengaluru?', 'Yes. Gable Top Pak sources and fills the water, prints your design and delivers it, so you can build your own brand without a plant.'],
                ['Where is water for Bengaluru orders produced?', 'Our existing packaged drinking water production includes Coimbatore. Ask the team to confirm the filling site, water type and delivery plan for your Bengaluru order.'],
                ['Do you deliver wedding water to Bengaluru?', 'Yes, Bengaluru is covered by our wedding water form.'],
            ],
        ],
    ];
    return $cities[get_post_field('post_name', get_queried_object_id())] ?? null;
}

add_filter('the_content', function ($content) {
    $c = gtp_city_post();
    if (!$c || !in_the_loop() || !is_main_query()) return $content;
    $name = esc_html($c['city']);
    $html = '<section class="citybox"><h2>Order branded water in ' . $name . '</h2><p>' . esc_html($c['lead']) . '</p><ul>';
    foreach ($c['uses'] as [$label, $url]) $html .= '<li><a href="' . esc_url($url) . '">' . esc_html($label) . '</a></li>';
    $html .= '<li><a href="/white-labeling-services/">White label water bottles</a></li></ul><h3>' . $name . ' questions</h3>';
    foreach ($c['faq'] as [$q, $a]) $html .= '<h4>' . esc_html($q) . '</h4><p>' . esc_html($a) . '</p>';
    $html .= '<p><a class="btn" href="/get-a-quote/"><span>Get a quote</span></a></p></section>';
    return $content . $html;
}, 20);

add_action('wp_head', function () {
    $c = gtp_city_post();
    if (!$c) return;
    $url = get_permalink();
    $graph = [
        ['@type' => 'Service', '@id' => $url . '#service', 'name' => 'Custom branded water supply in ' . $c['city'], 'serviceType' => 'White-label and private-label water in gable top cartons',
         'provider' => ['@type' => 'Organization', 'name' => 'Gable Top Pak', 'url' => home_url('/')], 'areaServed' => ['@type' => $c['type'], 'name' => $c['city']]],
        ['@type' => 'FAQPage', '@id' => $url . '#faq', 'mainEntity' => array_map(fn($x) => ['@type' => 'Question', 'name' => $x[0], 'acceptedAnswer' => ['@type' => 'Answer', 'text' => $x[1]]], $c['faq'])],
    ];
    echo '<script type="application/ld+json">' . wp_json_encode(['@context' => 'https://schema.org', '@graph' => $graph], JSON_UNESCAPED_SLASHES | JSON_UNESCAPED_UNICODE) . "</script>\n";
}, 30);
