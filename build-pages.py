from pathlib import Path
import re, json

SITE = 'https://brandchart.com'  # 운영 주소 (canonical·공유 정보)
root = Path(__file__).parent
dist = root / 'dist'
parts = root / 'page-parts'
parts.mkdir(exist_ok=True)
home = parts / 'home.main.html'
if not home.exists():
    source = (dist / 'perspective.html').read_text()
    home.write_text(re.search(r'  <main id="main">[\s\S]*?  </main>', source).group())

# ── 언어별 공통 문구 (2026-12 뉴브스: 영문 /en/ 추가) ──
T = {
 'ko': dict(nav=[('publications.html','리포트'),('school.html','수업'),('about.html','소개')], contact='문의', skip='본문으로 바로가기',
            home_label='브랜드차트 홈', main_menu='주요 메뉴', mobile_menu='모바일 메뉴', menu='메뉴', footer_menu='하단 메뉴', home='홈',
            switch=('en','EN','English'), brands_label='브랜드와 역할',
            brands=[('bc','브랜드차트','브랜드 리포트','publications.html'),('ic','아이코닉브랜드','브랜드컨설팅','contact.html?topic=project'),('us','언바운드스쿨','브랜드 수업','school.html')],
            privacy='개인정보 처리방침', trademark='UnboundOrigin, BRANDCHART는 언바운드오리진(주)의 등록상표입니다.', operator='운영법인',
            desc='{title} — 브랜드를 새롭게 봅니다. BrandChart.', locale='ko_KR'),
 'en': dict(nav=[('publications.html','Reports'),('school.html','Courses'),('about.html','About')], contact='Contact', skip='Skip to content',
            home_label='BrandChart home', main_menu='Main menu', mobile_menu='Mobile menu', menu='Menu', footer_menu='Footer menu', home='Home',
            switch=('ko','KO','한국어'), brands_label='Brands and roles',
            brands=[('bc','BrandChart','Brand reports','publications.html'),('ic','Iconicbrand','Brand consulting','contact.html?topic=project'),('us','UnboundSchool','Brand courses','school.html')],
            privacy='Privacy Policy', trademark='UnboundOrigin and BRANDCHART are registered trademarks of UnboundOrigin Co., Ltd.', operator='Operated by',
            desc='{title} — Seeing brands in a new light. BrandChart.', locale='en_US'),
}
def P(lang): return '../' if lang == 'en' else ''            # 공유 자원(css·js·assets) 경로 앞붙이
def url_of(filename, lang):
    stem = '' if filename in ('index.html','perspective.html') else filename[:-5]
    return SITE + ('/en/' if lang == 'en' else '/') + stem
def switch_href(filename, lang):                               # 같은 페이지의 다른 언어
    target = '' if filename in ('index.html','perspective.html') else filename
    return ('../' + target) if lang == 'en' else ('en/' + target)

def navlinks(current, lang, mobile=False):
    t = T[lang]
    items = t['nav'] + ([('contact.html', t['contact'])] if mobile else [])
    return ''.join(f'<a href="{href}"'+(' aria-current="page"' if href==current or (current in ['report.html','insight.html'] or current.startswith('report-')) and href=='publications.html' else '')+f'>{label}</a>' for href,label in items)
def header(current, lang):
    t = T[lang]; code, short, full = t['switch']
    sw = f'<a class="lang-switch" href="{switch_href(current, lang)}" lang="{code}" hreflang="{code}" aria-label="{full}">{short}</a>'
    return f'''<a class="skip-link" href="#main">{t['skip']}</a>
<header class="site-header"><a class="wordmark" href="index.html" aria-label="{t['home_label']}"></a><nav class="desktop-nav" aria-label="{t['main_menu']}">{navlinks(current, lang)}</nav><a class="header-contact" href="contact.html" {'aria-current="page"' if current=='contact.html' else ''}>{t['contact']}</a>{sw}<button class="menu-toggle" type="button" aria-expanded="false" aria-controls="mobile-menu">{t['menu']}<span class="menu-lines" aria-hidden="true"></span></button></header>
<nav class="mobile-menu" id="mobile-menu" aria-label="{t['mobile_menu']}" hidden>{navlinks(current, lang, True)}<p>Turn to Why.</p></nav>'''
def footer(lang):
    t = T[lang]; en = ' en' if lang == 'en' else ''
    nav = ''.join(f'<a href="{h}">{l}</a>' for h,l in [('index.html',t['home'])]+t['nav']+[('contact.html',t['contact'])])
    brands = ''.join(f'<a href="{href}"><strong class="brand-name wm{en} {k}">{name}<i class="dot" aria-hidden="true"></i></strong><span>{role}</span></a>' for k,name,role,href in t['brands'])
    return (f'<footer class="site-footer"><nav class="footer-navigation" aria-label="{t["footer_menu"]}">{nav}</nav>'
            f'<div class="footer-top"><a class="wordmark footer-wordmark" href="index.html" aria-label="{t["home_label"]}"></a><span>Turn to Why.</span></div>'
            f'<div class="footer-organization" aria-label="{t["brands_label"]}"><div class="footer-brands">{brands}</div></div>'
            f'<div class="footer-bottom"><div class="footer-legal"><a class="footer-privacy" href="privacy.html">{t["privacy"]}</a><span>© UnboundOrigin</span><span>{t["trademark"]}</span></div>'
            f'<p class="footer-parent"><span>{t["operator"]}</span><img class="unboundorigin-wordmark" src="{P(lang)}assets/unboundorigin-logo.svg" width="889" height="146" alt="UnboundOrigin"></p></div></footer>')

pages = {
 'ko': {
  'index.html':('home','Turn to Why.','',''),
  'perspective.html':('home','Turn to Why.','',''),
  'about.html':('about','소개','',''),
  'contact.html':('contact','문의','','contact.js'),
  'publications.html':('publications','리포트','publications.css','publications.js'),
  'report.html':('report','질문을 바꾸면 무엇이 보일까?','publications.css','publications.js'),
  'insight.html':('insight','아이코닉브랜드 인사이트','learning.css','learning.js'),
  'school.html':('school','언바운드스쿨 · 브랜드 수업','learning.css','learning.js'),
  'relationship.html':('relationship','브랜드, 다르게 해볼까요?','relationship.css',''),
  'privacy.html':('privacy','개인정보 처리방침','',''),
 },
 'en': {
  'index.html':('home','Turn to Why.','',''),
  'about.html':('about','About','',''),
  'contact.html':('contact','Contact','','contact.js'),
  'publications.html':('publications','Reports','publications.css','publications.js'),
  'report.html':('report','What comes into view when we change the question?','publications.css','publications.js'),
  'insight.html':('insight','Iconicbrand Insights','learning.css','learning.js'),
  'school.html':('school','UnboundSchool · Brand Courses','learning.css','learning.js'),
  'relationship.html':('relationship','One company, three brands','relationship.css',''),
  'privacy.html':('privacy','Privacy Policy','',''),
 },
}
def esc(t):
    return t.replace('&','&amp;').replace('"','&quot;').replace('<','&lt;').replace('>','&gt;')
def seo(filename,title,desc,image,lang):
    url = url_of(filename, lang)
    alt = ''
    if filename != 'perspective.html':
        alt = (f'<link rel="alternate" hreflang="ko" href="{url_of(filename,"ko")}"><link rel="alternate" hreflang="en" href="{url_of(filename,"en")}">'
               f'<link rel="alternate" hreflang="x-default" href="{url_of(filename,"ko")}">')
    return (f'<link rel="canonical" href="{url}">{alt}<meta property="og:type" content="website"><meta property="og:site_name" content="BrandChart"><meta property="og:locale" content="{T[lang]["locale"]}">'
            f'<meta property="og:title" content="{esc(title)} — BrandChart"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}">'
            f'<meta property="og:image" content="{SITE}/{image}"><meta name="twitter:card" content="summary_large_image">')

def build(filename,title,body,css,js,desc=None,image='assets/report-preview.jpg',lang='ko'):
    p = P(lang)
    desc = desc or T[lang]['desc'].format(title=title)
    extra=''.join(f'<link rel="stylesheet" href="{p}{c}">\n' for c in css.split())+(f'<script src="{p}{js}" defer></script>\n' if js else '')
    page_header = header(filename, lang) if filename != 'relationship.html' else f'<a class="skip-link" href="#main">{T[lang]["skip"]}</a>'
    page_footer = footer(lang) if filename != 'relationship.html' else ''
    if filename == 'about.html':
        page_footer = re.sub(r'<div class="footer-organization".*?</div></div>', '', page_footer)
        page_footer = re.sub(r'<p class="footer-parent">.*?</p>', '', page_footer)
        page_footer = page_footer.replace('class="site-footer"', 'class="site-footer site-footer--about"')
    page_script = f'<script src="{p}perspective.js" defer></script>' if filename != 'relationship.html' else ''
    html=f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#ffffff"><meta name="description" content="{esc(desc)}"><title>{esc(title)} — BrandChart</title>{seo(filename,title,desc,image,lang)}<link rel="preload" href="{p}assets/WantedSansVariable.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="{p}perspective.css"><link rel="stylesheet" href="{p}interior.css"><link rel="stylesheet" href="{p}brand-v42.css"><link rel="stylesheet" href="{p}pdf-request.css"><script src="{p}pdf-request.js" defer></script>{page_script}{extra}</head><body>{page_header}\n{body}\n{page_footer}</body></html>'''
    out = dist if lang == 'ko' else dist / 'en'
    out.mkdir(exist_ok=True)
    (out/filename).write_text(html)
    print('Built:', ('en/' if lang=='en' else '')+filename)

# ── 질문별 상세 (report-01 ~ report-24) · data/charts.json · data/charts-en.json ──
Q = {
 'ko': dict(file='charts.json', back='이번 호의 질문', issue='브랜드차트 No.01', answer='차트가 보여주는 것', chart='차트', zoom='차트 크게 보기, 새 창',
            pdf='PDF 받기 · {page}쪽', pdfkey='brandchart-01', notes='분석 조건과 한계', sources='자료 출처', newwin=' 새 창',
            credit='재구성·계산: 브랜드차트. 인용할 때는 브랜드차트·원출처·조건을 함께 적어 주세요.', pager='이전·다음 질문', prev='이전 질문 {id}', next='다음 질문 {id}',
            view='차트와 출처 보기', img=''),
 'en': dict(file='charts-en.json', back='Questions in this issue', issue='BrandChart No.01', answer='What the chart shows', chart='Chart', zoom='Open the chart at full size, new window',
            pdf='Get the PDF · p. {page}', pdfkey='brandchart-01-en', notes='Conditions and limitations', sources='Sources', newwin=' new window',
            credit='Reconstructed and calculated by BRANDCHART. When citing, please credit BRANDCHART, the original source and the conditions.', pager='Previous and next questions', prev='Previous question {id}', next='Next question {id}',
            view='View chart and sources', img='en/'),
}
charts = {lang: json.loads((root/'data'/q['file']).read_text()) for lang,q in Q.items()}

def question_page(i,c,lang):
    q = Q[lang]; cs = charts[lang]; p = P(lang)
    prev_c = cs[i-1] if i>0 else None
    next_c = cs[i+1] if i<len(cs)-1 else None
    scope = re.sub(r'^\d\d\s·\s','',c['scope'])
    notes = ''.join(f'<p>{esc(t)}</p>' for t in c['limitations'])
    sources = ''.join(f'<li><a href="{esc(s["url"])}" target="_blank" rel="noopener">{esc(s["label"])}<span aria-hidden="true"> ↗</span><span class="report-sr-only">{q["newwin"]}</span></a></li>' for s in c['sources'])
    img = f'{p}assets/charts/{q["img"]}{c["id"]}.webp'
    def pg(x,label,cls):
        if not x: return '<span></span>'
        return f'<a class="{cls}" href="report-{x["id"]}.html"><span class="question-pager-label">{label}</span><span class="question-pager-title">{esc(x["question"])}</span></a>'
    return f'''<main id="main" class="interior question-page">
  <section class="page-intro question-intro"><a class="page-back" href="report.html#report-contents-title">{q["back"]}</a><p class="eyebrow">{q["issue"]} · {c["axisLabel"]} · {c["id"]}</p><h1 class="question-title">{esc(c["question"])}</h1></section>
  <section class="content-section question-answer"><p class="eyebrow">{q["answer"]}</p><div class="question-answer-copy"><h2>{esc(c["title"])}</h2><p>{esc(c["support"])}</p></div></section>
  <section class="content-section question-chart" aria-label="{q["chart"]}"><figure><a href="{img}" target="_blank" rel="noopener" aria-label="{q["zoom"]}"><img src="{img}" alt="{esc(c["title"])}. {esc(c["support"])}" width="2560" height="1440"></a><figcaption><span>{esc(scope)}</span><a class="line-link" href="contact.html?topic=publication" data-pdf="{q["pdfkey"]}">{q["pdf"].format(page=c["page"])}</a></figcaption></figure></section>
  <section class="content-section question-notes"><div><h2>{q["notes"]}</h2>{notes}</div><div><h2>{q["sources"]}</h2><ul class="question-sources">{sources}</ul><p class="question-credit">{q["credit"]}</p></div></section>
  <nav class="question-pager" aria-label="{q["pager"]}">{pg(prev_c,q["prev"].format(id=prev_c['id']) if prev_c else "","question-prev")}{pg(next_c,q["next"].format(id=next_c['id']) if next_c else "","question-next")}</nav>
</main>'''

def question_list(lang):                                       # 영문 리포트 목록용 (국문은 page-parts에 손으로 씀)
    q = Q[lang]; groups = {}
    for c in charts[lang]: groups.setdefault(c['axisLabel'], []).append(c)
    out = ''
    for label, cs in groups.items():
        items = ''.join(f'<li class="report-question{" report-extra-question" if n>1 else ""}"><a href="report-{c["id"]}.html"><span class="report-q-number">{c["id"]}</span><span class="report-q-title">{esc(c["question"])}</span><span class="report-q-page">{q["view"]}</span></a></li>' for n,c in enumerate(cs))
        out += f'<div class="report-question-group"><h3>{label}</h3><ol>{items}</ol></div>'
    return out

for lang, table in pages.items():
    base = parts if lang == 'ko' else parts / 'en'
    for filename,(part,title,css,js) in table.items():
        path = base/f'{part}.main.html'
        if not path.exists():
            print('Waiting:', path.relative_to(root))
            continue
        body = path.read_text().replace('{{QUESTIONS}}', question_list(lang))
        build(filename,title,body,css,js,lang=lang,image='assets/report-preview-en.jpg' if lang=='en' else 'assets/report-preview.jpg')
    for i,c in enumerate(charts[lang]):
        build(f'report-{c["id"]}.html', c['question'], question_page(i,c,lang), 'publications.css question.css', '', desc=f'{c["title"]} {c["support"]}' if lang=='en' else f'{c["title"]}. {c["support"]}',
              image=f'assets/charts/{Q[lang]["img"]}{c["id"]}.webp', lang=lang)

# ── sitemap ──
paths = ['','publications','report']+[f'report-{c["id"]}' for c in charts['ko']]+['insight','school','about','relationship','contact','privacy']
urls = [SITE+'/'+x for x in paths] + [SITE+'/en/'+x for x in paths]
(dist/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{u}</loc></url>\n' for u in urls)+'</urlset>\n')
