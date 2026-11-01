<?php
/**
 * Theme bootstrap: setup, asset enqueueing, and cleanup.
 */

if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

define( 'GABLETOPPAK_THEME_DIR', get_template_directory() );
define( 'GABLETOPPAK_THEME_URI', get_template_directory_uri() );

/**
 * Theme support & nav menus.
 */
function gabletoppak_setup() {
	add_theme_support( 'title-tag' );
	add_theme_support( 'post-thumbnails' );
	add_theme_support( 'responsive-embeds' );
	add_theme_support( 'custom-logo' );
	add_theme_support(
		'html5',
		array( 'search-form', 'comment-form', 'comment-list', 'gallery', 'caption', 'style', 'script' )
	);
	add_theme_support( 'automatic-feed-links' );

	register_nav_menus(
		array(
			'primary' => __( 'Primary Menu', 'gabletoppak' ),
			'footer'  => __( 'Footer Menu', 'gabletoppak' ),
		)
	);
}
add_action( 'after_setup_theme', 'gabletoppak_setup' );

$GLOBALS['content_width'] = 1200;

/**
 * Enqueue the Vite-built bundle via its manifest, so hashed filenames stay
 * in sync with the compiled assets without touching this file per build.
 */
function gabletoppak_enqueue_assets() {
	$manifest_path = GABLETOPPAK_THEME_DIR . '/assets/dist/.vite/manifest.json';

	if ( ! file_exists( $manifest_path ) ) {
		if ( current_user_can( 'manage_options' ) ) {
			add_action(
				'wp_footer',
				function () {
					echo '<!-- gabletoppak-theme: run `npm run build` in wp-content/themes/gabletoppak-theme to generate assets -->';
				}
			);
		}
		return;
	}

	$manifest = json_decode( file_get_contents( $manifest_path ), true );
	$entry    = $manifest['src/js/main.js'] ?? null;

	if ( ! $entry ) {
		return;
	}

	foreach ( $entry['css'] ?? array() as $css_file ) {
		wp_enqueue_style(
			'gabletoppak-main',
			GABLETOPPAK_THEME_URI . '/assets/dist/' . $css_file,
			array(),
			null
		);
	}

	wp_enqueue_script(
		'gabletoppak-main',
		GABLETOPPAK_THEME_URI . '/assets/dist/' . $entry['file'],
		array(),
		null,
		array( 'in_footer' => true )
	);
}
add_action( 'wp_enqueue_scripts', 'gabletoppak_enqueue_assets' );

/**
 * The bundle is an ES module (Vite's default output format), so its
 * script tag needs type="module" rather than the default text/javascript.
 */
function gabletoppak_module_script_tag( $tag, $handle, $src ) {
	if ( 'gabletoppak-main' !== $handle ) {
		return $tag;
	}

	return '<script type="module" src="' . esc_url( $src ) . '"></script>' . "\n";
}
add_filter( 'script_loader_tag', 'gabletoppak_module_script_tag', 10, 3 );

/**
 * Performance cleanup: drop the emoji script/style and generator tag that
 * WordPress adds to every page but this theme doesn't use.
 */
function gabletoppak_disable_emojis() {
	remove_action( 'wp_head', 'print_emoji_detection_script', 7 );
	remove_action( 'wp_print_styles', 'print_emoji_styles' );
}
add_action( 'init', 'gabletoppak_disable_emojis' );
remove_action( 'wp_head', 'wp_generator' );
