# 02. 모델 운용 및 라우팅

## 고정 원칙 준수

| 업무 성격 | 기본 모델/도구 | 이유 |
|---|---|---|
| 수집 후처리, 분류, 요약, 정제 | Gemini Flash급 | 대량 텍스트 일괄 처리와 비용 효율 |
| 비전 OCR | Gemini Vision | 이미지/스캔본 판독 |
| 한국어 장문 서술, 인사이트, 판단 | Claude | 자연스러운 한국어 보고서와 전략 해석 |
| 정형 데이터, 엑셀, 코드, 검산 | GPT | 표/수치/스키마/코드 안정성 |
| 이미지/영상 생성 | Higgsfield | 비주얼 제작 전용 |
| 사용자 산출물 검수 | 생성 모델과 다른 모델 | 단일 모델 오류 방지 |

크롤링 자체는 AI 모델이 아니라 OpenClaw 수집 스크립트가 수행한다. AI 비용은 수집 이후 후처리부터 발생한다.

## 비서봇 본체 폴백 체인

고정 체인:

```text
GPT(API, 메인)
  → 실패 시 Claude(CLI)
  → 실패 시 Gemini(API)
```

전환 조건:

- 모델 API 오류
- 응답 타임아웃
- 정책/쿼터 오류
- 출력 스키마 검증 실패 2회 이상

전환 시 반드시 로그에 남긴다.

```json
{
  "event": "model_fallback",
  "bot": "secretary",
  "from": "gpt",
  "to": "claude",
  "reason": "timeout",
  "auto_restore": true,
  "created_at": "2026-08-01T22:00:00+09:00"
}
```

## 기능봇별 모델 배정

| 봇 | 1차 처리 | 생성/판단 | 검수 | 대체 |
|---|---|---|---|---|
| 트렌드봇 | OpenClaw 수집 스크립트 + Gemini Flash 후처리 | Claude 리포트 서술 | GPT 수치/출처/금지어 검수 | Gemini 한도 초과 시 GPT 요약, Claude 서술 |
| 경쟁모니터링봇 | OpenClaw 수집 + Gemini Flash 분류 | Claude 관심도 판정/전략 | GPT 링크/점수 스키마 검수 | Claude 실패 시 GPT 전략 초안 |
| 기획봇 | OpenClaw 수집 + Gemini Flash 정제 | Claude 기획 서술 | GPT 수치/시장 근거 검산 | Claude 실패 시 GPT 초안, Gemini 요약 |
| 문서봇 | GPT 입력 정규화 | Claude 소개서/제안서, GPT 엑셀 계획서 | 다른 모델 교차검수 | 템플릿 렌더 실패 시 Markdown/PDF 대체 |
| BW검토봇 | Gemini Vision OCR | Claude 항목별 판정 | GPT Vision 또는 GPT 구조 검증 | Vision 실패 시 수동 확인 필요 |
| 실적봇 | GPT 데이터 처리/엑셀 | Claude 원인 해석 | GPT 수식/집계 재검산 | Claude 실패 시 GPT 해석 |
| 브리핑봇 | GPT 데이터 취합 | Claude 종합 서술 | GPT 일정/수치 검수 | Claude 실패 시 GPT 요약 |
| 가격모니터링봇 | OpenClaw 수집 + Gemini Flash 분류 | GPT 가격 변동 계산, Claude 대응 가이드 | GPT 임계값 검수 | Gemini 중단 시 GPT 일괄 분류 |
| 인스타봇 | Gemini 후보 정리 | Claude 개인화 메시지/캡션 | GPT 비용/ROI/발송대상 검수 | 외부 발송·게시·팔로우는 사용자 승인 전 대기 |

## 교차 검증 규칙

사용자에게 노출되는 산출물은 반드시 아래 중 하나를 통과한다.

- Claude 생성 → GPT 검수
- GPT 생성 → Claude 검수
- Gemini OCR/요약 → Claude 판정 → GPT 검수
- Higgsfield 이미지/영상 → GPT 또는 Claude QA + 사용자 승인

검수 항목:

- 입력 스키마와 출력 스키마 일치
- 파일 생성 여부
- 수치 합계와 비율 검산
- 출처 링크 존재 여부
- 금지 표현/확정 표현 점검
- 사용자 승인 필요한 외부 행동 여부

## 기능봇 장애 대체

기능봇은 모델 장애와 작업 장애를 분리한다.

```text
모델 장애: 같은 기능 안에서 대체 모델로 자동 전환
작업 장애: 재시도 큐로 이동, 2회 실패 후 비서봇 알림
외부 승인 필요: waiting_user 상태로 전환
```

## 웹 노출 문구

웹에는 모델명 대신 다음 상태만 표시한다.

- 자료 수집 중
- 분석 중
- 초안 생성 중
- 검수 중
- 완료
- 담당자 확인 필요
