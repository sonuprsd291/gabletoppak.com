<?php
/**
 * Quote form on the static pages -> Gravity Forms -> EasyCRM.
 *
 * POST /wp-json/gtp/v1/lead with JSON from main.js. The entry goes through GFAPI::submit_form, so it shows under
 * Forms and every feed on the form runs as usual, including CRM Lead Sync. A failure answers with an error status
 * and the form then offers its pre-filled email and WhatsApp message, so no enquiry is lost.
 */
if (!defined('ABSPATH')) exit;

// Forms a page may send to, by the key in its data-gf attribute. Default: white-label.
const GTP_LEAD_FORMS = ['white-label' => 'White Labelling Lead Form', 'wedding' => 'Wedding Water Cartons LF'];
const GTP_LEAD_LIMIT_PER_HOUR = 20;

add_action('rest_api_init', function () {
    register_rest_route('gtp/v1', '/lead', [
        'methods'             => 'POST',
        'callback'            => 'gtp_lead_submit',
        'permission_callback' => '__return_true', // Public form. Checked inside: origin, honeypot, rate limit, fields.
    ]);
});

function gtp_lead_form($key) {
    if (!class_exists('GFAPI')) return null;
    $title = GTP_LEAD_FORMS[$key] ?? GTP_LEAD_FORMS['white-label'];
    foreach (GFAPI::get_forms(true) as $form) {
        if ($form['title'] === $title) return $form;
    }
    return null;
}

/**
 * Fills the form's fields by type and label, so a form can be edited in WordPress without touching this code.
 * Details the form has no field for go into its Message field, so nothing the visitor entered is lost.
 * To give a detail its own field (and CRM mapping), add a field labelled Company, Product, Size, Volume, Brand or Service.
 */
function gtp_lead_input($form, $values) {
    $input = [];
    $labels = [
        'company name' => 'Company', 'carton size' => 'Size', 'sizes' => 'Size', 'monthly volume' => 'Volume', 'brand name' => 'Brand',
        'which size are you interested in?' => 'Size', 'approximate quantity required?' => 'Quantity',
        'do you need custom printing with your wedding design?' => 'Printing', 'delivery location' => 'Location', 'when is the wedding?' => 'Date',
        'service they need' => 'Service', 'service you need' => 'Service', 'which service do you need?' => 'Service', // CRM automations read this field
        'business type' => 'Business type', 'type of business' => 'Business type', 'water type' => 'Water',
    ];
    $used = [];
    $message_field = 0;
    foreach ($form['fields'] as $field) {
        $label = strtolower(trim((string) $field->label));
        if ($field->type === 'name') {
            $parts = explode(' ', $values['Name'], 2);
            $input['input_' . $field->id . '_3'] = $parts[0];
            $input['input_' . $field->id . '_6'] = $parts[1] ?? '';
            continue;
        }
        if ($field->type === 'email' || $field->type === 'phone') {
            $input['input_' . $field->id] = $field->type === 'email' ? $values['Email'] : $values['Phone'];
            continue;
        }
        if ($label === 'message' || $label === 'any special requirements?') {
            $message_field = $field->id;
            continue;
        }
        $key = $labels[$label] ?? ucfirst($label);
        if (isset($values[$key])) {
            $input['input_' . $field->id] = $values[$key];
            $used[$key] = true;
        }
    }
    if ($message_field) {
        $lines = [];
        // The wedding form asks its own questions, so the page's fixed product and service add nothing there.
        $skip = empty($used['Location']) ? [] : ['Product', 'Service'];
        // Quantity and Volume hold the same answer, so a form with a Quantity field does not repeat it.
        if (!empty($used['Quantity'])) $skip[] = 'Volume';
        foreach (array_diff(['Company', 'Product', 'Size', 'Quantity', 'Printing', 'Location', 'Date', 'Volume', 'Brand', 'Service', 'For', 'Business type', 'Water', 'Sales channels'], $skip) as $key) {
            if (empty($used[$key]) && ($values[$key] ?? '') !== '') $lines[] = $key . ': ' . $values[$key];
        }
        if ($values['Message'] !== '') $lines[] = $values['Message'];
        $input['input_' . $message_field] = implode(' | ', $lines);
    }
    return $input;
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

    $form = gtp_lead_form($text('form'));
    if (!$form) return new WP_REST_Response(['ok' => false, 'error' => 'form'], 503);

    $path = wp_parse_url($text('page'), PHP_URL_PATH);
    $page = home_url(is_string($path) && $path !== '' ? $path : '/');
    $size = $text('size');

    $input = gtp_lead_input($form, [
        'Name'    => $text('name'),
        'Company' => $text('company'),
        'Email'   => $text('email'),
        'Phone'   => $text('phone'),
        'Product' => $text('product'),
        'Size'    => $size !== '' && !preg_match('/ml$/i', $size) ? $size . ' ml' : $size,
        'Volume'  => $text('volume'),
        'Brand'   => $text('brand'),
        'Service' => $text('service'),
        'Message' => $text('message'),
        'Quantity' => $text('quantity') !== '' ? $text('quantity') : $text('volume'),
        'Printing' => $text('printing'),
        'Location' => $text('location'),
        'Date'    => $text('date'),
        'For'     => $text('use'),       // white label form: wedding, hotel, event...
        'Business type' => $text('business'), // contract manufacturing form (minimum order depends on it)
        'Water'   => $text('water'),
        'Sales channels' => $text('channels'),
        'Page'    => $page,
    ]);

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

    $result = GFAPI::submit_form($form['id'], $input);

    remove_filter('gform_entry_post_save', $set_source, 1);
    remove_filter('crm_lead_sync_payload', $set_payload);

    if (is_wp_error($result)) return new WP_REST_Response(['ok' => false, 'error' => 'submit'], 500);
    if (empty($result['is_valid'])) {
        return new WP_REST_Response(['ok' => false, 'error' => 'fields', 'fields' => array_keys((array) ($result['validation_messages'] ?? []))], 422);
    }
    return new WP_REST_Response(['ok' => true], 200);
}
