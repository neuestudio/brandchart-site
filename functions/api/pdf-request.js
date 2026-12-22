// PDF 신청 접수 → 서명된 다운로드 링크를 만들어 구글 Apps Script(시트 기록 + Gmail 발송)로 넘긴다.
//
// Cloudflare Pages → brandchart-site → 설정 → 변수 및 비밀 (운영·미리보기 각각):
//   DOWNLOAD_SECRET  (비밀) 다운로드 링크 서명용 임의 문자열
//   APPS_SCRIPT_URL  (비밀) Apps Script 웹 앱 주소 (https://script.google.com/macros/s/…/exec)
//   APPS_SCRIPT_KEY  (비밀) Apps Script 스크립트 속성 SHARED_KEY 와 같은 값
// Apps Script 원본: apps-script/Code.gs
// 메일 문구는 신청한 페이지의 언어(data.lang: 'ko' | 'en' | 'zh')를 따른다.
import { sign } from '../_lib/sign.js';
import { DOCS, LINK_DAYS } from '../_lib/docs.js';

const json = (body, status = 200) =>
  new Response(JSON.stringify(body), { status, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });
const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]);
const clean = (v, n) => String(v ?? '').replace(/[\u0000-\u001f\u007f]/g, ' ').trim().slice(0, n);

export async function onRequestPost({ request, env }) {
  let data;
  try { data = await request.json(); } catch { return json({ ok: false, reason: 'bad_request' }, 400); }

  // 스팸: 숨은 칸을 채웠거나, 창을 연 지 3초도 안 돼 보낸 경우 — 보낸 척만 한다
  if (data.website || Number(data.elapsed) < 3000) return json({ ok: true });

  const doc = DOCS[data.doc];
  const name = clean(data.name, 40);
  const email = clean(data.email, 120);
  const company = clean(data.company, 80);
  const position = clean(data.position, 60);
  const news = data.news === true || data.news === 'on';
  if (!doc || !name || !company || !position || !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email) || !(data.agree === true || data.agree === 'on')) {
    return json({ ok: false, reason: 'invalid' }, 400);
  }
  if (!env.DOWNLOAD_SECRET || !env.APPS_SCRIPT_URL || !env.APPS_SCRIPT_KEY) return json({ ok: false, reason: 'not_configured' }, 503);

  const origin = new URL(request.url).origin;
  const exp = Math.floor(Date.now() / 1000) + LINK_DAYS * 86400;
  const link = `${origin}/files/${doc.file}?exp=${exp}&sig=${await sign(env.DOWNLOAD_SECRET, doc.file, exp)}`;

  const lang = ['en', 'zh'].includes(data.lang) ? data.lang : 'ko';
  const en = lang === 'en';
  const title = lang === 'zh' ? (doc.titleZh || doc.titleEn || doc.title) : en ? (doc.titleEn || doc.title) : doc.title;
  const until = new Date(exp * 1000).toLocaleDateString({ ko: 'ko-KR', en: 'en-GB', zh: 'zh-CN' }[lang], { timeZone: 'Asia/Seoul', year: 'numeric', month: 'long', day: 'numeric' });
  const L = lang === 'zh' ? {
    subject: `[BrandChart] ${title}`,
    hello: `${esc(name)}，您好！这是您申请的PDF。`,
    button: '下载PDF',
    until: `链接在${until}之前有效。引用时请注明BrandChart及原始资料来源。`,
    foot: `Turn to Why. · BrandChart<br>${origin}<br>由于有人使用 ${esc(email)} 申请了PDF，我们向您发送了这封邮件。如果不是您本人申请，请忽略本邮件。`,
    text: `${title}\n\n${name}，您好！这是您申请的PDF。\n\n下载PDF：${link}\n\n链接在${until}之前有效。\n\nBrandChart · ${origin}`,
  } : en ? {
    subject: `[BRANDCHART] ${title}`,
    hello: `Hello ${esc(name)}, here is the PDF you requested.`,
    button: 'Download the PDF',
    until: `The link stays open until ${until}. When citing, please credit BRANDCHART and the original sources.`,
    foot: `Turn to Why. · BrandChart<br>${origin}<br>You received this email because a PDF was requested for ${esc(email)}. If you did not request it, please ignore this email.`,
    text: `${title}\n\nHello ${name}, here is the PDF you requested.\n\nDownload the PDF: ${link}\n\nThe link stays open until ${until}.\n\nBrandChart · ${origin}`,
  } : {
    subject: `[브랜드차트] ${title}`,
    hello: `${esc(name)}님, 신청하신 PDF를 보내드립니다.`,
    button: 'PDF 내려받기',
    until: `링크는 ${until}까지 열 수 있습니다. 인용할 때는 브랜드차트와 원출처를 함께 적어 주세요.`,
    foot: `Turn to Why. · 브랜드차트<br>${origin}<br>이 메일은 ${esc(email)} 주소로 PDF를 신청하셔서 보내드렸습니다. 신청하지 않으셨다면 이 메일을 무시해 주세요.`,
    text: `${title}\n\n${name}님, 신청하신 PDF를 보내드립니다.\n\nPDF 내려받기: ${link}\n\n링크는 ${until}까지 열 수 있습니다.\n\n브랜드차트 · ${origin}`,
  };
  const html = `<div style="font-family:-apple-system,'Apple SD Gothic Neo','Malgun Gothic',sans-serif;color:#111;max-width:560px;line-height:1.75;font-size:15px">
<p style="font-size:13px;color:#666;margin:0 0 28px">BRANDCHART</p>
<p style="font-size:22px;font-weight:700;line-height:1.45;margin:0 0 20px">${esc(title)}</p>
<p style="margin:0 0 4px">${L.hello}</p>
<p style="margin:28px 0"><a href="${link}" style="display:inline-block;background:#111;color:#fff;padding:15px 24px;text-decoration:none;font-weight:600">${L.button}</a></p>
<p style="font-size:13px;color:#666;margin:0">${L.until}</p>
<p style="font-size:13px;color:#666;margin:36px 0 0;border-top:1px solid #dedede;padding-top:16px">${L.foot}</p>
</div>`;

  try {
    const res = await fetch(env.APPS_SCRIPT_URL, {
      method: 'POST',
      headers: { 'content-type': 'text/plain;charset=utf-8' },
      body: JSON.stringify({
        key: env.APPS_SCRIPT_KEY,
        doc: data.doc, docTitle: doc.title, lang,
        name, email, company, position, news,
        page: clean(data.page, 200),
        subject: L.subject, html, text: L.text,
      }),
      redirect: 'follow',
    });
    const out = await res.json().catch(() => ({}));
    if (!res.ok || !out.ok) throw new Error(`apps script ${res.status} ${JSON.stringify(out)}`);
  } catch (err) {
    console.error(err);
    return json({ ok: false, reason: 'send_failed' }, 502);
  }
  return json({ ok: true });
}

export const onRequest = () => json({ ok: false, reason: 'method' }, 405);
