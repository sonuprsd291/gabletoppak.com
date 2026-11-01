<article <?php post_class('bcard'); ?>>
  <a class="bcard__a" href="<?php the_permalink(); ?>">
    <?php if (has_post_thumbnail()) : ?>
      <span class="bcard__img"><?php the_post_thumbnail('medium_large', ['loading' => 'lazy']); ?></span>
    <?php endif; ?>
    <span class="bcard__meta mono"><?php echo esc_html(get_the_date('j M Y')); ?> / <?php echo gtp_reading_time(); ?> min</span>
    <h2 class="bcard__h"><?php the_title(); ?></h2>
    <p class="bcard__x"><?php echo esc_html(wp_strip_all_tags(get_the_excerpt())); ?></p>
  </a>
</article>
