<?php
/**
 * Plugin Name: IB Sitemap Images
 * Description: Adds images used in Elementor layouts (and missed by Rank Math) to the post image sitemap.
 */
if (!defined('ABSPATH')) exit;

function ib_smi_collect($post_id) {
    $raw = (string) get_post_meta($post_id, '_elementor_data', true);
    $raw .= ' ' . (string) get_post_field('post_content', $post_id);
    $raw = str_replace('\\/', '/', $raw);
    $host = preg_quote(wp_parse_url(home_url(), PHP_URL_HOST), '#');
    $host = preg_replace('#^www\\\\\.#', '', $host);
    preg_match_all('#https?://(?:www\.)?' . $host . '/wp-content/uploads/[^"\'\s\)<>\\\\]+?\.(?:webp|jpe?g|png|gif)#i', $raw, $m);
    $out = array();
    foreach (array_unique($m[0]) as $u) {
        if (preg_match('#-\d+x\d+\.[a-z]+$#i', $u)) continue;
        $out[] = preg_replace('#^http://#', 'https://', $u);
    }
    return $out;
}

add_filter('rank_math/sitemap/urlimages', function ($images, $post_id) {
    if (!is_array($images)) $images = array();
    $have = array();
    foreach ($images as $img) { if (!empty($img['src'])) $have[$img['src']] = 1; }
    foreach (ib_smi_collect($post_id) as $u) {
        if (isset($have[$u])) continue;
        $have[$u] = 1;
        $row = array('src' => $u);
        $att = attachment_url_to_postid($u);
        if ($att) {
            $alt = get_post_meta($att, '_wp_attachment_image_alt', true);
            if ($alt) $row['alt'] = $alt;
            $t = get_the_title($att);
            if ($t) $row['title'] = $t;
        }
        $images[] = $row;
    }
    return $images;
}, 20, 2);

add_action('rest_api_init', function () {
    register_rest_route('ib/v1', '/sitemap-flush', array(
        'methods' => 'POST',
        'permission_callback' => function () { return current_user_can('manage_options'); },
        'callback' => function () {
            $done = array();
            if (class_exists('\\RankMath\\Sitemap\\Cache')) { \RankMath\Sitemap\Cache::invalidate_storage(); $done[] = 'rankmath'; }
            global $wpdb;
            $n = $wpdb->query("DELETE FROM {$wpdb->options} WHERE option_name LIKE '_transient_rank_math_sitemap%' OR option_name LIKE '_transient_timeout_rank_math_sitemap%'");
            $done[] = 'transients:' . intval($n);
            do_action('litespeed_purge_all'); $done[] = 'litespeed';
            return array('ok' => true, 'done' => $done);
        },
    ));
});
