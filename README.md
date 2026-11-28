# Document Prep Kit

고객 PC에서 금융자료 발급, 필요한 거래내역 정리, 고객이 확정한 글의 PDF 변환을 지원하는 현장용 도구입니다. 답변서 내용 작성 대행, 증거 선택, 법률 판단 및 전자소송 접수는 하지 않습니다.

## 시작

1. GitHub의 **Code → Download ZIP**을 누르고 압축을 모두 풉니다.
2. **[00_START_HERE.html](00_START_HERE.html)**을 Edge/Chrome으로 엽니다. Git, Python, Node, AI 로그인은 필요 없습니다.
3. 고객이 요청한 자료·기간·분량·완료 범위를 확인한 뒤 고객 로컬 폴더에서만 작업합니다.

## 필요한 경우에만 여는 파일

| 파일 | 용도 |
|---|---|
| [현장 작업 안내](docs/FIELD_GUIDE.md) | 확인 질문 → 자료 발급 → 정리 → PDF 검수·인계 |
| [금융기관별 발급 안내](docs/FINANCIAL_GUIDE.md) | 공식 사이트 및 주말 발급 제한 대응 |
| [범용 거래내역 Excel](templates/transaction-list-extended.xlsx) | 별도 거래표가 필요할 때만 사용 |
| [범용 Excel 가상 작성 예시](examples/transaction-list-extended-demo.xlsx) | 사용법 참고. 제출 금지 |
| [공식 민사 답변서 HWP](templates/official-reference/21_answer.hwp) | 빈 양식 제공. [출처 및 대조 기록](templates/official-reference/README.md) |
| [현장·인계 메모](templates/work-session.txt) | 고객과 합의한 범위, 발급 상태, 남은 일 |
| [선택적 AI 지시문](prompts/transaction-organize.txt) | 원본 업로드 금지. 현장 안내의 안전 조건 충족 시에만 |
| [무설치 거래표](tools/transaction-print.html) / [무설치 일반 텍스트 출력](tools/answer-text.html) | Office가 없는 경우 보조 도구. 복잡한 표/문서 변환 불가 |

금융기관이 이미 충분한 PDF를 발급하면 Excel로 다시 작성하지 않습니다. 실제 자료는 공개 저장소, 개인 USB, 외부 AI에 저장하지 않습니다. 고객이 직접 인증하며 원본은 변경하지 않습니다. 고객 PC의 Windows Excel 실제 PDF 출력, 금융기관 로그인/발급, 고객 계정의 AI 변환은 아직 검증하지 못했습니다.

## 개발 및 이전 버전

[테스트 안내 및 검증 기록](tests/README.md). 기존 기능·가상 문서·상세 매뉴얼의 이전 버전은 [정리 전 커밋 df16fc6](https://github.com/hjh6709/document-prep-kit/tree/df16fc6aa4aa1de01c3c54f8c6123b7106025c91)에서 그대로 확인할 수 있습니다. 이 커밋의 [전체 ZIP](https://github.com/hjh6709/document-prep-kit/archive/df16fc6aa4aa1de01c3c54f8c6123b7106025c91.zip)도 사용할 수 있습니다.
