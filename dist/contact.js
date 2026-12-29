(() => {
  const ko = {
    project: {role:'아이코닉브랜드 · 브랜드컨설팅', heading:'브랜드,\n다르게 해볼까요?', description:'지금 고민하는 것부터 편하게 들려주세요.', subject:'[아이코닉브랜드] 브랜드컨설팅 문의', body:'회사 · 기관명:\n담당자명:\n프로젝트의 배경과 고민:\n예상 일정:\n'},
    education: {role:'언바운드스쿨 · 브랜드 수업', heading:'배움의 주제를\n함께 정합니다.', description:'관심 있는 주제와 참여 대상, 인원, 희망 일정을 알려주세요. 목적과 일정에 맞춰 수업을 함께 정합니다.', subject:'[언바운드스쿨] 강의 · 워크숍 문의', body:'회사 · 기관명:\n담당자명:\n관심 주제:\n참여 대상 및 인원:\n희망 일정과 장소:\n'},
    publication: {role:'브랜드차트 · 브랜드 리포트', heading:'새로운 관점을\n함께 나눕니다.', description:'리포트에 관한 질문, 인용과 활용, 콘텐츠 제안이 있다면 알려주세요. 관련 리포트와 페이지를 함께 적어주시면 도움이 됩니다.', subject:'[브랜드차트] 리포트 · 콘텐츠 문의', body:'이름 · 소속:\n관련 리포트 · 페이지:\n문의 내용:\n'}
  };
  const en = {
    project: {role:'Iconicbrand · Brand consulting', heading:'Ready to see\nyour brand differently?', description:'Start with whatever is on your mind right now.', subject:'[Iconicbrand] Brand consulting inquiry', body:'Company or organization:\nYour name:\nProject background and challenges:\nExpected timeline:\n'},
    education: {role:'UnboundSchool · Brand courses', heading:'Let’s choose\nwhat to learn together.', description:'Tell us the topics you are interested in, who will attend, how many people, and your preferred dates. We will shape the course around your goals and schedule.', subject:'[UnboundSchool] Lecture or workshop inquiry', body:'Company or organization:\nYour name:\nTopics of interest:\nAudience and number of participants:\nPreferred dates and location:\n'},
    publication: {role:'BrandChart · Brand reports', heading:'Sharing\nnew perspectives.', description:'Let us know if you have questions about a report, want to cite or use it, or have a content proposal. Including the report and page helps us respond.', subject:'[BrandChart] Report or content inquiry', body:'Name and affiliation:\nReport and page:\nYour message:\n'}
  };
  const zh = {
    project: {role:'Iconicbrand · 品牌咨询', heading:'想换个角度\n看看您的品牌吗？', description:'从您现在想到的事情开始，随意聊聊就好。', subject:'[Iconicbrand] 品牌咨询', body:'公司或机构名称：\n联系人：\n项目背景与课题：\n预计时间：\n'},
    education: {role:'UnboundSchool · 品牌课程', heading:'学什么，\n我们一起来定。', description:'请告诉我们感兴趣的主题、参训对象与人数，以及希望的时间。我们会根据目的与日程，与您一起确定课程内容。', subject:'[UnboundSchool] 讲座 · 工作坊咨询', body:'公司或机构名称：\n联系人：\n感兴趣的主题：\n参训对象与人数：\n希望的时间与地点：\n'},
    publication: {role:'BrandChart · 品牌报告', heading:'一起分享\n新的视角。', description:'如对报告有疑问、希望引用或使用，或有内容方面的提议，欢迎告诉我们。写明相关报告与页码，会更便于我们回复。', subject:'[BrandChart] 报告 · 内容咨询', body:'姓名与所属机构：\n相关报告与页码：\n咨询内容：\n'}
  };
  const lang = document.documentElement.lang.startsWith('zh') ? 'zh' : document.documentElement.lang === 'en' ? 'en' : 'ko';
  const isEn = lang === 'en';
  const topics = {ko, en, zh}[lang];
  function selectTopic(key) {
    const value = topics[key] || topics.project;
    document.querySelector('#contact-role').textContent = value.role;
    const title = document.querySelector('#contact-heading');
    title.replaceChildren();
    value.heading.split('\n').forEach((line,i) => { if(i) title.append(document.createElement('br')); title.append(document.createTextNode(line)); });
    document.querySelector('#contact-description').textContent = value.description;
    document.querySelector('#contact-compose').href = `mailto:contact@iconicbrand.com?subject=${encodeURIComponent(value.subject)}&body=${encodeURIComponent(value.body)}`;
  }
  const initial = new URLSearchParams(location.search).get('topic');
  if (initial && topics[initial]) document.querySelector(`input[value="${initial}"]`).checked = true;
  selectTopic(initial || 'project');
  document.querySelectorAll('input[name="topic"]').forEach(input => input.addEventListener('change', () => selectTopic(input.value)));
  document.querySelector('#copy-email').addEventListener('click', async () => {
    const status = document.querySelector('#copy-status');
    try { await navigator.clipboard.writeText('contact@iconicbrand.com'); status.textContent={ko:'이메일 주소를 복사했습니다.',en:'Email address copied.',zh:'已复制邮箱地址。'}[lang]; }
    catch { status.textContent={ko:'위 이메일 주소를 선택해 복사해주세요.',en:'Please select and copy the email address above.',zh:'请选中上方的邮箱地址进行复制。'}[lang]; }
  });
})();
