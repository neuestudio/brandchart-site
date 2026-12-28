<?php
// 가비아용 비밀 설정 — 이 파일을 gabia/config.php 로 복사해 값을 채운다 (config.php 는 git에 올리지 않는다).
return [
  'SITE_ORIGIN'     => 'https://brandchart.com',            // 메일 속 다운로드 링크의 주소
  'DOWNLOAD_SECRET' => '',                                  // 다운로드 링크 서명용 임의의 긴 문자열
  'APPS_SCRIPT_URL' => '',                                  // https://script.google.com/macros/s/…/exec
  'APPS_SCRIPT_KEY' => '',                                  // Apps Script 스크립트 속성 SHARED_KEY 와 같은 값
  'RESEND_API_KEY'  => '',                                  // Resend API 키 (re_…). 비워 두면 Apps Script(Gmail)가 메일을 보낸다
  'MAIL_FROM'       => '브랜드차트 <no-reply@brandchart.com>',
  'MAIL_REPLY_TO'   => 'contact@iconicbrand.com',
];
