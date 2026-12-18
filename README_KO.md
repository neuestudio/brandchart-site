# BrandChart 웹사이트 · 에이전시 전달 문서

언바운드오리진이 운영하는 브랜드차트 웹사이트의 반응형 HTML·CSS·JavaScript 원본과 배포 파일입니다. 별도 프레임워크나 패키지 설치 없이 실행할 수 있습니다. 웹·모바일은 같은 소스에서 화면 폭에 맞게 바뀝니다.

이번 정리의 핵심은 **“브랜드, 다르게 해볼까요?”**와 **“이야기해요 ↗”**입니다. 언바운드오리진과 세 브랜드의 관계도는 브랜드를 한 번씩 표시하고, 세 관계를 짧은 손글씨와 화살표로 연결합니다. 과거 비교 시안·모션 그래프·서체 스터디는 전달 범위에서 제외했습니다.

PDF는 화면 검토용이며 메뉴·필터·탭·펼치기·모션은 실행된 웹에서 확인합니다.

총 **39개 파일**입니다: HTML 9개, 본문 원본 8개, CSS 5개, JavaScript 4개, 자산·폰트·라이선스 10개, 생성 스크립트 1개, README 1개, 검증용 SHA256 목록 1개.

## 실행·배포

Python 3 환경에서 이 문서가 있는 폴더로 이동해 실행합니다. 환경에 따라 `python` 대신 `python3`를 사용합니다.

```bash
python build-pages.py
python -m http.server 8000 --directory dist
```

브라우저에서 `http://localhost:8000/`을 엽니다. 서버 종료는 `Ctrl+C`입니다. 배포할 때는 **`dist/`를 웹 루트**로 지정하고 하위 경로·파일명을 유지합니다. npm, Node 빌드, 데이터베이스는 필요하지 않습니다.

## 페이지와 수정 위치

| URL | 본문 원본 · `page-parts/` | 내용 |
| --- | --- | --- |
| `index.html` | `home.main.html` | 홈: 슬로건, 관점, 리포트, 인사이트·수업, 대화 제안 |
| `perspective.html` | `home.main.html` | 홈과 동일한 콘텐츠의 기존 주소 |
| `publications.html` | `publications.main.html` | 리포트 목록·종류별 필터 |
| `report.html` | `report.main.html` | 창간호 소개·24개 질문·PDF 연결 |
| `insight.html` | `insight.main.html` | 아이코닉브랜드 인사이트·목차·PDF 연결 |
| `school.html` | `school.main.html` | 주제별 강의·산업별 수업·PDF 연결 |
| `about.html` | `about.main.html` | 소개·운영법인·세 브랜드의 역할 |
| `relationship.html` | `relationship.main.html` | 언바운드오리진과 세 브랜드의 관계도 |
| `contact.html` | `contact.main.html` | 문의 유형·이메일 작성·주소 복사 |

본문 수정은 `page-parts/`에서 합니다. `build-pages.py` 실행 시 `dist/*.html`이 덮어써집니다. CSS·JavaScript는 `dist/` 파일이 원본입니다.

| 수정할 항목 | 파일 |
| --- | --- |
| 공통 메뉴·헤더·푸터, 페이지 제목·설명 | `build-pages.py` |
| 홈 레이아웃·글꼴·로고 크기·UI 기본 색 | `dist/perspective.css` |
| 내부 페이지 공통·푸터·세 서비스 컬러닷 | `dist/interior.css` |
| 리포트 목록·창간호 상세 | `dist/publications.css`, `dist/publications.js` |
| 인사이트·수업 디자인, 수업 탭 | `dist/learning.css`, `dist/learning.js` |
| 관계도·손글씨 | `dist/relationship.css` |
| 모바일 메뉴·홈 포인터 모션 | `dist/perspective.js` |
| 문의 유형별 문구·메일 제목·본문·주소 | `dist/contact.js`, `page-parts/contact.main.html` |

문의 주소를 바꾸면 소스 전체의 `contact@iconicbrand.com`도 함께 검색·수정합니다. 관계도는 공통 헤더·푸터 없이 독립된 지면으로 구성했습니다.

## 디자인 기준

국문·영문 본문과 UI는 **Wanted Sans**(`WantedSansVariable.woff2`, CSS 굵기 100–900)입니다. 관계도 주석은 나눔손글씨 **‘다시 시작해’**(`NanumDaSiSiJagHae.woff`, CSS 이름 `Dasi Hand`)입니다. 폰트는 외부 CDN 없이 자체 호스팅합니다.

로고를 서체로 다시 입력하지 마세요. 브랜드차트는 `brandchart-wordmark.svg`를 CSS 마스크로 사용하고, 언바운드오리진은 `unboundorigin-wordmark.png`의 가로세로 비율을 유지합니다.

운영 주체의 표기는 **운영법인**으로 통일합니다. 소개 페이지는 운영법인 영역(`.about-family`, `#F2F2F2`)과 세 브랜드 영역(`.about-services`, `#FFFFFF`)을 서로 다른 섹션으로 분리했습니다.

소개문 두 문장은 `.lede-sentence` 블록으로 분리하고, 문장 안의 의미 단위는 `.copy-phrase`의 `inline-block`으로 묶어 “기업과”만 따로 남는 줄바꿈을 방지합니다. 운영법인 설명은 **“기업과 도시의 브랜드 성장을 이끕니다.”**를 사용합니다.

소개 페이지의 언바운드오리진 로고는 본문에 **한 번만** 표시합니다. 소개 페이지 푸터에서는 운영법인 로고 블록과 세 브랜드 설명을 제외해 반복을 막습니다. 다른 일반 페이지는 푸터에 운영법인 이름과 실제 로고를 유지하고, 관계도는 본문 로고 한 번과 독립 지면 구성을 유지합니다. 저작권 문구 `© UnboundOrigin`은 별도 정보로 남깁니다.

| 용도 | 값 |
| --- | --- |
| 브랜드차트 닷 | `#3F70CF` |
| 아이코닉브랜드 닷 · 버밀리언 | `#E45332` |
| 언바운드스쿨 닷 | `#FADA5F` |
| 본문·현재 공통 로고 / 바탕 | `#111111` / `#FFFFFF` |
| 보조 텍스트 / 기본 구분선 | `#666666` / `#DEDEDE` |
| UI 포인트 · 링크·포커스·홈 마침표 | `#1F65A9` |

서비스닷은 `interior.css`의 `--brand-chart`, `--brand-iconic`, `--brand-school`로 관리합니다. UI 포인트 `--blue`와 브랜드차트 닷은 별도 값입니다. 이름·역할을 함께 표시해 닷 색상에만 의미를 맡기지 않습니다.

`assets/FONT-LICENSE.txt`와 `assets/Nanum-Handwriting-LICENSE.txt`의 SIL Open Font License 1.1 고지를 유지해주세요. 이 라이선스는 폰트에 해당하며 로고·이미지·리포트에 대한 사용 권한까지 뜻하지 않습니다.

## 실제 동작과 자료

- 모바일 메뉴: 열기·닫기, Esc, 키보드 포커스 이동·복귀.
- 홈 모션: 마우스 위치에 따라 `Why.`가 수평으로 최대 약 15px 이동. 터치 환경과 동작 감소 설정에서는 정지합니다.
- 리포트: 종류별 필터·결과 수·`?type=` 주소 반영, 24개 질문 펼치기·접기.
- 수업: 주제/산업 탭과 강의 내용 펼치기. 탭은 방향키·Home·End로도 이동합니다.
- 문의: `?topic=project`, `education`, `publication`에 따라 안내와 이메일 제목·본문을 바꿉니다. `mailto:`로 이메일 앱을 열며, 주소 복사도 제공합니다.

현재 리포트 미리보기는 정적 이미지입니다. 기존 시안의 차트 애니메이션은 포함하지 않습니다.

| 다운로드 자료 | 파일 · `dist/assets/` |
| --- | --- |
| 브랜드차트 창간호 · 한국어 59쪽 | `brandchart-01-ko.pdf` |
| 아이코닉브랜드 인사이트 · 한국어 13쪽 | `iconicbrand-insights-01-ko.pdf` |
| 언바운드스쿨 소개 · 한국어 14쪽 | `unboundschool-current-ko.pdf` |

PDF를 교체하면 목차 링크의 `#page=숫자`도 확인합니다. 특정 페이지로 이동하는 동작은 방문자의 PDF 뷰어에 따라 다를 수 있습니다. 이 자료는 웹 다운로드용 PDF이며 리포트 원래 편집 파일은 아닙니다.

## 운영 단계에서 연결할 것

- **이메일**: 현재 수신 주소는 `contact@iconicbrand.com`입니다. 실제 메일함 수신을 확인해주세요. 서버 접수 폼·자동응답·CRM은 구현되어 있지 않습니다.
- **호스팅**: `brandchart.com` 도메인·HTTPS를 연결하고, 운영 주소에 맞춰 sitemap·robots.txt·canonical·공유 이미지를 설정합니다. 기본 페이지 제목·설명은 포함되어 있습니다.
- **주소 정리**: `perspective.html`은 홈의 중복 주소입니다. 운영 시 `/`로 리디렉션하거나 canonical을 지정할 수 있습니다.
- **콘텐츠 관리**: 현재 HTML로 관리합니다. CMS·회원·결제·구독·검색 기능, 외국어 페이지 및 영어·중국어 PDF 연결은 포함하지 않습니다.

패키지는 최종 페이지와 사용 자산만 담습니다. 작업 캐시·Git 메타데이터·배포 계정 정보는 포함하지 않습니다.
