<?php
/* Blog post */
get_template_part('parts/head');
get_template_part('parts/header');
the_post();
$builder = get_post_meta(get_the_ID(), '_elementor_edit_mode', true) === 'builder';
?>
<main id="main">
  <section class="phero phero--paper bhero">
    <?php gtp_crumbs(); ?>
    <h1 class="bhero__h"><?php the_title(); ?></h1>
    <p class="bhero__meta mono">
      <time datetime="<?php echo esc_attr(get_the_date('c')); ?>"><?php echo esc_html(get_the_date('j M Y')); ?></time>
      <?php if ($up = gtp_rewritten_on()) : ?><span aria-hidden="true">/</span> Updated <time datetime="<?php echo esc_attr($up); ?>"><?php echo esc_html(date('j M Y', strtotime($up))); ?></time>
      <?php endif; ?>
      <span aria-hidden="true">/</span> <?php echo gtp_reading_time(); ?> min read
      <span aria-hidden="true">/</span> By the Gable Top Pak team
    </p>
  </section>
  <div class="after">
    <article <?php post_class('band bpost'); ?>>
      <?php if (has_post_thumbnail() && !$builder) : ?>
        <figure class="bpost__img"><?php the_post_thumbnail('large', ['loading' => 'eager', 'fetchpriority' => 'high']); ?></figure>
      <?php endif; ?>
      <?php if ($builder) : ?>
        <div class="wpc wpc--builder"><?php the_content(); ?></div>
      <?php else : $cta = gtp_post_cta(); ?>
        <div class="bpost__grid">
          <div class="wpc prose" data-toc-src><?php echo gtp_inline_cta(apply_filters('the_content', get_the_content()), $cta); ?></div>
          <?php get_template_part('parts/aside', null, ['cta' => $cta]); ?>
        </div>
        <?php get_template_part('parts/author'); ?>
      <?php endif; ?>
    </article>
    <?php get_template_part('parts/cta'); ?>
    <?php get_template_part('parts/related'); ?>
  </div>
</main>
<?php get_template_part('parts/footer');
