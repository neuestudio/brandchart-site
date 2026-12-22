// /files/* 는 메일로 받은 서명 링크로만 열린다.
import { verify } from '../_lib/sign.js';
import { DOCS } from '../_lib/docs.js';

const page = (title, body) =>
  '<!doctype html><html lang="ko"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">' +
  `<title>${title} — BrandChart</title>` +
  '<body style="margin:0;font-family:\'Wanted Sans\',-apple-system,\'Apple SD Gothic Neo\',\'PingFang SC\',\'Microsoft YaHei\',sans-serif;color:#111;line-height:1.75">' +
  `<main style="max-width:640px;margin:0 auto;padding:96px 24px">${body}</main></body></html>`;

export async function onRequestGet({ request, env, params }) {
  const url = new URL(request.url);
  const file = (params.path ?? []).join('/');
  const doc = Object.values(DOCS).find((d) => d.file === file);
  const ok = doc && (await verify(env.DOWNLOAD_SECRET, file, url.searchParams.get('exp'), url.searchParams.get('sig')));
  if (!ok) {
    const back = doc?.back ?? '/publications';
    const base = back.replace(/^\/(en|zh)\//, '/');
    const backEn = '/en' + base, backZh = '/zh' + base;
    return new Response(
      page('링크가 만료되었습니다 · Link expired · 链接已过期',
        '<p style="font-size:14px;color:#666;margin:0 0 24px">BrandChart</p>' +
        '<h1 style="font-size:32px;font-weight:600;letter-spacing:-.04em;line-height:1.35;margin:0 0 20px">링크가 만료되었거나<br>올바르지 않습니다.</h1>' +
        '<p style="color:#555;margin:0 0 32px">PDF 링크는 받은 날부터 7일 동안 열 수 있습니다. 페이지에서 PDF를 다시 신청해 주세요.</p>' +
        `<a href="${back}" style="display:inline-block;padding:15px 24px;background:#111;color:#fff;text-decoration:none;font-size:15px">다시 신청하기</a>` +
        '<div lang="en" style="margin-top:64px;padding-top:32px;border-top:1px solid #dedede">' +
        '<h2 style="font-size:22px;font-weight:600;line-height:1.4;margin:0 0 12px">This link has expired or is not valid.</h2>' +
        '<p style="color:#555;margin:0 0 24px">PDF links stay open for 7 days. Please request the PDF again from the page.</p>' +
        `<a href="${backEn}" style="color:#111;font-size:15px">Request again</a></div>` +
        '<div lang="zh-Hans" style="margin-top:48px;padding-top:32px;border-top:1px solid #dedede">' +
        '<h2 style="font-size:22px;font-weight:600;line-height:1.4;margin:0 0 12px">链接已过期或无效。</h2>' +
        '<p style="color:#555;margin:0 0 24px">PDF链接自收到之日起7天内有效。请在页面上重新申请PDF。</p>' +
        `<a href="${backZh}" style="color:#111;font-size:15px">重新申请</a></div>`),
      { status: 403, headers: { 'content-type': 'text/html; charset=utf-8', 'x-robots-tag': 'noindex' } },
    );
  }
  const asset = await env.ASSETS.fetch(new URL(`/files/${file}`, url.origin));
  if (!asset.ok) return new Response('Not found', { status: 404 });
  const res = new Response(asset.body, asset);
  res.headers.set('content-type', 'application/pdf');
  res.headers.set('content-disposition', `attachment; filename="${file}"`);
  res.headers.set('cache-control', 'private, no-store');
  res.headers.set('x-robots-tag', 'noindex');
  return res;
}
