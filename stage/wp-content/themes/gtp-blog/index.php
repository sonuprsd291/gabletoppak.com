<?php
/* Blog index, categories, tags, search */
get_template_part('parts/head');
get_template_part('parts/header');
if (is_search())      { $title = 'Search: ' . get_search_query(); $lede = ''; }
elseif (is_archive()) { $title = wp_strip_all_tags(get_the_archive_title()); $lede = wp_strip_all_tags(get_the_archive_description()); }
else                  { $title = 'Blog'; $lede = 'Gable top cartons, white-label water and paper packaging: guides for brands, hotels and buyers.'; }
?>
<main id="main">
  <section class="phero phero--paper bhero">
    <?php gtp_crumbs(); ?>
    <h1 class="bhero__h"><?php echo esc_html($title); ?></h1>
    <?php if ($lede) : ?><p class="lede"><?php echo esc_html($lede); ?></p><?php endif; ?>
  </section>
  <div class="after">
    <section class="band" style="padding-top:0">
      <?php if (have_posts()) : ?>
        <div class="bgrid">
          <?php while (have_posts()) : the_post(); get_template_part('parts/card'); endwhile; ?>
        </div>
        <nav class="bpager mono" aria-label="Pages">
          <?php echo paginate_links(['prev_text' => 'Newer', 'next_text' => 'Older', 'mid_size' => 1]); ?>
        </nav>
      <?php else : ?>
        <p class="lede">Nothing here yet. <a class="link" href="/get-a-quote/">Ask us directly</a></p>
      <?php endif; ?>
    </section>
    <?php get_template_part('parts/cta'); ?>
  </div>
</main>
<?php get_template_part('parts/footer');
