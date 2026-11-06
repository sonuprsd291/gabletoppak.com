<?php
/**
 * Quote form on the static pages -> Gravity Forms -> EasyCRM.
 *
 * POST /wp-json/gtp/v1/lead with JSON from main.js. The entry goes through GFAPI::submit_form, so it shows under
 * Forms and every feed on the form runs as usual, including CRM Lead Sync. A failure answers with an error status
 * and the form then offers its pre-filled email and WhatsApp message, so no enquiry is lost.
 */
if (!defined('ABSPATH')) exit;

const GTP_LEAD_FORM_TITLE = 'Quote Request';
const GTP_LEAD_LIMIT_PER_HOUR = 20;

add_action('rest_api_init', function () {
    register_rest_route('gtp/v1', '/lead', [
        'methods'             => 'POST',
        'callback'            => 'gtp_lead_submit',
        'permission_callback' => '__return_true', // Public form. Checked inside: origin, honeypot, rate limit, fields.
    ]);
});

function gtp_lead_form_id() {
    if (!class_exists('GFAPI')) return 0;
    foreach (GFAPI::get_forms(true) as $form) {
        if ($form['title'] === GTP_LEAD_FORM_TITLE) return (int) $form['id'];
    }
    return 0;
}

function gtp_lead_rate_limited() {
    $forwarded = explode(',', (string) ($_SERVER['HTTP_X_FORWARDED_FOR'] ?? ''))[0];
    $ip  = trim($forwarded) ?: (string) ($_SERVER['REMOTE_ADDR'] ?? '');
    $key = 'gtp_lead_' . md5($ip);
    $n   = (int) get_transient($key);
    if ($n >= GTP_LEAD_LIMIT_PER_HOUR) return true;
    set_transient($key, $n + 1, HOUR_IN_SECONDS);
    return false;
}

function gtp_lead_submit(WP_REST_Request $request) {
    $origin = (string) $request->get_header('origin');
    if ($origin !== '' && wp_parse_url($origin, PHP_URL_HOST) !== wp_parse_url(home_url(), PHP_URL_HOST)) {
        return new WP_REST_Response(['ok' => false, 'error' => 'origin'], 403);
    }

    $data = $request->get_json_params();
    if (!is_array($data)) return new WP_REST_Response(['ok' => false, 'error' => 'invalid'], 400);
    $text = function ($key) use ($data) {
        return isset($data[$key]) && is_scalar($data[$key]) ? sanitize_textarea_field((string) $data[$key]) : '';
    };

    // Honeypot: answer as if it worked, so a bot learns nothing.
    if ($text('website') !== '') return new WP_REST_Response(['ok' => true], 200);
    if (gtp_lead_rate_limited()) return new WP_REST_Response(['ok' => false, 'error' => 'limit'], 429);

    $form_id = gtp_lead_form_id();
    if (!$form_id) return new WP_REST_Response(['ok' => false, 'error' => 'form'], 503);

    $path = wp_parse_url($text('page'), PHP_URL_PATH);
    $page = home_url(is_string($path) && $path !== '' ? $path : '/');
    $size = $text('size');

    // Field IDs match ops/gravity-forms-quote-request.json.
    $input = [
        'input_1'  => $text('name'),
        'input_2'  => $text('company'),
        'input_3'  => $text('email'),
        'input_4'  => $text('phone'),
        'input_5'  => $text('product'),
        'input_6'  => $size !== '' ? $size . ' ml' : '',
        'input_7'  => $text('volume'),
        'input_8'  => $text('brand'),
        'input_9'  => $text('service'),
        'input_10' => $text('message'),
        'input_11' => $page,
    ];

    // The entry should record the page the visitor was on, not this endpoint. Runs before the feeds (priority 10).
    $set_source = function ($entry) use ($page) {
        GFAPI::update_entry_property($entry['id'], 'source_url', $page);
        $entry['source_url'] = $page;
        return $entry;
    };
    // Same event ID as the browser's Meta Pixel event, so Meta counts the lead once.
    $event_id = $text('event_id');
    $set_payload = function ($payload) use ($event_id) {
        if ($event_id !== '') $payload['event_id'] = $event_id;
        return $payload;
    };
    add_filter('gform_entry_post_save', $set_source, 1);
    add_filter('crm_lead_sync_payload', $set_payload);

    $result = GFAPI::submit_form($form_id, $input);

    remove_filter('gform_entry_post_save', $set_source, 1);
    remove_filter('crm_lead_sync_payload', $set_payload);

    if (is_wp_error($result)) return new WP_REST_Response(['ok' => false, 'error' => 'submit'], 500);
    if (empty($result['is_valid'])) {
        return new WP_REST_Response(['ok' => false, 'error' => 'fields', 'fields' => array_keys((array) ($result['validation_messages'] ?? []))], 422);
    }
    return new WP_REST_Response(['ok' => true], 200);
}
