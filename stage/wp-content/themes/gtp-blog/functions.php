<?php
/**
 * Gable Top Pak blog theme.
 * Blog posts, archives and leftover WordPress pages in the same design as the static site.
 * CSS, fonts and scripts load from the static site's /assets/, so one change updates both.
 */
if (!defined('ABSPATH')) exit;

const GTP_BLOG_VER = '1.0.4';

require_once __DIR__ . '/inc/lead-endpoint.php';
require_once __DIR__ . '/inc/city-posts.php';
require_once __DIR__ . '/inc/city-links.php';

add_action('after_setup_theme', function () {
    add_theme_support('title-tag');
    add_theme_support('post-thumbnails');
    add_theme_support('html5', ['search-form', 'gallery', 'caption', 'style', 'script']);
    add_theme_support('responsive-embeds');
    add_theme_support('align-wide');
});

/* Static site assets: same files the new pages use */
add_action('wp_enqueue_scripts', function () {
    $v = include __DIR__ . '/parts/asset-version.php';
    wp_enqueue_style('gtp-fonts', '/assets/css/fonts.css', [], $v);
    wp_enqueue_style('gtp-site', '/assets/css/site.css', ['gtp-fonts'], $v);
    // the theme's own stylesheet changes on its own schedule: version it by its file time
    wp_enqueue_style('gtp-blog', get_stylesheet_uri(), ['gtp-site'], $v . '.' . filemtime(get_stylesheet_directory() . '/style.css'));

    foreach ([
        'gtp-gsap'  => '/assets/vendor/gsap.min.js',
        'gtp-st'    => '/assets/vendor/ScrollTrigger.min.js',
        'gtp-lenis' => '/assets/vendor/lenis.min.js',
        'gtp-config'=> '/assets/js/config.js',
        'gtp-main'  => '/assets/js/main.js',
    ] as $h => $src) {
        wp_enqueue_script($h, $src, [], $v, ['in_footer' => true, 'strategy' => 'defer']);
    }
}, 20);

/* Lighter pages: drop WordPress extras the blog does not use */
remove_action('wp_head', 'print_emoji_detection_script', 7);
remove_action('wp_print_styles', 'print_emoji_styles');
remove_action('wp_head', 'wp_generator');
add_action('wp_enqueue_scripts', function () {
    if (!is_singular() || !has_blocks()) {
        wp_dequeue_style('wp-block-library');
        wp_dequeue_style('global-styles');
    }
}, 100);

/*
 * Keep this theme's templates in charge of posts and archives.
 * Elementor Pro theme-builder templates (old header, footer, single post) would otherwise
 * replace them. Post content built with Elementor still renders through the_content().
 */
add_filter('template_include', function ($template) {
    if (is_404())                              $file = '404.php';
    elseif (is_page())                         $file = 'page.php';
    elseif (is_singular())                     $file = 'single.php';
    elseif (is_home() || is_archive() || is_search()) $file = 'index.php';
    else return $template;
    $mine = locate_template($file);
    return $mine ?: $template;
}, PHP_INT_MAX);

/* Reading time for the post header */
function gtp_reading_time($post = null) {
    $words = str_word_count(wp_strip_all_tags(get_post_field('post_content', $post)));
    return max(1, (int) round($words / 220));
}

/* Breadcrumb trail in the static site's style */
function gtp_crumbs() {
    $bits = ['<a href="' . esc_url(home_url('/')) . '">Home</a>'];
    $blog = get_option('page_for_posts') ? get_permalink(get_option('page_for_posts')) : home_url('/blog/');
    if (is_singular('post') || is_archive() || is_search()) {
        $bits[] = (is_home() ? '<span aria-current="page">Blog</span>' : '<a href="' . esc_url($blog) . '">Blog</a>');
    }
    if (is_singular()) {
        $bits[] = '<span aria-current="page">' . esc_html(get_the_title()) . '</span>';
    } elseif (is_archive()) {
        $bits[] = '<span aria-current="page">' . esc_html(wp_strip_all_tags(get_the_archive_title())) . '</span>';
    } elseif (is_home() && count($bits) === 1) {
        $bits[] = '<span aria-current="page">Blog</span>';
    }
    echo '<nav class="crumbs" aria-label="Breadcrumb">' . implode('<i aria-hidden="true">/</i>', $bits) . '</nav>';
}

/* Archive titles without the "Category:" prefix */
add_filter('get_the_archive_title_prefix', '__return_empty_string');

/* Shorter excerpts for cards */
add_filter('excerpt_length', fn() => 26);
add_filter('excerpt_more', fn() => '…');

/*
 * Elementor and its add-ons load their frontend scripts on every page, but on a page that
 * is not built with Elementor they have nothing to run and throw "elementorFrontendConfig
 * is not defined". Skip them there: fewer requests, no console error.
 */
function gtp_is_builder_page() {
    return is_singular() && get_post_meta(get_queried_object_id(), '_elementor_edit_mode', true) === 'builder';
}
add_filter('script_loader_tag', function ($tag, $handle, $src) {
    if (is_admin() || gtp_is_builder_page()) return $tag;
    if (preg_match('#/plugins/(elementor|elementor-pro|jeg-elementor-kit|elementskit-lite)/#', $src)) return '';
    return $tag;
}, 10, 3);

/* Card art for posts without a featured image: one of the site's carton mockups, picked by post ID so it stays stable */
function gtp_card_fallback() {
    $set = [
        ['aqua-veda-packaged-drinking-water-carton', '#0e9fd8'], ['hotel-water-carton', '#0b5148'], ['wedding-water-carton', '#e8359b'],
        ['restaurant-water-carton', '#7a1209'], ['cafe-water-carton', '#efb90f'], ['corporate-water-carton', '#1b62e4'],
        ['run-water-carton', '#1bb1ad'], ['private-label-water-carton', '#2f7a35'], ['nice-water-natural-mineral-water-carton', '#1b62e4'],
        ['masala-carton', '#b8261a'],
    ];
    $pick = $set[get_the_ID() % count($set)];
    $src = '/assets/img/cartons/m/' . $pick[0] . '.webp';
    if (!file_exists(ABSPATH . ltrim($src, '/'))) $src = '/assets/img/cartons/' . $pick[0] . '.webp';
    return ['src' => $src, 'c' => $pick[1]];
}

/* Sidebar and in-article CTA matched to what the post is about */
function gtp_post_cta() {
    return apply_filters('gtp_post_cta', gtp_post_cta_base());
}
function gtp_post_cta_base() {
    // Water is the main business: other products only when the title is about them and not about water
    $txt = strtolower(get_the_title());
    $img = fn($f) => '/assets/img/cartons/' . $f . '.webp';
    $sets = [
        'dairy' => ['/(milk|dairy|cream|curd|yogurt)/', ['topic' => 'milk cartons', 'eye' => 'For dairy brands', 'h' => 'Pack your milk in <em>gable top</em> cartons', 'points' => ['300 ml to 1 litre', 'Up to 14 days shelf life chilled', 'Printed on all four sides'], 'img' => $img('milk-gable-top-carton'), 'c' => '#1b62e4']],
        'oil'   => ['/(edible oil|mustard oil|cooking oil|sunflower|sesame oil|coconut oil)/', ['topic' => 'edible oil cartons', 'eye' => 'For oil brands', 'h' => 'Edible oil in <em>light-proof</em> cartons', 'points' => ['Up to 1 litre', 'Keeps out light and air', 'Lighter than tins and PET'], 'img' => $img('mustard-oil-gable-top-carton'), 'c' => '#efb90f']],
        'soap'  => ['/(soap|detergent|hand ?wash|shampoo|dishwash)/', ['topic' => 'liquid soap cartons', 'eye' => 'For home care brands', 'h' => 'Liquid soap in <em>paper</em> cartons', 'points' => ['Refill packs that cut plastic', 'Co-packing in Haryana', 'Your brand on four sides'], 'img' => $img('frosh-liquid-soap-carton'), 'c' => '#e8359b']],
        'wedding' => ['/(wedding|shaadi|marriage)/', ['topic' => 'wedding water', 'eye' => 'For weddings', 'h' => 'Water with <em>your names</em> on it', 'points' => ['Names, monogram and date', '250 to 500 ml', 'Delivered to your venue city'], 'img' => $img('wedding-water-carton'), 'c' => '#e8359b']],
        'hotel' => ['/(hotel|resort|restaurant|cafe|caf\x{e9})/u', ['topic' => 'branded water for my business', 'eye' => 'For hotels and restaurants', 'h' => 'Your logo on <em>every</em> table', 'points' => ['Mineral, drinking or alkaline water', 'Design, filling and delivery done for you', 'First delivery in 3 to 5 weeks'], 'img' => $img('hotel-water-carton'), 'c' => '#0e9fd8']],
    ];
    $water = preg_match('/(water|bottle|mineral|alkaline|hydration)/', $txt);
    foreach (['wedding', 'hotel'] as $k) if (preg_match($sets[$k][0], $txt)) return $sets[$k][1];
    // Dairy is no longer offered (Dec 2026): dairy posts get the default water card
    if (!$water) foreach (['oil', 'soap'] as $k) if (preg_match($sets[$k][0], $txt)) return $sets[$k][1];
    return ['topic' => 'white label water', 'eye' => 'White label water', 'h' => 'Launch your <em>own</em> water brand', 'points' => ['No plant, no bottling line', 'Your design on all four sides', 'First delivery in 3 to 5 weeks'], 'img' => $img('private-label-water-carton'), 'c' => '#2f7a35'];
}

/* One CTA band inside the article, before its third section heading (or after the 6th paragraph) */
function gtp_inline_cta($html, $cta) {
    $box = '<aside class="binline" style="--c:' . esc_attr($cta['c']) . '"><div><p class="mono">' . esc_html($cta['eye']) . '</p><p class="binline__h">' . $cta['h'] . '</p></div>'
         . '<a class="btn" href="/get-a-quote/" data-cta="blog-inline"><span>Get a quote</span></a></aside>';
    $n = 0;
    $out = preg_replace_callback('/<h2\b/i', function ($m) use (&$n, $box) { $n++; return $n === 3 ? $box . $m[0] : $m[0]; }, $html);
    if ($n >= 3) return $out;
    $n = 0;
    return preg_replace_callback('/<\/p>/i', function ($m) use (&$n, $box) { $n++; return $n === 6 ? $m[0] . $box : $m[0]; }, $html);
}

add_action('wp_enqueue_scripts', function () {
    if (!is_singular('post')) return;
    $file = get_stylesheet_directory() . '/js/article.js';
    wp_enqueue_script('gtp-article', get_stylesheet_directory_uri() . '/js/article.js', [], file_exists($file) ? filemtime($file) : null, ['in_footer' => true, 'strategy' => 'defer']);
}, 30);

/*
 * Quick wins from the growth plan: posts with many impressions and a weak click-through rate get a sharper
 * title and description. Done here so the change is in git and needs no edit in Rank Math. Keyed by slug.
 */
function gtp_seo_override() {
    if (!is_singular('post')) return null;
    $o = [
        'what-is-a-gable-top-carton' => [
            // 22 Dec 2026: adds "meaning" and "layers" (Search Console: "gable top meaning", "gable top carton layers structure")
            'title' => 'What Is a Gable Top Carton? Meaning, Layers & Uses | Gable Top Pak',
            'desc'  => 'What is a gable top carton? Its meaning, the layers it is made of, how it is filled, how it compares with PET and Tetra Pak, and the sizes available.',
        ],
        // 22 Dec 2026: rewritten article; main keyword "gable top vs tetra pak" (position 1.8)
        'what-is-the-difference-between-gable-top-and-tetra-pak' => [
            'title' => 'Gable Top vs Tetra Pak: Key Differences Explained | Gable Top Pak',
            'desc'  => 'Gable top vs Tetra Pak: how the two cartons differ in shape, layers, filling, shelf life, recycling and print area, and which one suits your product.',
        ],
        'water-in-a-sustainable-box-the-future-of-eco-friendly-hydration' => [
            'title' => 'Water in a Box: Eco-Friendly Paper Carton Water | Gable Top Pak',
            'desc'  => 'Water in a sustainable box: how paper cartons replace plastic bottles, what they are made of, and how to launch boxed water under your own brand.',
        ],
        // 19 Dec 2026: position 4 for "is paper-packaged water safe to drink" (231 impressions / 90 days, 0 clicks)
        'is-water-in-paper-carton-safe-to-drink' => [
            'title' => 'Is Paper-Packaged Water Safe to Drink? | Gable Top Pak',
            'desc'  => 'Is water in a paper carton safe to drink? What the carton layers are made of, how they keep water clean, and what brands and buyers should check.',
        ],
        // 19 Dec 2026: position 4 for "aseptic cartons" (1,109 impressions / 90 days, 1 click). Old description promised aseptic benefits we do not sell
        'aseptic-tetra-pak-vs-non-aseptic-gable-top-choosing-the-right-carton-for-your-needs' => [
            'title' => 'Aseptic Cartons vs Non-Aseptic Gable Top: Which to Choose? | Gable Top Pak',
            'desc'  => 'Aseptic vs non-aseptic cartons explained: how each is filled, the products each suits, and how to choose the right carton for your drink or brand.',
        ],
        // 22 Dec 2026: rewritten articles, titles unchanged. The old descriptions promised dairy and a microplastics benefit
        'gable-top-carton-manufacturers-in-india-the-future-of-sustainable-packaging-solutions' => [
            'desc'  => 'Gable top carton manufacturers in India: what they do, how to compare them, and what to check on minimum order, printing and filling before you choose.',
        ],
        'reducing-microplastics-why-gable-top-cartons-are-better-than-plastic-water-bottles' => [
            'desc'  => 'Is carton water free from microplastics? See what a lab study found in cartons, PET and glass bottles, and how to reduce microplastics in your water.',
        ],
        // 1 Jan 2027: new article, main keyword "how to start a water bottle business" (880)
        'how-to-start-a-water-bottle-business-in-india-without-a-plant' => [
            'title' => 'How to Start a Water Bottle Business in India Without a Plant',
            'desc'  => 'Start a water bottle business in India without building a plant. Compare the routes, licences, costs to plan for and the steps to your first order.',
        ],
    ];
    return $o[get_post_field('post_name', get_queried_object_id())] ?? null;
}
foreach (['rank_math/frontend/title', 'rank_math/opengraph/facebook/og_title', 'rank_math/opengraph/twitter/title', 'pre_get_document_title'] as $hook) {
    add_filter($hook, function ($v) { $o = gtp_seo_override(); return $o['title'] ?? $v; }, 99);
}
foreach (['rank_math/frontend/description', 'rank_math/opengraph/facebook/og_description', 'rank_math/opengraph/twitter/description'] as $hook) {
    add_filter($hook, function ($v) { $o = gtp_seo_override(); return $o['desc'] ?? $v; }, 99);
}

/*
 * "Updated" date beside the publish date, only for articles whose text was really rewritten. Small wording fixes do not count.
 * Add a post here when it is rewritten: post ID => date.
 */
function gtp_rewritten_on() {
    $d = array_fill_keys([3896, 5182, 5238, 5574, 5757, 6441, 6443, 6475, 6603, 6624, 6642], '2026-12-22') + [5522 => '2026-12-25'];
    return $d[get_the_ID()] ?? '';
}

/*
 * Growth plan linking rule: every post links to the white label hub and to one service page that fits it.
 * Added after the article text (city posts already carry their own block with the hub link).
 */
function gtp_post_service() {
    $t = strtolower(get_the_title());
    $map = [
        '/(wedding|shaadi|marriage)/' => ['/white-label-carton-water-for-weddings/', 'Wedding water bottles'],
        '/(hotel|resort)/' => ['/white-label-carton-water-for-hotels/', 'Custom water bottles for hotels'],
        '/(restaurant)/' => ['/white-label-carton-water-for-restaurants/', 'Branded water for restaurants'],
        '/(cafe|caf\x{e9}|coffee)/u' => ['/white-label-carton-water-for-cafes/', 'Branded water for cafes'],
        '/(corporate|office|gift)/' => ['/white-label-carton-water-for-corporate/', 'Company logo water bottles'],
        '/(event|marathon|festival|concert)/' => ['/white-label-carton-water-for-events/', 'Event water bottles'],
        '/(free water|advertis)/' => ['/free-water-campaign/', 'Free water advertising'],
        '/(private label|own brand|own water brand|oem)/' => ['/private-label-water/', 'Private label water manufacturer'],
        '/(sustainab|eco|plastic|biodegrad|recycl|green)/' => ['/sustainability/', 'Sustainable water packaging'],
    ];
    $water = preg_match('/(water|bottle|mineral|alkaline|hydration)/', $t);
    if (!$water) {
        if (preg_match('/(oil)/', $t)) return ['/edible-oil-in-gabletop-pak/', 'Edible oil carton packaging'];
        if (preg_match('/(soap|detergent|shampoo)/', $t)) return ['/liquid-soap-packaging-solutions/', 'Liquid soap packaging'];
    }
    foreach ($map as $re => $s) if (preg_match($re, $t)) return $s;
    return ['/water-in-gabletop-pak/', 'Water in gable top cartons'];
}
add_filter('the_content', function ($content) {
    if (!is_singular('post') || !in_the_loop() || !is_main_query() || gtp_city_post()) return $content;
    [$url, $label] = gtp_post_service();
    return $content . '<aside class="bnext" aria-label="Our services"><p class="mono">Put this into practice</p><ul>'
        . '<li><a href="' . esc_url($url) . '">' . esc_html($label) . '</a></li>'
        . '<li><a href="/white-label-carton-water/">White label water bottle manufacturer</a></li>'
        . '</ul></aside>';
}, 25);

/* City posts get a city-specific sidebar card */
add_filter('gtp_post_cta', function ($cta) {
    $c = gtp_city_post();
    if (!$c) return $cta;
    return ['topic' => 'branded water in ' . $c['city'], 'eye' => 'Supply / ' . $c['city'], 'h' => 'Your water brand <em>in ' . esc_html($c['city']) . '</em>',
        'points' => ['Mineral, drinking or alkaline water', 'Your design on all four sides', 'First delivery in 3 to 5 weeks'],
        'img' => '/assets/img/cartons/private-label-water-carton.webp', 'c' => '#0e9fd8'];
});

/*
 * Sitemap hygiene (18 Dec 2026): keep redirected, retired and form URLs out of the Rank Math sitemaps.
 * Paths come from the `Redirect 301` lines in the site's .htaccess plus redirects set elsewhere
 * (Rank Math redirections) that Google reported as "Redirects" in the sitemap.
 */
function gtp_sitemap_skip_paths() {
    static $paths = null;
    if ($paths !== null) return $paths;
    $paths = [
        '/advantages-of-using-gable-top-pak-for-liquid-soap-packaging/',
        '/gable-top-carton-supplier-middle-east-for-export-ready-packaging-needs/',
        '/grow-your-brand-with-sustainable-white-label-water-bottle-solutions/',
        '/benefits-of-choosing-paper-water-bottle-manufacturers-in-india/',
        '/packaging-solution/',
        '/thank-you/',
    ];
    $ht = ABSPATH . '.htaccess';
    if (is_readable($ht)) {
        foreach (file($ht) as $line) {
            if (preg_match('#^\s*Redirect\s+30[18]\s+(/\S*)#i', $line, $m)) $paths[] = $m[1];
        }
    }
    $paths = array_flip(array_map(function ($p) { return trailingslashit(strtolower($p)); }, $paths));
    return $paths;
}
/* 19 Dec 2026: Rank Math served a cached sitemap from before 1.0.9 (still listed a post drafted on 18 Dec and every
   redirected URL), so the filters below never reached Google. Build the sitemaps fresh on each request instead
   (about 140 URLs, cheap); LiteSpeed still caches the response. */
add_filter('rank_math/sitemap/enable_caching', '__return_false');
add_filter('rank_math/sitemap/entry', function ($url, $type, $object) {
    if (empty($url['loc'])) return $url;
    $path = trailingslashit(strtolower((string) wp_parse_url($url['loc'], PHP_URL_PATH)));
    return isset(gtp_sitemap_skip_paths()[$path]) ? false : $url;
}, 10, 3);
add_filter('rank_math/sitemap/exclude_post_type', function ($exclude, $type) {
    return in_array($type, ['metform-form', 'e-landing-page', 'elementor_library'], true) ? true : $exclude;
}, 10, 2);

/*
 * Related posts (19 Dec 2026): score published posts by shared topic words in the title, never suggest
 * off-offer (dairy/milk/juice) or redirected posts. Cached for 12 hours per post.
 */
function gtp_topic_words($title) {
    $t = strtolower($title);
    $topics = [
        'oil' => '/\b(edible oil|oil)\b/', 'soap' => '/(soap|detergent|hand ?wash)/', 'wedding' => '/(wedding|shaadi|marriage)/',
        'hotel' => '/(hotel|resort|restaurant|cafe)/', 'corporate' => '/(corporate|office|company)/', 'event' => '/(event|marathon|festival)/',
        'free' => '/(free water|advertis)/', 'label' => '/(white label|private label|own brand|custom|branding)/',
        'paper' => '/(paper bottle|paper water|paper carton)/', 'box' => '/(water in a box|boxed water|sustainable box)/',
        'mineral' => '/(mineral|alkaline)/', 'cap' => '/(closure|\bcaps?\b)/', 'gable' => '/(gable ?top|gabletop)/', 'eco' => '/(sustainab|eco|plastic|green)/',
        'water' => '/(water|hydration)/', 'kerala' => '/kerala/', 'delhi' => '/(delhi|dwarka|ncr|noida|gurgaon|gurugram)/',
        'bengaluru' => '/(bengaluru|bangalore|karnataka)/', 'mumbai' => '/(mumbai|pune|maharashtra)/', 'hyderabad' => '/(hyderabad|telangana)/',
        'chennai' => '/(chennai|tamil|coimbatore)/', 'uae' => '/(uae|dubai|ajman|middle east)/',
    ];
    $w = [];
    foreach ($topics as $k => $re) if (preg_match($re, $t)) $w[$k] = true;
    return $w;
}
function gtp_related_posts($id, $n = 3) {
    $key = 'gtp_rel_' . $id;
    $cached = get_transient($key);
    if (is_array($cached)) return $cached;
    $mine = gtp_topic_words(get_the_title($id));
    // Dairy/juice posts (no longer offered) point readers to the water posts
    if (preg_match('/(milk|dairy|juice)/i', get_the_title($id))) $mine += ['water' => true, 'paper' => true, 'gable' => true];
    $weights = ['water' => 1, 'gable' => 1, 'eco' => 1, 'paper' => 2, 'box' => 2, 'label' => 2, 'mineral' => 2];
    $skip = function_exists('gtp_sitemap_skip_paths') ? gtp_sitemap_skip_paths() : [];
    $all = get_posts(['post_type' => 'post', 'post_status' => 'publish', 'numberposts' => 300, 'post__not_in' => [$id], 'fields' => 'ids', 'no_found_rows' => true]);
    $scored = [];
    foreach ($all as $i => $pid) {
        $title = get_the_title($pid);
        if (preg_match('/(milk|dairy|juice)/i', $title)) continue;
        $path = trailingslashit(strtolower((string) wp_parse_url(get_permalink($pid), PHP_URL_PATH)));
        if (isset($skip[$path])) continue;
        $score = 0;
        foreach (gtp_topic_words($title) as $k => $_) if (isset($mine[$k])) $score += $weights[$k] ?? 3;
        $scored[$pid] = $score * 1000 - $i; // ties: newest first
    }
    arsort($scored);
    $ids = array_slice(array_keys($scored), 0, $n);
    set_transient($key, $ids, 12 * HOUR_IN_SECONDS);
    return $ids;
}

/*
 * 22 Dec 2026: strip the made-up "4.9 from 9,074 reviews" rating.
 * A code snippet stored in the database (not this theme) prints a Product +
 * AggregateRating JSON-LD block in wp_head on every post and the 404 page.
 * There are no real reviews behind it, so any JSON-LD block that carries
 * aggregateRating is removed from the head output. Owner's rule: rating markup
 * only from real, citable reviews.
 */
add_action('wp_head', function () { ob_start(); }, -10000);
add_action('wp_head', function () {
	$head = ob_get_clean();
	$clean = preg_replace(
		'#<script[^>]*application/ld\+json[^>]*>(?:(?!</script>).)*?aggregateRating(?:(?!</script>).)*?</script>#is',
		'',
		$head
	);
	echo $clean === null ? $head : $clean; // a regex error must never blank the head
}, 10000);
