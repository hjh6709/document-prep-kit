# 금융자료 정리 · PDF 출력 도구

은행이나 증권사의 거래내역을 발급받고, 필요한 경우 Excel로 정리하여 PDF로 저장하는 현장 작업용 자료입니다.

## 바로 시작하기

**[전체 파일 다운로드 (ZIP)](https://github.com/hjh6709/document-prep-kit/archive/refs/heads/main.zip)**

1. ZIP 파일의 압축을 모두 풉니다.
2. 압축을 푼 폴더에서 `00_START_HERE.html`을 더블클릭합니다. GitHub에서 HTML 파일명을 누르면 코드가 표시되므로 ZIP을 먼저 받으세요.
3. 화면에 표시된 순서대로 작업합니다.

별도의 개발 프로그램이나 ChatGPT 로그인은 필요하지 않습니다. 시작 화면의 안내는 브라우저에서 바로 읽을 수 있습니다. Excel·HWP·TXT는 브라우저 안에서 편집하는 파일이 아닙니다. 다운로드하거나 Finder/파일 탐색기에서 해당 경로의 파일을 찾아 고객 작업 폴더에 복사한 후 Excel·한글·텍스트 편집기로 여세요.

## 작업 순서

| 순서 | 할 일 | 필요한 파일 |
|---|---|---|
| 1 | 고객이 원하는 자료, 기간, 분량 확인 | [현장 작업 안내](docs/FIELD_GUIDE.md) |
| 2 | 은행·증권 거래내역 발급 및 저장 | [금융기관별 발급 방법](docs/FINANCIAL_GUIDE.md) |
| 3 | 필요한 거래만 Excel로 정리 | [빈 양식](templates/transaction-list-extended.xlsx) · [작성 예시](examples/transaction-list-extended-demo.xlsx) |
| 4 | PDF 출력, 원본 대조 및 고객 인계 | [인계 메모](templates/work-session.txt) |

금융기관에서 발급한 PDF만으로 충분하다면 3번은 건너뜁니다. 고객이 말한 A4 분량이 금융자료인지 별도 작성 문서인지 먼저 확인합니다.

## 추가로 필요한 경우

- [민사 답변서 공식 HWP 빈 양식](templates/official-reference/21_answer.hwp) — 고객이 직접 작성할 때 제공. [출처 및 검증](templates/official-reference/README.md)
- [Excel 없이 거래표 만들기](tools/transaction-print.html) — 직접 입력 또는 탭 구분 데이터 붙여넣기 후 PDF 출력
- [Word·한글 없이 일반 텍스트 출력](tools/answer-text.html) — 고객이 확정한 글만 입력. 복잡한 표나 이미지 변환은 지원하지 않음
- [AI 거래내역 정리 지시문](prompts/transaction-organize.txt) — 가상 자료 또는 현장 안내의 안전 조건을 충족한 사본에만 사용

## 작업할 때 주의할 사항

고객이 직접 로그인하고 인증합니다. 발급 원본은 변경하지 않으며, 작업 파일은 저장소 밖 고객 PC의 로컬 폴더에 보관합니다. 실제 금융자료와 개인정보는 공개 저장소나 외부 AI에 올리지 않습니다.

답변서 내용 작성 대행, 법률적 판단, 증거 선택, 전자소송 제출은 작업 범위에 포함하지 않습니다.

<details>
<summary>검증 범위 및 개발 참고</summary>

기존 HTML 도구와 범용 Excel은 가상 자료로 검증했습니다. 실제 고객 PC의 Windows Excel 출력, 한컴 편집, 금융기관 발급 및 고객 계정 AI 변환은 현장에서 확인해야 합니다.

[개발 테스트 안내](tests/README.md) · [정리 전 버전](https://github.com/hjh6709/document-prep-kit/tree/df16fc6aa4aa1de01c3c54f8c6123b7106025c91)

</details>
