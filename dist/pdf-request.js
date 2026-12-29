// PDF 메일 신청 창 — data-pdf="문서키" 가 붙은 링크·버튼을 누르면 열린다. (2026-12 뉴브스)
// 문서키는 functions/_lib/docs.js 와 같아야 한다. 화면 문구는 <html lang> 에 따라 한국어·영어·중국어.
(() => {
  'use strict';
  const lang = document.documentElement.lang.startsWith('zh') ? 'zh' : document.documentElement.lang === 'en' ? 'en' : 'ko';
  const DOCS = {
    'brandchart-01': '브랜드차트 창간호<br>질문을 바꾸면 무엇이 보일까?',
    'insight-01': '아이코닉브랜드 인사이트<br>화면이 좋아지면 누구의 이름이 빛나는가',
    school: lang === 'en' ? 'UnboundSchool<br>Brand Course Guide (Korean)' : '언바운드스쿨<br>브랜드 수업 안내서',
    'brandchart-01-zh': 'BrandChart No.01<br>换个问题，会看见什么？',
    'insight-01-zh': 'Iconicbrand Insights<br>屏幕越来越好，谁的名字因此闪耀？',
    'school-zh': 'UnboundSchool<br>课程总览',
    'brandchart-01-en': 'BrandChart No.01<br>What comes into view when we change the question?',
    'school-en': 'UnboundSchool<br>Brand Lectures',
    'insight-01-en': 'Iconicbrand Insights<br>As Displays Improve, Whose Name Shines?',
  };
  const S = {
    ko: {
      close: '닫기', eyebrow: 'PDF 메일로 받기', lede: '입력하신 이메일로 PDF 링크를 보내드립니다. 링크는 7일 동안 열 수 있습니다.',
      name: '이름', email: '이메일', company: '회사', position: '직책',
      agree: '<b>[필수]</b> 개인정보 수집 · 이용에 동의합니다.',
      note: '수집 항목: 이름, 이메일, 회사, 직책 · 목적: PDF 링크 발송과 문의 응대 · 보유 기간: 신청일부터 1년.<br>동의하지 않으실 수 있으며, 이 경우 PDF를 메일로 받으실 수 없습니다.',
      privacy: '개인정보 처리방침', news: '[선택] 새 리포트와 수업 소식을 메일로 받겠습니다.', submit: '메일로 받기',
      badEmail: '이메일 주소를 확인해 주세요.', missing: '이름, 이메일, 회사, 직책을 모두 적어 주세요.', noAgree: '개인정보 수집 · 이용에 동의해 주세요.',
      sending: '보내는 중입니다…', sent: (e) => `${e}로 보냈습니다. 메일함(스팸함 포함)을 확인해 주세요.`,
      notReady: '메일 발송은 사이트 오픈 전에 연결됩니다.', failed: '보내지 못했습니다. 잠시 뒤 다시 시도해 주세요.',
    },
    en: {
      close: 'Close', eyebrow: 'Get the PDF by email', lede: 'We will email a link to the PDF. The link stays open for 7 days.',
      name: 'Name', email: 'Email', company: 'Company', position: 'Job title',
      agree: '<b>[Required]</b> I agree to the collection and use of my personal information.',
      note: 'Items: name, email, company, job title · Purpose: sending the PDF link and responding to inquiries · Retention: 1 year from the request.<br>You may decline, but then we cannot email you the PDF.',
      privacy: 'Privacy Policy', news: '[Optional] Email me about new reports and courses.', submit: 'Send me the PDF',
      badEmail: 'Please check your email address.', missing: 'Please fill in your name, email, company and job title.', noAgree: 'Please agree to the collection and use of your personal information.',
      sending: 'Sending…', sent: (e) => `Sent to ${e}. Please check your inbox, including the spam folder.`,
      notReady: 'Email delivery will be connected before the site launches.', failed: 'We couldn’t send it. Please try again in a moment.',
    },
    zh: {
      close: '关闭', eyebrow: '通过邮件获取PDF', lede: '我们会把PDF链接发送到您填写的邮箱。链接有效期为7天。',
      name: '姓名', email: '邮箱', company: '公司', position: '职位',
      agree: '<b>[必选]</b> 同意收集和使用个人信息。',
      note: '收集项目：姓名、邮箱、公司、职位 · 目的：发送PDF链接及回复咨询 · 保留期限：自申请之日起1年。<br>您可以不同意，但这样将无法通过邮件收到PDF。',
      privacy: '隐私政策', news: '[可选] 通过邮件接收新报告与课程的消息。', submit: '发送给我',
      badEmail: '请检查邮箱地址。', missing: '请填写姓名、邮箱、公司和职位。', noAgree: '请同意收集和使用个人信息。',
      sending: '正在发送…', sent: (e) => `已发送至${e}。请查看收件箱（包括垃圾邮件文件夹）。`,
      notReady: '邮件发送功能将在网站正式开放前接通。', failed: '发送失败，请稍后再试。',
    },
  }[lang];
  let dlg, form, status, submit, opened = 0, lastTrigger;

  function build() {
    dlg = document.createElement('dialog');
    dlg.className = 'pdf-dialog';
    dlg.setAttribute('aria-labelledby', 'pdf-dialog-title');
    dlg.innerHTML = `
      <form method="dialog" class="pdf-close-row"><button class="pdf-close" aria-label="${S.close}"><span aria-hidden="true"></span></button></form>
      <form class="pdf-form" novalidate>
        <p class="pdf-eyebrow">${S.eyebrow}</p>
        <h2 id="pdf-dialog-title" class="pdf-title"></h2>
        <p class="pdf-lede">${S.lede}</p>
        <input type="hidden" name="doc">
        <div class="pdf-fields">
          <label class="pdf-field"><span>${S.name}</span><input name="name" autocomplete="name" maxlength="40" required></label>
          <label class="pdf-field"><span>${S.email}</span><input type="email" name="email" autocomplete="email" maxlength="120" required placeholder="name@company.com"></label>
          <label class="pdf-field"><span>${S.company}</span><input name="company" autocomplete="organization" maxlength="80" required></label>
          <label class="pdf-field"><span>${S.position}</span><input name="position" autocomplete="organization-title" maxlength="60" required></label>
        </div>
        <div class="pdf-consent">
          <label class="pdf-check"><input type="checkbox" name="agree" required><span>${S.agree}</span></label>
          <p class="pdf-consent-note">${S.note} <a href="privacy.html" target="_blank" rel="noopener">${S.privacy}</a></p>
          <label class="pdf-check"><input type="checkbox" name="news"><span>${S.news}</span></label>
        </div>
        <input type="text" name="website" class="pdf-hp" tabindex="-1" autocomplete="off" aria-hidden="true">
        <button type="submit" class="filled-link pdf-submit">${S.submit}</button>
        <p class="pdf-status" role="status" aria-live="polite"></p>
      </form>`;
    document.body.appendChild(dlg);
    form = dlg.querySelector('.pdf-form');
    status = dlg.querySelector('.pdf-status');
    submit = dlg.querySelector('.pdf-submit');
    dlg.addEventListener('click', (e) => { if (e.target === dlg) dlg.close(); });
    dlg.addEventListener('close', () => { document.body.classList.remove('pdf-open'); lastTrigger?.focus(); });
    form.addEventListener('submit', send);
  }

  function say(text, kind) { status.textContent = text; status.className = 'pdf-status' + (kind ? ' is-' + kind : ''); }

  function open(key, trigger) {
    if (!dlg) build();
    lastTrigger = trigger;
    form.reset();
    form.elements.doc.value = key;
    dlg.querySelector('.pdf-title').innerHTML = DOCS[key];
    say('');
    submit.disabled = false;
    submit.hidden = false;
    form.querySelectorAll('input:not([type=hidden])').forEach((i) => { i.disabled = false; i.removeAttribute('aria-invalid'); });
    opened = Date.now();
    document.body.classList.add('pdf-open');
    dlg.showModal();
  }

  async function send(e) {
    e.preventDefault();
    const fd = new FormData(form);
    const need = ['name', 'email', 'company', 'position'];
    let bad = null;
    need.forEach((n) => {
      const el = form.elements[n];
      const v = String(fd.get(n) || '').trim();
      const wrong = !v || (n === 'email' && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v));
      el.toggleAttribute('aria-invalid', wrong);
      if (wrong && !bad) bad = el;
    });
    if (bad) { say(bad.name === 'email' && bad.value ? S.badEmail : S.missing, 'error'); bad.focus(); return; }
    if (!fd.get('agree')) { say(S.noAgree, 'error'); form.elements.agree.focus(); return; }

    submit.disabled = true;
    say(S.sending);
    try {
      const res = await fetch('/api/pdf-request', {
        method: 'POST',
        headers: { 'content-type': 'application/json' },
        body: JSON.stringify({ ...Object.fromEntries(fd), agree: true, news: fd.get('news') === 'on', elapsed: Date.now() - opened, page: location.pathname, lang }),
      });
      const data = await res.json().catch(() => ({}));
      if (res.ok && data.ok) {
        if (window.gtag) gtag('event', 'generate_lead', { pdf_doc: fd.get('doc') || '', page_lang: lang });
        say(S.sent(fd.get('email')), 'ok');
        submit.hidden = true;
        form.querySelectorAll('input').forEach((i) => { i.disabled = true; });
        return;
      }
      if (data.reason === 'not_configured') { say(S.notReady, 'error'); submit.disabled = false; return; }
      throw new Error(data.reason || res.status);
    } catch {
      say(S.failed, 'error');
      submit.disabled = false;
    }
  }

  document.addEventListener('click', (e) => {
    const t = e.target.closest('[data-pdf]');
    if (!t || !DOCS[t.dataset.pdf] || !window.HTMLDialogElement) return;
    e.preventDefault();
    open(t.dataset.pdf, t);
  });
})();
