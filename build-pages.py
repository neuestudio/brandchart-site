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

# ── 언어별 공통 문구 (2026-12 뉴브스: 영문 /en/, 중문 /zh/ 추가) ──
T = {
 'ko': dict(nav=[('publications.html','리포트'),('school.html','수업'),('about.html','소개')], contact='문의', skip='본문으로 바로가기',
            home_label='브랜드차트 홈', main_menu='주요 메뉴', mobile_menu='모바일 메뉴', menu='메뉴', footer_menu='하단 메뉴', home='홈',
            brands_label='브랜드와 역할',
            brands=[('bc','브랜드차트','브랜드 리포트','publications.html'),('ic','아이코닉브랜드','브랜드컨설팅','contact.html?topic=project'),('us','언바운드스쿨','브랜드 수업','school.html')],
            privacy='개인정보 처리방침', trademark='UnboundOrigin, BRANDCHART는 언바운드오리진(주)의 등록상표입니다.', operator='운영법인',
            desc='{title} — 브랜드를 새롭게 봅니다. 브랜드차트(BrandChart).', locale='ko_KR', site='브랜드차트',
            home_title='브랜드차트 BrandChart — 브랜드를 새롭게 봅니다',
            home_desc='브랜드차트(BrandChart)는 언바운드오리진이 발행하는 브랜드 리포트입니다. 기업과 도시, 문화의 브랜드를 새로운 관점으로 보고, 데이터에서 찾은 차이와 연결을 나눕니다.'),
 'en': dict(nav=[('publications.html','Reports'),('school.html','Courses'),('about.html','About')], contact='Contact', skip='Skip to content',
            home_label='BrandChart home', main_menu='Main menu', mobile_menu='Mobile menu', menu='Menu', footer_menu='Footer menu', home='Home',
            brands_label='Brands and roles',
            brands=[('bc','BrandChart','Brand reports','publications.html'),('ic','Iconicbrand','Brand consulting','contact.html?topic=project'),('us','UnboundSchool','Brand courses','school.html')],
            privacy='Privacy Policy', trademark='UnboundOrigin and BRANDCHART are registered trademarks of UnboundOrigin Co., Ltd.', operator='Operated by',
            desc='{title} — Seeing brands in a new light. BrandChart.', locale='en_US', site='BrandChart',
            home_title='BrandChart — Seeing brands in a new light',
            home_desc='BrandChart is a brand report published by UnboundOrigin. We look at brands in business, cities and culture from new perspectives, and share the differences and connections we find in data.'),
 'zh': dict(nav=[('publications.html','报告'),('school.html','课程'),('about.html','关于我们')], contact='联系我们', skip='跳到正文',
            home_label='BrandChart首页', main_menu='主菜单', mobile_menu='移动端菜单', menu='菜单', footer_menu='页脚菜单', home='首页',
            brands_label='品牌与角色',
            brands=[('bc','BrandChart','品牌报告','publications.html'),('ic','Iconicbrand','品牌咨询','contact.html?topic=project'),('us','UnboundSchool','品牌课程','school.html')],
            privacy='隐私政策', trademark='UnboundOrigin、BRANDCHART是UnboundOrigin Co., Ltd.的注册商标。', operator='运营公司',
            desc='{title} — 以新视角看品牌。BrandChart。', locale='zh_CN', site='BrandChart',
            home_title='BrandChart — 以新视角看品牌',
            home_desc='BrandChart是UnboundOrigin发行的品牌报告。我们以新的视角观察企业、城市与文化中的品牌，用数据分享我们发现的差异与联系。'),
}
LANGS = [('ko','KO','한국어'),('en','EN','English'),('zh','中文','中文')]   # 언어 전환 메뉴 순서
HTML_LANG = {'ko':'ko','en':'en','zh':'zh-Hans'}                           # <html lang>·hreflang 값
SWITCH_LABEL = {'ko':'언어 선택','en':'Language','zh':'语言'}
def P(lang): return '' if lang == 'ko' else '../'            # 공유 자원(css·js·assets) 경로 앞붙이
def url_of(filename, lang):
    stem = '' if filename in ('index.html','perspective.html') else filename[:-5]
    return SITE + ('/' if lang == 'ko' else f'/{lang}/') + stem
def switch_href(filename, lang, to):                           # 같은 페이지의 다른 언어
    target = '' if filename in ('index.html','perspective.html') else filename
    return P(lang) + ('' if to == 'ko' else to + '/') + target

def navlinks(current, lang, mobile=False):
    t = T[lang]
    items = t['nav'] + ([('contact.html', t['contact'])] if mobile else [])
    return ''.join(f'<a href="{href}"'+(' aria-current="page"' if href==current or (current in ['report.html','insight.html'] or current.startswith('report-')) and href=='publications.html' else '')+f'>{label}</a>' for href,label in items)
def header(current, lang):
    t = T[lang]
    sw = (f'<nav class="lang-switch" aria-label="{SWITCH_LABEL[lang]}">' +
          ''.join(f'<a href="{switch_href(current, lang, code)}" lang="{HTML_LANG[code]}" hreflang="{HTML_LANG[code]}" aria-label="{full}">{short}</a>' for code, short, full in LANGS if code != lang) + '</nav>')
    return f'''<a class="skip-link" href="#main">{t['skip']}</a>
<header class="site-header"><a class="wordmark" href="index.html" aria-label="{t['home_label']}"></a><nav class="desktop-nav" aria-label="{t['main_menu']}">{navlinks(current, lang)}</nav><a class="header-contact" href="contact.html" {'aria-current="page"' if current=='contact.html' else ''}>{t['contact']}</a>{sw}<button class="menu-toggle" type="button" aria-expanded="false" aria-controls="mobile-menu">{t['menu']}<span class="menu-lines" aria-hidden="true"></span></button></header>
<nav class="mobile-menu" id="mobile-menu" aria-label="{t['mobile_menu']}" hidden>{navlinks(current, lang, True)}<p>Turn to Why.</p></nav>'''
def footer(lang):
    t = T[lang]; en = '' if lang == 'ko' else ' en'          # 영문·중문은 브랜드명을 영문 워드마크로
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
 'zh': {
  'index.html':('home','Turn to Why.','',''),
  'about.html':('about','关于我们','',''),
  'contact.html':('contact','联系我们','','contact.js'),
  'publications.html':('publications','报告','publications.css','publications.js'),
  'report.html':('report','换个问题，会看见什么？','publications.css','publications.js'),
  'insight.html':('insight','Iconicbrand Insights','learning.css','learning.js'),
  'school.html':('school','UnboundSchool · 品牌课程','learning.css','learning.js'),
  'relationship.html':('relationship','一家公司，三个品牌','relationship.css',''),
  'privacy.html':('privacy','隐私政策','',''),
 },
}
def esc(t):
    return t.replace('&','&amp;').replace('"','&quot;').replace('<','&lt;').replace('>','&gt;')
def jsonld(lang):                                              # 홈 전용: 구글 사이트 이름·조직 정보
    t = T[lang]; home = url_of('index.html', lang)
    data = {'@context':'https://schema.org','@graph':[
        {'@type':'WebSite','@id':home+'#website','url':home,'name':t['site'],
         'alternateName':[n for n in ['브랜드차트','BrandChart','BRANDCHART'] if n != t['site']],'inLanguage':HTML_LANG[lang],
         'publisher':{'@id':SITE+'/#organization'}},
        {'@type':'Organization','@id':SITE+'/#organization','name':'브랜드차트','alternateName':['BrandChart','BRANDCHART'],'url':SITE+'/',
         'logo':SITE+'/assets/brandchart-logo-512.png','email':'contact@iconicbrand.com',
         'parentOrganization':{'@type':'Organization','name':'UnboundOrigin Co., Ltd.','alternateName':'언바운드오리진'}}]}
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False, separators=(',',':')) + '</script>'
GA_ID = 'G-WMFDCSJPC4'
# 구글 애널리틱스: 실제 주소(brandchart.com)에서만 불러온다 — 미리보기·brandchart.gabia.io·로컬 방문은 집계하지 않는다
GA = ("<script>if(location.hostname==='brandchart.com'){window.dataLayer=window.dataLayer||[];window.gtag=function(){dataLayer.push(arguments)};"
      f"gtag('js',new Date());gtag('config','{GA_ID}');var g=document.createElement('script');g.async=true;"
      f"g.src='https://www.googletagmanager.com/gtag/js?id={GA_ID}';document.head.appendChild(g)}}</script>")

NAVER = '<meta name="naver-site-verification" content="9f063dbe350b8fc8316e7ecd48d6e46553c9c44b">'   # 네이버 서치어드바이저 소유 확인

def seo(filename,title,desc,image,lang):
    url = url_of(filename, lang)
    alt = ''
    if filename != 'perspective.html':
        alt = (''.join(f'<link rel="alternate" hreflang="{HTML_LANG[l]}" href="{url_of(filename,l)}">' for l,_,_ in LANGS) +
               f'<link rel="alternate" hreflang="x-default" href="{url_of(filename,"ko")}">')
    icons = (f'<link rel="icon" href="{P(lang)}favicon.svg" type="image/svg+xml"><link rel="icon" href="{P(lang)}favicon-48.png" sizes="48x48" type="image/png">'
             f'<link rel="apple-touch-icon" href="{P(lang)}apple-touch-icon.png">')
    return (GA + NAVER + f'<link rel="canonical" href="{url}">{alt}{icons}<meta property="og:type" content="website"><meta property="og:site_name" content="{T[lang]["site"]}"><meta property="og:locale" content="{T[lang]["locale"]}">'
            f'<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{url}">'
            f'<meta property="og:image" content="{SITE}/{image}"><meta name="twitter:card" content="summary_large_image">'
            + (jsonld(lang) if filename == 'index.html' else ''))

def build(filename,title,body,css,js,desc=None,image='assets/report-preview.jpg',lang='ko'):
    p = P(lang)
    is_home = filename in ('index.html','perspective.html')
    desc = desc or (T[lang]['home_desc'] if is_home else T[lang]['desc'].format(title=title))
    title = T[lang]['home_title'] if is_home else f'{title} — {T[lang]["site"]}' 
    extra=''.join(f'<link rel="stylesheet" href="{p}{c}">\n' for c in css.split())+(f'<script src="{p}{js}" defer></script>\n' if js else '')
    page_header = header(filename, lang) if filename != 'relationship.html' else f'<a class="skip-link" href="#main">{T[lang]["skip"]}</a>'
    page_footer = footer(lang) if filename != 'relationship.html' else ''
    if filename == 'about.html':
        page_footer = re.sub(r'<div class="footer-organization".*?</div></div>', '', page_footer)
        page_footer = re.sub(r'<p class="footer-parent">.*?</p>', '', page_footer)
        page_footer = page_footer.replace('class="site-footer"', 'class="site-footer site-footer--about"')
    page_script = f'<script src="{p}perspective.js" defer></script>' if filename != 'relationship.html' else ''
    html=f'''<!doctype html>
<html lang="{HTML_LANG[lang]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#ffffff"><meta name="description" content="{esc(desc)}"><title>{esc(title)}</title>{seo(filename,title,desc,image,lang)}<link rel="preload" href="{p}assets/WantedSansVariable.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="{p}perspective.css"><link rel="stylesheet" href="{p}interior.css"><link rel="stylesheet" href="{p}brand-v42.css"><link rel="stylesheet" href="{p}pdf-request.css"><script src="{p}pdf-request.js" defer></script>{page_script}{extra}</head><body>{page_header}\n{body}\n{page_footer}</body></html>'''
    out = dist if lang == 'ko' else dist / lang
    out.mkdir(exist_ok=True)
    (out/filename).write_text(html)
    print('Built:', ('' if lang=='ko' else lang+'/')+filename)

# ── 질문별 상세 (report-01 ~ report-24) · data/charts.json · charts-en.json · charts-zh.json ──
Q = {
 'ko': dict(file='charts.json', back='이번 호의 질문', issue='브랜드차트 No.01', answer='차트가 보여주는 것', chart='차트', zoom='차트 크게 보기, 새 창',
            pdf='PDF 받기 · {page}쪽', pdfkey='brandchart-01', notes='분석 조건과 한계', sources='자료 출처', newwin=' 새 창',
            credit='재구성·계산: 브랜드차트. 인용할 때는 브랜드차트·원출처·조건을 함께 적어 주세요.', pager='이전·다음 질문', prev='이전 질문 {id}', next='다음 질문 {id}',
            view='차트와 출처 보기', img=''),
 'en': dict(file='charts-en.json', back='Questions in this issue', issue='BrandChart No.01', answer='What the chart shows', chart='Chart', zoom='Open the chart at full size, new window',
            pdf='Get the PDF · p. {page}', pdfkey='brandchart-01-en', notes='Conditions and limitations', sources='Sources', newwin=' new window',
            credit='Reconstructed and calculated by BRANDCHART. When citing, please credit BRANDCHART, the original source and the conditions.', pager='Previous and next questions', prev='Previous question {id}', next='Next question {id}',
            view='View chart and sources', img='en/'),
 'zh': dict(file='charts-zh.json', back='本期的问题', issue='BrandChart No.01', answer='图表显示', chart='图表', zoom='在新窗口中查看大图',
            pdf='获取PDF · 第{page}页', pdfkey='brandchart-01-zh', notes='分析条件与局限', sources='资料来源', newwin='（新窗口）',
            credit='由BrandChart重构并计算。引用时请一并注明BrandChart、原始资料来源与分析条件。', pager='上一个与下一个问题', prev='上一个问题 {id}', next='下一个问题 {id}',
            view='查看图表与来源', img='zh/'),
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

def question_list(lang):                                       # 영문·중문 리포트 목록용 (국문은 page-parts에 손으로 씀)
    q = Q[lang]; groups = {}
    for c in charts[lang]: groups.setdefault(c['axisLabel'], []).append(c)
    out = ''
    for label, cs in groups.items():
        items = ''.join(f'<li class="report-question{" report-extra-question" if n>1 else ""}"><a href="report-{c["id"]}.html"><span class="report-q-number">{c["id"]}</span><span class="report-q-title">{esc(c["question"])}</span><span class="report-q-page">{q["view"]}</span></a></li>' for n,c in enumerate(cs))
        out += f'<div class="report-question-group"><h3>{label}</h3><ol>{items}</ol></div>'
    return out

for lang, table in pages.items():
    base = parts if lang == 'ko' else parts / lang
    for filename,(part,title,css,js) in table.items():
        path = base/f'{part}.main.html'
        if not path.exists():
            print('Waiting:', path.relative_to(root))
            continue
        body = path.read_text().replace('{{QUESTIONS}}', question_list(lang))
        build(filename,title,body,css,js,lang=lang,image='assets/report-preview.jpg' if lang=='ko' else f'assets/report-preview-{lang}.jpg')
    for i,c in enumerate(charts[lang]):
        build(f'report-{c["id"]}.html', c['question'], question_page(i,c,lang), 'publications.css question.css', '', desc={'en':f'{c["title"]} {c["support"]}','zh':f'{c["title"]}。{c["support"]}'}.get(lang, f'{c["title"]}. {c["support"]}'),
              image=f'assets/charts/{Q[lang]["img"]}{c["id"]}.webp', lang=lang)

# ── sitemap ──
paths = ['','publications','report']+[f'report-{c["id"]}' for c in charts['ko']]+['insight','school','about','relationship','contact','privacy']
urls = [SITE+'/'+x for x in paths] + [SITE+f'/{l}/'+x for l in ('en','zh') for x in paths]
(dist/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{u}</loc></url>\n' for u in urls)+'</urlset>\n')
