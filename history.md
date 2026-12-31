<!-- AUTO-GENERATED-HISTORY: D:\20.git_research\scripts\daily_history\update_history.py
     매일 00:05 Windows 작업 스케줄러가 실행하여 전날 작업 요약을 ## YYYY-MM-DD 섹션으로 append.
     수동 편집 가능하지만 날짜 헤더 형식과 이 주석 블록은 유지할 것. -->

## 2026-05-21

- 출원 특허 리스트의 발명자/특허권자 표시에 한글 토글 기능 적용
- 등록 특허 카드와 출원 특허 리스트에 동일한 한글 토글 패턴 적용
- 빌드 통과 확인 후 코드 커밋 및 GitHub 저장소에 푸시

## 2026-05-22

- `update_history.py` 스크립트의 `init` 모드를 사용하여 모든 2단계 폴더에 `history.md` 파일 초기화
- `update_history.py` 스크립트를 사용하여 2026-05-21 날짜에 대한 `history.md` 업데이트 및 요약 생성
- `shleeclay.github.io` 폴더에 `history.md` 파일 수동 생성 및 Git 커밋/푸시
- `update_history.py` 스크립트와 함께 Gemini API 무료 티어 옵션을 사용하여 질문에 대한 답변 확인
- `update_history.py` 스크립트의 Google Auth 라이브러리 호환성 문제 해결 (Python 3.9 관련 경고)
- Git의 `add` 명령어를 사용하여 모든 2단계 폴더의 `history.md` 파일에 대한 초기 커밋 및 푸시 수행
- `CLAUDE.md` 및 `.env`, `.env.template` 파일 업데이트
- `project_daily_history.md` 파일 업데이트

## 2026-05-20

* 논문 표지/pdf의 파일명 규칙을 `연도_저널명(약어)_제목시작단어` 형식으로 변경하고 `public/papers/README.md`에 기록했습니다.
* 특허증 이미지 파일명 규칙을 `등록연도_기술분야_제목` 형식으로 변경하고 `public/patents/README.md`에 기록했습니다.
* 논문 카드에 3px hue 색띠 효과를 추가하고, 책 표지 경로를 연결했으며, 이미지 해상도 가이드를 추가했습니다.
* 이미지 자동 다운스케일 스크립트(`optimize-images.mjs`)를 작성하고 `package.json`의 build 스크립트에 prebuild 단계를 추가하여 이미지 최적화를 적용했습니다.
* Education/Career/Scholarships 로고 슬롯 크기를 1.5배 확대하고, 흰색 배경을 고정했습니다.
* 특허 카드뉴스 하단의 날짜에서 연도만 남기고, 발명자/특허권자를 한글로 변경했습니다.
* 논문 표지와 특허증 이미지의 깨짐 현상을 개선하기 위해 이미지 다운스케일 및 sharpen 옵션을 강화했습니다.
* 논문 카드에 Q1 하이라이트 옆에 임팩트 팩터(IF) 배지를 추가했습니다.

## 2026-05-28

*   drseunghyeonlee.com 도메인을 구매하고 GitHub Pages에 연결 완료
*   사이트 언어 전환 방식을 URL 경로 기반으로 변경 (`/` 한글, `/en` 영문)
*   논문 표지 렌더링 문제를 해결하기 위해 graphical abstract 또는 대표 figure로 교체
*   카드 컴포넌트의 hue highlight를 70% 수준으로 연하게 조정
*   다크모드에서 마우스 커서 하이라이트 강도를 70%로 낮춤
*   특허증 및 논문 표지 이미지의 hover 시 잔상 및 깨짐 현상 해결
*   책 표지 이미지의 최적화 기준 초과 여부 확인 후 추가 작업 불필요 판단
*   카드 이미지의 hover 시 `scale` 효과 제거로 잔상 문제 완전히 해결

## 2026-05-29

*   CV 작업을 위한 `cv/` 폴더 생성 및 CV 관련 파일 작성
*   연구 분야에 맞는 CV 예시 10개 수집 및 분류
*   `build_cv.py` 스크립트를 사용하여 포트폴리오 데이터를 기반으로 CV `.docx` 파일 생성
*   1저자 표시(`†`) 버그 수정 및 저자 순서 오류 교정
*   카드 이미지 파일 형식을 JPG/PNG에서 WebP로 자동 변환하는 스크립트 적용
*   WebP 변환 시 특허증 텍스트의 노이즈 문제를 해결하기 위해 sharpen 제거 및 품질 상향
*   게재 논문을 SCI(최신순) → KCI(최신순) 순서로 자동 정렬되도록 로직 추가
*   모바일 화면에서 카드가 2열로 표시되도록 변경하여 가독성 향상
*   논문 카드에 SCI/KCI 등재 구분 배지 추가
*   모바일 환경에서 섹션 접기/펼치기 기능 구현

## 2026-05-31

* 두 워크시트를 하나로 合병하여 `CV_worksheet.docx` 파일 생성
* `build_cv_worksheet.py` 스크립트 생성하여 워크시트 생성
* `CV_worksheet.docx` 파일을 검증하여 6개 파트가 정상적으로 합쳐졌는지 확인
* `treeid.svg` 로고 파일명 변경
* 경력 항목에 TREE:ID (2023.09–2025.03) 추가
* CV 영역에 "이력서 준비 중 / CV — coming soon" placeholder 표시
* 폰트를 통일하기 위해 `font-mono`를 `Pretendard`로 변경
* TREE:ID의 직무를 CEO로 수정하여 커밋 및 푸시 진행

## 2026-06-01

* `CV_worksheet.docx`에 6개 과제의 총연구비를 '① 연구비' 칸에 채움
* `build_cv.py`를 수정하여 CV를 v2로 업데이트함 (과제 섹션 제외)
* 워크시트의 예산 정보를 CV에 반영
* 컨퍼런스 발표에서 Seunghyeon Lee를 1저자로 정렬
* 특허를 Registered 7건 전부 + Pending 4건까지 모두 수록
* 온라인 강의를 "an online learning platform"으로 수정
* TREE:ID 직무를 "스타트업 대표 / Startup CEO"로 변경
* `02.projects/04.Bi-temporal_ALS_Vertical-Horizontal`와 `01.topics/04.fst_revision` 폴더를 합침

## 2026-05-30

* CV 예시 파일들을 확인하고, 두 CV의 공통 성공 패턴 및 보완점을 분석하여 제공했습니다.
* 연구과제(Research Projects) 항목에 대한 구체적인 보완 사항을 상세히 안내하고, 채워넣을 템플릿을 제공했습니다.
* `cv/CV_projects_worksheet.docx` 파일을 생성하여 연구과제 정보 작성을 위한 워크시트를 제공했습니다.
* `cv/CV_worksheet_other_parts.docx` 파일을 생성하여 학위·논문, 출판 파이프라인, 수상·명예 등 기타 CV 항목 작성을 위한 워크시트를 제공했습니다.
* Google Scholar, ORCID, LinkedIn 프로필 링크를 `site.json`에 추가하고 웹사이트에 반영했습니다.
* GitHub 자리를 CV 다운로드 버튼으로 교체하고, 필요한 폴더 및 README를 생성했습니다.
* 다크모드에서 "Get in Touch" 버튼의 가시성 문제를 해결하여 라이트모드와 동일한 위계로 보이도록 수정했습니다.
* 라이트모드 Contact 섹션의 색상 블록이 다크모드 컬러 위계로 보이는 문제를 수정하여 라이트모드에 맞는 밝은 디자인으로 변경했습니다.
* `99.refs` 폴더의 역할과 기능 설명을 포함하여 claude.md와 history.md 파일의 부재에 대한 설명을 제공했습니다.

## 2026-06-08

무엇을 도와드릴까요?

말씀하신 메시지에는 "아래는 2026-06-08 작업 요약입니다"라는 안내만 있고, **실제 요약 내용과 요청하실 작업이 빠져 있습니다.** 아마 붙여넣기가 누락된 것 같습니다.

다음 중 어떤 것을 원하시는지 알려주시면 바로 진행하겠습니다:

- **요약 내용을 다시 붙여넣기** — 그 내용을 검토하고 다음 작업을 이어서 진행
- **해당 폴더에서 작업 이어가기** — `01.topics/21.shleeclay.github.io` 폴더에서 하실 일을 알려주시면 시작 (참고: 현재 작업 디렉터리가 `C:\Users\claylee`이고 git 저장소가 아닌 것으로 감지됩니다)
- **특정 질문에 답변** — 그날 작업에 대해 궁금하신 점

참고로 해당 폴더가 보이지 않습니다. 경로를 확인하거나 전체 경로를 알려주시겠어요?

## 2026-06-02

- site.json 학회 발표 16건의 저자 순서를 이승현 1순위로 재정렬 (특허 inventors 목록은 보존)
- build_cv.py CV 학회 섹션을 국제 발표만 포함하도록 변경 (개인 11건 + 단체 2건 team 표기, 국내 10건은 요청 시 제공으로 요약)
- citations 폴더 구조 생성 및 게재 9편을 출판 오름차순으로 정리한 마스터 `publications.bib` 작성 (Crossref 자동 취득 + KOSERT 수기 작성)
- merge_bib.py 추가하여 individual/*.bib를 DOI 중복제거·오름차순 정렬로 합본 생성
- bib_to_xlsx.py 추가하여 DOI 클릭 링크·1저자 표시 포함한 `publications.xlsx` 생성
- 깨진 KOSERT bib 4편 수리(콤마·저자명 분리·doi 필드 추가), 본인/지도교수 이름 통일, site.json 기준 month 보강으로 정렬 정확화
- normalize_bib.py 추가 및 original/individual 폴더 구조로 원본 보호 워크플로우 정립, site.json Salix 논문 연도(2026→2025)·저자 순서를 공식본 기준으로 수정
- build_cv.py publication 섹션을 publications.bib 기반 APA 7th·오름차순·IF/Quartile 표시로 재작성

## 2026-06-03

- Word COM으로 풀버전 CV(`Lee_Seunghyeon_CV_v3.docx`)를 PDF 변환하고 하이퍼링크 14개(헤더 5 + DOI 9) 보존을 검증
- `build_cv_short.py` 작성하여 2페이지 간소화 CV(`Lee_Seunghyeon_CV_short.docx`/`.pdf`)를 생성하고 링크·페이지 수 검증
- `Home.astro`의 upwise 배지 링크를 페이지 언어(ko/en)에 맞게 분기
- `BaseHead.astro`(upwise)와 `Home.astro`를 수정해 `?theme=` URL 파라미터로 두 사이트 간 라이트/다크 테마 연동
- `LangToggle.astro`(KO|EN 분절 토글) 생성 후 `Header.astro`·`SideBar.astro`·`SideBarFooter.astro`에 배치하고 푸터 언어 버튼 정리
- education·scholarship 로고를 work와 동일한 72×72 스타일·좌측 정렬로 통일하고 다크모드 upwise 배지 톤다운(`global.css`)
- 소셜 아이콘(LinkedIn·Google Scholar·ORCID)을 공식 브랜드 컬러 SVG로 교체(Contact 카드 + 푸터)
- 영어판에 남은 한글(국내 학회명·발명자명)을 이중언어화 — `site.json`·`index.ts`·`CardPatent.astro` 수정

## 2026-06-04

- `build_cv.py`를 v4로 수정 — 한글·중국어 제거, 상단 이름/Curriculum Vitae 헤더·페이지번호 추가, Funding 섹션을 publications 뒤로 이동, 추천인 이메일·서명란 추가 등 요청 11개 항목 반영 후 PDF 빌드·검증
- 참고 CV(Hardiman·Sohn·Ha·Hahm)의 펀딩·연구경험 표기법을 추출·분석하여 적용 기준 도출
- `site.json`에서 Virginia Tech·Purdue 직무를 Internship → Visiting Scholar로 변경
- `Header.astro`에 모바일 우상단 다크/라이트 테마 토글 버튼 추가, `Home.astro`에서 모바일 특허권자 줄바꿈 처리
- GEDI 산불 특허(id 11) 특허권자 순서를 서울대 → 단국대로 변경
- 펀딩 금액 USD 환산(1USD=1,400원, 정수 절삭) 후 `index.ts`·`site.json`·`Home.astro`에 영문 전용 `fundingUsd` 필드로 표기, 경북대 장학금 추가
- 주요 섹션 제목 옆에 항목 개수 배지(예: `Publications (9)`) 추가
- 연구과제 12건에 PI·예산(USD) 추가 및 제목을 "Participated Research Projects & Roles"로 변경, 핵심 5개 과제에 기여 내용(What I did)·성과물(Outputs) 영문 정리

## 2026-06-05

- CV 헤더의 GitHub 링크를 제거하고 포트폴리오 주소를 `drseunghyeonlee.com`(영문 `/en` 하이퍼링크)으로 교체, `build_cv.py`/`build_cv_short.py` 수정 후 DOCX·PDF 재생성
- Carlos Silva 교수에게 보낼 포스트닥 지원 영문 이메일을 문법·메일 작성 베스트프랙티스 반영해 작성하고 제목안 추천
- `site.json`의 연구과제를 PDF acknowledgement 기준으로 grant↔논문↔과제 출처 정정
- under-review 논문 5편을 사사 기준으로 과제별 배치하고 id 7(과천)·id 8(묵논) 과제 상세화(기여·성과)
- RSE 2026 논문을 퍼듀 방문연구 경력 성과로 추가하고 GEDI-ALS 논문을 id 10→id 7(과천)으로 이동
- 과제·경력의 성과 표기를 `Paper(s)`/`Patent(s)`로 분리(둘 다 있으면 줄바꿈)하도록 `index.ts`/`site.json`/`Home.astro` 수정
- 섹션 순서를 About→…→Career→Funding→Projects→Patents로 재배치하고 honors 분해(저서→Publications, 자격증→Career 내 포함, 장학금→Funding), nav·eyebrow 번호 재정렬
- TREE:ID에 "A web platform for individual-tree detection & mapping" 설명 추가 및 경북대 펀딩액 600만원 증액(영문 버전만)

## 2026-06-06

- v6 직접 편집본 내용을 `build_cv.py`에 반영해 스크립트를 source of truth로 통일하고 v7 생성 (헤더 "Ph.D., expected Aug 2026", 서명 날짜 자동화, Skills·References 섹션 제거)
- PDF 자간 깨짐 문제를 글자별 폰트·advance 측정과 렌더링 비교로 진단해 Calibri 폰트 서브셋 분할 및 Word COM 변환 오류가 원인임을 규명
- 본문 폰트를 Calibri→Arial을 거쳐 최종 Cambria로 변경하고 OpenType 커닝 비활성화
- PDF 변환 방식을 Word COM에서 LibreOffice headless로 전환하고 `make_pdf.ps1` 변환 헬퍼 작성
- 인프런 온라인 강의 4개와 논문 DOI 등 하이퍼링크를 연결해 총 17개 클릭 링크 적용
- 연락처 줄의 구분자 간격을 조정해 drseunghyeonlee.com(/en)이 이메일 등과 한 줄에 들어가도록 정리

## 2026-06-07

- 자신의 CV와 레퍼런스 CV들을 렌더링·수치화하여 가독성 저하 원인(높은 밀도·작은 본문·약한 위계·색상 과다)을 비교 분석
- 현재 `build_cv.py`의 항목별 폰트·색상·여백 수치를 정리한 뒤 위계 강화·본문 확대 방향의 개선 수치안을 제안
- `build_cv.py`에 색상(회색 진하게)·여백·본문 크기·줄간격·섹션 간격 및 사이즈 매핑 테이블을 반영하고 v8 docx/PDF로 빌드(밀도 9.06→5.37)
- v3~v7 docx/pdf를 `old/`로 이동하고 분석용 임시 png 파일들을 삭제
- conference·invited talks·patents·teaching 등 불릿 목록 섹션의 항목 간격을 `Pt(2)`→`Pt(4)`로 확대
- 전체 간격 설정을 점검·자동 스캔하여 누락된 Professional Memberships 행 간격을 `Pt(1)`→`Pt(3)`로 수정
- 좌우 여백을 0.85"→0.7"로 넓혀 단어 단위 줄바꿈(orphan) 현상을 거의 제거
- Research Experience(Visiting Scholar) 순서를 최근순(VT→Purdue)으로 재정렬

## 2026-06-14

*   `BaseHead.astro`, `public/sitemap.xml`, `Header.astro`, `SideBar.astro`, `SideBarMenu.astro`, `LangToggle.astro`, `site.json` 파일을 수정하여 `/en` 대신 `/en/`으로 통일하는 SEO 관련 문제를 해결했습니다.
*   `Home.astro`에서 전화번호를 마우스 오버 시에만 표시되도록 수정하여 봇 수집을 방지하는 기능을 구현했습니다.
*   `site.json`의 한글 about 통계에서 "4강"을 "4개 과정"으로 변경했습니다.
*   "있어보이는" 웹사이트를 위해 대표 논문 1~2편을 큰 figure와 함께 Featured 섹션에 전시하는 방식을 제안했습니다.
*   논문의 핵심 figure를 보여주기 위한 프로토타입 페이지 `/lab`을 생성하고, 클릭 시 캐러셀 모달이 뜨도록 업데이트했습니다.
*   `_figures_inbox/` 폴더와 `.gitignore`를 설정하여 논문 figure 원본을 로컬에 보관하고, 최적화된 결과만 Git에 반영하도록 했습니다.
*   2021년 Remote Sensing 논문의 figure 13장과 원본 캡션을 업로드하여 캐러셀 모달 데모를 구현했습니다.
*   캐러셀 figure의 최적화 설정을 2000px, webp q90으로 확정했습니다.

## 2026-06-19

* Three-stage(RSE) 논문에 사용자 제공 이미지 13장(fig1~13) 추가 및 최적화
* 운곡 Salix 논문에 fig5 이미지 교체
* Three-stage fig2와 Salix fig5 이미지 정상 확인
* 게재 논문 9편 전체 figure 캐러셀 기능 라이브 적용
* Figure 캐러셀에서 인접 이미지를 미리 받아오는 prefetch 기능 적용
* /lab 페이지 삭제 및 Diel Fig3 캡션 누락분 보완
* 데스크톱 환경에서 Figure 캐러셀 제목이 좌측 메뉴와 겹치는 문제 수정

## 2026-06-16

* `site.json` 파일을 수정하여 타이틀 및 설명에 이름 변형과 핵심 키워드를 강화함.
* `BaseHead.astro` 파일에 JSON-LD Person 정보를 확장하고 키워드 메타를 추가함.
* Astro 웹사이트의 스택(GitHub Pages, Astro, TailwindCSS, DaisyUI) 정보를 확인하고 정리함.
* Zack의 이메일에 대한 답장 초안을 검토하고, 반복 표현 및 문장 시작 패턴을 다듬어 자연스러움을 더함.

## 2026-06-27

* CV PDF에서 지도교수 연락처 정보 제거
* build_cv.py를 백업하고 CV v9 생성
* CV v9 docx 파일을 PDF로 변환
* 이전 버전 CV 파일들을 정리하고 새 버전 CV를 공개용으로 이동

## 2026-07-01

* KCI 논문 3편의 `title.ko`를 PDF에서 추출한 공식 국문 원제로 수정했습니다.
* KCI 논문 4편(id2·6·8·9)의 한글 페이지 저널명과 저자를 국문으로 추가했습니다.
* KCI 논문 id9의 영문 저자 순서를 PDF 원본과 일치하도록 수정했습니다.
* KCI 논문(id2·6·8·9)의 `journalKo` 및 `authorsKo` 추가 후, `CardPaper.astro` 컴포넌트를 수정하여 이중언어 렌더링을 구현했습니다.
* KCI 논문의 제목, 저널명, 저자를 한국어 페이지에 한글로 표시되도록 `site.json` 파일을 업데이트했습니다.
* `site.json` 및 관련 컴포넌트 수정 후 빌드하여 한글 페이지에 변경 사항이 올바르게 적용되는지 검증했습니다.
* 최종 변경 사항을 `site.json`, `index.ts`, `CardPaper.astro` 파일에 대해 커밋하고 푸시했습니다.

## 2026-07-03

*   `RowPaper.astro`를 추가하여 목록 보기 컴포넌트 구현
*   `Home.astro`에 카드/목록 보기 전환 토글 및 관련 CSS/JS 추가
*   `global.css`에 보기 전환 토글 관련 스타일 및 전환 규칙 추가
*   `site.json`에서 hero 소개 문구를 전문 한 문장과 연구 분야 목록(칩) 형태로 재구성
*   `site.json`의 hero 연구 분야 칩에 '도시 미기후·열 원격탐사' 추가
*   `RowPaper.astro`를 수정하여 목록 보기 행 구조 변경 (배지↔버튼을 한 행에, 제목·저자는 전체 폭으로)

## 2026-07-04

- `Home.astro` 파일에서 게재 논문 목록/카드 보기 토글 기능이 섹션 접기 기능과 충돌하던 버그를 `stopPropagation`으로 수정
- `Home.astro` 파일에서 게재 논문 목록/카드 보기 토글 버튼을 섹션 접기 헤더 밖으로 이동시켜 버튼 중첩 문제를 해결
- GitHub Pages 배포 실패 (`syncing_files` 오류) 발생 후, 이전 커밋의 배포를 재실행하여 사이트 정상화
- GitHub Pages 배포 실패 (`syncing_files` 오류) 발생 후, 최신 커밋의 배포를 재실행하여 모바일 토글 수정본 반영

## 2026-07-07

- `build_cv.py` 수정하여 긴 프로젝트 제목으로 인한 기간 잘림 문제 해결
- `build_cv.py`에 도시 미기후·열 원격탐사 관련 내용을 추가하여 Research Interests 최신화
- `build_cv.py`를 사용하여 `Lee_Seunghyeon_CV_v9.docx` 및 `Lee_Seunghyeon_CV_v9.pdf` 재생성
- `public/cv/Lee_Seunghyeon_Clay_CV.pdf`를 최신 버전으로 업데이트 및 커밋
- `build_cv.py` 원본 파일 백업 (`cv/pys_old/260704_build_cv.py`)

## 2026-07-11

*   특허 섹션에 등록 특허를 위한 카드/목록 토글 기능 추가
*   `ViewToggle.astro` 컴포넌트 생성하여 토글 로직 범용화
*   `RowPatent.astro` 컴포넌트 생성하여 특허 목록 행 UI 구현
*   특허 목록 보기의 라벨 "인증서"를 "특허증"으로 변경
*   about 통계 영문 라벨 "Online courses"를 "Online lectures"로 변경
*   본인 소유 등록 특허에 "특허권자 본인 / Self-owned" 골드 배지 추가
*   목록 행의 골드 배경색 제거
*   카드 보기의 골드 테두리 제거

## 2026-07-13

- CV 사이트 빌드 및 GitHub Pages 배포 확인
- QGIS 강의와 관련된 robots, GA4, hreflang 설정 검토
- "QGIS 전문가로 향하는 로드맵" PDF 및 TXT 파일 추가
- QGIS 로드맵 관련 이미지 썸네일 및 프로필 이미지 정보 확인
- QGIS 로드맵 페이지 수 5개 확인

## 2026-07-18

- CV 학위논문 제목을 확인하고 웹사이트 education 렌더 방식에 반영하는 방안을 제안했습니다.
- 웹사이트 education 항목에 학위논문 제목 필드를 추가하고 렌더링 로직을 구현했습니다.
- 학술지 논문 실적을 정리하여 '논문실적_지원용.xlsx' 파일로 생성했습니다.
- 지원용 논문 실적 엑셀에 투고 중 논문의 IF와 투고일을 추가했습니다.
- 특허 시트에 등록된 특허의 출원번호와 등록번호를 추가했습니다.
- 'application_info.xlsx' 파일의 모든 시트를 한글과 영문 정보를 별도 열로 구분하여 재구성했습니다.
- 웹사이트의 Education 항목에 학위논문 제목을 추가하는 업데이트를 완료했습니다.
- 지원용 논문 실적 엑셀 파일의 세부 내용을 검증하고 사용자에게 전달했습니다.
- 특허 시트에 등록된 7건의 특허에 대한 출원번호와 등록번호를 추가하고, 출원 중 4건의 출원번호는 찾지 못했음을 알렸습니다.

## 2026-07-28

- CV 파일에서 연구자 프로필 요약 생성
- 2026-2027 Fulbright 박사후 과정 계획서 초안 작성

## 2026-07-30

* CV 5페이지 분량에 맞도록 내용 압축 및 재구성 제안
* Bi-temporal ALS Assessment 연구 논문의 accepted 상태 반영

## 2026-07-31

- feedback_deliverable_scope.md 파일 생성
- MEMORY.md 파일 업데이트
- CV 파일 분석 (v9 CV 콘텐츠, 출판물, 초청 강연 및 학회 발표)
- Fulbright 지원용 CV 페이지 및 단어 수 확인

## 2026-08-13

* `04.faculty/01.ehwa_2026_august` 폴더 구조 생성
* `.gitignore`에 `00.account` 폴더 규칙 추가
* `03.apply/00.assets` 폴더 생성 및 기존 공통 서류 이동
* `03.apply/04.faculty/01.ehwa_2026_august` 폴더에 `.gitkeep` 파일 추가
* `Fulbright` 추천서 동명 파일 충돌 수정
* `031` 번호 중복 건 해결
* `03.apply/00.assets/01.master/` 폴더에 `application_info.xlsx` 등 마스터 데이터 이동
* `build_resume_ko.py` 생성에 필요한 `application_info.xlsx` 시트 확장
* `03.apply/00.assets/01.master/`에 `_export_csv.py` 스크립트 추가 및 CSV 미러 생성
* `application_info.xlsx`에 국내 대학 서식에 맞는 필드 추가
* `Personal` 시트에 ORCID, Scopus Author ID 등 연구자 식별자 정보 입력
* `03.apply` 폴더 변경 사항 커밋

## 2026-08-14

- `application_info.xlsx`에 학회 발표 정보 추가
- `site.json`의 `conferences` 항목에 학회 발표 정보 반영
- `_export_csv.py`를 실행하여 CSV 미러 갱신
- `_check_sync.py`를 실행하여 데이터 동기화 검증
- `build_cv.py`를 실행하여 CV 문서 재생성
- `Lee_Seunghyeon_CV_v10.docx` 생성 및 회귀 검증
- `Landscape and Ecological Engineering` 저널 리뷰어 정보 추가
- 2026년 특강 7건 정보 추가 및 CV 내 기관별 병합 처리

## 2026-08-15

* About 섹션의 stats 숫자에 primary 색 하이라이트 배경을 적용했습니다.
* About 섹션의 stats 숫자 강조를 박스에서 색상(선명한 그린)으로 변경했습니다.
* About 섹션의 stats 숫자 강조를 다크 모드에서 금색에서 밝은 민트 그린으로 변경했습니다.
* `application_info.xlsx`에 Publications의 교신저자(KO/EN) 및 Patents의 등록국가(KO/EN) 컬럼을 추가했습니다.
* `application_info.xlsx`의 Publications No.7 게재일자를 '2025/12/31'로 채우고 웹에도 반영했습니다.
* `application_info.xlsx`의 Work No.1 고용형태를 '대학원 연구원 / Graduate Researcher'로 채웠습니다.
* `application_info.xlsx`의 Patents No.1, No.3, No.8에 각각 출원번호를 채웠습니다.
* `application_info.xlsx`의 Patents No.6 출원번호를 '10-2023-0187077'로 채웠습니다.

## 2026-08-17

*   `lee2026_fst.bib` 파일을 생성하여 citation 자동 반영 준비
*   Under Review 시트의 논문을 Publications 시트로 이동하고 웹에 반영
*   `site.json` 파일에 신규 논문 추가 및 Under Review 섹션 업데이트
*    논문 PDF 파일을 `public/papers/pdfs` 경로로 이동하고 `site.json`에 연결
*   논문 관련 figure 4장을 JPG에서 WebP로 변환하고 `figures.json`에 캡션 추가
*   논문 카드 표지 이미지를 WebP로 변환하고 `site.json`에 연결
*   About 페이지의 게재 논문 수를 9편에서 10편으로 수정
*   `cv/` 폴더 내 불필요한 파일들을 `old/` 디렉토리로 이동하고 민감 파일 추적 해제

## 2026-08-20

- 온라인 강의 수강생 수를 '1,100+'로 통일하고 CV에 반영했습니다.
- CV baseline을 저장하고 버전용 및 배포용 PDF를 갱신했습니다.
- `site.json`의 통계 관련 수치를 데이터에서 파생하도록 토큰화했습니다.
- `build_cv.py`에서 하드코딩된 수강생 및 세션 정보를 `site.json`의 메타 토큰으로 대체했습니다.
- `preview.astro`의 디자인 목업 숫자는 그대로 유지했습니다.

## 2026-08-23

- `CLAUDE.md`에 커밋 메시지 규칙 및 `site.json` 데이터 원본 관련 내용 추가
- `check_pointers.py` 스크립트 생성 및 업데이트
- `fix_memory_pointers.py` 및 `fix_memory_pointers2.py` 스크립트 생성
- `.claude/hooks/read_guard.py` 및 `test_read_guard.py` 파일 생성
- `split_gitignore.py` 스크립트 생성 및 `.gitignore` 파일 분할 작업 반영
- `update_history.py` 스크립트 업데이트
- `02.projects/CLAUDE.md` 문서 초안 생성 및 핵심 키워드 점검
- `02.projects/CLAUDE.md` 문서 업데이트 (여섯 원칙 산문 압축)
- 프로젝트 메모리 대 README 비교 작업 결과 요약 및 반영
- `02.projects/CLAUDE.md` 문서 업데이트 (데이터 저장 위치 규칙)
- `restructure_memory.py` 스크립트 생성

## 2026-08-26

- 'Clay Lee' 표기를 페이지 곳곳에서 제거하고 SEO 메타 정보도 업데이트했습니다.
- CV 파일명에서 'Clay'를 제거하고 관련 링크를 갱신했습니다.
- 국문 페이지 사이드바에 영문명 'Seunghyeon Lee'를 추가했습니다.
- 모든 변경 사항을 빌드 및 검증 후 Git으로 커밋하고 푸시했습니다.

## 2026-08-29

* Personal 정보, Education, Publications, Technical Skills, Work & Internships 항목의 CV 데이터를 업데이트하고 동기화했습니다.
* FST 논문의 DOI, 권/호, 페이지, 게재일자 등 세부 정보를 추가했습니다.
* 2026년 KOSERT 논문의 초록 및 결과 부분을 추출했습니다.
* 최근 4년 실적 목록에서 학위 논문을 제외하고 연구 논문 및 학술 대회 성과를 포함하여 순위를 매겼습니다.
* 지원서류 파일들을 탐색하고, 장학금 지원서의 사회 기여 활동 계획서 내용을 발췌했습니다.
* `application_info.xlsx` 파일의 Personal, Education, Publications, Technical Skills, Work & Internships 시트의 상태를 확인하고 업데이트했습니다.
* `_check_sync.py`와 `_sync_site.py` 스크립트를 실행하여 CV 데이터 동기화 상태를 검증했습니다.
* `2026_FST_Bi-temporal-structures.pdf`, `2026_KOSERT_Forest-Type-Seasonal.pdf` 파일의 내용을 확인했습니다.
* KOSERT 논문의 결과 섹션이 요약 및 요구사항에 부합하는지 검토했습니다.
* `01.topics/21.shleeclay.github.io` 폴더 내의 PDF 파일에서 연구 실적 관련 내용을 추출하고 정리했습니다.

## 2026-08-30

* 자기소개서_v9.md 파일에서 현장 폴리곤, 건물 제외 위성 화소 규모 분석 등의 문장을 앞뒤 맥락에 맞게 수정
* 위성 라이다를 이용한 산림 구조 손실 평가 연구와 특허 출원에 대한 내용을 구체화하고, 연구가 심사 중임을 추가
* 이화여자대학교 지원 동기에서 '여성 인재' 관련 부분을 제외하고 수정
* 늦게 시작하여 조경 실무자에서 대학원 진학 후 원격 탐사, 지리정보체계, 파이썬 등을 기초부터 쌓아온 경험을 바탕으로 강의에서 실습을 앞세우는 이유를 설명하도록 수정
* 문장 끝맺음이 '~~다'로 끝나 기계적이거나 번역투처럼 느껴지는 부분을 수정
* 환경부 연구개발과제 참여, 타 대학/기업과의 협력, 소속 연구실 밖의 연구 협력, 퍼듀대학교/버자니아공대 방문 연구, 국제학술지 심사위원 활동 등 구체적인 경험을 추가

## 2026-09-04

- `build_deck.py`를 업데이트하여 프레젠테이션 슬라이드 생성 로직 수정
- `render_deck.py`를 업데이트하여 프레젠테이션 렌더링 로직 수정
- 프레젠테이션 색상을 아이보리에서 딥그린으로 변경하고 홈페이지 주소와 QR 코드를 추가
- `project_fei_habib_seminar.md` 파일 업데이트
- gedisim 분석 결과를 SRS 저널에 투고하기 위한 논의가 포함된 세션 `dbec910c-eee0-4d97-a1f5-0379843b6250` 검색 및 결과 제공
- 재해 전후 위성 영상(NDVI, NBR) 비교를 위한 Sentinel-2 영상 처리 작업 준비

## 2026-09-06

*   게재 논문의 SCI/KCI 그룹 구분을 유지하며, 그룹 구분을 명확히 하기 위해 라벨과 구분선을 추가함
*   `build_cv.py` 스크립트에서 CV의 'Clay Lee' 이름 제거 및 학력/직위 기간 형식을 'Mon YYYY' 또는 연도만으로 통일함
*   CV의 'Ph.D., expected Aug 2026' 문구를 'Ph.D., Aug 2026'으로 수정하고, SNU 연구원 기간을 2026년 8월 종료로 업데이트함
*   CV의 서명 이미지를 완전히 제거하고, 공개 CV에는 'Last updated: Sep 2026' 문구를 추가함
*   Google Search Console API를 설정하고, 서비스 계정 생성 및 권한 부여를 통해 SEO 성과 데이터 조회 기능을 구현함
*   Bing Webmaster Tools를 Google Search Console에서 가져오는 방식으로 연동하고 API 키를 설정함
*   GitHub 저장소의 모든 이력에서 서명 관련 이미지 파일(PNG)을 완전히 제거하고, 이를 위한 Git 후기(history) 재작성을 완료함
*   CV 문서 버전 v11에서 v12로 업데이트하며, 최종본 PDF를 생성하고 라이브 사이트에 배포함

## 2026-09-12

- application_info.xlsx 파일의 Personal, Research Interests, Education, Publications, Under Review, Books, Conferences, Invited Talks, Teaching 시트 데이터를 읽어옵니다.
- build_cv.py 파일을 수정하여 CV 데이터에서 짧은 저자 소개를 생성하는 로직을 구현합니다.

## 2026-09-13

- `user_profile.md` 파일 업데이트
- `site.json` 파일에서 "education" 관련 정보 파악

## 2026-09-15

- upwise의 구미도시공사 특강 데이터를 읽어 `shleeclay.github.io`에 반영하고, 영문 표기를 공식 자료로 수정함
- GA4 태그를 사이트에 추가하고, Google Search Console 및 Bing 검색 유입 통계를 조회할 수 있도록 설정함
- GitHub 계정 2단계 인증 오류 발생 시 복구 경로를 확인하고, 필요한 경우 계정 복구 절차를 진행함
- 2단계 인증 복구 과정에서 발생한 GitHub 토큰 및 기기 인증 관련 문제를 진단하고 해결함
- GitHub 계정 복구 시 "이메일 연결 해제" 옵션 선택을 금지하고, 안전한 복구 경로를 안내함
- GA4 관련 설정 및 API 연동 과정에서 발생한 오류를 진단하고, 서비스 계정 권한 설정 등을 진행함
- GitHub 계정 복구 절차 중 SSH 키 관련 정보를 확인하고, 복구 가능성을 평가함
- GA4 방문자 통계 연동을 완료하고, 향후 SEO 관련 문의 시 검색 유입 및 방문자 데이터를 통합하여 제공할 준비를 함

## 2026-09-18

* 추천서 초안 작성 및 프로젝트 소개를 위해 `application_info.xlsx` 파일의 정보를 활용했습니다.
* `application_info.xlsx` 파일의 시트 목록을 조회했습니다.
* 추천서 작성을 위해 `application_info.xlsx` 파일의 publications, under review, patents, education, funding, service, skills, projects, positions, teaching 시트 정보를 추출했습니다.

## 2026-10-16

- 동국대학교 WISE캠퍼스 2027-1학기 신규교원 초빙 공고 PDF 3종(지원안내서·업로드 방법·교육연구활동계획서 양식) 텍스트 추출
- `application_info.xlsx` 시트 구조 파악 및 Publications(12편) 전체 메타데이터 추출
- `application_info.xlsx` 의 Projects·Patents 시트 추출하여 지원서 작성용 실적 자료 정리
- 지원안내서에서 초빙 지원자격·접수 절차·심사 기준 확인
- 교육연구활동계획서(정년트랙) 양식의 요구 항목(신입생 충원율·재학률·취업률 관리 방안 등) 정리

## 2026-10-17

- `application_info.xlsx` Teaching 시트 갱신 — 특강 3건(한밭대·현대NGV·한국엔지니어링) 추가 및 인프런 수강생 수 4건 상향, 작업 전 xlsx 백업 생성
- `site.json` teaching.items 29 → 32건 반영 및 인프런 강의 수강생 수치 최신화
- drseunghyeonlee.com 과 upwise.co.kr 의 출강 기록 대조 스크립트(`verify_match.py`) 작성 — 날짜별 인원 전건 일치·누적 707명 확인
- 특강 인원 3건을 upwise 쪽 큰 값으로 통일하여 두 사이트 수치 불일치 해소
- upwise 연결 버튼 요건 확인을 위해 `Home.astro`·`BaseHead.astro`·`TimeLine.astro`·`global.css` 의 외부 사이트 링크·테마 파라미터 처리 구조 분석
- `_export_csv.py` 로 CSV 미러 재생성, `_check_sync.py`·`_sync_site.py` 로 xlsx ↔ site.json 일치 검증(변경 없음 확인)
- `npm run build` 로 6페이지 빌드 성공 확인 및 dist 산출물에서 신규 특강 3건·수강생 수치 반영 검증
- 교육·강의 데이터 갱신과 인원 상향을 각각 커밋·푸시하고 원격 해시로 반영 확인

## 2026-09-24

- 게재 논문 색인 구분을 SCI 일괄 표기에서 SCIE 5편·ESCI 1편(Forest Science and Technology)·KCI 4편으로 정정하고 정본 xlsx `Index` 열 수정 후 빈 `등재구분` 열 삭제
- 웹 국제 그룹 라벨을 "국제 학술지 · SCIE / ESCI"로 바꾸고 `Home.astro` / `CardPaper.astro` / `RowPaper.astro` 에 논문별 SCIE·ESCI·KCI 배지 추가(`isSCI`→`isIntl`, Index 값 우선 판정)
- `build_cv.py` 안내문을 "(SCIE / ESCI, then KCI; newest first)"로 고치고 DOI 뒤 등재 태그 출력 추가, `_sync_site.py`·`index.ts`·`global.css` 에 index 필드와 `.pill-idx` 스타일 반영
- 시트 경계 규칙 확정(주강사 교육 과정=Teaching, 1~2시간 초청 발표=Invited Talks, 학회 발표=Conferences) 후 리포 CLAUDE.md 에 기준 명문화 및 시트 행수 실측값 갱신
- `Invited Talks` 시트를 12열(Date·Type·Scope·주최/장소 분리·웹 표시 등)로 재구성하고 흩어진 초청 4건을 최신순으로 통합, `Conferences` 시트에서 초청 2행 제거·`CV 분류` 열 삭제·번호 1~24 재부여
- 웹 학회 섹션에 "초청 강연" 그룹을 신설해 제목을 "학회 발표 · 초청 강연 (28)"로 바꾸고 `site.json` 에 `invitedTalks` 블록·`_typeLabels` 추가, About 통계를 "24/4" 2개 숫자로 변경
- `_check_sync.py` 에 "A-4 초청 강연·학회 발표 xlsx·web·CV 3자 대조" 검증 항목 추가 및 CV docx/PDF·기준선·공개용 PDF 재생성
- 두 변경 모두 커밋·푸시 후 원격 해시 일치와 라이브 사이트 반영(배지 수 1·5·4 일치, 섹션 제목 28) 확인, 작업 중 발견한 openpyxl 빈 값 이월 함정을 메모리에 기록

## 2026-09-26

- `application_info.xlsx`에서 최 교수 공저 논문·심사중 원고·특허 공동발명자 내역 조회
- 극지연구소 2026년 하반기 연수연구원 채용 공고 원문·첨부파일(연수계획서 양식, 블라인드 검토 기준, 결격사유, NCS 직무기술서 23개 분야) 추출 및 "2차" 명칭 불일치 확인
- `site.json` 논문 목록의 연도·저널·역할 필드 점검
- `DrSHLee_Michigan_Letter_dhc.docx` 추천서 서식(여백·머리글·이미지) 확인

## 2026-09-28

- xlsx `Invited Talks` 시트에 서울대 경관체계분석 세미나 초청 강연(LiDAR의 원리와 활용) 1건 추가하고 장소 표기를 기존 4건과 동일하게 통일
- GECCO 게재 논문(Integrating unmanned aerial vehicle-derived habitat metrics) 추가 — BibTeX 원본·individual 저장 및 병합, xlsx Publications No.11 등록(SCIE·IF 3.7·Q1·저자순위 2/4), Under Review 목록에서 제거
- 새 논문 표지·PDF·figure 9장을 규칙에 맞게 `public/papers/`로 배치하고, PDF 원문에서 추출한 캡션 9건을 `figures.json`에 반영
- 저널 약어 GEC→GECCO 통일 — 2025년 논문의 표지·PDF·figure 폴더 `git mv` 개명 및 `README.md`·`figures.json` 경로 정정
- 산불 피해 정량화 특허(10-3004839) 등록 반영 — 등록증 PDF에서 등록번호·등록일 확인, 상태 registered 전환, 특허증 표지 webp 2종 생성
- `build_cv.py`의 심사 중 편수·특허 집계 하드코딩을 시트 기반 계산으로 교체(심사 중 3편, 특허 8 registered·3 pending)
- 산불 원고 투고 정보 정정 — 저널을 Remote Sensing Applications: Society and Environment로, 단계를 "Submitted · with editor", 날짜를 2026/09로 수정하고 과제 항목의 Related outputs 문구도 동기화
- CV docx·PDF 재생성 후 기준선 대조·사이트 빌드·커밋·푸시 및 라이브 사이트·공개용 CV PDF 반영 검증(HTTP 200·원격 해시 일치)

## 2026-09-29

- 서울대 지속가능발전연구소 연구원(2026/09~, 상근)과 (주)인베랩/InvaLab 책임연구원(2026/03~, 겸직) 2건을 `application_info.xlsx` Work 시트와 `site.json` 에 현재 소속으로 추가
- 기존 서울대 대학원 연구원 행의 Current Role 을 No 로 되돌리고 진행 중 기간을 국문 화면에서 "현재"로 표기하도록 수정
- 신규 경력 서술이 CV 를 8쪽으로 늘린 것을 실제 렌더로 확인해 서술을 한 줄로 줄여 7쪽 복귀
- 초청 강연 5건 중 LiDAR 건 제목 영문 통일·주최 표기 형식 일치·날짜 보강(thermal sensors 2026/05/07, spatial information 2025/11/20) 정정
- 다운로드 폴더의 `invalab.svg` · `isd.png` 를 안전성(스크립트·외부참조 없음) 확인 후 `public/logos/career/` 에 설치하고 웹 경력 카드에 연결
- 연구소 직함을 객원연구원/Visiting Researcher → 연구원/Researcher 로, 회사 표기를 Invalab → InvaLab 으로 변경하고 웹 설명에서 "(continuing doctoral research)" 제거
- CV·웹·xlsx 3곳 일치와 라이브 반영(원격 해시, 공개 PDF 7쪽, 페이지 문구)을 매 배포마다 확인 후 커밋·푸시, 루트 리포 shleeclay 포인터 커밋(3590a2a → 8eb5d88)
- 극지연구소 지원서용으로 CV 논문 11편 PDF 를 `인공위성무인기산출물개발_이승현_연구실적N.pdf` 규칙으로 복사·검산하고 게재구분·저자순위·ISSN 등 항목을 엑셀 붙여넣기용 표로 정리

## 2026-09-30

- 기록된 변경 작업 없음 (파일 검색 조회만 수행)

## 2026-10-01

- GitHub 공개 프로필 작성 값(이름·Bio·소속·위치·URL·Social accounts·ORCID iD) 제안 및 Include private contributions 등 설정 권고
- 사이트 언어 결정 로직·hreflang 확인 후 GitHub 프로필 URL을 영문판 `/en/` 으로 권고, 용도별(해외/국내) 링크 기준 정리
- 공개 저장소 두 곳의 git 이력에서 개인정보 노출 실태 조사 — 타인 이메일·옛 CV 문서·전화번호 잔존 확인, 프론트 복제는 실질 위험 아님으로 판정
- 소스 비공개 + 빌드 결과물만 공개하는 2-저장소 배포 구조안 설계 및 전환 절차·중단 시간·Actions 한도 정리
- `purge_shleeclay_history_261001.sh` / `purge_upwise_history_261001.sh` 와 삭제 경로 목록 작성, 임시 복제본 드라이런으로 PDF 바이트 불변·치환 규칙 검증
- shleeclay 저장소 이력에서 `cv/refs`·`cv/old`·옛 공개 CV 제거 및 타인 이메일 3건 치환, GitHub API로 404/200 대조 후 원격 반영(커밋 258→254)
- upwise 저장소 이력·커밋 메시지에서 전화번호 33줄+3건 제거(현재 파일 내용 불변), 백업 번들 저장소 밖 보관 및 원격 해시 일치 확인
- 두 사이트 저장소 LICENSE 를 템플릿 MIT 에서 All rights reserved 로 교체(과거 버전 MIT 소급 불가 명시), 루트 저장소 포인터 갱신 및 filter-repo 함정 메모리 기록

## 2026-10-04

- Education 시트 전수 확인으로 박사 학위 수여 표기(Expected/expected Aug 2026) 처리 로직 점검
- CV docx·PDF 전체(표 포함)에서 `expected` 표기 잔존 여부 전수 검사 및 산출물 갱신 시각 확인
- `_sync_site.py` 의 학력 기간·수여 예정 표기 렌더링 규칙 확인

## 2026-10-07

- 한경국립대·동국대 2027학년도 전임교원 공고 PDF를 병렬 판독하여 지원자격·연구실적 인정범위 조항 추출
- 한경대 조경학과 인정률 계산(주저자만 인정, 136~169%로 200% 미달) 및 반증 검증으로 4년 창 연장 조항 부재·공동저자 6편 불인정 확정
- `dku_extract.py` 작성해 글자 겹침 PDF를 좌표 기반으로 복원, 동국대 환경지구과학 평점표·환산율·가중치 규칙 판독
- 동국대 상한 재계산(968점, 요건 1,080점 미달)과 Ecological Indicators JCR 상위 11~12% 확인으로 3배 가중치 분기 폐기
- `Books.csv` / `Publications.csv` / `Patents.csv` 대조해 심사창(2022.10~2026.09) 내 산입 실적 판정 — 저서 2021년·출원 특허 3건 제외
- FST 색인 메모를 SCOPUS 등재 반영으로 정정하고 KCI 추가 1편 시 저자수별 인정률 충족선(5인 이하) 산출
- 미지원 확정 대학 검증 산출물 삭제(동국대 16개·충북대 4개)와 `verify_ledger.csv` V15 14행만 제거, 타 세션 V14 5행 보존
- 과천 층위구조 논문 원자료 폴더 인벤토리·shp 대조(`mountain` 컬럼으로 관악 1,661·청계 1,796 구분 확인), 경기도 비오톱 유형해설 PDF 범위 발췌, 게재본 ALS 취득 서술 확보

## 2026-10-08

- CV 사이트 운영 체계를 동료가 이식할 수 있도록 전달 방법 설계 — 공개 레포 fork + 비공개 xlsx 사본 + 인수인계 노트 1장 구성으로 결정
- `application_info_template.xlsx` 생성 — 운영 xlsx 사본에서 Personal 시트 값 5건만 비우고, 나머지 17개 시트 행수·컬럼명 원본 일치 검증
- `HANDOVER.md` 작성 — 받는 것 세 묶음(공개 레포/비공개 전달분/직접 만들 것), 정본 3원 구조, gitignore 로컬 폴더 역할, 초기 구동 순서, 함정 2건 정리
- 커스텀 도메인 `drseunghyeonlee.com` 설정을 nslookup 실측(A 레코드 4개 + www CNAME)으로 확인하고 `HANDOVER.md` §5 신설
- fork 레포에 `public/CNAME` 이 딸려가 도메인 바인딩 실패하는 함정을 초기 구동 순서 2단계에 추가
- Pages 활성화를 데이터 교체 완료 후(7단계)로 이동하고, 교체 중에는 `npx astro preview` 로컬 확인만 하도록 안내 추가
- 이 시스템이 Claude Code 유지보수 전제로 설계됐다는 점과 `CLAUDE.md` 내 고유값(CV 파일명·도메인·건수)을 교체하지 않으면 AI가 참값으로 인식하는 경고를 `HANDOVER.md` 에 추가
- `.gitignore` 에 `_handover/` 제외 추가 후 shleeclay 레포에 커밋·푸시(`ef5dc48`), 원격 해시 일치로 검증

## 2026-10-12

- 전신주(전선) 치환 래스터 정본 위치 확인 — `vli11_10m_clean_master.tif` / `chm_10m_clean_master.tif` 및 100 m 저항면·전류면 파생 경로 정리
- CV 사이트 시스템 인수인계 패키지 `cv_system_handover.zip` 생성 (HANDOVER.md + `application_info_template.xlsx`, 52KB)
- 인수인계 전달 방식 정리 — 이메일 첨부 권장, 공개 저장소 커밋 금지 및 미공개 이력 행 포함 주의사항 명시
- 동료 전달용 안내 메시지 초안 작성 (공개 레포 주소 + HANDOVER.md 선행 안내)

## 2026-10-25

- 특허 정보 업데이트 중 잘못된 등록 서류 확인으로 등록 전환 작업 되돌림
- 신규 특허 출원 정보는 정상적으로 반영
- CV의 초청 특강 목록 압축으로 페이지 수 8쪽에서 7쪽으로 조정
- CV 기준선 업데이트 및 공개 PDF 재배포 준비 완료
- 등록증 이미지 및 정확한 등록 정보 수신 대기 중

## 2026-10-26

* 10-3026028 특허 등록 정보를 site.json에 적용하고 관련 표지 이미지 및 PDF 파일을 배치했습니다.
* 등록된 특허 정보를 바탕으로 CV (Curriculum Vitae)를 재생성하고, 기준선과 대조하여 변경 사항을 확인했습니다.
* CV PDF 파일을 생성하고, 페이지 수를 확인하여 최종 발행본을 준비했습니다.
* Astro 사이트 빌드 과정을 수행하며 이미지 최적화 및 전반적인 빌드 프로세스를 검증했습니다.
* Git 저장소의 변경 사항을 확인하고, site.json.bak 파일을 정리하여 커밋 오류를 방지했습니다.
* 생성된 변경 사항에 대해 커밋 메시지를 작성하고 Git 저장소에 커밋 및 푸시를 진행했습니다.
* ICESat-2 워크숍 자료 (PDF, R 스크립트, HTML)를 검토하여 면접 활용 가능 요소를 확인했습니다.

## 2026-11-01

*   `build_cv.py`를 수정하여 'Under Review' 섹션의 논문 정보 업데이트
*   `build_cv.py`를 수정하여 'Projects' 섹션의 정보 업데이트
*   `build_cv.py`에서 `application_info.xlsx` 파일을 사용하여 CV 데이터를 로드하도록 수정
*   `make_pdf.ps1` 스크립트를 사용하여 CV를 PDF로 변환하는 과정 확인
*   `fix_appinfo.py`를 생성하여 CV 정보 수정 작업 수행
*   `1.posting_info.md` 파일을 생성하여 지원 포스팅 정보 기록

## 2026-11-06

- NRF 공고문 및 CV를 분석하여 지원 가능한 사업을 검토하고 최적의 지원 전략 수립
- KOPRI 합격 소식에 따라 NRF 지원 전략 재평가 및 기존 메모리 갱신
- KOPRI 포닥 포지션과 세종과학펠로우십 간의 헤지 전략 수립 및 타당성 검토
- 세종과학펠로우십 지원 자격 유지 및 기관 이동 관련 규정 확인
- 개인 웹사이트(drseunghyeonlee.com)의 운전면허 취득일 정보 수정 완료
- 개인 웹사이트의 드론 및 산림기사 자격증 취득일 정보를 CV 정본과 일치하도록 수정
- 탄소cross 연구 보고서의 새 목차에 맞춰 기존 PPT 내용을 재배치하고, 필요한 항목은 자리 표시자로 처리

## 2026-11-07

- `Certifications.csv`와 `site.json`의 오탈자 및 불일치 수정
- GECCO 논문 제목의 학명 표기 오류를 수정하고 site.json 반영
- ATLAS Landscape Architecture CHINA의 영문 웹 회사명 표기를 ATLAS Landscape Architecture로 수정
- 드론 및 산림기사 자격증 취득일 오류 수정
- 프로젝트 설명과 실제 실적(논문, 특허) 간의 불일치 항목 8건 식별
- 특허 등록증 이미지 파일들의 해상도 및 파일 형식을 800px JPEG로 통일
- 논문 표지 이미지 파일들의 해상도를 800px로 통일

## 2026-11-13

* `settings.json`에서 `mcp__claude-in-chrome` 권한 차단 설정을 삭제하여 Chrome 도구 사용 가능하게 함
* 엔카 마이페이지 찜 목록에서 56대의 차량 정보를 수집함
* 수집된 정보를 바탕으로 `2.compare.md` 비교표를 회차 1로 갱신함
* 찜 목록에서 9대의 쇼트리스트를 추출하고, 해당 차량들의 상세 정보를 수집함
* 성능기록부, 보험이력, 옵션, 판매조건 등 상세 정보를 56대 전수에 대해 수집함
* 쇼트리스트 9대의 상세 정보를 상세히 분석하고 비교표에 기록함
* 추후 작업을 위해 `4.lessons.md`에 저주행 차량의 보험이력 교차 검증 필요성을 기록함
* 찜 목록 차량들의 상세 정보 수집을 완료하고, 데이터를 파일로 저장함

## 2026-11-15

- cover letter guide 내용을 보강하고 구조화
- application_info.xlsx 파일에서 personal, research interests, education, publications, under review 시트 정보를 추출
- _build_playbook.py 및 _build_coverletter_guide.py 스크립트 실행

## 2026-11-18

- `1.direction_options_v1.md` 파일을 생성하여 4가지 연구 방향안을 제시하고, A를 주선으로 D를 2단계 확장으로 권고함
- 연구 방향 설정을 위한 3가지 결정적 발견 사항을 문서에 포함함
- GL 및 KILA 논문 게재 관련 정보 업데이트
- 특허 관련 정보를 확인하고, FSCT 특허 존재 여부 및 공저자 논문 선호도에 대한 질문에 답변함
- `_help` 필드에 대한 정보 확인 및 `certificates` 필드 경로 규격 변경 사항 인지
- 질적 성과 중심의 성과관리 고도화 방안에 대한 문서 내용 검토

## 2026-11-19

- 3.final_direction_v2.md 파일을 작성하여 연구 계획의 최종 방향을 9부 구성으로 상세화함
- 평면 요약의 정보 손실, 열 기능 기반 타당성 판정, 3차원 구조, 센서 이식성을 중심으로 재설계를 진행함
- '평면 지표가 수관고'라는 미검증 가정을 해결하기 위해 질문 분해, 통화 셋을 통한 타당성 검증, 동어반복 차단 장치 명세 등 3단계 논증 골격을 수립함
- 도시 미기후·열 원격탐사 및 관련 기술 키워드를 정리함

## 2026-11-27

* `02.PPT/1.presentation_plan_v1.md`에 발표 계획 초안 작성
* EI 논문의 figures_inbox 폴더 내용을 확인하고 관련 캡션 파일(`captions.txt`)을 조회
* 슬라이드 07, 12, 09, 10에 해당하는 발표 자료 내용을 확인

## 2026-12-02

- `Footer.astro` 파일에 빌드 시점 날짜를 추가하여 저작권 표시를 자동으로 갱신하도록 수정
- `drseunghyeonlee.com` 포트폴리오 사이트의 푸터에 한국어 및 영어로 "최종 수정" 날짜 표시 추가
- `Footer.astro` 파일 수정 후 로컬 빌드 검증 통과 및 GitHub Actions를 통한 자동 배포 완료
- 한국기후변화학회 발표자료(PPT)의 thank you 페이지에 이메일 주소 및 포트폴리오 사이트 QR 코드 추가
- 발표자료(PPT)의 QR 코드 생성 로직 검토 및 기존 영문 QR 코드로 교체
- 발표자료(PPT) 디자인 시스템 `design_system_v1.md` 업데이트
- 발표자료(PPT) 슬라이드 생성 및 PDF 변환 기능 업데이트
- 논문 및 발표자료 관련 협업 과정에서 발생한 질문에 답변 및 내용 수정

## 2026-12-05

* `application_info.xlsx` 파일에서 학회 발표 관련 데이터를 기반으로 `site.json` 및 CV 파일 업데이트
* `build_cv.py` 파일의 `_KEEP_WORDS` 목록에 "3D"를 추가하여 특정 용어가 소문자화되는 것을 방지
* `Lee_Seunghyeon_CV_v12.docx` 및 `public/cv/Lee_Seunghyeon_CV.pdf` 파일 업데이트 (국제 학회 발표 14건에서 16건으로 증가)
* `cv/make_pdf.ps1` 스크립트를 사용하여 CV PDF 파일을 재생성하고 기준선 업데이트
* `src/data/site.json` 파일에 KSCC 및 AGU 학회 발표 정보를 id 27, 28로 추가
* `scripts/optimize-images.mjs`를 사용하여 이미지 최적화 및 webp 형식으로 변환
* `cv/pdf_cover.py` 스크립트를 새로 생성하여 PDF 파일의 첫 페이지를 표지 이미지로 자동 생성하도록 구현
* `public/papers/README.md` 및 `public/patents/README.md` 파일 업데이트하여 이미지 생성 및 관리 방법 설명 갱신
* `cv/_sync_site.py` 스크립트를 통해 `application_info.xlsx`의 학회 개최 기간 정보를 `site.json`에 반영하도록 수정
* `cv/add_paper.py` 스크립트를 수정하여 논문 PDF가 제공될 경우 표지 이미지를 자동으로 생성하도록 기능 추가

## 2026-12-06

- `Home.astro` 수정하여 CV의 통계 박스가 클릭 시 해당 섹션으로 이동하는 링크로 변경
- `site.json` 파일에 각 통계 항목의 `href` 필드 추가
- `patch_sitejson_stats_href.py` 스크립트를 생성하여 `site.json` 파일 업데이트
- `_sync_site.py` 스크립트 실행하여 `site.json` 파일 변경 사항 없음 확인
- Astro 사이트 빌드를 통해 통계 박스 앵커 링크 작동 확인
- `src/components/Home.astro` 및 `src/data/site.json` 파일 변경 사항 커밋 및 푸시
- 메인 리포지토리(`research`)에 `shleeclay.github.io` 리포지토리의 포인터 업데이트 커밋
- `application_info.xlsx` 파일에서 논문, 특허, 자격증 데이터를 추출하여 IRIS 등록용 엑셀 파일 생성

## 2026-12-07

* `application_info.xlsx` 파일의 학회 개최 기간 정보를 정규화하여 `site.json`에 반영할 패치를 생성했습니다.
* 학회 개최 기간 데이터의 정합성을 검사하고, `site.json`에 24건의 학회 발표 정보를 삽입하는 패치를 적용했습니다.
* `site.json`과 마스터 `xlsx` 파일의 학회 개최 기간 데이터가 동기화되었음을 확인했습니다.
* 학회 개최 기간 데이터의 월.일 형식 포맷을 수정하고, `site.json`에 반영하여 웹사이트에 표시되도록 했습니다.
* ICLEE 학회 발표일의 날짜 불일치를 수정하고, `site.json` 업데이트 및 CV 문서 재갱신을 진행했습니다.
* 특허 출원 서류를 `cv/patent_docs/` 폴더로 이동시키고 `.gitignore`에 등록하여 Git 추적에서 제외했습니다.
* `cv/patent_docs/` 폴더에 등록 특허 서류들을 정리하고, 해당 폴더를 `.gitignore`에 추가했습니다.
* `cv/patent_docs/10-2026-0204834/` 폴더에 출원 서류 2건을 정리했습니다.
* `cv/patent_docs/10-3054005/` 폴더에 등록 특허 서류 4건을 정리했습니다.

## 2026-12-08

- 연구계획서 및 대표적 연구실적 파일 업로드 서식 파일의 오탈자 수정
- 전국 위성 라이다(GEDI) 수직층 산출물 관련 원고 내용 일부 수정
- 대표적 연구실적 요약문의 제목, 유형, 게재지, 게재년월, 역할, 참여자수 정보 추출
- publications/items의 키 정보 확인
- papers/figures/2021_RemoteSens_Feasibility 경로의 파일 정보 확인
- rep_works_expanded.md 파일 업데이트 완료 확인

## 2026-12-24

*   `02.projects/05.LA_AI_survey` 폴더의 연구 논문 게재 완료 기록을 정리하고 `02.projects/_archive/05.LA_AI_survey`로 아카이브했습니다.
*   게재본 PDF와 저자 교정본을 비교하여 최종 게재된 논문 내용의 차이를 확인하고 기록했습니다.
*   논문에 포함된 그림 원본들을 추출하여 별도 폴더에 정리했습니다.
*   21번 폴더(`01.topics/21.shleeclay.github.io`)에서 새 논문의 CV 및 웹사이트 등록 절차를 진행했습니다.
*   논문 DOI가 등록된 것을 확인하고, 이를 바탕으로 CV 서지 정보와 웹사이트 등록에 필요한 자산들을 준비했습니다.
*   CV PDF의 쪽 수를 조절하고, 섹션 제목 및 과제 제목이 다음 쪽으로 넘어가지 않도록 레이아웃을 수정했습니다.
*   CV 내용과 웹사이트 통계의 일치 여부를 확인하고, CV PDF를 최종 발행했습니다.
*   준비된 논문 자료를 사이트 공개 폴더로 복사하고, 표지 이미지를 생성하여 등록을 완료했습니다.

## 2026-12-28

- 국토연구원 채용 공고문 및 관련 서류들을 검토하여 지원 가능한 분야를 '국토정책 시뮬레이션 및 미래전망'으로 판정함.
- CV와 대조하여 '국토정책 시뮬레이션 및 미래전망' 분야의 직무 요건 충족 여부를 분석하고, 약점 및 보완점을 도출함.
- 영어 성적 충족 여부를 확인하고, 대표 실적 선정 및 연구계획서 주제에 대한 전략을 제시함.
- 입사지원서 외국어 사항 기재 방식 및 제출 서류, 접수 마감일을 안내함.
- `surfaces_run_20261226_204442.csv` 파일 확인을 요청하고, 전체 도엽을 처리하는 코드를 요청함.

## 2026-12-29

* 'Under Review' 논문 정보를 업데이트했습니다.
* `project_knu_2026_september.md` 파일을 수정했습니다.

## 2026-12-31

* `build_cv.py` 파일의 논문 정렬 로직에 Scopus 색인 인식을 추가하고, `CLAUDE.md` 파일에 등재구분 규칙을 명확히 기록했습니다.
* Journal of People, Plants, and Environment (JPPE) 논문의 Scopus 등재 사실을 확인하고, 해당 내용을 `reference_jppe_scopus_kci.md` 메모 파일에 기록했습니다.

