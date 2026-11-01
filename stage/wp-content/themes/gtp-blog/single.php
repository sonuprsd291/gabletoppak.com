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
      <span aria-hidden="true">/</span> <?php echo gtp_reading_time(); ?> min read
    </p>
  </section>
  <div class="after">
    <article <?php post_class('band bpost'); ?>>
      <?php if (has_post_thumbnail() && !$builder) : ?>
        <figure class="bpost__img"><?php the_post_thumbnail('large', ['loading' => 'eager', 'fetchpriority' => 'high']); ?></figure>
      <?php endif; ?>
      <div class="<?php echo $builder ? 'wpc wpc--builder' : 'wpc prose'; ?>">
        <?php the_content(); ?>
      </div>
    </article>
    <?php get_template_part('parts/cta'); ?>
    <?php get_template_part('parts/related'); ?>
  </div>
</main>
<?php get_template_part('parts/footer');
