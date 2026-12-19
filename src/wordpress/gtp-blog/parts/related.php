<?php
/* "Keep reading": three posts on the same topic as this one (19 Dec 2026). Previously the three newest posts,
   so every article linked to the same dairy/juice posts. Dairy, milk and juice posts are no longer offered and
   are never suggested; redirected URLs are skipped too. */
$ids = gtp_related_posts(get_the_ID());
if ($ids) :
    $q = new WP_Query(['post_type' => 'post', 'post__in' => $ids, 'orderby' => 'post__in', 'ignore_sticky_posts' => true, 'no_found_rows' => true]); ?>
<section class="band" style="padding-top:0">
  <h2 class="brel__h">Keep reading</h2>
  <div class="bgrid">
    <?php while ($q->have_posts()) : $q->the_post(); get_template_part('parts/card'); endwhile; wp_reset_postdata(); ?>
  </div>
</section>
<?php endif;
