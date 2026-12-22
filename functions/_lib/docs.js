// 메일로 보내는 PDF 목록. 키는 페이지 버튼의 data-pdf 값과 같다. 파일은 dist/files/ 에 둔다.
// title = 한국어 메일 제목, titleEn·titleZh = 영문·중문 페이지에서 신청했을 때의 메일 제목
export const DOCS = {
  'brandchart-01': {
    title: '브랜드차트 창간호 · 질문을 바꾸면 무엇이 보일까?',
    titleEn: 'BrandChart No.01 (Korean) · What comes into view when we change the question?',
    file: 'brandchart-01-ko.pdf',
    back: '/report',
  },
  'insight-01': {
    title: '아이코닉브랜드 인사이트 · 화면이 좋아지면 누구의 이름이 빛나는가',
    titleEn: 'Iconicbrand Insights (Korean) · As Displays Improve, Whose Name Shines?',
    file: 'iconicbrand-insights-01-ko.pdf',
    back: '/insight',
  },
  school: {
    title: '언바운드스쿨 · 브랜드 수업 안내서',
    titleEn: 'UnboundSchool · Brand Course Guide (Korean)',
    file: 'unboundschool-current-ko.pdf',
    back: '/school',
  },
  'school-en': {
    title: '언바운드스쿨 영문판 · Brand Lectures',
    titleEn: 'UnboundSchool · Brand Lectures',
    file: 'unboundschool-current-en.pdf',
    back: '/en/school',
  },
  'brandchart-01-en': {
    title: '브랜드차트 창간호 영문판 · What comes into view when we change the question?',
    titleEn: 'BrandChart No.01 · What comes into view when we change the question?',
    file: 'brandchart-01-en.pdf',
    back: '/en/report',
  },
  'insight-01-en': {
    title: '아이코닉브랜드 인사이트 영문판 · As Displays Improve, Whose Name Shines?',
    titleEn: 'Iconicbrand Insights · As Displays Improve, Whose Name Shines?',
    file: 'iconicbrand-insights-01-en.pdf',
    back: '/en/insight',
  },
  'brandchart-01-zh': {
    title: '브랜드차트 창간호 중문판 · 换个问题，会看见什么？',
    titleZh: 'BrandChart No.01 · 换个问题，会看见什么？',
    file: 'brandchart-01-zh.pdf',
    back: '/zh/report',
  },
  'insight-01-zh': {
    title: '아이코닉브랜드 인사이트 중문판 · 屏幕越来越好，谁的名字因此闪耀？',
    titleZh: 'Iconicbrand Insights · 屏幕越来越好，谁的名字因此闪耀？',
    file: 'iconicbrand-insights-01-zh.pdf',
    back: '/zh/insight',
  },
  'school-zh': {
    title: '언바운드스쿨 중문판 · 课程总览',
    titleZh: 'UnboundSchool · 课程总览',
    file: 'unboundschool-current-zh.pdf',
    back: '/zh/school',
  },
};
export const LINK_DAYS = 7;
