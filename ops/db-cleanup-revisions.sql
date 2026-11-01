-- Gable Top Pak: remove old post revisions (tested on the staging copy, 2026-11-01).
-- Published posts, pages, media, menus, SEO and Elementor layouts are NOT touched:
-- only rows with post_type = 'revision' and their own meta are deleted.
-- 1. TAKE A BACKUP FIRST (hPanel > Backups, or phpMyAdmin > Export).
-- 2. Run in phpMyAdmin > SQL on the chosen database (table prefix wp_).

DELETE pm FROM wp_postmeta pm
  INNER JOIN wp_posts p ON p.ID = pm.post_id
  WHERE p.post_type = 'revision';

DELETE FROM wp_posts WHERE post_type = 'revision';

-- Meta rows whose post no longer exists
DELETE pm FROM wp_postmeta pm
  LEFT JOIN wp_posts p ON p.ID = pm.post_id
  WHERE p.ID IS NULL;

OPTIMIZE TABLE wp_posts, wp_postmeta;

-- Optional: empty the email log (WP Mail Logging, about 90 MB). Logs only, no site content.
-- TRUNCATE TABLE wp_wpml_mails;
