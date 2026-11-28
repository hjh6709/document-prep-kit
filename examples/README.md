# 가상 실습 자료

이 폴더의 자료는 모두 연습용이며 실제 사건이나 계좌와 관련이 없습니다. 금융기관 발급본이 아니므로 법원에 제출하지 않습니다.

- bank_sample.pdf: 거래 6건, 입금 1,830,000원, 출금 630,000원, 최종 잔액 1,200,000원.
- securities_sample.csv: 거래 4건, 매수 거래대금 220,000원, 매도 거래대금 117,000원. 세금/수수료 미포함.
- answer_source.txt: 원문을 변경하지 않는 편집 테스트용 글. 완성된 답변서가 아닙니다.

## 작성 예시

- `answer-form-demo.json`: 기존 `answer_source.txt`의 두 본문 항목과 가상의 사건정보를 넣은 오프라인 HTML 불러오기 예시. `start.html`의 JSON 불러오기로 선택합니다.
- `answer-form-expected.txt`: HTML 항목별 모드에서 TXT 저장한 결과와 대조할 정답. 끝의 개행/BOM 차이만 허용합니다.
- `answer-demo.docx` / `answer-demo.pdf`: 동일 원문을 자체 제작 Word 양식에 넣은 예시. 원문 내용 및 PDF 출력 상태를 확인합니다. **실제 제출 금지**.
- `transaction-list-demo.xlsx`: 위 은행 PDF 6건과 증권 CSV 4건을 실제로 옮긴 작성 예시. CSV의 조회기간은 확인할 수 없어 빈칸으로 남겼습니다. 법원 제출용 증거가 아닙니다.

실습을 끝내면 HTML 입력을 모두 지우고 고객의 실제 원문만 입력합니다. 고객의 자료나 편집 결과를 이 폴더에 추가하거나 덮어쓰지 마세요.

## v3.2 거래표 출력 연습

- `transaction-list-demo.xlsx`에는 자료현황, 은행거래 6건, 증권거래 4건 및 거래요약 10건이 들어 있다. 실제 데이터는 별도 복사한 빈 양식에 입력한다.
- `transaction-print-demo.pdf`: 무설치 HTML 거래표에서 은행/증권/요약/자료현황을 각각 A4 가로 한 페이지로 인쇄한 결과 4쪽. Excel PDF 출력 결과가 아니며 가상 실습용이다.
- `../transaction-print.html`을 열고 표 종류를 선택한 뒤 가상 실습 불러오기 → 고객과 원본 대조 체크(실습) → PDF 인쇄. 실제 업무 전 모두 지운다. 자세한 인쇄 방법은 `../docs/PRINT_GUIDE.md`.
