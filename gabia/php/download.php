<?php
// /files/* 는 메일로 받은 서명 링크로만 열린다. (.htaccess 가 /files/x.pdf → download.php?f=x.pdf 로 넘긴다)
define('BC', 1);
require __DIR__ . '/_private/lib.php';

$file = isset($_GET['f']) ? (string)$_GET['f'] : '';
$doc = null;
foreach ($DOCS as $d) { if ($d['file'] === $file) { $doc = $d; break; } }
$ok = $doc && bc_verify($CONF['DOWNLOAD_SECRET'], $file, isset($_GET['exp']) ? $_GET['exp'] : '', isset($_GET['sig']) ? $_GET['sig'] : '');
$path = $doc ? __DIR__ . '/_private/files/' . $doc['file'] : '';

if (!$ok || !is_file($path)) {
  $back = $doc ? $doc['back'] : '/publications';
  $base = preg_replace('#^/(en|zh)/#', '/', $back);
  http_response_code($ok ? 404 : 403);
  header('Content-Type: text/html; charset=utf-8');
  header('X-Robots-Tag: noindex');
  $b = bc_esc($back); $be = bc_esc('/en' . $base); $bz = bc_esc('/zh' . $base);
  echo <<<HTML
<!doctype html><html lang="ko"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">
<title>링크가 만료되었습니다 · Link expired · 链接已过期 — BrandChart</title>
<body style="margin:0;font-family:'Wanted Sans',-apple-system,'Apple SD Gothic Neo','PingFang SC','Microsoft YaHei',sans-serif;color:#111;line-height:1.75">
<main style="max-width:640px;margin:0 auto;padding:96px 24px">
<p style="font-size:14px;color:#666;margin:0 0 24px">BrandChart</p>
<h1 style="font-size:32px;font-weight:600;letter-spacing:-.04em;line-height:1.35;margin:0 0 20px">링크가 만료되었거나<br>올바르지 않습니다.</h1>
<p style="color:#555;margin:0 0 32px">PDF 링크는 받은 날부터 7일 동안 열 수 있습니다. 페이지에서 PDF를 다시 신청해 주세요.</p>
<a href="$b" style="display:inline-block;padding:15px 24px;background:#111;color:#fff;text-decoration:none;font-size:15px">다시 신청하기</a>
<div lang="en" style="margin-top:64px;padding-top:32px;border-top:1px solid #dedede">
<h2 style="font-size:22px;font-weight:600;line-height:1.4;margin:0 0 12px">This link has expired or is not valid.</h2>
<p style="color:#555;margin:0 0 24px">PDF links stay open for 7 days. Please request the PDF again from the page.</p>
<a href="$be" style="color:#111;font-size:15px">Request again</a></div>
<div lang="zh-Hans" style="margin-top:48px;padding-top:32px;border-top:1px solid #dedede">
<h2 style="font-size:22px;font-weight:600;line-height:1.4;margin:0 0 12px">链接已过期或无效。</h2>
<p style="color:#555;margin:0 0 24px">PDF链接自收到之日起7天内有效。请在页面上重新申请PDF。</p>
<a href="$bz" style="color:#111;font-size:15px">重新申请</a></div>
</main></body></html>
HTML;
  exit;
}
while (ob_get_level()) ob_end_clean();
header('Content-Type: application/pdf');
header('Content-Disposition: attachment; filename="' . $doc['file'] . '"');
header('Content-Length: ' . filesize($path));
header('Cache-Control: private, no-store');
header('X-Robots-Tag: noindex');
readfile($path);
