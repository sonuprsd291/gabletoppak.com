<?php
// Exit if accessed directly
if ( ! defined( 'ABSPATH' ) ) {
   exit();
}

$elementorForms_gs_tools_service = new GSC_Elementor_Init();

?>
<div class="system-statuswc">
  <div class="info-container">
    <h2 class="systemifo">
      <?php esc_html_e( 'System Info', 'gsheetconnector-for-elementor-forms' ); ?>
    </h2>

    <button onclick="copySystemInfo()" class="copy">
      <?php esc_html_e( 'Copy System Info to Clipboard', 'gsheetconnector-for-elementor-forms' ); ?>
    </button>

    <?php
    // Display sanitized system info output
    echo wp_kses_post( $elementorForms_gs_tools_service->get_eleforms_system_info() );
    ?>
  </div>
</div>

<div class="system-Error">
  <div class="error-container">
    <h2 class="systemerror">
      <?php esc_html_e( 'Error Log', 'gsheetconnector-for-elementor-forms' ); ?>
    </h2>

    <p>
      <?php
      printf(
        /* translators: %s is the URL to the WP debug log guide */
        esc_html__(
          'If you have %1$s enabled, errors are stored in a log file. Here you can find the last 100 lines in reversed order so that you or the GSheetConnector support team can view it easily. The file cannot be edited here.',
          'gsheetconnector-for-elementor-forms'
        ),
        '<a href="https://www.gsheetconnector.com/how-to-enable-debugging-in-wordpress" target="_blank" rel="noopener noreferrer">WP_DEBUG_LOG</a>'
      );
      ?>
    </p>

    <button onclick="copyErrorLog()" class="copy">
      <?php esc_html_e( 'Copy Error Log to Clipboard', 'gsheetconnector-for-elementor-forms' ); ?>
    </button>

    <button class="clear-content-logs-elemnt">
      <?php esc_html_e( 'Clear', 'gsheetconnector-for-elementor-forms' ); ?>
    </button>

    <span class="clear-loading-sign-logs-elemnt">&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;</span>
    <div class="clear-content-logs-msg-elemnt"></div>

    <input
      type="hidden"
      name="gs-ajax-nonce-ele"
      id="gs-ajax-nonce-ele"
      value="<?php echo esc_attr( wp_create_nonce( 'gs-ajax-nonce-ele' ) ); ?>"
    />

    <div class="copy-message" style="display: none;">
      <?php esc_html_e( 'Copied', 'gsheetconnector-for-elementor-forms' ); ?>
    </div>

    <?php
    // Display sanitized error log output
    echo wp_kses_post( $elementorForms_gs_tools_service->display_error_log() );
    ?>
  </div>
</div>

<script>
  jQuery(document).ready(function ($) {
    window.copySystemInfo = function () {
        const $container = $('.info-container');
        const $elements = $container.find('.info-content h3, .info-content td');
        let systemInfoText = '';
        let currentRow = '';

        $elements.each(function () {
            const $el = $(this);
            const tagName = $el.prop('tagName').toLowerCase();

            if ($el.text().trim()) {
                if (tagName === 'h3') {
                    if (currentRow !== '') {
                        systemInfoText += currentRow.trim() + '\n\n';
                    }
                    systemInfoText += `**${$el.text().trim()}**\n\n`;
                    currentRow = '';
                } else if (tagName === 'td') {
                    const $labelEl = $el.prev('td');
                    if ($labelEl.length && $labelEl.text().trim()) {
                        const label = $labelEl.text().trim();
                        currentRow += `${label}: ${$el.text().trim()}\n`;
                    }
                }
            }
        });

        systemInfoText += currentRow.trim();

        navigator.clipboard.writeText(systemInfoText.trim()).then(function () {
            const $msg = $('<div class="copy-success-message">System info copied!</div>');
            $('body').append($msg);
            setTimeout(() => $msg.remove(), 3000);
        }).catch(function (err) {
            console.error('Unable to copy system info:', err);
        });
    };

    window.copyErrorLog = function () {
        const $textarea = $('.errorlog');
        const $copyMessage = $('.copy-message');

        if ($textarea.length && $copyMessage.length) {
            $textarea.select();
            try {
                document.execCommand('copy');
                $copyMessage.show();
                setTimeout(() => $copyMessage.hide(), 3000);
            } catch (err) {
                console.error('Unable to copy error log:', err);
                alert('Error log copy failed. Please copy it manually.');
            }
            $textarea.blur();
        } else {
            alert('Error log textarea or copy message not found.');
        }
    };

    // Bind clear button
    $('.wcgsc-clear-content-logs').on('click', function (e) {
        e.preventDefault();
        $('.errorlog').val('');
    });
});

</script>