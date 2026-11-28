# 개발 검증

현장 작업에는 이 폴더를 열 필요가 없습니다. 테스트 데이터는 모두 가상입니다.

이전 검증 기록과 제거된 중복 안내/실습 파일은 [정리 전 커밋 df16fc6](https://github.com/hjh6709/document-prep-kit/tree/df16fc6aa4aa1de01c3c54f8c6123b7106025c91)에 보존되어 있습니다. [검증 기록](https://github.com/hjh6709/document-prep-kit/blob/df16fc6aa4aa1de01c3c54f8c6123b7106025c91/docs/VERIFICATION.md).

개발 환경에서만 `pip install playwright pymupdf` 및 `python -m playwright install chromium` 후 `python tests/smoke.py`, `python tests/transaction_print_smoke.py` 실행. 도구 HTML은 이동만 했으며 테스트 경로를 갱신했습니다. 이번 정리에서 브라우저 테스트 재실행 여부는 커밋의 실제 검증 보고를 참고하세요. 실제 Windows Excel/한컴, 금융기관 로그인과 발급, 고객 계정 AI 변환은 미검증입니다.
