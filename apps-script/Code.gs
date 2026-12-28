/**
 * 브랜드차트 PDF 신청 — 구글 시트 기록 + Gmail 발송
 *
 * 설치 (발송할 구글 계정으로 로그인한 상태에서):
 * 1. 구글 시트를 하나 만든다(예: "브랜드차트 PDF 신청"). 주소의 /d/ 와 /edit 사이가 SHEET_ID.
 * 2. 시트 메뉴 확장 프로그램 → Apps Script → 이 파일 내용을 붙여 넣고 저장.
 * 3. 프로젝트 설정(톱니) → 스크립트 속성에 추가:
 *      SHARED_KEY   임의의 긴 문자열 (사이트의 APPS_SCRIPT_KEY 와 같게)
 *      SHEET_ID     1번의 시트 ID
 *      SENDER_NAME  메일에 보이는 보내는 이름 (예: 브랜드차트)
 *      REPLY_TO     (선택) 답장 받을 주소
 *      NOTIFY_TO    (선택) 신청 알림을 받을 주소. 여러 개면 쉼표로
 * 4. 배포 → 새 배포 → 유형 "웹 앱", 실행 사용자 "나", 액세스 "모든 사용자" → 배포 → 권한 허용.
 * 5. 나온 웹 앱 URL(…/exec)을 사이트의 APPS_SCRIPT_URL 로 넣는다.
 * 코드를 고친 뒤에는 배포 관리 → 수정 → 새 버전으로 다시 배포해야 반영된다.
 * 신청자 메일은 사이트(가비아 PHP)가 Resend 로 보낸다. 그게 실패했을 때만 sendMail=true 로 와서 여기서 Gmail 로 보낸다.
 */
const SHEET_NAME = 'PDF 신청';
const HEADER = ['신청 시각', '문서', '이름', '이메일', '회사', '직책', '소식 받기 동의', '신청한 페이지'];

function doPost(e) {
  const props = PropertiesService.getScriptProperties();
  let p;
  try { p = JSON.parse(e.postData.contents); } catch (err) { return out({ ok: false, reason: 'bad_request' }); }
  if (!p.key || p.key !== props.getProperty('SHARED_KEY')) return out({ ok: false, reason: 'key' });

  const lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    const ss = SpreadsheetApp.openById(props.getProperty('SHEET_ID'));
    const sh = ss.getSheetByName(SHEET_NAME) || ss.insertSheet(SHEET_NAME);
    if (sh.getLastRow() === 0) { sh.appendRow(HEADER); sh.setFrozenRows(1); }
    sh.appendRow([new Date(), p.docTitle, p.name, p.email, p.company, p.position, p.news ? '예' : '아니오', p.page || ''].map(safe));
  } finally {
    lock.releaseLock();
  }

  const opts = { htmlBody: p.html, name: props.getProperty('SENDER_NAME') || '브랜드차트' };
  const replyTo = props.getProperty('REPLY_TO');
  if (replyTo) opts.replyTo = replyTo;
  if (p.sendMail !== false) GmailApp.sendEmail(p.email, p.subject, p.text, opts);

  const notify = props.getProperty('NOTIFY_TO');
  if (notify) {
    GmailApp.sendEmail(notify, '[PDF 신청] ' + p.docTitle + ' · ' + p.name,
      '문서: ' + p.docTitle + '\n이름: ' + p.name + '\n이메일: ' + p.email + '\n회사: ' + p.company + '\n직책: ' + p.position +
      '\n소식 받기 동의: ' + (p.news ? '예' : '아니오') + '\n페이지: ' + (p.page || '-'));
  }
  return out({ ok: true });
}

// 시트에 = + - @ 로 시작하는 값이 수식으로 들어가지 않게 막는다
function safe(v) {
  return (typeof v === 'string' && /^[=+\-@]/.test(v)) ? "'" + v : v;
}
function out(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}
