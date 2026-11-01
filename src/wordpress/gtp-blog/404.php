<?php
get_template_part('parts/head');
get_template_part('parts/header');
?>
<main id="main">
  <section class="phero phero--paper bhero">
    <h1 class="bhero__h">Page not found</h1>
    <p class="lede">This page has moved or no longer exists.</p>
    <div class="hero__cta" style="display:flex;gap:12px;flex-wrap:wrap">
      <a class="btn" href="/"><span>Go to the homepage</span></a>
      <a class="btn btn--ghost" href="<?php echo esc_url(home_url('/blog/')); ?>"><span>Read the blog</span></a>
    </div>
  </section>
</main>
<?php get_template_part('parts/footer');
