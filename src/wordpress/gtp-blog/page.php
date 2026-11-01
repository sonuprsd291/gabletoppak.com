<?php
/* Any WordPress page the static site does not replace */
get_template_part('parts/head');
get_template_part('parts/header');
the_post();
$builder = get_post_meta(get_the_ID(), '_elementor_edit_mode', true) === 'builder';
?>
<main id="main">
  <?php if (!$builder) : /* Elementor pages bring their own title section */ ?>
  <section class="phero phero--paper bhero">
    <?php gtp_crumbs(); ?>
    <h1 class="bhero__h"><?php the_title(); ?></h1>
  </section>
  <?php else : ?>
  <div class="bhero bhero--slim"></div>
  <?php endif; ?>
  <div class="after">
    <article <?php post_class('band bpost'); ?>>
      <div class="<?php echo $builder ? 'wpc wpc--builder' : 'wpc prose'; ?>">
        <?php the_content(); ?>
      </div>
    </article>
    <?php get_template_part('parts/cta'); ?>
  </div>
</main>
<?php get_template_part('parts/footer');
