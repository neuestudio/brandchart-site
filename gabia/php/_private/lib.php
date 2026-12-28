<?php
// 브랜드차트 PDF 메일 신청 — 가비아(PHP)용. Cloudflare functions/ 와 같은 동작.
// config.php 는 저장소에 없다 (gabia/config.php → 빌드 때 복사). docs.json 은 functions/_lib/docs.js 에서 만든다.
if (!defined('BC')) { http_response_code(403); exit; }
ini_set('display_errors', '0');   // 오류 내용(서버 경로 등)을 화면에 내보내지 않는다
date_default_timezone_set('Asia/Seoul');
// config.php 가 아직 없으면 빈 값 → PDF 신청은 not_configured, 다운로드는 403
$CONF = array_merge(['SITE_ORIGIN' => 'https://brandchart.com', 'DOWNLOAD_SECRET' => '', 'APPS_SCRIPT_URL' => '', 'APPS_SCRIPT_KEY' => '',
  'RESEND_API_KEY' => '', 'MAIL_FROM' => '브랜드차트 <no-reply@brandchart.com>', 'MAIL_REPLY_TO' => 'contact@iconicbrand.com'],
  is_file(__DIR__ . '/config.php') ? (array)(require __DIR__ . '/config.php') : []);
$DOCS = json_decode(file_get_contents(__DIR__ . '/docs.json'), true);
define('LINK_DAYS', 7);

function bc_sign($secret, $file, $exp) { return hash_hmac('sha256', $file . '|' . $exp, $secret); }
function bc_verify($secret, $file, $exp, $sig) {
  if (!$secret || !is_string($sig) || $sig === '' || !preg_match('/^\d+$/', (string)$exp)) return false;
  if ((int)$exp < time()) return false;
  return hash_equals(bc_sign($secret, $file, $exp), $sig);
}
// 메일 속 링크 주소는 요청 Host 가 아니라 설정값으로 고정 (Host 조작으로 가짜 주소가 담긴 메일이 나가지 않도록)
function bc_origin() { global $CONF; return rtrim(isset($CONF['SITE_ORIGIN']) ? $CONF['SITE_ORIGIN'] : 'https://brandchart.com', '/'); }
function bc_esc($s) { return htmlspecialchars((string)$s, ENT_QUOTES, 'UTF-8'); }
function bc_cut($s, $n) { return function_exists('mb_substr') ? mb_substr($s, 0, $n, 'UTF-8') : substr($s, 0, $n * 3); }
function bc_clean($v, $n) { return bc_cut(trim(preg_replace('/[\x00-\x1f\x7f]/u', ' ', (string)$v)), $n); }
function bc_json($body, $status = 200) {
  http_response_code($status);
  header('Content-Type: application/json; charset=utf-8');
  header('Cache-Control: no-store');
  header('X-Robots-Tag: noindex');
  echo json_encode($body);
  exit;
}
