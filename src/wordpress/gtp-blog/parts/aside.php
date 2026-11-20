<?php
/* Article sidebar: contents, a CTA matched to the post's topic, and proof. Sticky on wide screens, hidden below 1100 px
   (phones already have the fixed Get a quote / WhatsApp bar). */
$cta = $args['cta'];
$wa = 'https://wa.me/919311105047?text=' . rawurlencode('Hi Gable Top Pak, I read "' . get_the_title() . '" and want to know more about ' . $cta['topic'] . '.');
?>
<aside class="baside" aria-label="On this page and get a quote">
  <div class="baside__in">
    <nav class="btoc" data-toc hidden>
      <p class="btoc__h mono">On this page</p>
      <ol class="btoc__list"></ol>
      <span class="btoc__bar" aria-hidden="true"><i data-read-bar></i></span>
    </nav>
    <div class="bside" style="--c:<?php echo esc_attr($cta['c']); ?>">
      <img class="bside__img" src="<?php echo esc_url($cta['img']); ?>" alt="" width="480" height="1077" loading="lazy">
      <p class="bside__eye mono"><?php echo esc_html($cta['eye']); ?></p>
      <p class="bside__h"><?php echo $cta['h']; ?></p>
      <ul class="bside__list">
        <?php foreach ($cta['points'] as $pt) : ?><li><?php echo esc_html($pt); ?></li><?php endforeach; ?>
      </ul>
      <a class="btn" href="/get-a-quote/" data-cta="blog-sidebar"><span>Get a quote</span></a>
      <a class="bside__wa" href="<?php echo esc_url($wa); ?>" rel="noopener" data-cta="blog-sidebar-whatsapp">Ask on WhatsApp</a>
    </div>
    <p class="bside__proof mono">Rated 4.9 from 9,074 reviews<br>India + UAE · 250 ml to 750 ml</p>
  </div>
</aside>
