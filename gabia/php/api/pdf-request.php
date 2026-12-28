<?php
// PDF 신청 접수 → 서명된 다운로드 링크를 만들어 구글 Apps Script(시트 기록 + Gmail 발송)로 넘긴다.
// 메일 문구는 신청한 페이지의 언어(lang: ko | en | zh)를 따른다. (functions/api/pdf-request.js 와 같은 내용)
define('BC', 1);
require __DIR__ . '/../_private/lib.php';

$method = isset($_SERVER['REQUEST_METHOD']) ? $_SERVER['REQUEST_METHOD'] : '';
if ($method !== 'POST') bc_json(['ok' => false, 'reason' => 'method'], 405);
$data = json_decode(defined('BC_TEST_INPUT') ? BC_TEST_INPUT : file_get_contents('php://input'), true);   // BC_TEST_INPUT: 로컬 시험용
if (!is_array($data)) bc_json(['ok' => false, 'reason' => 'bad_request'], 400);

// 스팸: 숨은 칸을 채웠거나, 창을 연 지 3초도 안 돼 보낸 경우 — 보낸 척만 한다
if (!empty($data['website']) || (float)(isset($data['elapsed']) ? $data['elapsed'] : 0) < 3000) bc_json(['ok' => true]);

$key = isset($data['doc']) ? (string)$data['doc'] : '';
$doc = isset($DOCS[$key]) ? $DOCS[$key] : null;
$name = bc_clean(isset($data['name']) ? $data['name'] : '', 40);
$email = bc_clean(isset($data['email']) ? $data['email'] : '', 120);
$company = bc_clean(isset($data['company']) ? $data['company'] : '', 80);
$position = bc_clean(isset($data['position']) ? $data['position'] : '', 60);
$news = isset($data['news']) && ($data['news'] === true || $data['news'] === 'on');
$agree = isset($data['agree']) && ($data['agree'] === true || $data['agree'] === 'on');
if (!$doc || $name === '' || $company === '' || $position === '' || !preg_match('/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/u', $email) || !$agree) {
  bc_json(['ok' => false, 'reason' => 'invalid'], 400);
}
if (empty($CONF['DOWNLOAD_SECRET']) || empty($CONF['APPS_SCRIPT_URL']) || empty($CONF['APPS_SCRIPT_KEY'])) bc_json(['ok' => false, 'reason' => 'not_configured'], 503);

$origin = bc_origin();
$exp = time() + LINK_DAYS * 86400;
$link = $origin . '/files/' . $doc['file'] . '?exp=' . $exp . '&sig=' . bc_sign($CONF['DOWNLOAD_SECRET'], $doc['file'], $exp);

$lang = (isset($data['lang']) && in_array($data['lang'], ['en', 'zh'], true)) ? $data['lang'] : 'ko';
$pick = function ($a, $b) { return !empty($a) ? $a : $b; };
$title = $lang === 'zh' ? $pick(isset($doc['titleZh']) ? $doc['titleZh'] : '', $pick(isset($doc['titleEn']) ? $doc['titleEn'] : '', $doc['title']))
       : ($lang === 'en' ? $pick(isset($doc['titleEn']) ? $doc['titleEn'] : '', $doc['title']) : $doc['title']);
$months = ['January','February','March','April','May','June','July','August','September','October','November','December'];
$y = date('Y', $exp); $m = (int)date('n', $exp); $d = (int)date('j', $exp);
$until = $lang === 'en' ? "$d {$months[$m - 1]} $y" : ($lang === 'zh' ? "{$y}年{$m}月{$d}日" : "{$y}년 {$m}월 {$d}일");
$N = bc_esc($name); $E = bc_esc($email);
if ($lang === 'zh') {
  $L = ['subject' => "[BrandChart] $title", 'hello' => "{$N}，您好！这是您申请的PDF。", 'button' => '下载PDF',
        'until' => "链接在{$until}之前有效。引用时请注明BrandChart及原始资料来源。",
        'foot' => "Turn to Why. · BrandChart<br>$origin · UnboundOrigin Co., Ltd. · contact@iconicbrand.com<br>由于有人使用 $E 申请了PDF，我们向您发送了这封邮件。如果不是您本人申请，请忽略本邮件。",
        'text' => "$title\n\n{$name}，您好！这是您申请的PDF。\n\n下载PDF：$link\n\n链接在{$until}之前有效。\n\nBrandChart · $origin"];
} elseif ($lang === 'en') {
  $L = ['subject' => "[BRANDCHART] $title", 'hello' => "Hello $N, here is the PDF you requested.", 'button' => 'Download the PDF',
        'until' => "The link stays open until $until. When citing, please credit BRANDCHART and the original sources.",
        'foot' => "Turn to Why. · BrandChart<br>$origin · UnboundOrigin Co., Ltd. · contact@iconicbrand.com<br>You received this email because a PDF was requested for $E. If you did not request it, please ignore this email.",
        'text' => "$title\n\nHello $name, here is the PDF you requested.\n\nDownload the PDF: $link\n\nThe link stays open until $until.\n\nBrandChart · $origin"];
} else {
  $L = ['subject' => "[브랜드차트] $title", 'hello' => "{$N}님, 신청하신 PDF를 보내드립니다.", 'button' => 'PDF 내려받기',
        'until' => "링크는 {$until}까지 열 수 있습니다. 인용할 때는 브랜드차트와 원출처를 함께 적어 주세요.",
        'foot' => "Turn to Why. · 브랜드차트<br>$origin · 언바운드오리진(주) · contact@iconicbrand.com<br>이 메일은 $E 주소로 PDF를 신청하셔서 보내드렸습니다. 신청하지 않으셨다면 이 메일을 무시해 주세요.",
        'text' => "$title\n\n{$name}님, 신청하신 PDF를 보내드립니다.\n\nPDF 내려받기: $link\n\n링크는 {$until}까지 열 수 있습니다.\n\n브랜드차트 · $origin"];
}
$T = bc_esc($title); $H = bc_esc($link);
$html = <<<HTML
<div style="font-family:-apple-system,'Apple SD Gothic Neo','Malgun Gothic',sans-serif;color:#111;max-width:560px;line-height:1.75;font-size:15px">
<p style="font-size:13px;color:#666;margin:0 0 28px">BRANDCHART</p>
<p style="font-size:22px;font-weight:700;line-height:1.45;margin:0 0 20px">$T</p>
<p style="margin:0 0 4px">{$L['hello']}</p>
<p style="margin:28px 0"><a href="$H" style="display:inline-block;background:#111;color:#fff;padding:15px 24px;text-decoration:none;font-weight:600">{$L['button']}</a></p>
<p style="font-size:13px;color:#666;margin:0">{$L['until']}</p>
<p style="font-size:13px;color:#666;margin:36px 0 0;border-top:1px solid #dedede;padding-top:16px">{$L['foot']}</p>
</div>
HTML;

// 1) 신청자 메일: Resend 로 brandchart.com 주소에서 보낸다 (SPF·DKIM 인증 → 스팸함 방지)
$sent = false;
if (!empty($CONF['RESEND_API_KEY'])) {
  $mail = ['from' => $CONF['MAIL_FROM'], 'to' => [$email], 'subject' => $L['subject'], 'html' => $html, 'text' => $L['text']];
  if (!empty($CONF['MAIL_REPLY_TO'])) $mail['reply_to'] = $CONF['MAIL_REPLY_TO'];
  $ch = curl_init(!empty($CONF['RESEND_URL']) ? $CONF['RESEND_URL'] : 'https://api.resend.com/emails');
  curl_setopt_array($ch, [
    CURLOPT_POST => true, CURLOPT_POSTFIELDS => json_encode($mail, JSON_UNESCAPED_UNICODE),
    CURLOPT_HTTPHEADER => ['Content-Type: application/json', 'Authorization: Bearer ' . $CONF['RESEND_API_KEY']],
    CURLOPT_RETURNTRANSFER => true, CURLOPT_TIMEOUT => 20,
  ]);
  $r = curl_exec($ch); $st = curl_getinfo($ch, CURLINFO_RESPONSE_CODE); curl_close($ch);
  $j = json_decode((string)$r, true);
  $sent = $r !== false && $st < 300 && !empty($j['id']);
  if (!$sent) error_log("brandchart pdf-request: resend $st " . substr((string)$r, 0, 300));
}

// 2) Apps Script: 시트 기록 + 담당자 알림. Resend 로 못 보냈으면 Gmail 로 대신 보낸다 (sendMail)
$payload = json_encode([
  'key' => $CONF['APPS_SCRIPT_KEY'], 'doc' => $key, 'docTitle' => $doc['title'], 'lang' => $lang, 'sendMail' => !$sent,
  'name' => $name, 'email' => $email, 'company' => $company, 'position' => $position, 'news' => $news,
  'page' => bc_clean(isset($data['page']) ? $data['page'] : '', 200),
  'subject' => $L['subject'], 'html' => $html, 'text' => $L['text'],
], JSON_UNESCAPED_UNICODE);

// Apps Script 웹 앱은 POST 뒤 302로 결과 주소를 돌려준다 → GET으로 따라간다 (curl 기본 동작)
$ch = curl_init($CONF['APPS_SCRIPT_URL']);
curl_setopt_array($ch, [
  CURLOPT_POST => true, CURLOPT_POSTFIELDS => $payload, CURLOPT_HTTPHEADER => ['Content-Type: text/plain;charset=utf-8'],
  CURLOPT_RETURNTRANSFER => true, CURLOPT_FOLLOWLOCATION => true, CURLOPT_MAXREDIRS => 5, CURLOPT_TIMEOUT => 30,
]);
$res = curl_exec($ch);
$status = curl_getinfo($ch, CURLINFO_RESPONSE_CODE);
$err = curl_error($ch);
curl_close($ch);
$out = json_decode((string)$res, true);
if ($res === false || $status >= 400 || empty($out['ok'])) {
  error_log("brandchart pdf-request: apps script $status $err " . substr((string)$res, 0, 300));
  if (!$sent) bc_json(['ok' => false, 'reason' => 'send_failed'], 502);   // 메일이 이미 나갔으면 신청자에게는 성공으로 알린다
}
bc_json(['ok' => true]);
