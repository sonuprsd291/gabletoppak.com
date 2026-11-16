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
