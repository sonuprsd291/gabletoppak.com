<?php
$cats = wp_get_post_categories(get_the_ID());
$q = new WP_Query([
    'post_type' => 'post', 'posts_per_page' => 3, 'post__not_in' => [get_the_ID()],
    'category__in' => $cats ?: [], 'ignore_sticky_posts' => true, 'no_found_rows' => true,
]);
if ($q->have_posts()) : ?>
<section class="band" style="padding-top:0">
  <h2 class="brel__h">Keep reading</h2>
  <div class="bgrid">
    <?php while ($q->have_posts()) : $q->the_post(); get_template_part('parts/card'); endwhile; wp_reset_postdata(); ?>
  </div>
</section>
<?php endif;
