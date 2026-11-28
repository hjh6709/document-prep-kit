# Document Prep Kit v3.3

Windows에서 개발 도구 없이 고객이 확정한 글을 문서화하고 금융자료를 정리하기 위한 오프라인 현장 보조 도구입니다. 법률 서비스, 금융기관 인증 자동화, 증거 선택, 전자소송 제출 기능은 제공하지 않습니다.

## 먼저 볼 파일

- [금융기관별 발급 안내](docs/FINANCIAL_GUIDE.md) · [PDF 검수](docs/PDF_CHECKLIST.md) · [법원 문서 구분](docs/COURT_GUIDE.md)
- [선택적 AI 처리 조건](docs/AI_WORKFLOW.md) · [작업 지시문](prompts/transaction-organize.txt). 원본 외부 업로드 금지, 로컬 우선. 실제 고객 계정/자료에서의 자동 변환은 미검증.
- 최초 A4 분량(예: 20페이지)과 기존 AI 글 존재 여부, 고객 지정 자료 및 정리 범위 확인 후 시작. 원본 PDF만으로 충분하면 Excel 작업 생략.

- **[00_START_HERE.html](00_START_HERE.html)**: ZIP 압축 해제 후 로컬 Edge/Chrome에서 실행. 현재 ChatGPT 대화, Git, 개발 도구 없이 전체 작업 순서·양식·실습 결과를 확인할 수 있습니다.
- **[거래표 무설치 편집기](transaction-print.html)**: Excel이 없어도 직접 입력/탭 구분 붙여넣기 후 원본 대조 및 A4 가로 PDF 출력.
- **[범용 금융거래 정리표 개선판](templates/transaction-list-extended.xlsx)** / [가상 작성 예시](examples/transaction-list-extended-demo.xlsx): 은행과 증권사 이름을 직접 입력하며, 계좌별 입출금·매매·이체대조와 원본 ID를 구분하는 선택용 Excel 양식입니다. 사용안내 시트 참고. PDF 원본만으로 충분하면 작성하지 않습니다.
- **[Excel 및 PDF 인쇄 안내](docs/PRINT_GUIDE.md)**: 자료량에 따라 인쇄 영역을 실제 마지막 행까지 설정. [실습 PDF](examples/transaction-print-demo.pdf) 4쪽은 HTML 출력 예시입니다.

- **[QUICK_START.txt](QUICK_START.txt)**: Windows 메모장에서도 바로 열 수 있는 현장 순서.
- **[입력 위치별 상세 안내](docs/INPUT_GUIDE.md)**: 소장/원문/금융자료의 어떤 내용을 어떤 칸에 넣는지 설명합니다.
- **[가상 실습](examples/README.md)**: 원문 → 답변서 DOCX/PDF, JSON 입력 → HTML 출력, 은행 PDF·증권 CSV → XLSX 전사 예시.
- **[민사 답변서 HWP 수집 사본 및 입력 안내](templates/official-reference/README.md)**: 실제 HWP 바이너리와 출처·검증 범위. 2026-11-28 사용자가 전자소송포털에서 직접 내려받았다고 제공한 HWP와 저장소 파일의 SHA-256이 일치합니다. 고객이 받은 법원 문서가 우선입니다.
- 고객이 받은 공식 양식·기존 문서가 최우선입니다. 내부 메모와 선택용 표는 법원 제출용 문서가 아닙니다.

## Windows에서 시작 (Git 불필요)

1. GitHub의 **Code → Download ZIP** 또는 배포 ZIP을 다운로드합니다. ZIP을 열기만 하지 말고 모두 압축 해제합니다.
2. 파일 탐색기 주소창에 `%LOCALAPPDATA%`를 입력하고 Enter를 누릅니다. 그 아래에 고객이 접근할 수 있는 로컬 작업 폴더를 만듭니다. OneDrive 등 자동 동기화 경로는 피하고 고객과 저장 위치를 확인합니다.
3. `workspace-template.zip`을 해당 로컬 위치에 풉니다. `CourtDocuments_Local` 아래에 작업 폴더가 생깁니다. 기존 작업이 있으면 새로운 이름의 폴더로 풀어 덮어쓰지 않습니다. **실제 자료를 Git 저장소 폴더나 USB에 저장하지 않습니다.**
4. 한컴오피스가 있고 공식 양식이 필요한 경우 `templates/official-reference/21_answer.hwp`의 출처/한계를 확인하고 고객 로컬 폴더에 복사합니다. 자체 제작 `templates/answer.docx`가 필요하면 고객 작업 폴더의 `02_답변서`에 복사하여 편집합니다. 금융자료는 기관에서 받은 원본 그대로 고객 폴더에 저장합니다. `templates/transaction-list-extended.xlsx`(범용 개선판) 또는 `templates/transaction-list.xlsx`(간단 양식)는 고객이 별도로 표 정리를 요청할 때만 복사합니다.
5. Word/한글이 없고 확정 원문이 일반 텍스트라면 `start.html`을 Edge 또는 Chrome으로 엽니다. 인터넷에 게시하지 말고 압축을 푼 로컬 HTML을 직접 여세요. 원문 전체를 붙여넣고 비교 체크 후 PDF 인쇄를 누릅니다. 고객 작업 폴더에 PDF와 필요한 TXT를 직접 저장합니다. 인쇄 미리보기에서 A4, 세로, 머리글/바닥글 해제, 배율 100% 및 모든 페이지를 확인합니다. 브라우저 설정/정책에 따라 인쇄 기능은 다를 수 있습니다.
6. `docs/FIELD_GUIDE.md`를 참고해 금융자료 발급 상태 및 누락을 확인하고 고객에게 실제 저장 위치를 안내합니다. 로그인, 인증, 전자서명, 제출은 고객 본인이 합니다.

## Git이 이미 있는 경우

공개 저장소 페이지에서 Code 버튼으로 HTTPS 주소를 복사한 뒤 아래처럼 실행합니다. Git이 없다면 설치하지 말고 ZIP을 이용합니다.

```sh
git clone <공개-저장소-HTTPS-주소>
```

고객 PC에서 git add / commit / push는 하지 않습니다. 실자료는 작업 폴더 밖으로 전송하지 않습니다. 운영자는 최신 검토된 main ZIP 또는 해당 커밋만 다운로드하도록 권장합니다.

## 도구와 제한

- `start.html`: 단일 HTML, 외부 라이브러리와 외부 요청 없음, 저장소 API 및 자동 저장 기능 없음. 직접 입력한 텍스트만 처리하며 기존 Word/HWP 표·이미지·서식을 복원하지 않습니다. 편집 화면이 아닌 문서 본문만 인쇄하도록 구성했습니다. 원문 변경 후 확인 체크는 해제됩니다. 입력값은 탭에 존재하며 TXT/JSON 저장은 명시적 조작이 있어야 수행됩니다. JSON은 선택 기능이고 고객 개인정보를 포함할 수 있으므로 반드시 고객 PC에만 보관합니다. 브라우저/OS 확장 기능과 동기화까지 통제하는 보안 샌드박스는 아닙니다.
- `templates/answer.docx`: A4, 상하 45/30 mm, 좌우 20 mm, 12pt 이상, 1.5줄 간격의 자체 제작 편집 양식입니다. 공식 법원 서식 원본이 아닙니다. 고객이 받은 법원 서식이 있으면 우선 사용합니다. 대괄호 안내 문구는 제출 전 모두 확인합니다.
- `templates/transaction-list.xlsx`: 내부 관리용 빈 표. 계산·자동 분류·입증취지 작성 기능 없음. 자료현황/은행거래/증권거래/거래요약을 분리했습니다. 빈 양식의 고정 24행 인쇄 범위와 자동필터를 제거했습니다. 실제 마지막 행까지 인쇄 영역을 직접 지정하세요. 금융기관 원본을 대체하지 않습니다.
- `workspace-template.zip`: 빈 자료 정리 폴더, 작업현황/인계메모 및 추가 발급 안내. 저장소 밖에서 풉니다.
- `templates/work-session.txt`: 작업현황/인계메모의 별도 빈 양식. 고객 로컬 복사본만 작성합니다.
- `QUICK_START.txt`, `docs/INPUT_GUIDE.md`: 입력 위치별 도움말 및 완료 예시 안내.
- `examples/`: 가상 자료만 포함합니다.
- `docs/VERIFICATION.md`: 테스트 결과와 확인되지 않은 범위.

## 공개 저장소 운영

실제 금융자료, 공동인증서, 소장, 녹음, 대화 전사본, 편집 결과, 연락처를 등록하지 않습니다. `.gitignore`는 등록되지 않은 파일의 실수 방지에 불과하며 이미 추적 중인 파일을 수정하면 커밋될 수 있습니다. 양식은 반드시 복사해서 편집합니다. 공개 전 `git diff --cached --stat`과 `git diff --cached --name-only`를 직접 점검합니다. 고객 PC에서는 푸시하지 않습니다.

## 개발자 테스트 (고객 PC에는 설치하지 않음)

선택적으로 Python 가상환경에서 `pip install playwright pymupdf`와 `python -m playwright install chromium` 후 `python tests/smoke.py` 및 `python tests/transaction_print_smoke.py`로 가상 입력 기반 브라우저 테스트를 수행할 수 있습니다. 시스템 Chromium 경로를 지정할 때 `CHROMIUM_PATH` 환경 변수를 사용합니다. 임시 QA 결과는 공개 패키지에 포함하지 않습니다.
