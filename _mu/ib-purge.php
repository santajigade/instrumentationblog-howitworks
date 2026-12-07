<?php
/* Plugin Name: IB LiteSpeed purge endpoint (POST /wp-json/ib/v1/purge, admin only) */
add_action('rest_api_init', function () {
  register_rest_route('ib/v1', '/purge', [
    'methods' => 'POST',
    'permission_callback' => function () { return current_user_can('manage_options'); },
    'callback' => function ($req) {
      $ids = array_filter(array_map('intval', (array) $req->get_param('ids')));
      if ($ids) { foreach ($ids as $id) { do_action('litespeed_purge_post', $id); } $what = 'posts ' . implode(',', $ids); }
      else { do_action('litespeed_purge_all'); $what = 'all'; }
      return ['purged' => $what, 'litespeed' => defined('LSCWP_V') ? LSCWP_V : 'not detected'];
    },
  ]);
});
